import random
import pandas as pd
from datetime import datetime, timedelta
import os

os.makedirs("data", exist_ok=True)

def generate_sensor_data(n=500):
    data = []
    t = datetime.now()
    for i in range(n):
        data.append({
            "timestamp": t - timedelta(hours=i),
            "temperature": random.uniform(10, 35),
            "humidite_air": random.uniform(30, 90),
            "luminosite": random.uniform(200, 20000),
            "pluie": random.uniform(0, 5),
            "humidite_sol": random.uniform(10, 80)
        })
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_sensor_data()
    df.to_csv("data/capteurs.csv", index=False)
    print("✅ Donnees capteurs simulees enregistrees dans data/capteurs.csv")
