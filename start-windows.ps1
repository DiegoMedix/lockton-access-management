$ErrorActionPreference = "Stop"
Write-Host "Iniciando servicios de Lockton Sekuritas..." -ForegroundColor Cyan
docker compose up -d
docker compose ps
