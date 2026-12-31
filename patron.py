# -*- coding: utf-8 -*-
"""Easter egg: "dur" denene kadar akan PATRON yazıları (en fazla 1 dakika)."""
import tkinter as tk

_win = None
COLORS = ("yellow", "cyan", "magenta", "lime", "white")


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
    items = [canvas.create_text((i * 7 % 5 + 1) * width / 6, i * height / 10, text="👑 PATRON 👑",
                                fill=COLORS[i % 5], font=("Segoe UI", 44, "bold")) for i in range(14)]
    canvas.create_text(width / 2, height - 30, text='Durdurmak için "dur" yaz, Esc\'ye bas ya da dokun',
                       fill="gray", font=("Segoe UI", 16))
    typed = []

    def key(e):
        typed.append(e.char.lower())
        if e.keysym == "Escape" or "".join(typed[-3:]) == "dur":
            win.destroy()

    def move():
        if not win.winfo_exists():
            return
        for item in items:
            canvas.move(item, 0, -3)
            if canvas.coords(item)[1] < -40:
                canvas.move(item, 0, 14 * height / 10)
        win.after(30, move)

    win.bind("<Key>", key)
    canvas.bind("<Button-1>", lambda e: win.destroy())
    win.after(60000, lambda: win.winfo_exists() and win.destroy())
    win.after(100, win.focus_force)
    move()


def command(app, t):
    if t.strip(" .!?") == "bana geliştiricini söyle":
        app.on_main(lambda: show(app))
        return "Patron!"
    if t.strip(" .!?") == "dur" and _win is not None:
        closed = app.on_main(lambda: bool(_win.winfo_exists()) and (_win.destroy() or True))
        if closed:
            return "Patron konuştu, ben sustum."
    return None
