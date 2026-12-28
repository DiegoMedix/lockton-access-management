# Módulo 5 — Autenticación y Seguridad

## 1. JWT (`HS256`) y `bcrypt`
- **bcrypt (`core/security.py`)**: `bcrypt.gensalt()` genera un salt único por contraseña; `bcrypt.hashpw` y `bcrypt.checkpw` protegen contra tablas arcoíris.
- **JWT (`python-jose`)**: Token firmado con `JWT_SECRET_KEY` y algoritmo `HS256`, con payload `{"sub": str(user.id), "role": user.role.name, "exp": ...}`.

## 2. Autenticación vs Autorización (RBAC)
- **Autenticación (`get_current_user` en `api/dependencies.py`)**: Valida el token Bearer, extrae `sub`, consulta el usuario en BD y verifica `user.is_active`. Si falla → `401` o `403`.
- **Autorización (`require_admin`)**: Verifica `current_user.role.name == "ADMIN"`. Si es `USER` → `403 Forbidden`.

## 3. Protección contra Fuerza Bruta (`core/rate_limiter.py`)
- `InMemoryRateLimiter` usa una ventana deslizante (`deque` + `threading.Lock`) por IP directa (`request.client.host`).
- Máximo `5` intentos cada `60` segundos (`LOGIN_RATE_LIMIT_ATTEMPTS`, `LOGIN_RATE_LIMIT_WINDOW_SECONDS`).
- Al superar el límite: `HTTP 429` con cabecera `Retry-After`. No bloquea cuentas permanentemente ni revela si el usuario existe.
- **Limitación conocida**: En memoria aplica por instancia; en producción con múltiples réplicas se debe usar Redis.
