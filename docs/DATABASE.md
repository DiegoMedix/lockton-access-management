# Diseño de Base de Datos

Motor principal: **Microsoft SQL Server Developer 2022** (`lockton_access_management`).

## Diagrama Entidad-Relación

```mermaid
erDiagram
    ROLES ||--o{ USERS : "tiene"
    USERS ||--o{ USER_MENUS : "posee"
    MENUS ||--o{ USER_MENUS : "asignado_a"
    USERS ||--o{ AUDIT_LOGS : "genera"

    ROLES {
        int id PK
        string name UK
        string description
    }
    USERS {
        int id PK
        string full_name
        string username UK
        string email UK
        string password_hash
        int role_id FK
        boolean is_active
    }
    MENUS {
        int id PK
        string name
        string route UK
        string icon
        boolean is_active
    }
    USER_MENUS {
        int id PK
        int user_id FK
        int menu_id FK
        int assigned_by FK
    }
    AUDIT_LOGS {
        int id PK
        int user_id FK
        string action
        string entity
        int entity_id
        string description
    }
```

## Decisiones de diseño
- Se utiliza una tabla `roles` (`ADMIN`, `USER`) referenciada desde `users.role_id` para garantizar integridad referencial.
- `user_menus` incluye `UNIQUE (user_id, menu_id)` para impedir asignaciones duplicadas a nivel de motor.
- Scripts SQL versionados en `database/scripts/` y migraciones en `backend/migrations/`.
