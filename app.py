import streamlit as st
import pandas as pd
import joblib
import math

# ===============================
# 1️⃣ Charger le modèle
# ===============================
bundle = joblib.load("model_regression.pkl")
model = bundle["model"]
columns = bundle["columns"]

st.set_page_config(page_title="Prédiction du prix", layout="centered")
st.markdown("""
<style>
.big-font {
    font-size:25px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🏠 Application de Prédiction")
st.write("Entrez les caractéristiques pour prédire la valeur.")

# ===============================
# 2️⃣ Inputs utilisateur
# ===============================

# ⚠️ Adapte ces variables à ton dataset réel
area = st.number_input("Surface (m²)", min_value=0.0, value=100.0)
bedrooms = st.number_input("Nombre de chambres", min_value=0, value=3)
bathrooms = st.number_input("Nombre de salles de bain", min_value=0, value=2)
floors = st.number_input("Nombre d'étages", min_value=0, value=2)
distance_to_center = st.number_input("Distance au centre ville (km)", min_value=0.0, value=0.0)
garage_size = st.number_input("Surface du garage (m²)", min_value=0, value=2)
location_score = st.number_input("Score de la qualité su voisinage",min_value=0, max_value=10, value=2)
year = st.number_input("Année de construction",min_value=1900, max_value=2026, value=2025)

# ==============================
# 2️⃣ Inputs binaires
# ==============================

has_garden = st.selectbox("A un jardin ?", ["Non", "Oui"])
has_pool = st.selectbox("A une piscine ?", ["Non", "Oui"])

# ==============================
# 3️⃣ Conversion One-Hot
# ==============================

if has_garden == "Oui":
    Has_Garden_1 = 1
    Has_Garden_0 = 0
else:
    Has_Garden_1 = 0
    Has_Garden_0 = 1

if has_pool == "Oui":
    Has_Pool_1 = 1
    Has_Pool_0 = 0
else:
    Has_Pool_1 = 0
    Has_Pool_0 = 1

# ===============================
# 3️⃣ Prédiction
# ===============================
if st.button("Prédire"):

    # Créer DataFrame avec mêmes colonnes que le training
    input_data = pd.DataFrame([{
        "Square_Feet": area,
        "Num_Bedrooms": bedrooms,
        "Num_Bathrooms": bathrooms,
        "Num_Floors": floors,
        "Year_Built": year,
        "Garage_Size": garage_size,
        "Location_Score": location_score,
        "Distance_to_Center": distance_to_center,
        "Has_Garden_0": Has_Garden_0,
        "Has_Garden_1": Has_Garden_1,
        "Has_Pool_0": Has_Pool_0,
        "Has_Pool_1": Has_Pool_1
    }])

    input_data = input_data[columns]
    prediction = model.predict(input_data)[0][0]

    st.success(f"💰 Le prix de la maison est de  : {math.floor(prediction)} $")
