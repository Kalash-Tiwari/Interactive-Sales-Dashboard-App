import io
from datetime import timedelta

import pandas as pd
import plotly.express as px
import streamlit as st

from utils import load_sample_data, process_data, compute_kpis


st.set_page_config(page_title="Interactive Sales Dashboard", layout="wide")

st.title("Interactive Sales Dashboard")

st.markdown("Upload a CSV with sales data or use the included sample dataset.")

uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"]) 

@st.cache_data
def get_data(uploaded):
    if uploaded is not None:
        try:
            df = pd.read_csv(uploaded)
        except Exception:
            df = pd.read_csv(uploaded, encoding="latin-1")
    else:
        df = load_sample_data()
    df = process_data(df)
    return df

df = get_data(uploaded_file)

# Sidebar filters
st.sidebar.header("Filters")
min_date = df["OrderDate"].min()
max_date = df["OrderDate"].max()
date_range = st.sidebar.date_input("Order date range", [min_date, max_date])

regions = st.sidebar.multiselect("Region", options=sorted(df["Region"].dropna().unique()), default=sorted(df["Region"].dropna().unique()))
categories = st.sidebar.multiselect("Product Category", options=sorted(df["ProductCategory"].dropna().unique()), default=sorted(df["ProductCategory"].dropna().unique()))

filtered = df.copy()
if date_range and len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered = filtered[(filtered["OrderDate"] >= start) & (filtered["OrderDate"] <= end + timedelta(days=1))]
if regions:
    filtered = filtered[filtered["Region"].isin(regions)]
if categories:
    filtered = filtered[filtered["ProductCategory"].isin(categories)]

# KPIs
kpis = compute_kpis(filtered)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${kpis['total_revenue']:,.2f}")
col2.metric("Total Orders", f"{int(kpis['total_orders'])}")
col3.metric("Avg Order Value", f"${kpis['avg_order_value']:,.2f}")
if kpis.get("total_profit") is not None:
    col4.metric("Total Profit", f"${kpis['total_profit']:,.2f}")
else:
    col4.metric("Total Profit", "N/A")

st.markdown("---")

left, right = st.columns((2, 1))

with left:
    # Time series
    revenue_ts = filtered.groupby(pd.Grouper(key="OrderDate", freq="ME"))["Revenue"].sum().reset_index()
    fig_ts = px.line(revenue_ts, x="OrderDate", y="Revenue", title="Monthly Revenue")
    st.plotly_chart(fig_ts, width='stretch')

    # Top products
    top_products = filtered.groupby("Product")["Revenue"].sum().reset_index().sort_values("Revenue", ascending=False).head(10)
    st.subheader("Top Products by Revenue")
    st.dataframe(top_products)

with right:
    # Revenue by region
    fig_region = px.bar(filtered.groupby("Region")["Revenue"].sum().reset_index().sort_values("Revenue", ascending=False), x="Region", y="Revenue", title="Revenue by Region")
    st.plotly_chart(fig_region, width='stretch')

    # Category treemap
    fig_tree = px.treemap(filtered, path=["ProductCategory", "Product"], values="Revenue", title="Revenue by Category/Product")
    st.plotly_chart(fig_tree, width='stretch')

st.markdown("---")

st.subheader("Filtered Data")
st.dataframe(filtered)

# Downloadable report (Excel with Summary + Data)
def make_excel(df_filtered, kpis):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        pd.DataFrame([kpis]).to_excel(writer, sheet_name="Summary", index=False)
        df_filtered.to_excel(writer, sheet_name="Data", index=False)
    return output.getvalue()

excel_bytes = make_excel(filtered, kpis)
st.download_button("Download report (Excel)", data=excel_bytes, file_name="sales_report.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

st.info("Tip: Upload your own CSV with columns like OrderDate, Region, ProductCategory, Product, Quantity, UnitPrice, and optionally Cost.")
