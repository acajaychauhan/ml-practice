import pandas as pd
df = pd.read_csv("week2/production.csv")

print(df.head())
print(df.shape)
print(df.columns)
df.info()
print(df.describe())