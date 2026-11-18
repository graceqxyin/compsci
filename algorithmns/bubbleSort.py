
def bubble_sort(a_list):
    swapped = True
    index_last_unsorted = len(a_list)

    while swapped:
        swapped = False

            #don't include optimization until basics work
        for i in range(0, index_last_unsorted-1):

            print(i, 'for each set comparisons')
            #goes through each item in the list

            left_element = a_list[i]
            right_element = a_list[i+1]
    
            if left_element > right_element:
    
                ##swap(left_element, right_element)
                a_list[i], a_list[i+1] = a_list[i+1], a_list[i]
                swapped = True

                
        index_last_unsorted -= 1
        print(a_list)
        input()


        #put prints everywhere to check everything works


##a = [5, 4, 6, 2, 4, 6, 7, 8, 1]
##bubble_sort(a)
##print(a)

a = [1, 2, 3, 5, 4]
bubble_sort(a)
print(a)
#identifies it was already sorted and did not do any comparisons
