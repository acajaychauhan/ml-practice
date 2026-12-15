import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("week2/production_clean.csv")
y = df["actual"]

def run_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    mae = round(mean_absolute_error(y_test, predictions), 2)
    r2 = round(r2_score(y_test, predictions), 3)
    return mae, r2

print("A. planned only (MAE, R2):", run_model(df[["planned"]], y))
print("B. planned + rate:", run_model(df[["planned", "rate"]], y))
print(pd.get_dummies(df[["shift"]], dtype=int).head(3))
X_c = pd.get_dummies(df[["planned", "shift"]], drop_first=True, dtype=int)
print(X_c.head(3))
print("C. planned + shift:", run_model(X_c, y))
X_d = pd.get_dummies(
    df[["planned", "rate", "shift", "product", "operator"]],
    drop_first=True, dtype=int
)
print("Columns used:", X_d.shape[1])
print("D. all columns:", run_model(X_d, y))
# A planned only : MAE 57.05, R2 0.612
# B planned + rate: MAE 56.65, R2 0.616
# C planned + shift: MAE 58.7, R2 0.588
# D all columns: MAE 57.84, R2 0.594
print("Predict rejected from planned:", run_model(df[["planned"]], df[["rejected"]]))