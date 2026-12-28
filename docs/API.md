# Documentación de la API REST

Documentación interactiva Swagger/OpenAPI disponible en `/docs` y ReDoc en `/redoc`.

## Endpoints principales
- `POST /api/auth/login` — Autenticación por usuario o correo y contraseña. Retorna JWT, datos del usuario y menús autorizados.
- `GET /api/auth/me` — Retorna el usuario autenticado y sus menús actuales.
- `GET /api/users` — Listar usuarios (Solo `ADMIN`).
- `POST /api/users` — Crear usuario (Solo `ADMIN`).
- `GET /api/users/{id}` — Consultar usuario (propio usuario o `ADMIN`).
- `PUT /api/users/{id}` — Actualizar usuario (Solo `ADMIN`).
- `PATCH /api/users/{id}/status` — Activar/desactivar usuario (Solo `ADMIN`).
- `GET /api/menus` — Consultar catálogo de menús (Usuario autenticado).
- `POST /api/menus` — Crear menú (Solo `ADMIN`).
- `PUT /api/menus/{id}` — Actualizar menú (Solo `ADMIN`).
- `GET /api/users/{id}/menus` — Consultar menús asignados a un usuario.
- `PUT /api/users/{id}/menus` — Asignar o actualizar el conjunto de menús de un usuario (Solo `ADMIN`).
- `DELETE /api/users/{id}/menus/{menu_id}` — Retirar un menú específico (Solo `ADMIN`).
- `GET /api/audit` — Consultar registros de auditoría (Solo `ADMIN`).
