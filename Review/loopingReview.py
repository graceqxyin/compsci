##looping practice excercises

import random

##q1

##def order(w, x, y, z):
##    switch_value = 0
##
##    while w > x or x > y or y > z:
##        if w > x:
##            switch_value = w
##            w = x
##            x = switch_value
##            print("swapped w with x")
##
##        if x > y:
##            switch_value = x
##            x = y
##            y = switch_value
##            print("swapped x with y")
##
##        if y > z:
##            switch_value = y
##            y = z
##            z = switch_value
##            print("swapped y with z")
##
##    print(f'{w} {x} {y} {z}')
##
##order(3, 9, 2, 7)
##order(10, 9, 8, 7)
##order(1, 3, 2, 4)
        
##q2
##def find_power(goal):
##    power = 1
##    current_num = 0
##
##    while current_num < goal:
##        power += 1
##        current_num = 2 ** power
##
##    power += -1
##    current_num = 2**power
##
##    return current_num
##
##
##print(find_power(6))
##print(find_power(67))

##q3
##
##def print_windchill():
##    
##    for speed in range (0, 41, 5):
##        for temp in range (40, -46, -5):
##            windchill = 13.12 + (0.6215 * temp) - (11.37 * ( speed ** 0.16)) + \
##                        0.3965 * temp * (speed ** 0.16)
##            print(f'speed: {speed:>3} temp: {temp:>3} windchill: {windchill:>3.1f}')
##
##print_windchill()

##q4

def hailstone():
    n = random.randint(1, 30)
    counter = 0

    print(n)

    while n != 1:
        if n % 2 == 1:
            n = (n*3) + 1
        elif n % 2 == 0:
            n = n/2
        
        counter += 1
        print(f'n = {n}, step {counter}')

hailstone()




                  
        
