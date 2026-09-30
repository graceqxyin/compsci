##spotify

import glob
import csv

def get_song_data(dayFirst, dayLast):

    top_songs_dict = {}
    
    for day in range (dayFirst,dayLast+1):
        filename = glob.glob(f'*9-{day}*')
        filename = filename[0]

        with open(filename) as top_songs_file:
            top_songs_file.readline()

            top_songs_reader = csv.reader(top_songs_file)

            for line in top_songs_reader:
                song_name = line[3]
                artist = line[2]

                song_artist = f'{song_name} by {artist}'

                if song_artist not in top_songs_dict:
                    top_songs_dict[song_artist] = {}
                
                streams = line[8]

                top_songs_dict[song_artist][day] = streams


    return top_songs_dict       

best_songs = get_song_data(18, 25)
print(best_songs)
