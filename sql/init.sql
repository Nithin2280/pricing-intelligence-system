CREATE TABLE IF NOT EXISTS staging_exchange_rates (
    rate_date DATE PRIMARY KEY,
    base_currency TEXT,
    target_currency TEXT,
    exchange_rate NUMERIC,
    fetched_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    title TEXT,
    category TEXT,
    price_gbp NUMERIC,
    price_inr NUMERIC,
    availability_count INTEGER,
    price_tier TEXT,
    ingestion_date DATE
);
