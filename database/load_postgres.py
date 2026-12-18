"""Create the PostgreSQL landing schema and load processed CSV files."""
from pathlib import Path
import os
import pandas as pd
import psycopg
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

def connect():
    return psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        dbname=os.getenv("POSTGRES_DB", "retailpulse"),
        user=os.getenv("POSTGRES_USER", "retailpulse"),
        password=os.getenv("POSTGRES_PASSWORD", "retailpulse_dev"),
        connect_timeout=10,
    )

DDL = """
CREATE SCHEMA IF NOT EXISTS raw;
DROP TABLE IF EXISTS raw.order_items, raw.orders, raw.customers, raw.products CASCADE;
CREATE TABLE raw.products (
 product_id INTEGER PRIMARY KEY, product_name TEXT NOT NULL, category TEXT NOT NULL,
 unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0), is_active BOOLEAN NOT NULL
);
CREATE TABLE raw.customers (
 customer_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL, city TEXT NOT NULL,
 signup_date DATE NOT NULL
);
CREATE TABLE raw.orders (
 order_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES raw.customers(customer_id),
 order_date DATE NOT NULL, status TEXT NOT NULL
);
CREATE TABLE raw.order_items (
 order_item_id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES raw.orders(order_id),
 product_id INTEGER NOT NULL REFERENCES raw.products(product_id),
 quantity INTEGER NOT NULL CHECK (quantity > 0), unit_price NUMERIC(12,2) NOT NULL,
 discount_pct NUMERIC(5,2) NOT NULL
);
CREATE INDEX idx_orders_customer ON raw.orders(customer_id);
CREATE INDEX idx_orders_date ON raw.orders(order_date);
CREATE INDEX idx_order_items_product ON raw.order_items(product_id);
"""

def load() -> None:
    processed = ROOT / "data" / "processed"
    with connect() as conn:
        conn.execute(DDL)
        for table in ["products", "customers", "orders", "order_items"]:
            df = pd.read_csv(processed / f"{table}.csv")
            columns = list(df.columns)
            rows = [tuple(None if pd.isna(v) else v for v in row) for row in df.itertuples(index=False, name=None)]
            query = f"INSERT INTO raw.{table} ({','.join(columns)}) VALUES ({','.join(['%s']*len(columns))})"
            with conn.cursor() as cur:
                cur.executemany(query, rows)
        conn.commit()
    print("Loaded processed CSV data into PostgreSQL schema raw.")

if __name__ == "__main__":
    load()
