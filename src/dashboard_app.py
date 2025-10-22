import streamlit as st
import pandas as pd
import joblib
from src.preprocessing import preprocess_data

st.set_page_config(page_title="SmartEco Dashboard", page_icon="🌱", layout="wide")
st.title("🌱 SmartEco – Prediction d'humidite du sol")

df = pd.read_csv("data/capteurs.csv").tail(50)
model = joblib.load("models/model.joblib")

X, y = preprocess_data(df)
pred = model.predict(X)

col1, col2 = st.columns(2)
col1.metric("Humidite reelle (derniere)", f"{y.iloc[-1]:.1f} %")
col2.metric("Prediction actuelle", f"{pred[-1]:.1f} %")

st.line_chart(pred, height=300, use_container_width=True)
st.write(df.tail())
