import pytest

from src.airplane_data import AirplaneData
from src.api_airplane import ApiDataAirplane


@pytest.fixture
def airplanes_long_object():
    api = ApiDataAirplane(country="Estonia")
    api.aeroplanes = {
        "states": [
            ["77777", "abc123", "FR", 1766166618, 1766166618, 0, 51, 4277, False, 590, 34, 23, 78, 12345],
            ["99999", "gde345", "DE", 1766166618, 1766166618, 0, 51, 5000, False, 300, 34, 23, 78, 12345],
        ]
    }
    return api


@pytest.fixture
def airplane_short_dict():
    return {
        "ID": "99999",
        "call_sign": "gde345",
        "registration_country": "DE",
        "flight_parameters": {"ground_speed": 300, "altitude": 12345, "on_ground_status": False},
    }


@pytest.fixture
def airplane1():
    return AirplaneData("55555", "RU", "r453", 900.0, 10000.0, False)


@pytest.fixture
def airplane2():
    return AirplaneData("99999", "DE", "bf457", 800.0, 11000.0, False)


@pytest.fixture
def airplane3():
    return AirplaneData("77777", "FR", "qwert", 0.0, 10.0, True)


@pytest.fixture
def json_data():
    return {
        "airplanes": [
            {
                "ID": "4acb03",
                "call_sign": "NSZ2022 ",
                "registration_country": "Sweden",
                "flight_parameters": {"ground_speed": 225.89, "altitude": 12039.6, "on_ground_status": False},
            },
            {
                "ID": "3c65c5",
                "call_sign": "DLH891  ",
                "registration_country": "Germany",
                "flight_parameters": {"ground_speed": 71.31, "altitude": 982.98, "on_ground_status": False},
            },
        ]
    }


@pytest.fixture
def airplanes_list():
    return [
        {
            "ID": "4acb03",
            "call_sign": "NSZ2022 ",
            "registration_country": "Sweden",
            "flight_parameters": {"ground_speed": 225.89, "altitude": 12039.6, "on_ground_status": False},
        },
        {
            "ID": "3c65c5",
            "call_sign": "DLH891  ",
            "registration_country": "Germany",
            "flight_parameters": {"ground_speed": 71.31, "altitude": 982.98, "on_ground_status": False},
        },
    ]


@pytest.fixture
def airplanes_list_5():
    return [
        {
            "ID": "4acb03",
            "call_sign": "NSZ2022 ",
            "registration_country": "Sweden",
            "flight_parameters": {"ground_speed": 225.89, "altitude": 12039.6, "on_ground_status": False},
        },
        {
            "ID": "3c65c5",
            "call_sign": "DLH891  ",
            "registration_country": "Germany",
            "flight_parameters": {"ground_speed": 71.31, "altitude": 982.98, "on_ground_status": False},
        },
        {
            "ID": "4aca88",
            "call_sign": "NSZ2621 ",
            "registration_country": "Sweden",
            "flight_parameters": {"ground_speed": 192.32, "altitude": 4251.96, "on_ground_status": False},
        },
        {
            "ID": "4aca87",
            "call_sign": "NSZ56J  ",
            "registration_country": "Sweden",
            "flight_parameters": {"ground_speed": 236.28, "altitude": 10538.46, "on_ground_status": False},
        },
        {
            "ID": "4aca8f",
            "call_sign": "NOZ1087 ",
            "registration_country": "Sweden",
            "flight_parameters": {"ground_speed": 225.05, "altitude": 10835.64, "on_ground_status": False},
        },
    ]
