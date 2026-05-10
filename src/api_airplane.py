import requests
from src.api_country import ApiDataCountry
from src.api_work import ApiAdapter


class ApiDataAirplane(ApiAdapter):
    """Класс получения по API информации о самолетах в воздушном пространстве выбранной страны"""

    def __init__(self, country: str):
        self.opensky_url = 'https://opensky-network.org/api/states/all?'
        self.aeroplanes = None
        self.country = country

    def get_data(self) -> None:
        country_sky = ApiDataCountry(self.country)
        params = {
            'lamin': country_sky.get_data()[0],
            'lamax': country_sky.get_data()[1],
            'lomin': country_sky.get_data()[2],
            'lomax': country_sky.get_data()[3],
        }

        response = requests.get(url=self.opensky_url, params=params)

        self.aeroplanes = response.json()

        return self.aeroplanes

    def get_airplanes_list(self):
        airplanes_list = []
        for airplane in self.aeroplanes['states']:
            airplanes_list.append(airplane)
        return airplanes_list



# api = ApiDataAirplane('Switzerland')
# print(api.get_data())
# print(api.get_airplanes_list())

