# Módulo 7 — Funcionalidades del Sistema Paso a Paso

| Funcionalidad | Frontend | Endpoint | Backend (Service/Repo) | Tablas BD |
| :--- | :--- | :--- | :--- | :--- |
| **Inicio de sesión** | `LoginPage` → `AuthContext.login` | `POST /api/auth/login` | `AuthService.login` → `UserRepository`, `MenuRepository` | `users`, `roles`, `user_menus`, `menus`, `audit_logs` |
| **Usuario actual** | `AuthContext.refreshMe` | `GET /api/auth/me` | `AuthService.get_me` | `users`, `user_menus`, `menus` |
| **Listar usuarios** | `UsersPage.loadUsers` | `GET /api/users` | `UserService.list_users` | `users`, `roles` |
| **Crear / editar usuario** | `UsersPage` (Modal) | `POST / PUT /api/users` | `UserService.create_user` / `update_user` | `users`, `roles`, `audit_logs` |
| **Activar / desactivar** | `UsersPage.toggleStatus` | `PATCH /api/users/{id}/status` | `UserService.set_status` | `users`, `audit_logs` |
| **Catálogo de menús** | `MenusPage` / `DashboardPage` | `GET /api/menus` | `MenuService.list_menus` | `menus` |
| **Asignar menús** | `MenusPage.handleSave` | `PUT /api/users/{id}/menus` | `MenuService.assign_user_menus` | `user_menus`, `audit_logs` |
| **Retirar menú** | API / Swagger | `DELETE /api/users/{id}/menus/{menu_id}` | `MenuService.remove_user_menu` | `user_menus`, `audit_logs` |
| **Sidebar dinámico** | `MainLayout.tsx` | Datos de `login` / `me` | `MenuRepository.list_by_user_id` | `user_menus`, `menus` |
| **Auditoría** | `ReportsPage` (`ADMIN`) | `GET /api/audit` | `AuditRepository.list_all` | `audit_logs` |
