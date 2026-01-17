$body = @{
    name = "Test Admin"
    email = "admin@test.com"
    password = "Admin123"
    role = "ADMIN"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/auth/register" -Method Post -Body $body -ContentType "application/json"

Write-Host "SUCCESS!" -ForegroundColor Green
Write-Host "User ID: $($response.id)"
Write-Host "Email: $($response.email)"
Write-Host "Role: $($response.role)"
