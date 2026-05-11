from src.file_work import FileWork
import json
from src.airplane_data import AirplaneData
import os


class JsonFileWork(FileWork):

    def __init__(self, path_to_file: str, airplane_to_work: AirplaneData):
        self.path_to_file = path_to_file
        self.airplane_to_work = airplane_to_work


    def add_airplane_to_file(self):
        airplane_to_add = self.airplane_to_work.airplane_to_dict()
        if os.path.exists(self.path_to_file):
            with open(self.path_to_file) as f:
                data = json.load(f)
                data['airplanes'].append(airplane_to_add)

            with open(self.path_to_file, 'w') as f:
                json.dump(data, f, indent=2)
        else:
            data = {'airplanes':[]}
            data['airplanes'].append(airplane_to_add)

            with open(self.path_to_file, 'w') as f:
                json.dump(data, f, indent=2)

        return str('Airplane added')

    def get_airplane_info_from_file(self):
       airplane_found = {}
       try:
            with open(self.path_to_file) as f:
                data = json.load(f)
                for airplane in data['airplanes']:
                    if airplane['call_sign'] == self.airplane_to_work.call_sign:
                        airplane_found = airplane
       except FileNotFoundError:
           print('File does not exist')

       if airplane_found == {}:
           print('Airplane not found')

       return airplane_found


    def del_airplane_info_from_file(self):
        try:
            with open(self.path_to_file) as f:
                i = 0
                data = json.load(f)

                for airplane in data['airplanes']:
                    if airplane['call_sign'] == self.airplane_to_work.call_sign:
                        k = data['airplanes'].index(airplane)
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

#
# airplanes = ApiDataAirplane('Switzerland')
# airplanes.get_data()
# airplanes_list = airplanes.get_airplanes_list()
# print(airplanes_list)
#
# # airplane1 = AirplaneData('Canada', '124', 1000, 10000, False)
# airplane2 = AirplaneData('Canada', '125', 900, 11000, False)
#
# # # print(airplane1.speed_comparison(airplane2)[0].call_sign)
# # # print(airplane1.altitude_comparison(airplane2)[0].call_sign)
# # # print(airplane1.airplane_to_dict())
# print(JsonFileWork('../data/json_airplanes.json', airplane2).del_airplane_info_from_file())
