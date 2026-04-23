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


def campaign_analysis(df):
    result = df.groupby("is_campaign")["quantity"].mean()
    return result 

def segment_analysis(df):
    result = df.groupby("price_segment").agg({
        "quantity": "mean",
        "profit": "mean"
    })
    return result


def generate_insights(df):
    insights = []

    campaign_result = df.groupby("is_campaign")["quantity"].mean()
    if True in campaign_result.index and False in campaign_result.index:
        if campaign_result[True] > campaign_result[False]:
            insights.append("Kampanyalı ürünler daha yüksek satış ortalamasına sahip. Kampanya stratejisi etkili görünüyor.")

    segment_result = df.groupby("price_segment").agg({
        "quantity": "mean",
        "profit": "mean"
    })

    if "Premium" in segment_result.index:
        premium_profit = segment_result.loc["Premium", "profit"]
        insights.append(f"Premium segment ortalama {premium_profit:.0f} kâr ile en değerli segmentlerden biri olabilir.")

    if "Ekonomik" in segment_result.index:
        ekonomik_quantity = segment_result.loc["Ekonomik", "quantity"]
        insights.append(f"Ekonomik segment ortalama {ekonomik_quantity:.1f} adet ile yüksek satış hacmi üretiyor.")

    if "Ekonomik" in segment_result.index and "Premium" in segment_result.index:
        if segment_result.loc["Ekonomik", "quantity"] > segment_result.loc["Premium", "quantity"]:
            insights.append("Satış hacmi ekonomik segmentte yoğunlaşıyor, ancak kârlılık premium segmentte toplanıyor.")

    return insights 

def stock_risk_analysis(df):
    df["stock_status"] = df.apply(
        lambda x: "RISK" if x["current_stock"] < x["min_stock"] else "OK",
        axis=1
    )

    risk_products = df[df["stock_status"] == "RISK"][
        ["city", "product", "current_stock", "min_stock"]
    ]

    return risk_products


def stock_risk_insights(risk_df):
    insights = []

    for _, row in risk_df.iterrows():
        city = row["city"]
        product = row["product"]
        current_stock = row["current_stock"]
        min_stock = row["min_stock"]

        insights.append(
            f"{city} - {product}: mevcut stok {current_stock}, minimum stok {min_stock}. Stok artırımı önerilir."
        )

    return insights 