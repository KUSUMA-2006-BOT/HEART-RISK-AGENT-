import streamlit as st
import pickle
import numpy as np

# Load the trained Random Forest model
with open("heart_disease_rf_model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="Heart Disease Prediction", page_icon="❤️")

st.title("❤️ Heart Disease Prediction System")
st.write("Enter the patient details below to predict the risk of heart disease.")

# User Inputs
age = st.number_input("Age", min_value=1, max_value=120, value=45)

sex = st.selectbox("Sex", ["Male", "Female"])
sex = 1 if sex == "Male" else 0

cp = st.selectbox("Chest Pain Type (cp)", [0, 1, 2, 3])

trestbps = st.number_input("Resting Blood Pressure", value=120)

chol = st.number_input("Cholesterol", value=200)

fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])

restecg = st.selectbox("Resting ECG", [0, 1, 2])

thalach = st.number_input("Maximum Heart Rate Achieved", value=150)

exang = st.selectbox("Exercise Induced Angina", [0, 1])

oldpeak = st.number_input("Oldpeak", value=1.0, format="%.1f")

slope = st.selectbox("Slope", [0, 1, 2])

ca = st.selectbox("Number of Major Vessels (ca)", [0, 1, 2, 3, 4])

thal = st.selectbox("Thal", [0, 1, 2, 3])

# Predict Button
if st.button("Predict"):

    input_data = np.array([[age, sex, cp, trestbps, chol,
                            fbs, restecg, thalach,
                            exang, oldpeak, slope,
                            ca, thal]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ No Heart Disease Detected")