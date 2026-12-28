-- schema.sql
-- Script completo para crear la base de datos, usuario de aplicación, tablas,
-- relaciones, restricciones UNIQUE e índices en Microsoft SQL Server 2022.

IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = N'lockton_access_management')
BEGIN
    CREATE DATABASE [lockton_access_management];
END
GO

USE [lockton_access_management];
GO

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

IF OBJECT_ID(N'dbo.roles', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.roles (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(50) NOT NULL UNIQUE,
        description NVARCHAR(255) NULL,
        created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
    );
END
GO

IF OBJECT_ID(N'dbo.users', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.users (
        id INT IDENTITY(1,1) PRIMARY KEY,
        full_name NVARCHAR(150) NOT NULL,
        username NVARCHAR(80) NOT NULL UNIQUE,
        email NVARCHAR(150) NOT NULL UNIQUE,
        password_hash NVARCHAR(255) NOT NULL,
        role_id INT NOT NULL,
        is_active BIT NOT NULL DEFAULT 1,
        created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
        updated_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
        CONSTRAINT FK_users_roles FOREIGN KEY (role_id) REFERENCES dbo.roles(id)
    );
    CREATE INDEX IX_users_username ON dbo.users(username);
    CREATE INDEX IX_users_email ON dbo.users(email);
    CREATE INDEX IX_users_is_active ON dbo.users(is_active);
END
GO

IF OBJECT_ID(N'dbo.menus', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.menus (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(100) NOT NULL,
        description NVARCHAR(255) NULL,
        route NVARCHAR(150) NOT NULL UNIQUE,
        icon NVARCHAR(80) NOT NULL DEFAULT 'LayoutDashboard',
        is_active BIT NOT NULL DEFAULT 1,
        created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
    );
    CREATE INDEX IX_menus_route ON dbo.menus(route);
END
GO

IF OBJECT_ID(N'dbo.user_menus', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.user_menus (
        id INT IDENTITY(1,1) PRIMARY KEY,
        user_id INT NOT NULL,
        menu_id INT NOT NULL,
        assigned_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
        assigned_by INT NULL,
        CONSTRAINT FK_user_menus_user FOREIGN KEY (user_id) REFERENCES dbo.users(id) ON DELETE CASCADE,
        CONSTRAINT FK_user_menus_menu FOREIGN KEY (menu_id) REFERENCES dbo.menus(id) ON DELETE CASCADE,
        CONSTRAINT FK_user_menus_assigned_by FOREIGN KEY (assigned_by) REFERENCES dbo.users(id),
        CONSTRAINT UQ_user_menus_user_menu UNIQUE (user_id, menu_id)
    );
    CREATE INDEX IX_user_menus_user_id ON dbo.user_menus(user_id);
END
GO

IF OBJECT_ID(N'dbo.audit_logs', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.audit_logs (
        id INT IDENTITY(1,1) PRIMARY KEY,
        user_id INT NULL,
        action NVARCHAR(80) NOT NULL,
        entity NVARCHAR(80) NOT NULL,
        entity_id INT NULL,
        description NVARCHAR(500) NOT NULL,
        ip_address NVARCHAR(64) NULL,
        created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
        CONSTRAINT FK_audit_logs_user FOREIGN KEY (user_id) REFERENCES dbo.users(id)
    );
    CREATE INDEX IX_audit_logs_created_at ON dbo.audit_logs(created_at DESC);
    CREATE INDEX IX_audit_logs_entity ON dbo.audit_logs(entity, entity_id);
END
GO
