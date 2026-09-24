##universities

#[uni_name, town, province, programs]

def create_list_of_programs():

    with open('university_programs.txt', 'r') as uni_file:

        for line in uni_file:

            location_program_info = []

            info = line.split(':')

            location_info = info[0]
            location_info = str(location_info)
            print(location_info)
            location = location_info.split(', ')

            uni_name = location[0]
            uni_name = uni_name.split()
            uni_name = uni_name[0]
            uni_name = uni_name.strip()

            location_program_info.append(uni_name)

            town = location_info[1]
            town = town.strip()

            location_program_info.append(town)

            province = location_info[2]
            province = province.strip()

            location_program_info.append(province)

            ###

            programs_info = info[1]
            programs_info = programs_info.split(' , ')

            for program in programs_info:

                location_program_info.append(program)
                print(location_program_info)


create_list_of_programs()

            
