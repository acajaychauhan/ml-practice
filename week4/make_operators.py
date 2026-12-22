import sqlite3
import pandas as pd

operators = pd.DataFrame({
    "operator": ["Ramesh", "Suresh", "Mahesh", "Dinesh", "Rakesh"],
    "department": ["Press", "Press", "Assembly", "Assembly", "Finishing"],
    "joined_year": [2018, 2020, 2016, 2021, 2019],
})

conn = sqlite3.connect("week4/production.db")
operators.to_sql("operators", conn, if_exists="replace", index=False)
conn.close()
print("operators table created")