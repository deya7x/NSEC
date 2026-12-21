from typing import Optional

import streamlit as st

class Song:
    title: str
    artist: str
    url: str
    next: Optional["Song"] = None

    def __init__(self, title: str, artist: str, url: str):
        self.title = title
        self.artist = artist
        self.url = url



class MusicPlaylist:
    """A simple singly linked playlist, preserving the order songs are added."""

    def __init__(self) -> None:
        self.head: Optional[Song] = None
        self.tail: Optional[Song] = None
        self.size = 0

    def add_song(self, title: str, artist: str, url:str) -> None:
            """Append a song to the end of the playlist. O(1) with a tail pointer."""
            new_song = Song(title=title, artist=artist, url=url)
            if self.head is None:
                self.head = self.tail = new_song
            else:
                # assert self.tail is not None
                self.tail.next = new_song
                self.tail = new_song
            self.size += 1

    def display(self) -> None:
            """Print the playlist from head to tail. O(n)."""
            if self.head is None:
                print("Playlist is empty.")
                return
    
            current = self.head
            position = 1
            while current is not None:
                print(f"{position}. {current.title} — {current.artist}")
                current = current.next
                position += 1


playlist = MusicPlaylist()
song_name = st.text_input(label="Enter Song Name")
song_artitst = st.text_input(label="Enter Artist Name")
song_url = st.text_input(label="Enter URL")

st.button(label="Add Song", on_click=playlist.add_song(song_name,song_artitst,song_url))

st.title("My Music Playlist")

st.button(label="Display Playlist", on_click=playlist.display())
