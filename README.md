# Spotify Songs Analysis (Pure Python)

A project exploring over 32,000 Spotify songs using only pure Python (no Pandas or external libraries). 

I built this project to practice core Python data structures—lists, tuples, sets, and dictionaries—along with basic descriptive statistics on a real-world dataset.


## About the Data

- **Source:** [TidyTuesday Spotify Dataset](https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-21/spotify_songs.csv)
- **Rows:** 32,833 tracks
- **Key Columns used:** `track_name`, `track_artist`, `playlist_genre`, `track_popularity`


## What I Practiced

1. **Lists & Slicing:** Inspected dataset bounds, found the middle element, and extracted top/bottom tracks.
2. **Basic Statistics:** Calculated min, max, range, mean, and median manually without using any math/stats libraries.
3. **Tuples:** Stored track-artist pairs and practiced tuple unpacking and membership checks.
4. **Sets:** Calculated unique artists and compared playlist genres against my personal music taste using set operations (`intersection`, `difference`).
5. **Dictionaries:** Built a custom frequency counter using `.get()` to count track frequencies across genres.


## Interesting Findings

- **Median vs. Mean Popularity:**
  - Mean: `42.48`
  - Median: `45`
  - The median is higher than the mean, which shows that a large number of tracks with 0 popularity pulled the overall average down.
- **Artists vs. Tracks:** 
  - There are 10,693 unique artists across 32,833 songs. That means many artists have multiple tracks across these playlists.
- **Top Genres:**
  - EDM was the most common genre (6,043 tracks), followed closely by Rap (5,746).
  - Rock had the fewest tracks in this dataset (4,951).
- **Genre Coverage:**
  - Comparing dataset genres with `{'pop', 'classical', 'jazz'}`, only `pop` was present. Classical and jazz are entirely missing from these playlists.


## How to Run

1. Clone the repository:
```bash
   git clone https://github.com/negar-code/spotify-analysis.git
   cd spotify-analysis
   
2. Run the analysis script:
```bash
   python main.py
   

   
