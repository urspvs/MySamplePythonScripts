import duckdb

# Create an in-memory DuckDB connection
# For a persistent database, replace ':memory:' with a file path like 'my_database.duckdb'
con = duckdb.connect(database=':memory:')

# Define the path to your CSV file
csv_file_path = 'D:/DuckData/salesdata.csv'  # Replace with the actual path to your CSV file

# --- Method 1: Directly query the CSV file using SQL ---
print("--- Method 1: Querying CSV directly ---")
try:
    result_relation = con.sql(f"SELECT * FROM '{csv_file_path}'")
    print("Data loaded and queried directly from CSV:")
    print(result_relation.fetchdf())  # Fetch and print as a Pandas DataFrame
except duckdb.Error as e:
    print(f"Error querying CSV directly: {e}")
# --- Method 2: Using the read_csv function (Python API) ---
print("\n--- Method 2: Using duckdb.read_csv (Python API) ---")
try:
    # This creates a DuckDB Relation object directly in Python
    relation = duckdb.read_csv(csv_file_path)
    print("Data loaded into a DuckDB Relation using duckdb.read_csv:")
    print(relation.fetchdf())
except duckdb.Error as e:
    print(f"Error using duckdb.read_csv: {e}")

# --- Method 3: Create a table from the CSV file ---
print("\n--- Method 3: Creating a table from CSV ---")
table_name = 'my_table'
try:
    con.execute(f"CREATE TABLE {table_name} AS SELECT * FROM '{csv_file_path}'")
    print(f"Table '{table_name}' created from CSV.")
    # Query the newly created table
    print(f"Data from '{table_name}':")
    print(con.sql(f"SELECT * FROM {table_name}").fetchdf())
except duckdb.Error as e:
    print(f"Error creating table from CSV: {e}")

con.close()