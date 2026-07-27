from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_chat_endpoint_returns_response():
    response = client.post("/chat", json={"message": "Hello"})
    assert response.status_code == 200
    body = response.json()
    assert "response" in body
    assert body["response"] != ""