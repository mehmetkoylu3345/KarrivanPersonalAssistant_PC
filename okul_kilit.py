# -*- coding: utf-8 -*-
"""Okul modu kısıtları: yalnızca Chrome, Dersler klasöründeki PDF'ler, kilitte tuş engeli."""
import os
import sys
import time
import pathlib
import threading
import subprocess

import psutil

import duzen

ALLOWED = {"chrome.exe", "textinputhost.exe", "tabtip.exe", "lockapp.exe", "logonui.exe"}
SHELL_CLASSES = {"Progman", "WorkerW", "Shell_TrayWnd", "Shell_SecondaryTrayWnd"}
_blocked = []
_run = threading.Event()


def allowed(name, cls, own, locked):
    """Öndeki pencere açık kalabilir mi?"""
    if own:
        return True
    name = name.lower()
    if locked:
        return name in ("lockapp.exe", "logonui.exe", "textinputhost.exe", "tabtip.exe")
    if name == "explorer.exe":
        return cls in SHELL_CLASSES  # masaüstü ve görev çubuğu; klasör pencereleri değil
    return name in ALLOWED or name in ("searchhost.exe", "startmenuexperiencehost.exe")


def lessons_folder():
    path = os.path.join(duzen.folder("Desktop"), "Dersler")
    os.makedirs(path, exist_ok=True)
    return path


def pdfs():
    root = lessons_folder()
    found = []
    for base, _, files in os.walk(root):
        found += [os.path.join(base, f) for f in files if f.lower().endswith(".pdf")]
    return root, sorted(found)


def chrome_path():
    try:
        import winreg
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            try:
                with winreg.OpenKey(hive, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe") as k:
                    path = winreg.QueryValue(k, None)
                if os.path.isfile(path):
                    return path
            except OSError:
                pass
    except ImportError:
        pass
    return None


def open_chrome(pdf=None):
    """PDF'i (ya da boş pencereyi) Chrome'da açar; hata varsa metin döndürür."""
    exe = chrome_path()
    if not exe:
        return "Google Chrome bulunamadı."
    args = [exe]
    if pdf:
        root = os.path.realpath(lessons_folder())
        if os.path.commonpath([root, os.path.realpath(pdf)]) != root:
            return "Yalnızca Dersler klasöründeki dosyalar açılır."
        args.append(pathlib.Path(pdf).as_uri())
    subprocess.Popen(args)
    return ""


def autostart(app, on):
    """Ders sürerken program Windows açılışında başlar; bitince kullanıcının ayarı geri gelir."""
    main = sys.modules[type(app).__module__]
    main.set_autostart(True if on else bool(app.cfg.get("autostart")))


def _watch(window):
    try:
        import ctypes
        from ctypes import wintypes
        u = ctypes.windll.user32
    except (ImportError, AttributeError):
        return
    while _run.is_set():
        time.sleep(0.3)
        try:
            hwnd = u.GetForegroundWindow()
            if not hwnd:
                continue
            pid = wintypes.DWORD()
            u.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            cls = ctypes.create_unicode_buffer(256)
            u.GetClassNameW(hwnd, cls, 256)
            own = pid.value == os.getpid()
            name = "" if own else psutil.Process(pid.value).name()
            if not allowed(name, cls.value, own, window.locked):
                u.ShowWindow(hwnd, 6)  # küçült
        except Exception:
            pass


def start(window):
    _run.set()
    threading.Thread(target=_watch, args=(window,), daemon=True).start()


def block_keys():
    try:
        import keyboard
        if _blocked:
            return
        for key in ("left windows", "right windows"):
            _blocked.append(("key", keyboard.block_key(key)))
        for combo in ("alt+tab", "alt+esc", "ctrl+esc", "alt+f4"):
            _blocked.append(("hotkey", keyboard.add_hotkey(combo, lambda: None, suppress=True)))
    except Exception:
        pass


def stop():
    _run.clear()
    try:
        import keyboard
        for kind, handle in _blocked:
            try:
                keyboard.unblock_key(handle) if kind == "key" else keyboard.remove_hotkey(handle)
            except Exception:
                pass
    except ImportError:
        pass
    _blocked.clear()
