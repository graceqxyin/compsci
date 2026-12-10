import random


class Employee:

    def __init__(self, name, schedule, id_num):
        self._name = name
        self._schedule = schedule #as a list of days
        self._id = id_num

        self._all_paychecks = {} #date:paycheck_obj
        self._last_paycheck = None #paycheck_obj
    
    def name(self):
        return self._name

    def schedule(self):
        return " ".join(self._schedule)

    def id_num(self):
        return self._id

    def change_schedule(self, schedule):
        self._schedule = schedule

    def add_paycheck_info(self, paycheck):
        self._all_paychecks[paycheck.date()] = paycheck
        self._last_paycheck = paycheck

    def last_paycheck(self):
        return self._last_paycheck
        

   
    
class ParttimeEmployee(Employee): 
    
    def __init__(self, name, schedule, rate, id_num):
        
        super().__init__(name, schedule, id_num)

        self._hourly_rate = rate

    def __str__(self):
        return f'{self._name:<20} {self._schedule} ${self._hourly_rate}/hr'

    def hourlyrate(self):
        return round(self._hourly_rate, 2)

    def raise_salary(self, percentage):
        self._hourly_rate = round(self._hourly_rate * (1 + percentage/100), 2)

    def generate_weekly_earnings(self, hours_worked):

        earnings = self._hourly_rate * hours_worked
        return earnings


class FulltimeEmployee(Employee):

    def __init__(self, name, schedule, rate, id_num):
        super().__init__(name, schedule, id_num)

        self._hourly_rate = rate

    def __str__(self):
        return f'{self._name:<20} {self._schedule} ${self._hourly_rate}/hr'
     
    def hourlyrate(self):
        return round(self._hourly_rate, 2)

    def raise_salary(self, percentage):
        self._hourly_rate = round(self._hourly_rate * (1 + percentage/100), 2)

    def generate_weekly_earnings(self, hours_worked):

        earnings = self._hourly_rate * 40
        earnings += earnings * 0.10
        return earnings

class Manager(Employee):

    def __init__(self, name, schedule, salary, id_num):
        super().__init__(name, schedule, id_num)

        self._salary = salary

    def __str__(self):
        return f'{self._name:<20} {self._schedule} ${self._salary}/annum'
    
    def hourlyrate(self):
        return round(self._salary/52/44, 2)

    def raise_salary(self, percentage):
        self._salary = round(self._salary * (1 + percentage/100), 2)

    def generate_weekly_earnings(self, hours_worked):

        earnings = self._salary / 52        
        return earnings

class ContractEmployee(Employee):

    def __init__(self, name, schedule, rate, id_num):
        super().__init__(name, schedule, id_num)

        self._rate = rate

    def __str__(self):
        return f'{self._name:<20} {self._schedule} ${self._salary}/annum'
    
    def hourlyrate(self):
        return round(self._salary/52/44, 2)

    def raise_salary(self, percentage):
        self._salary = round(self._salary * (1 + percentage/100), 2)

    def generate_weekly_earnings(self, hoursworked):
        return hoursworked * self._rate
        



    

        
