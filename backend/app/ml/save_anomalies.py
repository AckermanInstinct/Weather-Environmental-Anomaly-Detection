from sqlalchemy import create_engine, delete, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.ingestion.weather import CITIES
from app.ml.rainfall import detect_rainfall
from app.ml.temperature import robust_score, severity
from app.models.anomaly import Anomaly
from app.models.daily import DailyWeather
from app.models.weather import Base


def detect_spread(day, value, history):
    score = robust_score(day, value, history)
    return score, severity(score) if score is not None else None


PARAMETERS = {
    "temperature": (DailyWeather.temperature_2m_mean, detect_spread),
    "wind": (DailyWeather.wind_speed_10m_max, detect_spread),
    "rainfall": (DailyWeather.precipitation_sum, detect_rainfall),
}


def main() -> None:
    engine = create_engine(settings.database_url, connect_args={"connect_timeout": 15})
    Base.metadata.create_all(engine)

    for city in CITIES:
        for parameter, (column, detect) in PARAMETERS.items():
            with Session(engine) as session, session.begin():
                query = select(DailyWeather.day, column).where(DailyWeather.city == city)
                rows = [(row[0], row[1]) for row in session.execute(query)]
                session.execute(
                    delete(Anomaly).where(Anomaly.city == city, Anomaly.parameter == parameter)
                )
                count = 0
                for day, value in rows:
                    if day.year != 2025:
                        continue
                    score, level = detect(day, value, rows)
                    if level:
                        session.add(Anomaly(city=city, day=day, parameter=parameter,
                                            value=value, score=score, severity=level))
                        count += 1
            print(city, parameter, count)


if __name__ == "__main__":
    main()