# Base de Datos — Lockton Access Management

## Motor Principal
Microsoft SQL Server Developer 2022 (`lockton_access_management`), ejecutado mediante Docker Compose (`docker-compose.yml`).

## Scripts SQL
- `schema.sql`: Script completo para crear la base de datos, usuario `lockton_app`, tablas (`roles`, `users`, `menus`, `user_menus`, `audit_logs`), llaves foráneas, restricciones `UNIQUE` e índices.
- `seed.sql`: Inserta los roles (`ADMIN`, `USER`) y los 4 menús iniciales.
- `scripts/001_create_database.sql` a `004_seed_users.sql`: Scripts modulares equivalentes.

## Ejecución manual en SQL Server (Docker)
```bash
docker compose exec -T sqlserver /opt/mssql-tools18/bin/sqlcmd -S localhost -U sa -P "LocktonStrongPass123!" -C -v DB_APP_PASSWORD="LocktonAppPass123!" -i /scripts/001_create_database.sql
```
Los usuarios de demostración con hashes `bcrypt` se inicializan automáticamente al arrancar el backend (`backend/app/database/seed.py`).
