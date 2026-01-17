"""
Simple Authentication Test using requests
"""
import requests

# Test with server on port 8000
BASE_URL = "http://localhost:8000"

print("Testing Health Endpoint...")
try:
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    print(f"✅ Health: {response.json()}\n")
except Exception as e:
    print(f"❌ Error: {e}\n")

print("Registering Admin User...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/register",
        json={
            "name": "Admin Test",
            "email": "admin@test.com",
            "password": "Admin123!",
            "role": "ADMIN"
        },
        timeout=10
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")
except Exception as e:
    print(f"❌ Error: {e}\n")

print("Logging in as Admin...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/login",
        json={
            "email": "admin@test.com",
            "password": "Admin123!"
        },
        timeout=10
    )
    print(f"Status: {response.status_code}")
    data = response.json()
    if response.status_code == 200:
        print(f"✅ Login successful!")
        print(f"Token: {data['access_token'][:30]}...")
        print(f"User: {data['user']['name']} ({data['user']['role']})\n")
        
        # Test get current user
        print("Getting current user info...")
        token = data['access_token']
        response = requests.get(
            f"{BASE_URL}/api/v1/auth/me",
            headers={"Authorization": f"Bearer {token}"},
            timeout=5
        )
        print(f"Status: {response.status_code}")
        print(f"User Info: {response.json()}\n")
    else:
        print(f"Response: {data}\n")
except Exception as e:
    print(f"❌ Error: {e}\n")
