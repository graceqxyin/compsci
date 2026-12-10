import recipe_object_student as r
import csv

def convert_list(info):
    info = eval(info)
    new = []
    for item in info:
        new.append(item.strip())
    return new

def get_data_from_file():
    recipe_object_list = []

    with open("recipe_data.csv") as file_in:

        header = file_in.readline()
        reader = csv.reader(file_in)

        for line in reader:
            name = line[0]
            ingr = convert_list(line[2])
            step = convert_list(line[6])
            
            current_recipe = r.Recipe(name, ingr, step)
            recipe_object_list.append(current_recipe)
            
    return recipe_object_list

def some_application():

    recipe_data = get_data_from_file()
    current_recipe = recipe_data[3]  #added

    print(recipe_data)
    #in a list, so this needs repr dunder function

    print("\nChecking for an ingredient")
    print("Butter used?", 'butter' in current_recipe)


    print("\nTesting the subtraction of ingredient")
    current_recipe -= 'water'
    print(current_recipe.ingredients())
    
##    for step in current_recipe.steps():
##        print(step)
##        input('press key to see next step\n\n')

    print(f'\n{current_recipe.get_dietary_warnings()}')









          


some_application()
    
