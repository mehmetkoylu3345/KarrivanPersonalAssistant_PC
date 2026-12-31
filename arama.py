# -*- coding: utf-8 -*-
"""Bilgisayardan telefona şifreli arama isteği."""
import re
import time
import uuid
import hmac
import hashlib

import requests

import remote

PATTERNS = (r"^telefondan (.+?) ara$", r"^telefonla (.+?) ara$", r"^(.+?) telefondan ara$",
            r"^(.+?)['’](?:y?[iıuü]) ara$")


def target(t):
    for p in PATTERNS:
        m = re.match(p, t)
        if m:
            return re.sub(r"['’](y?[iıuü])$", "", m[1]).strip()
    return None


def command(app, t):
    who = target(t)
    if not who:
        return None
    code = app.cfg.get("remote_code")
    if not remote.valid(code):
        return "Önce Ayarlar'dan telefonu eşleştir."
    relay = app.remote.relay()
    if not remote.relay_ok(relay):
        return "Aktarım adresi güvenli değil."
    keys = remote.derive(code)
    topic = "mem-" + hmac.new(remote.normalize(code).encode(), b"mem/topic/phone", hashlib.sha256).hexdigest()[:32]
    body = remote.seal(keys["key"], {"id": uuid.uuid4().hex, "ts": int(time.time()), "who": who[:60]}, b"mem1p")
    try:
        r = requests.post(f"{relay}/{topic}", data=body.encode("ascii"), headers={"Content-Type": "text/plain"},
                          timeout=15, verify=app.cfg.get("ssl_verify", True))
        r.raise_for_status()
    except Exception as e:
        return f"İstek gönderilemedi: {e}"
    return f"Arama isteği telefona gönderildi: {who}. Telefonda dinleme açık olmalı."
