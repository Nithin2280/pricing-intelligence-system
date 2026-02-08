import requests
import psycopg2
from datetime import date
from airflow.models import Variable


EXCHANGE_RATE_URL = "https://api.exchangerate.host/latest"


def fetch_exchange_rate():

    api_key = Variable.get("EXCHANGE_RATE_API_KEY", default_var=None)

    if not api_key:
        raise ValueError(
            "Airflow Variable 'EXCHANGE_RATE_API_KEY' is not set"
        )

    response = requests.get(
        EXCHANGE_RATE_URL,
        params={
            "access_key": api_key,
            "base": "GBP",
            "symbols": "INR"
        },
        timeout=10
    )

    data = response.json()

    if not data.get("success", True):
        raise ValueError(f"Exchange API error: {data}")

    if "rates" not in data or "INR" not in data["rates"]:
        raise ValueError(f"Invalid response format: {data}")

    rate = data["rates"]["INR"]

    conn = psycopg2.connect(
        host="postgres",
        dbname="pricing",
        user="airflow",
        password="airflow"
    )
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO staging_exchange_rates (
            rate_date, base_currency, target_currency, exchange_rate
        )
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (rate_date) DO NOTHING
    """, (
        date.today(),
        "GBP",
        "INR",
        rate
    ))

    conn.commit()
    cur.close()
    conn.close()


if __name__ == "__main__":
    fetch_exchange_rate()
