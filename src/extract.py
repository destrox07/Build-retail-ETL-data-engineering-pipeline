import pandas as pd

def extract_data():

    file_path = "data/raw/sales.csv"

    df = pd.read_csv(file_path)

    print("DATA EXTRACTED SUCCESSFULLY")

    print(df.head())

    print("\nDataset information:")
    print(df.info())

    return df
