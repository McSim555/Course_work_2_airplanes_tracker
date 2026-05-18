from src.airplane_data import AirplaneData
from src.json_file_work_airplane import JsonFileWorkAirplane
from src.json_file_work_airplanes import JsonFileWorkAirplanes
from src.user_interaction import (airplanes_in_country, filter_by_altitude, filter_by_registration_country,
                                  path_to_json, top_n_airplanes_altitude, top_n_airplanes_speed)

if __name__ == "__main__":

    print("Получаем самолёты в воздушном пространстве страны\n")
    a = airplanes_in_country()

    print("Записываем информацию в JSON файл")
    JsonFileWorkAirplanes(path_to_json()).add_airplane_to_file(a)

    # print("Получаем информацию о самолётах в воздушном пространстве другой страны\n")
    # b = airplanes_in_country()
    #
    # print("Записываем информацию в тот же или другой JSON файл?")
    # JsonFileWorkAirplanes(path_to_json()).add_airplane_to_file(b)

    print('Создаём 3 объекта класса Самолёт')
    print("Создаём 1-й объект самолёт класса AirplaneData")
    airplane1 = AirplaneData("99999", "Canada", "AWERTU", 300.0, 8000.0, False)
    print(airplane1.airplane_to_dict())
    print("Записываем его в выбранный JSON файл")
    JsonFileWorkAirplane(path_to_json()).add_airplane_to_file(airplane1)

    print("Создаём 2-й объект самолёт класса AirplaneData")
    airplane2 = AirplaneData("55555", "Estonia", "QWERTY", 350.0, 9000.0, False)
    print(airplane2.airplane_to_dict())
    print("Записываем его в выбранный JSON файл")
    JsonFileWorkAirplane(path_to_json()).add_airplane_to_file(airplane2)

    print("Создаём 3-й объект самолёт класса AirplaneDate")
    airplane3 = AirplaneData("77777", "Latvia", "AAAAA", 0.0, 10.0, True)
    print(airplane3.airplane_to_dict())
    print("Записываем его в выбранный JSON файл")
    JsonFileWorkAirplane(path_to_json()).add_airplane_to_file(airplane3)

    print("Сравниваем по скорости 1-й и 2-й самолёт")
    airplane1.speed_comparison(airplane2)

    print("Сравниваем по высоте 1-й и 2-й самолёт")
    airplane1.altitude_comparison(airplane2)

    id_to_find = "99999"
    print(f"Получаем из JSON файла самолёт ID: {id_to_find}\n")
    JsonFileWorkAirplane(path_to_json()).get_airplane_info_from_file(id_to_find)

    id_to_delete = "55555"
    print(f"Удаляем из JSON файла самолёт ID: {id_to_delete}\n")
    JsonFileWorkAirplane(path_to_json()).del_airplane_info_from_file(id_to_delete)

    # print("Удаляем из JSON файла несуществующий самолёт\n")
    # JsonFileWorkAirplane(path_to_json()).del_airplane_info_from_file("777")

    print("Выводим ТОП самолётов по скорости\n")
    top_n_airplanes_speed(a)

    print("Выводим ТОП самолётов по высоте\n")
    top_n_airplanes_altitude(a)

    print("Фильтруем по стране регистрации\n")
    filter_by_registration_country(a)

    print("Фильтруем по диапазону высот\n")
    filter_by_altitude(a)
