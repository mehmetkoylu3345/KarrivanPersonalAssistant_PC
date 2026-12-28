"""Başlık hatırlatıcısı, uzun yayın koçu, bölüm listesi, seri takibi, karakter defteri, konu kartları."""
import json
import os
import re
import time

LIVE = {"on": False, "hours": 0}
MARKS = os.path.join(os.path.expanduser("~"), "Documents", "Karrivan-isaretler.txt")


def _load(app):
    try:
        with open(os.path.join(os.path.dirname(app.cfg_path), "yayinci.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _save(app, data):
    with open(os.path.join(os.path.dirname(app.cfg_path), "yayinci.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def tick(app):
    """Arka planda çağrılır: yayın açıldıysa başlığı, her saat molayı hatırlatır."""
    try:
        import obs
        o = obs._Obs()
        try:
            s = o.call("GetStreamStatus")
        finally:
            o.ws.close()
    except Exception:
        return
    say = lambda text: app.ui(lambda: app.add_msg("🔔", text))
    if not s.get("outputActive"):
        LIVE.update(on=False, hours=0)
        return
    hours = int(s.get("outputDuration", 0) // 3_600_000)
    if not LIVE["on"]:
        LIVE.update(on=True, hours=hours)
        say("📝 Yayın açıldı. Başlığı ve kategoriyi değiştirdin mi?")
    elif hours > LIVE["hours"]:
        LIVE["hours"] = hours
        say(f"⏱️ {hours} saattir yayındasın. Su iç, biraz ayağa kalk; istersen 'mola veriyorum' de.")


def chapters():
    try:
        with open(MARKS, encoding="utf-8") as f:
            lines = f.read().splitlines()
    except OSError:
        return "Henüz işaret yok. Yayında 'işaretle' de."
    stamps = []
    for line in lines:
        try:
            when = time.mktime(time.strptime(line[:16], "%d.%m.%Y %H:%M"))
        except ValueError:
            continue
        m = re.search(r"yayın (\d\d:\d\d:\d\d)", line) or re.search(r"kayıt (\d\d:\d\d:\d\d)", line)
        if m and time.time() - when < 86400:
            stamps.append(m[1])
    if not stamps:
        return "Son 24 saatte işaret yok."
    out = "00:00:00 Başlangıç\n" + "\n".join(f"{s} Bölüm {i}" for i, s in enumerate(sorted(set(stamps)), 1))
    import pyperclip
    pyperclip.copy(out)
    return "Panoya kopyalandı; adları sen değiştir:\n" + out


def command(app, t):
    if t in ("bölüm listesi", "youtube bölümleri"):
        return chapters()
    data = _load(app)
    if t == "seriler":
        return "\n".join(f"{k}: {v['n']}. yayın {v['p']}" for k, v in data.get("seri", {}).items()) or "Seri kaydı yok."
    m = re.match(r"^seri (.+?)(?: bölüm)?(?: (%\s?\d{1,3}))?$", t)
    if m:
        item = data.setdefault("seri", {}).setdefault(m[1], {"n": 0, "p": "", "day": ""})
        today = time.strftime("%Y-%m-%d")
        if item["day"] != today:  # aynı gün ikinci kez yazılırsa bölüm artmaz
            item["n"], item["day"] = item["n"] + 1, today
        item["p"] = m[2] or item["p"]
        _save(app, data)
        name = m[1].replace("i", "İ").upper()
        return f"Kaydedildi. Sonraki yayın başlığı önerisi: {name} - {item['n'] + 1}.YAYIN {item['p']}"
    m = re.match(r"^karakter notu\s*[:,]?\s+(.+)$", t)
    if m:
        data.setdefault("karakter", []).append(time.strftime("%d.%m ") + m[1])
        _save(app, data)
        return "Karakter defterine eklendi."
    if t == "karakterim ne yapmıştı":
        return "\n".join(data.get("karakter", [])[-12:]) or "Karakter defteri boş."
    if t == "karakter defterini sil":
        data.pop("karakter", None)
        _save(app, data)
        return "Karakter defteri silindi."
    m = re.match(r"^konu ekle\s*[:,]?\s+(.+)$", t)
    if m:
        data.setdefault("konu", []).append(m[1])
        _save(app, data)
        return f"Konu eklendi ({len(data['konu'])} sırada)."
    if t == "konular":
        return "\n".join(f"{i}. {k}" for i, k in enumerate(data.get("konu", []), 1)) or "Konu yok."
    if t == "sıradaki konu":
        if not data.get("konu"):
            return "Sırada konu kalmadı."
        topic = data["konu"].pop(0)
        _save(app, data)
        return f"🗂️ Konu: {topic}"
    return None
