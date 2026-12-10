from datetime import *

class ResearchProject:

    standard_duration_days = 90

    def __init__(self, title, funding):
       

           self._start_date, self._end_date = self._generate_dates()
           #must have self in front of ._generate_dates()
           #accessing instance method (instance only happens with __init__)


    @classmethod
    def _generate_dates(cls):

        start = date.today()

        end = start + timedelta(days=cls.standard_duration_days)
        #must have cls in front of .standard_duration_days
        #accessing class attribute needs to call class

        return start, end

    def print_dates(self):
        print(self._start_date)
        print(self._end_date)
        
my_project = ResearchProject('Epic Monard Butterfly Research', 50)

my_project.print_dates()
