# -*- coding: utf-8 -*-
"""Easter egg: adını senin koyduğun çizgi arkadaş."""
import os
import json
import random
import threading

import customtkinter as ctk

import eslesme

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
STYLE = {
    'aslan': ("gururlu ve koruyucu bir lider; tok ve özgüvenli konuşursun, ara sıra 'Grrr' dersin", 'Grrr! Kral geldi.'),
    'tavşan': ('heyecanlı ve meraklı; kısa, hızlı cümleler kurar, çok soru sorarsın', 'Hop hop! Ne yapıyoruz, ne yapıyoruz?'),
    'köpek': ("sadık ve coşkulu; her şeye sevinir, ara sıra 'Hav!' dersin", 'Hav! Seni çok bekledim!'),
    'kedi': ("nazlı ve hafif iğneleyici ama sevimli; ara sıra 'Miyav' dersin", 'Miyav. Sonunda hatırladın beni.'),
    'hamam böceği': ('her şeye dayanan, pratik ve kendisiyle dalga geçen bir esprili', 'Terlik yok değil mi? Güzel.'),
    'goril': ('sakin ve bilge; ağır ağır, kısa ve düşündürücü konuşursun', 'Hmm. Hoş geldin. Otur, muz var.'),
}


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
        self.geometry("540x700")
        self.configure(fg_color="#0F1117")
        self.attributes("-topmost", True)
        top = ctk.CTkFrame(self, fg_color="transparent")
        top.pack(fill="x", padx=16, pady=(14, 6))
        self.header = ctk.CTkLabel(top, text="", font=ctk.CTkFont(size=22, weight="bold"), text_color="white")
        self.header.pack(side="left")
        ctk.CTkButton(top, text="↻ Değiştir", width=100, corner_radius=20, fg_color="#2A2F3D",
                      command=self.another).pack(side="right")
        card = ctk.CTkFrame(self, fg_color="#181C26", corner_radius=18)
        card.pack(fill="x", padx=16)
        self.art = ctk.CTkLabel(card, font=("Consolas", 17), justify="left", text_color="#8BE9C1")
        self.art.pack(pady=12)
        self.chat = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.chat.pack(fill="both", expand=True, padx=8, pady=6)
        bar = ctk.CTkFrame(self, fg_color="transparent")
        bar.pack(fill="x", padx=16, pady=(0, 14))
        self.entry = ctk.CTkEntry(bar, height=44, corner_radius=22, fg_color="#181C26", text_color="white",
                                  border_width=0)
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.entry.bind("<Return>", self.send)
        ctk.CTkButton(bar, text="➤", width=52, height=44, corner_radius=22, command=self.send).pack(side="right")
        self.draw()

    def draw(self):
        name = self.pet["ad"]
        self.title(name or "Yeni arkadaş")
        self.header.configure(text=name or "Yeni arkadaş")
        self.art.configure(text=ART[self.pet["tur"]].strip("\n"))
        for w in self.chat.winfo_children():
            w.destroy()
        self.say(f"Ben {name}. {STYLE[self.pet['tur']][1]}" if name
                 else f"Ben bir {self.pet['tur']}! Adımı yazıp Enter'a bas.")

    def say(self, text):
        mine = text.startswith("Sen: ")
        prefix = "Sen: " if mine else f"{self.pet['ad']}: "
        ctk.CTkLabel(self.chat, text=text.removeprefix(prefix), wraplength=360, justify="left", corner_radius=16,
                     fg_color="#4F6BED" if mine else "#232836", text_color="white",
                     font=ctk.CTkFont(size=15)).pack(anchor="e" if mine else "w", pady=4, padx=4, ipadx=8, ipady=6)
        self.after(50, lambda: self.chat._parent_canvas.yview_moveto(1.0))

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
        system = (f"Sen {self.pet['ad']} adlı sevimli bir {self.pet['tur']} karakterisin. Kişiliğin: {STYLE[self.pet['tur']][0]}. Türkçe, kısa ve "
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
    if eslesme.friend(t):
        app.on_main(lambda: show(app))
        return "Olmaz mı, işte geliyor!"
    return None
