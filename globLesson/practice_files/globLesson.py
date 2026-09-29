##glob practice with example submissions

import glob

cards = glob.glob('*ard*.py')
for file in cards:
    print(file)

print('\n')

colors = glob.glob('*olour*.py')
for file in colors:
    print(file)
