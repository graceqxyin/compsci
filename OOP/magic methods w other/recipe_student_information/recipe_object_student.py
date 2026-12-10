
class Recipe:

    def __init__(self, name, ingredients, steps):
        self._name = name
        self._ingredients = ingredients
        self._steps = steps
        
    def name(self):
        return self._name

    def ingredients(self):
        return self._ingredients

    #added
    def steps(self):
        return self._steps

    def __str__(self):
        return f'{self._name}: {self._ingredients}'

    #added
    def __repr__(self):
        return f'{self._name}'

    def __contains__(self, item):
        return item in self._ingredients

    def __iter__(self):
        for step in self._steps:
            return step

    def __getitem__(self, index):
        return self._infredients[index]

    def __len__(self):
        return len(self._steps)

    def __isub__(self, item):
        if item in self._ingredients:
            self._ingredients.remove(item)
        return self

    def __sub__(self, item):
        if item in self._recipe:
            self._recipe.remove(item)

        new_recipe = self._recipe.copy()
        return new_recipe



            

    

    
        
