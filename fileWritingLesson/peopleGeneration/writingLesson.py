##file writing

##q1

import random
import csv

def create_person():
    id_start = random.randint(0, 999)
    id_start = f'{id_start:0>3}'
    id_middle = random.randint(0, 99)
    id_middle = f'{id_middle:0>2}'
    id_end = random.randint(0, 999)
    id_start = f'{id_start:03}'
    id_end = f'{id_end:0>3}'

    person_id = id_start + '-' + id_middle + '-' + id_end

    name_index = random.randint(1, 1001)
    name = ''

    with open('random_names.txt', 'r') as names_file:
    
        for i in range(name_index-2):
            names_file.readline()

        name = names_file.readline()
        name = name.strip()

    job_index = random.randint(1,27)
    job = ''

    with open('random_jobs.txt', 'r') as jobs_file:
        for i in range(job_index-2):
            jobs_file.readline()

        job = jobs_file.readline()
        job = job.strip()

    salary_start = random.randint(45, 226)
    salary_start = f'${salary_start}'
    salary_end = random.randint(0, 1000)
    salary_end = f'{salary_end:03}'

    salary = salary_start + ', ' + salary_end

    return person_id, name, job, salary

def write_to_txt():

    with open('people.txt', 'w') as people_out:
        for i in range(500):
            person_id, name, job, salary = create_person()
            person = f'{person_id}\t{name:<25}\t{job:<30}\t{salary}\n'
            people_out.write(person)

def write_to_csv():
    with open('people.csv', 'w') as people_out:
        for i in range(500):
            person_id, name, job, salary = create_person()
            
            person = []
            person.append(person_id)
            person.append(name)
            person.append(job)
            person.append(salary)

            people_writer = csv.writer(people_out)
            people_writer.writerow(person)
            #must writerow into a csv.writer, not just a file open in 'w'

write_to_txt()
write_to_csv()
            
        

    
    
