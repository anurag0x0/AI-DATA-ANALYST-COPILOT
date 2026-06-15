import streamlit as st

REQUIRED_MINIMUM = [
    "login_count",
    "time_spent",
    "last_active_days",
    "churn",
]


def validate_dataset(df):
    missing = [col for col in REQUIRED_MINIMUM if col not in df.columns]

    if missing:
        st.error(f"Dataset missing required columns: {missing}")
        st.info(
            "Minimum required columns: login_count, time_spent, "
            "last_active_days, churn"
        )
        st.stop()


import pandas as pd
from src.schema_engine import standardize_columns
from src.feature_builder import build_missing_features
from src.validators import validate_dataset


def load_universal_csv(uploaded_file):
    df = pd.read_csv(uploaded_file)
    df = standardize_columns(df)
    df = build_missing_features(df)
    validate_dataset(df)
    return df