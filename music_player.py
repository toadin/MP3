
import tkinter as tk
import pygame
from PIL import Image, ImageTk

pygame.mixer.init()

# Playlist
playlist = [
    {
        "name": "Song 1",
        "artist": "Artist 1",
        "file": "song1.mp3",
        "album": "album1.jpg"
    },
    {
        "name": "Song 2",
        "artist": "Artist 2",
        "file": "song2.mp3",
        "album": "album2.jpg"
    },
    {
        "name": "Song 3",
        "artist": "Artist 3",
        "file": "song3.mp3",
        "album": "album3.jpg"
    }
]

current_song = 0

# Create the window
window = tk.Tk()
window.title("Music Player")
window.geometry("400x550")
window.configure(bg="#181818")


# Play a song and display its album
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


# Select a song from the playlist
def select_song():
    global current_song

    selected = song_list.curselection()

    if len(selected) > 0:
        current_song = selected[0]
        play_song()


# Skip to the next song
def next_song():
    global current_song

    current_song += 1

    if current_song == len(playlist):
        current_song = 0

    play_song()


# Go to the previous song
def previous_song():
    global current_song

    current_song -= 1

    if current_song < 0:
        current_song = len(playlist) - 1

    play_song()


# Pause the music
def pause_song():
    pygame.mixer.music.pause()


# Resume the music
def resume_song():
    pygame.mixer.music.unpause()


# Stop the music
def stop_song():
    pygame.mixer.music.stop()


# Title
title = tk.Label(
    window,
    text="Music Player",
    font=("Arial", 22, "bold"),
    bg="#181818",
    fg="white"
)
title.pack(pady=10)

# Album cover
album_label = tk.Label(window, bg="#181818")
album_label.pack(pady=10)

# Song name
song_label = tk.Label(
    window,
    text="Select a song",
    font=("Arial", 16, "bold"),
    bg="#181818",
    fg="white"
)
song_label.pack()

# Artist name
artist_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    bg="#181818",
    fg="gray"
)
artist_label.pack()

# Playlist
song_list = tk.Listbox(window, width=35, height=3)
song_list.pack(pady=10)

for song in playlist:
    song_list.insert(tk.END, song["name"])

# Play selected song
tk.Button(
    window,
    text="Play Selected Song",
    command=select_song
).pack(pady=5)

# Music controls
controls = tk.Frame(window, bg="#181818")
controls.pack(pady=10)

tk.Button(controls, text="Previous", command=previous_song).grid(row=0, column=0, padx=5)

tk.Button(controls, text="Play", command=play_song).grid(row=0, column=1, padx=5)

tk.Button(controls, text="Next", command=next_song).grid(row=0, column=2, padx=5)

tk.Button(controls, text="Pause", command=pause_song).grid(row=1, column=0, pady=5)

tk.Button(controls, text="Resume", command=resume_song).grid(row=1, column=1, pady=5)

tk.Button(controls, text="Stop", command=stop_song).grid(row=1, column=2, pady=5)

window.mainloop()
pygame.mixer.quit()
