import pandas as pd

def prepare_data(df):
    df["date"] = pd.to_datetime(df["date"])

    df["revenue"] = df["price"] * df["quantity"]
    df["profit"] = (df["price"] - df["cost"]) * df["quantity"]
    df["margin"] = (df["price"] - df["cost"]) / df["price"]

    return df


def city_product_analysis(df):
    grouped = df.groupby(["city", "product"]).agg({
        "quantity": "sum",
        "revenue": "sum",
        "profit": "sum",
        "margin": "mean"
    }).reset_index()

    return grouped