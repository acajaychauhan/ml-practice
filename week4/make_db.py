import sqlite3
import pandas as pd

df = pd.read_csv("week2/production_clean.csv")
conn = sqlite3.connect("week4/production.db")
df.to_sql("production", conn, if_exists="replace", index=False)
conn.close()
print("Database created with", len(df), "rows")