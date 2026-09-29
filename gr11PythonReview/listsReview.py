##lists review

##common_end
##
##def common_end(a, b):
##  if a[0] == b[0] or a[-1] == b[-1]:
##    return True
##    
##  else:
##    return False

##middle_way
##
##def middle_way(a, b):
##  new_list = []
##  new_list.append(a[1])
##  new_list.append(b[1])
##  return new_list

##sum3
##
##def sum3(nums):
##  total = 0
##  for i in range(len(nums)):
##    total += nums[i]
##    
##  return total

##has23
##
##def has23(nums):
##  for element in nums:
##    if element == 2 or element == 3:
##      return True
##  return False

##count_evens
##
##def count_evens(nums):
##  count = 0
##  for element in nums:
##    if element % 2 == 0:
##      count += 1
##  return count

##big_diff
##
##def big_diff(nums):
##  difference = 0
##  for element in nums:
##    for i in range(len(nums)):
##      new_difference = element - nums[i]
##      if new_difference > difference:
##        difference = new_difference
##  return difference

##centered_avg
##
##def centered_average(nums):
##  max_num = 0
##  
##  for element in nums:
##    if element > max_num:
##      max_num = element
##  
##  min_num = max_num
##  
##  for element in nums:
##    if element < min_num:
##      min_num = element
##      
##  nums.remove(max_num)
##  nums.remove(min_num)
##  
##  avg = sum(nums) // len(nums)
##  
##  return avg

##q4
##
##def is_sorted(a_list):
##
##    sorted_status = True
##    
##    for i in range(0, len(a_list)-1):
##        if a_list[i] <= a_list[i+1]:
##            sorted_status = True
##
##        else:
##            sorted_status = False
##
##    print(sorted_status)
##
##is_sorted([1,2,2])
##is_sorted(['b','a'])

##q5
##
##def has_duplicates(a_list):
##
##    duplicate_status = False
##    
##    for element in a_list:
##
##        new_list = a_list[a_list.index(element)+1:]
##        
##        for item in new_list:
##            if element == item:
##                duplicate_status = True
##
##    print(duplicate_status)
##
##has_duplicates([1,2,2])
##has_duplicates(['b','a'])

##q6

import random

random_nums = []

for i in range(100):
    random_num = random.randint(0, 9)
    random_nums.append(random_num)

def check_stats():
    zeroes = random_nums.count(0)
    ones = random_nums.count(1)
    twoes = random_nums.count(2)
    threes = random_nums.count(3)
    fours = random_nums.count(4)
    fives = random_nums.count(5)
    sixes = random_nums.count(6)
    sevens = random_nums.count(7)
    eights = random_nums.count(8)
    nines = random_nums.count(9)

    print(f'There are: \n{ones:<3} 1\'s\n{twoes:<3} 2\'s\n{threes:<3} 3\'s\n{fours:<3} 4\'s\n{fives:<3} 5\'s\n{sixes:<3} 6\'s\n{sevens:<3} 7\'s\n{eights:<3} 8\'s\n{nines:<3} 9\'s\n')

check_stats()



















