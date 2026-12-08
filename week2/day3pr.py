import pandas as pd
df = pd.read_csv("week2/production.csv")
shift_a = df[df["shift"] == "A"]
print(shift_a.head())
print(len(shift_a))
high_rej = df[df["rejected"] > 40]
print(len(high_rej))
shaft = df[df["product"] == "shaft"]
b_and_high = df[(df["shift"] == "B") & (df["rejected"] > 40)]
print(len(b_and_high))
two_ops = df[df["operator"].isin(["Ramesh", "Suresh"])]
print(len(two_ops))