from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_dbt_models_exist():
    assert (ROOT / "dbt_project/models/marts/fct_product_performance.sql").exists()
    assert (ROOT / "dbt_project/models/marts/dim_customer.sql").exists()

def test_analytics_queries_include_window_function():
    sql = (ROOT / "analytics/queries.sql").read_text(encoding="utf-8").lower()
    assert "dense_rank() over" in sql
