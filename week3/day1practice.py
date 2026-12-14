import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("week2/production_clean.csv")
print(len(df))

X = df[["planned"]]      # features: double brackets, so it stays a table
y = df["actual"]         # target: single brackets, so it is one column
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
print(len(X_train), len(X_test))
model = LinearRegression()
model.fit(X_train, y_train)

print("slope:", model.coef_[0])
print("intercept:", model.intercept_)
predictions = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, predictions))
print("R2:", r2_score(y_test, predictions))
new_rows = pd.DataFrame({"planned": [900, 1000, 1100]})
print(model.predict(new_rows))
baseline = y_train.mean()
baseline_mae = mean_absolute_error(y_test, [baseline] * len(y_test))
print("Baseline MAE:", baseline_mae)
more_rows = pd.DataFrame({"planned": [950, 1050]})
print("Predictions for planned 950 and 1050:")
print(model.predict(more_rows))
# The model beats the baseline: MAE about 57 vs about 91, so it is about 34 pieces better.