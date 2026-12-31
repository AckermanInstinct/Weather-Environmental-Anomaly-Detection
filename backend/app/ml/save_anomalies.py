from sqlalchemy import create_engine, delete, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.ingestion.weather import CITIES
from app.ml.temperature import robust_score, severity
from app.models.anomaly import Anomaly
from app.models.daily import DailyWeather
from app.models.weather import Base


def main() -> None:
    engine = create_engine(settings.database_url, connect_args={"connect_timeout": 15})
    Base.metadata.create_all(engine)

    for city in CITIES:
        with Session(engine) as session, session.begin():
            query = select(DailyWeather.day, DailyWeather.temperature_2m_mean).where(
                DailyWeather.city == city
            )
            rows = [(row[0], row[1]) for row in session.execute(query)]
            session.execute(
                delete(Anomaly).where(Anomaly.city == city, Anomaly.parameter == "temperature")
            )
            count = 0
            for day, value in rows:
                if day.year != 2025:
                    continue
                score = robust_score(day, value, rows)
                if score is not None and severity(score):
                    session.add(
                        Anomaly(
                            city=city, day=day, parameter="temperature",
                            value=value, score=score, severity=severity(score),
                        )
                    )
                    count += 1
        print(city, count, "anomalies saved")


if __name__ == "__main__":
    main()