# -*- coding: utf-8 -*-
"""Kişi ve meslek modları. Listeler yalnızca bu bilgisayarda tutulur."""
import os
import io
import re
import csv
import sys
import json
import time
import base64
import threading
import webbrowser
from urllib.parse import quote
from tkinter import filedialog, messagebox

import customtkinter as ctk
import pyperclip

import ekran
import gizlilik

NAMES = ["👴 Büyük yazı", "👁 Görme desteği", "🏪 Esnaf", "🔧 Saha ustası", "🎓 Öğrenci", "🧾 Ofis", "🏠 Aile"]
_win = None


def amount(line):
    """Satırdaki son sayı: "1.250", "99,5", "-100"."""
    found = re.findall(r"-?\d[\d.,]*", line)
    if not found:
        return 0.0
    text = re.sub(r"\.(?=\d{3})", "", found[-1]).replace(",", ".").rstrip(".")
    try:
        return float(text)
    except ValueError:
        return 0.0


def _file(app):
    return os.path.join(app.data_dir, "modlar.json")


def load(app):
    try:
        with open(_file(app), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save(app, data):
    with open(_file(app), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)


class Window(ctk.CTkToplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("Karrivan · Modlar")
        self.geometry("760x640")
        self.attributes("-topmost", True)
        self.frame = ctk.CTkScrollableFrame(self)
        self.frame.pack(fill="both", expand=True)
        self.draw()

    def clear(self):
        for w in self.frame.winfo_children():
            w.destroy()

    def button(self, label, command, parent=None):
        big = load(self.app).get("mode") in (0, 1)
        b = ctk.CTkButton(parent or self.frame, text=label, command=command, height=80 if big else 46,
                          font=ctk.CTkFont(size=28 if big else 17))
        b.pack(fill="x", padx=12, pady=5)
        return b

    def choose(self, mode):
        d = load(self.app)
        d["mode"] = mode
        save(self.app, d)
        self.draw()

    def draw(self):
        self.clear()
        mode = load(self.app).get("mode")
        if mode is None:
            for i, name in enumerate(NAMES):
                self.button(name, lambda i=i: self.choose(i))
            return
        self.title("Karrivan · " + NAMES[mode])
        b, lst = self.button, lambda *a, **k: lambda: self.show_list(*a, **k)
        read = "Görüntüdeki yazıyı aynen oku."
        if mode in (0, 1):
            b("🔊 Ekranı sesli oku", lambda: self.screen(read))
            b("🖼 Resim dosyasını oku", lambda: self.image(read))
            b("📋 Kopyaladığımı oku", lambda: self.say(pyperclip.paste()))
        if mode == 1:
            b("👀 Ekranda ne var?", lambda: self.screen("Ekranda ne olduğunu kısaca anlat."))
        if mode == 0:
            b("💊 İlaç ve saatleri", lst("ilac", "Tansiyon ilacı 09:00"))
        elif mode == 2:
            b("📒 Veresiye", lst("veresiye", "Ali 250   (ödeme: Ali -100)", total=True))
            b("📦 Stok", lst("stok", "Un 5 çuval"))
            b("💬 Ödeme hatırlatma metnini kopyala", lambda: self.copy(
                "Merhaba, hesabınızda ödenmemiş bakiye görünüyor. Uygun olduğunuzda uğrayabilir misiniz?"))
        elif mode == 3:
            b("📋 İş listesi", lst("is", "Ahmet Bey, kombi, Cuma"))
            b("🗺 Adresler", lst("adres", "Mahalle, sokak, ilçe", maps=True))
            b("📷 Fotoğraftan iş notu", lambda: self.image("Arızayı ya da işi kısa bir iş notu olarak yaz."))
        elif mode == 4:
            b("🗓 Ders programı", lst("program", "Pazartesi 09:00 Matematik"))
            b("⏳ Sınavlar", lst("sinav", "Fizik 15.01"))
            b("🃏 Bilgi kartları", lst("kart", "Başkent = Ankara", cards=True))
            b("⏱ 25 dk odak sayacı", self.focus_timer)
        elif mode == 5:
            b("💰 Giderler", lst("gider", "Yemek 180", total=True))
            b("🧾 Fiş resmini oku", lambda: self.image("Fişten tarih, satıcı ve toplam tutarı yaz."))
        elif mode == 6:
            b("🛒 Alışveriş listesi", lst("alisveris", "Ekmek"))
            b("✅ Görev paylaşımı", lst("gorev", "Çöp: Ayşe"))
        b("🔁 Mod değiştir", lambda: self.choose(None))

    # ---------- listeler ----------
    def show_list(self, key, hint, total=False, cards=False, maps=False):
        self.clear()
        items = load(self.app).get(key, [])

        def store():
            d = load(self.app)
            d[key] = items
            save(self.app, d)
            self.show_list(key, hint, total, cards, maps)

        entry = ctk.CTkEntry(self.frame, placeholder_text=hint, height=42, font=ctk.CTkFont(size=18))
        entry.pack(fill="x", padx=12, pady=6)

        def add(_=None):
            text = entry.get().strip()
            if text:
                items.append(text)
                store()
        entry.bind("<Return>", add)
        self.button("Ekle", add)
        if total:
            ctk.CTkLabel(self.frame, text=f"Toplam: {sum(map(amount, items)):.2f} TL",
                         font=ctk.CTkFont(size=22, weight="bold")).pack(pady=4)
        for i, item in enumerate(items):
            row = ctk.CTkFrame(self.frame)
            row.pack(fill="x", padx=12, pady=3)
            front = item.split("=")[0].strip() if cards else item
            ctk.CTkLabel(row, text=front, font=ctk.CTkFont(size=18), wraplength=440, justify="left").pack(side="left", padx=8)

            def remove(i=i):
                items.pop(i)
                store()
            ctk.CTkButton(row, text="Sil", width=56, command=remove).pack(side="right", padx=4, pady=4)
            if cards:
                answer = item.split("=", 1)[1].strip() if "=" in item else "Cevap yok"
                ctk.CTkButton(row, text="Cevap", width=70,
                              command=lambda a=answer: messagebox.showinfo("Cevap", a, parent=self)).pack(side="right")
            if maps:
                ctk.CTkButton(row, text="Harita", width=70, command=lambda a=item: webbrowser.open(
                    "https://www.google.com/maps/search/?api=1&query=" + quote(a))).pack(side="right")
        self.button("📋 Listeyi kopyala", lambda: self.copy("\n".join(items)))
        if total:
            self.button("💾 Excel için CSV kaydet", lambda: self.export(items))
        self.button("◀ Geri", self.draw)

    def copy(self, text):
        pyperclip.copy(text)
        messagebox.showinfo("Karrivan", "Panoya kopyalandı.", parent=self)

    def export(self, items):
        path = filedialog.asksaveasfilename(parent=self, defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["Açıklama", "Tutar"])
            for line in items:
                # = + - @ ile başlayan metin Excel'de formül sayılmasın
                safe = "'" + line if line[:1] in "=+-@" else line
                w.writerow([safe, f"{amount(line):.2f}".replace(".", ",")])

    # ---------- ses, ekran, resim ----------
    def say(self, text):
        main = sys.modules[type(self.app).__module__]
        if text:
            threading.Thread(target=lambda: main.speak(text[:3000], self.app.cfg.get("tts_rate", 0)), daemon=True).start()

    def answer(self, work):
        def run():
            try:
                text = work()
            except Exception as e:
                text = f"Yapılamadı: {e}"

            def done():
                self.app.add_msg("Karrivan", text)
                if load(self.app).get("mode") in (0, 1):
                    self.say(text)
                if self.winfo_exists():
                    messagebox.showinfo("Karrivan", text, parent=self)
            self.app.ui(done)
        threading.Thread(target=run, daemon=True).start()

    def screen(self, question):
        if messagebox.askyesno("Karrivan", "Ekran görüntüsü yapay zekâ servisine gönderilsin mi?", parent=self):
            self.answer(lambda: ekran.ask(self.app, ekran.capture(self.app, self), question))

    def image(self, question):
        path = filedialog.askopenfilename(parent=self, filetypes=[("Resim", "*.jpg *.jpeg *.png")])
        if not path or not messagebox.askyesno("Karrivan", "Resim yapay zekâ servisine gönderilsin mi?", parent=self):
            return

        def work():
            from PIL import Image, ImageOps
            with Image.open(path) as src:
                img = ImageOps.exif_transpose(src).convert("RGB")
            img.thumbnail((1920, 1920))
            out = io.BytesIO()
            img.save(out, "JPEG", quality=85)
            return ekran.ask(self.app, base64.b64encode(out.getvalue()).decode(), question)
        self.answer(work)

    def focus_timer(self):
        end = time.time() + 25 * 60
        self.clear()
        label = ctk.CTkLabel(self.frame, text="", font=ctk.CTkFont(size=80, weight="bold"))
        label.pack(pady=60)
        self.button("◀ Geri", self.draw)

        def tick():
            if not label.winfo_exists():
                return
            left = max(0, int(end - time.time()))
            label.configure(text=f"{left // 60:02d}:{left % 60:02d}")
            if left:
                self.after(500, tick)
            else:
                self.bell()
                messagebox.showinfo("Karrivan", "25 dakika doldu, mola ver.", parent=self)
        tick()


def open_window(app):
    global _win
    if gizlilik._state["shield"] or gizlilik._streaming():
        app.add_msg("Sistem", "Yayın kalkanı açık: listeler ekranda görünebileceği için modları açmadım.")
        return
    if _win is None or not _win.winfo_exists():
        _win = Window(app)
    _win.lift()


def button(app):
    import okul
    if okul.active(app):
        app.add_msg("Sistem", okul.BLOCKED)
        return
    open_window(app)


def command(app, t):
    if t in ("modlar", "mod seç"):
        app.on_main(lambda: open_window(app))
        return "Modlar penceresi."
    return None
