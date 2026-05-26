import pytest
from fastapi.testclient import TestClient
from src.app.main import app
from src.db.init_db import init_tables

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_campaigns():
    response = client.get("/campaigns")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_create_and_get_campaign():
    payload = {
        "name": "API Test Campaign",
        "platform": "douyin",
        "budget": 5000,
        "status": "active",
        "start_date": "2024-06-01T00:00:00",
        "advertiser_id": "adv_api_test",
    }
    create_resp = client.post("/campaigns", json=payload)
    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["name"] == payload["name"]

    get_resp = client.get(f"/campaigns/{created['id']}")
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == created["id"]


def test_update_campaign():
    payload = {
        "name": "Update Test",
        "platform": "toutiao",
        "budget": 1000,
        "status": "active",
        "start_date": "2024-06-01T00:00:00",
        "advertiser_id": "adv_upd",
    }
    create_resp = client.post("/campaigns", json=payload)
    cid = create_resp.json()["id"]
    update_resp = client.put(f"/campaigns/{cid}", json={"name": "Updated Name"})
    assert update_resp.status_code == 200
    assert update_resp.json()["name"] == "Updated Name"


def test_delete_campaign():
    payload = {
        "name": "Delete Test",
        "platform": "baidu",
        "budget": 1000,
        "status": "active",
        "start_date": "2024-06-01T00:00:00",
        "advertiser_id": "adv_del",
    }
    create_resp = client.post("/campaigns", json=payload)
    cid = create_resp.json()["id"]
    del_resp = client.delete(f"/campaigns/{cid}")
    assert del_resp.status_code == 204
    get_resp = client.get(f"/campaigns/{cid}")
    assert get_resp.status_code == 404
