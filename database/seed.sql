-- seed.sql
-- Datos iniciales de roles y catálogo de menús para Microsoft SQL Server 2022.
-- Los usuarios de demostración y sus hashes bcrypt se inicializan de forma segura
-- mediante backend/app/database/seed.py al arrancar la aplicación.

USE [lockton_access_management];
GO

IF NOT EXISTS (SELECT 1 FROM dbo.roles WHERE name = N'ADMIN')
    INSERT INTO dbo.roles (name, description) VALUES (N'ADMIN', N'Administrador del sistema con acceso total');

IF NOT EXISTS (SELECT 1 FROM dbo.roles WHERE name = N'USER')
    INSERT INTO dbo.roles (name, description) VALUES (N'USER', N'Usuario estándar con acceso limitado a menús asignados');
GO

IF NOT EXISTS (SELECT 1 FROM dbo.menus WHERE route = N'/dashboard')
    INSERT INTO dbo.menus (name, description, route, icon, is_active)
    VALUES (N'Dashboard', N'Panel principal con indicadores del sistema', N'/dashboard', N'LayoutDashboard', 1);

IF NOT EXISTS (SELECT 1 FROM dbo.menus WHERE route = N'/users')
    INSERT INTO dbo.menus (name, description, route, icon, is_active)
    VALUES (N'Gestión de usuarios', N'Administración de cuentas, estados y roles', N'/users', N'Users', 1);

IF NOT EXISTS (SELECT 1 FROM dbo.menus WHERE route = N'/menus')
    INSERT INTO dbo.menus (name, description, route, icon, is_active)
    VALUES (N'Administración de menús', N'Catálogo de menús y asignación de permisos', N'/menus', N'ShieldCheck', 1);

IF NOT EXISTS (SELECT 1 FROM dbo.menus WHERE route = N'/reports')
    INSERT INTO dbo.menus (name, description, route, icon, is_active)
    VALUES (N'Reportes', N'Consulta de reportes y registros de auditoría', N'/reports', N'FileBarChart', 1);
GO
