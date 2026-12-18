
import tkinter as tk
import pygame
from PIL import Image, ImageTk

pygame.mixer.init()

playlist = [
    {
        "name": "Megalovania Trap Remix",
        "artist": "Deck1",
        "file": "Songs/song1.mp3",
        "album": "Albums/album1.jpg"
    },
    {
        "name": "Love",
        "artist": "Drake",
        "file": "Songs/song2.mp3",
        "album": "Albums/album2.jpg"
    },
    {
        "name": "Spiaralin",
        "artist": "XXXTentacion",
        "file": "Songs/song3.mp3",
        "album": "Albums/album3.jpg"
    }
]

current_song = 0

window = tk.Tk()
window.title("Music Player")
window.geometry("400x550")
window.configure(bg="#181818")


def play_song():
    song = playlist[current_song]

    pygame.mixer.music.load(song["file"])
    pygame.mixer.music.play()

    song_label.config(text=song["name"])
    artist_label.config(text=song["artist"])

    image = Image.open(song["album"])
    image = image.resize((200, 200))
    photo = ImageTk.PhotoImage(image)

    album_label.config(image=photo)
    album_label.image = photo

    song_list.selection_clear(0, tk.END)
    song_list.selection_set(current_song)


def select_song():
    global current_song

    selected = song_list.curselection()

    if len(selected) > 0:
        current_song = selected[0]
        play_song()


def next_song():
    global current_song

    current_song += 1

    if current_song == len(playlist):
        current_song = 0

    play_song()


def previous_song():
    global current_song

    current_song -= 1

    if current_song < 0:
        current_song = len(playlist) - 1

    play_song()


def pause_song():
    pygame.mixer.music.pause()


title = tk.Label(
    window,
    text="Music Player",
    font=("Arial", 22, "bold"),
    bg="#181818",
    fg="white"
)
title.pack(pady=10)


album_label = tk.Label(window, bg="#181818")
album_label.pack(pady=10)


song_label = tk.Label(
    window,
    text="Select a song",
    font=("Arial", 16, "bold"),
    bg="#181818",
    fg="white"
)
song_label.pack()


artist_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    bg="#181818",
    fg="gray"
)
artist_label.pack()


song_list = tk.Listbox(window, width=35, height=3)
song_list.pack(pady=10)

for song in playlist:
    song_list.insert(tk.END, song["name"])


controls = tk.Frame(window, bg="#181818")
controls.pack(pady=10)

tk.Button(controls, text="Previous", command=previous_song).grid(row=0, column=0, padx=5)

tk.Button(controls, text="Play", command=select_song).grid(row=0, column=1, padx=5)

tk.Button(controls, text="Next", command=next_song).grid(row=0, column=2, padx=5)

tk.Button(controls, text="Pause", command=pause_song).grid(row=1, column=1, pady=5)

window.mainloop()
pygame.mixer.quit()
