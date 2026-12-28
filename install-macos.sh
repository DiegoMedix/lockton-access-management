#!/usr/bin/env bash
set -euo pipefail

echo "=== Lockton Sekuritas | Instalador para macOS ==="

# 1. Verificar Docker y Docker Compose
if ! command -v docker >/dev/null 2>&1; then
  echo "Error: Docker no está instalado. Instala Docker Desktop para Mac y vuelve a intentarlo."
  exit 1
fi

if ! docker info >/dev/null 2>&1; then
  echo "Error: Docker Desktop no está en ejecución. Ábrelo y espera a que esté listo."
  exit 1
fi

if ! docker compose version >/dev/null 2>&1; then
  echo "Error: Docker Compose v2 no está disponible."
  exit 1
fi

ARCH="$(uname -m)"
if [[ "$ARCH" == "arm64" ]]; then
  echo "Nota (Apple Silicon): SQL Server 2022 se ejecutará mediante emulación linux/amd64."
  echo "Asegúrate de tener habilitado 'Use Rosetta for x86_64/amd64 emulation' en Docker Desktop."
fi

# 2. Construir y levantar servicios
echo "[1/4] Construyendo y levantando contenedores..."
docker compose up --build -d

# 3. Esperar a que SQL Server esté saludable
echo "[2/4] Esperando a que SQL Server esté saludable..."
HEALTHY=false
for _ in $(seq 1 30); do
  STATUS="$(docker inspect -f '{{.State.Health.Status}}' lockton-sqlserver 2>/dev/null || true)"
  if [[ "$STATUS" == "healthy" ]]; then
    HEALTHY=true
    break
  fi
  sleep 3
done

if [[ "$HEALTHY" != "true" ]]; then
  echo "Error: SQL Server no alcanzó el estado saludable a tiempo."
  exit 1
fi

# 4. Inicializar base de datos y usuario de aplicación (idempotente)
echo "[3/4] Inicializando base de datos lockton_access_management..."
docker compose exec -T sqlserver /opt/mssql-tools18/bin/sqlcmd \
  -S localhost -U sa -P "LocktonStrongPass123!" -C \
  -v DB_APP_PASSWORD="LocktonAppPass123!" \
  -i /scripts/001_create_database.sql

# 5. Reiniciar backend y verificar salud
echo "[4/4] Reiniciando backend y verificando servicios..."
docker compose restart backend >/dev/null
sleep 5

if curl -fsS http://localhost:8000/api/health >/dev/null 2>&1; then
  echo "Backend operativo: http://localhost:8000/api/health"
else
  echo "Advertencia: El backend aún está iniciando. Revisa 'docker compose logs backend'."
fi

echo ""
echo "=== Instalación completada ==="
echo "Frontend: http://localhost:5173"
echo "Backend:  http://localhost:8000"
echo "Swagger:  http://localhost:8000/docs"
echo "Consulta CREDENTIALS.md para las credenciales de demostración."
