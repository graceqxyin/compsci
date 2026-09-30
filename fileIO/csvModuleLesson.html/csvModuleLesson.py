##pokemon

import csv
##REMEMBER TO IMPORTANT

##def organize_pokemon(filename):
##
##    with open(filename, 'r') as poke_file:
##
##        pokemon_dict = {}
##
##        poke_file.readline()
##
##        poke_reader = csv.reader(poke_file)
##
##
##        for line in poke_reader:
##
##            type1 = line[2]
##
##            poke_info = []
##            poke_info.append(line[1])
##
##            for i in range(5, 13):
##                poke_info.append(line[i])
##            
##            if type1 not in pokemon_dict:
##                pokemon_dict[type1] = []
##
##            pokemon_dict[type1].append(poke_info)
##
##    print(pokemon_dict)
##
##organize_pokemon('pokemon.csv')

##def organize_ramen(filename):
##    with open(filename, 'r') as ramen_file:
##        ramen_file.readline()
##
##        country_dict = {}
##        ramen_info = []
##
##        ramen_reader = csv.reader(ramen_file)
##
##        for line in ramen_reader:
##            
##            brand = str(line[1])
##            brand = brand.strip()
##            
##            variety = str(line[2])
##            variety = variety.strip()
##
##            stars =  str(line[5])
##            stars = stars.strip()
##
##            ramen_info = (brand, variety, stars)
##
##            country = line[4]
##            style = line[3]
##
##            if country not in country_dict:
##                country_dict[country] = {}
##
##            if style not in country_dict[country]:
##                country_dict[country][style] = []
##                
##            country_dict[country][style].append(ramen_info)
##
##    print(country_dict)
##
##organize_ramen('ramen-ratings.csv')

def organize_ks(filename):

    ks_dict = {}
    print('hawwwk tuah')

    with open(filename, 'r') as ks_file:
        ks_file.readline()

        ks_reader = csv.reader(ks_file)
        print('tralalero')

        for line in ks_reader:

            project_info = []
            project_info.append(line[10]) #country
            project_info.append(line[4]) #currency
            project_info.append(line[1]) #name
            project_info.extend(line[5:7]) #deadline, goal, usd pledged

            status = line[8]
            category = line[2]

            if category not in ks_dict:
                ks_dict[category] = {}

            if status not in ks_dict[category].values():
                ks_dict[category][status] = []

            ks_dict[category][status].append(project_info)

        print(len(ks_dict[category]['failed']))

    return ks_dict

def calculate_statuses(ks_dict):
    
    for category in ks_dict:

        failed = 0
        successful = 0
        cancelled = 0
        
        for status in category:
            
            failed += len(ks_dict[category]['failed'])
            successful += len(ks_dict[category]['successful'])
            cancelled += len(ks_dict[category]['cancelled'])

        total = failed + successful + cancelled
        percent_failed = failed / total * 100
        percent_failed = f'{percent_failed:.2f}% failed'

        percent_succeeded = failed / total * 100
        percent_succeeded = f'{percent_succeeded:.2f}% succeeded'

        percent_cancelled = failed / total * 100
        percent_cancelled = f'{percent_cancelled:.2f}% cancelled'

        print(f'{percent_failed} in {category}')
        print(f'{percent_succeeded} in {category}')
        print(f'{percent_cancelled} in {category}')

ks_dict = organize_ks('ks_projects.csv')
calculate_statuses(ks_dict)













            
