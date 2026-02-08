import psycopg2
from .transform_products import transform_products


def load_products():
    conn = psycopg2.connect(
        host="postgres",
        dbname="pricing",
        user="airflow",
        password="airflow"
    )
    cur = conn.cursor()

    cur.execute("TRUNCATE TABLE products")

    cur.executemany("""
        INSERT INTO products (
            product_id, title, category,
            price_gbp, price_inr,
            availability_count, price_tier,
            ingestion_date
        ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """, transform_products())

    conn.commit()
    cur.close()
    conn.close()


if __name__ == "__main__":
    load_products()
