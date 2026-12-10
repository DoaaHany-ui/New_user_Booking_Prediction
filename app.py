from datetime import date
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title = "Booking Prediction",page_icon ="✈️")
st.title(":blue-background[✈️ Booking Prediction]")
st.caption("Will this new user book a trip? 🌍")
st.divider()
@st.cache_resource
def load_model():
    return joblib.load("Modeling Results/best_3class_booking_model.joblib")

model = load_model()

# ---------- User ----------
with st.container(border=True):
    st.subheader("👤 User Info", divider="red")
    col1, col2, col3 = st.columns(3)
    with col1:
            gender = st.selectbox("Gender", ["FEMALE", "MALE", "-unknown-"])
    with col2:
        age = st.slider("Age", min_value=18, max_value=100, value=30)
    with col3:
        names = {"en": "English", "fr": "French", "es": "Spanish", "tr": "Turkish"}
        language = st.selectbox("Language", list(names), format_func=names.get)

# ---------- Signup ----------
with st.container(border=True):
    st.subheader("📝 Signup", divider="red")
    col4, col5 = st.columns(2)
    with col4:
        signup_method = st.selectbox("Signup method", ["basic", "facebook", "google"])
    with col5:
        signup_app = st.selectbox("Signup app", ["Web", "iOS", "Android", "Moweb"])
    col6, col7 = st.columns(2)
    with col6:
        first_visit = st.date_input("First visit", value=date(2014, 1, 1))
    with col7:
        created = st.date_input("Account created", value=date(2014, 1, 2))
    
# ---------- Device ----------
with st.container(border=True):
    st.subheader("💻 Device", divider="red")
    col8, col9 = st.columns(2)
    with col8:
        device = st.selectbox("Device type", ["Mac Desktop", "Windows Desktop", "iPhone",
                            "iPad", "Android Phone", "Other/Unknown"])
    with col9:
        browser = st.selectbox("Browser", ["Chrome", "Safari", "Firefox",
                            "Mobile Safari", "IE", "-unknown-"])

# ---------- Marketing ----------
with st.container(border=True):

    st.subheader("📣 Marketing", divider="red")
    channel = st.selectbox("Channel", ["direct", "sem-brand", "sem-non-brand", "seo", "other"])
    provider = st.selectbox("Provider", ["direct", "google", "bing", "facebook", "other"])
    tracked = st.selectbox("First tracked", ["untracked", "linked", "omg", "tracked-other"])
    signup_flow = st.selectbox("Signup flow", [0, 1, 2, 3, 12, 23, 24, 25])
if created < first_visit:
    st.error("⚠️ Account date must be after the first visit date.")
    st.stop()
# ---------- Prediction ----------
data = pd.DataFrame([{
    "gender": gender, "age": age, "language": language,
    "signup_method": signup_method, "signup_app": signup_app,
    "signup_flow": signup_flow, "first_device_type": device,
    "first_browser": browser, "affiliate_channel": channel,
    "affiliate_provider": provider, "first_affiliate_tracked": tracked,
    "age_is_missing": 0, "dac_year": created.year,
    "dac_month": created.month, "dac_dayofweek": created.weekday(),
    "days_active_before_signup": (created - first_visit).days,
}])

data["age_group"] = pd.cut(
    data["age"], bins=[0, 18, 25, 35, 45, 55, 120],
    labels=["Under_18", "18_25", "26_35", "36_45", "46_55", "55_plus"],
    include_lowest=True).astype("object")
data["dac_month_sin"] = np.sin(2 * np.pi * data["dac_month"] / 12)
data["dac_month_cos"] = np.cos(2 * np.pi * data["dac_month"] / 12)
data["device_app"] = data["first_device_type"] + "_" + data["signup_app"]

result = model.predict(data)[0]
st.success(f"Prediction: {result}")

# نسبة كل فئة
probs = model.predict_proba(data)[0]
for name, p in zip(model.classes_, probs):
    st.progress(float(p), text=f"{name}: {p:.0%}")
if result == "NDF":
    st.info("💡 Our Tip: send this user a welcome offer.")
elif result == "US":
    st.info("💡 Our Tip:  Show this user US destinations.")
else:
    st.info("💡 Our Tip: 🌍 Show this user international destinations.")
st.caption("This is an estimate. The model's accuracy is moderate.")

