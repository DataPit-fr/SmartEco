import pandas as pd
import joblib
from src.preprocessing import preprocess_data

df = pd.read_csv("data/capteurs.csv").tail(10)
X, _ = preprocess_data(df)
model = joblib.load("models/model.joblib")
pred = model.predict(X)

print("📈 Predictions d'humidite du sol :", pred)
