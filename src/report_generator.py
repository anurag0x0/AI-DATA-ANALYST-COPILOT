import pandas as pd
from datetime import datetime


class ReportGenerator:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)

    def generate_report(self):
        churn_rate = round(self.df["churn"].mean() * 100, 2)
        high_risk = self.df[self.df["last_active_days"] > 15].shape[0]
        top_subscription = self.df["subscription"].value_counts().idxmax()

        low_login_users = self.df[self.df["login_count"] < 2].shape[0]
        inactive_users = self.df[self.df["last_active_days"] > 25].shape[0]

        report = f"""
AI DATA ANALYST COPILOT REPORT
Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

==================================================
📊 KPI SUMMARY
==================================================
Overall Churn Rate: {churn_rate}%
High Risk Users: {high_risk}
Top Subscription Plan: {top_subscription}

==================================================
🚨 ANOMALY REPORT
==================================================
Low Login Users: {low_login_users}
Inactive Users: {inactive_users}

==================================================
🧠 BUSINESS RECOMMENDATIONS
==================================================
1. Focus retention campaign on {top_subscription} users.
2. Re-engage {high_risk} inactive users with offers.
3. Investigate login drop users immediately.
4. Improve onboarding funnel to reduce churn.
"""
        return report

    def save_report(self, output_path="reports/business_report.txt"):
        report = self.generate_report()

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(report)

        print(f"✅ Report saved successfully at {output_path}")


if __name__ == "__main__":
    generator = ReportGenerator("data/processed/cleaned_customer_churn.csv")

    print(generator.generate_report())
    generator.save_report()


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