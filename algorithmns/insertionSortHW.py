## insertion sort
## COMPSCI HW OCT 14

def ins_sort(a_list):
    
    minimum = a_list[0]

    for i in range(0, len(a_list)-1):
        if a_list[i] < minimum:
            minimum = a_list[i]
    
    a_list.remove(minimum)
    a_list.insert(0, minimum) #wow look it's insert
    
    print("\nmoved minimum to start:", a_list)

    starting_index = 1

    for element in a_list[starting_index:]:
        minimum = a_list[starting_index]
        print('starting on number:', minimum)

        for i in range(starting_index, len(a_list)):

            print('looking at:', a_list[i])
            
            if a_list[i] < minimum:
                minimum = a_list[i]
                print(f'NEW minimum: {minimum}')

        #must remove values backwards
        search_index = -1
        while a_list[search_index] != minimum:
            search_index += -1
        a_list.pop(search_index)
        print('popped minimum:', a_list)
        
        a_list.insert(starting_index, minimum)
        print('inserted minimum at:', starting_index, a_list)
        starting_index += 1

        print(f'\n{a_list}')

##numbers =  [29, 14, 37, 10, 14]
##print(numbers)
##ins_sort(numbers)

numbers = [101, 1000, 278, -42, 10, 6000698, 9800, 124]
print(numbers)
ins_sort(numbers)

##there is a way to do this with a_list[i] < x, to just move the minimum
##up by swapping with the previous
