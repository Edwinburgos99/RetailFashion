import pyodbc

conexion = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=RetailFashionAnalytics;"
    "Trusted_Connection=yes;"
)

cursor = conexion.cursor()