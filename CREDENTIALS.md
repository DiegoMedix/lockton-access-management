# Credenciales de Demostración — Lockton Sekuritas

> **Nota:** Estas credenciales son exclusivamente para demostración y evaluación técnica. No corresponden a secretos ni cuentas reales de producción.

| Usuario | Correo electrónico | Contraseña | Rol | Estado | Menús asignados inicialmente |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `admin` | `admin@lockton.local` | `Admin123*` | `ADMIN` | Activo | Dashboard, Gestión de usuarios, Administración de menús, Reportes |
| `diego` | `diego@lockton.local` | `Diego123*` | `USER` | Activo | Dashboard, Reportes |
| `usuario2` | `usuario2@lockton.local` | `Usuario123*` | `USER` | Activo | Dashboard |

Las contraseñas se almacenan en la base de datos únicamente como hashes `bcrypt` con salt automático generados por `backend/app/database/seed.py`.
