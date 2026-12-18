"""Prefect flow orchestrating the complete RetailPulse pipeline."""
from pathlib import Path
import subprocess
import sys
from prefect import flow, task
from ingestion.generate_data import generate
from processing.transform import transform
from database.load_postgres import load
from analytics.load_clickhouse import load as load_clickhouse
from analytics.run_queries import run

ROOT = Path(__file__).resolve().parents[1]

@task(name="Generate source data", retries=1, retry_delay_seconds=2)
def generate_task():
    generate()

@task(name="Clean and validate data")
def transform_task():
    return transform()

@task(name="Load PostgreSQL raw layer")
def postgres_task():
    load()

@task(name="Run dbt models and tests")
def dbt_task():
    subprocess.run([
        sys.executable, "-m", "dbt.cli.main", "run",
        "--project-dir", str(ROOT / "dbt_project"),
        "--profiles-dir", str(ROOT / "dbt_project")
    ], check=True, cwd=ROOT)
    subprocess.run([
        sys.executable, "-m", "dbt.cli.main", "test",
        "--project-dir", str(ROOT / "dbt_project"),
        "--profiles-dir", str(ROOT / "dbt_project")
    ], check=True, cwd=ROOT)

@task(name="Load ClickHouse analytics mart")
def clickhouse_task():
    load_clickhouse()

@task(name="Run business analytics")
def analytics_task():
    run()

@flow(name="retailpulse-end-to-end-pipeline", log_prints=True)
def retailpulse_pipeline():
    generate_task()
    transform_task()
    postgres_task()
    dbt_task()
    clickhouse_task()
    analytics_task()
    print("RetailPulse pipeline completed successfully.")

if __name__ == "__main__":
    retailpulse_pipeline()
