# Guía de Sustentación Técnica

## 1. Arquitectura General
La solución separa Frontend (React + TypeScript), Backend (FastAPI) y Base de Datos (SQL Server / SQLite). El frontend consume la API REST mediante Axios enviando el token JWT en la cabecera `Authorization: Bearer <token>`.

## 2. Autenticación vs Autorización
- **Autenticación**: Verifica quién es el usuario (`POST /api/auth/login`), validando su contraseña con `bcrypt` y emitiendo un JWT firmado con `HS256`.
- **Autorización**: Verifica qué puede hacer (`require_admin` en backend y `ProtectedRoute` en frontend). Aunque un usuario manipule la URL en el navegador o llame directamente a `/api/users` o `/api/audit`, el backend responde `HTTP 403`.

## 3. Menú Dinámico
Al iniciar sesión, el backend consulta `user_menus` filtrando los menús activos asignados al usuario. El frontend renderiza el Sidebar únicamente con esos menús y protege cada ruta con `ProtectedRoute`.

## 4. Preguntas frecuentes de sustentación
- **¿Por qué no basta ocultar botones en React?** Porque cualquier usuario puede hacer peticiones HTTP directas con `curl` o Postman; la seguridad real siempre debe validarse en el servidor.
- **¿Cómo se evita asignar dos veces el mismo menú?** Con `UNIQUE (user_id, menu_id)` en la base de datos y deduplicación en `MenuService.assign_user_menus`.
- **¿Cómo se protegen las contraseñas?** Con `bcrypt.hashpw` y salt aleatorio; nunca se almacenan ni retornan en texto plano.
