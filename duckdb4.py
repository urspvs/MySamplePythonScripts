import duckdb
import pandas as pd

# 1. Connect to DuckDB (in-memory database for this example)
# You can also connect to a persistent file: con = duckdb.connect('my_database.duckdb')
con = duckdb.connect(database=':memory:', read_only=False)

# 2. Create sample data (or load from a file)
# For demonstration, we'll create a Pandas DataFrame and register it with DuckDB
data = {
    'Region': ['East', 'West', 'East', 'South', 'West', 'North', 'South'],
   'Product': ['A', 'B', 'A', 'C', 'B', 'A', 'C'],
   'Sales': [100, 150, 120, 80, 200, 90, 110]
}
df_sales = pd.DataFrame(data)

# Register the Pandas DataFrame as a virtual table in DuckDB
con.register('sales_data', df_sales)

# 3. Perform data analytics using SQL queries
# Example: Calculate total sales per region
query = """
SELECT
    Region,
    SUM(Sales) AS TotalSales
FROM
    sales_data
GROUP BY
    Region
ORDER BY
    TotalSales DESC;
"""

# Execute the query and fetch results into a Pandas DataFrame
result_df = con.execute(query).fetchdf()

# 4. Display the results
print("Total Sales per Region:")
print(result_df)

# 5. Close the connection (optional for in-memory, good practice for persistent)
con.close()