from pathlib import Path
import pandas as pd
from processing.transform import transform, RAW, PROCESSED

def test_transform_generates_clean_outputs():
    from ingestion.generate_data import generate
    generate(seed=7, n_customers=12, n_orders=30)
    summary = transform()
    assert summary["products"] == 40
    assert summary["customers"] == 12
    assert summary["orders"] == 30
    items = pd.read_csv(PROCESSED / "order_items.csv")
    assert (items["quantity"] > 0).all()
    assert items["product_id"].notna().all()
