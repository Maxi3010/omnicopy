import os

os.environ.setdefault("SQLITE_FILE_NAME", "test_omnicopy.db")

from fastapi.testclient import TestClient

from main import app


def test_root_endpoint():
    with TestClient(app) as client:
        response = client.get("/api/v1/")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_campaign_crud_flow():
    with TestClient(app) as client:
        created = client.post(
            "/api/v1/campaigns",
            json={"name": "Portfolio Test Campaign"},
        )
        assert created.status_code == 201
        campaign = created.json()["data"]
        campaign_id = campaign["campaign_id"]
        assert campaign["name"] == "Portfolio Test Campaign"

        updated = client.patch(
            f"/api/v1/campaigns/{campaign_id}",
            json={"name": "Updated Portfolio Campaign"},
        )
        assert updated.status_code == 200
        assert updated.json()["data"]["name"] == "Updated Portfolio Campaign"

        fetched = client.get(f"/api/v1/campaigns/{campaign_id}")
        assert fetched.status_code == 200
        assert fetched.json()["data"]["campaign_id"] == campaign_id

        deleted = client.delete(f"/api/v1/campaigns/{campaign_id}")
        assert deleted.status_code == 204

        missing = client.get(f"/api/v1/campaigns/{campaign_id}")
        assert missing.status_code == 404
