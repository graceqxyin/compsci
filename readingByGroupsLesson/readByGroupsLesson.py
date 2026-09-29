##reading by groups

##q1
##
##eng_to_braille_dict = {'a':'xooooo', 'b':'xoxooo', 'c':'xxoooo', \
##                      'd':'xxoxoo', 'e':'xooxoo', 'f':'xxxooo', \
##                      'g':'xxxxoo', 'h':'xoxxoo', 'i':'oxxooo', \
##                      'j':'oxxxox', 'k':'xoooxo', 'l':'xoxoxo', \
##                      'm':'xxooxo', 'n':'xxoxxo', 'o':'xooxxo', \
##                      'p':'xxxoxo', 'q':'xxxxxo', 'r':'xoxxxo', \
##                      's':'oxxoxo', 't':'oxxxxo', 'u':'xoooxx', \
##                      'v':'xoxoxx', 'w':'oxxxox', 'x':'xxooxx', \
##                      'y':'xxoxxx', 'z':'xooxxx', ' ':'oooooo'}
##
##def create_braille_to_eng_dict(eng_to_braille):
##
##    braille_to_eng_dict = {}
##    
##    for key in eng_to_braille:
##        swap_value = eng_to_braille[key] #gets dictionary value
##        braille_to_eng_dict[swap_value] = key #makes new dictionary
##
##    return braille_to_eng_dict
##                      
##
####def parse_braille_file(filename):
####
####    with open(filename, 'r') as braille_file:
####        letter_tops = []
####        letter_middles = []
####        letter_bottoms = []
####
####        line_splits = []
####
####        temporary_tuple = ()
####        counter = 0 #this keeps track of line being 1/2/3
####
####        for line in braille_file:
####            
####            for i in range(int(len(line)/2)):
####                temporary_tuple = (line[2*i], line[2*i+1])
####                #after = there weren't any brackets, no tuples existed
####            
####                if counter == 0:
####                    #print(f'counter is {counter}, {temporary_tuple}')
####                    letter_tops.append(temporary_tuple)
####
####                elif counter == 1:
####                    letter_middles.append(temporary_tuple)
####                    
####
####                elif counter == 2:
####                    letter_bottoms.append(temporary_tuple)
####
####                line_splits.append('')
####
####            counter += 1
####            #counter code wasn't working as it was running every 2 characters
####            #instead of at the end of each line
####
####            if counter == 3:
####                counter = 0
####
####            line_splits.append('line break')
####                
####
####        #converge the separate tops, middles, and bottoms lists
####        paragraph = []
####        sentence = []
####        letter = '' #start with letters
####
####        for i in range(int((len(letter_tops)-1)/2)):
####
####            letter = ''
####            
####            top = letter_tops[i]
####            top = top[:]
####            #print(f'{top} top')
####            
####            middle = letter_middles[i]
####            middle = middle[:]
####            #print(f'{middle} middle')
####            
####            bottom = letter_bottoms[i]
####            bottom = bottom[:]
####            #print(f'{bottom} bottom')
####
####            letter = top + middle + bottom
####
####            sentence.append(letter)
####
####            #print(line_splits)
####
####            if line_splits[2*i] == 'line break':
####                paragraph.append(sentence)
####                sentence = []
####
####    return paragraph
##
##def parse_braille_file(filename):
##
##    with open(filename, 'r') as braille_file:
##        letter_tops = []
##        letter_middles = []
##        letter_bottoms = []
##
##        letter = ''
##        sentence = []
##        dialogue = []
##
##        for i in range(5):
##
##            line = braille_file.readline()
##
##            for i in range(int(len(line)/2)):
##                letter_tops.append(line[2*i:2*i+2])
##
##            line = braille_file.readline()
##
##            for i in range(int(len(line)/2)):
##                letter_middles.append(line[2*i:2*i+2])
##
##            line = braille_file.readline()
##
##            for i in range(int(len(line)/2)):
##                letter_bottoms.append(line[2*i:2*i+2])
##
##            #format letters, clear tops/middles/bottoms lists, add to sentence
##
##            for i in range(len(letter_tops)):
##                letter = letter + letter_tops[i]
##                letter = letter + letter_middles[i]
##                letter = letter + letter_bottoms[i]
##
##                sentence.append(letter)
##
##                letter = ''
##
##            letter_tops = []
##            letter_middles = []
##            letter_bottoms = []
##
##            dialogue.append(sentence)
##
##            sentence = []
##
##        return dialogue
##
##                
##
##
##def decode_phrase(some_braille, braille_dict):
##
##    decoded_sentence = ''
##    
##    for sentence in some_braille:
##
##        for letter in sentence:
##            #print(letter)
##
##            braille_letter = ''
##
##            for i in range(len(letter)):
##                braille_letter = braille_letter + letter[i]
##                #print(braille_letter)
##
##            decoded_letter = braille_dict[braille_letter]
##            decoded_sentence = decoded_sentence + decoded_letter
##
##            #print(decoded_letter)
##
##        print(decoded_sentence)
##        decoded_sentence = ''
##    
##
##
##braille_to_eng_dict = create_braille_to_eng_dict(eng_to_braille_dict)
##
##braille_text = parse_braille_file('data22.txt')
##
##decode_phrase(braille_text, braille_to_eng_dict)

##q2

def parse_price_and_coupons():
    with open('coupon_data.txt', 'r') as purchase_file:

        items_bought = purchase_file.readline()

        total = 0

        for i in range(int(items_bought)):
            price = float(purchase_file.readline())
            total += price

        print(f'pre-couponing total: ${total:.2f}')

        coupons_used = purchase_file.readline()

        percent_coupons = []
        flat_coupons = []
        tax_coupons = []
        bogo_coupons = []

        for i in range(int(coupons_used)):
            coupon = purchase_file.readline()

            if '%' in coupon:
                percent_discount = 1-(int(coupon.replace('%', ''))/100)
                total = total * percent_discount

                percent_coupons.append(f'{coupon} off')

            if '$' in coupon:
                flat_discount = int(coupon.replace('$', ''))
                total = total - flat_discount

                flat_coupons.append(f'{coupon} off')

            if 'TAX' in coupon:
                total = total * 0.87

                tax_coupons.append(f'13% HST off')

            if 'BOGO' in coupon:
                bogo_coupons.append(f'BOGO sale')

        print(f'post-couponing total: ${total:2.f}')
        print(f'coupons used:\n{percent_coupons}\n\n{flat_coupons}\n{tax_coupons}\n{bogo_coupons}')

parse_price_and_coupons()
#make lists to store coupons























