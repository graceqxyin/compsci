

class Paycheck:

    def __init__(self, date, hours, earnings):

        self._date = date
        self._hours = hours
        self._earnings = earnings
        #earnings is not hourly rate

    def date(self):
        return self._date
    
    def __str__(self):

        s = f'{self._date}\n'
        s += '*'*30 + '\n'
        s += f'{self._hours} hours {self._earnings:>20.2f}$\n'
        s += '*'*30 + '\n'
        return s

    def hours(self):
        return self._hours

    def earnings(self):
        return self._earnings
