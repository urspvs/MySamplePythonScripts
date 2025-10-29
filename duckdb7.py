import duckdb

# Specify the path to your existing .duckdb file
db_file_path = 'D:/DuckData/duckdb-demo.duckdb' 

# Connect to the DuckDB database file
# If the file doesn't exist, DuckDB will create it.
# If it exists, it will connect to the existing database.
conn = duckdb.connect(database=db_file_path)
# Get a list of all tables
tables_query = conn.execute("SHOW TABLES;").fetchall()
table_names = [table[0] for table in tables_query]
print(f"***********Tables in '{db_file_path}'***************")
#print("\n")
for table_name in table_names:
    #print(f"- '{table_name}'")
    print("")
    # Fetch and display data from each table
    print(f"*** Data from table: '{table_name}' (first 5 rows): ***")
    data = conn.execute(f"SELECT * FROM \"{table_name}\" LIMIT 5;").fetchdf()
    print(data)
 # Close the connection
conn.close()

    