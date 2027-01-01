# -*- coding: utf-8 -*-
"""Easter egg: adını senin koyduğun çizgi arkadaş."""
import os
import re
import math
import time
import tkinter as tk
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

SHAPES = {
    'aslan': [('p', [136, 160, 172, 140, 182, 108, 170, 108, 158, 134, 132, 146], '#D89A3D', 1), ('o', [164, 92, 188, 118], '#8A4B14', 1), ('o', [58, 92, 142, 182], '#E9AE4E', 0), ('o', [76, 112, 124, 174], '#F7D99A', 0), ('o', [56, 164, 90, 190], '#E9AE4E', 0), ('o', [110, 164, 144, 190], '#E9AE4E', 0), ('o', [48, 108, 70, 150], '#E9AE4E', 0), ('o', [130, 108, 152, 150], '#E9AE4E', 0), ('o', [38, 8, 162, 126], '#9A5518', 0), ('o', [54, 12, 80, 38], '#E9AE4E', 0), ('o', [120, 12, 146, 38], '#E9AE4E', 0), ('o', [54, 22, 146, 108], '#E9AE4E', 0), ('o', [76, 68, 124, 100], '#F7D99A', 0), ('o', [81, 56, 91, 68], '#1B1B1F', 2), ('o', [109, 56, 119, 68], '#1B1B1F', 2), ('o', [84, 58, 87, 61], '#FFFFFF', 2), ('o', [112, 58, 115, 61], '#FFFFFF', 2), ('p', [94, 74, 106, 74, 100, 80], '#1B1B1F', 0), ('l', [100, 80, 100, 85], '#1B1B1F', 0), ('l', [92, 83, 100, 88], '#1B1B1F', 0), ('l', [100, 88, 108, 83], '#1B1B1F', 0)],
    'tavşan': [('o', [132, 142, 166, 176], '#FFFFFF', 1), ('o', [66, -8, 92, 60], '#D9D9E0', 0), ('o', [108, -8, 134, 60], '#D9D9E0', 0), ('o', [73, 2, 85, 48], '#F4A9B8', 0), ('o', [115, 2, 127, 48], '#F4A9B8', 0), ('o', [58, 92, 142, 182], '#D9D9E0', 0), ('o', [76, 112, 124, 174], '#FFFFFF', 0), ('o', [56, 164, 90, 190], '#D9D9E0', 0), ('o', [110, 164, 144, 190], '#D9D9E0', 0), ('o', [48, 108, 70, 150], '#D9D9E0', 0), ('o', [130, 108, 152, 150], '#D9D9E0', 0), ('o', [54, 22, 146, 108], '#D9D9E0', 0), ('o', [76, 68, 124, 100], '#FFFFFF', 0), ('o', [81, 56, 91, 68], '#1B1B1F', 2), ('o', [109, 56, 119, 68], '#1B1B1F', 2), ('o', [84, 58, 87, 61], '#FFFFFF', 2), ('o', [112, 58, 115, 61], '#FFFFFF', 2), ('p', [94, 74, 106, 74, 100, 80], '#1B1B1F', 0), ('l', [100, 80, 100, 85], '#1B1B1F', 0), ('l', [92, 83, 100, 88], '#1B1B1F', 0), ('l', [100, 88, 108, 83], '#1B1B1F', 0), ('p', [96, 88, 104, 88, 104, 95, 96, 95], '#FFFFFF', 0)],
    'köpek': [('p', [136, 160, 172, 140, 182, 108, 170, 108, 158, 134, 132, 146], '#B9793F', 1), ('o', [164, 92, 188, 118], '#F3E1C4', 1), ('o', [58, 92, 142, 182], '#C98B4F', 0), ('o', [76, 112, 124, 174], '#F3E1C4', 0), ('o', [56, 164, 90, 190], '#C98B4F', 0), ('o', [110, 164, 144, 190], '#C98B4F', 0), ('o', [48, 108, 70, 150], '#C98B4F', 0), ('o', [130, 108, 152, 150], '#C98B4F', 0), ('o', [54, 22, 146, 108], '#C98B4F', 0), ('o', [34, 28, 66, 92], '#7A4A22', 0), ('o', [134, 28, 166, 92], '#7A4A22', 0), ('o', [72, 64, 128, 102], '#F3E1C4', 0), ('o', [81, 52, 91, 64], '#1B1B1F', 2), ('o', [109, 52, 119, 64], '#1B1B1F', 2), ('o', [84, 54, 87, 57], '#FFFFFF', 2), ('o', [112, 54, 115, 57], '#FFFFFF', 2), ('p', [94, 72, 106, 72, 100, 78], '#1B1B1F', 0), ('l', [100, 78, 100, 83], '#1B1B1F', 0), ('l', [92, 81, 100, 86], '#1B1B1F', 0), ('l', [100, 86, 108, 81], '#1B1B1F', 0), ('o', [94, 88, 106, 104], '#F06C7E', 0)],
    'kedi': [('p', [136, 160, 172, 140, 182, 108, 170, 108, 158, 134, 132, 146], '#6F7482', 1), ('o', [164, 92, 188, 118], '#D9DCE5', 1), ('o', [58, 92, 142, 182], '#7D8294', 0), ('o', [76, 112, 124, 174], '#D9DCE5', 0), ('o', [56, 164, 90, 190], '#7D8294', 0), ('o', [110, 164, 144, 190], '#7D8294', 0), ('o', [48, 108, 70, 150], '#7D8294', 0), ('o', [130, 108, 152, 150], '#7D8294', 0), ('p', [58, 52, 60, 6, 94, 28], '#7D8294', 0), ('p', [142, 52, 140, 6, 106, 28], '#7D8294', 0), ('p', [66, 38, 68, 18, 84, 29], '#F4A9B8', 0), ('p', [134, 38, 132, 18, 116, 29], '#F4A9B8', 0), ('o', [54, 22, 146, 108], '#7D8294', 0), ('o', [81, 56, 91, 68], '#1B1B1F', 2), ('o', [109, 56, 119, 68], '#1B1B1F', 2), ('o', [84, 58, 87, 61], '#FFFFFF', 2), ('o', [112, 58, 115, 61], '#FFFFFF', 2), ('p', [94, 74, 106, 74, 100, 80], '#1B1B1F', 0), ('l', [100, 80, 100, 85], '#1B1B1F', 0), ('l', [92, 83, 100, 88], '#1B1B1F', 0), ('l', [100, 88, 108, 83], '#1B1B1F', 0), ('l', [76, 76, 38, 70], '#EDEDF2', 0), ('l', [76, 82, 40, 88], '#EDEDF2', 0), ('l', [124, 76, 162, 70], '#EDEDF2', 0), ('l', [124, 82, 160, 88], '#EDEDF2', 0)],
    'hamam böceği': [('l', [82, 30, 48, 0], '#C77B3A', 1), ('l', [118, 30, 152, 0], '#C77B3A', 1), ('l', [68, 116, 30, 96], '#C77B3A', 0), ('l', [64, 140, 24, 146], '#C77B3A', 0), ('l', [72, 164, 40, 194], '#C77B3A', 0), ('l', [132, 116, 170, 96], '#C77B3A', 0), ('l', [136, 140, 176, 146], '#C77B3A', 0), ('l', [128, 164, 160, 194], '#C77B3A', 0), ('o', [58, 70, 142, 188], '#8A4B22', 0), ('l', [100, 108, 100, 184], '#5A2E12', 0), ('o', [66, 24, 134, 92], '#A45F2E', 0), ('o', [82, 48, 92, 60], '#1B1B1F', 2), ('o', [108, 48, 118, 60], '#1B1B1F', 2), ('o', [85, 50, 88, 53], '#FFFFFF', 2), ('o', [111, 50, 114, 53], '#FFFFFF', 2), ('p', [94, 68, 106, 68, 100, 74], '#1B1B1F', 0), ('l', [100, 74, 100, 79], '#1B1B1F', 0), ('l', [92, 77, 100, 82], '#1B1B1F', 0), ('l', [100, 82, 108, 77], '#1B1B1F', 0)],
    'goril': [('o', [46, 96, 154, 184], '#3B3B44', 0), ('o', [72, 108, 128, 166], '#77737C', 0), ('o', [26, 96, 62, 184], '#31313A', 0), ('o', [138, 96, 174, 184], '#31313A', 0), ('o', [62, 164, 96, 192], '#31313A', 0), ('o', [104, 164, 138, 192], '#31313A', 0), ('o', [44, 44, 64, 72], '#77737C', 0), ('o', [136, 44, 156, 72], '#77737C', 0), ('o', [54, 22, 146, 108], '#3B3B44', 0), ('o', [68, 44, 132, 78], '#A39B9B', 0), ('o', [72, 62, 128, 104], '#A39B9B', 0), ('o', [82, 54, 92, 66], '#1B1B1F', 2), ('o', [108, 54, 118, 66], '#1B1B1F', 2), ('o', [85, 56, 88, 59], '#FFFFFF', 2), ('o', [111, 56, 114, 59], '#FFFFFF', 2), ('p', [94, 76, 106, 76, 100, 82], '#1B1B1F', 0), ('l', [100, 82, 100, 87], '#1B1B1F', 0), ('l', [92, 85, 100, 90], '#1B1B1F', 0), ('l', [100, 90, 108, 85], '#1B1B1F', 0)],
}


def mood_of(text):
    t = text.lower()
    tag = re.search(r"\[(mutlu|üzgün|şaşkın|sevgi|düşünceli)\]", t)
    if tag:
        return tag[1]
    for mood, words in (("üzgün", "üzgün|üzül|kötü|ağla|maalesef"), ("sevgi", "seviyorum|seni sev|canım|❤"),
                        ("şaşkın", "vay|inanamıyorum|gerçekten mi"), ("düşünceli", r"\?|hmm")):
        if re.search(words, t):
            return mood
    return "mutlu"


_win = None
STYLE = {
    'aslan': ("gururlu ve koruyucu bir lider; tok ve özgüvenli konuşursun, ara sıra 'Grrr' dersin", 'Grrr! Kral geldi.'),
    'tavşan': ('heyecanlı ve meraklı; kısa, hızlı cümleler kurar, çok soru sorarsın', 'Hop hop! Ne yapıyoruz, ne yapıyoruz?'),
    'köpek': ("sadık ve coşkulu; her şeye sevinir, ara sıra 'Hav!' dersin", 'Hav! Seni çok bekledim!'),
    'kedi': ("nazlı ve hafif iğneleyici ama sevimli; ara sıra 'Miyav' dersin", 'Miyav. Sonunda hatırladın beni.'),
    'hamam böceği': ('her şeye dayanan, pratik ve kendisiyle dalga geçen bir esprili', 'Terlik yok değil mi? Güzel.'),
    'goril': ('sakin ve bilge; ağır ağır, kısa ve düşündürücü konuşursun', 'Hmm. Hoş geldin. Otur, muz var.'),
}


def paint(c, tur, mood, t, k, ox, oy):
    now = time.time()
    m = mood if t < 2.4 else ""
    dx, dy = 0.0, math.sin(now * 2.2) * 2
    if m in ("mutlu", "sevgi"):
        dy = -abs(math.sin(t * 7)) * 20
    elif m == "üzgün":
        dy = 10
    elif m == "şaşkın":
        dx = math.sin(t * 30) * 7
    elif m == "düşünceli":
        dx = math.sin(t * 3) * 10
    blink = now % 3.5 < 0.14 or m == "sevgi"
    wag = math.sin(now * (14 if m == "mutlu" else 3.3)) * 6
    c.delete("all")
    for kind, p, color, group in SHAPES[tur]:
        pts = []
        for i in range(0, len(p), 2):
            x, y = p[i] + dx + (wag if group == 1 else 0), p[i + 1]
            if group == 2 and blink:
                y = p[1] + 5 + (y - p[1] - 5) * 0.15
            pts += [x * k + ox, (y + dy) * k + oy]
        if kind == "o":
            c.create_oval(*pts, fill=color, outline="")
        elif kind == "p":
            c.create_polygon(*pts, fill=color, outline="")
        else:
            c.create_line(*pts, fill=color, width=5 * k if group == 1 or color == "#C77B3A" else 2.5 * k, capstyle="round")
    sign = {"sevgi": "❤", "şaşkın": "!", "düşünceli": "…", "üzgün": "💧"}.get(m)
    if sign:
        c.create_text(186 * k + ox, (30 - t * 6) * k + oy, text=sign, fill="#FF6B81", font=("Segoe UI", int(22 * k), "bold"))


def load(app):
    try:
        with open(os.path.join(app.data_dir, "arkadas.json"), encoding="utf-8") as f:
            pet = json.load(f)
        return pet if pet.get("tur") in SHAPES else None
    except (OSError, ValueError, AttributeError):
        return None


def _hidden(app):
    return os.path.join(app.data_dir, "arkadas_gizli")


class Buddy(ctk.CTkFrame):
    """Mesaj kutusunun üstünde duran küçük yoldaş."""

    def __init__(self, app, before):
        super().__init__(app, fg_color="transparent")
        self.app, self.before, self.mood, self.since, self.pet = app, before, "mutlu", time.time(), None
        dark = ctk.get_appearance_mode() == "Dark"
        self.canvas = tk.Canvas(self, width=110, height=104, highlightthickness=0, bg="#242424" if dark else "#ebebeb")
        self.canvas.pack(side="left")
        self.bubble = ctk.CTkLabel(self, text="", anchor="w")
        self.bubble.pack(side="left", padx=8)
        self.canvas.bind("<Button-1>", lambda e: show(app))
        self.refresh()
        self.animate()

    def refresh(self):
        pet = None if os.path.exists(_hidden(self.app)) else load(self.app)
        if pet and not self.pet:
            self.pack(fill="x", padx=10, before=self.before)
            self.bubble.configure(text=pet["ad"] or "Bana bir ad ver")
        elif not pet:
            self.pack_forget()
        self.pet = pet

    def hear(self, who, text):
        if not self.pet:
            return
        mood = "düşünceli" if who == "Sen" else mood_of(text)
        self.mood, self.since = mood, time.time()
        line = {"mutlu": "Güzel!", "üzgün": "Ah, canın sağ olsun.", "şaşkın": "Vay!", "sevgi": "❤",
                "düşünceli": "Hmm…"}[mood]
        self.bubble.configure(text=f"{self.pet['ad']}: {line}" if self.pet["ad"] else line)

    def animate(self):
        if not self.winfo_exists():
            return
        if int(time.time() * 20) % 20 == 0:
            self.refresh()
        if self.pet:
            paint(self.canvas, self.pet["tur"], self.mood, time.time() - self.since, 0.46, 9, 6)
        self.after(50, self.animate)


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
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(self.pet, f)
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
        self.mood, self.since = "mutlu", time.time()
        self.art = tk.Canvas(card, width=300, height=270, bg="#181C26", highlightthickness=0)
        self.art.pack(pady=6)
        self.art.bind("<Button-1>", lambda e: self.react("sevgi"))
        self.animate()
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
        self.react("mutlu")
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

    def react(self, mood):
        self.mood, self.since = mood, time.time()

    def animate(self):
        if not self.winfo_exists():
            return
        paint(self.art, self.pet["tur"], self.mood, time.time() - self.since, 1.25, 25, 24)
        self.after(40, self.animate)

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
        self.react("düşünceli")
        self.busy = True
        threading.Thread(target=self.answer, args=(text,), daemon=True).start()

    def answer(self, text):
        system = (f"Sen {self.pet['ad']} adlı sevimli bir {self.pet['tur']} karakterisin. Kişiliğin: {STYLE[self.pet['tur']][0]}. Türkçe, kısa ve "
                  "her yaşa uygun konuş. Yapay zekâ olduğunu sorana dürüstçe söyle. Cevabına duygunu gösteren tek bir etiketle başla: [mutlu], [üzgün], [şaşkın], [sevgi] ya da [düşünceli].")
        try:
            msgs = [{"role": "system", "content": system}] + self.history[-6:] + [{"role": "user", "content": text}]
            a = self.app.chat_call(msgs, self.app.cfg["model"], 0.7)
            self.history += [{"role": "user", "content": text}, {"role": "assistant", "content": a}]
        except Exception:
            a = "Şu an cevap veremiyorum (internet, anahtar ya da gizlilik modu)."

        def done():
            self.busy = False
            if self.winfo_exists():
                self.react(mood_of(a))
                self.say(f"{self.pet['ad']}: " + re.sub(r"^\s*\[[^\]]*\]\s*", "", a))
        self.app.ui(done)


def show(app):
    global _win
    if os.path.exists(_hidden(app)):
        os.remove(_hidden(app))
    if _win is None or not _win.winfo_exists():
        _win = Pet(app)
    _win.lift()


def command(app, t):
    if t.strip(" .!") == "arkadaşını gizle":
        open(_hidden(app), "w").close()
        return "Arkadaşın saklandı. “arkadaşını göster” dersen döner."
    if eslesme.friend(t):
        app.on_main(lambda: show(app))
        return "Olmaz mı, işte geliyor!"
    return None
