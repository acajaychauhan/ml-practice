import requests
import pandas as pd
import sqlite3

response = requests.get(
    "https://jsonplaceholder.typicode.com/users",
    timeout=10
)

users = response.json()
print("Total users:", len(users))
for user in users:
    print(user["name"], "-", user["company"]["name"])
import requests
import pandas as pd

# Fetch all todos from API
response = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    timeout=10
)

# Convert JSON into Python data
todos = response.json()

# Convert data into pandas DataFrame
df = pd.DataFrame(todos)

# Calculate completed share per user
completion = df.groupby("userId")["completed"].mean().round(2)

print(completion)

# Find user with highest completion share
best_user = completion.idxmax()

print("Highest completed share:", best_user)

# User 5 has finished the highest share of todos

import requests

def get_json(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        return None

# Test 1: Valid API URL
data = get_json(
    "https://jsonplaceholder.typicode.com/todos/1"
)

print(data)

# Test 2: Invalid todo number
data = get_json(
    "https://jsonplaceholder.typicode.com/todos/9999"
)

print(data)

import requests
import pandas as pd
import sqlite3

# Step 1: Fetch API data
response = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    timeout=10
)

response.raise_for_status()

# Step 2: Convert JSON into DataFrame
todos = response.json()
df = pd.DataFrame(todos)

print(df.shape)

# Step 3: Connect to SQLite database
conn = sqlite3.connect("week4/production.db")

# Step 4: Save DataFrame into SQL table
df.to_sql(
    "todos",
    conn,
    if_exists="replace",
    index=False
)

# Step 5: Query data using SQL
result = pd.read_sql_query("""
    SELECT userId,
           COUNT(*) AS total,
           SUM(completed) AS done
    FROM todos
    Group BY userId
""", conn)

print(result)

conn.close()