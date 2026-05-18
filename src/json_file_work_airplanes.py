import json
import os

from src.file_work import FileWork


class JsonFileWorkAirplanes(FileWork):
    """Класс для работы с JSON файлом для нескольких самолётов"""

    def __init__(self, path_to_file):
        self.path_to_file = path_to_file

    def add_airplane_to_file(self, airplanes_to_add: list):
        """Добавление информации о самолётах в JSON файл"""
        if os.path.exists(self.path_to_file):
            with open(self.path_to_file) as f:
                data = json.load(f)
                data["airplanes"] += airplanes_to_add

            with open(self.path_to_file, "w") as f:
                json.dump(data, f, indent=2)
        else:
            data = {"airplanes": airplanes_to_add}
            # data['airplanes'].append(airplane_to_add)

            with open(self.path_to_file, "w") as f:
                json.dump(data, f, indent=2)

        print("Airplanes added to JSON file")
        return str("Airplanes added\n")

    def get_airplane_info_from_file(self, id_list_to_find: list):
        """Получение информации о самолётах по ID из JSON файла"""
        airplane_found = []
        try:
            with open(self.path_to_file) as f:
                data = json.load(f)
                for item in id_list_to_find:
                    for airplane in data["airplanes"]:
                        if airplane["ID"] == item:
                            airplane_found.append(airplane)
        except FileNotFoundError:
            print("File does not exist")

        if airplane_found == []:
            print("Airplane not found")

        print(f"Airplanes found: {airplane_found}")
        return airplane_found

    def del_airplane_info_from_file(self, id_list_to_delete: list):
        """Удаление информации о самолётах из JSON файла по ID"""
        try:
            with open(self.path_to_file) as f:
                i = 0
                data = json.load(f)

                for item in id_list_to_delete:
                    for airplane in data["airplanes"]:
                        if airplane["ID"] == item:
                            k = data["airplanes"].index(airplane)
                            removed = data["airplanes"].pop(k)
                            i += 1
                            print(removed)
                            print("Airplanes deleted from the file")

                if i == 0:
                    print("Airplanes not found")

            with open(self.path_to_file, "w") as f:
                json.dump(data, f, indent=2)

        except FileNotFoundError:
            print("File does not exist")

        return str("Deletion process completed")
