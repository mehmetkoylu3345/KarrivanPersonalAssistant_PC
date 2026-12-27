"""Her zaman üstte duran küçük asistan penceresi ve komut çubuğu (Ctrl+Alt+K)."""
import threading

import customtkinter as ctk


class Mini(ctk.CTkToplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("Karrivan")
        w, h = 420, 190
        self.geometry(f"{w}x{h}+{self.winfo_screenwidth() - w - 24}+{self.winfo_screenheight() - h - 90}")
        self.attributes("-topmost", True)
        self.resizable(False, False)
        self.reply = ctk.CTkTextbox(self, height=96, wrap="word", corner_radius=12)
        self.reply.pack(fill="x", padx=10, pady=(10, 6))
        self.reply.configure(state="disabled")
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(fill="x", padx=10)
        self.entry = ctk.CTkEntry(row, placeholder_text="Komut yaz, Enter", height=36)
        self.entry.pack(side="left", fill="x", expand=True)
        ctk.CTkButton(row, text="🎤", width=42, height=36, command=app.toggle_record).pack(side="left", padx=(6, 0))
        ctk.CTkLabel(self, text="Esc: gizle  •  Ctrl+Alt+K: aç/kapat", font=ctk.CTkFont(size=11)).pack(pady=(4, 0))
        self.entry.bind("<Return>", self.send)
        self.bind("<Escape>", lambda e: self.withdraw())
        self.protocol("WM_DELETE_WINDOW", self.withdraw)

    def send(self, _=None):
        text = self.entry.get().strip()
        if text:
            self.entry.delete(0, "end")
            self.app.add_msg("Sen", text)
            threading.Thread(target=self.app.process, args=(text,), daemon=True).start()

    def show_reply(self, who, text):
        self.reply.configure(state="normal")
        self.reply.delete("1.0", "end")
        self.reply.insert("end", f"{who}: {text}")
        self.reply.configure(state="disabled")

    def open(self):
        self.deiconify()
        self.lift()
        self.after(50, self.entry.focus_force)


def mini(app):
    w = getattr(app, "_mini", None)
    if w is None or not w.winfo_exists():
        w = app._mini = Mini(app)
        w.withdraw()
    return w


def toggle(app):
    w = mini(app)
    if w.state() == "withdrawn":
        w.open()
    else:
        w.withdraw()


def mirror(app, who, text):
    w = getattr(app, "_mini", None)
    if w is not None and w.winfo_exists() and who != "Sen":
        w.show_reply(who, text)
