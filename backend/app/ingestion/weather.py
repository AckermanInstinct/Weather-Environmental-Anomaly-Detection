import httpx2

URL = "https://api.open-meteo.com/v1/forecast"

CITIES = {
    "Delhi": (28.61, 77.21),
    "Mumbai": (19.08, 72.88),
    "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36),
}


def fetch_current_weather(latitude: float, longitude: float) -> dict:
    """Get the latest modelled weather for one place."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,surface_pressure",
        "timezone": "UTC",
    }
    response = httpx2.get(URL, params=params, timeout=15)
    response.raise_for_status()
    return response.json()["current"]


if __name__ == "__main__":
    for city, (latitude, longitude) in CITIES.items():
        try:
            print(city, fetch_current_weather(latitude, longitude))
        except httpx2.HTTPError as error:
            print(city, "failed:", type(error).__name__)