$ErrorActionPreference = "Stop"

Write-Host "=== Lockton Sekuritas | Instalador para Windows ===" -ForegroundColor Cyan

# 1. Verificar Docker y Docker Compose
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host "Error: Docker no está instalado. Instala Docker Desktop y vuelve a intentarlo." -ForegroundColor Red
    exit 1
}

try {
    docker info | Out-Null
} catch {
    Write-Host "Error: Docker Desktop no está en ejecución. Ábrelo y espera a que esté listo." -ForegroundColor Red
    exit 1
}

try {
    docker compose version | Out-Null
} catch {
    Write-Host "Error: Docker Compose v2 no está disponible." -ForegroundColor Red
    exit 1
}

# 2. Construir y levantar servicios
Write-Host "[1/4] Construyendo y levantando contenedores..." -ForegroundColor Yellow
docker compose up --build -d

# 3. Esperar a que SQL Server esté saludable
Write-Host "[2/4] Esperando a que SQL Server esté saludable..." -ForegroundColor Yellow
$maxRetries = 30
$healthy = $false
for ($i = 1; $i -le $maxRetries; $i++) {
    $status = docker inspect -f "{{.State.Health.Status}}" lockton-sqlserver 2>$null
    if ($status -eq "healthy") {
        $healthy = $true
        break
    }
    Start-Sleep -Seconds 3
}

if (-not $healthy) {
    Write-Host "Error: SQL Server no alcanzó el estado saludable a tiempo." -ForegroundColor Red
    exit 1
}

# 4. Inicializar base de datos y usuario de aplicación (idempotente)
Write-Host "[3/4] Inicializando base de datos lockton_access_management..." -ForegroundColor Yellow
docker compose exec -T sqlserver /opt/mssql-tools18/bin/sqlcmd -S localhost -U sa -P "LocktonStrongPass123!" -C -v DB_APP_PASSWORD="LocktonAppPass123!" -i /scripts/001_create_database.sql

# 5. Reiniciar backend y verificar salud
Write-Host "[4/4] Reiniciando backend y verificando servicios..." -ForegroundColor Yellow
docker compose restart backend | Out-Null
Start-Sleep -Seconds 5

try {
    $health = Invoke-RestMethod -Uri "http://localhost:8000/api/health" -Method Get -TimeoutSec 10
    Write-Host "Backend operativo: $($health.status)" -ForegroundColor Green
} catch {
    Write-Host "Advertencia: El backend aún está iniciando. Revisa 'docker compose logs backend'." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "=== Instalación completada ===" -ForegroundColor Green
Write-Host "Frontend: http://localhost:5173"
Write-Host "Backend:  http://localhost:8000"
Write-Host "Swagger:  http://localhost:8000/docs"
Write-Host "Consulta CREDENTIALS.md para las credenciales de demostración."
