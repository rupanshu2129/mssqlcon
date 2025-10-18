# MSSQL Database Automation with Python

This project demonstrates how to automate database operations using Python and MSSQL. It includes scripts to create a database, create a table, insert data, and query the data. The project uses `pymssql` and `SQLAlchemy` for database connectivity and `pandas` for data manipulation.

---

## Features

1. **Database Creation**: Automatically creates a database (`demo`) if it doesn't already exist.
2. **Table Creation**: Creates a `customers` table in the `demo` database if it doesn't already exist.
3. **Data Insertion**: Inserts a sample record into the `customers` table.
4. **Data Querying**: Queries the `customers` table and displays the results in the terminal.
5. **SQL Script**: Includes a standalone SQL script (`mysql.sql`) for database and table creation.

---

## Prerequisites

Before running this project, ensure you have the following:

- **Python**: Version 3.8 or higher.
- **SQL Server**: Running locally or in a container.
- **Podman** (or Docker): To run SQL Server in a container.
- **Python Libraries**:
  - `pymssql`
  - `sqlalchemy`
  - `pandas`

---

## Project Structure
mssqlcon/
├── main.py # Script to create DB, table, insert, and query data
├── query_customer.py # Script to query the database and display results
├── mysql.sql # SQL script to create DB, table, and insert data
└── README.md # Project documentation


---

## Setup Instructions

### 1. Start SQL Server with Podman

If you don't have SQL Server installed, you can use Podman to run it in a container:

```bash
# Pull the latest SQL Server image
podman pull mcr.microsoft.com/mssql/server:2019-latest

# Run the SQL Server container
podman run -e 'ACCEPT_EULA=Y' -e 'SA_PASSWORD=Str0ng_Passw0rd!' \
  -p 1433:1433 --name mssql -d mcr.microsoft.com/mssql/server:2019-latest

### 2. Verify the SQL Server Container
Check if the container is running:
```bash
podman ps
```
You should see the mssql container running and listening on port 1433.

## Running the Scripts
### 1. Install Dependencies
Install the required Python libraries:

pip install pymssql sqlalchemy pandas

### 2. Run the main.py Script
The main.py script will:

Create the demo database if it doesn't exist.
Create the customers table if it doesn't exist.
Insert a sample record into the customers table.
Query the customers table and display the results.

Run the script:
```bash 
python [main.py]
```

### 3. Run the query_customer.py Script
The query_customer.py script will:

Query the customers table in the demo database.
Display the results as a Pandas DataFrame.
Run the script:
```bash
python [query_customer.py]
```

### 4. Run the SQL Script (mysql.sql)
If you prefer to manually create the database and table, you can use the mysql.sql script. Connect to your SQL Server instance and execute the script:
```bash 
sqlcmd -S 127.0.0.1 -U sa -P "Str0ng_Passw0rd!" -i [mysql.sql]
```

## SQL Script Details
The mysql.sql script performs the following tasks:

Creates the demo database if it doesn't exist.
Creates the customers table in the demo database if it doesn't exist.
Inserts a sample record into the customers table.
Here’s the content of the script:
```bash 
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
```

## Troubleshooting
Common Issues
Connection Error: Ensure the SQL Server container is running and accessible at 127.0.0.1:1433.
Authentication Error: Verify the SA_PASSWORD matches the one used in the script.
Missing Dependencies: Install the required Python libraries using:
```bash
pip install pymssql sqlalchemy pandas
```
Check Logs
To view the logs of the SQL Server container, run:
```bash
podman logs mssql
```
## License
This project is licensed under the MIT License.


