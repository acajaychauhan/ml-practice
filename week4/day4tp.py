import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)

print("Status:", response.status_code)
data = response.json()
print(data)
print(type(data))

import pandas as pd

todos = requests.get("https://jsonplaceholder.typicode.com/todos", timeout=10).json()
print(len(todos))
df = pd.DataFrame(todos)
print(df.shape)
print(df.head())
print(df.groupby("userId")["completed"].mean().round(2))

response = requests.get("https://jsonplaceholder.typicode.com/todos", params={"userId": 1}, timeout=10)
print(len(response.json()))

users = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10).json()
print(len(users))
for user in users:
    print(user["name"], "-", user["company"]["name"])

try: 
    response = requests.get("https://jsonplaceholder.typicode.com/todos/9999", timeout=10)
    response.raise_for_status()
    print(response.json())
except requests.exceptions.RequestException as error:
    print("Request failed:", error)

import sqlite3
import requests
import pandas as pd

BASE = "https://jsonplaceholder.typicode.com"

def get_json(url, params=None) :
    """Return the JSON from a URL, or None if the request fails."""
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        return None