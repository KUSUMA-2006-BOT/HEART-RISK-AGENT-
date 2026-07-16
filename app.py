import streamlit as st
import pickle
import numpy as np

# -----------------------------------------
# Page Configuration
# -----------------------------------------
st.set_page_config(
    page_title="❤️ AI Heart Disease Prediction & Health Advisor",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------
# Custom CSS
# -----------------------------------------
st.markdown("""
<style>

.main{
    background-color:#f7f9fc;
}

.title{
    text-align:center;
    font-size:42px;
    color:#d62828;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    font-size:18px;
    color:#444;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 0px 10px rgba(0,0,0,0.15);
}

.small-card{
    background:#ffffff;
    padding:12px;
    border-radius:12px;
    box-shadow:0px 0px 5px rgba(0,0,0,0.1);
}

.footer{
    text-align:center;
    color:gray;
    font-size:15px;
}

hr{
    border:1px solid #ddd;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------------
# Load Model
# -----------------------------------------
@st.cache_resource
def load_model():
    with open("heart_disease_rf_model.pkl","rb") as file:
        return pickle.load(file)

model = load_model()

# -----------------------------------------
# Sidebar
# -----------------------------------------
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/833/833472.png",
    width=90
)

st.sidebar.title("❤️ Heart Health")

language = st.sidebar.selectbox(
    "🌍 Select Language",
    [
        "English",
        "తెలుగు",
        "हिन्दी",
        "தமிழ்",
        "ಕನ್ನಡ"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
"""
### About App

This AI application predicts the risk of Heart Disease using Machine Learning.

✔ Random Forest Model

✔ Instant Prediction

✔ Heart Health Tips

✔ Diet Suggestions

✔ Exercise Recommendations

✔ Multi-language Support
"""
)

st.sidebar.markdown("---")

st.sidebar.success("Developed using ❤️ Streamlit")

# -----------------------------------------
# Multi-language Dictionary
# -----------------------------------------

translations = {

"English":{

"title":"❤️ AI Heart Disease Prediction & Health Advisor",

"subtitle":"Enter the patient's medical details to predict heart disease risk.",

"predict":"Predict",

"risk":"Heart Disease Risk",

"healthy":"No Heart Disease Detected",

"high":"High Risk of Heart Disease",

"details":"Patient Details"

},

"తెలుగు":{

"title":"❤️ AI గుండె వ్యాధి అంచనా వ్యవస్థ",

"subtitle":"రోగి వివరాలను నమోదు చేసి గుండె వ్యాధి ప్రమాదాన్ని తెలుసుకోండి.",

"predict":"అంచనా వేయండి",

"risk":"గుండె వ్యాధి ప్రమాదం",

"healthy":"గుండె వ్యాధి లేదు",

"high":"గుండె వ్యాధి ప్రమాదం ఎక్కువ",

"details":"రోగి వివరాలు"

},

"हिन्दी":{

"title":"❤️ हृदय रोग भविष्यवाणी प्रणाली",

"subtitle":"रोगी का विवरण दर्ज करें।",

"predict":"भविष्यवाणी करें",

"risk":"हृदय रोग जोखिम",

"healthy":"हृदय रोग नहीं",

"high":"हृदय रोग का उच्च जोखिम",

"details":"रोगी विवरण"

},

"தமிழ்":{

"title":"❤️ இதய நோய் கணிப்பு",

"subtitle":"நோயாளியின் விவரங்களை உள்ளிடவும்.",

"predict":"கணிக்கவும்",

"risk":"இதய நோய் அபாயம்",

"healthy":"இதய நோய் இல்லை",

"high":"இதய நோய் அபாயம் அதிகம்",

"details":"நோயாளி விவரங்கள்"

},

"ಕನ್ನಡ":{

"title":"❤️ ಹೃದಯ ರೋಗ ಮುನ್ಸೂಚನೆ",

"subtitle":"ರೋಗಿಯ ಮಾಹಿತಿಯನ್ನು ನಮೂದಿಸಿ.",

"predict":"ಭವಿಷ್ಯ ನುಡಿ",

"risk":"ಹೃದಯ ರೋಗದ ಅಪಾಯ",

"healthy":"ಹೃದಯ ರೋಗ ಇಲ್ಲ",

"high":"ಹೃದಯ ರೋಗದ ಅಪಾಯ ಹೆಚ್ಚು",

"details":"ರೋಗಿಯ ವಿವರಗಳು"

}

}

T = translations[language]

# -----------------------------------------
# Header
# -----------------------------------------

st.markdown(
f"<h1 class='title'>{T['title']}</h1>",
unsafe_allow_html=True
)

st.markdown(
f"<p class='subtitle'>{T['subtitle']}</p>",
unsafe_allow_html=True
)

st.markdown("---")

st.info(
"""
💡 This application uses a trained Random Forest Machine Learning model
to estimate the likelihood of heart disease based on the patient's clinical information.

⚠ This prediction is for educational purposes only and should not replace professional medical advice.
"""
)

st.markdown("---")
# ==========================================================
# PATIENT DETAILS
# ==========================================================

st.markdown(f"## 🩺 {T['details']}")

col1, col2, col3 = st.columns(3)

# -------------------------------
# Column 1
# -------------------------------
with col1:

    age = st.number_input(
        "Age (Years)",
        min_value=1,
        max_value=120,
        value=45,
        help="Enter patient's age."
    )

    sex = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    cp = st.selectbox(
        "Chest Pain Type",
        [
            "0 - Typical Angina",
            "1 - Atypical Angina",
            "2 - Non-anginal Pain",
            "3 - Asymptomatic"
        ]
    )

    trestbps = st.number_input(
        "Resting Blood Pressure (mm Hg)",
        min_value=80,
        max_value=250,
        value=120
    )

    chol = st.number_input(
        "Serum Cholesterol (mg/dl)",
        min_value=100,
        max_value=700,
        value=200
    )

# -------------------------------
# Column 2
# -------------------------------
with col2:

    fbs = st.selectbox(
        "Fasting Blood Sugar >120 mg/dl",
        [
            "No",
            "Yes"
        ]
    )

    restecg = st.selectbox(
        "Resting ECG Result",
        [
            "0 - Normal",
            "1 - ST-T Wave Abnormality",
            "2 - Left Ventricular Hypertrophy"
        ]
    )

    thalach = st.number_input(
        "Maximum Heart Rate Achieved",
        min_value=60,
        max_value=250,
        value=150
    )

    exang = st.selectbox(
        "Exercise Induced Angina",
        [
            "No",
            "Yes"
        ]
    )

# -------------------------------
# Column 3
# -------------------------------
with col3:

    oldpeak = st.number_input(
        "ST Depression (Oldpeak)",
        min_value=0.0,
        max_value=10.0,
        value=1.0,
        step=0.1
    )

    slope = st.selectbox(
        "Slope of Peak Exercise ST Segment",
        [
            "0 - Upsloping",
            "1 - Flat",
            "2 - Downsloping"
        ]
    )

    ca = st.selectbox(
        "Number of Major Vessels",
        [0,1,2,3,4]
    )

    thal = st.selectbox(
        "Thalassemia",
        [
            "0",
            "1",
            "2",
            "3"
        ]
    )

st.markdown("---")

# ==========================================================
# ENCODE USER INPUTS
# ==========================================================

sex = 1 if sex == "Male" else 0

cp = int(cp[0])

fbs = 1 if fbs == "Yes" else 0

restecg = int(restecg[0])

exang = 1 if exang == "Yes" else 0

slope = int(slope[0])

thal = int(thal)

# ==========================================================
# PREDICT BUTTON
# ==========================================================

predict = st.button(
    f"❤️ {T['predict']}",
    use_container_width=True
)

# ==========================================================
# PREDICTION
# ==========================================================

if predict:

    input_data = np.array([[
        age,
        sex,
        cp,
        trestbps,
        chol,
        fbs,
        restecg,
        thalach,
        exang,
        oldpeak,
        slope,
        ca,
        thal
    ]])

    prediction = model.predict(input_data)[0]

    # Probability
    probability = None

    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(input_data)[0][1]

    st.markdown("---")

    st.subheader("📊 Prediction Result")

    if prediction == 1:

        st.error("🔴 High Risk of Heart Disease")

    else:

        st.success("🟢 No Heart Disease Detected")

    # Probability

    if probability is not None:

        st.write(f"### ❤️ Prediction Confidence : **{probability*100:.2f}%**")

        st.progress(float(probability))

    # Save prediction for next section

    risk_prediction = prediction

    risk_probability = probability
    # ==========================================================
# PART 3 : RISK ANALYSIS & HEALTH SCORE
# ==========================================================

if predict:

    st.markdown("---")

    st.header("📊 Heart Health Analysis")

    # -----------------------------
    # Heart Health Score
    # -----------------------------

    if probability is not None:
        health_score = int((1 - probability) * 100)
    else:
        health_score = 100 if prediction == 0 else 40

    health_score = max(0, min(100, health_score))

    st.subheader("❤️ Heart Health Score")

    st.progress(health_score / 100)

    st.metric(
        label="Health Score",
        value=f"{health_score}/100"
    )

    # -----------------------------
    # Risk Level
    # -----------------------------

    if probability is not None:

        if probability < 0.30:

            st.success("🟢 LOW RISK")

        elif probability < 0.70:

            st.warning("🟡 MODERATE RISK")

        else:

            st.error("🔴 HIGH RISK")

    else:

        if prediction == 0:
            st.success("🟢 LOW RISK")
        else:
            st.error("🔴 HIGH RISK")

    st.markdown("---")

    # -----------------------------
    # Patient Summary
    # -----------------------------

    st.subheader("📋 Patient Summary")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.info(f"👤 Age : **{age} Years**")
        st.info(f"❤️ Blood Pressure : **{trestbps} mmHg**")

    with c2:
        st.info(f"🧪 Cholesterol : **{chol} mg/dl**")
        st.info(f"💓 Heart Rate : **{thalach} bpm**")

    with c3:
        st.info(f"🫀 Chest Pain Type : **{cp}**")
        st.info(f"🏃 Exercise Angina : **{'Yes' if exang==1 else 'No'}**")

    st.markdown("---")

    # -----------------------------
    # Health Alerts
    # -----------------------------

    st.subheader("⚠ Health Alerts")

    if trestbps >= 140:
        st.error("🔴 High Blood Pressure Detected")

    elif trestbps >= 120:
        st.warning("🟡 Blood Pressure Slightly Elevated")

    else:
        st.success("🟢 Blood Pressure is Normal")

    if chol >= 240:
        st.error("🔴 High Cholesterol")

    elif chol >= 200:
        st.warning("🟡 Borderline High Cholesterol")

    else:
        st.success("🟢 Cholesterol Level is Normal")

    if thalach < 100:
        st.warning("⚠ Maximum Heart Rate is Lower than Expected")

    st.markdown("---")

    # -----------------------------
    # Personalized Recommendations
    # -----------------------------

    st.header("💓 Personalized Recommendations")

    recommendations = []

    if trestbps >= 140:
        recommendations.append(
            "✔ Reduce salt intake and monitor your blood pressure regularly."
        )

    if chol >= 200:
        recommendations.append(
            "✔ Reduce oily and fried foods to lower cholesterol."
        )

    if exang == 1:
        recommendations.append(
            "✔ Avoid strenuous exercise without medical advice."
        )

    if age >= 50:
        recommendations.append(
            "✔ Schedule regular heart check-ups every 6–12 months."
        )

    if health_score < 60:
        recommendations.append(
            "✔ Consult a cardiologist for further evaluation."
        )

    if len(recommendations) == 0:
        recommendations.append(
            "✔ Great! Continue maintaining a healthy lifestyle."
        )

    for tip in recommendations:
        st.write(tip)

    st.markdown("---")

    # -----------------------------
    # Emergency Warning
    # -----------------------------

    if prediction == 1:

        st.error(
            """
### 🚑 Emergency Advice

If you experience any of the following symptoms:

• Severe Chest Pain

• Pain spreading to Left Arm or Jaw

• Difficulty Breathing

• Excessive Sweating

• Sudden Dizziness

👉 Please seek immediate medical attention.
"""
        )
# ==========================================================
# PART 4 : HEART CARE TIPS & REPORT
# ==========================================================

import pandas as pd

if predict:

    st.markdown("---")

    # =====================================================
    # DIET RECOMMENDATION
    # =====================================================

    st.header("🍎 Heart Healthy Diet")

    col1, col2 = st.columns(2)

    with col1:

        st.success("✅ Foods to Eat")

        st.markdown("""
- 🥬 Green Leafy Vegetables
- 🍎 Apples
- 🍊 Citrus Fruits
- 🥑 Avocados
- 🐟 Fish (Salmon, Tuna)
- 🌾 Whole Grains
- 🫘 Beans & Lentils
- 🥜 Almonds & Walnuts
- 🫒 Olive Oil
- 🥛 Low-fat Milk
""")

    with col2:

        st.error("❌ Foods to Avoid")

        st.markdown("""
- 🍟 Fried Foods
- 🍔 Fast Food
- 🍕 Pizza
- 🌭 Processed Meat
- 🧂 Excess Salt
- 🥤 Soft Drinks
- 🍰 Cakes
- 🍩 Donuts
- 🍫 Excess Sugar
- 🍗 Deep Fried Chicken
""")

    st.markdown("---")

    # =====================================================
    # EXERCISE PLAN
    # =====================================================

    st.header("🏃 Weekly Exercise Plan")

    exercise = pd.DataFrame({
        "Day":[
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ],
        "Exercise":[
            "30 min Walking",
            "Cycling",
            "Yoga",
            "Brisk Walking",
            "Swimming",
            "Stretching",
            "Light Jogging"
        ]
    })

    st.table(exercise)

    st.markdown("---")

    # =====================================================
    # DAILY HEART CARE TIPS
    # =====================================================

    st.header("❤️ Daily Heart Care Tips")

    tips = [

        "🚶 Walk at least 30 minutes every day.",

        "🥗 Eat more fruits and vegetables.",

        "💧 Drink 2-3 litres of water daily.",

        "😴 Sleep 7-8 hours every night.",

        "🧘 Practice Yoga or Meditation.",

        "🚭 Avoid Smoking.",

        "🍺 Limit Alcohol Consumption.",

        "🩺 Get Regular Health Checkups.",

        "⚖ Maintain Healthy Body Weight.",

        "😊 Reduce Stress and Stay Positive."

    ]

    for tip in tips:
        st.write(tip)

    st.markdown("---")

    # =====================================================
    # ABOUT HEART DISEASE
    # =====================================================

    st.header("📚 About Heart Disease")

    with st.expander("❤️ What is Heart Disease?"):

        st.write("""
Heart disease refers to various conditions that affect the heart such as coronary artery disease,
heart attack, arrhythmia, and heart failure.

Early diagnosis and healthy lifestyle changes can significantly reduce the risk.
""")

    with st.expander("⚠ Common Symptoms"):

        st.write("""

✔ Chest Pain

✔ Shortness of Breath

✔ Fatigue

✔ Pain in Neck or Jaw

✔ Irregular Heartbeat

✔ Dizziness

""")

    with st.expander("🛡 Prevention"):

        st.write("""

✔ Exercise Daily

✔ Healthy Diet

✔ Avoid Smoking

✔ Reduce Stress

✔ Maintain Healthy Weight

✔ Control Blood Pressure

✔ Control Cholesterol

""")

    st.markdown("---")

    # =====================================================
    # LIFESTYLE SCORE
    # =====================================================

    st.header("🌿 Lifestyle Checklist")

    lifestyle = {

        "🚶 Exercise Daily": False,

        "🥗 Healthy Diet": False,

        "😴 7-8 Hours Sleep": False,

        "💧 Drink Enough Water": False,

        "🚭 Non-Smoker": False

    }

    score = 0

    for item in lifestyle:

        if st.checkbox(item):

            score += 20

    st.write("### Lifestyle Score")

    st.progress(score/100)

    st.metric("Healthy Lifestyle Score", f"{score}/100")

    st.markdown("---")

    # =====================================================
    # DOWNLOAD REPORT
    # =====================================================

    st.header("📥 Download Prediction Report")

    report = pd.DataFrame({

        "Feature":[

            "Age",
            "Gender",
            "Blood Pressure",
            "Cholesterol",
            "Maximum Heart Rate",
            "Prediction"

        ],

        "Value":[

            age,
            "Male" if sex==1 else "Female",
            trestbps,
            chol,
            thalach,
            "Heart Disease" if prediction==1 else "Healthy"

        ]

    })

    csv = report.to_csv(index=False)

    st.download_button(

        "⬇ Download Report",

        csv,

        "Heart_Report.csv",

        "text/csv"

    )

    st.markdown("---")

    # =====================================================
    # FOOTER
    # =====================================================

    st.markdown("""
<hr>

<div style='text-align:center;'>

<h4>❤️ AI Heart Disease Prediction & Health Advisor</h4>

Developed using

<b>Python • Streamlit • Scikit-Learn • Random Forest</b>

<br><br>

⚠ <b>Disclaimer:</b>

This prediction is generated using a Machine Learning model
for educational purposes only.

Always consult a qualified medical professional
before making healthcare decisions.

<br><br>

© 2026 Heart Disease Prediction System

</div>

""", unsafe_allow_html=True)
