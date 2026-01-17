"""Test registration endpoint"""
import requests

response = requests.post(
    "http://localhost:8000/api/v1/auth/register",
    json={
        "name": "Test Admin",
        "email": "testadmin999@example.com",
        "password": "TestAdmin123!",
        "role": "ADMIN"
    }
)

print(f"Status: {response.status_code}")
print(f"Response: {response.text}")
