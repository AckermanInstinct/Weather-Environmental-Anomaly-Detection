from datetime import date

from sqlalchemy.orm import Mapped, mapped_column

from app.models.weather import Base


class DailyWeather(Base):
    __tablename__ = "daily_weather"

    city: Mapped[str] = mapped_column(primary_key=True)
    day: Mapped[date] = mapped_column(primary_key=True)
    temperature_2m_mean: Mapped[float]
    relative_humidity_2m_mean: Mapped[float]
    precipitation_sum: Mapped[float]
    wind_speed_10m_max: Mapped[float]
    surface_pressure_mean: Mapped[float]
    data_kind: Mapped[str]