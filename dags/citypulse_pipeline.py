from datetime import datetime
from pathlib import Path

from airflow import DAG
from airflow.operators.bash import BashOperator


# Automatically locate the project root:
# dags/citypulse_pipeline.py -> Cityplus-ETL/
PROJECT_DIR = Path(__file__).resolve().parent.parent


default_args = {
    "owner": "citypulse",
    "start_date": datetime(2026, 7, 1),
    "retries": 1,
}


with DAG(
    dag_id="citypulse_pipeline",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
    description="CityPulse ETL pipeline for transforming, validating, storing, and loading complaint data",
) as dag:

    transform = BashOperator(
        task_id="transform_data",
        cwd=str(PROJECT_DIR),
        bash_command="python3 scripts/transform_data.py",
    )

    validate = BashOperator(
        task_id="validate_data",
        cwd=str(PROJECT_DIR),
        bash_command="python3 scripts/validate_data.py",
    )

    convert_parquet = BashOperator(
        task_id="convert_to_parquet",
        cwd=str(PROJECT_DIR),
        bash_command="python3 scripts/convert_to_parquet.py",
    )

    upload_s3 = BashOperator(
        task_id="upload_to_s3",
        cwd=str(PROJECT_DIR),
        bash_command="python3 scripts/upload_to_s3.py",
    )

    load_postgres = BashOperator(
        task_id="load_to_postgres",
        cwd=str(PROJECT_DIR),
        bash_command="python3 scripts/load_to_postgres.py",
    )

    transform >> validate >> convert_parquet >> upload_s3 >> load_postgres
