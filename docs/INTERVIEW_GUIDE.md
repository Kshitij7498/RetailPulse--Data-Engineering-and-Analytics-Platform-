# Interview walkthrough

## 60-second explanation

"I built RetailPulse as an end-to-end retail data engineering pipeline. Python generates and validates
source datasets, Pandas performs cleaning, and PostgreSQL stores the relational landing layer. Prefect
orchestrates the pipeline, dbt transforms raw tables into staging, intermediate and mart models, and
ClickHouse serves an analytical product-performance table. I added SQL analytics, dbt data tests,
Docker-based local infrastructure and optional Scrapy/Playwright collection examples."

## Questions to prepare

1. ETL vs ELT: ETL transforms before loading; ELT loads first and transforms in the warehouse.
2. Why PostgreSQL? Relational constraints, transactions and SQL support.
3. Why ClickHouse? Columnar storage and analytical aggregation performance.
4. Why dbt? Version-controlled SQL transformations, dependency graph and data tests.
5. Why Prefect? Python-native orchestration, retries, task state and flow observability.
6. Pandas vs Polars? Pandas has broad ecosystem adoption; Polars uses a columnar engine and supports
   lazy execution and parallel processing.
7. How optimize SQL? Inspect EXPLAIN/EXPLAIN ANALYZE, index selective join/filter columns, avoid
   unnecessary SELECT *, filter early and validate query plans.
8. What is a star schema? A central fact table linked to descriptive dimensions.
9. How handle duplicates? Define business keys, deduplicate deterministically and make loads idempotent.
10. What would you improve for production? Incremental ingestion, CDC, secrets, monitoring, alerting,
    data contracts, partitioning, CI/CD and backfills.

## Be transparent

The included dataset is synthetic and locally generated. The Scrapy/Playwright examples are optional
practice-site demonstrations, not the source of the default sales dataset. Do not claim production-scale
performance, live customer data, or measured speedups.
