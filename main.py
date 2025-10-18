# file: main.py
import pymssql

SA_PASSWORD = "Str0ng_Passw0rd!"
SERVER = "127.0.0.1"
PORT = 1433

# 1) Create DB if missing
conn = pymssql.connect(server=SERVER, port=PORT, user="sa", password=SA_PASSWORD, database="master", tds_version="7.4")
conn.autocommit(True)
with conn.cursor() as cur:
    cur.execute("IF DB_ID('demo') IS NULL BEGIN CREATE DATABASE demo; END")
conn.close()

# 2) Create table, insert, query
conn = pymssql.connect(server=SERVER, port=PORT, user="sa", password=SA_PASSWORD, database="demo", tds_version="7.4")
conn.autocommit(True)
with conn.cursor(as_dict=True) as cur:
    cur.execute("""
    IF OBJECT_ID('dbo.customers') IS NULL
    BEGIN
      CREATE TABLE dbo.customers (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(100) NOT NULL,
        email NVARCHAR(255) NOT NULL UNIQUE,
        created_at DATETIME2 NOT NULL DEFAULT SYSDATETIME()
      );
    END
    """)
    cur.execute("INSERT INTO dbo.customers(name, email) VALUES (%s, %s)", ("Rupanshu", "rupanshu@example.com"))
    cur.execute("SELECT TOP 5 id, name, email, created_at FROM dbo.customers ORDER BY id DESC")
    for row in cur.fetchall():
        print(row)
conn.close()
print("All set ✅")
