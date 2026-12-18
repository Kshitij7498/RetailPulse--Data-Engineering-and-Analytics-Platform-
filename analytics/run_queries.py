import os, json
from pathlib import Path
import psycopg
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

def run():
    conn = psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"), port=int(os.getenv("POSTGRES_PORT", "5432")),
        dbname=os.getenv("POSTGRES_DB", "retailpulse"), user=os.getenv("POSTGRES_USER", "retailpulse"),
        password=os.getenv("POSTGRES_PASSWORD", "retailpulse_dev")
    )
    queries = {
        "top_products": """SELECT product_name, category, units_sold, net_revenue
                           FROM analytics.fct_product_performance ORDER BY net_revenue DESC LIMIT 10""",
        "monthly_revenue": """SELECT to_char(date_trunc('month', order_date), 'YYYY-MM') AS month,
                               SUM(order_revenue)::numeric(14,2) AS revenue
                               FROM analytics.int_order_revenue WHERE status='completed'
                               GROUP BY 1 ORDER BY 1""",
        "repeat_customers": """SELECT COUNT(*) FROM analytics.dim_customer WHERE completed_orders >= 2"""
    }
    result = {}
    with conn.cursor() as cur:
        for key, sql in queries.items():
            cur.execute(sql)
            rows = cur.fetchall()
            cols = [d.name for d in cur.description]
            result[key] = [dict(zip(cols, [float(v) if hasattr(v, "as_tuple") else v for v in row])) for row in rows]
    conn.close()
    out = ROOT / "reports"
    out.mkdir(exist_ok=True)
    (out / "analytics_results.json").write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print(json.dumps(result, indent=2, default=str))

if __name__ == "__main__":
    run()
