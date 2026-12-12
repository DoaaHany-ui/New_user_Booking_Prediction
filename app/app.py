
from datetime import date
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Booking Prediction",
    page_icon="✈️",
    layout="wide"
)


# Load model and training data
@st.cache_resource
def load_model():
    return joblib.load(
        BASE_DIR / "Modeling Results" / "best_3class_booking_model.joblib"
    )


@st.cache_data
def load_data():
    return pd.read_csv(
        BASE_DIR / "Cleaned Data" / "train_cleaned.csv"
    )


model = load_model()
df = load_data()


# Sidebar
with st.sidebar:
    st.title("✈️ Booking AI")
    st.write("Machine Learning Project")
    st.divider()
    st.write("**How to use**")
    st.write("1. Enter the user details")
    st.write("2. Read the result")


def options(column):
    """The same values the model was trained on, most common first."""
    return df[column].value_counts().index.tolist()


def section(title):
    """One style for all section titles."""
    st.markdown(
        f"""
        <div style="border-left:6px solid #1E88E5; background:#EEF5FC; color:#0F2C59;
                    padding:10px 16px; border-radius:10px; font-size:20px;
                    font-weight:600; margin-bottom:14px;">
            {title}
        </div>
        """,
        unsafe_allow_html=True,
    )


# Header
st.markdown(
    """
    <div style="background:linear-gradient(90deg, #0F2C59, #1E88E5); color:white;
                padding:28px; border-radius:20px; text-align:center; margin-bottom:20px;">
        <div style="font-size:34px; font-weight:bold;">✈️ New User Booking Prediction</div>
        <div style="font-size:17px; opacity:0.85;">
            Will a new user book a trip, and where?
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


predict_tab, performance_tab, about_tab = st.tabs(
    ["🔮 Prediction", "📈 Model Performance", "ℹ️ About"]
)


# Model Performance
with performance_tab:
    try:
        results = pd.read_csv(
            BASE_DIR / "Modeling Results" / "final_test_results.csv"
        ).iloc[0]

        per_class = pd.read_csv(
            BASE_DIR / "Modeling Results" / "final_test_per_class_metrics.csv"
        )

    except FileNotFoundError:
        st.info("Run the whole notebook to create the results files.")

    else:
        section(f"Model: {results['Model']}")

        col1, col2, col3 = st.columns(3)

        col1.metric("Accuracy", f"{results['Test_Accuracy']:.1%}", border=True)
        col2.metric("Weighted F1", f"{results['Test_Weighted_F1']:.2f}", border=True)
        col3.metric("Macro F1", f"{results['Test_Macro_F1']:.2f}", border=True)

        section("Results for each class")
        st.dataframe(per_class, hide_index=True)


# About
with about_tab:
    section("About this project")

    st.write(
        "The model uses signup information to predict a new user's first booking."
    )

    st.markdown(
        "- **No booking:** the user does not book\n"
        "- **US:** the user books inside the US\n"
        "- **Outside US:** the user books in another country"
    )

    st.metric("Users in the dataset", f"{len(df):,}", border=True)


# Prediction Page
inputs, output = predict_tab.columns([2, 1], gap="large")


# Inputs
with inputs:
    with st.container(border=True):
        section("👤 User Information")

        col1, col2 = st.columns(2)

        gender = col1.selectbox("Gender", options("gender"))
        language = col2.selectbox("Language", options("language"))

        age_unknown = st.checkbox("Age unknown")
        age = st.slider("Age", 18, 100, 30, disabled=age_unknown)


    with st.container(border=True):
        section("📝 Signup Details")

        col1, col2 = st.columns(2)

        signup_method = col1.selectbox("Method", options("signup_method"))
        signup_app = col2.selectbox("App", options("signup_app"))

        last_year = int(df["dac_year"].max())

        first_visit = col1.date_input(
            "First visit",
            date(last_year, 1, 1),
            min_value=date(int(df["tfa_year"].min()), 1, 1),
            max_value=date(last_year, 12, 31),
        )

        created = col2.date_input(
            "Account created",
            date(last_year, 1, 1),
            min_value=date(int(df["dac_year"].min()), 1, 1),
            max_value=date(last_year, 12, 31),
        )


    with st.container(border=True):
        section("💻 Device and Browser")

        col1, col2 = st.columns(2)

        device = col1.selectbox("Device type", options("first_device_type"))
        browser = col2.selectbox("Browser", options("first_browser"))


# Prediction
with output:
    with st.container(border=True):
        section("📊 Prediction Result")

        if created < first_visit:
            st.error("Account date must be on or after the first visit date.")
            st.stop()

        data = pd.DataFrame([{
            "gender": gender,
            "age": np.nan if age_unknown else float(age),
            "age_is_missing": int(age_unknown),
            "language": language,
            "signup_method": signup_method,
            "signup_app": signup_app,
            "first_device_type": device,
            "first_browser": browser,

            # Marketing fields are fixed to default values
            "affiliate_channel": "direct",
            "affiliate_provider": "direct",
            "first_affiliate_tracked": "untracked",
            "signup_flow": 0,

            "dac_year": created.year,
            "dac_month": created.month,
            "dac_dayofweek": created.weekday(),
            "days_active_before_signup": (created - first_visit).days,
        }])


        # Same extra columns as the notebook
        data["age_group"] = pd.cut(
            data["age"],
            bins=[0, 18, 25, 35, 45, 55, 120],
            labels=["Under_18", "18_25", "26_35", "36_45", "46_55", "55_plus"],
            include_lowest=True,
        ).astype("object")

        data["dac_month_sin"] = np.sin(
            2 * np.pi * data["dac_month"] / 12
        )

        data["dac_month_cos"] = np.cos(
            2 * np.pi * data["dac_month"] / 12
        )

        data["device_app"] = (
            data["first_device_type"] + "_" + data["signup_app"]
        )


        labels = {
            "NDF": "No booking",
            "US": "Book in US",
            "Outside_US": "Book outside US"
        }

        probs = model.predict_proba(data)[0]
        result = model.classes_[probs.argmax()]

        st.success(f"Most likely: **{labels[result]}**")

        for name, p in zip(model.classes_, probs):
            st.progress(
                float(p),
                text=f"{labels[name]}: {p:.0%}"
            )

        st.caption(
            "This is an estimate. The model's accuracy is moderate."
        )


# Footer
st.divider()
st.caption("New User Booking Prediction | Built with Streamlit")
