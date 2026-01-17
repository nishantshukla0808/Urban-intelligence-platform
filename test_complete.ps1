Write-Host "`n=== TESTING AUTHENTICATION APIs ===`n" -ForegroundColor Cyan

# Test 1: Register Admin
Write-Host "1. Registering Admin User..." -ForegroundColor Yellow
$registerBody = @{
    name = "Admin User"
    email = "admin2@test.com"
    password = "Admin123"
    role = "ADMIN"
} | ConvertTo-Json

try {
    $user = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/auth/register" -Method Post -Body $registerBody -ContentType "application/json"
    Write-Host "   ✓ Registration successful: $($user.email)" -ForegroundColor Green
} catch {
    Write-Host "   ✗ Registration failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 2: Login
Write-Host "`n2. Logging in..." -ForegroundColor Yellow
$loginBody = @{
    email = "admin2@test.com"
    password = "Admin123"
} | ConvertTo-Json

try {
    $tokenResponse = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/auth/login" -Method Post -Body $loginBody -ContentType "application/json"
    $token = $tokenResponse.access_token
    Write-Host "   ✓ Login successful!" -ForegroundColor Green
    Write-Host "   Token: $($token.Substring(0, 50))..." -ForegroundColor Gray
} catch {
    Write-Host "   ✗ Login failed: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Test 3: Access /me endpoint
Write-Host "`n3. Testing /me endpoint..." -ForegroundColor Yellow
try {
    $headers = @{
        Authorization = "Bearer $token"
    }
    $currentUser = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/auth/me" -Method Get -Headers $headers
    Write-Host "   ✓ Retrieved user info:" -ForegroundColor Green
    Write-Host "     Name: $($currentUser.name)" -ForegroundColor Gray
    Write-Host "     Email: $($currentUser.email)" -ForegroundColor Gray
    Write-Host "     Role: $($currentUser.role)" -ForegroundColor Gray
} catch {
    Write-Host "   ✗ /me endpoint failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 4: Register Citizen
Write-Host "`n4. Registering Citizen User..." -ForegroundColor Yellow
$citizenBody = @{
    name = "Citizen User"
    email = "citizen@test.com"
    password = "Citizen123"
    role = "CITIZEN"
} | ConvertTo-Json

try {
    $citizen = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/auth/register" -Method Post -Body $citizenBody -ContentType "application/json"
    Write-Host "   ✓ Citizen registered: $($citizen.email)" -ForegroundColor Green
} catch {
    Write-Host "   ✗ Registration failed: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n=== ALL TESTS COMPLETED ===`n" -ForegroundColor Cyan
