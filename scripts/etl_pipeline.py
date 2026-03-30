import pandas as pd

# 🔹 Extract
def extract():
    df = pd.read_csv("data/sales_data.csv")
    print("✅ Data Extracted\n")
    print(df)
    return df

# 🔹 Transform
def transform(df):
    print("\n🔄 Cleaning Data...\n")

    # 1. Remove duplicates
    df = df.drop_duplicates()

    # 2. Handle NULL values
    df['amount'] = df['amount'].fillna(0)
    df['order_date'] = df['order_date'].fillna("2024-01-01")

    print("✅ Cleaned Data\n")
    print(df)

    return df

# 🔹 Load
def load(df):
    df.to_csv("data/cleaned_sales_data.csv", index=False)
    print("\n✅ Data Loaded (saved as cleaned_sales_data.csv)")

# 🔹 Main Pipeline
def run_pipeline():
    df = extract()
    df = transform(df)
    load(df)

if __name__ == "__main__":
    run_pipeline()