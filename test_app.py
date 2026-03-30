from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_mark_attendance():
    payload = {"student_id": "ST101", "name": "John Doe", "status": "Present"}
    response = client.post("/attendance", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["student_id"] == "ST101"
    assert data["status"] == "Present"
    assert "timestamp" in data

def test_get_records():
    response = client.get("/records")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
