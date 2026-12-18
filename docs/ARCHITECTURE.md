# Architecture and design notes

## Layers

- Source: deterministic CSV extracts in `data/raw`.
- Processing: Pandas validation, normalization and referential checks.
- Landing: PostgreSQL `raw` schema.
- Transformation: dbt staging views, intermediate order revenue and dimensional/fact marts.
- OLAP: ClickHouse `product_performance` table.
- Orchestration: Prefect flow with task-level execution visibility.
- Consumption: SQL analytics and JSON report.

## Data model

- products (1) -> order_items (many)
- orders (1) -> order_items (many)
- customers (1) -> orders (many)

`order_items` stores quantity, unit price and discount. Net line revenue is calculated as:
`quantity * unit_price * (1 - discount_pct / 100)`.

Only completed orders are included in the product and daily revenue marts.

## Engineering considerations

- Deterministic synthetic data keeps demos repeatable.
- Primary/foreign keys and check constraints protect relational integrity.
- Indexes are added for common customer, date and product lookups.
- dbt tests cover unique and non-null identifiers.
- ClickHouse is used as an analytical serving layer; PostgreSQL remains the source/transform database.
- The current load is a full refresh for a compact demo. Production would use incremental loads, watermarks,
  idempotent upserts, secrets management, observability and schema evolution.
