import csv
import subprocess
import sys
import tkinter as tk
from datetime import datetime

import pygetwindow as gw

import db
from config import INTERVAL, LOG_FILE
from narrator import name, script, sessions
from sorter import clean

SPEAK = "import sys, pyttsx3; e = pyttsx3.init(); e.setProperty('rate', 150); e.say(sys.argv[1]); e.runAndWait()"
SPEAK = "import sys, pyttsx3; e = pyttsx3.init(); e.setProperty('rate', 150); e.say(sys.argv[1]); e.runAndWait()"
BG, CARD, LINE, TEXT, MUTED = "#0f1117", "#181b24", "#272b37", "#eceef4", "#8b91a3"
ACCENT, GREEN, RED = "#7c8cff", "#3ecf8e", "#ff6b5e"
job = voice = None


def clock(seconds):
    return f"{seconds // 60}m {seconds % 60:02d}s"


def label(parent, text="", size=10, color=TEXT, bold=False, **kw):
    return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
                    font=("Segoe UI", size, "bold" if bold else "normal"), **kw)


def button(parent, text, action, color):
    return tk.Button(parent, text=text, command=action, bg=color, fg=BG, activebackground=TEXT,
                     relief="flat", bd=0, padx=14, pady=3, cursor="hand2", font=("Segoe UI", 10, "bold"))


def read():
    try:
        return [s for s in sessions() if s["title"] != "NarratOr"]
    except FileNotFoundError:
        return []


def refresh():
    data = read()
    pages = {}
    for s in data:
        page = name(s["title"])
        pages[page] = pages.get(page, 0) + s["seconds"]
    cards["Time tracked"].config(text=clock(sum(pages.values())))
    cards["Switches"].config(text=str(max(len(data) - 1, 0)))
    cards["Longest stretch"].config(text=clock(max((s["seconds"] for s in data), default=0)))

    for widget in top.winfo_children():
        widget.destroy()
    if not pages:
        label(top, "Your most used pages show up here.", color=MUTED).pack(anchor="w")
    best = max(pages.values(), default=1)
    for page, seconds in sorted(pages.items(), key=lambda p: -p[1])[:6]:
        row = tk.Frame(top, bg=CARD)
        row.pack(fill="x", pady=5)
        label(row, clock(seconds), 9, MUTED).pack(side="right")
        label(row, page[:36]).pack(anchor="w")
        track = tk.Frame(row, bg=LINE, height=4)
        track.pack(fill="x", side="bottom")
        tk.Frame(track, bg=ACCENT).place(relheight=1, relwidth=seconds / best)

    feed.config(state="normal")
    feed.delete("1.0", "end")
    for s in reversed(data):
        feed.insert("end", f"{s['time']}   {name(s['title'])}\n")
    if not data:
        feed.insert("end", "Press Start, then use your laptop as usual.")
    feed.config(state="disabled")


def tick():
    global job
    title = clean(gw.getActiveWindowTitle() or "Desktop")
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([datetime.now().strftime("%H:%M"), "-", title, INTERVAL])
    db.save(title, INTERVAL)
    refresh()
    job = root.after(INTERVAL * 1000, tick)


def stop():
    global job
    if job:
        root.after_cancel(job)
        job = None
    if voice and voice.poll() is None:
        voice.terminate()
    state.config(text="● Idle", fg=MUTED)


def start():
    stop()
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(["time", "category", "title", "seconds"])
    state.config(text="● Recording", fg=RED)
    tick()


def replay():
    global voice
    stop()
    if not read():
        return
    refresh()
    state.config(text="● Narrating", fg=GREEN)
    voice = subprocess.Popen([sys.executable, "-c", SPEAK, " ".join(script())[:8000]])


def panel(parent, title):
    frame = tk.Frame(parent, bg=CARD, padx=16, pady=14, highlightthickness=1, highlightbackground=LINE)
    label(frame, title, 11, bold=True).pack(anchor="w", pady=(0, 8))
    return frame


root = tk.Tk()
root.title("NarratOr")
root.geometry("900x600")
root.configure(bg=BG, padx=20, pady=18)

header = tk.Frame(root, bg=BG)
header.pack(fill="x")
label(header, "NarratOr", 20, bold=True).pack(side="left")
state = label(header, "● Idle", color=MUTED)
state.pack(side="left", padx=14)
for text, action, color in (("Replay", replay, ACCENT), ("Stop", stop, MUTED), ("Start", start, GREEN)):
    button(header, text, action, color).pack(side="right", padx=(8, 0))

row = tk.Frame(root, bg=BG)
row.pack(fill="x", pady=16)
cards = {}
for i, title in enumerate(("Time tracked", "Switches", "Longest stretch")):
    row.columnconfigure(i, weight=1, uniform="card")
    card = panel(row, title)
    card.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 10, 0))
    cards[title] = label(card, "0", 22, ACCENT, True)
    cards[title].pack(anchor="w")

body = tk.Frame(root, bg=BG)
body.pack(fill="both", expand=True)
body.columnconfigure((0, 1), weight=1, uniform="half")
body.rowconfigure(0, weight=1)
left = panel(body, "Timeline")
left.grid(row=0, column=0, sticky="nsew")
feed = tk.Text(left, bg=CARD, fg=TEXT, relief="flat", wrap="none", font=("Segoe UI", 10), spacing1=7, highlightthickness=0)
feed.pack(fill="both", expand=True)
right = panel(body, "Top pages")
right.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
top = tk.Frame(right, bg=CARD)
top.pack(fill="both", expand=True)
refresh()
root.mainloop()
