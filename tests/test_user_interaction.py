from unittest.mock import MagicMock, Mock, patch

from _pytest import monkeypatch

from src.user_interaction import (airplanes_in_country, filter_by_altitude, filter_by_registration_country,
                                  path_to_json, sorted_by_altitude, sorted_by_speed, top_n_airplanes_altitude,
                                  top_n_airplanes_speed)


def test_sorted_by_speed(airplanes_list):
    assert sorted_by_speed(airplanes_list) == [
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


def test_sorted_by_altitude(airplanes_list):
    assert sorted_by_altitude(airplanes_list) == [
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


def test_top_n_airplanes_speed(airplanes_list_5):
    with patch("builtins.input", return_value=3):
        assert top_n_airplanes_speed(airplanes_list_5) == [
            {
                "ID": "4aca87",
                "call_sign": "NSZ56J  ",
                "registration_country": "Sweden",
                "flight_parameters": {"ground_speed": 236.28, "altitude": 10538.46, "on_ground_status": False},
            },
            {
                "ID": "4acb03",
                "call_sign": "NSZ2022 ",
                "registration_country": "Sweden",
                "flight_parameters": {"ground_speed": 225.89, "altitude": 12039.6, "on_ground_status": False},
            },
            {
                "ID": "4aca8f",
                "call_sign": "NOZ1087 ",
                "registration_country": "Sweden",
                "flight_parameters": {"ground_speed": 225.05, "altitude": 10835.64, "on_ground_status": False},
            },
        ]


def test_top_n_airplanes_altitude(airplanes_list_5):
    with patch("builtins.input", return_value=3):
        assert top_n_airplanes_altitude(airplanes_list_5) == [
            {
                "ID": "4acb03",
                "call_sign": "NSZ2022 ",
                "registration_country": "Sweden",
                "flight_parameters": {"ground_speed": 225.89, "altitude": 12039.6, "on_ground_status": False},
            },
            {
                "ID": "4aca8f",
                "call_sign": "NOZ1087 ",
                "registration_country": "Sweden",
                "flight_parameters": {"ground_speed": 225.05, "altitude": 10835.64, "on_ground_status": False},
            },
            {
                "ID": "4aca87",
                "call_sign": "NSZ56J  ",
                "registration_country": "Sweden",
                "flight_parameters": {"ground_speed": 236.28, "altitude": 10538.46, "on_ground_status": False},
            },
        ]


def test_filter_by_registration_country(airplanes_list_5):
    with patch("builtins.input", return_value="Germany"):
        assert filter_by_registration_country(airplanes_list_5) == [
            {
                "ID": "3c65c5",
                "call_sign": "DLH891  ",
                "registration_country": "Germany",
                "flight_parameters": {"ground_speed": 71.31, "altitude": 982.98, "on_ground_status": False},
            }
        ]


def test_filter_by_altitude(airplanes_list_5):
    with patch("builtins.input", return_value="10000 - 12000"):
        assert filter_by_altitude(airplanes_list_5) == [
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


def test_path_to_json():
    with patch("builtins.input", side_effect=["y", "json.json"]):
        assert path_to_json() == "json.json"


def test_airplanes_in_country(airplanes_list):
    fake_airplanes = airplanes_list

    with patch("builtins.input", return_value="sweden"):
        with patch("src.user_interaction.ApiDataAirplane") as MockApi:
            mock_instance = MagicMock()
            MockApi.return_value = mock_instance
            mock_instance.get_data.return_value = None
            mock_instance.info_airplanes_list_limited.return_value = fake_airplanes

            result = airplanes_in_country()

    assert result == fake_airplanes
