from datetime import datetime

from sqlalchemy import DateTime, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class WeatherRecord(Base):
    __tablename__ = "weather_records"
    __table_args__ = (UniqueConstraint("city", "observed_at", "source"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    city: Mapped[str]
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    interval_seconds: Mapped[int]
    temperature_c: Mapped[float]
    humidity_pct: Mapped[float]
    precipitation_mm: Mapped[float]
    wind_speed_kmh: Mapped[float]
    surface_pressure_hpa: Mapped[float]
    source: Mapped[str]
    data_kind: Mapped[str]