workers = [
    {"name": "Ramesh", "pieces": 960, "rate": 4.5},
    {"name": "Suresh", "pieces": 1000, "rate": 4.5},
    {"name": "Mahesh", "pieces": 850, "rate": 5}
]
total = 0
for worker in workers:
    wage = worker["pieces"] * worker["rate"]
    print(f"{worker['name']}: Rs {wage:,.2f}")
    total += wage
print(f"Total payroll: Rs {total:,.2f}")