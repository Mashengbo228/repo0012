from fastapi.testclient import TestClient
from src.app.main import app

client = TestClient(app)


def test_duplicate_analysis():
    response = client.get("/analysis/duplicates?campaign_id=1")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_attribution_health():
    response = client.get("/analysis/attribution-health?campaign_id=1")
    assert response.status_code == 200
    data = response.json()
    assert "health_score" in data
    assert "campaign_id" in data
    assert "deductions" in data
