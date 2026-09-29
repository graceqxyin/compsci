##Python review gr 12 compsci

import math

##makes10
##
##def makes10(a, b):
##    if a == 10 or b == 10 or a + b == 10:
##        return True
##    else:
##        return False
##
##print(makes10(10, 9))
##print(makes10(5, 6))
##print(makes10(1, 3))

##near_hundred
##
##def near100(num):
##    if num < 100:
##        if num + 10 >= 100:
##            return True
##        else:
##            return False
##    elif num > 100:
##        if num - 10 <= 100:
##            return True
##        else: return False
##
##print(near100(90))
##print(near100(93))
##print(near100(89))

##monkey trouble
##
##def monkey_trouble(a, b):
##
##    if a == True and b == True or a == False and b == False:
##        return True
##    else:
##        return False
##
##print(monkey_trouble(True, False))
##print(monkey_trouble(True, True))
##print(monkey_trouble(False, False))

##parrot trouble
##
##def parrot_trouble(talking, hour):
##    if hour < 7 or hour > 20:
##        if talking == True:
##            return True
##        else:
##            return False
##    else:
##        return False
##
##print(parrot_trouble(True, 6))
##print(parrot_trouble(True, 8))
##print(parrot_trouble(False, 22))

##pos_neg
##
##def pos_neg(a, b, negative):
##    if negative == True:
##        if a < 0 and b < 0:
##            return True
##        else:
##            return False
##
##    else:
##        if a < 0 or b < 0:
##            return True
##        else:
##            return False
##
##print(pos_neg(1, -1, False))
##print(pos_neg(-1, 1, False))
##print(pos_neg(-4, -5, True))

##sum_double
##
##def sum_double(a, b):
##
##    new_sum = a + b
##
##    if a + b == a * 2:
##        return new_sum
##    else:
##        return new_sum*2
##
##print(sum_double(1, 2))
##print(sum_double(2, 3))
##print(sum_double(4, 4))

## excercise 2

##circle = 4/3 * math.pi * (5**3)
##print(circle)

##price = 24.95
##price = (price * 0.6)
##
##copies = 60
##shipping = 3 + ((copies-1)*0.75)
##
##price = price + shipping
##print(price)

##easy_pace = (8*60) + 15
##tempo_pace = (7*60) + 12
###seconds per mile
##
##easy_distance = 2
##tempo_distance = 3
##
##easy_time = easy_distance*easy_pace
##tempo_time = tempo_distance*tempo_pace
##
##total_time = easy_time+tempo_time
##total_minutes = total_time//60
##
##time_left = (6*60) + 52
### in minutes since midnight
##time_home_minutes = time_left + total_minutes
##time_home_hour = time_home_minutes//60
##time_home_minutes = time_home_minutes%60
##print(f'You get home at {time_home_hour}:{time_home_minutes}')

## excercise 3

principle = 110000
interest = 0.0725 / 12
payments = 30 * 12

mortgage = principle * (interest/((1-(1+interest))**(-1*payments)))

print(mortgage)


















