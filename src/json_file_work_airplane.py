from src.file_work import FileWork
import json
from src.airplane_data import AirplaneData
import os
from src.api_airplane import ApiDataAirplane
import sys


class JsonFileWorkAirplane(FileWork):

    def __init__(self, path_to_file: str):
        self.path_to_file = path_to_file


    def add_airplane_to_file(self, airplane_to_add: AirplaneData):
        try:
            airplane_to_add = airplane_to_add.airplane_to_dict()
            if os.path.exists(self.path_to_file):
                with open(self.path_to_file) as f:
                    data = json.load(f)
                    data['airplanes'].append(airplane_to_add)

                with open(self.path_to_file, 'w') as f:
                    json.dump(data, f, indent=2)
            else:
                data = {'airplanes':[airplane_to_add]}

                with open(self.path_to_file, 'w') as f:
                    json.dump(data, f, indent=2)

        except FileNotFoundError:
            sys.exit('File does not exist')

        return str('Airplane added')



    def get_airplane_info_from_file(self, id_to_find: str):
       airplane_found = {}
       try:
            with open(self.path_to_file) as f:
                data = json.load(f)
                for plane in data['airplanes']:
                    if plane['ID'] == id_to_find:
                        airplane_found = plane
       except FileNotFoundError:
           print('File does not exist')

       if airplane_found == {}:
           print('Airplane not found')

       print(f'Найден самолёт {airplane_found}')
       return airplane_found


    def del_airplane_info_from_file(self, id_to_delete: str):
        try:
            with open(self.path_to_file) as f:
                i = 0
                data = json.load(f)

                for plane in data['airplanes']:
                    if plane['ID'] == id_to_delete:
                        k = data['airplanes'].index(plane)
                        removed = data['airplanes'].pop(k)
                        i += 1
                        print(removed)
                        print('Airplane deleted from the file')

                if i == 0:
                    print('Airplane not found')

            with open(self.path_to_file, 'w') as f:
                json.dump(data, f, indent=2)

        except FileNotFoundError:
            print('File does not exist')

        return str('Deletion process completed')


# airplane = AirplaneData("99999", "Switzerland", "SWR3ZC  ", 45.27, 10000.0, False)
# JsonFileWorkAirplane('../data/json_airplanes.json').del_airplane_info_from_file("51391")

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
