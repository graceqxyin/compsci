##Recursion HW

def reverse_word(word):
    if len(word) == 1:
        return word
    else:
        new_letter = word[-1:]
        other_letters = reverse_word(word[:-1])
        new_word = new_letter + other_letters
        
        return new_word

print(reverse_word("helloo world"))
pineapple = "pineapple"
print(pineapple[:-1])


        
