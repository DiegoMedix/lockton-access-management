-- 004_seed_users.sql
-- Nota de seguridad: Los usuarios iniciales y sus hashes bcrypt se generan de forma segura
-- mediante el script de inicialización del backend (app/database/seed.py) al arrancar la aplicación.
-- Nunca se insertan contraseñas en texto plano en este archivo.
--
-- Usuarios de demostración creados por app/database/seed.py:
--   1. admin    (admin@lockton.local)    - Rol ADMIN - Todos los menús
--   2. diego    (diego@lockton.local)    - Rol USER  - Dashboard, Reportes
--   3. usuario2 (usuario2@lockton.local) - Rol USER  - Dashboard

USE [lockton_access_management];
GO

SELECT 'Seed de usuarios administrado por app/database/seed.py con hashes bcrypt.' AS info;
GO
