import csv

def create_kerala_districts(filename):
    
    kerala_flood_info = {}

    with open(filename, "r") as file_in:
        file_in.readline()

        file_reader = csv.reader(file_in)
        for line in file_reader:
            district = line[0]
            fatalities = int(line[1])
            camps = int(line[2])
            actual_rainfall = float(line[3])
            normal_rainfall = float(line[4])
            landslides = int(line[5])
            damaged_houses = int(line[6])

            kerala_flood_info[district] = {}
            kerala_flood_info[district]['fatalities'] = fatalities
            kerala_flood_info[district]['camps'] = camps
            kerala_flood_info[district]['actual rainfall'] = actual_rainfall
            kerala_flood_info[district]['normal rainfall'] = normal_rainfall
            kerala_flood_info[district]['landslides'] = landslides
            kerala_flood_info[district]['damaged houses'] = damaged_houses

    return kerala_flood_info

def add_kerala_flood_warnings(filename, kerala_flood_info):

    district_to_warnings = {}

    with open(filename, "r") as file_in:

        file_in.readline()
        file_reader = csv.reader(file_in)

        for line in file_reader:
            district = line[0]
            date = line[1]
            actual_rainfall = line[2]
            predicted_rainfall = line[3]

            rain_day = (date, actual_rainfall, predicted_rainfall)

            if district not in district_to_warnings:
                district_to_warnings[district] = []

            district_to_warnings[district].append(rain_day)

    for district in kerala_flood_info:
        kerala_flood_info[district]['warnings'] = district_to_warnings[district]


def print_kerala_flood_info(kerala_flood_info):
    for key in (kerala_flood_info):
        print(key)
        print(kerala_flood_info[key])


def main():

      flood_dict = create_kerala_districts("district_wise_details.csv")
      add_kerala_flood_warnings("warnings_actual_predicted.csv", flood_dict)

      print_kerala_flood_info(flood_dict)

main()
        
