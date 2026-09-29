##functions review

##think like a computer scientist
##2
##
##def give_day(number):
##    number = int(number)
##    if number == 0:
##        return "Sunday"
##    elif number == 1:
##        return "Monday"
##    elif number == 2:
##        return "Tuesday"
##    elif number == 3:
##        return "Wednesday"
##    elif number == 4:
##        return "Thursday"
##    else:
##        return None
##
##print(give_day(2))
##print(give_day(5))

##6
##
##def give_days(name):
##    name = name.upper()
##    if name == "JANURARY":
##        return 31
##    if name == "FEBURARY":
##        return 28
##print(give_days("feburary"))

##7
##
##def to_secs(hours, mins, secs):
##    hours = hours * 3600
##    mins = mins * 60
##    secs = hours + mins + secs
##    return secs
##
##print(to_secs(2, 30, 10)) #== 9010)
##print(to_secs(2, 0, 0)) #== 7200)
##print(to_secs(0, 2, 0)) #== 120)
##print(to_secs(0, 0, 42)) #== 42)
##print(to_secs(0, -10, 10)) #== -590)

##8
##
##def to_secs(hours, mins, secs):
##    hours = hours * 3600
##    mins = mins * 60
##    secs = hours + mins + secs
##
##    secs = int(secs)
##    
##    return secs
##
##print(to_secs(2.5, 0, 10.71)) #== 9010)
##print(to_secs(2.433,0,0)) #== 8758)

####9
##def hours_in(secs):
##    hours = secs // 3600
##    return hours
##
##def minutes_in(secs):
##    secs = secs%3600
##    mins = secs // 60
##    return mins
##
##def seconds_in(secs):
##    secs = secs % 3600
##    secs = secs % 60
##    return secs
##
##print(hours_in(9010)) #== 2)
##print(minutes_in(9010)) #== 30)
##print(seconds_in(9010)) #== 10)

##13
##
##def slope(x1, y1, x2, y2):
##    rise = x1 - x2
##    run = y1 - y2
##
##    if run == 0:
##        return "Error, division by zero"
##    
##    slope = rise / run
##    return slope
##
##print(slope(5, 3, 4, 2)) #== 1.0)
##print(slope(1, 2, 3, 2)) #== 0.0)
##print(slope(1, 2, 3, 3)) #== 0.5)
##print(slope(2, 4, 1, 2)) #== 2.0)

##16
##
##def is_factor(f, n):
##    if n % f == 0:
##        return True
##    else:
##        return False
##
##print(is_factor(3, 12))
##print(is_factor(5, 12))
##print(is_factor(7, 14))
##print(is_factor(7, 15))
##print(is_factor(1, 15))
##print(is_factor(15, 15))
##print(is_factor(25, 15))

##17 (uses code from 16)
##
##def is_multiple(m, n):
##    if is_factor(n, m):
##        return True
##    else: return False
##
##print(is_multiple(12, 3))
##print(is_multiple(12, 4))
##print(is_multiple(12, 5))
##print(is_multiple(12, 6))
##print(is_multiple(12, 7))
    
######################################################################################

##q1
##
##def right_adj(s, n):
##    length = len(s)
##    spacing = " " * (n - length)
##    print(f'{spacing}{s}')
##
##right_adj("allen", 10)

####q2
##step || var name || value
##
##main || x || 1
##main || y || 1
##
##c || x || 1
##c || y || 5
##c || z || 3
##c || sum || 9
##c || pow || b(sum)**2
##
##b || z || 9
##b || prod || a(z,z)
##
##a || x || 9
##a || y || 9
##a || x || 10
##a || return || 90
##
##b || prod || 90
##b || print || 9, 90
##b || return || 90
##
##c || pow || 8100
##
##def b(z):
## prod = a(z, z)
## print (z, prod)
## return prod
##
##def a(x, y):
## x = x + 1
## return x * y
##
##def c(x, y, z):
## sum = x + y + z
## pow = b(sum)**2
## return pow
##
##x = 1
##y = x + 1
##print( c(x, y+3, x+y))

##q3
##
##def is_digit(s):
##    for i in range(0, len(s)+1):
##        if s[i] not in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
##            return False
##            
##        else:
##            return True
##
##def is_float(s):
##    count_periods = s.count(".")
##    
##    if count_periods == 0 or count_periods >= 2:
##        return False
##    for index in range(0, len(s)+1):
##        if s[index] not in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]:
##            return False
##        else:
##            return True
##                
##
##print(is_digit("hello"))
##print(is_digit("78432"))
##
##print(is_float("123.123.123"))
##print(is_float("1328.231"))
##print(is_float("hellp"))

##q4
##
##def is_leapyear(y):
##
##    if y%100==0 and y%400==0:
##        return True
##
##    elif y%4==0 and y%100!=0:
##        return True
##        
##    else:
##        return False
##
##print(is_leapyear(2008))
##print(is_leapyear(1997))
##print(is_leapyear(2000))
##print(is_leapyear(1900))















