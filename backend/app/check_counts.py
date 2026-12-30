from sqlalchemy import text
from app.database import engine

tables = [
    "customers",
    "orders",
    "support_tickets",
    "refund_requests",
    "order_payments",
    "order_items",
    "products",
    "policy_chunks"
]

with engine.connect() as conn:
    for table in tables:
        count = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()

        print(f"{table}: {count} records")