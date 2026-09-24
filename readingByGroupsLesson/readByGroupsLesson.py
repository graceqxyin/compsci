##reading by groups

##q1

eng_to_braille_dict = {'a':'xooooo', 'b':'xoxooo', 'c':'xxoooo', \
                      'd':'xxoxoo', 'e':'xooxoo', 'f':'xxxooo', \
                      'g':'xxxxoo', 'h':'xoxxoo', 'i':'oxxooo', \
                      'j':'oxxxox', 'k':'xoooxo', 'l':'xoxoxo', \
                      'm':'xxooxo', 'n':'xxoxxo', 'o':'xooxxo', \
                      'p':'xxxoxo', 'q':'xxxxxo', 'r':'xoxxxo', \
                      's':'oxxoxo', 't':'oxxxxo', 'u':'xoooxx', \
                      'v':'xoxoxx', 'w':'oxxxox', 'x':'xxooxx', \
                      'y':'xxoxxx', 'z':'xooxxx'}

def create_braille_to_eng_dict(eng_to_braille):

    braille_to_eng_dict = {}
    
    for key in eng_to_braille:
        swap_value = eng_to_braille[key] #gets dictionary value
        braille_to_eng_dict[swap_value] = key #makes new dictionary

    return braille_to_eng_dict
                      

def parse_braille_file(filename):

    with open(filename, 'r') as braille_file:
        letter_tops = []
        letter_middles = []
        letter_bottoms = []

        line_splits = []

        temporary_tuple = ()
        counter = 0 #this keeps track of line being 1/2/3

        for line in braille_file:
            
            for i in range(int((len(line)-1)/2)):
                temporary_tuple = (line[2*i], line[2*i+1])
                #after = there weren't any brackets, no tuples existed
            
                if counter == 0:
                    letter_tops.append(temporary_tuple)

                elif counter == 1:
                    letter_middles.append(temporary_tuple)
                    

                elif counter == 2:
                    letter_bottoms.append(temporary_tuple)

                counter += 1
                line_splits.append('')

                if counter == 3:
                    counter = 0

            line_splits.append('line break')
                

        #converge the separate tops, middles, and bottoms lists
        paragraph = []
        sentence = []
        letter = '' #start with letters

        for i in range(int((len(letter_tops)-1)/2)):

            letter = ''
            
            top = letter_tops[i]
            top = top[:]
            
            middle = letter_middles[i]
            middle = middle[:]
            
            bottom = letter_bottoms[i]
            bottom = bottom[:]

            letter = top + middle + bottom

            sentence.append(letter)

            if line_splits[2*i] == 'line break':
                paragraph.append(sentence)
                sentence = []

    return paragraph
        

def decode_phrase(some_braille, braille_dict):

    decoded_sentence = ''
    
    for sentence in some_braille:

        for letter in sentence:

            decoded_letter = braille_dict[letter]
            decoded_sentence = decoded_sentence + decoded_letter

            print(decoded_letter)

        print(decoded_sentence)
    


braille_to_eng_dict = create_braille_to_eng_dict(eng_to_braille_dict)

braille_text = parse_braille_file('data22.txt')

decode_phrase(braille_text, braille_to_eng_dict)
