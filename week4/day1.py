import sqlite3
import pandas as pd

conn = sqlite3.connect("week4/production.db")

def ask(sql):
    return pd.read_sql_query(sql, conn)

print(ask("SELECT * FROM production LIMIT 5"))
print(ask("SELECT date, shift, operator, actual FROM production LIMIT 5"))
print(ask("SELECT COUNT(*) AS rows_in_shift_a FROM production WHERE shift = 'A'"))
print(ask("SELECT COUNT(*) AS n FROM production WHERE shift = 'B' AND rejected > 40"))
print(ask("SELECT date, shift, operator, actual FROM production ORDER BY actual DESC LIMIT 3"))
print(ask("""
    SELECT COUNT(*) AS total_rows, SUM(actual) AS total_actual,
           AVG(actual) AS avg_actual, MAX(actual) AS best, MIN(actual) AS worst
    FROM production
"""))
print(ask("SELECT AVG(rejected) AS avg_rejected FROM production WHERE shift = 'C'"))
print(ask("""
    SELECT * 
    FROM production 
    WHERE Product = 'Shaft'
    LIMIT 5
"""))
print(ask("""
    SELECT COUNT(*)
    From production
    WHERE operator = 'Ramesh'
"""))
print(ask("""
    SELECT date, shift, operator, rejected
    FROM production
    ORDER BY rejected DESC
    LIMIT 5
"""))
print(ask("""
    SELECT SUM(rejected) AS total_rejected
    FROM production
"""))
print(ask("""
    SELECT COUNT(*)
    FROM production
    WHERE planned = 1100 AND actual >= 1100
"""))