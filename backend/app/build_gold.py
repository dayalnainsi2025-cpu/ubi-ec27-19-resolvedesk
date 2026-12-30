
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SILVER_DIR = BASE_DIR / "data" / "silver"
GOLD_DIR = BASE_DIR / "data" / "gold"

GOLD_DIR.mkdir(parents=True, exist_ok=True)

# Load Silver datasets
customers = pd.read_csv(
    SILVER_DIR / "customers_cleaned.csv",
    dtype={"zip_code_prefix": str}
)

orders = pd.read_csv(
    SILVER_DIR / "orders_cleaned.csv",
    parse_dates=[
        "purchase_timestamp",
        "approved_at",
        "delivered_at",
        "estimated_delivery_date"
    ]
)

# Combine orders with customer information
gold_orders = orders.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# Calculate delivery delay in days
gold_orders["delivery_delay_days"] = (
    gold_orders["delivered_at"]
    - gold_orders["estimated_delivery_date"]
).dt.total_seconds() / 86400

# Derive delivery status
gold_orders["delivery_status"] = "Not Delivered"

delivered = gold_orders["delivered_at"].notna()

gold_orders.loc[
    delivered & (gold_orders["delivery_delay_days"] > 0),
    "delivery_status"
] = "Delivered Late"

gold_orders.loc[
    delivered & (gold_orders["delivery_delay_days"] <= 0),
    "delivery_status"
] = "Delivered On Time"

# Validate the merged dataset
print("Gold dataset shape:", gold_orders.shape)
print("Missing customer IDs:", gold_orders["city"].isna().sum())
print("\nDelivery status distribution:")
print(gold_orders["delivery_status"].value_counts(dropna=False))

# Save Gold dataset
output_path = GOLD_DIR / "customer_order_master.csv"
gold_orders.to_csv(output_path, index=False)

print("\nGold layer created successfully!")
print("Saved to:", output_path)
