import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.dummy import DummyRegressor, DummyClassifier
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("week2/production_clean.csv")
y = df["actual"]
X = df[["planned"]]

print("Same model, 5 different splits:")
for seed in [1, 2, 3, 4, 5]:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=seed
    )
    model = LinearRegression()
    model.fit(X_train, y_train)
    mae = mean_absolute_error(y_test, model.predict(X_test))
    print("random_state", seed, "-> MAE", round(mae, 2))
# One split is partly luck: the same model scores between 56.7 and 61 depending on which shifts are hidden.

kf = KFold(n_splits=10, shuffle=True, random_state=42)

scores = -cross_val_score(
    LinearRegression(), X, y, cv=kf, scoring="neg_mean_absolute_error" 
)
print("MAE per fold:", scores.round(2))
print("Mean MAE:", round(scores.mean(), 2), "Spread (std):", round(scores.std(), 2))
# With 10 folds: mean MAE is 58.07, so the model's guess is about 58 pieces off on average.
# Spread is 5.35, so each fold's score wobbles by about 5 pieces. Small differences are noise.

base = -cross_val_score(
    DummyRegressor(strategy="mean"), X, y, cv=kf, scoring="neg_mean_absolute_error"
)
print("Baseline mean MAE:", round (base.mean(), 2))
# Baseline is 92.72: guessing the average for every shift is off by about 93 pieces.
# The model (58.07) is about 35 pieces better, which is much more than the spread.
sets = {
    "A planned": df[["planned"]],
    "B planned + rate": df[["planned", "rate"]],
    "C planned + shift": pd.get_dummies(df[["planned", "shift"]], drop_first=True, dtype=int),
    "D all columns": pd.get_dummies(
        df[["planned", "rate", "shift", "product", "operator"]],
        drop_first=True, dtype=int
    ),
}
# A 58.07, B 57.65, C 58.5, D 58.44: all within about 1 piece of each other, smaller than the spread of about 5.
# Extra columns (rate, shift, product, operator) do not help. A real difference would be bigger than the spread.
for name, X_set in sets.items():
    s = -cross_val_score(
        LinearRegression(), X_set, y, cv=kf, scoring="neg_mean_absolute_error"
    )
    print(name, "-> mean MAE", round(s.mean(), 2), "spread", round(s.std(), 2))

df["high_rejection"] = df["rejected"] > 40
df["low_output"] = df["actual"] < 900
# high_rejection: model 0.64 = baseline 0.64, so it cannot predict high rejection from this data.
# low_output: model 0.829 vs baseline 0.682, so planned really helps to warn about low-output shifts.
for target in ["high_rejection", "low_output"]:
    model_acc = cross_val_score(
        LogisticRegression(max_iter=1000), X, df[target], cv=kf, scoring="accuracy"
    )
    dummy_acc = cross_val_score(
        DummyClassifier(strategy="most_frequent"), X, df[target], cv=kf, scoring="accuracy"
    )
    print(target, "model:", round(model_acc.mean(), 3), "baseline:", round(dummy_acc.mean(), 3))
# I would choose model A (planned only). B, C and D are not really better: their differences from A
# (under 1 piece) are much smaller than the spread (about 5), so they are just noise.
# A is also the simplest model, easier to explain and less likely to fit accidents in the data.