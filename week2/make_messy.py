import random
import pandas as pd

random.seed(7)
df = pd.read_csv("week2/production.csv")

# 1. Missing values
for col, n in [("actual", 8), ("rejected", 8), ("operator", 6)]:
    rows = random.sample(range(len(df)), n)
    df.loc[rows, col] = None

# 2. Extra spaces around operator names
rows = random.sample(range(len(df)), 15)
for r in rows:
    if pd.notna(df.loc[r, "operator"]):
        df.loc[r, "operator"] = "  " + df.loc[r, "operator"] + " "

# 3. Mixed capitals in product
rows = random.sample(range(len(df)), 20)
for i, r in enumerate(rows):
    p = df.loc[r, "product"]
    df.loc[r, "product"] = p.upper() if i % 2 == 0 else p.lower()

# 4. Duplicate rows
dups = df.sample(10, random_state=3)
df = pd.concat([df, dups], ignore_index=True)

df.to_csv("week2/production_messy.csv", index=False)
print("Saved", len(df), "rows")