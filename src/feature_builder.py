import pandas as pd


def build_missing_features(df: pd.DataFrame) -> pd.DataFrame:
    # create safe defaults if columns missing
    if "subscription" not in df.columns:
        df["subscription"] = "Unknown"

    if "support_tickets" not in df.columns:
        df["support_tickets"] = 0

    if "monthly_charges" not in df.columns:
        mapping = {"Free": 0, "Basic": 299, "Premium": 699, "Unknown": 0}
        df["monthly_charges"] = df["subscription"].map(mapping).fillna(0)

    if "tenure_months" not in df.columns:
        df["tenure_months"] = 12

    return df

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