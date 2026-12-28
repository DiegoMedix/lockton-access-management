# Módulo 4 — API REST y los 14 Endpoints

## 1. Conceptos base
- **REST**: Estilo arquitectónico basado en recursos (`/users`, `/menus`) y verbos HTTP (`GET` leer, `POST` crear, `PUT` reemplazar, `PATCH` actualizar parcialmente, `DELETE` eliminar).
- **Códigos HTTP usados realmente**: `200`, `201`, `204`, `400`, `401`, `403`, `404`, `409`, `422`, `429`, `500`.
- **Swagger / OpenAPI**: Disponible en `/docs` y `/openapi.json`.

## 2. Los 14 Endpoints Reales
| Método | Ruta | Rol | Función Backend | Códigos |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/login` | Público (Rate Limit) | `AuthService.login` | 200, 401, 403, 422, 429 |
| `GET` | `/api/auth/me` | Autenticado | `AuthService.get_me` | 200, 401, 403, 404 |
| `GET` | `/api/users` | `ADMIN` | `UserService.list_users` | 200, 401, 403, 422 |
| `POST` | `/api/users` | `ADMIN` | `UserService.create_user` | 201, 400, 401, 403, 409, 422 |
| `GET` | `/api/users/{user_id}` | `ADMIN` o propio | `UserService.get_user` | 200, 401, 403, 404 |
| `PUT` | `/api/users/{user_id}` | `ADMIN` | `UserService.update_user` | 200, 400, 401, 403, 404, 409, 422 |
| `PATCH` | `/api/users/{user_id}/status` | `ADMIN` | `UserService.set_status` | 200, 401, 403, 404, 422 |
| `GET` | `/api/users/{user_id}/menus` | `ADMIN` o propio | `MenuService.get_user_menus` | 200, 401, 403, 404 |
| `PUT` | `/api/users/{user_id}/menus` | `ADMIN` | `MenuService.assign_user_menus` | 200, 401, 403, 404, 422 |
| `DELETE` | `/api/users/{user_id}/menus/{menu_id}` | `ADMIN` | `MenuService.remove_user_menu` | 204, 401, 403, 404 |
| `GET` | `/api/menus` | Autenticado | `MenuService.list_menus` | 200, 401, 403 |
| `POST` | `/api/menus` | `ADMIN` | `MenuService.create_menu` | 201, 401, 403, 409, 422 |
| `PUT` | `/api/menus/{menu_id}` | `ADMIN` | `MenuService.update_menu` | 200, 401, 403, 404, 409, 422 |
| `GET` | `/api/audit` | `ADMIN` | `AuditRepository.list_all` | 200, 401, 403, 422 |
