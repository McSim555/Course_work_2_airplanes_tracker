import json
import os
from unittest.mock import MagicMock, mock_open, patch

from src.json_file_work_airplanes import JsonFileWorkAirplanes


def test_add_airplane_to_file(airplanes_list):
    test_path = "tests/test_files/airplanes.json"
    worker = JsonFileWorkAirplanes(test_path)

    planes_to_add = airplanes_list
    result = worker.add_airplane_to_file(planes_to_add)
    assert result == "Airplanes added\n"

    with open(test_path, encoding="utf-8") as f:
        data = json.load(f)
    assert "airplanes" in data
    assert data["airplanes"] == planes_to_add

    os.remove("tests/test_files/airplanes.json")


def test_get_airplane_info_from_file(json_data):
    test_path = "airplanes.json"
    initial_data = json_data
    with open(test_path, "w", encoding="utf-8") as f:
        json.dump(initial_data, f, indent=2)

    worker = JsonFileWorkAirplanes(test_path)

    result = worker.get_airplane_info_from_file(["4acb03"])
    assert len(result) == 1
    assert result[0]["ID"] == "4acb03"

    result = worker.get_airplane_info_from_file(["4acb03", "3c65c5"])
    assert len(result) == 2
    assert [plane["ID"] for plane in result] == ["4acb03", "3c65c5"]

    os.remove("airplanes.json")


def test_del_airplane_info_from_file(json_data):
    test_path = "airplanes.json"
    initial_data = json_data
    with open(test_path, "w", encoding="utf-8") as f:
        json.dump(initial_data, f, indent=2)

    worker = JsonFileWorkAirplanes(test_path)

    worker.del_airplane_info_from_file(["4acb03"])
    with open(test_path, encoding="utf-8") as f:
        data = json.load(f)
    assert len(data["airplanes"]) == 1
    assert data["airplanes"][0]["ID"] == "3c65c5"

    os.remove("airplanes.json")
