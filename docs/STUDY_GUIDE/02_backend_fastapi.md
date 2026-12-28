# Módulo 2 — Backend: Python y FastAPI

## 1. Estructura real de `backend/app/`
- `main.py`: Inicializa `FastAPI`, `CORSMiddleware`, manejadores de excepciones y `lifespan` (crea tablas y ejecuta `seed_initial_data`).
- `core/config.py`: Clase `Settings(BaseSettings)` que carga `.env` (`DATABASE_URL`, `JWT_SECRET_KEY`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `LOGIN_RATE_LIMIT_ATTEMPTS`, `LOGIN_RATE_LIMIT_WINDOW_SECONDS`).
- `core/security.py`: `hash_password`, `verify_password` (`bcrypt`), `create_access_token`, `decode_access_token` (`HS256`).
- `core/rate_limiter.py`: `InMemoryRateLimiter` y dependencia `enforce_login_rate_limit`.
- `core/exceptions.py`: `AppException` y manejadores globales para `RequestValidationError` (`422`) y `Exception` (`500`).
- `database/connection.py`: `engine`, `SessionLocal` y generador `get_db()`.
- `models/`: Entidades ORM (`Role`, `User`, `Menu`, `UserMenu`, `AuditLog`).
- `schemas/`: Contratos Pydantic (`LoginRequest`, `UserCreate`, `UserUpdate`, `UserOut`, `MenuCreate`, `AuditLogOut`, etc.).
- `repositories/`: Acceso a datos (`UserRepository`, `MenuRepository`, `AuditRepository`).
- `services/`: Lógica de negocio y auditoría (`AuthService`, `UserService`, `MenuService`).
- `api/dependencies.py`: `get_current_user` y `require_admin`.
- `api/routes/`: Routers (`auth.py`, `users.py`, `menus.py`, `audit.py`).

## 2. Ejemplo de ejecución paso a paso (`POST /api/users`)
1. `users.py` recibe `UserCreate` (Pydantic valida longitud de `password >= 8`, formato de `email`, `role_name` en `ADMIN|USER`).
2. `Depends(require_admin)` ejecuta `get_current_user` (valida JWT y que `is_active == True`) y luego verifica `current_user.role.name == "ADMIN"`.
3. `UserService.create_user()` verifica unicidad de `username` y `email` (si existe → `HTTP 409`), hashea la contraseña con `hash_password()` (`bcrypt`), guarda en `UserRepository.create()` y registra `CREATE_USER` en `AuditRepository.create()`.
4. Retorna `UserOut` (`HTTP 201`), excluyendo `password_hash`.
