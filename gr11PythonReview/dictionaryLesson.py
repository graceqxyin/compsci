##Dictionaries Lesson

##q1
##
##def reformat(ddmmmyy):
##    parts_list = ddmmmyy.split('-')
##
##    day = parts_list[0]
##    
##    new_date = f'{day:>02}' + '/'
##
##    months = {'JAN':'01', 'FEB': '02', 'MAR': '03', 'APR': '04', 'MAY': '05', \
##              'JUN':'06'}
##
##    new_date = new_date + months[parts_list[1]] + '/'
##
##    new_date = new_date + '19' + parts_list[2]
##
##    print(new_date)
##    
##
##reformat('8-MAR-85')

##q2
##
##letter_map = {}
##
##def createLetterMap(shift):
##
##    original_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
##
##    for letter in original_alphabet:
##        numeric_letter = ord(letter) + shift
##        equivalent_letter = chr(numeric_letter)
##
##        letter_map[letter] = equivalent_letter
##
##def letterMap(word):
##    word = word.upper()
##    new_word = ''
##
##    for letter in word:
##        new_word = new_word + letter_map[letter]
##    
##    print(new_word)
##
##createLetterMap(13)
##letterMap('jolly')

##q3
##
##to_morse = {"A" : ".-", "B" : "-...", "C" : "-.-.", "D" : "-..", "E" : ".", \
##             "F" : "..-.", "G" : "--.", "H" : "....", "I" : "..", "J" : ".---", \
##             "K" : "-.-", "L" : ".-..", "M" : "--", "N" : "-.", "O" : "---", \
##             "P" : ".--.", "Q" : "--.-", "R" : ".-.", "S" : "...", "T" : "-", \
##             "U" : "..-", "V" : "...-", "W" : ".--", "X" : "-..-", "Y" : "-.--", \
##             "Z" : "--..", "0" : "-----", "1" : ".----", "2" : "..---", "3" : \
##             "...--", "4" : "....-", "5" : ".....", "6" : "-....", "7" : "--...", \
##             "8" : "---..", "9" : "----.", "." : ".-.-.-", "," : "--..--",\
##            '' : '', ' ':'/'}
##
##def reverseMorseDict(some_dict):
##    from_morse = {}
##
##    for key in some_dict:
##        current_value = some_dict[key]
##        from_morse[current_value] = key
##
##    return from_morse
##
##def decodeMorse(msg):
##    letter_list = msg.split(' ')
##    decoded_msg = ''
##
##    from_morse = reverseMorseDict(to_morse)
##    
##    for letter in letter_list:
##        decoded_msg = decoded_msg + from_morse[letter]
##
##    print(decoded_msg)
##
##decodeMorse('.... ..- -- .--. - -.-- / -.. ..- -- .--. - -.-- / ... .- - / --- -. / .- / .-- .- .-.. .-.. .-.-.-')
##decodeMorse('.... ..- -- .--. - -.-- / -.. ..- -- .--. - -.-- / .... .- -..  / .- / --. .-. . .- - / ..-. .- .-.. .-.. .-.-.-')
##decodeMorse('.- .-.. .-.. / - .... . / -.- .. -. --. ... / .... --- .-. ... . ... / .- -. -.. / .- .-.. .-.. / - .... . / -.- .. -. --. ... / -- . -. .-.-.-')
##decodeMorse('-.-. --- ..- .-.. -.. -. - / .--. ..- - / .... ..- -- .--. - -.-- / - --- --. . - .... . .-. / .- --. .- .. -. .-.-.- ')

####q4
##
##def match_price(meds, prices):
##
##    med_prices = {}
##    price_index = 0
##
##    print(len(meds))
##    print(len(prices))
##    
##    for item in meds:
##        if price_index < (len(prices)-1):
##            med_prices[item] = prices[price_index]
##
##        else:
##            med_prices[item] = 'N/A price'
##
##        price_index += 1
##
##prices = [3.98, 0.97, 2.97, 3.99, 3.98, 1.98, 3.98, 1.98, 1.98, 3.98, 2.98, 2.99, 3.97, 0.97, 1.99, 0.98, 0.97, 3.99, 2.99, 3.97, 3.99, 0.98, 3.97, 1.98, 2.99, 1.97, 2.98, 1.97, 0.98, 2.97, 3.97, 0.99, 1.97, 2.97, 2.99, 1.98, 0.98, 1.98, 1.97, 1.98, 2.99, 1.97, 0.98, 0.97, 1.99, 3.97, 2.99, 0.99, 3.98, 3.97, 3.97, 1.99, 3.97, 3.98, 1.98, 2.99, 2.97, 3.97, 3.99, 3.98, 3.99, 2.97, 0.97, 0.99, 1.97, 0.97, 2.99, 3.99, 0.99, 2.97, 0.98, 3.97, 1.99, 0.99, 1.97, 0.97, 0.97, 2.99, 0.99, 0.97, 3.97, 1.99, 2.98, 3.97, 3.99]
##meds = ['advil', 'aspirin', 'antacids', 'antibiotic ointment', 'anti-bacerial toweletters', 'automotive repair kits', 'baking tin', 'bandages', 'bandannas', 'baking soda', 'lighters', 'boxed food', 'bungee cords', 'cable ties', 'camping fuel', 'candles', 'canned fruits', 'canned meat', 'canned veggies', 'can openers', 'car towels', 'chewing gum', 'clothesline', 'coffee filters', 'combs', 'compact mirror', 'condiments', 'cotton balls', 'cokkie tins', 'cough drops', 'cutting boards', 'dental floss', 'digital thermometer', 'dish towels', 'dog food', 'duct tape', 'drop cloth', 'ear plugs', 'elastic hair bands', 'emergency cell phone chargers', 'epsom salts', 'eyeglass repair kit', 'facial tissues', 'gauze', 'gardening globes', 'hard candies', 'hydrogen peroxide', 'hand sanitizer', 'jarred foods', 'instant ice packs', 'knives', 'latex dishwashing gloves', 'lip balms', 'lotions', 'magnifying glass', 'matches', 'mesh laundry bag', 'nails', 'screws', 'plastic shoe container', 'rubbing alcohol', 'safety pins', 'salt with iodine', 'scrub buddies', 'sewing kit', 'shoe laces', 'soaps', 'socks', 'solar lights', 'spices', 'stell wool', 'sponges', 'sugar', 'super glue', 'sun hat', 'toothbrushes', 'tote bags', 'travel bottles', 'twine', 'utility pail', 'water', 'wet wipes']
##
##match_price(meds, prices)

##q5
##
##import random
##
##diectionary = {}
##
##def generate_empty_lists():
##    
##    for i in range(2, 13):
##        diectionary[i] = []
##
##def generate_sums():
##    for die1value in range(1, 7):
##        die_1 = die1value
##        
##        for die2value in range(1, 7):
##            die_2 = die2value
##
##            die_combo = (die_1, die_2)
##            die_sum = die_1 + die_2
##
##            diectionary[die_sum].append(die_combo)
##
##def print_diectionary():
##    for key in diectionary:
##        amt_combo = len(diectionary[key])
##        
##        print(f'{key} can be made from {amt_combo} combinations')
##    
##
##generate_empty_lists()
##generate_sums()
##print_diectionary()

##Q6. Which days overlap
###J3 from CCC 2023
##
##Starter code available here
##
##Identify the day that the most people can attend. Specifically the
#day with the highest frequency.
##There are 5 possible days named Day 1, Day 2, etc.
##
##Each person's availability is provided as a string of 5 characters.
#'Y' indicates 'can attend', '.' indicates 'can not attend'.
##'YY.Y.'  means person can attend Day 1, Day 2, Day 4
##
##If multiple days are possible report all possibilities
##
##qty = 3
##people_data = ['YY.Y.', '...Y.', '.YYY.']
##result --> Most overlap occurs Day 4
##
##qty = 5
##people_data = ['YY..Y', '.YY.Y', '.Y.Y.', '.YY.Y', 'Y...Y']
##result --> Most overlap occurs Day 2,5

days_available = {}

def set_up_days():
    for i in range (1,6):

        day_num = 'Day ' + f'{i}'
    
        days_available[day_num] = []

def organize_schedule(ppl_data):
    
    for schedule in ppl_data:

        day_index = 0
        
        for letter in schedule:

            day_index += 1
            day = 'Day ' + f'{day_index}'
            
            days_available[day].append(letter)

def check_availability():

    people_available = 0
    availability_list = []
    
    for day in days_available:
        
        people_available = days_available[day].count('Y')
        availability_list.append(people_available)

        #print(f'There are {people_available} people available')

    max_people = max(availability_list)

    for i in range(len(availability_list)):
        if availability_list[i] >= max_people:
            print(f'The most people are available on day {i}')
            

set_up_days()
organize_schedule(['YY..Y', '.YY.Y', '.Y.Y.', '.YY.Y', 'Y...Y'])
check_availability()
        



    
    
