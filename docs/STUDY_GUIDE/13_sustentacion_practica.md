# Módulo 13 — Guion de Sustentación Práctica (10–15 minutos)

1. **Arquitectura (2 min)**: Muestra `README.md` y explica los 3 contenedores (`sqlserver`, `backend`, `frontend`).
2. **Login como `admin` (2 min)**: Entra a `http://localhost:5173`, inicia sesión con `admin` / `Admin123*` y muestra los 4 menús en el Sidebar y las tarjetas del Dashboard.
3. **Gestión de usuarios y menús (3 min)**: Ve a `Gestión de usuarios`, crea o edita un usuario, luego ve a `Administración de menús` y cambia los menús de `usuario2`.
4. **Login como usuario estándar `diego` (2 min)**: Cierra sesión, entra con `diego` / `Diego123*` y demuestra que solo ve `Dashboard` y `Reportes`.
5. **Prueba de seguridad real (2 min)**: Intenta navegar manualmente a `/users` → muestra `Acceso denegado`. Luego muestra en Swagger (`http://localhost:8000/docs`) o `curl` que `GET /api/users` con el token de `diego` devuelve `HTTP 403`.
6. **Auditoría y SQL Server (2 min)**: Entra como `admin` a `Reportes` para mostrar los `audit_logs` registrados en SQL Server y ejecuta `docker compose ps` en terminal.
