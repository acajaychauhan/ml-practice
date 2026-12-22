import sqlite3
import pandas as pd

conn = sqlite3.connect("week4/production.db")

def ask(sql):
    return pd.read_sql_query(sql, conn)

print(ask("SELECT * FROM operators"))

print(ask("""
    SELECT p.date, p.shift, p.operator, o.department, p.actual
    FROM production p
    JOIN operators o ON p.operator = o.operator
    LIMIT 5
"""))
print(ask("""
    SELECT COUNT(*) AS n
    FROM production p
    JOIN operators o ON p.operator = o.operator
"""))

print(ask("""
    SELECT COUNT(*) AS n
    FROM production p
    LEFT JOIN operators o ON p.operator = o.operator 
"""))
print(ask("""
    SELECT p.date, p.shift, p.operator, o.department
    FROM production p
    LEFT JOIN operators o ON p.operator = o.operator
    WHERE o.department IS NULL
    LIMIT 3
"""))
print(ask("""
    SELECT o.department, COUNT(*) AS shifts, SUM(p.actual) AS total_actual
    FROM production p
    JOIN operators o ON p.operator = o.operator
    GROUP BY o.department
    ORDER BY total_actual DESC
"""))
print(ask("""
    SELECT COALESCE(o.department, 'Unknown') AS department,
           COUNT(*) AS shifts,
           ROUND(AVG(p.rejected), 2) AS avg_rejected
    FROM production p
    LEFT JOIN operators o ON p.operator = o.operator
    GROUP BY department
    ORDER BY avg_rejected DESC
"""))
# Task 1. Total wage per dept.
print(ask("""
    SELECT o.department, SUM((p.actual - p.rejected) * rate) AS total_wage
    FROM production p
    JOIN operators o
        ON p.operator = o.operator
    GROUP BY o.department
    ORDER BY total_wage DESC
"""))
# Task 2. Total actual production per dept for shift A
print(ask("""
    SELECT o.department, SUM(p.actual) AS total_actual
    FROM production p
    JOIN operators o
        ON p.operator = o.operator
    WHere p.shift = 'A'
    Group BY o.department
    ORDER BY total_actual DESC
"""))
# Task 3. Years of experience per operator
print(ask("""
    SELECT p.operator, 2026 - o.joined_year AS years_exp,
    COUNT(*) AS total_shifts
FROM production p
JOIN operators o
    ON p.operator = o.operator
GROUP BY p.operator, o.joined_year
ORDER BY years_exp DESC
"""))
# Task 4. How many production rows have no dept.
print(ask("""
    SELECT COUNT(*) AS missing_department
    FROM production p
    LEFT JOIN operators o
        ON p.operator = o.operator
    WHERE o.department IS NULL
"""))
# Bonus
df = pd.read_sql_query("SELECT * FROM production", conn)
ops = pd.read_sql_query("SELECT * FROM operators", conn)

print(len(df.merge(ops, on="operator", how="inner")))
print(len(df.merge(ops, on="operator", how="left")))