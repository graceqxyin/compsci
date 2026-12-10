import colour_starter_code_F2026 as col


c = col.Colour(255, 127, 80)

#Test colour object is initialized
print("\n\nTest colour object initialized AND has correct values")

print(isinstance(c, col.Colour))
print(c._red == 255 and c._green == 127 and c._blue ==  80)



#Test colour object initialization handles with values > max 255
print("\n\nTest colour object initialized with values > max 255")


try:
    c = col.Colour(300, 300, 300)
    print(c._red in range(0, 256) and c._green in range(0, 256) and c._blue in range(0, 256))
except:
    print("False\nAttributes are not reset to max of 255")

#Test colour object initialization handles with values < 0
print("\n\nTest colour object initialized with values < 0")

try:
    c = col.Colour(-100, -100, -100)
    print(c._red in range(0, 256) and c._green in range(0, 256) and c._blue in range(0, 256))
except:
    print("False\nAttributes are not reset to max of 255")





#Test colour object has functions to return attributes
print("\n\nTest colour object has functions to return attributes")
c = col.Colour(255, 127, 80)

try:
    print(c.red() == 255 and c.green() == 127 and c.blue() == 80)
except:
    print("False\nTrying to call functions .red() .green() .blue() failed")


#Test __str__ function created and returns correct value
print("\n\nTest __str__ function exists, returns correct value")

c = col.Colour(255, 127, 80)
try:
    print(c)
    print(c.__str__() == "(255, 127, 80)")
except:
    print("False\n__str__ call failed")


#Test __repr__ function created and returns correct value
print("\n\nTest __repr__ function exists, returns correct value")


c = col.Colour(255, 127, 80)
try:
    print(repr(c))
    print(c.__repr__() == "Colour(red=255, green=127, blue=80)" or \
          c.__repr__() == "Colour(red=255,green=127,blue=80)" or \
          c.__repr__() == "class Colour(red=255,green=127,blue=80)")
    print("Visual Check")
    print("Colour(red=255, green=127, blue=80)", c.__repr__())
except:
    print("False\n__repr__ call failed")
    print("Visual Check ---", c.__repr__())


#Test adding two colours together and correct data type returns
print("\n\nTest __add__ function exists, returns new colour, values in expected range")
c1 = col.Colour(10, 100, 50)
c2 = col.Colour(25, 35, 45)

try:
    c3 = c1 + c2
    print(isinstance(c3, col.Colour))
    
except:
    print("False\n__add__ does not return an instance of Colour")



#Test adding two colours together when expected values will be in range 0 - 256
print("\n\nTest __add__ function creates new colour with values < max")
c1 = col.Colour(10, 100, 50)
c2 = col.Colour(25, 35, 45)

try:
    c3 = c1 + c2
    if (c3._red == 35, c3._green == 135, c3._blue == 95):
        print("True")
    else:
        print("False, visual check to see what returned")
        print(c3)
except:
    print("False\n__add__ function values were not correct")



#Test adding two colours together and correct data type returns
print("\n\nTest __add__ function exists, returns new colour, values outside expected range")
c1 = col.Colour(200, 200, 200)
c2 = col.Colour(80, 90, 100)

try:
    c3 = c1 + c2
    print(isinstance(c3, col.Colour))
    
except:
    print("False\n__add__ does not return an instance of Colour")

    

#Test adding two colours together when expected values will result overflow the range 0 - 256
print("\n\nTest __add__ function handles new colour when expected values will result overflow the range 0 - 256")
c1 = col.Colour(100, 200, 250)
c2 = col.Colour(160, 100, 20)

try:
    c3 = c1 + c2
    print(c3._red in range(0, 256), c3._green in range(0, 256), c3._blue in range(0, 256))
except:
    print("False\n__add__ function values were not in accepted range 0-256")



#Test subtracting two colours together and correct data type returns
print("\n\nTest __sub__ function exists, returns new colour, values in expected range")
c1 = col.Colour(80, 90, 100)
c2 = col.Colour(10, 20, 30)

try:
    c3 = c1 - c2
    print(isinstance(c3, col.Colour))
    
except:
    print("False\n__sub__ does not return an instance of Colour")



#Test subtracting two colours together when values are in expected range (0 - 255)
print("\n\nTest __sub__ function handles new colour when expected values are in range 0 - 256")
c1 = col.Colour(100, 200, 250)
c2 = col.Colour(80, 100, 20)

try:
    c3 = c1 - c2
    if (c3._red in range(0, 256), c3._green in range(0, 256), c3._blue in range(0, 256)):
        print("True")
    else:
        print("False, visual check to see what returned")
        print(c3)
except:
    print("False\n__sub__ function values were not in accepted range 0-256")


#Test subtracting two colours together and correct data type returns
print("\n\nTest __sub__ function exists, returns new colour, values outside expected range")
c1 = col.Colour(10, 20, 30)
c2 = col.Colour(80, 90, 100)

try:
    c3 = c1 - c2
    print(isinstance(c3, col.Colour))
    
except:
    print("False\n__sub__ does not return an instance of Colour")



#Test subtracting two colours together when values are out of expected range (0 - 255)
print("\n\nTest __sub__ function handles new colour when expected values are out of range 0 - 256")
c1 = col.Colour(10, 20, 30)
c2 = col.Colour(100, 130, 150)

try:
    c3 = c1 - c2
    print(c3._red in range(0, 256), c3._green in range(0, 256), c3._blue in range(0, 256))
except:
    print("False\n__sub__ function values were not in accepted range 0-256")



#Test equality of two separate colours
print("\n\nTest __eq__ function. Same RGB values")
c1 = col.Colour(35, 99, 120)
c2 = col.Colour(35, 99, 120)
try:
    print(c1 == c2)
except:
    print("False\n__eq__ function did not work")



#Test comparison functions (__lt__, __gt__, __le__, __ge__ )
print("\n\nTest comparison functions")
c1 = col.Colour(50, 80, 180)
c2 = col.Colour(20, 20, 20)

print(c1 > c2)
print(c2 < c1)

c2 = col.Colour(50, 80, 180)

print(c1 <= c2)
print(c2 >= c1)

















      




    

