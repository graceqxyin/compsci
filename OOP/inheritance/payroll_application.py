import random
import employees_classes_lesson as e
import paycheck_class as p
import datetime as d

def today_date():
    date = d.datetime.today()

    return f'{date.year}-{date.month}-{date.day}'
    
def make_random_schedule(num_days):
    days = ['M', 'T', 'W', 'H', 'F', 'S', 'S']
        
    schedule = []
    while len(schedule) < num_days:
        day = random.choice(days)
        if day not in schedule:
            schedule.append(day)

    return schedule

    
def make_random_employees():

    names = ['Nabeela Gentry', 
'Ishika Lutz', 
'Sullivan Johnston', 
'Rhiannan Lambert', 
'Elijah Odling', 
'Hanna Salazar', 
'Kimora Nicholson', 
'Siobhan Samuels', 
'Bianka Steadman', 
'Sianna Franco', 
'Sierra Greaves', 
'Ailish Pemberton', 
'Katie Luna', 
'Jak Garcia', 
'Summer-Louise Hughes', 
'Riley Hancock', 
'Garfield Moss', 
'Karishma Hodgson', 
'Darren Castaneda', 
'Tasneem Dalton', 
'Leanne Turner', 
'Priyanka Read', 
'Mahnoor Paine', 
'Savannah Lamb', 
'Waseem Wynn', 
'Ruben Hartley', 
'Izzie Richardson', 
'Cem Scott', 
'Eren Hood', 
'Marc Lane']

    employee_list = []

    for i in range(2):
        name = random.choice(names)
        names.remove(name)
        salary = random.randrange(50000, 80000, 10000)
        id_num = random.randint(1000, 9999)
        m = e.Manager(name, ['M', 'T', 'W', 'H', 'F'], salary, id_num)

        employee_list.append(m)

    for i in range(10):
        name = random.choice(names)
        names.remove(name)
        salary = random.randint(14, 25)
        id_num = random.randint(1000, 9999)
        f = e.FulltimeEmployee(name, make_random_schedule(5), salary, id_num)

        employee_list.append(f)

    for i in range(5):
        name = random.choice(names)
        names.remove(name)
        salary = random.randint(11, 15)
        id_num = random.randint(1000, 9999)
        
        p = e.ParttimeEmployee(name, make_random_schedule(3), salary, id_num)

        employee_list.append(p)

    for i in range(3):
        name = random.choice(names)
        names.remove(name)
        rate = random.randint(30, 60)
        id_num = random.randint(1000, 9999)
        
        c = e.ContractEmployee(name, make_random_schedule(2), rate, id_num)

        employee_list.append(c)

        
    return employee_list


def run_payroll(employee_list):

    paycheck_info = []
    
    for employee in employee_list:

        date = today_date()
        hours = random.randint(10, 20)
        current_earnings = employee.generate_weekly_earnings(hours)

        current_paycheck = p.Paycheck(date, hours, current_earnings)
        employee.add_paycheck_info(current_paycheck)
    
        
            
def main():

    list_of_employees = make_random_employees()
    for e in list_of_employees:
        #print())
        print(type(e), e.name())

    run_payroll(list_of_employees)
    
    for e in list_of_employees:
        print(e.name(), e.last_paycheck())


main()
