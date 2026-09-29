##strings

##make_out_word
##
##def make_out_word(out, w):
##    new_string = out[:2] + w + out[2:]
##    return new_string
##
##print(make_out_word('<<>>', 'Yay'))

##first_half
##
##def first_half(w):
##    first_half = w[:int(len(w)/2)]
##    print(first_half)
##
##first_half('WooHoo')
##first_half('HelloThere')

##left_two
##
##def left2(w):
##    w = w[2:] + w[:2]
##    print(w)
##
##left2('Hello')
##left2('java')
##left2('Hi')

##count_hi
##
##def count_hi(s):
##    count = 0
##    count = s.count('hi')
##    print(count)
##
##
##count_hi('abc hi ho')
##count_hi('ABChi hi')
##count_hi('hihi')

##cat dog
##
##def cat_dog(s):
##    cats = s.count('cat')
##    dogs = s.count('dog')
##
##    if cats == dogs:
##        print("true")
##        return True
##
##    else:
##        print('false')
##        return False
##    
##cat_dog('catdog')
##cat_dog('catcat')
##cat_dog('1cat1cadodog')

##end_other
##
##def end_other(a, b):
##  a = a.lower()
##  b = b.lower()
##  
##  check = ''
##  
##  if len(a) > len(b):
##    
##    for i in range(len(b)):
##      check = a[-i-1] + check
##      print(check)
##      print(b)
##      
##    if check == b:
##      return True
##    else: 
##      return False
##  else:
##    for i in range(len(a)):
##      check = b[-i-1] + check
##    
##    if check == a:
##      return True
##    else:
##      return False
##            
##
##print(end_other('Hiabc', 'abc')) #→ True
##print(end_other('AbC', 'HiaBc')) #→ True
##print(end_other('abc', 'abXabc')) #→ True

##q2
##
##def is_palindrome(w):
##    if w[::-1] == w:
##        return True
##    else:
##        return False
##
##print(is_palindrome('appleelppa'))
##print(is_palindrome('asdhljad'))

##q3

def rotman13(word):
    number = 0
    numbers_list = []

    new = ''
    
    for char in word:
        
        number = int(ord(char))
        number += -1
        numbers_list.append(number)

    for num in numbers_list:
        
        new += str(chr(num))

    print(new)

rotman13('jolly')
rotman13('happy')










    

    
