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