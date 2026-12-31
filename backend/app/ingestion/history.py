import time
from datetime import date

import httpx2
from sqlalchemy import create_engine
from sqlalchemy.dialects.postgresql import insert

from app.core.config import settings
from app.ingestion.weather import CITIES
from app.models.daily import DailyWeather
from app.models.weather import Base

URL = "https://archive-api.open-meteo.com/v1/archive"
FIELDS = [
    "temperature_2m_mean",
    "relative_humidity_2m_mean",
    "precipitation_sum",
    "wind_speed_10m_max",
    "surface_pressure_mean",
]


def build_rows(city: str, daily: dict) -> list[dict]:
    """Turn the API's columns into rows, skipping days with gaps."""
    rows = []
    for index, day in enumerate(daily["time"]):
        values = {field: daily[field][index] for field in FIELDS}
        if None not in values.values():
            rows.append(
                {"city": city, "day": date.fromisoformat(day), "data_kind": "reanalysis", **values}
            )
    return rows


def main() -> None:
    engine = create_engine(settings.database_url, connect_args={"connect_timeout": 15})
    Base.metadata.create_all(engine)

    for city, (latitude, longitude) in CITIES.items():
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "start_date": "2016-01-01",
            "end_date": "2025-12-31",
            "daily": ",".join(FIELDS),
            "timezone": "Asia/Kolkata",
        }
        response = httpx2.get(URL, params=params, timeout=60)
        response.raise_for_status()
        rows = build_rows(city, response.json()["daily"])

        if rows:
            with engine.begin() as connection:
                connection.execute(insert(DailyWeather).values(rows).on_conflict_do_nothing())
        print(city, len(rows), "days loaded")
        time.sleep(30)  # stay within the free API limit


if __name__ == "__main__":
    main()