-- 001_create_database.sql
-- Crea la base de datos lockton_access_management y el usuario de aplicación independiente.
-- Ejecutar conectado como 'sa' en master.

IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = N'lockton_access_management')
BEGIN
    CREATE DATABASE [lockton_access_management];
END
GO

USE [lockton_access_management];
GO

-- Crear login y usuario de aplicación independiente (ajustar contraseña mediante variable/sustitución)
IF NOT EXISTS (SELECT name FROM sys.server_principals WHERE name = N'lockton_app')
BEGIN
    CREATE LOGIN [lockton_app] WITH PASSWORD = N'$(DB_APP_PASSWORD)', CHECK_POLICY = ON;
END
GO

IF NOT EXISTS (SELECT name FROM sys.database_principals WHERE name = N'lockton_app')
BEGIN
    CREATE USER [lockton_app] FOR LOGIN [lockton_app];
    ALTER ROLE [db_owner] ADD MEMBER [lockton_app];
END
GO
