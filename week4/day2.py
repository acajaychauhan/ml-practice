import sqlite3
import pandas as pd

conn = sqlite3.connect("week4/production.db")

def ask(sql):
    return pd.read_sql_query(sql, conn)
print(ask("SELECT shift, SUM(actual) AS total_actual FROM production GROUP BY shift"))
print(ask("""
    SELECT product,
           COUNT(*) AS rows_count,
           SUM(actual) AS total_actual,
           ROUND(AVG(rejected), 2) AS avg_rejected
    FROM production
    GROUP BY product
"""))
print(ask("""
    SELECT operator, SUM((actual - rejected) * rate) AS total_wage
    FROM production
    GROUP BY operator
    ORDER BY total_wage DESC
    LIMIT 3
"""))
print(ask("""
    SELECT strftime('%m', date) AS month, SUM((actual - rejected) * rate) AS total_wage
    FROM production
    GROUP BY month
    ORDER By month
"""))
print(ask("""
    SELECT shift, product, SUM(actual) AS total_actual
    FROM production
    GROUP BY shift, product
"""))
print(ask("""
    SELECT operator, ROUND(AVG(rejected), 2) AS avg_rejected
    FROM production
    GROUP BY operator
    HAVING AVG(rejected) > 31.5
    ORDER BY avg_rejected DESC
"""))
print(ask("""
     SELECT shift, SUM(rejected) AS total_rejected
     FROM production
     GROUP BY shift
"""))
print(ask("""
    SELECT operator, 
           COUNT(*) AS rows_count,
           ROUND(AVG(actual), 2) AS avg_actual
    FROM production
    GROUP BY operator
    ORDER BY avg_actual DESC
"""))
print(ask("""
    SELECT Strftime('%m', date) AS month, 
           SUM(actual) AS total_actual
    FROM production
    GROUP BY month
    ORDER BY month
"""))
print(ask("""
    SELECT product,
           SUM(rejected) AS total_rejected
    FROM production
    GROUP BY product
    ORDER BY total_rejected DESC
"""))
print(ask("""
    SELECT shift,
           COUNT(*) AS rows_count
    FROM production
    WHERE product = 'Shaft'
    Group by shift
"""))
print(ask("""
    SELECT planned, COUNT(*) AS n, SUM(actual < 900) AS low_count
    FROM production
    GROUP BY planned
"""))