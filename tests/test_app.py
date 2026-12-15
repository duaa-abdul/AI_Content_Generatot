
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home_page():
    response = client.get("/")
    assert response.status_code == 200

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_invalid_topic():
    response = client.post(
        "/api/generate",
        json={"topic": "AI"}
    )
    assert response.status_code == 422

def test_generation_requires_api_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    response = client.post(
        "/api/generate",
        json={"topic": "Artificial Intelligence in Healthcare"}
    )

    assert response.status_code == 500