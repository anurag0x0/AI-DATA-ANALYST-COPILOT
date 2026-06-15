import pandas as pd


class InsightGenerator:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)

    def generate_insights(self):
        churn_rate = round(self.df["churn"].mean() * 100, 2)
        high_risk = self.df[self.df["last_active_days"] > 15].shape[0]
        top_subscription = self.df["subscription"].value_counts().idxmax()

        insights = []

        # churn insight
        if churn_rate > 60:
            insights.append(
                f"⚠️ Churn rate is critically high at {churn_rate}%, requiring urgent retention strategies."
            )
        else:
            insights.append(
                f"✅ Churn rate is stable at {churn_rate}%."
            )

        # risk users insight
        insights.append(
            f"🚨 There are {high_risk} high-risk inactive users who may churn soon."
        )

        # subscription insight
        insights.append(
            f"📦 {top_subscription} subscription has the largest user base and should be the main focus for engagement campaigns."
        )

        return insights


if __name__ == "__main__":
    generator = InsightGenerator("data/processed/cleaned_customer_churn.csv")

    print("🧠 AI BUSINESS INSIGHTS:\n")
    for insight in generator.generate_insights():
        print("-", insight)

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