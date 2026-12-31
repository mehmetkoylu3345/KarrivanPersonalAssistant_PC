# -*- coding: utf-8 -*-
"""Easter egg: "dur" denene kadar akan PATRON yazıları (en fazla 1 dakika)."""
import random
import tkinter as tk

import eslesme

_win = None
GOLD = "#D4AF37"


def show(app):
    global _win
    if _win is not None and _win.winfo_exists():
        _win.lift()
        return
    _win = win = tk.Toplevel(app)
    win.attributes("-fullscreen", True)
    win.attributes("-topmost", True)
    win.configure(bg="black")
    width, height = win.winfo_screenwidth(), win.winfo_screenheight()
    canvas = tk.Canvas(win, bg="black", highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    dots = [canvas.create_oval(0, 0, 4 + i % 4, 4 + i % 4, fill=GOLD if i % 3 else "#8C7222", outline="")
            for i in range(40)]
    for i, dot in enumerate(dots):
        canvas.move(dot, (i * 61 % 100) * width / 100, (i * 137 % 1000) * height / 1000)
    for y, text, font, color in ((0.30, "👑", ("Segoe UI Emoji", 90), GOLD),
                                 (0.48, "P A T R O N", ("Georgia", 84, "bold"), "#F3D675"),
                                 (0.60, "KARRIVAN’IN GELİŞTİRİCİSİ", ("Segoe UI", 20), GOLD),
                                 (0.94, 'Kapatmak için dokun, Esc\'ye bas ya da "dur" yaz', ("Segoe UI", 14), "gray")):
        canvas.create_text(width / 2, height * y, text=text, font=font, fill=color)
    canvas.create_line(width * 0.35, height * 0.56, width * 0.65, height * 0.56, fill=GOLD, width=2)
    mood, line = random.choice([
        ('Babacan patron', 'Evladım, yoruldun mu? Bir çay iç.'),
        ('Ciddi patron', 'Toplantı beş dakikaya. Geç kalma.'),
        ('Havalı patron', 'Ben kod yazmam, efsane yazarım.'),
        ('Esprili patron', 'Zam mı? O komutu henüz öğrenmedim.'),
    ])
    canvas.create_text(width / 2, height * 0.70, text=line, font=("Segoe UI", 28, "italic"), fill="white")
    canvas.create_text(width / 2, height * 0.76, text="— " + mood, font=("Segoe UI", 16), fill=GOLD)
    typed = []

    def key(e):
        typed.append(e.char.lower())
        if e.keysym == "Escape" or "".join(typed[-3:]) == "dur":
            win.destroy()

    def move():
        if not win.winfo_exists():
            return
        for dot in dots:
            canvas.move(dot, 0, -1)
            if canvas.coords(dot)[3] < 0:
                canvas.move(dot, 0, height)
        win.after(30, move)

    win.bind("<Key>", key)
    canvas.bind("<Button-1>", lambda e: win.destroy())
    win.after(60000, lambda: win.winfo_exists() and win.destroy())
    win.after(100, win.focus_force)
    move()


def command(app, t):
    if eslesme.boss(t):
        app.on_main(lambda: show(app))
        return "Patron!"
    if t.strip(" .!?") == "dur" and _win is not None:
        closed = app.on_main(lambda: bool(_win.winfo_exists()) and (_win.destroy() or True))
        if closed:
            return "Patron konuştu, ben sustum."
    return None
