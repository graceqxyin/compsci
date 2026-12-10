import random


class Backpack:
    def __init__(self, colour, size, sleeve, pocket):
        self._colour = colour
        self._size = size
        self._contents = []
        self._laptop_sleeve = sleeve
        self._side_pocket = pocket

    def colour(self):
        return self._colour

    def size(self):
        return self._size

    def contents(self):
        return ' '.join(self._contents)

    def __str__(self):
        if len(self._contents) == 0:
            return f'{self._size}L {self._colour} Backpack is empty.'
        else:
            s = f'{self._size}L {self._colour} Backpack contains: '
            for item in self._contents:
                s += f'{item}, '
            return f'{s[:-2]}.'

    def __repr__(self):
        ##called when object is in a list, and it gets printed
        return f'Backpack({self._colour}, {self._size}, {self._contents}, \
{self._laptop_sleeve}, {self._side_pocket}'


    def __len__(self):
        return len(self._contents)

    def __contains__(self, item):
        return item in self._contents

    def __get_item__(self, item):
        ##find index of item
        if index < len(self._contents):
            return self._contents[item]
        return None
        
        
    def __iter__(self):
        return iter(self._contents)
        #becomes an iterable

    def __iadd__(self, item):
        self._contents.append(item)
        return self
        #+= function

    def __isub__(self, item): ##-=
        if item in self._contents:
            self._contents.remove(item)
        return self

    def __add__(self, other):
        new_size = max(self._size, other.size())
        new_colour = random.choice([self._colour, other.colour()])

        sleeve = False
        if 'laptop in self' or 'laptop' in other:
            sleeve = True

        new = Backpack(new_colour, new_size, sleeve, True)

        #contents
        for item in self:
            new += item
        for item in other:
            new+= item
        
        return new
        ##adding strings together
        




