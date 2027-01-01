from fastapi.testclient import TestClient

from app.main import app


def test_passes_filters(monkeypatch) -> None:
    monkeypatch.setattr(
        "app.api.anomalies.fetch_anomalies",
        lambda city, parameter: [{"city": city, "parameter": parameter}],
    )

    response = TestClient(app).get("/api/v1/anomalies?city=Delhi&parameter=wind")

    assert response.json() == [{"city": "Delhi", "parameter": "wind"}]