worker = {"name": "Suresh", "pieces": 1000, "rate": 4.5}
name = "Ramesh"

print(f"A: {worker['name']}")     # Suresh  (lookup by text key)
print(f"B: {name}")               # Ramesh  (a variable)
print(f"C: [name]")               # [name]  (no braces, printed as is)
print(f"D: {{name}}")             # {name}  (double braces print real braces)
print(f"E: {worker['pieces'] * worker['rate']:,.2f}")   # 4,500.00