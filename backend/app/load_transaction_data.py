import pandas as pd

from app.database import SessionLocal
from app.models import Product, Order, OrderItem, OrderPayment


# Bronze data directory
DATA_DIR = "data/bronze"


def load_transaction_data():

    db = SessionLocal()

    try:
        print("\n========== LOADING TRANSACTION DATA ==========")

        # --------------------------------------------------
        # 1. LOAD PRODUCTS
        # --------------------------------------------------

        print("\nLoading products...")

        products_df = pd.read_csv(
            f"{DATA_DIR}/olist_products_dataset.csv"
        )

        # Correct spelling used in the original Olist CSV
        products_df = products_df.rename(columns={
            "product_name_lenght": "product_name_length",
            "product_description_lenght": "product_description_length"
        })

        if db.query(Product).first():
            raise Exception(
                "Product table already contains data. "
                "Stopping to prevent duplicate insertion."
            )

        product_records = []

        for _, row in products_df.iterrows():
            product_records.append({
                "product_id": row["product_id"],
                "product_category_name": (
                    None if pd.isna(row["product_category_name"])
                    else row["product_category_name"]
                ),
                "product_name_length": (
                    None if pd.isna(row["product_name_length"])
                    else float(row["product_name_length"])
                ),
                "product_description_length": (
                    None if pd.isna(row["product_description_length"])
                    else float(row["product_description_length"])
                ),
                "product_photos_qty": (
                    None if pd.isna(row["product_photos_qty"])
                    else float(row["product_photos_qty"])
                ),
                "product_weight_g": (
                    None if pd.isna(row["product_weight_g"])
                    else float(row["product_weight_g"])
                ),
                "product_length_cm": (
                    None if pd.isna(row["product_length_cm"])
                    else float(row["product_length_cm"])
                ),
                "product_height_cm": (
                    None if pd.isna(row["product_height_cm"])
                    else float(row["product_height_cm"])
                ),
                "product_width_cm": (
                    None if pd.isna(row["product_width_cm"])
                    else float(row["product_width_cm"])
                )
            })

        db.bulk_insert_mappings(Product, product_records)

        print(f"Products inserted: {len(product_records)}")
        
        db.commit()
        print("\nAll transaction data committed successfully!")
        # --------------------------------------------------
        # 2. LOAD ORDER ITEMS
        # --------------------------------------------------

        print("\nLoading order items...")

        items_df = pd.read_csv(
            f"{DATA_DIR}/olist_order_items_dataset.csv"
        )

        if db.query(OrderItem).first():
            raise Exception(
                "Order items table already contains data. "
                "Stopping to prevent duplicate insertion."
            )

        existing_order_ids = {
            row[0] for row in db.query(
                OrderItem.order_id
            ).all()
        }

        # Verify parent orders and products before insertion
        valid_order_ids = {
            row[0] for row in db.query(
                Product.product_id
            ).all()
        }

        database_order_ids = {row[0] for row in db.query(Order.order_id).all()
        }

        valid_product_ids = {row[0] for row in db.query(Product.product_id).all()
        }

        missing_orders = set(items_df["order_id"]) - database_order_ids
        missing_products = set(items_df["product_id"]) - valid_product_ids

        if missing_orders:
            raise Exception(
                f"{len(missing_orders)} order IDs have no matching order."
            )

        if missing_products:
            raise Exception(
                f"{len(missing_products)} product IDs have no matching product."
            )

        item_records = []

        for _, row in items_df.iterrows():
            item_records.append({
                "order_id": row["order_id"],
                "order_item_id": str(row["order_item_id"]),
                "product_id": row["product_id"],
                "seller_id": row["seller_id"],
                "shipping_limit_date": pd.to_datetime(
                    row["shipping_limit_date"]
                ).to_pydatetime(),
                "price": float(row["price"]),
                "freight_value": float(row["freight_value"])
            })

        db.bulk_insert_mappings(OrderItem, item_records)

        print(f"Order items inserted: {len(item_records)}")
        
        db.commit()
        print("\nAll transaction data committed successfully!")
        # --------------------------------------------------
        # 3. LOAD ORDER PAYMENTS
        # --------------------------------------------------

        print("\nLoading order payments...")

        payments_df = pd.read_csv(
            f"{DATA_DIR}/olist_order_payments_dataset.csv"
        )

        if db.query(OrderPayment).first():
            raise Exception(
                "Order payments table already contains data. "
                "Stopping to prevent duplicate insertion."
            )

        payment_records = []

        for _, row in payments_df.iterrows():
            payment_records.append({
                "order_id": row["order_id"],
                "payment_sequential": str(row["payment_sequential"]),
                "payment_type": row["payment_type"],
                "payment_installments": float(
                    row["payment_installments"]
                ),
                "payment_value": float(row["payment_value"])
            })

        db.bulk_insert_mappings(OrderPayment, payment_records)
        

        print(f"Order payments inserted: {len(payment_records)}")
        db.commit()
        print("\nAll transaction data committed successfully!")
        print("\n========== DATA LOADING COMPLETED ==========")

    except Exception as e:
        db.rollback()
        print("\nERROR:", str(e))
        raise

    finally:
        db.close()


if __name__ == "__main__":
    load_transaction_data()
