from datetime import date

from app.ml.rainfall import detect_rainfall

HISTORY = [(date(y, 7, d), float(d)) for y in range(2016, 2025) for d in range(1, 32)]
DAY = date(2025, 7, 15)


def test_extreme_rain_is_high() -> None:
    assert detect_rainfall(DAY, 200.0, HISTORY)[1] == "high"


def test_ordinary_rain_is_not_flagged() -> None:
    assert detect_rainfall(DAY, 15.0, HISTORY)[1] is None


def test_light_rain_is_ignored() -> None:
    assert detect_rainfall(DAY, 5.0, HISTORY) == (None, None)