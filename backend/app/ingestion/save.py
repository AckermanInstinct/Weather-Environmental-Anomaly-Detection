from datetime import datetime, timezone

from sqlalchemy import create_engine
from sqlalchemy.dialects.postgresql import insert

from app.core.config import settings
from app.ingestion.weather import CITIES, fetch_current_weather
from app.models.weather import Base, WeatherRecord

LIMITS = {
    "temperature_2m": (-50, 60),
    "relative_humidity_2m": (0, 100),
    "precipitation": (0, 500),
    "wind_speed_10m": (0, 400),
    "surface_pressure": (500, 1100),
}


def is_valid(data: dict) -> bool:
    """Reject missing or impossible values."""
    return all(
        data.get(name) is not None and low <= data[name] <= high
        for name, (low, high) in LIMITS.items()
    )


def main() -> None:
    engine = create_engine(settings.database_url, connect_args={"connect_timeout": 15})
    Base.metadata.create_all(engine)

    for city, (latitude, longitude) in CITIES.items():
        data = fetch_current_weather(latitude, longitude)
        if not is_valid(data):
            print(city, "skipped: invalid values")
            continue

        statement = insert(WeatherRecord).values(
            city=city,
            observed_at=datetime.fromisoformat(data["time"]).replace(tzinfo=timezone.utc),
            interval_seconds=data["interval"],
            temperature_c=data["temperature_2m"],
            humidity_pct=data["relative_humidity_2m"],
            precipitation_mm=data["precipitation"],
            wind_speed_kmh=data["wind_speed_10m"],
            surface_pressure_hpa=data["surface_pressure"],
            source="open-meteo",
            data_kind="model",
        ).on_conflict_do_nothing()

        with engine.begin() as connection:
            added = connection.execute(statement).rowcount
        print(city, "saved" if added else "already saved")


if __name__ == "__main__":
    main()