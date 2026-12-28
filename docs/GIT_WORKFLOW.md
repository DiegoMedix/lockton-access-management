# Flujo de Ramas Git

Se utilizó un flujo basado en `main`, `develop` y ramas de funcionalidad/pruebas:
- `main`: versión estable lista para entrega.
- `develop`: rama de integración.
- `feature/database`: scripts SQL Server y `docker-compose.yml`.
- `feature/backend-api`: API FastAPI, modelos SQLAlchemy, migraciones Alembic, JWT y auditoría.
- `feature/frontend`: aplicación React + TypeScript + Tailwind CSS con menús dinámicos.
- `test/quality-assurance`: suite de pruebas automatizadas con Pytest.

Convención de commits: **Conventional Commits** (`feat:`, `test:`, `docs:`, `chore:`, `merge:`).
