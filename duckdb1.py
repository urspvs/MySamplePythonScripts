import duckdb

# Connect to an in-memory database (data is lost when the program ends)
con = duckdb.connect(database=":memory:")

# Create a table and insert data
con.execute("CREATE TABLE users (id INTEGER, name VARCHAR)")
con.execute("INSERT INTO users VALUES (1, 'Alice'), (2, 'Bob')")

# Query data
result = con.execute("SELECT * FROM users").fetchall()
print("All users:", result)

# Query with a filter
result_filtered = con.execute("SELECT name FROM users WHERE id = 1").fetchone()
print("User with ID 1:", result_filtered)

# Close the connection (optional for in-memory, but good practice)
con.close()