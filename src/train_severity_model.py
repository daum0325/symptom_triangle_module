import pandas as pd
import pickle

from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv(
    "output/triage_rule_dataset.csv"
)

X = df[["risk_score"]]

y = []

for score in df["risk_score"]:

    if score >= 5:
        y.append(1)

    elif score >= 4:
        y.append(2)

    elif score >= 3:
        y.append(3)

    elif score >= 2:
        y.append(4)

    else:
        y.append(5)

model = DecisionTreeClassifier(
    random_state=42
)

model.fit(X, y)

with open(
    "severity_model.pkl",
    "wb"
) as f:
    pickle.dump(model, f)

print("saved")
