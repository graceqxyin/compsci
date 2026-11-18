##searching HW

##1
##check for: value is at end of list, value is at front of list,
##value is duplicated, and if value does not exist

##def linear_search(value, a_list):
##    indexes = []
##    for i in range(0, len(a_list)):
##        if a_list[i] == value:
##            indexes.append(i)
##
##    if len(indexes) >= 1:     
##        print(True, "at indexes", indexes)
##    else:
##        print(False)
##
##a_list = [1, 4, 7, 8, 2, 3, 0, 6]
##linear_search(6, a_list)

##a_list = [7, 6, 1, 3, 0, 2, 8, 9]
##linear_search(6, a_list)

##a_list = [1, 8, 6, 5, 7, 6, 0, 8]
##linear_search(6, a_list)

##a_list = [5, 1, 8, 2, 9, 9, 7, 8]
##linear_search(6, a_list)

##2
##check for:
#item exists in start of list
#in middle of list
#at end of list

#is duplicated in list

#should be in start of list but doesn't exist
#should be in middle but doesn't exist
#should be at the end but doesn't exist

def binary_search(value, a_list):
    leftmost = 0
    rightmost = len(a_list)-1
    middle = (leftmost+rightmost)//2

    indexes_found = []

    while middle != value:
        if rightmost < leftmost:
            print(f'{value} not found')
            return
        
        middle = (leftmost+rightmost)//2
        
        if a_list[middle] < value:
            leftmost = middle + 1
            
        elif a_list[middle] > value:
            rightmost = middle - 1
            
        else:
            indexes_found.append(middle)
            print(f"{value} at {middle} at indexes {indexes_found}")
            a_list.pop(middle)

a_list = [1, 6, 6, 7, 8, 8, 9, 9, 9, 10]

binary_search(1, a_list)
binary_search(7, a_list)
binary_search(10, a_list)
print("\n")
binary_search(9, a_list)
print("\n")
binary_search(0, a_list)
binary_search(4, a_list)
binary_search(11, a_list)
    
