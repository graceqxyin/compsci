##pokemon

import csv

def create_pokemon_dict(filename):
    pokemon_dict = {}

    with open(filename) as poke_file:
        poke_file.readline()
        poke_reader = csv.reader(poke_file)

        for line in poke_reader:

            pokedex = line[0]
            name  = line[1]
            hp = line[4]

            poke_info = (name, hp)
            
            pokemon_dict[pokedex] = poke_info

    return pokemon_dict

def display_wins(filename, poke_info):
    pokemon_to_wins_dict = {}

    with open(filename) as combat_file:
        combat_file.readline()
        combat_reader = csv.reader(combat_file)

        for line in combat_reader:

            winner = line[2]
            winner_info = poke_info[winner]
            
            loser = line[:2]
            loser.remove(winner)
            loser = loser[0]
            loser_info = poke_info[loser]

            if winner_info[0] not in pokemon_to_wins_dict:
                pokemon_to_wins_dict[winner_info[0]] = []
                #wrote winner instead of winner_info[0] so it ran every single loop

            pokemon_to_wins_dict[winner_info[0]].append(loser_info)

    ####

    for winner in pokemon_to_wins_dict:
        print(f'{winner} has won against:')
        print(pokemon_to_wins_dict[winner])

    #print(pokemon_to_wins_dict)
        

pokemon_dict = create_pokemon_dict('pokemon.csv')
display_wins('combats.csv', pokemon_dict)
