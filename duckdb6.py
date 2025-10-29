import duckdb

# Connect to an in-memory DuckDB database
con = duckdb.connect(database=':memory:', read_only=False)

# Path to your Parquet file
parquet_file_path = 'D:/DuckData/titanicpassengers.parquet'

# Query the Parquet file directly
result_df = con.execute(f"SELECT * FROM '{parquet_file_path}'").fetchdf()

print("Data queried directly from Parquet file:")
print(result_df.head())

# You can also use the read_parquet function explicitly
result_df_func = con.execute(f"SELECT * FROM read_parquet('{parquet_file_path}')").fetchdf()
print("\nData queried using read_parquet function:")
print(result_df_func.head())