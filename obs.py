"""OBS kontrolü (OBS 28+ içindeki WebSocket sunucusu)."""
import base64
import hashlib
import json
import os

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
