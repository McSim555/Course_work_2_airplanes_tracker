import requests

from src.api_work import ApiAdapter


class ApiDataCountry(ApiAdapter):
    """Класс для получения координат страны по API"""

    def __init__(self, country: str) -> None:
        self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.country = country.lower()

    def get_data(self) -> list:
        """Получает по API координаты выбранной страны"""
        headers_nominatim = {
            "User-Agent": "test-app/1.0",
        }

        params_nominatim = {
            "country": self.country,
            "format": "json",
            "limit": 1,
        }

        response = requests.get(url=self.openstreetmap_url, params=params_nominatim, headers=headers_nominatim)

        data = response.json()
        geo_coordinates = data[0].get("boundingbox")

        return geo_coordinates
