from src.data_loader import load_data
from src.analysis import prepare_data, city_product_analysis
from src.decision_engine import generate_decisions
from src.report import create_report, save_report


def main():
    path = "data/sales.csv"

    df = load_data(path)
    df = prepare_data(df)
    grouped = city_product_analysis(df)
    decisions = generate_decisions(grouped)
    report = create_report(decisions)

    print(report)
    save_report(report)


if __name__ == "__main__":
    main()
    