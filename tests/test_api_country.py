from src.api_country import ApiDataCountry
from unittest.mock import patch, mock_open, MagicMock
from src.api_airplane import ApiDataAirplane

@patch("requests.get")
def test_get_data_country(mock_get):
    mock_response = mock_get.return_value
    mock_response.json.return_value = [
        {
            "place_id": 346277167,
            "licence": "Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright",
            "osm_type": "relation",
            "osm_id": 1428125,
            "lat": "61.0666922",
            "lon": "-107.9917070",
            "class": "boundary",
            "type": "administrative",  # опечатка сохранена как в оригинале
            "place_rank": 4,
            "importance": 0.9082390417046676,
            "addresstype": "country",  # опечатка сохранена как в оригинале
            "name": "Canada",
            "display_name": "Canada",
            "boundingbox": [
                "41.6765597",
                "83.3362128",
                "-141.0027500",
                "-52.3237664"
            ]
        }
    ]

    result = ApiDataCountry('XXX').get_data()
    expected = ["41.6765597", "83.3362128", "-141.0027500", "-52.3237664"]
    assert result == expected

    result = None
