
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BRONZE_DIR = BASE_DIR / "data" / "bronze"

files = [
    "olist_order_items_dataset.csv",
    "olist_products_dataset.csv",
    "olist_order_payments_dataset.csv"
]

for filename in files:
    df = pd.read_csv(BRONZE_DIR / filename)

    print("\n" + "=" * 60)
    print("FILE:", filename)
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nFirst 3 rows:")
    print(df.head(3).to_string())
