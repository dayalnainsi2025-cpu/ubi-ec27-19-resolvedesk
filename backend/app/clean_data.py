
import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
BRONZE_DIR = BASE_DIR / "data" / "bronze"
SILVER_DIR = BASE_DIR / "data" / "silver"

SILVER_DIR.mkdir(parents=True, exist_ok=True)

# Load Bronze datasets
customers = pd.read_csv(
    BRONZE_DIR / "olist_customers_dataset.csv"
)

orders = pd.read_csv(
    BRONZE_DIR / "olist_orders_dataset.csv"
)

# ---------------- CUSTOMERS CLEANING ----------------

customers = customers.rename(columns={
    "customer_zip_code_prefix": "zip_code_prefix",
    "customer_city": "city",
    "customer_state": "state"
})

# Remove duplicate customer IDs
customers = customers.drop_duplicates(
    subset=["customer_id"]
)

# Clean text columns
for column in ["city", "state"]:
    customers[column] = (
        customers[column]
        .astype("string")
        .str.strip()
    )

# ---------------- ORDERS CLEANING ----------------

orders = orders.rename(columns={
    "order_purchase_timestamp": "purchase_timestamp",
    "order_approved_at": "approved_at",
    "order_delivered_customer_date": "delivered_at",
    "order_estimated_delivery_date": "estimated_delivery_date"
})

# Remove duplicate order IDs
orders = orders.drop_duplicates(
    subset=["order_id"]
)

# Convert timestamp columns
date_columns = [
    "purchase_timestamp",
    "approved_at",
    "order_delivered_carrier_date",
    "delivered_at",
    "estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

# ---------------- DATA VALIDATION ----------------

print("\n========== DATA VALIDATION ==========")

print("Customer records:", len(customers))
print("Order records:", len(orders))

print(
    "Duplicate customer IDs:",
    customers["customer_id"].duplicated().sum()
)

print(
    "Duplicate order IDs:",
    orders["order_id"].duplicated().sum()
)

# Check whether every order references an existing customer
invalid_orders = orders[
    ~orders["customer_id"].isin(customers["customer_id"])
]

print("Orders with invalid customer IDs:", len(invalid_orders))

# ---------------- SAVE SILVER DATASETS ----------------

customers.to_csv(
    SILVER_DIR / "customers_cleaned.csv",
    index=False
)

orders.to_csv(
    SILVER_DIR / "orders_cleaned.csv",
    index=False
)

print("\n========== SILVER DATASETS SAVED ==========")
print("Customers:", SILVER_DIR / "customers_cleaned.csv")
print("Orders:", SILVER_DIR / "orders_cleaned.csv")
print("\nBronze-to-Silver processing completed!")
