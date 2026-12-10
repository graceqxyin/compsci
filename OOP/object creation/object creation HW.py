import astronomy as a

print("\n\nTesting Sun\n")

s = a.Sun('sun', 696340, 1.989, 5600)

print(s.radius())

print(f'Radius is {s.radius()}')
print(f'Temperature is {s.temperature()}')
print(f'Volume should be 1.414336139666311e+18 = {s.volume()}')
print(f'Surface Area should be 6093299852082.22 = {s.surface_area()}')

s.change_name('The Sun')
print(f'\nThe new name should be The Sun = {s.name()}')

s.change_radius(1000)
print(f'\nRadius is {s.radius()}')
print(f'Volume should be 4188790204.7863903 = {s.volume()}')
print(f'Surface Area should be 12566370.614359172 = {s.surface_area()}')


print("\n\n\nTesting Tau Ceti\n")
tau_ceti = a.Sun('tau ceti', 551690, 1.557, 5071)


print(f'Radius is {tau_ceti.radius()}')
print(f'Temperature is {tau_ceti.temperature()}')
print(f'Volume should be 7.033539733032631e+17 = {tau_ceti.volume()}')
print(f'Surface Area should be 3824723884626.855 = {tau_ceti.surface_area()}')

tau_ceti.change_name('Tau Ceti')
print(f'\nThe new name should be Tau Ceti = {tau_ceti.name()}')


print("\n\n\nTesting Density\n")
d = a.Sun('sun', 696340, 1.989, 5600)
print(f'Density should be 1.4063e+12 = {d.density():.4e}')


print("\n\n\nTesting invalid changes\n")
d.change_name('')
print(f'The name should still be sun = {d.name()}')
d.change_radius(0)
print(f'Radius should still be 696340 = {d.radius()}')
d.change_radius(-5)
print(f'Radius should still be 696340 = {d.radius()}')


print("\n\n\nTesting SolarSystem\n")
system = a.SolarSystem(d)
print(f'Planet names should be [] = {system.planet_names()}')
print(f'Total moons should be 0 = {system.total_moons()}')
print(f'Largest planet should be None = {system.largest_planet()}')

earth = a.Planet('earth', 'terrestrial', 15, 6371)
jupiter = a.Planet('jupiter', 'gas giant', -110, 69911)
neptune = a.Planet('neptune', 'frozen gas giant', -214, 24622)

print(f'\nRadius of earth should be 6371 = {earth.radius()}')

system.add_planet(earth)
print(f'Planet names should be [\'earth\'] = {system.planet_names()}')
print(f'Largest planet should be earth = {system.largest_planet()}')

system.add_planet(jupiter)
system.add_planet(neptune)
print(f"\nPlanet names should be ['earth', 'jupiter', 'neptune'] = {system.planet_names()}")
print(f'Largest planet should be jupiter = {system.largest_planet()}')
print(f'Total moons should be 0 = {system.total_moons()}')

earth.add_moon('Moon')
for moon in ['Io', 'Europa', 'Ganymede', 'Callisto']:
    jupiter.add_moon(moon)

print(f'\nEarth should have 1 moon = {earth.num_moons()}')
print(f'Jupiter should have 4 moons = {jupiter.num_moons()}')
print(f'Total moons should be 5 = {system.total_moons()}')
