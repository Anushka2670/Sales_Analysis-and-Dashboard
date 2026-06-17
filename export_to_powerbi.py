import oracledb
import pandas as pd

# connect oracle
conn = oracledb.connect("system/system123@localhost:1521/XE")

# fetch data
query = "select * from sales"
df = pd.read_sql(query, conn)

# save to csv
df.to_csv("sales_powerbi.csv", index=False)

print("Data exported for Power BI")