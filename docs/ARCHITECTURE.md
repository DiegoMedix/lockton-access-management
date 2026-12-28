# Arquitectura del Sistema

El proyecto implementa una arquitectura en capas con separación clara de responsabilidades entre presentación (Frontend), lógica de negocio y seguridad (Backend) y persistencia (Base de datos).

```mermaid
flowchart LR
    UI["Frontend React + TypeScript"] -->|HTTP / JWT| API["FastAPI Routers"]
    API --> DEPS["Dependencies (Auth & RBAC)"]
    API --> SVC["Services (Lógica de Negocio)"]
    SVC --> REPO["Repositories (SQLAlchemy 2.x)"]
    REPO --> DB[("SQL Server / SQLite")]
```

## Capas del Backend
- **Routes (`app/api/routes/`)**: Exposición de endpoints REST y validación de contratos HTTP.
- **Dependencies (`app/api/dependencies.py`)**: Extracción y verificación de JWT (`get_current_user`) y control de rol (`require_admin`).
- **Services (`app/services/`)**: Reglas de negocio, validaciones de unicidad y registro de auditoría.
- **Repositories (`app/repositories/`)**: Consultas parametrizadas mediante SQLAlchemy 2.x.
- **Models & Schemas (`app/models/`, `app/schemas/`)**: Entidades ORM y contratos Pydantic.
