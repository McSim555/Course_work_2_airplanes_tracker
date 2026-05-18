import pytest

from src.airplane_data import AirplaneData


def test_airplane_init():
    airplane_data = AirplaneData("55555", "RU", "r453", 900.0, 10000.0, False)
    assert airplane_data.id == "55555"
    assert airplane_data.country_of_registration == "RU"
    assert airplane_data.call_sign == "r453"
    assert airplane_data.country_of_registration == "RU"


def test_speed_comparison(airplane1, airplane2):
    result = airplane1.speed_comparison(airplane2)
    assert result == [airplane1]


def test_speed_comparison_on_the_ground(airplane1, airplane3):
    result = airplane1.speed_comparison(airplane3)
    assert result == [airplane1]


def test_altitude_comparison(airplane1, airplane2):
    result = airplane1.altitude_comparison(airplane2)
    assert result == [airplane2]


def test_speed_comparison_wrong_object(airplane1):
    with pytest.raises(ValueError):
        airplane1.speed_comparison(123)


def test_speed_altitude_wrong_object(airplane1):
    with pytest.raises(ValueError):
        airplane1.altitude_comparison(123)


def test_speed_comparison_other(airplane3, airplane2):
    result = airplane3.speed_comparison(airplane2)
    assert result == [airplane2]


def test_speed_altitude_other(airplane2, airplane3):
    result = airplane2.altitude_comparison(airplane3)
    assert result == [airplane2]
