import requests

from src.api_country import ApiDataCountry
from src.api_work import ApiAdapter


class ApiDataAirplane(ApiAdapter):
    """Класс получения по API информации о самолетах в воздушном пространстве выбранной страны"""

    def __init__(self, country: str):
        self.opensky_url = "https://opensky-network.org/api/states/all?"
        self.aeroplanes = None
        self.country = country

    def get_data(self) -> None:
        """Меnод получения данных по выбранной стране по API. Данные записываются в объект."""
        country_sky = ApiDataCountry(self.country)
        params = {
            "lamin": country_sky.get_data()[0],
            "lamax": country_sky.get_data()[1],
            "lomin": country_sky.get_data()[2],
            "lomax": country_sky.get_data()[3],
        }

        response = requests.get(url=self.opensky_url, params=params)

        self.aeroplanes = response.json()

        return self.aeroplanes

    def get_airplanes_list(self):
        """Получение списка самолётов из объекта"""
        airplanes_list = []
        for airplane in self.aeroplanes["states"]:
            airplanes_list.append(airplane)
        return airplanes_list

    def info_airplanes_list_limited(self):
        """Создание из объекта списка с ограниченным набором нужных параметров"""
        airplanes_list_limited = []
        for airplane in self.aeroplanes["states"]:
            airplane_dict = {
                "ID": airplane[0],
                "call_sign": airplane[1],
                "registration_country": airplane[2],
                "flight_parameters": {
                    "ground_speed": airplane[9],
                    "altitude": airplane[-4],
                    "on_ground_status": airplane[8],
                },
            }
            airplanes_list_limited.append(airplane_dict)
        return airplanes_list_limited

    def get_airplane_from_list(self, ID):
        """Получение самолёта из объекта по ID и возврат в укороченном варианте"""
        airplane_list_of_dicts = self.info_airplanes_list_limited()
        try:
            for airplane in airplane_list_of_dicts:
                if airplane["ID"] == ID:
                    return airplane
                else:
                    raise ValueError(f"Airplane with call_sign {ID} not found")
        except ValueError as e:
            print(e)
            return {}
