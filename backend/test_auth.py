"""
Test Authentication Endpoints
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def print_response(title, response):
    """Pretty print response"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")
    print(f"{'='*60}\n")


# Test 1: Health Check
print("\n🔍 Testing Health Check Endpoint...")
response = requests.get(f"{BASE_URL}/health")
print_response("Health Check", response)


# Test 2: Register Admin User
print("\n📝 Testing User Registration (ADMIN)...")
admin_data = {
    "name": "Admin User",
    "email": "admin@urban.com",
    "password": "Admin123!",
    "role": "ADMIN"
}
response = requests.post(f"{BASE_URL}/api/v1/auth/register", json=admin_data)
print_response("Register Admin User", response)


# Test 3: Register Citizen User
print("\n📝 Testing User Registration (CITIZEN)...")
citizen_data = {
    "name": "John Citizen",
    "email": "citizen@urban.com",
    "password": "Citizen123!"
}
response = requests.post(f"{BASE_URL}/api/v1/auth/register", json=citizen_data)
print_response("Register Citizen User", response)


# Test 4: Login with Admin
print("\n🔐 Testing Login (Admin)...")
login_data = {
    "email": "admin@urban.com",
    "password": "Admin123!"
}
response = requests.post(f"{BASE_URL}/api/v1/auth/login", json=login_data)
print_response("Admin Login", response)

if response.status_code == 200:
    admin_token = response.json()["access_token"]
    print(f"✅ Admin Token: {admin_token[:50]}...")
    
    # Test 5: Get Current User Info
    print("\n👤 Testing Get Current User (with token)...")
    headers = {"Authorization": f"Bearer {admin_token}"}
    response = requests.get(f"{BASE_URL}/api/v1/auth/me", headers=headers)
    print_response("Get Current User", response)


# Test 6: Login with Citizen
print("\n🔐 Testing Login (Citizen)...")
login_data = {
    "email": "citizen@urban.com",
    "password": "Citizen123!"
}
response = requests.post(f"{BASE_URL}/api/v1/auth/login", json=login_data)
print_response("Citizen Login", response)

if response.status_code == 200:
    citizen_token = response.json()["access_token"]
    print(f"✅ Citizen Token: {citizen_token[:50]}...")


# Test 7: Try Invalid Login
print("\n❌ Testing Invalid Login...")
login_data = {
    "email": "admin@urban.com",
    "password": "WrongPassword"
}
response = requests.post(f"{BASE_URL}/api/v1/auth/login", json=login_data)
print_response("Invalid Login Attempt", response)


# Test 8: Try Duplicate Registration
print("\n❌ Testing Duplicate Email Registration...")
response = requests.post(f"{BASE_URL}/api/v1/auth/register", json=admin_data)
print_response("Duplicate Email Registration", response)


# Test 9: Try Weak Password
print("\n❌ Testing Weak Password Registration...")
weak_password_data = {
    "name": "Test User",
    "email": "test@urban.com",
    "password": "weak"
}
response = requests.post(f"{BASE_URL}/api/v1/auth/register", json=weak_password_data)
print_response("Weak Password Registration", response)


# Test 10: Try Access Without Token
print("\n❌ Testing Access Without Token...")
response = requests.get(f"{BASE_URL}/api/v1/auth/me")
print_response("Access Without Token", response)


print("\n" + "="*60)
print("🎉 ALL AUTHENTICATION TESTS COMPLETED!")
print("="*60)
