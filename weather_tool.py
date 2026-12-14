import requests

def get_weather(latitude=-0.37, longitude=35.28):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation",
        "hourly": "precipitation",
        "forecast_hours": 6,
        "timezone": "Africa/Nairobi",
    }

    try:
        reply = requests.get(url, params=params, timeout=10)
        reply.raise_for_status()
        data = reply.json()
    except Exception as e:
        return {"error": f"Could not get weather data: {e}"}

    current = data["current"]
    hourly = data["hourly"]

    return {
        "temperature_c": current["temperature_2m"],
        "humidity_percent": current["relative_humidity_2m"],
        "rain_now_mm": current["precipitation"],
        "rain_next_6h_mm": round(sum(hourly["precipitation"]), 1),
    }

if __name__ == "__main__":
    print(get_weather())