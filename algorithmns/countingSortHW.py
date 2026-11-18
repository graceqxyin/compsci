##counting sort

##scenario 1: negative numbers

##def count_sort(a_list):
##    counting_list = []
##    
##    min_value = min(a_list)
##    offset = min_value
##    max_value = max(a_list)
##
##    for i in range(0, max_value-min_value+1):
##        counting_list.append(0)
##    print(counting_list)
##
##    for number in a_list:
##        counting_list[number + (-offset)] +=1
##    print(counting_list)
##
##    sorted_list = []
##
##    for i in range(len(counting_list)):
##        
##        counter = counting_list[i]
##        
##        while counter != 0:
##            sorted_list.append(i+offset)
##            counter -= 1
##    print(sorted_list)
##
##    a_list.clear()
##    a_list.extend(sorted_list)

##numbers = [-3, -2, -1, -1, -1, 2, 3, 3, 4, -2, 2, 2, 1, -3]
##print(numbers)
##count_sort(numbers)

##scenario 2: counting 600-605

##numbers = [600, 602, 603, 605, 604, 600, 600, 604, 602]
##print(numbers)
##count_sort(numbers)

##scenario 3: working with money

##lotsOfMoney.txt

def read_in(filename):

    count_money = {}

    with open(filename, 'r') as file_in:
        for line in file_in:
            money_amt = float(line)
            #money_amt = f'${money_amt}'
            if money_amt not in count_money:
                count_money[money_amt] = 0

            count_money[money_amt] += 1

    ##simplifying
    for item in count_money:
        count_money[item] = count_money[item] // 100

    #putting into list organized
    money_list = []
    
    for i in range(len(count_money)):
        minimum = min(count_money)
        for i in range(count_money[minimum]):
            money_list.append(minimum)
        ##learned dict.pop() from google
        count_money.pop(minimum)

    print(money_list)


read_in('lotsOfMoney.txt')




















