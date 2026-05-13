from src.json_file_work_airplane import JsonFileWorkAirplane
from unittest.mock import patch, mock_open, MagicMock
import json
import os

@patch('builtins.open', mock_open())
def test_get_airplane_info_from_file(json_data):
    mock_file = mock_open(read_data=json.dumps(json_data))
    with patch('builtins.open', mock_file):
        obj = JsonFileWorkAirplane('path')
        result = obj.get_airplane_info_from_file("4acb03")
    expected = {
      "ID": "4acb03",
      "call_sign": "NSZ2022 ",
      "registration_country": "Sweden",
      "flight_parameters": {
        "ground_speed": 225.89,
        "altitude": 12039.6,
        "on_ground_status": False
      }
    }

    assert result == expected


def test_add_airplane_to_file():
    test_path = "test_data.json"
    if os.path.exists(test_path):
        os.remove(test_path)
    worker = JsonFileWorkAirplane(test_path)

    mock_airplane = MagicMock()
    mock_airplane.airplane_to_dict.return_value = {
        "ID": "77777",
        "call_sign": 'ert34'
    }
    result = worker.add_airplane_to_file(mock_airplane)
    assert result == "Airplane added"

    with open(test_path, encoding='utf-8') as f:
        data = json.load(f)

    assert "airplanes" in data
    assert len(data["airplanes"]) == 1
    assert data["airplanes"][0]["ID"] == "77777"

    os.remove('test_data.json')


def test_del_airplane_info_from_file():
    test_path = "airplanes.json"
    initial_data = {
        "airplanes": [
            {"ID": "77777", "call_sign": "qwert5", "altitude": 5000},
            {"ID": "55555", "call_sign": "yuio9", "altitude": 6000}
        ]
    }
    with open(test_path, 'w', encoding='utf-8') as f:
        json.dump(initial_data, f, indent=2)

    worker = JsonFileWorkAirplane(test_path)
    worker.del_airplane_info_from_file("77777")

    with open(test_path, encoding='utf-8') as f:
        data = json.load(f)
    assert len(data["airplanes"]) == 1
    assert data["airplanes"][0]["ID"] == "55555"

    os.remove('airplanes.json')