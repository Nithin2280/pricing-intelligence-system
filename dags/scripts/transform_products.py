import hashlib
import psycopg2
from datetime import date
from .scrape_products import scrape_products


def transform_products():
    conn = psycopg2.connect(
        host="postgres",
        dbname="pricing",
        user="airflow",
        password="airflow"
    )
    cur = conn.cursor()

    cur.execute("""
        SELECT exchange_rate
        FROM staging_exchange_rates
        WHERE rate_date = %s
    """, (date.today(),))

    row = cur.fetchone()
    if not row:
        cur.close()
        conn.close()
        raise ValueError("Exchange rate not found for today")

    rate = float(row[0])

    transformed = []
    for p in scrape_products():
        availability_count = int(
            "".join(filter(str.isdigit, p["availability"]))
        ) if any(c.isdigit() for c in p["availability"]) else 0

        price_inr = round(p["price_gbp"] * rate, 2)

        if price_inr < 500:
            tier = "cheap"
        elif price_inr < 1000:
            tier = "moderate"
        else:
            tier = "expensive"

        product_id = hashlib.md5(
            f"{p['title']}{p['category']}{p['price_gbp']}".encode()
        ).hexdigest()

        transformed.append((
            product_id,
            p["title"].strip(),
            p["category"].lower(),
            p["price_gbp"],
            price_inr,
            availability_count,
            tier,
            date.today()
        ))

    cur.close()
    conn.close()
    return transformed
