import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

data = pd.read_csv("marine_data.csv")

X = data[["temperature","wind","humidity","pressure"]]
y = data["risk"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X,y)

os.makedirs("model",exist_ok=True)

joblib.dump(model,"model/risk_model.pkl")

print("Model Trained Successfully")