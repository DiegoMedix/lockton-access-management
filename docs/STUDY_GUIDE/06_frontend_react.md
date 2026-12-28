# Módulo 6 — Frontend: React y TypeScript

## 1. Estructura de `frontend/src/`
- `api/client.ts`: Instancia `axios.create` con `baseURL` (`VITE_API_URL`) e interceptores:
  - Request: inyecta `Authorization: Bearer <token>` desde `localStorage` (`lockton_token`).
  - Response: si recibe `401`, limpia `lockton_token`.
- `contexts/AuthContext.tsx`: Estado global (`user`, `menus`, `loading`), funciones `login`, `logout`, `refreshMe`, `hasRouteAccess(route)`.
- `routes/ProtectedRoute.tsx`: Verifica `user` (si no → `/login`) y `hasRouteAccess(requiredRoute)` (si no → `/unauthorized`).
- `layouts/MainLayout.tsx`: Sidebar dinámico que renderiza únicamente los `menus` del usuario autenticado usando `DynamicIcon` (`utils/iconMap.tsx`).
- `pages/`: `LoginPage`, `DashboardPage`, `UsersPage` (con paginación y modal crear/editar), `MenusPage` (asignación con checkboxes), `ReportsPage` (auditoría para `ADMIN`), `UnauthorizedPage`.

## 2. Recorrido del usuario
1. Entra a `/` → redirige a `/dashboard` → `ProtectedRoute` detecta que no hay `user` y redirige a `/login`.
2. `LoginPage` llama `login()` → `POST /api/auth/login` → guarda JWT y `menus` en `AuthContext`.
3. Redirige a `/dashboard` → `MainLayout` muestra solo los menús autorizados en el Sidebar.
