from unittest.mock import patch, MagicMock
from src.api_airplane import ApiDataAirplane

@patch('src.api_airplane.ApiDataCountry')
@patch('src.api_airplane.requests')
def test_get_data_success(mock_requests, mock_api_country):
    mock_country_instance = MagicMock()
    mock_country_instance.get_data.return_value = (10.0, 20.0, 30.0, 40.0)
    mock_api_country.return_value = mock_country_instance

    fake_json = {'states': [['abc123', 'FR', 12345, ...]]}
    mock_response = MagicMock()
    mock_response.json.return_value = fake_json
    mock_requests.get.return_value = mock_response

    airplane_api = ApiDataAirplane(country="France")
    result = airplane_api.get_data()

    mock_api_country.assert_called_once_with("France")
    assert mock_country_instance.get_data.call_count == 4
    expected_params = {
            'lamin': 10.0,
            'lamax': 20.0,
            'lomin': 30.0,
            'lomax': 40.0,
        }
    mock_requests.get.assert_called_once_with(
            url='https://opensky-network.org/api/states/all?',
            params=expected_params
        )

    assert airplane_api.aeroplanes == fake_json
    assert result == fake_json


def test_get_airplanes_list():
    api = ApiDataAirplane(country="Estonia")
    api.aeroplanes = {
            'states': [
                ['abc123', 'FR', 12345, 67890],
                ['def456', 'DE', 23456, 78901]
            ]
        }

    assert api.get_airplanes_list() == [['abc123', 'FR', 12345, 67890], ['def456', 'DE', 23456, 78901]]


def test_info_airplanes_list_limited(airplanes_long_object):
    result = airplanes_long_object.info_airplanes_list_limited()
    assert result[0]['ID'] == '77777'
    assert result[0]['call_sign'] == 'abc123'
    assert result[1]['ID'] == '99999'
    assert result[1]['call_sign'] == 'gde345'


def test_get_airplane_from_list(airplanes_long_object):
    airplane = airplanes_long_object.get_airplane_from_list('77777')
    assert airplane["ID"] == '77777'
    assert airplane["call_sign"] == "abc123"


