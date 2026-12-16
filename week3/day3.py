import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("week2/production_clean.csv")

df["high_rejection"] = df["rejected"] > 40
df["low_output"] = df["actual"] < 900

print(df["high_rejection"].value_counts())
print(df["low_output"].value_counts())

def run_classifier(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    accuracy = round(accuracy_score(y_test, predictions), 3)
    baseline = round(max(y_test.mean(), 1 - y_test.mean()), 3)
    matrix = confusion_matrix(y_test, predictions)
    return accuracy, baseline, matrix

acc, base, matrix = run_classifier(df[["planned"]], df["high_rejection"])
print("A. high rejection, planned only")
print("Accuracy:", acc, "Baseline:", base)
print(matrix)

X_all = pd.get_dummies(
    df[["planned", "rate", "shift", "product", "operator"]],
    drop_first=True, dtype=int
)
acc, base, matrix = run_classifier(X_all, df["high_rejection"])
print("A. high rejection, all columns")
print("Accuracy:", acc, "Baseline:", base)
print(matrix)

acc, base, matrix = run_classifier(df[["planned"]], df["low_output"])
print("B. low output, planned only")
print("Accuracy:", acc, "Baseline", base)
print(matrix) 
caught = matrix[1][1]               # real low-output shifts the model flagged
total_low_output = matrix[1].sum()  # all real low-output shifts (the bottom row)
percentage = caught / total_low_output * 100
print(f"Model caught: {percentage:.2f}%")
# Question B (low output) can be answered: accuracy 0.818 beats the 0.625 baseline,
# because planned really does affect whether output is low.
# High rejection can't be predicted from this data, the model just guessed "No" every time.