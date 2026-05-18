from typing import Any

from src.api_airplane import ApiDataAirplane


def path_to_json(path_to_file="data/json_airplanes.json"):
    """Функция ввода пути к файлу для сохранения информации о самолётах"""
    yes_no = input(f"Путь к файлу JSON по умолчанию: {path_to_file}. Если хотите его изменить введите y \n").lower()
    if yes_no == "y":
        path_to_file = input("Введите путь к месту хранения файла JSON: ").strip()

    return path_to_file

    # if os.path.exists(path_to_file):
    #     return path_to_file
    # else:
    #     print('Адрес хранения не идентифицирован, введите адрес еще раз')
    #     sys.exit()

def airplanes_in_country() -> Any | None:
    """Функция выбора страны и вывода информации о самолётах в ее воздушном пространстве"""
    i = 0
    while i < 1:
        country = input("Введите название страны: ").lower()
        try:
            airplanes = ApiDataAirplane(country)
            airplanes.get_data()
            airplanes_country = airplanes.info_airplanes_list_limited()
            print(f"Самолёты в воздушном пространстве страны {country}: {airplanes_country}")
            i += 1
            return airplanes_country
        except TypeError:
            print("Введите правильное название страны на английском языке")
            # sys.exit()
        except IndexError:
            print("Введите правильное название страны на английском языке")
            # sys.exit()


def sorted_by_speed(airplanes_in_country_space) -> list:
    """Функция сортировки самолётов по скорости"""
    sorted_speed = sorted(
        airplanes_in_country_space,
        key=lambda x: (
            x["flight_parameters"].get("ground_speed", 0.0)
            if x["flight_parameters"].get("ground_speed") is not None
            else 0.0
        ),
        reverse=True,
    )
    return sorted_speed


def sorted_by_altitude(airplanes_in_country_space) -> list:
    """Сортировка самолётов по высоте"""
    sorted_altitude = sorted(
        airplanes_in_country_space,
        key=lambda x: (
            x["flight_parameters"].get("altitude", 0.0) if x["flight_parameters"].get("altitude") is not None else 0.0
        ),
        reverse=True,
    )
    return sorted_altitude


def top_n_airplanes_speed(airplanes_country) -> list[Any] | None:
    """Запрос N и Вывод ТОП N самолётов по скорости"""
    try:
        top_n = int(input("Введите количество самолетов для вывода в топ N по скорости: "))
        top_n_speed = sorted_by_speed(airplanes_country)[:top_n]
        print(f"Топ {top_n} самолётов по скорости: {top_n_speed}")
        return top_n_speed
    except ValueError:
        print("Значения введены неверно\n")


def top_n_airplanes_altitude(airplanes_country) -> list[Any] | None:
    """Запрос N и Вывод ТОП N самолётов по высоте"""
    try:
        top_n = int(input("Введите количество самолетов для вывода в топ N по высоте: "))
        top_n_altitude = sorted_by_altitude(airplanes_country)[:top_n]
        print(f"Топ {top_n} самолётов по высоте: {top_n_altitude}")
        return top_n_altitude
    except ValueError:
        print("Значения введены неверно\n")


def filter_by_registration_country(airplanes_country):
    """Запрос названия стран регистрации и вывод таких самолётов"""
    i = 0
    while i < 1:
        filter_words = (
            input("Введите названия стран для фильтрации по стране регистрации через запятую и пробел на английском: ").
            lower())
        if not filter_words.isdigit():
            filter_words = filter_words.split(", ")
            try:
                filtered_airplanes = list(
                    filter(
                        lambda airplane: airplane["registration_country"].lower() in filter_words, airplanes_country
                    )
                )
                if not filtered_airplanes:
                    raise TypeError
                else:
                    i += 1
                    print(f"Самолёты со странами регистрации {', '.join(filter_words)}: {filtered_airplanes}")
                    return filtered_airplanes
            except TypeError:
                print(
                    "Самолёты с введёнными странами регистрации не найдены. Название страны могло быть введено "
                    "некорректно. Введите название стран на английском через запятую и пробел"
                )
        else:
            print("Введите название стран на английском языке через запятую и пробел")
            return []


def filter_by_altitude(airplanes_country):
    """Запрос диапазона высот и вывод самолётов в этом дмапазоне"""
    filter_altitudes = input("Введите диапазон высот для фильтрации от и до через пробел: ")  # Пример: 100000 - 150000
    filter_altitudes_list = filter_altitudes.split(" - ")
    ranged_aeroplanes = []
    try:
        for airplane in airplanes_country:
            if airplane["flight_parameters"].get("altitude") is None:
                airplane["flight_parameters"]["altitude"] = 0.0
            if (
                float(filter_altitudes_list[0])
                < airplane["flight_parameters"].get("altitude", 0.0)
                < float(filter_altitudes_list[1])
            ):
                ranged_aeroplanes.append(airplane)
        print(f"В диапазоне высот: {filter_altitudes} находятся самолёты: {ranged_aeroplanes}")
        return ranged_aeroplanes
    except ValueError:
        print("Необходимо ввести диапазон высот в формате 10000 - 12000")
