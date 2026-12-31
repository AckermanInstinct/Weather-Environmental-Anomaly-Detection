from fastapi import APIRouter
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.anomaly import Anomaly

router = APIRouter()


def fetch_anomalies(city: str | None) -> list[dict]:
    engine = create_engine(settings.database_url, connect_args={"connect_timeout": 15})
    query = select(Anomaly).order_by(Anomaly.day.desc())
    if city:
        query = query.where(Anomaly.city == city)
    with Session(engine) as session:
        return [
            {"city": a.city, "day": a.day, "parameter": a.parameter,
             "value": a.value, "score": round(a.score, 2), "severity": a.severity}
            for a in session.scalars(query)
        ]


@router.get("/anomalies")
def list_anomalies(city: str | None = None) -> list[dict]:
    """Stored anomalies, newest first."""
    return fetch_anomalies(city)