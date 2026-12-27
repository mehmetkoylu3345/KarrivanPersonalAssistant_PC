"""OBS kontrolü (OBS 28+ içindeki WebSocket sunucusu)."""
import base64
import hashlib
import json
import os
import threading
import time

import websocket

HELP = ("obs sahneler, obs sahne <ad>, obs kayıt başlat / durdur, obs mikrofon, "
        "obs yayın başlat / durdur, obs durum")


def _config():
    # şifre ve port OBS'in kendi ayar dosyasından okunur, ayrıca girmek gerekmez
    path = os.path.join(os.environ.get("APPDATA", ""), "obs-studio", "plugin_config", "obs-websocket", "config.json")
    try:
        with open(path, encoding="utf-8-sig") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


BEFORE = {}


def _scene_mode(obs):
    """Moladan önceki sahne ve mikrofon durumunu saklayarak mola sahnesine geçer."""
    scenes = obs.call("GetSceneList")
    target = next((s["sceneName"] for s in scenes["scenes"] if "mola" in s["sceneName"].lower()), None)
    mic = obs.call("GetSpecialInputs").get("mic1")
    if not BEFORE:
        BEFORE["scene"] = scenes.get("currentProgramSceneName")
        BEFORE["muted"] = obs.call("GetInputMute", inputName=mic)["inputMuted"] if mic else None
    if mic:
        obs.call("SetInputMute", inputName=mic, inputMuted=True)
    if target:
        obs.call("SetCurrentProgramScene", sceneName=target)
    note = "" if target else " Adında 'mola' geçen sahne yok, sahne değişmedi."
    return ("Mola modu: mikrofon kapalı." if mic else "Mola modu: mikrofon kaynağı bulunamadı!") + note


def _back(obs):
    if not BEFORE:
        return "Mola modunda değilsin."
    mic = obs.call("GetSpecialInputs").get("mic1")
    if BEFORE["scene"]:
        obs.call("SetCurrentProgramScene", sceneName=BEFORE["scene"])
    if mic and BEFORE["muted"] is not None:
        obs.call("SetInputMute", inputName=mic, inputMuted=BEFORE["muted"])
    BEFORE.clear()
    return "Tekrar yayındasın; sahne ve mikrofon eski haline döndü."


def _mark(obs):
    rec, live = obs.call("GetRecordStatus"), obs.call("GetStreamStatus")
    parts = [f"{name} {s['outputTimecode'][:8]}" for name, s in (("kayıt", rec), ("yayın", live)) if s.get("outputActive")]
    if not parts:
        return "Kayıt ya da yayın açık değil, işaret konmadı."
    line = time.strftime("%d.%m.%Y %H:%M  ") + ", ".join(parts)
    with open(os.path.join(os.path.expanduser("~"), "Documents", "Karrivan-isaretler.txt"), "a", encoding="utf-8") as f:
        f.write(line + "\n")
    return "📍 İşaretlendi: " + ", ".join(parts)


WATCH = {}


def _prepare(app, obs):
    scenes = [s["sceneName"] for s in obs.call("GetSceneList")["scenes"]]
    start = next((s for s in scenes if "başla" in s.lower()), None)
    if start and not obs.call("GetStreamStatus").get("outputActive"):
        obs.call("SetCurrentProgramScene", sceneName=start)
    mic = obs.call("GetSpecialInputs").get("mic1")
    muted = obs.call("GetInputMute", inputName=mic)["inputMuted"] if mic else None
    ran = app.routine_command("yayın")  # "yayın" adlı rutin varsa programları açar
    return "\n".join([
        "Yayın hazırlığı:",
        f"• Sahne: {start}" if start else "• Adında 'başla' geçen sahne yok",
        "• Mikrofon bulunamadı!" if mic is None else "• Mikrofon KAPALI" if muted else "• Mikrofon açık",
        f"• {ran}" if ran else "• 'yayın' rutini tanımlı değil",
        "• Başlık, kategori ve bildirimlerini kontrol et. Yayını sen başlat: obs yayın başlat"])


def _watch(app, stop):
    last, warned = (0, 0), 0
    while not stop.wait(30):
        try:
            obs = _Obs()
            try:
                live, stats = obs.call("GetStreamStatus"), obs.call("GetStats")
            finally:
                obs.ws.close()
        except Exception:
            continue
        now = (live.get("outputSkippedFrames", 0), live.get("outputTotalFrames", 0))
        lost, total = now[0] - last[0], now[1] - last[1]
        last = now
        problems = []
        if live.get("outputActive") and total > 0 and lost / total > 0.02:
            problems.append(f"kare düşüyor (%{100 * lost / total:.0f})")
        if stats.get("cpuUsage", 0) > 85:
            problems.append(f"OBS işlemciyi zorluyor (%{stats['cpuUsage']:.0f})")
        if problems and time.time() - warned > 180:
            warned = time.time()
            text = "⚠️ Yayın uyarısı: " + ", ".join(problems)
            app.ui(lambda t=text: app.add_msg("🔔", t))


def health(app, on):
    if WATCH.get("stop"):
        WATCH.pop("stop").set()
    if not on:
        return "Yayın sağlığı takibi kapandı."
    WATCH["stop"] = threading.Event()
    threading.Thread(target=_watch, args=(app, WATCH["stop"]), daemon=True).start()
    return "Yayın sağlığı 30 saniyede bir kontrol edilecek."


def effect(name):
    folder = os.path.join(os.path.expanduser("~"), "Documents", "Karrivan", "Sesler")
    os.makedirs(folder, exist_ok=True)
    files = {f[:-4].replace("İ", "i").lower(): f for f in os.listdir(folder) if f.lower().endswith(".wav")}
    if name in files:
        import winsound
        winsound.PlaySound(os.path.join(folder, files[name]), winsound.SND_FILENAME | winsound.SND_ASYNC)
        return f"🔊 {name}"
    return ("Efektler: " + ", ".join(sorted(files))) if files else "Henüz efekt yok. .wav dosyalarını buraya koy: " + folder


class _Obs:
    def __init__(self):
        cfg = _config()
        self.ws = websocket.create_connection(f"ws://127.0.0.1:{cfg.get('server_port', 4455)}", timeout=5)
        hello = json.loads(self.ws.recv())["d"]
        ident = {"rpcVersion": 1}
        auth = hello.get("authentication")
        if auth:
            h = lambda s: base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
            ident["authentication"] = h(h(cfg.get("server_password", "") + auth["salt"]) + auth["challenge"])
        self.ws.send(json.dumps({"op": 1, "d": ident}))
        if json.loads(self.ws.recv()).get("op") != 2:
            raise RuntimeError("OBS şifresi kabul edilmedi")

    def call(self, kind, **data):
        self.ws.send(json.dumps({"op": 6, "d": {"requestType": kind, "requestId": "k", "requestData": data}}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("op") == 7:
                d = msg["d"]
                if not d["requestStatus"]["result"]:
                    raise RuntimeError(d["requestStatus"].get("comment", "OBS isteği reddetti"))
                return d.get("responseData") or {}


def command(app, t):
    action = t[3:].strip()
    try:
        obs = _Obs()
    except Exception as e:
        return f"OBS'e bağlanılamadı. OBS açık mı, Araçlar > WebSocket Sunucu Ayarları'nda sunucu etkin mi? ({e})"
    try:
        if action == "hazırlan":
            return _prepare(app, obs)
        if action == "mola":
            return _scene_mode(obs)
        if action == "döndüm":
            return _back(obs)
        if action == "işaretle":
            return _mark(obs)
        if action == "klip al":
            obs.call("SaveReplayBuffer")
            return "Son saniyeler kaydedildi."
        if action == "sahneler":
            names = [s["sceneName"] for s in obs.call("GetSceneList")["scenes"]]
            return "Sahneler: " + ", ".join(reversed(names))
        if action.startswith("sahne "):
            want = action[6:].strip()
            for s in obs.call("GetSceneList")["scenes"]:
                if s["sceneName"].replace("İ", "i").lower() == want:
                    obs.call("SetCurrentProgramScene", sceneName=s["sceneName"])
                    return f"Sahne: {s['sceneName']}"
            return "Böyle bir sahne yok."
        if action in ("kayıt başlat", "kayıt durdur"):
            obs.call("StartRecord" if action.endswith("başlat") else "StopRecord")
            return "Kayıt başladı." if action.endswith("başlat") else "Kayıt durdu."
        if action == "mikrofon":
            mic = obs.call("GetSpecialInputs").get("mic1")
            if not mic:
                return "OBS'te mikrofon kaynağı bulunamadı."
            muted = obs.call("ToggleInputMute", inputName=mic)["inputMuted"]
            return "Mikrofon kapalı." if muted else "Mikrofon açık."
        if action == "yayın başlat":
            if not app.confirm_always("OBS canlı yayını başlatılsın mı?"):
                return "Yayın başlatılmadı."
            obs.call("StartStream")
            return "Yayın başladı."
        if action == "yayın durdur":
            obs.call("StopStream")
            return "Yayın durdu."
        if action == "durum":
            on = lambda k: "açık" if obs.call(k).get("outputActive") else "kapalı"
            return f"Kayıt {on('GetRecordStatus')}, yayın {on('GetStreamStatus')}."
        return "OBS komutları: " + HELP
    except Exception as e:
        return f"OBS işlemi yapılamadı: {e}"
    finally:
        obs.ws.close()
