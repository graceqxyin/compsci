##pokemon

import csv

def create_pokemon_dict(filename):
    pokemon_dict = {}

    with open(filename) as poke_file:
        poke_file.readline()
        poke_reader = csv.reader(poke_file)

        for line in poke_reader:

            element = line[2]
            name  = line[1]
            hp = line[4]
            atk = line[5]
            defense = line[6]

            poke_info = (name, hp, atk, defense)

            if element not in pokemon_dict:
                pokemon_dict[element] = []
                
            pokemon_dict[element].append(poke_info)

    return pokemon_dict

def write_out_pokemon(poke_dict):
    for key in poke_dict:
        print(f'{key}:')
        print(f'{poke_dict[key]}')
    

pokemon_dict = create_pokemon_dict('pokemon.csv')
write_out_pokemon(pokemon_dict)
