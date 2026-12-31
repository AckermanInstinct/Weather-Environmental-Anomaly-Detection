from app.ingestion.save import is_valid

GOOD = {
    "temperature_2m": 25.0,
    "relative_humidity_2m": 60,
    "precipitation": 0.0,
    "wind_speed_10m": 5.0,
    "surface_pressure": 1010.0,
}


def test_accepts_normal_values() -> None:
    assert is_valid(GOOD)


def test_rejects_impossible_humidity() -> None:
    assert not is_valid({**GOOD, "relative_humidity_2m": 140})


def test_rejects_missing_value() -> None:
    assert not is_valid({**GOOD, "temperature_2m": None})