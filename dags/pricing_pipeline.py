from scripts.load_products import load_products
from scripts.transform_products import transform_products
from scripts.fetch_exchange_rate import fetch_exchange_rate
from scripts.scrape_products import scrape_products
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys

sys.path.append("/opt/airflow/scripts")


default_args = {
    "retries": 2
}

with DAG(
    dag_id="pricing_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    default_args=default_args
) as dag:

    scrape = PythonOperator(
        task_id="scrape_products",
        python_callable=scrape_products
    )

    fx = PythonOperator(
        task_id="fetch_exchange_rate",
        python_callable=fetch_exchange_rate
    )

    transform = PythonOperator(
        task_id="transform_products",
        python_callable=transform_products
    )

    load = PythonOperator(
        task_id="load_products",
        python_callable=load_products
    )

    [scrape, fx] >> transform >> load
