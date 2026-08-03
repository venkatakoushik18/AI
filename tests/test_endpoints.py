from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_dashboard():
    response = client.get(
        "/dashboard/stats",
        headers={"x-api-key": "smartretail123"}
    )
    assert response.status_code == 200


def test_reviews():
    response = client.get("/reviews")
    assert response.status_code == 200