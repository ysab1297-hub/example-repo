class Album:
    def __init__(self, album_name, number_of_songs, album_artist):
        self.album_name = album_name
        self.number_of_songs = number_of_songs
        self.album_artist = album_artist

    def __str__(self):
        return f"({self.album_name}, {self.album_artist}, {self.number_of_songs})"


albums1 = [
    Album("Iceman", 18, "Drake"),
    Album("Scorpion", 12, "Drake"),
    Album("Views", 20, "Drake"),
    Album("NWTS", 15, "Drake"),
    Album("TML", 14, "Drake"),
]
print("albums1 initial:", [str(a) for a in albums1])

albums1.sort(key=lambda album: album.number_of_songs)
print("albums1 sorted by songs:", [str(a) for a in albums1])

albums1[0], albums1[1] = albums1[1], albums1[0]
print("albums1 after swap:", [str(a) for a in albums1])

albums2 = [
    Album("Graduation", 13, "Kanye West"),
    Album("2014 Forest Hills Drive", 13, "J. Cole"),
    Album("DAMN.", 14, "Kendrick Lamar"),
    Album("Ctrl", 14, "SZA"),
    Album("Blonde", 17, "Frank Ocean"),
]
print("albums2 initial:", [str(a) for a in albums2])

albums2.extend(albums1)
albums2.append(Album("Dark Side of the Moon", 9, "Pink Floyd"))
albums2.append(Album("Oops!... I Did It Again", 16, "Britney Spears"))

albums2.sort(key=lambda album: album.album_name)
print("albums2 sorted alphabetically:")
for album in albums2:
    print(album)

for index, album in enumerate(albums2):
    if album.album_name == "Dark Side of the Moon":
        print(f"\nIndex of 'Dark Side of the Moon': {index}")
        break