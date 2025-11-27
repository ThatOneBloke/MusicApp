import tkinter as tk
from tkinter import filedialog, messagebox
import pygame
import threading
import os

# Initialize pygame mixer for audio
pygame.mixer.init()

# Function to load and play music
def play_music():
    file_path = filedialog.askopenfilename(
        title="Select an audio file",
        filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")]
    )
    if file_path:
        try:
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.play()
            status_label.config(text=f"Playing: {os.path.basename(file_path)}")
        except pygame.error as e:
            messagebox.showerror("Error", f"Could not play file:\n{e}")

# Function to stop music
def stop_music():
    pygame.mixer.music.stop()
    status_label.config(text="Stopped")

# Function to pause/resume music
def toggle_pause():
    if pygame.mixer.music.get_busy():
        if pause_button.config('text')[-1] == 'Pause':
            pygame.mixer.music.pause()
            pause_button.config(text="Resume")
            status_label.config(text="Paused")
        else:
            pygame.mixer.music.unpause()
            pause_button.config(text="Pause")
            status_label.config(text="Playing")

# Create Tkinter window
root = tk.Tk()
root.title("Tkinter + Pygame Music Player")
root.geometry("300x200")

# Buttons
play_button = tk.Button(root, text="Play", command=lambda: threading.Thread(target=play_music).start())
play_button.pack(pady=5)

pause_button = tk.Button(root, text="Pause", command=toggle_pause)
pause_button.pack(pady=5)

stop_button = tk.Button(root, text="Stop", command=stop_music)
stop_button.pack(pady=5)

# Status label
status_label = tk.Label(root, text="No music playing", wraplength=250)
status_label.pack(pady=10)

# Run Tkinter main loop
root.mainloop()