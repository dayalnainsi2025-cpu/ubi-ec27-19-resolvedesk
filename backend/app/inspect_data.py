
import pandas as pd
from pathlib import Path

# Project data directory
BASE_DIR = Path(__file__).resolve().parent.parent
BRONZE_DIR = BASE_DIR / "data" / "bronze"

# Load customer and order datasets
customers = pd.read_csv(
    BRONZE_DIR / "olist_customers_dataset.csv"
)

orders = pd.read_csv(
    BRONZE_DIR / "olist_orders_dataset.csv"
)

# Display dataset information
print("\n========== CUSTOMERS DATASET ==========")
print("Shape:", customers.shape)
print("\nColumns:")
print(customers.columns.tolist())
print("\nFirst 5 records:")
print(customers.head())

print("\n========== ORDERS DATASET ==========")
print("Shape:", orders.shape)
print("\nColumns:")
print(orders.columns.tolist())
print("\nFirst 5 records:")
print(orders.head())

# Check missing values
print("\n========== MISSING VALUES ==========")
print("\nCustomers:")
print(customers.isnull().sum())

print("\nOrders:")
print(orders.isnull().sum())
