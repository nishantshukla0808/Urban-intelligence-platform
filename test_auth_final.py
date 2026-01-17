"""
Quick test script for authentication endpoints
"""
import requests
import time

BASE_URL = "http://localhost:8000"

print("="*60)
print("AUTHENTICATION API TESTS")
print("="*60)

# Test 1: Health Check
print("\n1. Health Check...")
try:
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    if response.status_code == 200:
        print(f"   SUCCESS: {response.json()['status']}")
    else:
        print(f"   FAILED: Status {response.status_code}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 2: Register Admin
print("\n2. Register Admin User...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/register",
        json={
            "name": "System Admin",
            "email": "admin@urban.ai",
            "password": "Admin123",
            "role": "ADMIN"
        },
        timeout=10
    )
    if response.status_code == 201:
        data = response.json()
        print(f"   SUCCESS: {data['name']} ({data['role']}) - {data['email']}")
    else:
        print(f"   FAILED: Status {response.status_code}")
        print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 3: Register Citizen
print("\n3. Register Citizen User...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/register",
        json={
            "name": "John Smith",
            "email": "john@citizen.com",
            "password": "Citizen123",
            "role": "CITIZEN"
        },
        timeout=10
    )
    if response.status_code == 201:
        data = response.json()
        print(f"   SUCCESS: {data['name']} ({data['role']}) - {data['email']}")
    else:
        print(f"   FAILED: Status {response.status_code}")
        print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 4: Login Admin
print("\n4. Login as Admin...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/login",
        json={
            "email": "admin@urban.ai",
            "password": "Admin123"
        },
        timeout=10
    )
    if response.status_code == 200:
        data = response.json()
        admin_token = data['access_token']
        print(f"   SUCCESS: {data['user']['name']} logged in")
        print(f"   Token: {admin_token[:40]}...")
        
        # Test 5: Get current user
        print("\n5. Get Current User Info...")
        response = requests.get(
            f"{BASE_URL}/api/v1/auth/me",
            headers={"Authorization": f"Bearer {admin_token}"},
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            print(f"   SUCCESS: {data['name']} - {data['role']}")
        else:
            print(f"   FAILED: Status {response.status_code}")
    else:
        print(f"   FAILED: Status {response.status_code}")
        print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 6: Duplicate Email
print("\n6. Test Duplicate Email...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/register",
        json={
            "name": "Another Admin",
            "email": "admin@urban.ai",
            "password": "Another123",
            "role": "ADMIN"
        },
        timeout=10
    )
    if response.status_code == 422:
        print(f"   SUCCESS: Duplicate email rejected correctly")
    else:
        print(f"   UNEXPECTED: Status {response.status_code}")
        print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 7: Weak Password
print("\n7. Test Weak Password...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/register",
        json={
            "name": "Weak User",
            "email": "weak@test.com",
            "password": "weak"
        },
        timeout=10
    )
    if response.status_code == 422:
        print(f"   SUCCESS: Weak password rejected correctly")
    else:
        print(f"   UNEXPECTED: Status {response.status_code}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 8: Invalid Login
print("\n8. Test Invalid Login...")
try:
    response = requests.post(
        f"{BASE_URL}/api/v1/auth/login",
        json={
            "email": "admin@urban.ai",
            "password": "WrongPassword"
        },
        timeout=10
    )
    if response.status_code == 401:
        print(f"   SUCCESS: Invalid credentials rejected correctly")
    else:
        print(f"   UNEXPECTED: Status {response.status_code}")
except Exception as e:
    print(f"   ERROR: {e}")

# Test 9: Access without token
print("\n9. Test Access Without Token...")
try:
    response = requests.get(f"{BASE_URL}/api/v1/auth/me", timeout=5)
    if response.status_code == 403:
        print(f"   SUCCESS: Unauthorized access blocked")
    else:
        print(f"   UNEXPECTED: Status {response.status_code}")
except Exception as e:
    print(f"   ERROR: {e}")

print("\n" + "="*60)
print("ALL TESTS COMPLETED")
print("="*60)
