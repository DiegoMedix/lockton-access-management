# Base de Datos — Lockton Access Management

## Motor Principal
Microsoft SQL Server Developer 2022 (`lockton_access_management`), ejecutado mediante Docker Compose (`docker-compose.yml`).

## Scripts SQL
1. `001_create_database.sql`: Crea la base de datos y el usuario de aplicación `lockton_app`.
2. `002_create_tables.sql`: Crea las tablas `roles`, `users`, `menus`, `user_menus` y `audit_logs` con llaves primarias, foráneas, restricciones `UNIQUE` e índices.
3. `003_seed_menus.sql`: Inserta los roles (`ADMIN`, `USER`) y los 4 menús iniciales.
4. `004_seed_users.sql`: Documenta la inicialización segura de usuarios con `bcrypt` ejecutada por `backend/app/database/seed.py`.

## Nota sobre arquitectura ARM64 / Entorno Local
En equipos Apple Silicon (`arm64`) o entornos sin Docker/ODBC Driver 18 instalado, la imagen `mcr.microsoft.com/mssql/server:2022-latest` requiere emulación `linux/amd64`. Para desarrollo y pruebas locales reproducibles sin Docker, el backend soporta configurar `DATABASE_URL=sqlite:///./lockton_dev.db` en `.env` manteniendo exactamente el mismo esquema SQLAlchemy 2.x y migraciones Alembic.
