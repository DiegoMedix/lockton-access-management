# Módulo 8 — Docker y Despliegue Multiplataforma

## 1. Contenedores en `docker-compose.yml`
1. `sqlserver` (`mcr.microsoft.com/mssql/server:2022-latest`, `platform: linux/amd64`): Puerto `1433`, volumen `sqlserver_data`, healthcheck con `sqlcmd`.
2. `backend` (`./backend/Dockerfile`, `python:3.12-slim-bookworm`): Instala `unixodbc`, `msodbcsql18` (soporte `amd64,arm64`), dependencias Python y arranca `uvicorn` en puerto `8000`. Depende de `sqlserver` (`service_healthy`).
3. `frontend` (`./frontend/Dockerfile`, multi-stage `node:20-alpine` → `nginx:alpine`): Compila Vite y sirve estáticos en puerto `5173:80`.

## 2. Instaladores y Scripts
- **Windows**: `install-windows.ps1`, `start-windows.ps1`, `stop-windows.ps1`.
- **macOS**: `install-macos.sh`, `start-macos.sh`, `stop-macos.sh`.
- En Apple Silicon (`arm64`), Docker Desktop requiere **Rosetta for x86_64/amd64 emulation** para SQL Server 2022.
- `stop-*` usa `docker compose stop` (no `down -v`), preservando el volumen `sqlserver_data`.
