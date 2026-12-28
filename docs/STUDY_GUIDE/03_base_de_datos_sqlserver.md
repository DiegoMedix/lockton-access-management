# Módulo 3 — Base de Datos: Microsoft SQL Server

## 1. Modelo Entidad-Relación (Real)
```mermaid
erDiagram
    ROLES ||--o{ USERS : "role_id"
    USERS ||--o{ USER_MENUS : "user_id"
    MENUS ||--o{ USER_MENUS : "menu_id"
    USERS ||--o{ AUDIT_LOGS : "user_id"

    ROLES {
        int id PK
        nvarchar name UK
        nvarchar description
        datetime2 created_at
    }
    USERS {
        int id PK
        nvarchar full_name
        nvarchar username UK
        nvarchar email UK
        nvarchar password_hash
        int role_id FK
        bit is_active
        datetime2 created_at
        datetime2 updated_at
    }
    MENUS {
        int id PK
        nvarchar name
        nvarchar description
        nvarchar route UK
        nvarchar icon
        bit is_active
        datetime2 created_at
    }
    USER_MENUS {
        int id PK
        int user_id FK
        int menu_id FK
        datetime2 assigned_at
        int assigned_by FK
    }
    AUDIT_LOGS {
        int id PK
        int user_id FK
        nvarchar action
        nvarchar entity
        int entity_id
        nvarchar description
        nvarchar ip_address
        datetime2 created_at
    }
```

## 2. Detalles técnicos clave
- **Restricción `UNIQUE`**: `UQ_user_menus_user_menu (user_id, menu_id)` impide duplicados a nivel de base de datos.
- **Índices**: `IX_users_username`, `IX_users_email`, `IX_users_is_active`, `IX_menus_route`, `IX_user_menus_user_id`, `IX_audit_logs_created_at`, `IX_audit_logs_entity`.
- **Migraciones Alembic**: `backend/migrations/versions/53dbf9a8fa17_initial_schema.py`.
- **Scripts SQL**: `database/schema.sql`, `database/seed.sql`, y `database/scripts/001`–`004`.
- **Caso real resuelto**: En SQL Server, `Menu.is_active.is_(True)` generaba `IS 1` (inválido en T-SQL). Se corrigió a `Menu.is_active == True` (`= 1`) en `backend/app/repositories/menu_repository.py`.

## 3. Lo que SÍ se usa vs lo que debes estudiar para entrevista
- **Usado en el proyecto**: `INNER JOIN` (`UserMenu` ↔ `Menu`), `WHERE`, `ORDER BY`, `INSERT`, `DELETE`, `UNIQUE`, `FOREIGN KEY`, transacciones SQLAlchemy (`commit()`), índices.
- **Para estudiar (no implementado en el proyecto)**: `GROUP BY`, `LEFT JOIN`, procedimientos almacenados (`CREATE PROCEDURE`), vistas, funciones escalares y particionamiento.
