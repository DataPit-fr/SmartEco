import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_data(df: pd.DataFrame):
    df = df.sort_values("timestamp")
    df["delta_temp"] = df["temperature"].diff().fillna(0)
    df["rolling_humidite_air"] = df["humidite_air"].rolling(3).mean().fillna(df["humidite_air"])
    X = df.drop(columns=["humidite_sol", "timestamp"])
    y = df["humidite_sol"]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    return X_scaled, y
