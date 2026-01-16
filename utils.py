import io
from typing import Dict

import pandas as pd


def load_sample_data() -> pd.DataFrame:
    return pd.read_csv("data/sample_sales.csv", parse_dates=["OrderDate"]) 


def process_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Standardize column names
    df.columns = [c.strip() for c in df.columns]

    # Parse dates
    if "OrderDate" in df.columns:
        df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="coerce")
    else:
        df["OrderDate"] = pd.NaT

    # Ensure numeric
    for col in ["Quantity", "UnitPrice", "Cost"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    # Compute revenue
    if "Quantity" in df.columns and "UnitPrice" in df.columns:
        df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    else:
        df["Revenue"] = 0.0

    # Compute profit if possible
    if "Cost" in df.columns and df["Cost"].sum() > 0:
        df["Profit"] = df["Revenue"] - (df["Quantity"] * df["Cost"])
    else:
        df["Profit"] = pd.NA

    # Fill missing categorical fields
    for col in ["Region", "ProductCategory", "Product", "Country"]:
        if col in df.columns:
            df[col] = df[col].fillna("(unknown)")

    return df


def compute_kpis(df: pd.DataFrame) -> Dict:
    total_revenue = float(df["Revenue"].sum())
    total_orders = df.shape[0]
    avg_order_value = float(df["Revenue"].mean()) if total_orders else 0.0
    total_profit = None
    if "Profit" in df.columns and df["Profit"].notna().any():
        total_profit = float(df["Profit"].sum())

    return {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "avg_order_value": avg_order_value,
        "total_profit": total_profit,
    }
