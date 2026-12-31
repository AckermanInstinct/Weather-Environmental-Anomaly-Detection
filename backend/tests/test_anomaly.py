from datetime import date

from app.ml.temperature import robust_score, severity

HISTORY = [(date(y, 12, d), 14.0 + d % 3) for y in range(2016, 2025) for d in range(1, 32)]
DAY = date(2025, 12, 15)


def test_hot_day_is_flagged() -> None:
    assert severity(robust_score(DAY, 25.0, HISTORY)) == "high"


def test_normal_day_is_not_flagged() -> None:
    assert severity(robust_score(DAY, 15.0, HISTORY)) is None


def test_future_data_is_ignored() -> None:
    future = [(date(2026, 12, d), 40.0) for d in range(1, 32)]
    assert robust_score(DAY, 25.0, HISTORY + future) == robust_score(DAY, 25.0, HISTORY)