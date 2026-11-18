##lego practical test
##don't forget to cast

import csv

def get_inventory_sets(filename):

    inventory = {}

    with open(filename, 'r') as file_in:
        file_in.readline()
        reader_in = csv.reader(file_in)

        for line in reader_in:
            inv_id = int(line[0])
            set_num = line[1]
            quantity = int(line[2])

            where_to_find = (inv_id, quantity)

            if set_num not in inventory:
                inventory[set_num] = where_to_find

    return inventory

def get_set_nums(filename):

    sets_dict = {}

    with open(filename, 'r') as file_in:
        file_in.readline()
        reader_in = csv.reader(file_in)
        
        for line in reader_in:
            set_num = line[0]
            name = line[1]
            year = int(line[2])
            theme_id = int(line[3])
            #num_parts = line[4]

            set_id = (name, year, theme_id)

            if set_num not in sets_dict:
                sets_dict[set_num] = set_id

    return sets_dict



def get_themes(filename):

    themes_dict = {}

    with open(filename, 'r') as file_in:
        file_in.readline()
        reader_in = csv.reader(file_in)

        for line in reader_in:
            theme_id = int(line[0])
            name = line[1]
            #parent_id = line[2]

            if theme_id not in themes_dict:

                themes_dict[theme_id] = {}
                themes_dict[theme_id]['theme name'] = name
                themes_dict[theme_id]['sets'] = []

    #print(themes_dict)

    return themes_dict



def add_sets_to_theme(themes, sets):

    themes = {}
    
    for set_id in sets:
        theme_id = sets[set_id][2]

        set_info = [ set_id, sets[set_id][0], sets[set_id][1] ]

        if theme_id not in themes:
            themes[theme_id] = {}
            themes[theme_id]['sets'] = []
            
        themes[theme_id]['sets'].append(set_info)
        #theme = {theme_id: {name:name, sets:[[set_id, name, year], [set_id, name, year]], ...}, ...}

    return themes



def print_amt_themed_sets(themed_sets, inventory):
    print(themed_sets)
    count = 0
    for theme_id in themed_sets:
        for lego_set in themed_sets[theme_id]['sets']:
            count += 1
            set_id = lego_set[0]
            print(count)

            if set_id not in inventory:
                inventory_id = None
            else:
                inventory_id = inventory[set_id][0] #inventory does not contain some sets

                       
            themed_sets[theme_id]['sets'].append(inventory_id)
        
    print(themed_sets)
            

inventory = get_inventory_sets('inventory_sets.csv')
sets = get_set_nums('sets.csv')
themes = get_themes('themes.csv')

themed_sets = add_sets_to_theme(themes, sets)
print_amt_themed_sets(themed_sets, inventory)













