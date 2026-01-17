$loginBody = @{
    email = "admin@test.com"
    password = "Admin123"
} | ConvertTo-Json

Write-Host "Testing login..." -ForegroundColor Yellow
Write-Host "Request body: $loginBody" -ForegroundColor Gray

try {
    $response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/auth/login" -Method Post -Body $loginBody -ContentType "application/json"
    Write-Host "`nSUCCESS!" -ForegroundColor Green
    Write-Host "Access Token: $($response.access_token.Substring(0, 50))..." -ForegroundColor Gray
    Write-Host "Token Type: $($response.token_type)" -ForegroundColor Gray
} catch {
    Write-Host "`nERROR!" -ForegroundColor Red
    Write-Host "Status Code: $($_.Exception.Response.StatusCode.value__)" -ForegroundColor Red
    $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
    $responseBody = $reader.ReadToEnd()
    Write-Host "Response: $responseBody" -ForegroundColor Red
}
