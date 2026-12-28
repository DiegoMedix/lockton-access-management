# Lockton Sekuritas — Sistema de Control de Acceso y Menús Dinámicos

Solución Full Stack para la administración de usuarios, roles, menús dinámicos por usuario y auditoría de acciones administrativas.

## Objetivo
Permitir el registro y administración de usuarios, autenticación segura con JWT, asignación granular de menús y control de acceso real tanto en frontend (rutas y menús dinámicos) como en backend (dependencias de autorización y validación de roles).

## Tecnologías
- **Backend**: Python 3.12+ (compatible 3.9+), FastAPI, Pydantic v2, SQLAlchemy 2.x, Alembic, PyODBC, bcrypt, python-jose (JWT), Pytest.
- **Base de datos**: Microsoft SQL Server Developer 2022 (`lockton_access_management`) vía Docker Compose, con soporte reproducible en SQLite para entornos locales sin Docker/ARM64.
- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS, React Router, Axios, Lucide React.

## Requisitos previos
- Python 3.9+ (recomendado 3.12)
- Node.js 20+ y npm
- Docker y Docker Compose (para ejecutar SQL Server en contenedor)

## Instalación rápida (Recomendada — Sin instalar Python ni Node.js)

### Instalación rápida en Windows
**Requisitos previos:** Windows 10/11 y **Docker Desktop** en ejecución.

1. Abre **PowerShell** en la carpeta raíz del proyecto.
2. Si PowerShell bloquea la ejecución de scripts, habilita la política para la sesión actual:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```
3. Ejecuta el instalador:
   ```powershell
   .\install-windows.ps1
   ```
4. Para iniciar o detener los servicios posteriormente (conservando los datos):
   ```powershell
   .\start-windows.ps1
   .\stop-windows.ps1
   ```

### Instalación rápida en macOS
**Requisitos previos:** macOS (Intel o Apple Silicon) y **Docker Desktop for Mac** en ejecución.
> En equipos **Apple Silicon (M1/M2/M3/M4)**, habilita **Use Rosetta for x86_64/amd64 emulation** en *Docker Desktop → Settings → General* para ejecutar SQL Server 2022 (`linux/amd64`).

1. Abre **Terminal** en la carpeta raíz del proyecto.
2. Ejecuta el instalador:
   ```bash
   ./install-macos.sh
   ```
3. Para iniciar o detener los servicios posteriormente (conservando los datos):
   ```bash
   ./start-macos.sh
   ./stop-macos.sh
   ```

### Acceso al sistema
- **Frontend**: http://localhost:5173
- **Backend**: http://localhost:8000
- **Swagger / OpenAPI**: http://localhost:8000/docs

Consulta [CREDENTIALS.md](CREDENTIALS.md) para ver las credenciales de demostración.

## Instalación manual (Opcional)

### 1. Backend
```bash
cd backend
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # En macOS sin unixodbc, omitir pyodbc si usa SQLite local
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```
Documentación interactiva Swagger disponible en: `http://localhost:8000/docs`

### 2. Frontend
```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```
Aplicación web disponible en: `http://localhost:5173`

### 3. Ejecución con Docker Compose (SQL Server + Backend + Frontend)
```bash
docker compose up --build -d
```
> **Nota sobre arquitectura ARM64 (Apple Silicon)**: La imagen `mcr.microsoft.com/mssql/server:2022-latest` está compilada para `linux/amd64` y requiere emulación Rosetta/QEMU en Docker Desktop. Si no se dispone de Docker, el archivo `backend/.env.example` incluye `DATABASE_URL=sqlite:///./lockton_dev.db` como alternativa reproducible inmediata.

## Credenciales de demostración
| Usuario | Correo | Contraseña | Rol | Menús iniciales |
| :--- | :--- | :--- | :--- | :--- |
| `admin` | `admin@lockton.local` | `Admin123*` | `ADMIN` | Todos (Dashboard, Usuarios, Menús, Reportes) |
| `diego` | `diego@lockton.local` | `Diego123*` | `USER` | Dashboard, Reportes |
| `usuario2` | `usuario2@lockton.local` | `Usuario123*` | `USER` | Dashboard |

## Pruebas automatizadas
```bash
cd backend
source .venv/bin/activate
pytest -v
```

## Documentación adicional
- [Arquitectura](docs/ARCHITECTURE.md)
- [Base de datos](docs/DATABASE.md)
- [API REST](docs/API.md)
- [Seguridad](docs/SECURITY.md)
- [Pruebas](docs/TESTING.md)
- [Flujo Git](docs/GIT_WORKFLOW.md)
- [Uso de IA](docs/AI_USAGE.md)
- [Guía de sustentación](docs/DEFENSE_GUIDE.md)
