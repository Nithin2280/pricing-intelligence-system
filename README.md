# Pricing Pipeline – Airflow + PostgreSQL

## Overview

This project implements a simple data pipeline using **Apache Airflow** and **PostgreSQL**.
The pipeline performs the following steps:

1. Scrapes product data from a public website
2. Fetches daily GBP → INR exchange rates
3. Transforms product prices into INR and categorizes them
4. Stores the processed data in PostgreSQL

The pipeline is orchestrated using Airflow and runs locally via **docker-compose**.

---

## Prerequisites

- Docker
- Docker Compose

Ensure Docker is running before starting the pipeline.

---

## How to Run the Pipeline Locally (docker-compose)

### 1. Clone the repository

```bash
git clone https://github.com/Nithin2280/pricing-intelligence-system.git
cd project
```

### 2. Start the services

```bash
docker-compose up --build
```

This will start:
- PostgreSQL database
- Airflow webserver
- Airflow scheduler

### 3. Access Airflow UI

Open your browser and go to:

```
http://localhost:8080
```

Login credentials (default):
- **Username:** admin
- **Password:** admin

---

## Exchange Rate API Configuration (Required Before Triggering the DAG)

The pipeline fetches GBP → INR exchange rates from an external API.
The API key must be provided **before triggering the DAG** using an **Airflow Variable**.

### Steps to add the API key:

1. Open the Airflow UI
2. Navigate to **Admin → Variables**
3. Click **Add**
4. Set:
   - **Key:** `EXCHANGE_RATE_API_KEY`
   - **Value:** `<your_api_key_here>`
5. Save the variable

The pipeline reads this value at runtime and does not hardcode secrets.

---

## Running the Pipeline

- Locate the DAG named **`pricing_pipeline`**
- Turn the DAG **ON**
- Trigger it manually using the button

---

## How to Test Individual Stages of the Pipeline

Each stage of the pipeline is implemented as a separate Airflow task and can be tested independently.

### Scrape Products
- Task name: `scrape_products`
- Scrapes product title, price (GBP), availability, and category

### Fetch Exchange Rate
- Task name: `fetch_exchange_rate`
- Fetches GBP → INR exchange rate
- Stores the rate in the `staging_exchange_rates` table

### Transform Products
- Task name: `transform_products`
- Converts prices from GBP to INR
- Assigns a price tier (cheap / moderate / expensive)
- Generates a deterministic product ID

### Load Products
- Task name: `load_products`
- Inserts transformed records into the final `products` table

Each task can be retried or inspected individually from the **Graph View** and **Logs** section in the Airflow UI.

---

## Database Schema Overview

The pipeline uses PostgreSQL to store exchange rates and product data.

### 1. `staging_exchange_rates`

Stores daily exchange rate updates.

| Column Name | Type | Description |
|------------|------|-------------|
| rate_date | DATE | Date of the exchange rate |
| base_currency | TEXT | Base currency (GBP) |
| target_currency | TEXT | Target currency (INR) |
| exchange_rate | NUMERIC | Conversion rate |

---

### 2. `products`

Stores the final transformed product data.

| Column Name | Type | Description |
|------------|------|-------------|
| product_id | TEXT | Unique hash-based product ID |
| title | TEXT | Product title |
| category | TEXT | Product category |
| price_gbp | NUMERIC | Original price in GBP |
| price_inr | NUMERIC | Converted price in INR |
| availability_count | INTEGER | Parsed availability count |
| price_tier | TEXT | cheap / moderate / expensive |
| ingestion_date | DATE | Date of ingestion |

---

## Notes

- The project is designed to run fully locally using Docker.
- API credentials are managed via **Airflow Variables** and are not committed to source control.
- Logs and task execution details can be viewed directly in the Airflow UI.
