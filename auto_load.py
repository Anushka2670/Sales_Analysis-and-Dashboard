import schedule
import time
import os
import oracledb
import pandas as pd

def load_and_export():
    print("Loading data into Oracle...")

    # step 1: load csv into oracle
    os.system('sqlldr system/system123 control=sales.ctl')

    print("Data loaded into Oracle")

    # step 2: export latest data for Power BI
    try:
        conn = oracledb.connect("system/system123@localhost:1521/XE")
        query = "select * from sales"
        df = pd.read_sql(query, conn)
        df.to_csv(r"C:\Users\anush\OneDrive\Desktop\Sales_Project\sales_powerbi.csv", index=False)
        print("Data exported for Power BI")
    except Exception as e:
        print("Export error:", e)

# run every 24 hours
schedule.every(24).hours.do(load_and_export)

print("Real-time scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(60)
