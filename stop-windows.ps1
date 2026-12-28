$ErrorActionPreference = "Stop"
Write-Host "Deteniendo servicios de Lockton Sekuritas (conservando datos)..." -ForegroundColor Yellow
docker compose stop
docker compose ps
