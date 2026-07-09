import tkinter as tk
from tkinter import ttk, messagebox
from music21 import stream, note
import random

# Notes for different moods
happy_notes = ["C4", "D4", "E4", "G4", "A4"]
sad_notes = ["A3", "C4", "D4", "E4", "G4"]
calm_notes = ["C4", "E4", "G4", "B4", "C5"]


def generate_music():
    mood = mood_var.get()

    if mood == "Happy":
        notes = happy_notes
    elif mood == "Sad":
        notes = sad_notes
    else:
        notes = calm_notes

    melody = stream.Stream()
    generated = []

    for i in range(16):
        n = random.choice(notes)
        generated.append(n)
        melody.append(note.Note(n, quarterLength=1))

    melody.write("midi", fp="generated_music.mid")

    output.config(state="normal")
    output.delete("1.0", tk.END)
    output.insert(tk.END, "Generated Notes:\n\n")
    output.insert(tk.END, " ".join(generated))
    output.config(state="disabled")

    messagebox.showinfo(
        "Success",
        "Music Generated Successfully!\n\nFile saved as:\ngenerated_music.mid"
    )


# Main Window
window = tk.Tk()
window.title("AI Music Generator")
window.geometry("650x500")
window.configure(bg="#EAF6FF")

title = tk.Label(
    window,
    text="🎵 AI Music Generator",
    font=("Arial", 22, "bold"),
    bg="#EAF6FF",
    fg="darkblue"
)
title.pack(pady=15)

label = tk.Label(
    window,
    text="Select Mood",
    font=("Arial", 12),
    bg="#EAF6FF"
)
label.pack()

mood_var = tk.StringVar()
mood_box = ttk.Combobox(
    window,
    textvariable=mood_var,
    values=["Happy", "Sad", "Calm"],
    state="readonly",
    width=20
)
mood_box.current(0)
mood_box.pack(pady=10)

generate_btn = tk.Button(
    window,
    text="Generate Music",
    command=generate_music,
    bg="green",
    fg="white",
    width=20,
    font=("Arial", 11, "bold")
)
generate_btn.pack(pady=15)

output = tk.Text(
    window,
    height=10,
    width=60,
    state="disabled",
    font=("Consolas", 11)
)
output.pack(pady=15)

window.mainloop()