from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register():
    response = client.post("/register", json={
        "username": "testuser",
        "password": "testpass",
        "email": "test@test.com"
    })
    assert response.status_code in (200, 400)

def test_login():
    response = client.post("/login", data={
        "username": "testuser",
        "password": "testpass"
    },
    headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    # Either successful login or invalid credentials
    assert response.status_code in (200, 401)
    if response.status_code == 200:
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"