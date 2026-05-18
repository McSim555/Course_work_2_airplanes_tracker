import json
import os
import sys

from src.airplane_data import AirplaneData
from src.file_work import FileWork


class JsonFileWorkAirplane(FileWork):
    """Класс для работы с JSON файлом для самолёта"""

    def __init__(self, path_to_file: str):
        self.path_to_file = path_to_file

    def add_airplane_to_file(self, airplane_to_add: AirplaneData):
        """Добавляет самолёт в файл JSON"""

        try:
            airplane_to_add = airplane_to_add.airplane_to_dict()
            if os.path.exists(self.path_to_file):
                with open(self.path_to_file) as f:
                    data = json.load(f)
                    data["airplanes"].append(airplane_to_add)

                with open(self.path_to_file, "w") as f:
                    json.dump(data, f, indent=2)
            else:
                data = {"airplanes": [airplane_to_add]}

                with open(self.path_to_file, "w") as f:
                    json.dump(data, f, indent=2)

        except FileNotFoundError:
            sys.exit("File does not exist")

        return str("Airplane added\n")

    def get_airplane_info_from_file(self, id_to_find: str):
        """Получает информацию о самолёте по ID из JSON файла"""
        airplane_found = {}
        try:
            with open(self.path_to_file) as f:
                data = json.load(f)
                for plane in data["airplanes"]:
                    if plane["ID"] == id_to_find:
                        airplane_found = plane
        except FileNotFoundError:
            print("File does not exist")

        if airplane_found == {}:
            print("Airplane not found\n")

        print(f"Найден самолёт {airplane_found}")
        return airplane_found

    def del_airplane_info_from_file(self, id_to_delete: str):
        """Удаляет информацию о самолёте из JSON файла"""
        try:
            with open(self.path_to_file) as f:
                i = 0
                data = json.load(f)

                for plane in data["airplanes"]:
                    if plane["ID"] == id_to_delete:
                        k = data["airplanes"].index(plane)
                        removed = data["airplanes"].pop(k)
                        i += 1
                        print(removed)
                        print("Airplane deleted from the file")

                if i == 0:
                    print("Airplane not found\n")

            with open(self.path_to_file, "w") as f:
                json.dump(data, f, indent=2)

        except FileNotFoundError:
            print("File does not exist")

        return str("Deletion process completed")
