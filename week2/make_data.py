import random
import pandas as pd

random.seed(42)
workers = ["Ramesh", "Suresh", "Mahesh", "Dinesh", "Rakesh"]
products = ["Gear Housing", "Shaft", "Bracket"]
dates = pd.date_range("2026-08-01", periods=100)

rows = []
for d in dates:
    for shift in ["A", "B", "C"]:
        planned = random.choice([900, 1000, 1100])
        actual = planned + random.randint(-150, 80)
        rows.append({
            "date": d.strftime("%Y-%m-%d"),
            "shift": shift,
            "operator": random.choice(workers),
            "product": random.choice(products),
            "planned": planned,
            "actual": actual,
            "rejected": random.randint(5, 60),
            "rate": random.choice([4.5, 5.0]),
        })
df = pd.DataFrame(rows)
df.to_csv("week2/production.csv", index=False)
print("Saved", len(df), "rows")
            