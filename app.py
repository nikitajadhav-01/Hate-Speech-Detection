
import streamlit as st
import joblib
import numpy as np
from tensorflow.keras.models import load_model

# Page Configuration
st.set_page_config(
    page_title="Hate Speech Detection",
    page_icon="🛡️",
    layout="wide"
)

# Load Saved Models
@st.cache_resource
def load_artifacts():
    model = load_model("hate_speech_cnn_model.keras")
    tfidf = joblib.load("tfidf_vectorizer.pkl")
    label_encoder = joblib.load("label_encoder.pkl")
    return model, tfidf, label_encoder

model, tfidf, label_encoder = load_artifacts()

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #202b40);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #60a5fa;
    padding: 20px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
    margin-bottom: 30px;
}

.result-card {
    background: #263449;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    margin-top: 20px;
    border: 1px solid #475569;
}

.stButton > button {
    background: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    width: 100%;
    height: 45px;
    font-size: 17px;
}

.stButton > button:hover {
    background: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Dashboard Header
st.markdown(
    '<div class="main-title">🛡️ Hate Speech Detection</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Tweet Classification Using Deep Learning</div>',
    unsafe_allow_html=True
)

# Tweet Input
st.markdown("### Enter Your Tweet")

tweet = st.text_area(
    "Tweet",
    placeholder="Type your tweet here...",
    height=150,
    label_visibility="collapsed"
)

# Prediction
if st.button("🔍 Analyze Tweet"):

    if tweet.strip():

        tweet_tfidf = tfidf.transform([tweet])

        prediction = model.predict(
            tweet_tfidf,
            verbose=0
        )

        predicted_class = np.argmax(
            prediction,
            axis=1
        )

        result = label_encoder.inverse_transform(
            predicted_class
        )[0]

        confidence = float(
            np.max(prediction)
        ) * 100

        # Display Actual Category
        if result == 0:
            label = "Hate Speech / Offensive Language"
        else:
            label = "Neither / Non-Hate Speech"

        st.markdown(
            f"""
            <div class="result-card">
                <h2>Prediction Result</h2>
                <h1>{label}</h1>
                <h3>Confidence: {confidence:.2f}%</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("Please enter a tweet.")

# Footer
st.markdown("---")

st.markdown(
    "<center>Hate Speech Detection | Deep Learning Project</center>",
    unsafe_allow_html=True
)

