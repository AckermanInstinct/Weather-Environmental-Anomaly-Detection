from fastapi.testclient import TestClient

from app.main import app


def test_passes_city_filter(monkeypatch) -> None:
    monkeypatch.setattr("app.api.anomalies.fetch_anomalies", lambda city: [{"city": city}])

    response = TestClient(app).get("/api/v1/anomalies?city=Delhi")

    assert response.json() == [{"city": "Delhi"}]