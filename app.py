import streamlit as st
import pandas as pd
import numpy as np
import joblib

# ------------------ LOAD SAVED FILES ------------------ #
model = joblib.load("xg_model.pkl")
scaler = joblib.load("scaler.pkl")
le0 = joblib.load("le0.pkl")

# Load dataset ONLY to get columns + defaults
data = pd.read_csv("high_score_roas_dataset_1.csv")

# Separate features exactly like training
X = data.drop("roas", axis=1)

st.set_page_config(page_title="ROAS Predictor", layout="centered")
st.title("📈 ROAS Prediction App")
st.write("Fill campaign details to predict ROAS")

# ------------------ INPUT FORM ------------------ #
user_input = {}

for col in X.columns:
    # Handle categorical column
    if col == "roas_category":
        user_input[col] = st.selectbox(
            col.replace("_", " ").title(),
            options=le0.classes_
        )
    else:
        # Use mean as default (much better than 0)
        default_value = float(X[col].mean())
        user_input[col] = st.number_input(
            col.replace("_", " ").title(),
            value=default_value
        )

# ------------------ PREPROCESS INPUT ------------------ #
input_df = pd.DataFrame([user_input])

# Encode categorical feature
input_df["roas_category"] = le0.transform(input_df["roas_category"])

# Scale input
input_scaled = scaler.transform(input_df)

# ------------------ PREDICTION ------------------ #
if st.button("Predict ROAS"):
    prediction = model.predict(input_scaled)
    st.success(f"✅ Predicted ROAS: **{prediction[0]:.2f}**")
