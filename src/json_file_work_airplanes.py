from src.file_work import FileWork
import json
from src.airplane_data import AirplaneData
from src.api_airplane import ApiDataAirplane
import os


class JsonFileWorkAirplanes(FileWork):

    def __init__(self, path_to_file):
        self.path_to_file = path_to_file

    def add_airplane_to_file(self, airplanes_to_add: list):
        if os.path.exists(self.path_to_file):
            with open(self.path_to_file) as f:
                data = json.load(f)
                data['airplanes'] += airplanes_to_add

            with open(self.path_to_file, 'w') as f:
                json.dump(data, f, indent=2)
        else:
            data = {'airplanes': airplanes_to_add}
            # data['airplanes'].append(airplane_to_add)

            with open(self.path_to_file, 'w') as f:
                json.dump(data, f, indent=2)

        print('Airplanes added to JSON file')
        return str('Airplanes added')


    def get_airplane_info_from_file(self, id_list_to_find: list):
       airplane_found = []
       try:
            with open(self.path_to_file) as f:
                data = json.load(f)
                for item in id_list_to_find:
                    for airplane in data['airplanes']:
                        if airplane['ID'] == item:
                            airplane_found.append(airplane)
       except FileNotFoundError:
           print('File does not exist')

       if airplane_found == []:
           print('Airplane not found')

       print(f'Airplanes found: {airplane_found}')
       return airplane_found


    def del_airplane_info_from_file(self, id_list_to_delete: list):
        try:
            with open(self.path_to_file) as f:
                i = 0
                data = json.load(f)

                for item in id_list_to_delete:
                    for airplane in data['airplanes']:
                        if airplane['ID'] == item:
                            k = data['airplanes'].index(airplane)
                            removed = data['airplanes'].pop(k)
                            i += 1
                            print(removed)
                            print('Airplanes deleted from the file')

                if i == 0:
                    print('Airplanes not found')

            with open(self.path_to_file, 'w') as f:
                json.dump(data, f, indent=2)

        except FileNotFoundError:
            print('File does not exist')

        return str('Deletion process completed')


# airplanes = ApiDataAirplane('Estonia')
# airplanes.get_data()
# a = airplanes.info_airplanes_list_limited()
# JsonFileWorkAirplanes('../data/json_airplanes.json').del_airplane_info_from_file(["5113cf", '5555'])
# airplanes_list = airplanes.get_airplanes_list()
# print(airplanes_list)
#
# # airplane1 = AirplaneData('Canada', '124', 1000, 10000, False)
# airplane2 = AirplaneData('Canada', '125', 900, 11000, False)
#
# # # print(airplane1.speed_comparison(airplane2)[0].call_sign)
# # # print(airplane1.altitude_comparison(airplane2)[0].call_sign)
# # # print(airplane1.airplane_to_dict())
# print(JsonFileWorkAirplane('../data/json_airplanes.json', airplane2).del_airplane_info_from_file())
