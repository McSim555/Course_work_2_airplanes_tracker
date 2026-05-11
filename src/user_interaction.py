from src.api_airplane import ApiDataAirplane
from src.json_file_work import JsonFileWork
import sys


def airplanes_in_country() -> list:
    country = input("Введите название страны: ").lower()
    # altitude_range = input("Введите диапазон высот полета: ") # Пример: 100000 - 150000
    try:
        airplanes = ApiDataAirplane(country)
        airplanes.get_data()
        airplanes_country = airplanes.info_airplanes_list_limited()
        print(f'Самолёты в воздушном пространстве страны {country}: {airplanes_country}')
        return airplanes_country
    except TypeError:
       print('Введите правильное название страны на английском языке')
       sys.exit()
    except IndexError:
        print('Введите правильное название страны на английском языке')
        sys.exit()


def sorted_by_speed(airplanes_in_country_space) -> list:
    sorted_speed = sorted(airplanes_in_country_space, key=lambda x: x['flight_parameters'].get('ground_speed', 0.0) if x['flight_parameters'].get('ground_speed') is not None
        else 0.0, reverse=True)
    return sorted_speed

def sorted_by_altitude(airplanes_in_country_space) -> list:
    sorted_altitude = sorted(airplanes_in_country_space,
                          key=lambda x: x['flight_parameters'].get('altitude', 0.0) if x['flight_parameters'].get(
                              'altitude') is not None
                          else 0.0, reverse=True)
    return sorted_altitude

def top_n_airplanes_speed(airplanes_country) -> list:
    top_n = int(input("Введите количество самолетов для вывода в топ N по скорости: "))
    top_n_speed = sorted_by_speed(airplanes_country)[:top_n]
    print(f'Топ {top_n} самолётов по скорости: {top_n_speed}')
    return top_n_speed

def top_n_airplanes_altitude(airplanes_country) -> list:
    top_n = int(input("Введите количество самолетов для вывода в топ N по высоте: "))
    top_n_altitude = sorted_by_altitude(airplanes_country)[:top_n]
    print(f'Топ {top_n} самолётов по скорости: {top_n_altitude}')
    return top_n_altitude

def filter_by_registration_country(airplanes_country):
    filter_words = input("Введите названия стран для фильтрации по стране регистрации: ").lower()
    if not filter_words.isdigit():
        filter_words = filter_words.split(', ')
        try:
            filtered_airplanes = list(filter(
            lambda airplane: airplane['registration country'].lower() in filter_words,
            airplanes_country))
            if not filtered_airplanes:
                raise TypeError
            else:
                print(f'Самолёты со странами регистрации {', '.join(filter_words)}: {filtered_airplanes}')
                return filtered_airplanes
        except TypeError:
            print('Самолёты с введёнными странами регистрации не найдены. Название страны могло быть введено некорректно. Введите название стран на английском через запятую и пробел')
    else:
        print('Введите название стран на английском языке через запятую и пробел')
        return []

def filter_by_altitude(airplanes_country):
    filter_altitudes = input("Введите диапазон высот для фильтрации от и до через пробел: ") #Пример: 100000 - 150000
    filter_altitudes_list = filter_altitudes.split(' - ')
    ranged_aeroplanes = []
    try:
        for airplane in airplanes_country:
            if airplane['flight_parameters'].get('altitude') is None:
                airplane['flight_parameters']['altitude'] = 0.0
            if float(filter_altitudes_list[0]) < airplane['flight_parameters'].get('altitude', 0.0) < float(filter_altitudes_list[1]):
                ranged_aeroplanes.append(airplane)
        print(f'В диапазоне высот: {filter_altitudes} находятся самолёты: {ranged_aeroplanes}')
        return ranged_aeroplanes
    except ValueError:
        print('Необходимо ввести диапазон высот в формате 10000 - 12000')




# airplanes_in_country()
filter_by_altitude(airplanes_in_country())



