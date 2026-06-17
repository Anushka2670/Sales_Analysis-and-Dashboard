import oracledb
import pandas as pd

conn = oracledb.connect("system/system123@localhost:1521/XE")

query = "select * from sales"
df = pd.read_sql(query, conn)

print(df)