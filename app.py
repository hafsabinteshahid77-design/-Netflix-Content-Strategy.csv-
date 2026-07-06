

import streamlit as st
import pickle
import numpy as np

# Load trained model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Page Title
st.set_page_config(page_title="Netflix Revenue Prediction", page_icon="🎬")

st.title("🎬 Netflix Revenue Prediction App")
st.write("Enter the values below to predict the expected revenue.")

# ==========================
# User Inputs
# ==========================

imdb_rating = st.number_input("IMDb Rating", min_value=0.0, max_value=10.0, value=7.5)

runtime = st.number_input("Runtime (minutes)", min_value=30, max_value=300, value=120)

votes = st.number_input("Votes", min_value=0, value=50000)

# Predict Button
if st.button("Predict"):

    # Input array
    features = np.array([[imdb_rating, runtime, votes]])

    # Prediction
    prediction = model.predict(features)

    st.success(f"Predicted Revenue: {prediction[0]:,.2f}")
