# -*- coding: utf-8 -*-
"""Easter egg: adını senin koyduğun çizgi arkadaş."""
import os
import json
import random
import threading

import customtkinter as ctk

ART = {
 "aslan": r"""
    ,w8888w,
   8888888888
  888 0  0 888
  888  ^^  888
  888 \__/ 888
   8888888888
    `"8888"'
     _|  |_""",
 "tavşan": r"""
    (\_/)
    (\ /)
    ( . .)
    c(")(")0""",
 "köpek": r"""
     / \__
    (    @\___
    /         O
   /   (_____/
  /_____/   U""",
 "kedi": r"""
    /\_/\
   ( o.o )
    > ^ <
   /|   |\
  (_|   |_)0""",
 "hamam böceği": r"""
   \      /
    \_00_/
   _/8888\_
  __|8888|__
   _|8888|_
  /  \88/  \ """,
 "goril": r"""
     .-888-.
    /  0 0  \
   |  (o_o)  |
  /8\  ===  /8\
 /888'-----'888\
 (_)  |_|_|  (_)""",
}

_win = None


class Pet(ctk.CTkToplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app, self.busy, self.history = app, False, []
        self.path = os.path.join(app.data_dir, "arkadas.json")
        try:
            with open(self.path, encoding="utf-8") as f:
                self.pet = json.load(f)
            assert self.pet["tur"] in ART
        except (OSError, ValueError, KeyError, AssertionError):
            self.pet = {"tur": random.choice(list(ART)), "ad": ""}
        self.geometry("520x620")
        self.attributes("-topmost", True)
        self.art = ctk.CTkLabel(self, font=("Consolas", 18), justify="left")
        self.art.pack(pady=8)
        self.log = ctk.CTkTextbox(self, wrap="word", state="disabled")
        self.log.pack(fill="both", expand=True, padx=10)
        self.entry = ctk.CTkEntry(self)
        self.entry.pack(fill="x", padx=10, pady=6)
        self.entry.bind("<Return>", self.send)
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(pady=(0, 8))
        ctk.CTkButton(row, text="Gönder", command=self.send).pack(side="left", padx=4)
        ctk.CTkButton(row, text="Başka arkadaş", command=self.another).pack(side="left", padx=4)
        self.draw()

    def draw(self):
        name = self.pet["ad"]
        self.title(name or "Yeni arkadaş")
        self.art.configure(text=ART[self.pet["tur"]].strip("\n"))
        self.say(f"Ben {name}, seni gördüğüme sevindim!" if name
                 else f"Ben bir {self.pet['tur']}! Adımı yazıp Enter'a bas.")

    def say(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n\n")
        self.log.configure(state="disabled")
        self.log.see("end")

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.pet, f, ensure_ascii=False)

    def another(self):
        if self.busy:
            return
        self.pet = {"tur": random.choice([a for a in ART if a != self.pet["tur"]]), "ad": ""}
        self.history = []
        self.save()
        self.draw()

    def send(self, _=None):
        text = self.entry.get().strip()
        if not text or self.busy:
            return
        self.entry.delete(0, "end")
        if not self.pet["ad"]:
            self.pet["ad"] = text[:20]
            self.save()
            self.draw()
            return
        self.say("Sen: " + text)
        self.busy = True
        threading.Thread(target=self.answer, args=(text,), daemon=True).start()

    def answer(self, text):
        system = (f"Sen {self.pet['ad']} adlı sevimli bir {self.pet['tur']} karakterisin. Türkçe, kısa, neşeli ve "
                  "her yaşa uygun konuş. Yapay zekâ olduğunu sorana dürüstçe söyle.")
        try:
            msgs = [{"role": "system", "content": system}] + self.history[-6:] + [{"role": "user", "content": text}]
            a = self.app.chat_call(msgs, self.app.cfg["model"], 0.7)
            self.history += [{"role": "user", "content": text}, {"role": "assistant", "content": a}]
        except Exception:
            a = "Şu an cevap veremiyorum (internet, anahtar ya da gizlilik modu)."

        def done():
            self.busy = False
            if self.winfo_exists():
                self.say(f"{self.pet['ad']}: {a}")
        self.app.ui(done)


def show(app):
    global _win
    if _win is None or not _win.winfo_exists():
        _win = Pet(app)
    _win.lift()


def command(app, t):
    if t.strip(" .!?") in ("senin arkadaşın yok mu", "arkadaşın yok mu"):
        app.on_main(lambda: show(app))
        return "Olmaz mı, işte geliyor!"
    return None
