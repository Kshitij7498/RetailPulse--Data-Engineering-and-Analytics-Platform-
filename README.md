# RetailPulse — End-to-End E-commerce Data Engineering

RetailPulse is an end-to-end data engineering and analytics project that demonstrates how a retail dataset can be generated, validated, loaded, transformed, orchestrated, and served for analytical queries.

The project uses Python, Pandas, Polars, PostgreSQL, Prefect, dbt, ClickHouse, SQL, Docker, and Pytest.

The default pipeline uses deterministic synthetic data, making local execution reproducible without depending on external APIs or websites.

## Project highlights

| Area | Implementation |
|---|---|
| Data generation | Python; deterministic synthetic retail dataset |
| Data processing | Pandas cleaning and validation; Polars-based CSV reading and validation |
| Relational storage | PostgreSQL |
| Workflow orchestration | Prefect |
| Data transformation | dbt |
| Analytical serving | ClickHouse |
| Business analytics | SQL queries, including window functions |
| Infrastructure | Docker and Docker Compose |
| Testing | Pytest and dbt tests |
| Optional collection examples | Scrapy and Playwright |

## Pipeline overview

```text
Synthetic source data
        |
        v
Python data generation
        |
        v
Pandas processing and validation
        |
        v
Processed CSV validation with Polars
        |
        v
PostgreSQL raw tables
        |
        v
dbt staging models
        |
        v
dbt intermediate model
        |
        v
dbt analytical marts
        |
        v
ClickHouse analytical table
        |
        v
SQL business analytics
        |
        v
JSON run summary
```

Prefect orchestrates the default pipeline through six tasks:

1. Generate source datasets.
2. Clean and validate the datasets.
3. Load raw data into PostgreSQL.
4. Execute dbt transformations and tests.
5. Load the analytical mart into ClickHouse.
6. Execute business analytics.

## Verified project results

The following results were obtained from a successful local pipeline execution.

### Dataset

| Dataset | Records |
|---|---:|
| Products | 40 |
| Customers | 120 |
| Orders | 650 |
| Order items | 1,654 |

The data generator uses a fixed seed (`42`) to support reproducible runs.

### PostgreSQL and dbt

- Four raw PostgreSQL tables.
- Four dbt staging models.
- One intermediate dbt model.
- Three analytical mart models.
- Eight dbt models executed successfully.
- Eight dbt tests passed.

Verified analytical model row counts:

| Model | Rows |
|---|---:|
| `stg_products` | 40 |
| `stg_customers` | 120 |
| `stg_orders` | 650 |
| `stg_order_items` | 1,654 |
| `int_order_revenue` | 650 |
| `dim_customer` | 120 |
| `fct_product_performance` | 40 |
| `fct_daily_revenue` | 308 |

### ClickHouse

The `retailpulse.product_performance` analytical table was loaded successfully with 40 product records.

### SQL analytics

Six analytical queries were executed successfully:

1. Top 10 products by net revenue.
2. Monthly completed-order revenue.
3. Average order value.
4. Repeat customer analysis.
5. Revenue by city.
6. Product ranking within categories using `DENSE_RANK()`.

### Automated tests

- Pytest: 3 passed.
- dbt: 8 tests passed.
- Python dependency consistency: `pip check` passed.

These are functional validation results from the local synthetic dataset, not production-scale performance benchmarks.

## Technology stack

- **Language:** Python
- **Data processing:** Pandas, Polars
- **Database:** PostgreSQL
- **Analytics database:** ClickHouse
- **Transformation:** dbt Core, dbt-postgres
- **Orchestration:** Prefect
- **Querying:** SQL
- **Infrastructure:** Docker, Docker Compose
- **Testing:** Pytest
- **Optional web collection:** Scrapy, Playwright

## Repository structure

```text
RetailPulse/
|
|-- analytics/
|   |-- load_clickhouse.py
|   |-- queries.sql
|   `-- run_queries.py
|
|-- database/
|   `-- load_postgres.py
|
|-- dbt_project/
|   |-- models/
|   |   |-- staging/
|   |   |-- intermediate/
|   |   `-- marts/
|   |-- macros/
|   |-- dbt_project.yml
|   `-- profiles.yml
|
|-- docs/
|   |-- ARCHITECTURE.md
|   `-- INTERVIEW_GUIDE.md
|
|-- ingestion/
|   |-- generate_data.py
|   |-- scrapy_spider.py
|   `-- playwright_example.py
|
|-- orchestration/
|   `-- prefect_flow.py
|
|-- processing/
|   `-- transform.py
|
|-- tests/
|   |-- test_sql_assets.py
|   `-- test_transform.py
|
|-- data/
|   |-- raw/
|   `-- processed/
|
|-- reports/
|
|-- Dockerfile
|-- docker-compose.yml
|-- requirements.txt
|-- .env.example
`-- README.md
```

Generated CSV files and reports are intentionally excluded from version control.

## Requirements

- Windows 10/11
- Python 3.11
- Docker Desktop with WSL2 backend recommended
- Git
- PowerShell

## Quick start — Windows PowerShell

Run these commands from the project root.

### 1. Create and activate the virtual environment

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Configure the environment

Create `.env` only if it does not already exist:

```powershell
if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
}
```

The example configuration contains local development defaults. Review it before use. Do not reuse these credentials in production.

### 4. Start the databases

```powershell
docker compose up -d postgres clickhouse
docker compose ps
```

Wait until both database services report healthy.

### 5. Execute the complete pipeline

```powershell
python -m orchestration.prefect_flow
```

## Run individual pipeline stages

The following commands are for inspecting or executing individual stages. Start the database services and configure `.env` first.

```powershell
# Generate deterministic source CSV files
python -m ingestion.generate_data

# Process and validate source data
python -m processing.transform

# Load raw data into PostgreSQL
python -m database.load_postgres

# Execute dbt transformations
dbt run --project-dir dbt_project --profiles-dir dbt_project

# Execute dbt tests
dbt test --project-dir dbt_project --profiles-dir dbt_project

# Load analytical data into ClickHouse
python -m analytics.load_clickhouse

# Execute SQL analytics
python -m analytics.run_queries
```

## Run with Docker

Start the databases:

```powershell
docker compose up -d postgres clickhouse
```

Build the application image:

```powershell
docker compose build app
```

Run the pipeline inside the application container:

```powershell
docker compose run --rm app python -m orchestration.prefect_flow
```

## Prefect UI (optional)

The pipeline can run locally without a Prefect server.

To start the local Prefect UI, open a separate terminal:

```powershell
prefect server start
```

Open:

```text
http://127.0.0.1:4200
```

To record flow runs in the local server, configure the API URL in the terminal used to execute the pipeline:

```powershell
$env:PREFECT_API_URL = "http://127.0.0.1:4200/api"
python -m orchestration.prefect_flow
```

## Optional web collection examples

The Scrapy example uses Books to Scrape, a practice website. It is independent of the default synthetic retail pipeline.

```powershell
scrapy runspider ingestion/scrapy_spider.py -O data/raw/scraped_books.json
```

Playwright is an optional dependency and is not required by the default pipeline.

```powershell
python -m pip install playwright
playwright install chromium
python -m ingestion.playwright_example
```

Use these examples only where collection is permitted. Respect website terms, robots policies, rate limits, and applicable law. Do not collect private, authenticated, or restricted data.

## Run tests

```powershell
pytest -q
```

## Database configuration

The local database settings are defined through `.env` and consumed by the application and dbt profile.

- PostgreSQL: localhost, port `5432`
- ClickHouse HTTP: localhost, port `8123`
- PostgreSQL database: `retailpulse`
- ClickHouse database: `retailpulse`

Refer to `.env.example` for the local development configuration. Keep `.env` out of version control.

## Engineering considerations and limitations

- The dataset is synthetic and locally generated; it does not represent real customer transactions.
- The default pipeline is a full-refresh workflow designed for a compact reproducible demonstration.
- Polars is used for reading and validating processed CSV data; no performance improvement over Pandas is claimed.
- Scrapy and Playwright are optional standalone examples, not integrated into the default data-generation pipeline.
- ClickHouse is used as the analytical serving layer, while PostgreSQL is used for relational storage and dbt transformations.
- No production-scale throughput or query-performance benchmark is claimed.

Potential production extensions include incremental ingestion, CDC, idempotent loading, data contracts, secrets management, monitoring, alerting, partitioning, backfills, and CI/CD.

## Documentation

- [Architecture and design notes](docs/ARCHITECTURE.md)
- [Interview walkthrough and preparation questions](docs/INTERVIEW_GUIDE.md)

## Stopping the local services

To stop the containers while preserving their persistent database volumes:

```powershell
docker compose down
```

**Data safety:** Avoid `docker compose down -v` unless you deliberately intend to delete the persistent Docker volumes and their database contents.