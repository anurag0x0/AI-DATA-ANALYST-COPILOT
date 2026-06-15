import pandas as pd


class AnomalyDetector:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)

    def detect_anomalies(self):
        anomalies = {}

        # low login users
        low_login = self.df[self.df["login_count"] < 2]
        anomalies["low_login_users"] = low_login.shape[0]

        # very high inactive users
        high_inactive = self.df[self.df["last_active_days"] > 25]
        anomalies["inactive_users"] = high_inactive.shape[0]

        # unusual time spent outliers
        avg_time = self.df["time_spent"].mean()
        std_time = self.df["time_spent"].std()

        outliers = self.df[
            self.df["time_spent"] > avg_time + (2 * std_time)
        ]
        anomalies["time_spent_outliers"] = outliers.shape[0]

        return anomalies


if __name__ == "__main__":
    detector = AnomalyDetector("data/processed/cleaned_customer_churn.csv")

    results = detector.detect_anomalies()

    print("🚨 ANOMALY DETECTION REPORT\n")
    for key, value in results.items():
        print(f"{key}: {value}")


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