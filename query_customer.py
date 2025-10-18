from sqlalchemy import create_engine
import pandas as pd

# Connection details
SERVER = "127.0.0.1"
PORT = 1433
USER = "sa"
PASSWORD = "Str0ng_Passw0rd!"
DATABASE = "demo"

# Create the connection string for SQLAlchemy
connection_string = f"mssql+pymssql://{USER}:{PASSWORD}@{SERVER}:{PORT}/{DATABASE}"

try:
    # Create the SQLAlchemy engine
    engine = create_engine(connection_string)

    # Query the database and load into a DataFrame
    query = "SELECT TOP 100 * FROM dbo.customers ORDER BY id DESC"
    df = pd.read_sql_query(query, engine)

    # Display the first few rows
    print(df.head())

except Exception as e:
    print("Error:", e)