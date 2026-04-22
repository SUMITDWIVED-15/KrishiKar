import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Top 3 prediction
def recommend_top3(input_data):
    probs = model.predict_proba([input_data])[0]
    top3 = probs.argsort()[-3:][::-1]
    crops = model.classes_
    return [(crops[i], probs[i]) for i in top3]

# Fertilizer suggestion
def fertilizer_recommendation(N, P, K):
    if N < 50:
        return "Add Nitrogen-rich fertilizer (Urea)"
    elif P < 30:
        return "Add Phosphorus (DAP)"
    elif K < 40:
        return "Add Potassium (MOP)"
    else:
        return "Soil is balanced"

# Profit estimation
crop_prices = {
    "rice": 20,
    "wheat": 18,
    "maize": 22,
    "cotton": 25,
    "sugarcane": 30
}

def estimate_profit(crop):
    return f"Estimated price: ₹{crop_prices.get(crop, 15)} per kg"

# UI
st.title("🌾 Smart Crop Recommendation System")

N = st.number_input("Nitrogen (N)")
P = st.number_input("Phosphorus (P)")
K = st.number_input("Potassium (K)")
temp = st.number_input("Temperature (°C)")
humidity = st.number_input("Humidity (%)")
ph = st.number_input("pH Value")
rainfall = st.number_input("Rainfall (mm)")

if st.button("Recommend Crop"):
    
    input_data = [N, P, K, temp, humidity, ph, rainfall]
    
    top3 = recommend_top3(input_data)
    
    st.subheader("🌱 Top Crop Recommendations")
    for crop, prob in top3:
        st.write(f"{crop} ({round(prob*100,2)}%)")
    
    fert = fertilizer_recommendation(N, P, K)
    st.subheader("🧪 Fertilizer Suggestion")
    st.write(fert)
    
    st.subheader("💰 Profit Estimate")
    st.write(estimate_profit(top3[0][0]))