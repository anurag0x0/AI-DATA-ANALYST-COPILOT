import pandas as pd


class SQLGenerator:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = pd.read_csv(file_path)

    def generate_sql(self, question: str):
        question = question.lower()

        if "churn by subscription" in question:
            return """
SELECT subscription,
       COUNT(*) AS total_users,
       SUM(churn) AS churned_users,
       ROUND(AVG(churn) * 100, 2) AS churn_rate
FROM customer_churn
GROUP BY subscription;
"""

        elif "average time spent" in question:
            return """
SELECT AVG(time_spent) AS avg_time_spent
FROM customer_churn;
"""

        else:
            return "-- Query not supported yet"

    def run_query_logic(self, question: str):
        sql = self.generate_sql(question)
        print("\n🧠 Generated SQL Query:")
        print(sql)

        if "churn by subscription" in question.lower():
            result = (
                self.df.groupby("subscription")
                .agg(
                    total_users=("user_id", "count"),
                    churned_users=("churn", "sum"),
                    churn_rate=("churn", lambda x: round(x.mean() * 100, 2))
                )
                .reset_index()
            )
            return result

        elif "average time spent" in question.lower():
            return self.df["time_spent"].mean()

        return None


if __name__ == "__main__":
    sql_engine = SQLGenerator("data/processed/cleaned_customer_churn.csv")

    question = "Show churn by subscription"
    result = sql_engine.run_query_logic(question)

    print("\n📊 Query Result:")
    print(result)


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