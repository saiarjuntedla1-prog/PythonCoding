# Music Playlist Manager (starter, DSCM2L4). Python 3 standard library only.
# Run: python music_playlist_manager.py, then type a menu number and press Enter.
# Lines marked (given) are done for you. Your job is TODO 1 to TODO 5. Do them in order
# and run the file after each one. It already runs now (choose 4 to quit).
# Errors appear at the bottom of the terminal; read the last line first.


class Playlist:
    def __init__(self, name, genre):
        # TODO 1: store name and genre on self, start self.songs
        #   as a new empty list (a default attribute), then print
        #   "Playlist '<name>' (<genre>) is ready!".
        #   Check: the first line says "Playlist 'Road Trip Mix' (Pop) is ready!"
        self.name=name
        self.genre=genre
        self.songs=[]
        print(f"{self.name}, {self.genre} is ready!")
    def add_song(self, song):
        # TODO 2: if song is an empty string print "Song name cannot be empty.";
        if len(song) == 0: 
            print("Can't be zero")
        else:
            self.songs.append(song)
    def remove_song(self, song):
        # TODO 3: if song is in self.songs, remove it and print
        if song in self.songs:
            self.song.remove(song)
            print(f"{song} removed")
        else:
            print("Song is not there in playlist")
    def display(self):                                         # (given) A: numbered list
        print(f"--- {self.name} ({self.genre}), songs: {len(self.songs)} ---")
        number = 1
        for song in self.songs:
            print(f"  {number}. {song}")
            number = number + 1

    # TODO 4: add a method called __del__ (two underscores on each side,
    #   only self) that prints "Playlist '<name>' deleted. Goodbye!"
    #   Check: choosing 4 now prints the goodbye line.
    def __del__ (self):
        print(f"Playlist {self.name} deleted. Goodbye!")
my_playlist = Playlist("Road Trip Mix", "Pop")                 # (given) B: birth, __init__ runs
while True:                                                    # (given) C: the menu 
    print("\n1. Add  2. Remove  3. View  4. Delete and quit")
    choice = input("Choice: ").strip()
    if choice == "1":
        my_playlist.add_song(input("Song name: ").strip())
    elif choice == "2":
        my_playlist.remove_song(input("Song to remove: ").strip())
    elif choice == "3":
        my_playlist.display()
    elif choice == "4":
        # TODO 5: delete the name my_playlist with del, then leave the loop.
        del my_playlist
        break 
    else:
        print("Please type 1, 2, 3 or 4.")
print("Program finished.")                                     # (given) D