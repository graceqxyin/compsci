##BASE 10 --> BINARY

##8-BIT
def convert_to_binary(number):
    counter = 0
    while (2**counter) < number:
        counter += 1

    if number == 1:
        return '1'
    elif number == 0:
        return '0'
    else:
        number -= 2**counter
        output = '1' + convert_to_binary(number)

        return output

print(convert_to_binary(8))
print(convert_to_binary(73))
print(convert_to_binary(127))
