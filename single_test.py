import requests

resp = requests.post(
    "http://localhost:8000/api/v1/auth/register",
    json={
        "name": "Quick Test",
        "email": "quick@test.com",
        "password": "Test1234",
        "role": "CITIZEN"
    }
)

print(f"Status: {resp.status_code}")
print(f"Response: {resp.json()}")
