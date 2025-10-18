-- create_db_and_table.sql (logical content)
IF DB_ID('demo') IS NULL
BEGIN
  CREATE DATABASE demo;
END;
GO
USE demo;
IF OBJECT_ID('dbo.customers') IS NULL
BEGIN
  CREATE TABLE dbo.customers (
    id INT IDENTITY(1,1) PRIMARY KEY,
    name NVARCHAR(100) NOT NULL,
    email NVARCHAR(255) NOT NULL UNIQUE,
    created_at DATETIME2 NOT NULL DEFAULT SYSDATETIME()
  );
END;
GO
INSERT INTO dbo.customers(name, email)
VALUES (N'Rupanshu', N'rupanshu@example.com');
GO
