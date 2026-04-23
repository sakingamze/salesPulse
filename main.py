from src.analysis import stock_risk_insights
from src.analysis import stock_risk_analysis
from src.analysis import generate_insights
from src.analysis import segment_analysis
from src.data_loader import load_data
from src.analysis import prepare_data, city_product_analysis, campaign_analysis
from src.decision_engine import generate_decisions
from src.report import create_report, save_report
from src.visualization import plot_profit_by_city, plot_sales_by_product


def main():
    path = "data/sales.csv"

    # veri yükle
    df = load_data(path)

    # veri hazırla
    df = prepare_data(df)

    # grafikler
    plot_profit_by_city(df)
    plot_sales_by_product(df)

    # analiz
    grouped = city_product_analysis(df)

    # karar üret
    decisions = generate_decisions(grouped)

    # rapor
    report = create_report(decisions)

    print(report)
    save_report(report)

    # kampanya analizi
    campaign_result = campaign_analysis(df)

    print("\nKAMPANYA ANALIZI:\n")
    print(campaign_result)

    segment_result = segment_analysis(df)

    print("\nSEGMENT ANALIZI:\n")
    print(segment_result)


    insights = generate_insights(df)

    print("\nOTOMATIK IC GORULER:\n")

    for i in insights:
     print("-", i)

    risk_df = stock_risk_analysis(df)

    print("\nSTOK RISKI OLAN URUNLER:\n")
    print(risk_df)
    risk_insights = stock_risk_insights(risk_df)

    print("\nSTOK IC GORULERI:\n")

    for r in risk_insights:
     print("-", r)

if __name__ == "__main__":
    main() 
