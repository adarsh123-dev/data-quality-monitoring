import pandas as pd

def load_data():
    df = pd.read_csv("data/sales_data.csv")
    print("Data Loaded Successfully\n")
    print(df)
    return df

if __name__ == "__main__":
    load_data()