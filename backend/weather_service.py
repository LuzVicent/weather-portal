import httpx
from typing import Any, Dict, List

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_weather(lat: float, lon: float) -> Dict[str, Any]:
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,windspeed_10m,weathercode,rain",
        "current_weather": "true",
        "forecast_days": 1,
        "timezone": "UTC",
    }
    response = httpx.get(OPEN_METEO_URL, params=params, timeout=10.0)
    response.raise_for_status()
    return response.json()


def build_alerts(hourly: Dict[str, List[Any]]) -> List[str]:
    times = hourly.get("time", [])
    rain = hourly.get("rain", [])
    wind = hourly.get("windspeed_10m", [])
    alerts: List[str] = []

    for index, time in enumerate(times):
        if index >= len(rain) or index >= len(wind):
            break
        if rain[index] > 5.0:
            alerts.append(f"Alerta lluvia fuerte en {time}: {rain[index]} mm")
        if wind[index] > 50.0:
            alerts.append(f"Alerta viento fuerte en {time}: {wind[index]} km/h")

    return alerts


def current_weather(lat: float, lon: float) -> Dict[str, Any]:
    data = fetch_weather(lat, lon)
    current = data.get("current_weather", {})
    return {
        "temperature": current.get("temperature"),
        "windspeed": current.get("windspeed"),
        "weathercode": current.get("weathercode"),
        "time": current.get("time"),
    }


def forecast_weather(lat: float, lon: float) -> Dict[str, Any]:
    data = fetch_weather(lat, lon)
    hourly = data.get("hourly", {})
    times = hourly.get("time", [])
    temps = hourly.get("temperature_2m", [])
    winds = hourly.get("windspeed_10m", [])
    rains = hourly.get("rain", [])
    codes = hourly.get("weathercode", [])

    forecast = []
    for i in range(min(24, len(times))):
        forecast.append(
            {
                "time": times[i],
                "temperature": temps[i] if i < len(temps) else None,
                "windspeed": winds[i] if i < len(winds) else None,
                "rain": rains[i] if i < len(rains) else None,
                "weathercode": codes[i] if i < len(codes) else None,
            }
        )

    return {"forecast": forecast}


def collect_alerts(lat: float, lon: float) -> Dict[str, Any]:
    data = fetch_weather(lat, lon)
    hourly = data.get("hourly", {})
    return {"alerts": build_alerts(hourly)}
