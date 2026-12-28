#!/usr/bin/env bash
set -euo pipefail
echo "Iniciando servicios de Lockton Sekuritas..."
docker compose up -d
docker compose ps
