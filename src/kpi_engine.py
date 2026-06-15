import pandas as pd


class KPIEngine:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)

    def overall_churn_rate(self):
        churn_rate = round(self.df["churn"].mean() * 100, 2)
        return churn_rate

    def avg_time_spent(self):
        return round(self.df["time_spent"].mean(), 2)

    def total_users(self):
        return self.df["user_id"].nunique()

    def subscription_distribution(self):
        return self.df["subscription"].value_counts()

    def high_risk_users(self):
        return self.df[self.df["last_active_days"] > 15].shape[0]


if __name__ == "__main__":
    kpi = KPIEngine("data/processed/cleaned_customer_churn.csv")

    print("📊 Overall Churn Rate:", kpi.overall_churn_rate(), "%")
    print("⏱️ Avg Time Spent:", kpi.avg_time_spent())
    print("👥 Total Users:", kpi.total_users())
    print("⚠️ High Risk Users:", kpi.high_risk_users())

    print("\n📦 Subscription Distribution:")
    print(kpi.subscription_distribution())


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