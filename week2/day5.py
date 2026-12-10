import pandas as pd
df = pd.read_csv("week2/production_clean.csv", parse_dates=["date"])
df["month"] = df["date"].dt.month
df["good"] = df["actual"] - df["rejected"]
df["rejection_%"] = (df["rejected"] / df["actual"] * 100).round(2)
df["wage"] = df["good"] * df["rate"]
print(df.shape)
print(df.groupby("shift")["actual"].sum())
print(df.groupby("shift")[["actual", "rejected"]].sum())
print(df.groupby("operator")["rejected"].mean().round(2))
report = df.groupby("product").agg(
    total_actual=("actual", "sum"),
    avg_rejected=("rejected", "mean"),
    rows=("actual", "count"),
).round(2)
print(report)
wage_by_operator = df.groupby("operator")["wage"].sum()
print(wage_by_operator.sort_values(ascending=False))
print(wage_by_operator.sort_values(ascending=False).head(3))
print(df.sort_values("rejection_%", ascending=False).head(3)[["date", "shift", "operator", "rejection_%"]])
print(df.groupby("month")["wage"].sum())
print(df.groupby(["shift", "product"])["actual"].sum())
summary = df.groupby("shift")[["actual", "rejected"]].sum().reset_index()
print(summary)
summary.to_csv("week2/shift_summary.csv", index=False)