# Repaso Rápido Pre-Entrevista — Lockton Sekuritas

## 1. Resumen en 30 segundos
- **Qué es**: Sistema Full Stack de control de acceso basado en roles (`ADMIN`, `USER`) y menús dinámicos por usuario.
- **Stack**: React 18 + TypeScript + Vite + Tailwind CSS | Python 3.12 + FastAPI + SQLAlchemy 2.x + PyODBC | Microsoft SQL Server 2022 | Docker Compose.
- **Seguridad**: `bcrypt` con salt automático, JWT `HS256` con expiración, `require_admin` en backend, política de contraseñas (`>= 8` caracteres) y rate limiting (`5` intentos/minuto → `HTTP 429` + `Retry-After`).

## 2. Números clave que debes recordar
- **14 endpoints REST** documentados en `/docs` (Swagger) y `/openapi.json`.
- **5 tablas** en SQL Server (`roles`, `users`, `menus`, `user_menus`, `audit_logs`).
- **4 menús iniciales**: Dashboard (`/dashboard`), Gestión de usuarios (`/users`), Administración de menús (`/menus`), Reportes (`/reports`).
- **3 usuarios iniciales**: `admin` (`ADMIN`, 4 menús), `diego` (`USER`, 2 menús), `usuario2` (`USER`, 1 menú).
- **10/10 pruebas Pytest** aprobadas + pruebas en vivo contra SQL Server real.

## 3. Reglas de oro para la sustentación
1. **Nunca decir** que ocultar un botón en React es seguridad: la seguridad real está en `get_current_user` y `require_admin` en `backend/app/api/dependencies.py`.
2. **Explicar el bug real que resolviste en SQL Server**: `Menu.is_active.is_(True)` generaba `IS 1` en T-SQL (`Incorrect syntax near '1'`), y se corrigió a `Menu.is_active == True` (`= 1`).
3. **Explicar el bug real de Docker**: `python:3.12-slim` apuntaba a Debian Trixie (13) mientras el repo de Microsoft era Debian 12 Bookworm; se fijó `python:3.12-slim-bookworm` y `arch=amd64,arm64`.
4. **Ser transparente con la IA**: Se usó Antigravity como asistente; tú diseñaste, validaste, depuraste y verificaste cada componente.
