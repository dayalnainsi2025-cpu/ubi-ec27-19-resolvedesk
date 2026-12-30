
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BRONZE_DIR = BASE_DIR / "data" / "bronze"
GOLD_DIR = BASE_DIR / "data" / "gold"

# Load existing Gold dataset
orders = pd.read_csv(
    GOLD_DIR / "customer_order_master.csv"
)

# Load Bronze datasets
items = pd.read_csv(
    BRONZE_DIR / "olist_order_items_dataset.csv"
)

products = pd.read_csv(
    BRONZE_DIR / "olist_products_dataset.csv"
)

payments = pd.read_csv(
    BRONZE_DIR / "olist_order_payments_dataset.csv"
)

# Merge order items with product information
items = items.merge(
    products[["product_id", "product_category_name"]],
    on="product_id",
    how="left",
    validate="many_to_one"
)

# Aggregate order-item information
item_summary = items.groupby("order_id").agg(
    total_items=("order_item_id", "count"),
    total_item_price=("price", "sum"),
    total_freight=("freight_value", "sum"),
    product_categories=(
        "product_category_name",
        lambda x: ", ".join(sorted(set(x.dropna())))
    )
).reset_index()

# Aggregate payment information
payment_summary = payments.groupby("order_id").agg(
    total_payment=("payment_value", "sum"),
    payment_methods=(
        "payment_type",
        lambda x: ", ".join(sorted(set(x.dropna())))
    ),
    payment_count=("payment_sequential", "count")
).reset_index()

# Merge summaries into the Gold dataset
gold = orders.merge(
    item_summary,
    on="order_id",
    how="left",
    validate="one_to_one"
)

gold = gold.merge(
    payment_summary,
    on="order_id",
    how="left",
    validate="one_to_one"
)

# Handle orders without item/payment information
numeric_columns = [
    "total_items",
    "total_item_price",
    "total_freight",
    "total_payment",
    "payment_count"
]

gold[numeric_columns] = gold[numeric_columns].fillna(0)

gold["product_categories"] = gold[
    "product_categories"
].fillna("Unknown")

gold["payment_methods"] = gold[
    "payment_methods"
].fillna("Unknown")

# Validation
print("Enriched Gold dataset shape:", gold.shape)
print("Unique order IDs:", gold["order_id"].nunique())
print("Duplicate order IDs:", gold["order_id"].duplicated().sum())
print("Missing product categories:", (gold["product_categories"] == "Unknown").sum())

# Save
output_path = GOLD_DIR / "customer_order_enriched.csv"

gold.to_csv(output_path, index=False)

print("\nEnriched Gold dataset created successfully!")
print("Saved to:", output_path)
