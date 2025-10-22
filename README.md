# SmartEco – Prediction d'humidite du sol pour une irrigation intelligente

## Objectif
SmartEco est un projet IoT + Data Science visant a predire le taux d'humidite du sol a partir de donnees environnementales (temperature, humidite de l'air, luminosite, pluie).
L'objectif est d'optimiser l'irrigation et de reduire la consommation d'eau.

## Pipeline
Capteurs / Raspberry Pi -> Donnees (CSV ou API) -> Pretraitement -> Modele ML -> Dashboard Streamlit

## Installation
git clone https://github.com/DATAPIT-FR/SmartEco.git
cd SmartEco
pip install -r requirements.txt

## Utilisation
python src/data_acquisition.py
python src/train_model.py
streamlit run src/dashboard_app.py

## Auteur
Projet concu par Pierre Hirsch 🌿
