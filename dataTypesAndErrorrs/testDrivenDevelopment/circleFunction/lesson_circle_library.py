import math

def calculate_quadrant_perimeter(r):

    if r >= 0:
        perimeter = math.pi * r / 2 + 2*r
        return perimeter
    else:
        return 0


def calculate_quadrant_area(r):
    if r >= 0:
        area = math.pi*(r**2)/4
        return area
    else:
        return 0

def calculate_sector_perimeter(r, angle):
    #calculate the perimeter of the sector formed by the radius and the arc
    pass


def calculate_sector_area(r, angle):
    #calculate the area of the sector formed by the radius and the arc
    pass






