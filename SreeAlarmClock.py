
import tkinter as tk
from tkinter import messagebox
import datetime
import winsound
import os
import threading

# ==========================================
# SREE ALARM CLOCK - SCI-FI PRO 3.0
# ==========================================

root = tk.Tk()
root.title("SREE ALARM CLOCK | SCI-FI PRO")
root.geometry("560x650")
root.resizable(False, False)
root.configure(bg="#050D1B")

# Colours
BG = "#050D1B"
PANEL = "#0C1B30"
PANEL2 = "#102640"
CYAN = "#00E5FF"
BLUE = "#168BFF"
WHITE = "#EAF8FF"
MUTED = "#7899B5"
GREEN = "#00F5A0"
RED = "#FF4568"

# Alarm variables
alarm_time = None
alarm_running = False
ringing = False
playback_stop = None

# Audio files
folder = os.path.dirname(os.path.abspath(__file__))

sound_file = os.path.join(folder, "sound.wav")
voice_file = os.path.join(folder, "SreeAlarmVoice.wav")


# ==========================================
# STOP AUDIO
# ==========================================

def stop_audio():
      winsound.PlaySound(None, winsound.SND_PURGE)


# ==========================================
# CLOCK UPDATE
# ==========================================

def update_clock():
    now = datetime.datetime.now()

    clock_label.config(text=now.strftime("%H:%M:%S"))

    date_label.config(
        text=now.strftime("%A  |  %d %B %Y")
    )

    if alarm_running and alarm_time and now >= alarm_time:
        start_alarm()

    root.after(250, update_clock)


# ==========================================
# VOICE + MUSIC
# ==========================================

def play_alarm_audio():
    if os.path.exists(voice_file):
        winsound.PlaySound(
            voice_file,
            winsound.SND_FILENAME | winsound.SND_ASYNC
        )

    root.after(4000, play_alarm_music)


def play_alarm_music():
    if ringing and os.path.exists(sound_file):
        winsound.PlaySound(
            sound_file,
            winsound.SND_FILENAME |
            winsound.SND_ASYNC |
            winsound.SND_LOOP
        )

# ==========================================
# START ALARM
# ==========================================

def start_alarm():
    global alarm_running, ringing

    alarm_running = False
    ringing = True

    status_label.config(
        text="ALARM RINGING! WAKE UP!",
        fg=RED
    )

    stop_button.config(state="normal")
    snooze_button.config(state="normal")

    play_alarm_audio()

# ==========================================
# SET ALARM
# ==========================================

def set_alarm():
    global alarm_time, alarm_running, ringing

    now = datetime.datetime.now()

    selected = now.replace(
        hour=int(hour_var.get()),
        minute=int(minute_var.get()),
        second=int(second_var.get()),
        microsecond=0
    )

    if selected <= now:
        messagebox.showwarning(
            "Invalid Time",
            "Please select a future time."
        )
        return

    stop_audio()

    alarm_time = selected
    alarm_running = True
    ringing = False

    stop_button.config(state="disabled")
    snooze_button.config(state="disabled")

    status_label.config(
        text="ALARM ACTIVE  |  " +
        selected.strftime("%H:%M:%S"),
        fg=GREEN
    )


# ==========================================
# STOP ALARM
# ==========================================

def stop_alarm():
    global alarm_time, alarm_running, ringing

    alarm_running = False
    ringing = False
    alarm_time = None

    stop_audio()

    root.destroy()

# ==========================================
# SNOOZE - 5 MINUTES
# ==========================================

def snooze_alarm():
    global alarm_time, alarm_running, ringing

    if not ringing:
        return

    stop_audio()

    alarm_time = (
        datetime.datetime.now()
        + datetime.timedelta(minutes=5)
    )

    ringing = False
    alarm_running = True

    stop_button.config(state="disabled")
    snooze_button.config(state="disabled")

    status_label.config(
        text="SNOOZED | NEXT: " +
        alarm_time.strftime("%H:%M:%S"),
        fg=GREEN
    )


# ==========================================
# CLOSE APPLICATION
# ==========================================

def close_app():
    global ringing, alarm_running

    ringing = False
    alarm_running = False

    stop_audio()
    root.destroy()

# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", pady=(15, 3))

tk.Label(
    header,
    text="SREE ALARM CLOCK",
    font=("Segoe UI", 22, "bold"),
    bg=BG,
    fg=CYAN
).pack()

tk.Label(
    header,
    text="S C I - F I  |  P R O  E D I T I O N",
    font=("Segoe UI", 9, "bold"),
    bg=BG,
    fg=MUTED
).pack(pady=4)


# ==========================================
# DIGITAL CLOCK PANEL
# ==========================================

clock_panel = tk.Frame(
    root,
    bg=PANEL,
    highlightbackground=BLUE,
    highlightthickness=1
)

clock_panel.pack(fill="x", padx=30, pady=12)

tk.Label(
    clock_panel,
    text="CURRENT SYSTEM TIME",
    font=("Segoe UI", 9, "bold"),
    bg=PANEL,
    fg=MUTED
).pack(pady=(12, 0))

clock_label = tk.Label(
    clock_panel,
    text="00:00:00",
    font=("Segoe UI", 42, "bold"),
    bg=PANEL,
    fg=CYAN
)

clock_label.pack(pady=3)

date_label = tk.Label(
    clock_panel,
    text="Loading date...",
    font=("Segoe UI", 10),
    bg=PANEL,
    fg=WHITE
)

date_label.pack(pady=(0, 12))


# ==========================================
# SET ALARM PANEL
# ==========================================

time_panel = tk.Frame(
    root,
    bg=PANEL,
    highlightbackground="#174A72",
    highlightthickness=1
)

time_panel.pack(fill="x", padx=30, pady=6)

tk.Label(
    time_panel,
    text="SET YOUR ALARM TIME",
    font=("Segoe UI", 12, "bold"),
    bg=PANEL,
    fg=WHITE
).pack(pady=(12, 8))

selection_frame = tk.Frame(time_panel, bg=PANEL)
selection_frame.pack(pady=(0, 12))

hour_var = tk.StringVar(value="07")
minute_var = tk.StringVar(value="00")
second_var = tk.StringVar(value="00")


def make_dropdown(parent, variable, values, label_text):

    box = tk.Frame(parent, bg=PANEL)
    box.pack(side="left", padx=7)

    menu = tk.OptionMenu(
        box, variable, *values
    )

    menu.config(
        bg=PANEL2,
        fg=CYAN,
        activebackground=BLUE,
        activeforeground=WHITE,
        font=("Segoe UI", 11, "bold"),
        width=5,
        relief="flat",
        highlightthickness=1,
        highlightbackground=BLUE,
        cursor="hand2"
    )

    menu["menu"].config(
        bg=PANEL2,
        fg=WHITE,
        activebackground=BLUE
    )

    menu.pack()

    tk.Label(
        box,
        text=label_text,
        font=("Segoe UI", 8, "bold"),
        bg=PANEL,
        fg=MUTED
    ).pack(pady=(3, 0))


make_dropdown(
    selection_frame,
    hour_var,
    [f"{i:02}" for i in range(24)],
    "HOUR"
)

make_dropdown(
    selection_frame,
    minute_var,
    [f"{i:02}" for i in range(60)],
    "MINUTE"
)

make_dropdown(
    selection_frame,
    second_var,
    [f"{i:02}" for i in range(60)],
    "SECOND"
)


# ==========================================
# SET ALARM BUTTON
# ==========================================

set_button = tk.Button(
    root,
    text="SET ALARM  ◈",
    command=set_alarm,
    font=("Segoe UI", 12, "bold"),
    bg=CYAN,
    fg=BG,
    activebackground=WHITE,
    relief="flat",
    width=22,
    pady=9,
    cursor="hand2"
)

set_button.pack(pady=12)


# ==========================================
# STOP AND SNOOZE BUTTONS
# ==========================================

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=3)

stop_button = tk.Button(
    button_frame,
    text="■ STOP",
    command=stop_alarm,
    font=("Segoe UI", 10, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground="#FF7890",
    relief="flat",
    padx=18,
    pady=8,
    state="disabled",
    cursor="hand2"
)

stop_button.pack(side="left", padx=7)

snooze_button = tk.Button(
    button_frame,
    text="◷ SNOOZE 5 MIN",
    command=snooze_alarm,
    font=("Segoe UI", 10, "bold"),
    bg="#145078",
    fg=WHITE,
    activebackground=BLUE,
    relief="flat",
    padx=15,
    pady=8,
    state="disabled",
    cursor="hand2"
)

snooze_button.pack(side="left", padx=7)


# ==========================================
# SYSTEM STATUS
# ==========================================

status_panel = tk.Frame(
    root,
    bg=PANEL,
    highlightbackground="#174A72",
    highlightthickness=1
)

status_panel.pack(fill="x", padx=30, pady=10)

tk.Label(
    status_panel,
    text="SYSTEM STATUS",
    font=("Segoe UI", 9, "bold"),
    bg=PANEL,
    fg=MUTED
).pack(pady=(8, 2))

status_label = tk.Label(
    status_panel,
    text="SYSTEM READY | WAITING FOR ALARM",
    font=("Segoe UI", 9, "bold"),
    bg=PANEL,
    fg=GREEN
)

status_label.pack(pady=(2, 9))


# ==========================================
# FOOTER
# ==========================================

tk.Label(
    root,
    text="DESIGNED BY SREE  |  PYTHON 3",
    font=("Segoe UI", 8, "bold"),
    bg=BG,
    fg=MUTED
).pack(side="bottom", pady=8)


# ==========================================
# RUN APPLICATION
# ==========================================

root.protocol("WM_DELETE_WINDOW", close_app)

update_clock()

root.mainloop()
