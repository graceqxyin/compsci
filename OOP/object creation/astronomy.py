import math


class Planet:
    def __init__(self, name, planet_type, temp, radius):

        self._name = name
        self._type = planet_type
        self._temperature = temp
        self._radius = radius
        self._moons = []

    def name(self):
        return self._name

    def type(self):
        return self._type

    def avg_temp(self):
        return self._temp

    def radius(self):
        return self._radius

    def add_moon(self, moon):
        self._moons.append(moon)
        return self

    def num_moons(self):
        return len(self._moons)

    def change_avg_temp(self, new_temp):
        if new_temp - self._temperature <= 1 or self._temperature \
           - new_temp <= 1:
            self._temperture = new_temp
        return self
            
class Sun:
    def __init__(self, name, radius, mass, temperature):

        self._name = name
        self._radius = radius
        self._mass = mass
        self._temperature = temperature

    def name(self):
            return self._name

    def radius(self):
            return self._radius

    def temperature(self):
            return self.temperature

    def volume(self):
            return (4/3)*3.14159265*(self._radius**3)

    def surface_area(self):
            return 4*math.pi*self._radius**2

    def density(self):
            return self._mass/volume(self)

    def change_name(self, name):
            if len(name) >=1:
                self._name = name
            return self._name

    def change_radius(self, radius):
            if radius > 0:
                self._radius = radius
            return self._radius

    def density(self):
        return 1988416000000000000000000000000 / self.volume()
        

class SolarSystem:
    def __init__(self, sun_obj):

        self._sun = sun_obj
        self._planets = []

    def add_planet(self, planet):
        self._planets.append(planet)
        return self

    def planet_names(self):
        names = []

        for p in self._planets:
            names.append(p.name())

        return names
        

    def total_moons(self):

        total_moons = 0
        
        for p in self._planets:
            total_moons += p.num_moons()

        return total_moons

    def largest_planet(self):

        largest_radius = 0
        largest_planet = None
        
        for p in self._planets:
            current_radius = p.radius()
            if current_radius > largest_radius:
                largest_radius = current_radius
                largest_planet = p.name()

        

        return largest_planet
        


print("\n\nTesting Sun\n")

s = Sun('sun', 696340, 1.989, 5600)
print(s)

print(s.radius())
