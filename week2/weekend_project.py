import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("week2/production_clean.csv", parse_dates=["date"])
df["month"] = df["date"].dt.month
df["good"] = df["actual"] - df["rejected"]
df["rejection_%"] = (df["rejected"] / df["actual"] * 100).round(2)
df["wage"] = df["good"] * df["rate"]

# Chart 1: total production by shift
by_shift = df.groupby("shift")["actual"].sum()

plt.figure(figsize=(6, 4))
by_shift.plot(kind="bar")
plt.title("Total production by shift")
plt.xlabel("Shift")
plt.ylabel("Pieces")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("week2/chart1_shift.png")
plt.close()
# Chart 2: average production per shift, by month
by_month = df.groupby("month")["actual"].mean().round(2)

plt.figure(figsize=(6, 4))
by_month.plot(kind="line", marker="o")
plt.title("Average production per shift, by month")
plt.xlabel("Month")
plt.ylabel("Average pieces")
plt.xticks(by_month.index)
plt.ylim(0, 1100)
plt.tight_layout()
plt.savefig("week2/chart2_month.png")
plt.close()
# chart 3: average rejection % by operator
by_operator = df.groupby("operator")["rejection_%"].mean().round(2).sort_values(ascending=False)

plt.figure(figsize=(7, 4))
by_operator.plot(kind="bar")
plt.title("Average rejection % by operator")
plt.xlabel("Operator")
plt.ylabel("Rejection %")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("week2/chart3_operator.png")
plt.close()
print("Production by shift:")
print(by_shift)
print("Average production per shift, by month:")
print(by_month)
print("Average rejection % by operator")
print(by_operator)

# Answers
# 1. Highest production shift: ...
# 2. Production trend: nearly flat, monthly averages differ by under 1%, so no real trend.
# 3. Operator with the highest average rejection %: ...