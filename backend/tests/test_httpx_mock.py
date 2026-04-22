from unittest.mock import Mock, patch

from backend.weather_service import collect_alerts, current_weather, forecast_weather


class FakeResponse:
    def __init__(self, json_data):
        self._json_data = json_data

    def raise_for_status(self):
        return None

    def json(self):
        return self._json_data


@patch("backend.weather_service.httpx.get")
def test_current_weather_uses_httpx_get(mock_get):
    mock_get.return_value = FakeResponse(
        {
            "current_weather": {
                "temperature": 18.5,
                "windspeed": 4.2,
                "weathercode": 1,
                "time": "2026-04-22T12:00",
            }
        }
    )

    current = current_weather(1.0, 2.0)
    assert current["temperature"] == 18.5
    assert current["windspeed"] == 4.2
    assert current["weathercode"] == 1


@patch("backend.weather_service.httpx.get")
def test_forecast_weather_returns_parsed_data(mock_get):
    mock_get.return_value = FakeResponse(
        {
            "hourly": {
                "time": ["2026-04-22T12:00", "2026-04-22T13:00"],
                "temperature_2m": [18.5, 19.0],
                "windspeed_10m": [5.0, 6.0],
                "rain": [0.0, 0.0],
                "weathercode": [0, 1],
            }
        }
    )

    forecast = forecast_weather(1.0, 2.0)
    assert len(forecast["forecast"]) == 2
    assert forecast["forecast"][0]["temperature"] == 18.5


@patch("backend.weather_service.httpx.get")
def test_collect_alerts_detects_alerts(mock_get):
    mock_get.return_value = FakeResponse(
        {
            "hourly": {
                "time": ["2026-04-22T12:00", "2026-04-22T13:00"],
                "rain": [0.0, 6.1],
                "windspeed_10m": [10.0, 55.0],
            }
        }
    )

    alerts = collect_alerts(1.0, 2.0)
    assert len(alerts["alerts"]) == 2
