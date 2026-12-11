import pandas as pd

df = pd.read_csv("week2/production_clean.csv", parse_dates=["date"])

df["month"] = df["date"].dt.month
df["good"] = df["actual"] - df["rejected"]
df["rejection_%"] = (df["rejected"] / df["actual"] * 100).round(2)
df["wage"] = df["good"] * df["rate"]

print(df.shape)
shift_summary = df.groupby("shift")[["actual", "rejected"]].sum()
print(shift_summary)
print(df.groupby("operator")["rejected"].mean().round(2))
product_report = df.groupby("product").agg(
    total_actual=("actual", "sum"),
    avg_rejected=("rejected", "mean"),
    rows=("actual","count"),
).round(2)
print(product_report)
wage_by_operator = df.groupby("operator")["wage"].sum()
print(wage_by_operator.sort_values(ascending=False).head(3))
print(df.groupby("month")["wage"].sum())
print("6. Average rejection % by shift:")
print(df.groupby("shift")["rejection_%"].mean().round(2))
print("7. Three rows with highest rejection:")
print(df.sort_values("rejection_%", ascending=False).head(3)[["date", "shift", "operator", "rejection_%"]])
print("Bonus. Total actual for each shift and product:")
print(df.groupby(["shift", "product"])["actual"].sum())