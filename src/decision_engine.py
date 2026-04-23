def generate_decisions(grouped):
    decisions = []

    for _, row in grouped.iterrows():
        city = row["city"]
        product = row["product"]
        quantity = row["quantity"]
        profit = row["profit"]
        margin = row["margin"]

        # yüksek kar
        if profit > 10000:
            decisions.append(f"{city} - {product}: Yüksek kâr → stok artır")

        # çok satıyor ama düşük marj
        if quantity > 10 and margin < 0.2:
            decisions.append(f"{city} - {product}: Çok satıyor ama kâr düşük → fiyatı gözden geçir")

        # düşük satış
        if quantity < 3:
            decisions.append(f"{city} - {product}: Düşük satış → kampanya yap")

    return decisions