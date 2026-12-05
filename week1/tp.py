workers = [ {"name": "Amit", "pieces": 800},
           {"name": "Vijay", "pieces": 900}
]
rate = 5
total = 0
for worker in workers:
    wage = worker["pieces"] * rate
    print(f"{worker['name']}: Rs.{wage:,.2f}")
    total += wage
print(f"Total Payroll: Rs.{total:,.2f}")