import csv

file_path = "spotify_songs.csv"

track_names = []
artists = []
genres = []
popularities = []
songs_data = []

with open(file_path, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        track_names.append(row["track_name"])
        artists.append(row["track_artist"])
        genres.append(row["playlist_genre"])
        popularities.append(int(row["track_popularity"]))
        songs_data.append({
            "name": row["track_name"],
            "artist": row["track_artist"],
            "genre": row["playlist_genre"],
            "popularity": int(row["track_popularity"])
        })

#Part 1: Working with Lists & Basic Statistics

#Dataset Size:
total_songs = len(track_names)
print(f"total number of songs: {total_songs}")

#List Slicing:
first_5_songs = track_names[0:5]
print(f"first 5 songs: {first_5_songs}")
last_5_songs = track_names[-5:]
print(f"last 5 songs: {last_5_songs}")

#Middle Song:
if total_songs % 2 == 1:
    mid_index = (total_songs // 2)
    print(f"middle song: {track_names[mid_index]}")
else:
    mid1_index = (total_songs // 2)
    mid2_index = total_songs // 2 - 1
    print(f"middle song: {track_names[mid1_index], track_names[mid2_index]}")

#Statistical Analysis on popularities:
print(f"maximum popularity scores: {max(popularities)}")
print(f"minimum popularity scores: {min(popularities)}")
total_p = len(popularities)
sum_p = sum(popularities)
average_p = round(sum_p / total_p,2)
print(f"average popularity score: {average_p}")
range_p = max(popularities) - min(popularities)
print(f"range of popularity score: {range_p}")
popularities.sort()
if total_p % 2 == 1:
    mid_index = (total_p // 2)
    median_p = popularities[mid_index]
else:
    mid1_index = (total_p // 2)
    mid2_index = total_p // 2 - 1
    median_p = (popularities[mid2_index] + popularities[mid1_index]) / 2
print(f"median popularity score: {median_p}")
print(f"is median popularity score greater than average popularity score: {median_p > average_p}")

#Part 2: Working with Tuples

#Tuple Creation:
top_10_tuple = [(track_names[i],artists[i]) for i in range(10)]
print(f"the top 10: {top_10_tuple}")

#Tuple Unpacking:
first_tuple = top_10_tuple[0]
song_title , artist_name = first_tuple
print(f"first song title: {song_title}, and first artist: {artist_name}")

#Membership Testing:
top_10_artist = [artist for song,artist in top_10_tuple]
singer = "Taylor Swift"
print(f"is {singer} in top 10? {singer in top_10_artist}")

#Part 3: Working with Sets

#Unique Artists:
unique_artists = set(artists)
total_unique_artists = len(unique_artists)
print(f"total number of unique artists: {total_unique_artists}")
total_songs = len(track_names)
print(f"the difference between the total number of songs and the total number of unique artists: {total_songs - total_unique_artists}")

#Unique Genres:
unique_genres = set(genres)
print(f"all available genres present: {unique_genres}")

#Set Operations:
my_genres = {"pop","classical", "jazz"}
print(f"common genres: {unique_genres.intersection(my_genres)}")
print(f"My favorite genres not in dataset: {my_genres.difference(unique_genres)}")

#Part 4: Working with Dictionaries

#Inspecting a Record:
first_sing_dct = songs_data[0]
print(f"first song’s dictionary: {first_sing_dct}")
print(f"all the keys of this dictionary: {first_sing_dct.keys()}")
print(f"all the values of this dictionary: {first_sing_dct.values()}")

#Modifying the Dictionary:
if first_sing_dct["popularity"] >= 70:
    first_sing_dct["is_popular"] = True
else:
    first_sing_dct["is_popular"] = False
print(f"the updated dictionary: {first_sing_dct}")

#Frequency Counter (Mini-Algorithm):
genre_counts = {}
for genre in genres:
    genre_counts[genre] = genre_counts.get(genre, 0) + 1
print(f"genre count: {genre_counts}")