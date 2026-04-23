import streamlit as st
import pandas as pd

from src.data_loader import load_data
from src.analysis import (
    prepare_data,
    generate_insights,
    stock_risk_analysis,
    stock_risk_insights,
    segment_analysis,
    campaign_analysis,
)

st.set_page_config(
    page_title="SalesPulse",
    page_icon="SP",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #fcfcff 0%, #f7f8fc 100%);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1350px;
        }

        h1, h2, h3 {
            color: #2f3344;
            letter-spacing: -0.02em;
        }

        .hero-box {
            background: linear-gradient(135deg, #ffffff 0%, #f6f4ff 100%);
            border: 1px solid #ece9ff;
            border-radius: 24px;
            padding: 24px;
            box-shadow: 0 10px 30px rgba(70, 70, 120, 0.06);
            margin-bottom: 18px;
        }

        .hero-title {
            font-size: 2rem;
            font-weight: 700;
            color: #2f3344;
            margin-bottom: 6px;
        }

        .hero-subtitle {
            color: #6f7487;
            font-size: 1rem;
        }

        div[data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid #eceff7;
            padding: 16px 18px;
            border-radius: 18px;
            box-shadow: 0 8px 24px rgba(50, 50, 93, 0.05);
        }

        div[data-testid="stMetricLabel"] {
            color: #7b8190;
            font-weight: 600;
        }

        div[data-testid="stMetricValue"] {
            color: #2f3344;
        }

        .section-card {
            background: #ffffff;
            border: 1px solid #eceff7;
            border-radius: 22px;
            padding: 18px;
            box-shadow: 0 8px 24px rgba(50, 50, 93, 0.05);
            margin-bottom: 16px;
        }

        .summary-box {
            background: #f7f4ff;
            border: 1px solid #e7ddff;
            color: #4b3f72;
            border-radius: 16px;
            padding: 12px 14px;
            margin-bottom: 10px;
        }

        .insight-box {
            background: #f8fafc;
            border: 1px solid #e8edf5;
            color: #394150;
            border-radius: 14px;
            padding: 12px 14px;
            margin-bottom: 10px;
        }

        .risk-box {
            background: #fff7ed;
            border: 1px solid #fed7aa;
            color: #9a3412;
            border-radius: 14px;
            padding: 12px 14px;
            margin-bottom: 10px;
        }

        .chip {
            display: inline-block;
            background: #eef2ff;
            color: #4f46e5;
            padding: 6px 10px;
            border-radius: 999px;
            font-size: 0.85rem;
            margin-right: 8px;
            margin-bottom: 8px;
            border: 1px solid #e0e7ff;
        }

        .small-note {
            color: #7b8190;
            font-size: 0.92rem;
            margin-top: -4px;
            margin-bottom: 10px;
        }

        [data-testid="stSidebar"] {
            background: #ffffff;
            border-right: 1px solid #eceff7;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def get_data() -> pd.DataFrame:
    df = load_data("data/sales.csv")
    df = prepare_data(df)
    return df


def build_options(df: pd.DataFrame, column: str) -> list[str]:
    if column not in df.columns:
        return ["Hepsi"]
    values = sorted(df[column].dropna().astype(str).unique().tolist())
    return ["Hepsi"] + values


def apply_filter(df: pd.DataFrame, column: str, selected: str) -> pd.DataFrame:
    if column in df.columns and selected != "Hepsi":
        return df[df[column].astype(str) == selected]
    return df


df = get_data().copy()

st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">SalesPulse</div>
        <div class="hero-subtitle">
            Satış verilerinden içgörü, risk ve aksiyon önerileri üreten karar paneli
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("Filtreler")
st.sidebar.caption("Veriyi daraltarak belirli şehir, kategori, marka ve segmentleri inceleyebilirsin.")

selected_city = st.sidebar.selectbox("Şehir", build_options(df, "city"))
selected_category = st.sidebar.selectbox("Kategori", build_options(df, "category"))
selected_brand = st.sidebar.selectbox("Marka", build_options(df, "brand"))
selected_segment = st.sidebar.selectbox("Fiyat Segmenti", build_options(df, "price_segment"))
selected_season = st.sidebar.selectbox("Sezon", build_options(df, "season"))

campaign_option = st.sidebar.selectbox(
    "Kampanya Durumu",
    ["Hepsi", "Kampanyalı", "Kampanyasız"]
)

filtered_df = df.copy()
filtered_df = apply_filter(filtered_df, "city", selected_city)
filtered_df = apply_filter(filtered_df, "category", selected_category)
filtered_df = apply_filter(filtered_df, "brand", selected_brand)
filtered_df = apply_filter(filtered_df, "price_segment", selected_segment)
filtered_df = apply_filter(filtered_df, "season", selected_season)

if "is_campaign" in filtered_df.columns:
    if campaign_option == "Kampanyalı":
        filtered_df = filtered_df[filtered_df["is_campaign"] == True]
    elif campaign_option == "Kampanyasız":
        filtered_df = filtered_df[filtered_df["is_campaign"] == False]

if filtered_df.empty:
    st.warning("Seçtiğin filtrelerle eşleşen veri bulunamadı.")
    st.stop()

total_sales = int(filtered_df["quantity"].sum()) if "quantity" in filtered_df.columns else 0
total_profit = float(filtered_df["profit"].sum()) if "profit" in filtered_df.columns else 0
total_revenue = float(filtered_df["revenue"].sum()) if "revenue" in filtered_df.columns else 0
risk_count = (
    int((filtered_df["current_stock"] < filtered_df["min_stock"]).sum())
    if {"current_stock", "min_stock"}.issubset(filtered_df.columns)
    else 0
)

top_product = "-"
if {"product", "quantity"}.issubset(filtered_df.columns):
    product_summary = filtered_df.groupby("product", as_index=False)["quantity"].sum()
    if not product_summary.empty:
        top_product = product_summary.sort_values("quantity", ascending=False).iloc[0]["product"]

top_city = "-"
if {"city", "profit"}.issubset(filtered_df.columns):
    city_summary = filtered_df.groupby("city", as_index=False)["profit"].sum()
    if not city_summary.empty:
        top_city = city_summary.sort_values("profit", ascending=False).iloc[0]["city"]

m1, m2, m3, m4 = st.columns(4)
m1.metric("Toplam Satış", f"{total_sales:,}".replace(",", "."))
m2.metric("Toplam Kâr", f"{int(total_profit):,} ₺".replace(",", "."))
m3.metric("Toplam Gelir", f"{int(total_revenue):,} ₺".replace(",", "."))
m4.metric("Riskli Ürün", risk_count)

st.markdown(
    f"""
    <div class="small-note">
        <span class="chip">En çok satan: {top_product}</span>
        <span class="chip">Kâr lideri şehir: {top_city}</span>
        <span class="chip">Kayıt sayısı: {len(filtered_df)}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("### Yönetici Özeti")

executive_summary = []

if top_city != "-":
    executive_summary.append(f"En yüksek kârlılık şu anda {top_city} şehrinde yoğunlaşıyor.")

if top_product != "-":
    executive_summary.append(f"Satış hacmi açısından öne çıkan ürün: {top_product}.")

try:
    camp_result = campaign_analysis(filtered_df)
    if True in camp_result.index and False in camp_result.index:
        if camp_result[True] > camp_result[False]:
            executive_summary.append("Kampanyalı ürünler daha yüksek satış performansı gösteriyor.")
except Exception:
    pass

if risk_count > 0:
    executive_summary.append(f"{risk_count} kayıt için stok riski var. Operasyon tarafında hızlı aksiyon gerekli.")
else:
    executive_summary.append("Filtrelenen görünümde kritik stok riski görünmüyor.")

for item in executive_summary:
    st.markdown(f'<div class="summary-box">• {item}</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(
    ["Genel Görünüm", "İçgörüler", "Stok Riski", "Ham Veri"]
)

with tab1:
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Şehir Bazlı Kâr")
        if {"city", "profit"}.issubset(filtered_df.columns):
            city_profit = (
                filtered_df.groupby("city", as_index=False)["profit"]
                .sum()
                .sort_values("profit", ascending=False)
                .set_index("city")
            )
            st.bar_chart(city_profit)
        else:
            st.info("Şehir bazlı kâr verisi bulunamadı.")
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Ürün Bazlı Satış")
        if {"product", "quantity"}.issubset(filtered_df.columns):
            product_sales = (
                filtered_df.groupby("product", as_index=False)["quantity"]
                .sum()
                .sort_values("quantity", ascending=False)
                .head(10)
                .set_index("product")
            )
            st.bar_chart(product_sales)
        else:
            st.info("Ürün bazlı satış verisi bulunamadı.")
        st.markdown("</div>", unsafe_allow_html=True)

    c3, c4 = st.columns(2)

    with c3:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Segment Analizi")
        try:
            seg = segment_analysis(filtered_df)
            st.dataframe(seg, use_container_width=True)
        except Exception:
            st.info("Segment analizi üretilemedi.")
        st.markdown("</div>", unsafe_allow_html=True)

    with c4:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("Kampanya Analizi")
        try:
            camp = campaign_analysis(filtered_df)
            if isinstance(camp, pd.Series):
                st.dataframe(camp.to_frame(name="ortalama_adet"), use_container_width=True)
            else:
                st.dataframe(camp, use_container_width=True)
        except Exception:
            st.info("Kampanya analizi üretilemedi.")
        st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Otomatik İçgörüler")
    try:
        insights = generate_insights(filtered_df)
    except Exception:
        insights = []

    if insights:
        for item in insights:
            st.markdown(f'<div class="insight-box">• {item}</div>', unsafe_allow_html=True)
    else:
        st.info("Bu filtrelerle üretilecek içgörü bulunamadı.")
    st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Stok Riski Olan Ürünler")

    try:
        risk_df = stock_risk_analysis(filtered_df)
    except Exception:
        risk_df = pd.DataFrame()

    if not risk_df.empty:
        st.dataframe(risk_df, use_container_width=True)

        st.markdown("#### Aksiyon Önerileri")
        try:
            risk_insights = stock_risk_insights(risk_df)
        except Exception:
            risk_insights = []

        if risk_insights:
            for item in risk_insights:
                st.markdown(f'<div class="risk-box">• {item}</div>', unsafe_allow_html=True)
    else:
        st.success("Seçilen görünümde kritik stok riski bulunmuyor.")

    st.markdown("</div>", unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Filtrelenmiş Veri")

    display_columns = [
        col for col in [
            "date",
            "city",
            "category",
            "sub_category",
            "brand",
            "product",
            "price_segment",
            "quantity",
            "price",
            "cost",
            "revenue",
            "profit",
            "current_stock",
            "min_stock",
            "is_campaign",
            "season",
        ] if col in filtered_df.columns
    ]

    st.dataframe(filtered_df[display_columns], use_container_width=True)

    csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "Filtrelenmiş veriyi indir",
        data=csv_data,
        file_name="salespulse_filtered_data.csv",
        mime="text/csv",
    )
    st.markdown("</div>", unsafe_allow_html=True)