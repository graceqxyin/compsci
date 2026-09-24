##File reading lesson


##q1
##
##with open('allStudents.txt', 'r') as student_file:
##
##    gr_9_list = []
##    gr_10_list = []
##    gr_11_list = []
##    gr_12_list = []  
##
##    for student in student_file:
##        student = student.strip().split('\t')
##
##        grade = int(student[0])
##        last_name = student[1].title()
##        first_name = student[2].capitalize()
##
##        name = f'{first_name} {last_name}'
##
##        if grade == 9:
##            gr_9_list.append(name)
##
##        elif grade == 10:
##            gr_10_list.append(name)
##
##        elif grade == 11:
##            gr_11_list.append(name)
##
##        else:
##            gr_12_list.append(name)
##
##
##def print_students():
##    print('gr. 9\'s\n')
##    for i in range(5):
##        print(gr_9_list[i])
##
##    print('\ngr. 12\'s\n')
##    for i in range(5):
##        print(gr_12_list[i])
##
##print_students()

##q2
##
##with open('emailAddresses.txt', 'r') as email_file:
##
##    hdsb = []
##    gmail = []
##    yahoo = []
##    hotmail = []
##    
##    invalid_emails = []
##
##    for email in email_file:
##        provider = email.strip().split('@')
##        provider = provider[1]
##        provider = provider.split('.')
##        provider = provider[0]
##
##        if provider == 'hdsb':
##            hdsb.append(email)
##
##        elif provider == 'gmail':
##            gmail.append(email)
##
##        elif provider == 'yahoo':
##            yahoo.append(email)
##
##        elif provider == 'hotmail':
##            hotmail.append(email)
##
##        else:
##            invalid_emails.append(email)
##
##def print_emails():
##
##    print('HDSB\n')
##    for i in range(5):
##        print(hdsb[i])
##
##    print('\nHOTMAIL\n')
##    for i in range(5):
##        print(hotmail[i])
##
##    print('\nINVALID EMAIL\n')
##    for i in range(5):
##        print(invalid_emails[i])
##
##
##print_emails()

##q3

with open('contra.txt', 'r') as poem_file:

    acrostic = ''

    for line in poem_file:

        dialogue = line.split(':')
        dialogue = dialogue[1] #gets rid of name
        dialgoue = dialogue.strip

        dialogue.split('.') #each sentence is an item in dialogue

        for sentence in dialogue:

            first_letter = sentence[0]
            acrostic = acrostic + first_letter

print(acrostic)

def acrostic2():
    acrostic2 = ''

    #need only to read first letter per line (a line may have multiple sentences)

    dialogue = acrostic.split('.')

    for sentence in dialogue:
        sentence = sentence.strip()
        
        first_letter = sentence[0]
        acrostic2 = acrostic2 + first_letter

        print(acrostic2)

acrostic2()

        
        
