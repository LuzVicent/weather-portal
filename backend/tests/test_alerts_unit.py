from backend.weather_service import build_alerts


def test_build_alerts_returns_empty_when_no_thresholds_met():
    hourly = {
        "time": ["2026-04-22T00:00"],
        "rain": [0.0],
        "windspeed_10m": [10.0],
    }

    assert build_alerts(hourly) == []


def test_build_alerts_returns_rain_alert():
    hourly = {
        "time": ["2026-04-22T03:00"],
        "rain": [6.2],
        "windspeed_10m": [12.0],
    }

    alerts = build_alerts(hourly)
    assert len(alerts) == 1
    assert "lluvia fuerte" in alerts[0].lower()


def test_build_alerts_returns_wind_alert():
    hourly = {
        "time": ["2026-04-22T04:00"],
        "rain": [0.5],
        "windspeed_10m": [52.3],
    }

    alerts = build_alerts(hourly)
    assert len(alerts) == 1
    assert "viento fuerte" in alerts[0]
