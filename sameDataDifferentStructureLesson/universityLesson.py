##universities

#[uni_name, town, province, programs]

def create_list_of_programs():

    with open('university_programs.txt', 'r') as uni_file:

            location_program_info = []

            for line in uni_file:

                info = line.split(':')

                location_info = info[0]
                location_info = str(location_info)
                location_info = location_info.split(', ')

                #print(location_info)

                uni_name = location_info[0]
                uni_name = uni_name.split()
                uni_name = uni_name[0]

                town = location_info[1]
                town = town.strip()

                #print(town)

                province = location_info[2]
                province = province.strip()

                #print(province)

                location_program_info = []

                location_program_info.append(uni_name)
                location_program_info.append(town)
                location_program_info.append(province)

                #print(location_program_info)

                uni_name = ''
                town = ''
                province = ''

                ###

                programs_info = info[1]
                programs_info = programs_info.split(',')
                cleaned_programs_info = []

                for program in programs_info:
                    cleaned_program = program.strip()
                    cleaned_programs_info.append(cleaned_program)
                
                for program in cleaned_programs_info:
                    listing = location_program_info
                    listing.append(program)
                    print(listing)
                    listing.remove(program)

                location_profram_info = []


create_list_of_programs()

            
