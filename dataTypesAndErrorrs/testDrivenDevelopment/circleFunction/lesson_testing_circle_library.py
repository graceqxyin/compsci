import lesson_circle_library as lib
import math


def test_calculate_quadrant_area(fileout):
    ##formula: (pi*r^2)/4
    fileout.write('Testing for circle library function\n')
    fileout.write('calculate_quadrant_area\n')

    test_4(fileout)   
    test_5(fileout)    
    test_6(fileout) 
 
def test_4(fileout):
    case_name = 'Test case 3 - radius = -1, area = 0'

    result = lib.calculate_quadrant_area(-1)
    passed = result == 0
    fileout.write(f'{passed} - {case_name}\n')

def test_5(fileout):
    case_name = 'Test case 3 - radius = 1, area = 0.7853'

    result = lib.calculate_quadrant_area(1)
    passed = math.isclose(0.7853, result, abs_tol = 0.0001)
    print(result)
    fileout.write(f'{passed} - {case_name}\n')

def test_6(fileout):
    case_name = 'Test case 3 - radius = 0, area = 0'

    result = lib.calculate_quadrant_area(0)
    passed = result == 0
    fileout.write(f'{passed} - {case_name}\n')

def test_calculate_quadrant_perimeter(fileout):
    fileout.write('Testing for circle library function\n')
    fileout.write('calculate_quadrant_perimeter\n')

    test_1(fileout)   
    test_2(fileout)    
    test_3(fileout) 

def test_3(fileout):
    case_name = 'Test case 3 - radius = -1, perimeter = 0'

    result = lib.calculate_quadrant_perimeter(-1)
    passed = result == 0
    fileout.write(f'{passed} - {case_name}\n')
    
def test_2(fileout):
    case_name = 'Test case 2 - radius = 1, perimeter = 3.570796'

    result = lib.calculate_quadrant_perimeter(1)
    passed = math.isclose(3.57079, result, abs_tol = 0.00001)
    fileout.write(f'{passed} - {case_name}\n')

def test_1(fileout):
    case_name = 'Test case 1 - radius = 0, perimeter=0'

    result = lib.calculate_quadrant_perimeter(0)
    passed = result == 0
    fileout.write(f'{passed} - {case_name}\n')
    


def test_main():

    test_results_fileout = open("circle_library_testing.txt", "w")
    test_calculate_quadrant_perimeter(test_results_fileout)
    test_calculate_quadrant_area(test_results_fileout)


    test_results_fileout.close()
    


test_main()

