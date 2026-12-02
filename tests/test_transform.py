import pandas as pd

from src.transform import transform_data


def test_transform_removes_duplicates():

    data = {
        "transaction_id": [1001, 1001, 1002],
        "date": ["2026-01-05", "2026-01-05", "2026-01-06"],
        "product": ["Laptop", "Laptop", "Mouse"],
        "category": ["Electronics", "Electronics", "Accessories"],
        "quantity": [2, 2, 5],
        "unit_price": [750, 750, 20]
    }

    df = pd.DataFrame(data)

    result = transform_data(df)

    assert len(result) == 2
    assert result["transaction_id"].is_unique


def test_transform_calculates_revenue():

    data = {
        "transaction_id": [1001],
        "date": ["2026-01-05"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "quantity": [2],
        "unit_price": [750]
    }

    df = pd.DataFrame(data)

    result = transform_data(df)

    assert result.iloc[0]["revenue"] == 1500
