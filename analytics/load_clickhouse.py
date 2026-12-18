"""Copy dbt product performance mart from PostgreSQL into ClickHouse."""
import os
from dotenv import load_dotenv
import psycopg
import clickhouse_connect
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

def load():
    pg = psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"), port=int(os.getenv("POSTGRES_PORT", "5432")),
        dbname=os.getenv("POSTGRES_DB", "retailpulse"), user=os.getenv("POSTGRES_USER", "retailpulse"),
        password=os.getenv("POSTGRES_PASSWORD", "retailpulse_dev")
    )
    ch = clickhouse_connect.get_client(
        host=os.getenv("CLICKHOUSE_HOST", "localhost"),
        port=int(os.getenv("CLICKHOUSE_PORT", "8123")),
        username=os.getenv("CLICKHOUSE_USER", "default"),
        password=os.getenv("CLICKHOUSE_PASSWORD", "clickhouse_dev"),
        database=os.getenv("CLICKHOUSE_DATABASE", "retailpulse")
    )
    ch.command("""CREATE TABLE IF NOT EXISTS product_performance (
      product_id Int32, product_name String, category String,
      units_sold Int32, net_revenue Decimal(16,2)
    ) ENGINE = ReplacingMergeTree ORDER BY product_id""")
    with pg.cursor() as cur:
        cur.execute("SELECT product_id, product_name, category, units_sold, net_revenue FROM analytics.fct_product_performance")
        rows = cur.fetchall()
    ch.command("TRUNCATE TABLE product_performance")
    if rows:
        ch.insert("product_performance", rows, column_names=[
            "product_id", "product_name", "category", "units_sold", "net_revenue"
        ])
    print(f"Loaded {len(rows)} mart rows into ClickHouse.")
    pg.close()
    ch.close()

if __name__ == "__main__":
    load()
