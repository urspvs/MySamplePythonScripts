import duckdb
#import pandas as pd
# Connect to a persistent database file
# The 'with' statement ensures the connection is closed automatically
with duckdb.connect(database="D:/DuckData/myDB.db") as con:
    # Create a table if it doesn't exist and insert data
    con.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER, name VARCHAR, price REAL)")
    con.execute("INSERT INTO products VALUES (101, 'Laptop', 1200.00), (102, 'Mouse', 25.50)")

    # Retrieve and print data
    products = con.execute("SELECT name FROM products WHERE id = 101").fetchone() 
    # Get result as a Pandas DataFrame
    print("Products in my_database.duckdb:\n", products)