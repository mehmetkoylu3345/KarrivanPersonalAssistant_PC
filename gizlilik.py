# -*- coding: utf-8 -*-
"""Gizlilik modu, hassas bilgi maskeleme, gönderim günlüğü, yayın kalkanı ve panik komutu."""
import os
import re
import json
import time
import copy
from urllib.parse import urlsplit

import requests

AI_HOSTS = ("api.groq.com", "api.x.ai", "api.openai.com", "generativelanguage.googleapis.com")
LOCAL = ("127.0.0.1", "localhost", "::1")
SHIELD_WORDS = ("e-posta", "eposta", "maillerimi", "pano", "dosya", "takvim", "günlü", "harcama", "hatırla",
                "listeler", "özet", "toplantı", "görevler", "gönderim günlüğü", "ip adresim", "telefon")
_state = {"privacy": False, "shield": False}
_dir = ""


def _luhn(digits):
    total = 0
    for i, d in enumerate(reversed(digits)):
        n = int(d) * (2 if i % 2 else 1)
        total += n - 9 if n > 9 else n
    return total % 10 == 0


def mask(text):
    text = re.sub(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", "[e-posta]", text)
    text = re.sub(r"\bTR\d{2}(?:[ -]?\d){22}\b", "[IBAN]", text, flags=re.I)
    text = re.sub(r"(?<!\d)\d(?:[ -]?\d){12,18}(?!\d)",
                  lambda m: "[kart]" if _luhn(re.sub(r"\D", "", m[0])) else m[0], text)
    text = re.sub(r"(?<!\d)(?:\+90|0)[ -]?\(?5\d\d\)?(?:[ -]?\d){7}(?!\d)", "[telefon]", text)
    return re.sub(r"(?<!\d)[1-9]\d{10}(?!\d)", "[kimlik no]", text)


def mask_payload(payload):
    """Sohbet isteğindeki metinleri maskeler; resimlere dokunmaz."""
    p = copy.deepcopy(payload)
    for msg in p.get("messages", []):
        c = msg.get("content")
        if isinstance(c, str):
            msg["content"] = mask(c)
        elif isinstance(c, list):
            for part in c:
                if isinstance(part, dict) and isinstance(part.get("text"), str):
                    part["text"] = mask(part["text"])
    return p


def _log(host, kind, blocked):
    try:
        path = os.path.join(_dir, "gonderim.log")
        try:
            with open(path, encoding="utf-8") as f:
                lines = f.read().splitlines()[-299:]
        except OSError:
            lines = []
        lines.append(f"{time.strftime('%d.%m %H:%M')}  {host}  {kind}{'  ENGELLENDİ' if blocked else ''}")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    except OSError:
        pass


def _kind(url, kwargs):
    if "transcriptions" in url:
        return "ses kaydı"
    if "chat/completions" in url:
        body = json.dumps(kwargs.get("json") or {})
        return "yapay zeka: ekran görüntüsü/resim" if "image_url" in body else "yapay zeka: metin"
    return "istek"


def _save():
    with open(os.path.join(_dir, "gizlilik.json"), "w", encoding="utf-8") as f:
        json.dump(_state, f)


def install(app):
    """Bütün requests çağrıları buradan geçer. Uygulama açılırken bir kez çağrılır."""
    global _dir
    _dir = app.data_dir
    try:
        with open(os.path.join(_dir, "gizlilik.json"), encoding="utf-8") as f:
            _state.update(json.load(f))
    except (OSError, ValueError):
        pass
    original = requests.sessions.Session.request

    def guarded(self, method, url, *args, **kwargs):
        host = urlsplit(url).hostname or ""
        if host not in LOCAL:
            ai = host in AI_HOSTS
            blocked = ai and _state["privacy"]
            # telefon bağlantısı sık yoklar; günlüğü doldurmasın diye GET'ler yalnızca yapay zekâ için yazılır
            if ai or method.upper() != "GET":
                _log(host, _kind(url, kwargs), blocked)
            if blocked:
                raise requests.ConnectionError("Gizlilik modu açık: buluta gönderilmedi.")
            if ai and isinstance(kwargs.get("json"), dict):
                kwargs["json"] = mask_payload(kwargs["json"])
        return original(self, method, url, *args, **kwargs)

    requests.sessions.Session.request = guarded


def _streaming():
    try:
        import obs
        o = obs._Obs()
        try:
            return bool(o.call("GetStreamStatus").get("outputActive"))
        finally:
            o.ws.close()
    except Exception:
        return False


def panic(app):
    _state["shield"] = True
    _save()
    notes = []
    try:
        import ctypes
        for code, flag in ((0x5B, 0), (0x4D, 0), (0x4D, 2), (0x5B, 2)):  # Win+M: pencereleri küçült
            ctypes.windll.user32.keybd_event(code, 0, flag, 0)
    except Exception:
        notes.append("Pencereler küçültülemedi!")
    try:
        import obs
        o = obs._Obs()
        try:
            mic = o.call("GetSpecialInputs").get("mic1")
            if mic:
                o.call("SetInputMute", inputName=mic, inputMuted=True)
            else:
                notes.append("Mikrofon bulunamadı!")
            names = [s["sceneName"] for s in o.call("GetSceneList")["scenes"]]
            safe = next((n for w in ("güvenli", "mola") for n in names if w in n.lower()), None)
            if safe:
                o.call("SetCurrentProgramScene", sceneName=safe)
            else:
                notes.append("'güvenli' ya da 'mola' adlı sahne yok, SAHNE DEĞİŞMEDİ!")
        finally:
            o.ws.close()
    except Exception:
        notes.append("OBS'e ulaşılamadı: sahne ve mikrofon DEĞİŞMEDİ!")
    return "Gizlendi. Yayın kalkanı açık. " + " ".join(notes)


def command(app, t):
    if t in ("gizle", "panik"):
        return panic(app)
    if t in ("gizlilik modu aç", "gizlilik modunu aç"):
        _state["privacy"] = True
        _save()
        note = "" if app.cfg.get("local_model") else " Yerel model ayarlı değil, yapay zekâ cevap veremez (örnek: yerel model llama3.2)."
        return "Gizlilik modu açık: yapay zekâ servislerine veri gitmez; sesli komut da çalışmaz." + note
    if t in ("gizlilik modu kapat", "gizlilik modunu kapat"):
        _state["privacy"] = False
        _save()
        return "Gizlilik modu kapalı."
    if t in ("yayın kalkanı aç", "yayın kalkanı kapat"):
        _state["shield"] = t.endswith("aç")
        _save()
        return "Yayın kalkanı " + ("açık." if _state["shield"] else "kapalı. (Yayın açıkken yine de korur.)")
    path = os.path.join(_dir, "gonderim.log")
    if t == "gönderim günlüğünü temizle":
        if os.path.exists(path):
            os.remove(path)
        return "Gönderim günlüğü temizlendi."
    if any(w in t for w in SHIELD_WORDS) and (_state["shield"] or _streaming()):
        return "Yayın kalkanı: bu bilgi ekranda görünebilir, göstermiyorum."
    if t == "gönderim günlüğü":
        try:
            with open(path, encoding="utf-8") as f:
                return "\n".join(f.read().splitlines()[-20:]) or "Henüz kayıt yok."
        except OSError:
            return "Henüz kayıt yok."
    return None
