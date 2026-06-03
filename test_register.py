from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

response = client.post("/api/register", json={
    "company_name": "Test",
    "email": "test2@test.com",
    "password": "password"
})

print("Status Code:", response.status_code)
print("Response JSON:", response.text)
