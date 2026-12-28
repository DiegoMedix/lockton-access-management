# Pruebas y Calidad

Las pruebas automatizadas están implementadas con `pytest` y `FastAPI TestClient` sobre una base de datos SQLite en memoria aislada (`StaticPool`), sin afectar datos de desarrollo ni producción.

## Ejecución
```bash
cd backend
source .venv/bin/activate
pytest -v
```

## Cobertura de pruebas (`backend/tests/test_api.py`)
1. Inicio de sesión exitoso con usuario y con correo electrónico.
2. Rechazo de contraseña incorrecta (`HTTP 401`).
3. Rechazo de peticiones sin autenticación (`HTTP 401`).
4. Bloqueo de usuario estándar en endpoints administrativos (`HTTP 403`).
5. Creación de usuarios y rechazo de duplicados por usuario o correo (`HTTP 409`).
6. Rechazo de inicio de sesión para usuarios inactivos (`HTTP 403`).
7. Asignación de menús sin duplicados y retiro de menús (`HTTP 200`, `HTTP 204`).
8. Validación de datos inválidos (`HTTP 422`).
9. Política de contraseñas (mínimo 8 caracteres en creación/actualización y almacenamiento `bcrypt`).
10. Limitación de intentos de login (`HTTP 429` con `Retry-After` y recuperación tras vencer la ventana).
