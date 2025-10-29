import duckdb
import pandas as pd

# Create a Pandas DataFrame
data = {'city': ['New York', 'London', 'Paris'], 'population': [8_000_000, 9_000_000, 2_000_000]}
df = pd.DataFrame(data)

# Directly query the DataFrame using DuckDB's SQL engine
# DuckDB can automatically discover DataFrames in the current scope
result_df = duckdb.sql("SELECT city, population FROM df WHERE population > 5_000_000 ORDER BY population DESC").df()
print("Cities with population > 5M:\n", result_df)

# Create a DuckDB table from a DataFrame and then query
con = duckdb.connect(database=":memory:")
con.create_table("cities_table", df)
result_table_df = con.execute("SELECT * FROM cities_table WHERE city LIKE 'P%'").df()
print("Cities starting with 'P' from the table:\n", result_table_df)
con.close()