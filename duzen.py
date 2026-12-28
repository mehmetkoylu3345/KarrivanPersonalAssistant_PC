# -*- coding: utf-8 -*-
"""Klasör düzenleme (önce sorar, geri alınabilir) ve Windows ayarları."""
import os
import json
import shutil

TYPES = {
    "Resimler": "jpg jpeg png gif webp bmp heic svg",
    "Belgeler": "pdf doc docx txt md rtf odt xls xlsx csv ppt pptx",
    "Videolar": "mp4 mkv mov avi webm",
    "Sesler": "mp3 wav m4a flac ogg",
    "Arşivler": "zip rar 7z tar gz",
    "Kurulumlar": "exe msi",
}
EXT = {"." + e: folder for folder, exts in TYPES.items() for e in exts.split()}

PAGES = {
    "wifi ayarları": "ms-settings:network-wifi",
    "bluetooth ayarları": "ms-settings:bluetooth",
    "ses ayarları": "ms-settings:sound",
    "ekran ayarları": "ms-settings:display",
    "güncelleme ayarları": "ms-settings:windowsupdate",
    "pil ayarları": "ms-settings:batterysaver",
    "bildirim ayarları": "ms-settings:notifications",
    "windows ayarları": "ms-settings:",
}


def folder(name):
    """Masaüstü/İndirilenler yolu (OneDrive'a taşınmış olsa da)."""
    key = {"Desktop": "Desktop", "Downloads": "{374DE290-123F-4565-9164-39C4925E467B}"}[name]
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as k:
            return os.path.expandvars(winreg.QueryValueEx(k, key)[0])
    except (ImportError, OSError):
        return os.path.join(os.path.expanduser("~"), name)


def plan(path):
    moves = []
    for e in os.scandir(path):
        if not e.is_file(follow_symlinks=False) or e.name.startswith("."):
            continue
        target = EXT.get(os.path.splitext(e.name)[1].lower())  # kısayollar listede yok, yerinde kalır
        if target:
            moves.append((e.path, os.path.join(path, target, e.name)))
    return moves


def free(path):
    stem, ext = os.path.splitext(path)
    n = 1
    while os.path.exists(path):
        path, n = f"{stem} ({n}){ext}", n + 1
    return path


def organize(app, path, label):
    if not os.path.isdir(path):
        return f"{label} klasörü bulunamadı."
    moves = plan(path)
    if not moves:
        return f"{label} zaten düzenli."
    counts = {}
    for _, dst in moves:
        d = os.path.basename(os.path.dirname(dst))
        counts[d] = counts.get(d, 0) + 1
    summary = ", ".join(f"{k}: {v}" for k, v in counts.items())
    if not app.confirm_always(f"{label}: {len(moves)} dosya klasörlere taşınsın mı?\n{summary}"):
        return "Vazgeçtim."
    done, failed = [], 0
    for src, dst in moves:
        try:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            dst = free(dst)
            shutil.move(src, dst)
            done.append((src, dst))
        except OSError:
            failed += 1
    if done:
        with open(os.path.join(app.data_dir, "duzen_geri.json"), "w", encoding="utf-8") as f:
            json.dump(done, f, ensure_ascii=False)
    extra = f" {failed} dosya taşınamadı (açık olabilir)." if failed else ""
    return f"{len(done)} dosya taşındı ({summary}).{extra} Geri almak için: düzenlemeyi geri al"


def undo(app):
    log = os.path.join(app.data_dir, "duzen_geri.json")
    try:
        with open(log, encoding="utf-8") as f:
            moves = json.load(f)
    except (OSError, ValueError):
        return "Geri alınacak düzenleme yok."
    count, left = 0, []
    for src, dst in moves:
        try:
            if os.path.exists(src):
                raise OSError("hedef dolu")
            shutil.move(dst, src)
            count += 1
        except OSError:
            left.append((src, dst))
    if left:
        with open(log, "w", encoding="utf-8") as f:
            json.dump(left, f, ensure_ascii=False)
    else:
        os.remove(log)
    return f"{count} dosya eski yerine döndü." + (f" {len(left)} dosya geri alınamadı." if left else "")


def dark_mode(on):
    import winreg
    import ctypes
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                        r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize",
                        0, winreg.KEY_SET_VALUE) as k:
        for name in ("AppsUseLightTheme", "SystemUsesLightTheme"):
            winreg.SetValueEx(k, name, 0, winreg.REG_DWORD, 0 if on else 1)
    ctypes.windll.user32.SendMessageTimeoutW(0xFFFF, 0x001A, 0, "ImmersiveColorSet", 2, 3000, None)
    return "Karanlık mod açıldı." if on else "Aydınlık moda geçildi."


def command(app, t):
    if t in ("masaüstünü düzenle", "masaüstünü toparla"):
        return organize(app, folder("Desktop"), "Masaüstü")
    if t in ("indirilenleri düzenle", "indirilenler klasörünü düzenle", "indirilenleri toparla"):
        return organize(app, folder("Downloads"), "İndirilenler")
    if t == "düzenlemeyi geri al":
        return undo(app)
    if t in ("karanlık mod aç", "karanlık modu aç"):
        return dark_mode(True)
    if t in ("karanlık mod kapat", "karanlık modu kapat", "aydınlık mod aç"):
        return dark_mode(False)
    page = PAGES.get(t[:-3].strip() if t.endswith(" aç") else t)
    if page:
        os.startfile(page)
        return "Ayar sayfası açıldı."
    return None
