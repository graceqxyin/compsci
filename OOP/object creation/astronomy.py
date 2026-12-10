import math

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
            return (4/3)*3.14159265*(self._radius**2)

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


print("\n\nTesting Sun\n")

s = Sun('sun', 696340, 1.989, 5600)
print(s)

print(s.radius())
