
import streamlit as st
import pandas as pd
import joblib
import streamlit.components.v1 as components

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Heart Disease Predictor",
    page_icon="❤️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #07111f, #101e30, #071827);
    color: #eaf2f8;
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

h1, h2, h3 {
    color: #f1f7fc !important;
}

.hero {
    background: linear-gradient(120deg, #102d40, #123d4a);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #24566a;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 36px;
    margin-bottom: 8px;
}

.hero p {
    color: #a9c5d1;
    font-size: 15px;
}

.section {
    background: #112235;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #243d52;
    margin-bottom: 18px;
}

.metric-card {
    background: linear-gradient(145deg, #142c40, #102234);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #29485c;
    text-align: center;
}

.metric-title {
    color: #9ab5c5;
    font-size: 13px;
}

.metric-value {
    color: #40d9c1;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.stButton > button {
    width: 100%;
    height: 52px;
    border-radius: 12px;
    background: linear-gradient(90deg, #00bfa6, #00a6b7);
    color: white;
    font-size: 17px;
    font-weight: 700;
    border: none;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #00d6b5, #00bdd0);
    transform: translateY(-2px);
    color: white;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #172c40;
    border: 1px solid #35546b;
    border-radius: 9px;
}

label {
    color: #c9dce8 !important;
    font-weight: 500 !important;
}

div[data-testid="stSlider"] {
    padding-top: 8px;
}

.result {
    padding: 25px;
    border-radius: 16px;
    text-align: center;
    font-size: 20px;
    font-weight: 700;
    margin-top: 20px;
}

.safe {
    background: #103d35;
    border: 1px solid #18b99b;
    color: #56e6c5;
}

.danger {
    background: #461f2b;
    border: 1px solid #ed536b;
    color: #ff8292;
}

.footer {
    text-align: center;
    color: #7894a7;
    padding: 25px;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD MODEL ----------------
model = joblib.load("KNN_heart.pkl")
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("columns.pkl")


# ---------------- HERO SECTION ----------------
st.markdown("""
<div class="hero">
    <h1>❤️ Heart Disease Predictor</h1>
    <p>AI-powered cardiovascular risk assessment dashboard</p>
    <p>Enter your health parameters below to generate a prediction.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- ANIMATED HEARTBEAT ----------------
components.html("""
<div style="background:#102638; border-radius:15px; padding:12px;
border:1px solid #24485b;">
<svg viewBox="0 0 900 110" width="100%" height="100">
<defs>
    <filter id="glow">
        <feGaussianBlur stdDeviation="3" result="blur"/>
        <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
        </feMerge>
    </filter>
</defs>

<path d="M0 55 H250 L270 55 L290 20 L315 90
L340 5 L365 75 L385 55 H900"
stroke="#20ddbd" stroke-width="3" fill="none"
filter="url(#glow)">
    <animate attributeName="stroke-dasharray"
    values="0,1200;1200,0" dur="3s" repeatCount="indefinite"/>
</path>

<text x="15" y="20" fill="#8baebe" font-size="12">
LIVE ECG MONITOR
</text>
<text x="885" y="20" fill="#20ddbd" font-size="12" text-anchor="end">
HEART MONITOR
</text>
</svg>
</div>
""", height=115)


# ---------------- VITALS HEADER ----------------
st.markdown("### 🩺 Patient Health Assessment")
st.caption("Provide the following information for your assessment.")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">AI MODEL</div>
        <div class="metric-value">KNN</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">ASSESSMENT</div>
        <div class="metric-value">HEART</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">SYSTEM</div>
        <div class="metric-value">READY</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")


# ---------------- INPUT SECTION ----------------
st.markdown("### 👤 Personal Information")

with st.container():
    c1, c2 = st.columns(2)

    with c1:
        age = st.slider("Age", 18, 100, 40)

    with c2:
        sex = st.selectbox("Sex", ["M", "F"])


st.markdown("### ❤️ Cardiovascular Parameters")

c1, c2 = st.columns(2)

with c1:
    chest_pain = st.selectbox(
        "Chest Pain Type",
        ["ATA", "NAP", "TA", "ASY"]
    )

    resting_bp = st.number_input(
        "Resting Blood Pressure (mm Hg)",
        80, 200, 120
    )

    cholesterol = st.number_input(
        "Cholesterol (mg/dL)",
        100, 600, 200
    )

    fasting_bs = st.selectbox(
        "Fasting Blood Sugar > 120 mg/dL",
        [0, 1]
    )

with c2:
    resting_ecg = st.selectbox(
        "Resting ECG",
        ["Normal", "ST", "LVH"]
    )

    max_hr = st.slider(
        "Maximum Heart Rate",
        60, 220, 150
    )

    exercise_angina = st.selectbox(
        "Exercise-Induced Angina",
        ["Y", "N"]
    )

    oldpeak = st.slider(
        "Oldpeak (ST Depression)",
        0.0, 6.0, 1.0
    )

st.markdown("### 📊 ECG Analysis")

st.selectbox(
    "ST Slope",
    ["Up", "Flat", "Down"],
    key="st_slope"
)

st.write("")


# ---------------- VITALS PREVIEW ----------------
st.markdown("### 📈 Your Input Summary")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">AGE</div>
        <div class="metric-value">{age} yrs</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">RESTING BP</div>
        <div class="metric-value">{resting_bp}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-title">MAX HEART RATE</div>
        <div class="metric-value">{max_hr}</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")


# ---------------- PREDICTION ----------------
st.markdown("### 🔍 Generate Prediction")

if st.button("❤️ Analyze Heart Health"):

    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina_' + exercise_angina: 1,
        'ST_Slope_' + st.session_state.st_slope: 1
    }

    input_df = pd.DataFrame([raw_input])

    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[expected_columns]

    scaled_input = scaler.transform(input_df)

    prediction = model.predict(scaled_input)[0]

    st.markdown("---")
    st.markdown("### 🧬 Prediction Results")

    if prediction == 1:
        st.markdown("""
        <div class="result danger">
            ⚠️ Higher Risk Classification
            <p style="font-size:14px;font-weight:400;">
            The model has classified this input as higher risk.
            Please consult a qualified healthcare professional.
            </p>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="result safe">
            ✅ Lower Risk Classification
            <p style="font-size:14px;font-weight:400;">
            The model has classified this input as lower risk.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "This is an educational machine-learning prediction, "
        "not a medical diagnosis or a substitute for professional evaluation."
    )


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    HEART DISEASE PREDICTION SYSTEM<br>
    Built with ❤️ using Python, Streamlit & Machine Learning<br>
    Developed by Ved
</div>
""", unsafe_allow_html=True)
