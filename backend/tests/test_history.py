from app.ingestion.history import FIELDS, build_rows


def test_skips_days_with_missing_values() -> None:
    daily = {"time": ["2025-01-01", "2025-01-02"]}
    daily.update({field: [1.0, 1.0] for field in FIELDS})
    daily["precipitation_sum"] = [0.0, None]

    rows = build_rows("Delhi", daily)

    assert len(rows) == 1