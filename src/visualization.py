import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def plot_profit_by_city(df):
    grouped = df.groupby("city")["profit"].sum()

    plt.figure()
    grouped.plot(kind="bar")
    plt.title("Sehir Bazli Toplam Kar")
    plt.xlabel("Sehir")
    plt.ylabel("Kar")

    Path("output").mkdir(exist_ok=True)
    plt.savefig("output/profit_by_city.png")
    plt.close()


def plot_sales_by_product(df):
    grouped = df.groupby("product")["quantity"].sum()

    plt.figure()
    grouped.plot(kind="bar")
    plt.title("Urun Bazli Satis")
    plt.xlabel("Urun")
    plt.ylabel("Adet")

    Path("output").mkdir(exist_ok=True)
    plt.savefig("output/sales_by_product.png")
    plt.close() 