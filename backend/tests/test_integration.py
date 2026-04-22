from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_current_endpoint_returns_current_weather():
    response = client.get("/weather/current", params={"lat": 40.7128, "lon": -74.0060})
    assert response.status_code == 200
    data = response.json()
    assert "temperature" in data
    assert "windspeed" in data
    assert "weathercode" in data


def test_forecast_endpoint_returns_24_hour_forecast():
    response = client.get("/weather/forecast", params={"lat": 40.7128, "lon": -74.0060})
    assert response.status_code == 200
    data = response.json()
    assert "forecast" in data
    assert isinstance(data["forecast"], list)
    assert len(data["forecast"]) <= 24


def test_alerts_endpoint_returns_alerts_list():
    response = client.get("/weather/alerts", params={"lat": 40.7128, "lon": -74.0060})
    assert response.status_code == 200
    data = response.json()
    assert "alerts" in data
    assert isinstance(data["alerts"], list)
