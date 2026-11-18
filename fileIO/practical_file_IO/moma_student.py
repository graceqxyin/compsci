import csv


def parse_artists(raw_info, artist_dictionary):
    artist = []
    if ',' in raw_info:
        artist_id = raw_info.split(', ')

        for person_id in artist_id:
            individual = artist_dictionary[person_id]
            artist.append(individual)
            
    elif raw_info == '':
        artist = [None]
    else:
        artist = artist_dictionary[raw_info]


    return artist

                

def parse_date(raw_info):
    date = raw_info
    ##----solution 1----
##    valid_dates = []
##
##    for i in range(0, 2027):
##
##        if i in date:
##            date = i
##            return date
    ##----solution 2---

##    if date == 'Unknown':
##        return None
##
##    date.replace("Milan, (the artist?), 1951.  (Prints executed 1945-50).", "1950")
##    date.replace('Printed', '')
##    date = date.replace('.', '')
##    date = date.replace('(', '')
##    date = date.replace(')', '')
##    date = date.replace(' ', '')
##    date = date.replace('s', '')
##    date = date.replace('c', '')
##    date = date.replace('Pr', '')
##    date = date.replace('in', '')
##    date = date.replace('te', '')
##    date = date.replace('xe', '')
##    date = date.replace('ud', '')
##    date = date.replace('Mi', '')
##    date = date.replace('la', '')
##    date = date.replace('n', '')
##    date = date.replace('Ukow', '')
##    date = date.replace(',t', '')
##    date = date.replace('he', '')
##    date = date.replace('ukow', '')
##    date = date.replace('ar', '')
##    date = date.replace('ti', '')
##    date = date.replace('t?', '')
##    date = date.replace(',', '')
##    date = date.replace('to', '')
##    #???
####    
##    if '-' in date:
##        date_type = date.split('-')
##
##        if len(date_type) > 2:
##            date = date_type[0]
##
##        if len(date_type[1]) == 2:
##            date = date_type[0][:2] + date_type[1]
##        else:
##            date = date_type[0]
##
##    if len(date) == 4:
##        date = date[len(date)-4:]
##        date = int(date)
##
##    else:
##        date = None

    

##    elif '-' in date:
##        date_type = date.split('-')
##        if len(date_type[1]) == 4:
##            date = int(date_type[1])
##        
##
##    else:
##        date = None

    ##----solution 3---
    ##year = date.index(1) ??
    return date
            
            

def read_artworks(artist_dictionary, filename):
    artworks = {}
    
    with open(filename) as file_in:
        file_in.readline()
        reader_in = csv.reader(file_in)
        for line in reader_in:
            
            art_id = int(line[0])
            title = line[1]
            artist_id = line[2]
            date = line[3]
            date = parse_date(date)
            medium = line[4]

            department = line[9]
            classification = line[10]
            obj_num = line[11]

            artist = parse_artists(artist_id, artist_dictionary)
                    

            painting_info = [art_id, obj_num, title, date, \
                             medium, artist]
            
            if department not in artworks:
                artworks[department] = {}
            if classification not in artworks[department]:
                artworks[department][classification] = []

            

            
            artworks[department][classification].append(painting_info)
            
            

    return artworks


def read_artists(filename):
    artists = {}
    
    with open(filename) as file_in:
        file_in.readline()
        reader_in = csv.reader(file_in)

        for line in reader_in:
            
            artist_id = line[0]
            name = line[1]
            nation = line[2]

            artist = (name, nation)

            artists[artist_id] = artist

    return artists



def main():
    
    artist_dictionary = read_artists('artists.csv')    
    artworks = read_artworks(artist_dictionary, 'artworks.csv')

    print(artworks['Architecture & Design']['Architecture'][:5])
    print(artworks['Architecture & Design']['Installation'])
    

main()
            
            
