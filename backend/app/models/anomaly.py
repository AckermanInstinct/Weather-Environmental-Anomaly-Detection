from datetime import date

from sqlalchemy.orm import Mapped, mapped_column

from app.models.weather import Base


class Anomaly(Base):
    __tablename__ = "anomalies"

    city: Mapped[str] = mapped_column(primary_key=True)
    day: Mapped[date] = mapped_column(primary_key=True)
    parameter: Mapped[str] = mapped_column(primary_key=True)
    value: Mapped[float]
    score: Mapped[float]
    severity: Mapped[str]