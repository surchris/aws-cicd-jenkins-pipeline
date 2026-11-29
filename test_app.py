
from app import app


def test_home_status_code():
    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200


def test_home_response():
    with app.test_client() as client:
        response = client.get("/")
        data = response.get_json()

        assert data["application"] == "AWS CI/CD Pipeline"
        assert data["status"] == "running"
        assert data["version"] == "1.0.0"


def test_health_status_code():
    with app.test_client() as client:
        response = client.get("/health")
        assert response.status_code == 200


def test_health_response():
    with app.test_client() as client:
        response = client.get("/health")
        assert response.get_json()["status"] == "healthy"


def test_invalid_endpoint():
    with app.test_client() as client:
        response = client.get("/invalid")
        assert response.status_code == 404
