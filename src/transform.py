
import pandas as pd


def transform_data(df):

    print("\nSTARTING DATA TRANSFORMATION")

    # 1. Make a copy of the original data
    df = df.copy()

    # 2. Remove duplicate transactions
    df = df.drop_duplicates(
        subset=["transaction_id"],
        keep="first"
    )

    # 3. Convert date column to datetime
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    # 4. Convert numeric columns to numbers
    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["unit_price"] = pd.to_numeric(
        df["unit_price"],
        errors="coerce"
    )

    # 5. Replace missing prices with category average
    category_average = df.groupby("category")["unit_price"].transform("mean")

    df["unit_price"] = df["unit_price"].fillna(category_average)

    # 6. Remove records with invalid values
    df = df.dropna(
        subset=[
            "transaction_id",
            "date",
            "product",
            "category",
            "quantity",
            "unit_price"
        ]
    )

    df = df[
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ]

    # 7. Calculate transaction revenue
    df["revenue"] = df["quantity"] * df["unit_price"]

    # 8. Reset row numbering
    df = df.reset_index(drop=True)

    print("\nTRANSFORMATION COMPLETED")

    print(df)

    print("\nDATA QUALITY REPORT")
    print("Total records:", len(df))
    print("Duplicate IDs:", df["transaction_id"].duplicated().sum())
    print("Missing values:", df.isnull().sum().sum())

    return df
