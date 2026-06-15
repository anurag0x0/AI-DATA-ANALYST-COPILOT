import duckdb
import pandas as pd


class DBManager:
    def __init__(self, db_path="database/customer_churn.duckdb"):
        self.conn = duckdb.connect(db_path)

    def load_csv_to_db(self, csv_path):
        df = pd.read_csv(csv_path)
        self.conn.execute("CREATE OR REPLACE TABLE churn_data AS SELECT * FROM df")
        return "✅ Data loaded into DuckDB"

    def get_data(self):
        return self.conn.execute("SELECT * FROM churn_data").df()

    def churn_by_plan(self):
        return self.conn.execute("""
            SELECT subscription,
                   ROUND(AVG(churn)*100,2) AS churn_rate
            FROM churn_data
            GROUP BY subscription
        """).df()
    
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