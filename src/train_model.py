import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error
import joblib
from src.preprocessing import preprocess_data
import os

os.makedirs("models", exist_ok=True)

df = pd.read_csv("data/capteurs.csv")
X, y = preprocess_data(df)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

y_pred = model.predict(X)
print(f"R2: {r2_score(y, y_pred):.2f} | MAE: {mean_absolute_error(y, y_pred):.2f}")

joblib.dump(model, "models/model.joblib")
print("✅ Modele entraine et sauvegarde dans models/model.joblib")
