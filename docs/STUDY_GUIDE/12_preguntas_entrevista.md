# Módulo 12 — Banco de 80+ Preguntas de Entrevista Técnica

## Nivel Básico (1–28)
1. **¿Qué problema resuelve Lockton Sekuritas?** Centraliza la gestión de usuarios, roles y menús dinámicos con control de acceso real en backend y frontend.
2. **¿Por qué utilizaste FastAPI?** Por su rendimiento ASGI, tipado con Python, validación automática con Pydantic y generación nativa de Swagger/OpenAPI.
3. **¿Por qué Microsoft SQL Server?** Por ser un motor relacional empresarial robusto con soporte nativo de integridad referencial, transacciones y tipos `BIT`/`NVARCHAR`.
4. **¿Qué es REST?** Un estilo arquitectónico que usa URLs para recursos y verbos HTTP (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`).
5. **¿Diferencia entre `PUT` y `PATCH`?** `PUT` reemplaza un recurso completo (ej. `/api/users/{id}/menus`); `PATCH` modifica un campo específico (ej. `/api/users/{id}/status`).
6. **¿Qué es JSON?** Formato ligero de intercambio de datos clave-valor usado en las peticiones y respuestas de la API.
7. **¿Qué es Swagger/OpenAPI?** Especificación estándar (`/openapi.json`) e interfaz interactiva (`/docs`) para probar y documentar endpoints.
8. **¿Qué hace `uvicorn`?** Es el servidor ASGI que ejecuta la aplicación FastAPI.
9. **¿Qué es un ORM?** Object-Relational Mapping (SQLAlchemy); permite trabajar con tablas SQL como clases Python.
10. **¿Qué es Pydantic?** Librería de validación de datos y serialización mediante esquemas tipados (`BaseModel`).
11. **¿Qué es React?** Librería para construir interfaces de usuario basadas en componentes y estado.
12. **¿Por qué TypeScript?** Añade tipado estático a JavaScript, detectando errores antes de ejecutar en el navegador.
13. **¿Qué hace Vite?** Empaquetador y servidor de desarrollo ultrarrápido para React/TypeScript.
14. **¿Qué es Axios?** Cliente HTTP basado en promesas usado en `api/client.ts` con interceptores para JWT.
15. **¿Qué es React Router?** Librería para manejar navegación SPA (`/login`, `/dashboard`, `/users`, `/menus`, `/reports`).
16. **¿Qué es Tailwind CSS?** Framework CSS utility-first para diseñar la interfaz corporativa rápidamente.
17. **¿Qué es Docker?** Plataforma de contenedores que empaqueta la app y sus dependencias de forma reproducible.
18. **¿Qué es Docker Compose?** Herramienta para definir y orquestar múltiples contenedores (`sqlserver`, `backend`, `frontend`).
19. **¿Qué significa HTTP 200, 201 y 204?** `200` OK, `201` Created (recurso creado), `204` No Content (eliminación exitosa).
20. **¿Qué significa HTTP 400 y 422?** `400` Bad Request (regla de negocio); `422` Unprocessable Entity (error de validación Pydantic).
21. **¿Qué significa HTTP 401 y 403?** `401` No autenticado / credenciales inválidas; `403` Autenticado pero sin permisos.
22. **¿Qué significa HTTP 404 y 409?** `404` Recurso no encontrado; `409` Conflicto (usuario/correo/ruta duplicada).
23. **¿Qué significa HTTP 429?** Too Many Requests (límite de intentos de login excedido).
24. **¿Qué significa HTTP 500?** Error interno del servidor controlado sin exponer trazas.
25. **¿Qué es Git?** Sistema de control de versiones distribuido.
26. **¿Qué es una rama `feature`?** Rama aislada para desarrollar una funcionalidad sin afectar `main` ni `develop`.
27. **¿Qué es `bcrypt`?** Algoritmo de hash adaptativo con salt automático diseñado para contraseñas.
28. **¿Qué es `pyodbc`?** Conector Python DB-API 2.0 para comunicarse con SQL Server vía ODBC.

## Nivel Intermedio (29–56)
29. **¿Cómo funciona JWT?** Es un token firmado (`Header.Payload.Signature`) con `HS256`. El servidor verifica la firma y expiración sin consultar sesiones en memoria.
30. **¿Qué diferencia hay entre autenticación y autorización?** Autenticación verifica *quién eres* (`get_current_user`); autorización verifica *qué puedes hacer* (`require_admin`).
31. **¿Cómo evitas que un usuario `USER` acceda a un endpoint administrativo?** Con `Depends(require_admin)` en FastAPI, que valida `current_user.role.name == "ADMIN"` y responde `403` si no lo es.
32. **¿Por qué no basta ocultar opciones en React?** Porque cualquiera puede llamar a la API con `curl` o Postman; la seguridad real siempre debe estar en el backend.
33. **¿Cómo se relaciona un usuario con sus menús?** Mediante la tabla intermedia `user_menus` (`user_id`, `menu_id`) con restricción `UNIQUE (user_id, menu_id)`.
34. **¿Cómo se evita asignar menús duplicados?** Doble capa: deduplicación en `MenuService.assign_user_menus` y restricción `UNIQUE` en SQL Server.
35. **¿Cómo funciona el menú dinámico en React?** Al hacer login, `AuthContext` guarda `menus`; `MainLayout` renderiza solo esos ítems y `ProtectedRoute` bloquea rutas no autorizadas.
36. **¿Cómo se protegen las contraseñas?** Con `bcrypt.gensalt()` + `bcrypt.hashpw()`; `UserOut` nunca incluye `password_hash`.
37. **¿Qué hace `get_db()`?** Abre una `SessionLocal` por petición y la cierra en el bloque `finally`.
38. **¿Por qué separar Routes, Services y Repositories?** Para mantener responsabilidades claras: HTTP en Routes, reglas de negocio en Services y SQL en Repositories.
39. **¿Cómo se maneja la auditoría?** `AuditRepository.create()` registra `user_id`, `action`, `entity`, `entity_id`, `description` e `ip_address` en `audit_logs`.
40. **¿Qué hace el interceptor de Axios?** Adjunta `Authorization: Bearer <token>` en cada request y limpia el token si recibe `401`.
41. **¿Cómo funciona Alembic?** Gestiona migraciones versionadas del esquema SQLAlchemy (`alembic upgrade head`).
42. **¿Qué hace `seed_initial_data`?** Crea de forma idempotente roles, 4 menús y 3 usuarios de prueba al iniciar el backend.
43. **¿Cómo se valida la política de contraseñas?** Pydantic exige `min_length=8` y `max_length=128` en `UserCreate` y `UserUpdate`.
44. **¿Cómo funciona el rate limiting en login?** `InMemoryRateLimiter` usa una ventana deslizante de 60s por IP, permitiendo máximo 5 intentos y devolviendo `429` + `Retry-After`.
45. **¿Por qué no confiar en `X-Forwarded-For`?** Porque un atacante puede falsificar esa cabecera para evadir el rate limiting si no hay un proxy confiable configurado.
46. **¿Qué hace `docker-compose.yml` con `depends_on`?** Espera a que `sqlserver` pase su `healthcheck` (`service_healthy`) antes de iniciar `backend`.
47. **¿Por qué `python:3.12-slim-bookworm` en el Dockerfile?** Porque el repositorio de `msodbcsql18` es para Debian 12 Bookworm; `python:3.12-slim` apuntaba a Debian Trixie y rompía dependencias.
48. **¿Qué problema hubo con `Menu.is_active.is_(True)`?** Generaba `IS 1` en T-SQL (inválido en SQL Server); se cambió a `Menu.is_active == True` (`= 1`).
49. **¿Cómo se persisten los datos en Docker?** Con el volumen nombrado `sqlserver_data:/var/opt/mssql`.
50. **¿Qué diferencia hay entre `docker compose stop` y `down -v`?** `stop` detiene contenedores conservando datos; `down -v` elimina contenedores y volúmenes.
51. **¿Cómo se configuran las variables de entorno?** Con `pydantic-settings` (`Settings`) leyendo `.env`, y `.env.example` como plantilla segura.
52. **¿Qué hace `CORS_ORIGINS`?** Restringe qué orígenes del navegador pueden consumir la API.
53. **¿Cómo se prueban los endpoints en Pytest?** Con `TestClient(app)` y `app.dependency_overrides[get_db]` apuntando a SQLite en memoria (`StaticPool`).
54. **¿Por qué reiniciar `login_rate_limiter` en `conftest.py`?** Para que los intentos de un test no afecten al siguiente.
55. **¿Qué hace `stop-macos.sh` / `stop-windows.ps1`?** Ejecutan `docker compose stop` para apagar sin perder la base de datos.
56. **¿Cómo se manejan errores inesperados?** `unhandled_exception_handler` captura `Exception` y devuelve `500` genérico sin exponer stack traces.

## Nivel Avanzado (57–82)
57. **¿Qué sucede si SQL Server deja de responder?** `pool_pre_ping=True` detecta conexiones muertas; si la BD está caída, SQLAlchemy lanza excepción y el manejador global retorna `500` seguro.
58. **¿Cómo escalarías el rate limiting a múltiples instancias?** Reemplazando `InMemoryRateLimiter` por Redis (ej. `INCR` + `EXPIRE` o sliding window en Redis).
59. **¿Cómo optimizarías una consulta lenta en `audit_logs`?** Agregando índices compuestos en `(entity, created_at DESC)`, paginación por cursor (keyset) y archivado histórico.
60. **¿Cómo manejarías miles de usuarios concurrentes?** Múltiples workers Uvicorn/Gunicorn, pool de conexiones ajustado (`pool_size`, `max_overflow`), caché Redis para `GET /api/auth/me` y réplicas de lectura.
61. **¿Cómo implementarías procedimientos almacenados si te lo piden?** Creando `CREATE PROCEDURE` en `schema.sql` e invocándolos vía `session.execute(text("EXEC sp_... :param"), {...})`.
62. **¿Qué cambiarías para llevar el sistema a producción?** Secretos en Key Vault/Secrets Manager, HTTPS/TLS obligatorio, Redis para rate limiting, logs estructurados JSON, rotación de `JWT_SECRET_KEY` y refresh tokens.
63. **¿Por qué `HS256` vs `RS256`?** `HS256` usa clave simétrica (ideal para un solo backend); `RS256` usa clave pública/privada (ideal si múltiples microservicios validan tokens).
64. **¿Cómo previenes SQL Injection?** Todas las consultas usan SQLAlchemy ORM (`select()`, `where()`) con parámetros enlazados (`?`), nunca concatenación de strings.
65. **¿Cómo evitas escalamiento de privilegios?** `role_name` solo puede ser modificado por `ADMIN` en `PUT /api/users/{id}`; un `USER` recibe `403`.
66. **¿Qué pasa si un `ADMIN` desactiva a un usuario con JWT vigente?** `get_current_user` consulta `user.is_active` en cada petición y lo bloquea inmediatamente con `403`.
67. **¿Por qué `StaticPool` en `conftest.py`?** Para que SQLite `:memory:` comparta la misma conexión en memoria entre `seed_initial_data` y `TestClient`.
68. **¿Qué riesgo tiene `localStorage` para el JWT?** Es vulnerable a XSS; en producción con mayor criticidad se puede migrar a cookies `HttpOnly`, `Secure`, `SameSite=Strict`.
69. **¿Cómo funciona `joinedload(User.role)`?** Realiza un `LEFT OUTER JOIN` en la misma consulta para evitar el problema N+1 al serializar `UserOut`.
70. **¿Qué pasa si `alembic upgrade head` corre dos veces?** Es idempotente; Alembic registra la revisión en `alembic_version` y no reaplica cambios.
71. **¿Cómo funciona la emulación en Apple Silicon?** Docker Desktop usa Rosetta 2 para ejecutar `linux/amd64` (`sqlserver`), mientras `backend` (`arm64`) corre nativo.
72. **¿Cómo explicarías el uso de IA en el desarrollo?** Como acelerador bajo supervisión: la IA asistió en código y docs, pero toda la arquitectura, depuración real y pruebas fueron validadas por mí.
73. **¿Qué harías si `msodbcsql18` falla en otro Linux?** Verificar la versión exacta de Debian/Ubuntu (`cat /etc/os-release`) y alinear el repo de `packages.microsoft.com`.
74. **¿Por qué `ON DELETE CASCADE` en `user_menus`?** Para limpiar automáticamente asignaciones huérfanas si se elimina un usuario o menú.
75. **¿Por qué `audit_logs` no tiene `ON DELETE CASCADE`?** Para preservar la trazabilidad histórica incluso si se desactiva o modifica una cuenta.
76. **¿Cómo manejas la paginación en `UsersPage`?** Con `skip`/`limit` en backend y paginación en cliente en `UsersPage.tsx` (5 por página).
77. **¿Qué es `EmailStr` en Pydantic?** Validador que verifica sintaxis RFC de correo electrónico usando `email-validator`.
78. **¿Por qué `test_api.py` usa `@lockton.com` en lugar de `@lockton.local`?** Porque `email-validator` rechaza `.local` como dominio especial no entregable en validaciones estrictas.
79. **¿Cómo verificas que `seed.py` sea idempotente?** Consulta si ya existe el rol, menú o usuario antes de insertarlo.
80. **¿Qué es `Retry-After`?** Cabecera HTTP estándar que indica al cliente cuántos segundos esperar antes de reintentar tras un `429`.
81. **¿Cómo se protegen las rutas en React?** `ProtectedRoute` envuelve cada ruta privada, validando `user` y `hasRouteAccess(requiredRoute)`.
82. **¿Cuál es la mayor fortaleza de este proyecto?** Seguridad real en servidor, integración comprobada con SQL Server 2022 en Docker, pruebas automatizadas y entrega reproducible en Windows y macOS.
