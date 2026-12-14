# Week 3, Day 1: my first machine learning model
# Goal: predict actual production from planned production (linear regression)

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# ---------- 1. Load the clean data (made in Week 2) ----------
df = pd.read_csv("week2/production_clean.csv")
print("Rows in data:", len(df))

# ---------- 2. Choose features (X) and target (y) ----------
# X = what we know in advance (double brackets keep it as a table)
# y = what we want to predict (single brackets give one column)
X = df[["planned"]]
y = df["actual"]

# ---------- 3. Split into training rows and hidden test rows ----------
# 30% of the rows are kept aside so we can test the model on data it has not seen
# random_state=42 makes the split the same every time we run the file
test_size = 0.3
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=test_size, random_state=42
)
print("Train rows and test rows:", len(X_train), len(X_test))

# ---------- 4. Train the model ----------
# fit() is the learning step: the model finds the best straight line
model = LinearRegression()
model.fit(X_train, y_train)

# The model is: actual = slope * planned + intercept
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)

# ---------- 5. Test the model on the hidden rows ----------
predictions = model.predict(X_test)

# MAE = average miss in pieces (smaller is better)
print("MAE (average miss in pieces):", mean_absolute_error(y_test, predictions))
# R2 = how much of the ups and downs the model explains (0 = nothing, 1 = everything)
print("R2 (share explained):", r2_score(y_test, predictions))

# ---------- 6. Predict for new planned values ----------
# New rows must be a table with the same column name as in training
new_rows = pd.DataFrame({"planned": [900, 1000, 1100]})
print("Predictions for planned 900, 1000, 1100:")
print(model.predict(new_rows))

# ---------- 7. Baseline: is the model better than a simple guess? ----------
# Baseline = always guess the average actual production of the training rows
baseline = y_train.mean()
baseline_mae = mean_absolute_error(y_test, [baseline] * len(y_test))
print("Baseline MAE (always guess the average):", baseline_mae)

# ---------- 8. Exercise: two more predictions ----------
more_rows = pd.DataFrame({"planned": [950, 1050]})
print("Predictions for planned 950 and 1050:")
print(model.predict(more_rows))

# ---------- Conclusion ----------
# The model beats the baseline: MAE about 57 vs about 91,
# so it is about 34 pieces better. A model can only learn from the columns
# we give it, so the remaining error comes from things planned cannot explain.