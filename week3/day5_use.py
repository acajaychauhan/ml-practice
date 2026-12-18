import pandas as pd
import joblib

reg = joblib.load("week3/model_actual.joblib")
clf = joblib.load("week3/model_low_output.joblib")

plans = pd.DataFrame({"planned": [850, 925, 975, 1025, 1075]})
plans["expected_actual"] = reg.predict(plans[["planned"]]).round(0)
plans["low_output_chance_%"] = (clf.predict_proba(plans[["planned"]])[:, 1] * 100).round(0)

def risk_label(chance):
    if chance >= 40:
        return "HIGH RISK"
    if chance >= 20:
        return "WATCH"
    return "OK"

# Before the shift, check the HIGH RISK rows and consider lowering the plan or adding support.
plans["flag"] = plans["low_output_chance_%"].apply(risk_label)
print(plans)
