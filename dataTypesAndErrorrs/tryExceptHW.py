##TRY/EXCEPT HW

def count_evens(nums):
    count = 0
    try:
        for n in nums:
            if n % 2 == 0:
                count += 1
        print(count)
        return count

    except TypeError:
        print(f'TypeError, was given {nums}')

count_evens([1, 5, 2, 5, 6, 3, 9]) #2
count_evens([1, 5, 5, 6, 3, 9]) #1
count_evens([2, 6, 8, 4, 7, 6]) #5
count_evens(['a', 'b', 5, 6, 3])
count_evens(156)
count_evens('123052436')


def get_last_name(student):
    return student["last_name"]
    
def main():
    
    student = {"name": "Sam Blainey", "courses": "ICS4U, MCV4U, SBIO4U"}

    name = get_last_name(student)
    print("All exceptions caught! Good job!")
    print(f'The student\'s last name is {name}')

main()
