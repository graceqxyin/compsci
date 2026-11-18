##ENCODE MSG testing

def encode_message(message):
    if len(message) <= 0:
        return ''
    #provided a string, returns a string

    #spaces removed
    counter = 0
    for character in message:
        if character == ' ':
            message = message.replace(character, '')
            
    
    
    #encoding returned in upper case
    message = message.upper()
    
    #switch the first character with the last character
    if len(message) > 1:
        message = message[-1] + message[1:-1] + message[0]
    
    #GOLD > DOLG
    
    #switch every pair of characters
    #don't bother with .replace()
    for i in range(len(message)//2):
        swapped = message[:2*i]
        left = message[2*i]
        right = message[2*i+1]
        message = swapped + right + left + message[2*i+2:]
    #CLOVER > RLOVEC > LRVOCE

    return message

print('\nTest case - empty string')
result = encode_message('')
print(result, result == '')

print('\nTest case - one character string')
result = encode_message('A')
print(result, result == 'A')

print('\nTest case - one character + spaces')
result = encode_message('    A     ')
print(result, result == 'A')

print('\nTest case - 4 characters and no space')
result = encode_message('GOLD')
print(result, result == 'ODGL')

print('\nTest case - 6 lowercase characters and 2 spaces')
result = encode_message('clov  er')
print(result, result =='LRVOCE')
