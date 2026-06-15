import pandas as pd

COLUMN_SYNONYMS = {
    "subscription": ["subscription", "plan", "plan_type", "tier", "package"],
    "login_count": ["login_count", "logins", "login", "total_logins"],
    "time_spent": ["time_spent", "time_spent_mins", "usage_time", "minutes_spent"],
    "last_active_days": [
        "last_active_days",
        "inactive_days",
        "days_since_last_login",
        "recency_days",
    ],
    "support_tickets": ["support_tickets", "tickets", "complaints"],
    "monthly_charges": ["monthly_charges", "monthly_fee", "revenue", "charges"],
    "tenure_months": ["tenure_months", "tenure", "customer_age_months"],
    "churn": ["churn", "is_churned", "target", "label"],
}
def normalize_column_name(col: str) -> str:
    return col.strip().lower().replace(" ", "_")


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [normalize_column_name(c) for c in df.columns]

    rename_dict = {}
    for standard_col, aliases in COLUMN_SYNONYMS.items():
        alias_set = {normalize_column_name(a) for a in aliases}
        for col in df.columns:
            if col in alias_set:
                rename_dict[col] = standard_col
                break

    return df.rename(columns=rename_dict)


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