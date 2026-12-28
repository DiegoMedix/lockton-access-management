#!/usr/bin/env bash
set -euo pipefail
echo "Deteniendo servicios de Lockton Sekuritas (conservando datos)..."
docker compose stop
docker compose ps
