from datetime import date
from statistics import median

from sqlalchemy import create_engine, select

from app.core.config import settings
from app.ingestion.weather import CITIES
from app.models.daily import DailyWeather


def robust_score(day: date, value: float, history: list[tuple[date, float]]) -> float | None:
    """How unusual a value is for its season, using earlier years only."""
    target = day.timetuple().tm_yday
    similar = []
    for past_day, past_value in history:
        gap = abs(past_day.timetuple().tm_yday - target)
        if past_day.year < day.year and min(gap, 365 - gap) <= 15:
            similar.append(past_value)

    if len(similar) < 100:
        return None
    middle = median(similar)
    spread = median(abs(item - middle) for item in similar)
    if spread == 0:
        return None
    return 0.6745 * (value - middle) / spread


def severity(score: float) -> str | None:
    size = abs(score)
    if size >= 4.5:
        return "high"
    if size >= 3.5:
        return "medium"
    if size >= 3:
        return "low"
    return None


def main() -> None:
    engine = create_engine(settings.database_url, connect_args={"connect_timeout": 15})

    for city in CITIES:
        query = select(DailyWeather.day, DailyWeather.temperature_2m_mean).where(
            DailyWeather.city == city
        )
        with engine.connect() as connection:
            rows = [(row[0], row[1]) for row in connection.execute(query)]

        found = []
        for day, value in sorted(rows):
            if day.year != 2025:
                continue
            score = robust_score(day, value, rows)
            if score is not None and severity(score):
                found.append((day, value, round(score, 1), severity(score)))

        print(f"\n{city}: {len(rows)} days stored, {len(found)} unusual days in 2025")
        for day, value, score, level in found:
            print(f"  {day}  {value} C  score {score}  {level}")


if __name__ == "__main__":
    main()