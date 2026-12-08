import pandas as pd
df = pd.read_csv("week2/production.csv")
shift_a = df[df["shift"] == "A"]
print(shift_a.head())
print(len(shift_a))
high_rej = df[df["rejected"] > 40]
print(len(high_rej))
shaft = df[df["product"] == "Shaft"]
b_and_high = df[(df["shift"] == "B") & (df["rejected"] > 40)]
print(len(b_and_high))
two_ops = df[df["operator"].isin(["Ramesh", "Suresh"])]
print(len(two_ops))
df["good"] = df["actual"] - df["rejected"]
df["rejection_%"] = (df["rejected"] / df["actual"] * 100).round(2)
df["achievement_%"] = (df["actual"] / df["planned"] * 100).round(2)
df["wage"] = df["good"] * df["rate"]
print("first 3 rows of calculated columns:")
print(df[["date",
          "shift",
          "good",   
          "rejection_%",
          "achievement_%",
          "wage",
          ]].head(3))
print("Total good pieces:", df["good"].sum())
print("Total wage:", df["wage"].sum())
risky = df[df["rejection_%"] > 5]
print("Rejection above 5%:", len(risky))
target_met = df[df["achievement_%"] >= 100]
print("Achievement 100% or more:", len(target_met))
shaft_low = df[(df["product"] == "Shaft") & (df["achievement_%"] < 90)]
print("Shaft achievement is below 90:", len(shaft_low))