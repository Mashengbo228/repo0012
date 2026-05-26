from fastapi.testclient import TestClient
from src.app.main import app

client = TestClient(app)


def test_get_campaign_report():
    response = client.get("/reports/campaign/1")
    assert response.status_code == 200
    data = response.json()
    assert "campaign_id" in data
    assert "health_score" in data


def test_generate_campaign_report():
    response = client.post("/reports/campaign/1/generate")
    assert response.status_code == 201
    data = response.json()
    assert data["campaign_id"] == 1
    assert "health_score" in data
