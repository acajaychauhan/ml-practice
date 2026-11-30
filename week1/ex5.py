worker = {"name": "Suresh", "pieces": 1000, "rate": 4.5}
worker ["overtime"] = 200
total_pay = worker["pieces"] * worker["rate"] + worker["overtime"]
print(f"{worker['name']} total pay: Rs{total_pay:,.2f}")