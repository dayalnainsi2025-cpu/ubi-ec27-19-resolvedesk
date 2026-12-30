
import pandas as pd
from pathlib import Path
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Customer, Order

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent
SILVER_DIR = BASE_DIR / "data" / "silver"

# Load cleaned datasets
customers_df = pd.read_csv(
    SILVER_DIR / "customers_cleaned.csv"
)

orders_df = pd.read_csv(
    SILVER_DIR / "orders_cleaned.csv"
)

# Convert missing values and timestamps safely
def clean_records(df):
    records = df.to_dict(orient="records")

    for record in records:
        for key, value in record.items():
            if pd.isna(value):
                record[key] = None
            elif isinstance(value, pd.Timestamp):
                record[key] = value.to_pydatetime()

    return records


# Prepare customer records
customer_records = clean_records(customers_df)

# Prepare order records using only database model columns
order_columns = [
    "order_id",
    "customer_id",
    "order_status",
    "purchase_timestamp",
    "approved_at",
    "delivered_at",
    "estimated_delivery_date"
]

orders_df = orders_df[order_columns]
order_records = clean_records(orders_df)

# Insert records into PostgreSQL
with Session(engine) as session:
    try:
        session.bulk_insert_mappings(Customer, customer_records)
        session.commit()
        print("Customers inserted:", len(customer_records))

        session.bulk_insert_mappings(Order, order_records)
        session.commit()
        print("Orders inserted:", len(order_records))

    except Exception:
        session.rollback()
        raise

print("\nCustomer and order data loading completed!")
