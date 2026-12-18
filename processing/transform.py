"""Validate, clean and enrich source CSV files."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, PROCESSED = ROOT / "data" / "raw", ROOT / "data" / "processed"

def transform() -> dict:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    names = ["products", "customers", "orders", "order_items"]
    frames = {name: pd.read_csv(RAW / f"{name}.csv") for name in names}

    for name, df in frames.items():
        if df.empty:
            raise ValueError(f"{name}.csv is empty")
        df.drop_duplicates(inplace=True)

    frames["products"]["product_name"] = frames["products"]["product_name"].astype(str).str.strip()
    frames["products"]["category"] = frames["products"]["category"].astype(str).str.strip().str.title()
    frames["products"]["unit_price"] = pd.to_numeric(frames["products"]["unit_price"], errors="coerce")
    frames["customers"]["city"] = frames["customers"]["city"].astype(str).str.strip().str.title()
    frames["orders"]["order_date"] = pd.to_datetime(frames["orders"]["order_date"], errors="coerce")
    frames["customers"]["signup_date"] = pd.to_datetime(frames["customers"]["signup_date"], errors="coerce")
    frames["order_items"]["quantity"] = pd.to_numeric(frames["order_items"]["quantity"], errors="coerce")
    frames["order_items"]["unit_price"] = pd.to_numeric(frames["order_items"]["unit_price"], errors="coerce")
    frames["order_items"]["discount_pct"] = pd.to_numeric(frames["order_items"]["discount_pct"], errors="coerce")

    if frames["products"]["unit_price"].isna().any() or (frames["products"]["unit_price"] < 0).any():
        raise ValueError("Product prices contain null or negative values")
    if frames["order_items"]["quantity"].isna().any() or (frames["order_items"]["quantity"] <= 0).any():
        raise ValueError("Order item quantity must be positive")
    if not frames["orders"]["customer_id"].isin(frames["customers"]["customer_id"]).all():
        raise ValueError("Orders contain unknown customer_id values")
    if not frames["order_items"]["product_id"].isin(frames["products"]["product_id"]).all():
        raise ValueError("Order items contain unknown product_id values")
    if not frames["order_items"]["order_id"].isin(frames["orders"]["order_id"]).all():
        raise ValueError("Order items contain unknown order_id values")

    for name, df in frames.items():
        df.to_csv(PROCESSED / f"{name}.csv", index=False)

    try:
        import polars as pl
        polars_rows = pl.read_csv(PROCESSED / "order_items.csv").height
        engine = f"Pandas cleaning; Polars read validation ({polars_rows} rows)"
    except ImportError:
        engine = "Pandas cleaning; Polars unavailable"

    summary = {name: len(df) for name, df in frames.items()}
    summary["processing_engine"] = engine
    print("Processed row counts:", summary)
    return summary

if __name__ == "__main__":
    transform()
