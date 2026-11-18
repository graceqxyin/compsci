

#OUT OF PLACE SORT

##def selection_sort(a_list):
##
##    ##sorted <-- empty list of n length
##    sorted_list = []
##    ##repeat n times
##    for i in range(0, len(a_list)):
##        
##    
##        ##set the first element as the minimum
##        minimum = a_list[0]
##        ##for each of the elements in list from (1 ... n)
##        for i in range(1,len(a_list)):
##            if a_list[i] < minimum:
##                minimum = a_list[i]
##            
##       
##        a_list.remove(minimum)
##        sorted_list.append(minimum)
##        
##    a_list.extend(sorted_list)
##      
##numbers = [8, 8, 18, 13, 36, 0, 2, -2, -5]
##
##selection_sort(numbers)
##print(numbers)






#IN PLACE SORT
#Algorithm provided by visualgo.net

def selection_sort(a_list):
    ##repeat (numOfElements - 1) times
    for i in range(0, len(a_list)-1):
        ##  set the first unsorted element as the minimum
        minimum_index = i
        unsorted_index = i 
        
        ##  for each of the unsorted elements
        for index in range(unsorted_index, len(a_list)):
                       
            ##    if element < curretMinimum
            if a_list[index] < minimum_index:
                minimum_index = index
                
            ##      set element as new minimum
            a_list[unsorted_index], a_list[minimum_index] = \
                                    a_list[minimum_index], a_list[unsorted_index]

            a_list[unsorted_index] = dffhjnsfhm
        ##  swap minimum with first unsorted position
        
        


numbers = [8, 8, 18, 13, 36, 0, 2, -2, -5]
selection_sort(numbers)
print(numbers)





    
