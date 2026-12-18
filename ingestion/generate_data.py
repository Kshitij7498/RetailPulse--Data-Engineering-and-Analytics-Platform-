"""Generate deterministic synthetic retail source data for reproducible demos."""
from pathlib import Path
import random
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

def generate(seed: int = 42, n_customers: int = 120, n_orders: int = 650) -> None:
    rng = random.Random(seed)
    RAW.mkdir(parents=True, exist_ok=True)

    categories = ["Electronics", "Home", "Books", "Fashion", "Sports"]
    products = []
    for pid in range(1, 41):
        category = categories[(pid - 1) % len(categories)]
        products.append({
            "product_id": pid,
            "product_name": f"{category} Product {pid:03d}",
            "category": category,
            "unit_price": round(rng.uniform(8, 650), 2),
            "is_active": True,
        })

    customers = []
    cities = ["Pune", "Mumbai", "Nashik", "Hyderabad", "Bengaluru", "Delhi"]
    for cid in range(1, n_customers + 1):
        customers.append({
            "customer_id": cid,
            "customer_name": f"Customer {cid:04d}",
            "city": rng.choice(cities),
            "signup_date": pd.Timestamp("2024-01-01") + pd.Timedelta(days=rng.randint(0, 700)),
        })

    orders, items = [], []
    start = pd.Timestamp("2025-01-01")
    for oid in range(1, n_orders + 1):
        customer = rng.choice(customers)
        order_date = start + pd.Timedelta(days=rng.randint(0, 364))
        orders.append({
            "order_id": oid,
            "customer_id": customer["customer_id"],
            "order_date": order_date,
            "status": rng.choices(["completed", "cancelled", "returned"], weights=[88, 7, 5])[0],
        })
        for _ in range(rng.randint(1, 4)):
            product = rng.choice(products)
            qty = rng.randint(1, 3)
            items.append({
                "order_item_id": len(items) + 1,
                "order_id": oid,
                "product_id": product["product_id"],
                "quantity": qty,
                "unit_price": product["unit_price"],
                "discount_pct": rng.choice([0, 0, 5, 10, 15]),
            })

    pd.DataFrame(products).to_csv(RAW / "products.csv", index=False)
    pd.DataFrame(customers).to_csv(RAW / "customers.csv", index=False)
    pd.DataFrame(orders).to_csv(RAW / "orders.csv", index=False)
    pd.DataFrame(items).to_csv(RAW / "order_items.csv", index=False)
    print(f"Generated {len(products)} products, {len(customers)} customers, "
          f"{len(orders)} orders and {len(items)} order items in {RAW}")

if __name__ == "__main__":
    generate()
