import pandas as pd


class DataCleaner:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_data(self):
        self.df = pd.read_csv(self.file_path)
        print("✅ Dataset loaded successfully")
        return self.df

    def clean_data(self):
        # remove duplicate rows
        self.df.drop_duplicates(inplace=True)

        # fill missing values
        self.df.fillna(method="ffill", inplace=True)

        # convert date columns automatically
        for col in self.df.columns:
            if "date" in col.lower():
                self.df[col] = pd.to_datetime(self.df[col], errors="coerce")

        print("✅ Data cleaned successfully")
        return self.df

    def data_summary(self):
        print("\n📊 Data Summary")
        print(self.df.info())
        print(self.df.describe(include="all"))

    def save_cleaned_data(self, output_path):
        self.df.to_csv(output_path, index=False)
        print(f"✅ Cleaned data saved at {output_path}")


if __name__ == "__main__":
    cleaner = DataCleaner("data/raw/customer_churn.csv")
    cleaner.load_data()
    cleaner.clean_data()
    cleaner.data_summary()
    cleaner.save_cleaned_data("data/processed/cleaned_customer_churn.csv")