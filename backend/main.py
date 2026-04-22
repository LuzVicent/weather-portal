import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from backend.weather_service import collect_alerts, current_weather, forecast_weather

app = FastAPI(title="Weather Portal API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/weather/current")
def get_current(lat: float = Query(...), lon: float = Query(...)):
    try:
        return current_weather(lat, lon)
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=str(exc))


@app.get("/weather/forecast")
def get_forecast(lat: float = Query(...), lon: float = Query(...)):
    try:
        return forecast_weather(lat, lon)
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=str(exc))


@app.get("/weather/alerts")
def get_alerts(lat: float = Query(...), lon: float = Query(...)):
    try:
        return collect_alerts(lat, lon)
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=str(exc))
