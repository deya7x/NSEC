"""Music playlist implemented with a singly linked list.

Run:
    python music_playlist_linked_list.py
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class Song:
    title: str
    artist: str
    next: Optional["Song"] = None


class MusicPlaylist:
    """A simple singly linked playlist, preserving the order songs are added."""

    def __init__(self) -> None:
        self.head: Optional[Song] = None
        self.tail: Optional[Song] = None
        self.size = 0

    def add_song(self, title: str, artist: str) -> None:
        """Append a song to the end of the playlist. O(1) with a tail pointer."""
        new_song = Song(title=title, artist=artist)
        if self.head is None:
            self.head = self.tail = new_song
        else:
            assert self.tail is not None
            self.tail.next = new_song
            self.tail = new_song
        self.size += 1

    def find_song(self, title: str) -> Optional[Song]:
        """Find a song by title. O(n)."""
        current = self.head
        while current is not None:
            if current.title.casefold() == title.casefold():
                return current
            current = current.next
        return None

    def remove_song(self, title: str) -> bool:
        """Remove the first matching song. Returns True when found. O(n)."""
        previous: Optional[Song] = None
        current = self.head

        while current is not None:
            if current.title.casefold() == title.casefold():
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                self.size -= 1
                if self.head is None:
                    self.tail = None
                return True

            previous, current = current, current.next
        return False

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

    def play_all(self) -> None:
        """Simulate playing each song in sequence. O(n)."""
        current = self.head
        while current is not None:
            print(f"Now playing: {current.title} — {current.artist}")
            current = current.next

    def __len__(self) -> int:
        return self.size


def main() -> None:
    playlist = MusicPlaylist()
    playlist.add_song("Blinding Lights", "The Weeknd")
    playlist.add_song("Levitating", "Dua Lipa")
    playlist.add_song("Kesariya", "Arijit Singh")

    print("MY PLAYLIST")
    playlist.display()

    print("\nFind 'Levitating':", "Found" if playlist.find_song("Levitating") else "Not found")
    print("Remove 'Blinding Lights':", playlist.remove_song("Blinding Lights"))

    print("\nUPDATED PLAYLIST")
    playlist.display()
    print(f"\nTotal songs: {len(playlist)}")
    print("\nPLAY ALL")
    playlist.play_all()


if __name__ == "__main__":
    main()
