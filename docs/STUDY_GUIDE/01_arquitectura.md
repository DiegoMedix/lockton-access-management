# Módulo 1 — Visión General y Arquitectura

## 1. Problema que resuelve y objetivo funcional
En aplicaciones empresariales, distintos perfiles de usuario deben ver y operar únicamente las funcionalidades autorizadas. **Lockton Sekuritas** centraliza la administración de usuarios, roles (`ADMIN`, `USER`), catálogo de menús, asignación granular usuario-menú y trazabilidad mediante auditoría.

## 2. Arquitectura General
El sistema sigue una **arquitectura cliente-servidor en 3 capas** contenerizada con Docker Compose:
- **Frontend**: React 18 + TypeScript + Vite + Tailwind CSS (puerto `5173`, servido por Nginx en Docker).
- **Backend**: FastAPI + Pydantic v2 + SQLAlchemy 2.x + PyODBC (puerto `8000`, Uvicorn).
- **Base de datos**: Microsoft SQL Server 2022 Developer (puerto `1433`, volumen persistente `sqlserver_data`).

```mermaid
flowchart LR
    U["Usuario / Navegador"] -->|HTTP :5173| FE["Frontend React + TypeScript"]
    FE -->|Axios + Bearer JWT :8000| API["FastAPI Routers"]
    API --> DEPS["Dependencies: get_current_user / require_admin"]
    API --> RL["Rate Limiter: 5 req/min"]
    API --> SVC["Services: Auth, User, Menu"]
    SVC --> REPO["Repositories: SQLAlchemy 2.x"]
    REPO -->|PyODBC + ODBC Driver 18| DB[("Microsoft SQL Server 2022")]
```

## 3. Flujo de Autenticación
```mermaid
sequenceDiagram
    participant U as Usuario
    participant FE as React (LoginPage)
    participant API as FastAPI (/api/auth/login)
    participant DB as SQL Server

    U->>FE: Ingresa usuario/correo y contraseña
    FE->>API: POST /api/auth/login
    API->>API: enforce_login_rate_limit (max 5/min por IP)
    API->>DB: SELECT user + role WHERE username/email = ?
    API->>API: verify_password (bcrypt) + verifica is_active
    API->>DB: SELECT menus JOIN user_menus WHERE is_active = 1
    API->>DB: INSERT INTO audit_logs (LOGIN)
    API-->>FE: 200 OK { access_token (JWT), user, menus }
    FE->>FE: Guarda token en localStorage y redirige a /dashboard
```

## 4. Tecnologías y responsabilidades
| Tecnología | Responsabilidad real en el proyecto |
| :--- | :--- |
| **FastAPI** | Framework web ASGI, enrutamiento, inyección de dependencias y generación automática de OpenAPI/Swagger. |
| **Pydantic v2** | Validación estricta de entrada (`UserCreate`, `LoginRequest`, etc.) y serialización segura de salida (`UserOut`). |
| **SQLAlchemy 2.x** | ORM y consultas parametrizadas (`select`, `delete`, `joinedload`) evitando SQL Injection. |
| **PyODBC + ODBC 18** | Driver de conexión nativa desde Linux/Python hacia Microsoft SQL Server 2022. |
| **bcrypt + python-jose** | Hash seguro de contraseñas con salt automático y firma/validación de tokens JWT (`HS256`). |
| **React + TypeScript + Axios** | SPA administrativa con tipado estático, interceptores HTTP para JWT y rutas protegidas dinámicas. |
