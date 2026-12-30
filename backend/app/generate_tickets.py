
import random
import pandas as pd
from pathlib import Path
from sqlalchemy.orm import Session

from app.database import engine
from app.models import SupportTicket

# Reproducibility
random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
GOLD_DIR = BASE_DIR / "data" / "gold"

INPUT_FILE = GOLD_DIR / "customer_order_enriched.csv"

# Required ticket distribution
TICKET_COUNTS = {
    "Where-is-my-order": 2000,
    "Damaged item": 1250,
    "Refund": 1000,
    "Other": 750
}

# Load enriched order dataset
df = pd.read_csv(
    INPUT_FILE,
    parse_dates=[
        "purchase_timestamp",
        "delivered_at",
        "estimated_delivery_date"
    ]
)

# Check required columns
required_columns = [
    "order_id",
    "customer_id",
    "purchase_timestamp",
    "delivered_at",
    "estimated_delivery_date",
    "delivery_status"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

if df["order_id"].duplicated().any():
    raise ValueError("Duplicate order IDs found in Gold dataset.")

# Select orders without reusing any order
available = df.copy()

def select_orders(pool, count, category):
    global available

    if len(pool) < count:
        raise ValueError(
            f"Not enough eligible orders for {category}. "
            f"Required: {count}, available: {len(pool)}"
        )

    selected = pool.sample(
        n=count,
        random_state=42
    )

    available = available[
        ~available["order_id"].isin(selected["order_id"])
    ]

    return selected


# 1. Where-is-my-order: delayed or undelivered orders
wismo_pool = available[
    available["delivery_status"].isin(
        ["Delivered Late", "Not Delivered"]
    )
]

wismo_orders = select_orders(
    wismo_pool,
    TICKET_COUNTS["Where-is-my-order"],
    "Where-is-my-order"
)

# 2. Damaged item: delivered orders
damaged_pool = available[
    available["delivery_status"].isin(
        ["Delivered Late", "Delivered On Time"]
    )
]

damaged_orders = select_orders(
    damaged_pool,
    TICKET_COUNTS["Damaged item"],
    "Damaged item"
)

# 3. Refund: delivered orders
refund_pool = available[
    available["delivery_status"].isin(
        ["Delivered Late", "Delivered On Time"]
    )
]

refund_orders = select_orders(
    refund_pool,
    TICKET_COUNTS["Refund"],
    "Refund"
)

# 4. Other: remaining orders
other_orders = select_orders(
    available,
    TICKET_COUNTS["Other"],
    "Other"
)

# Ticket text templates
templates = {
    "Where-is-my-order": [
        (
            "Order delivery update",
            "I have not received my order yet. "
            "Could you please check its delivery status?"
        ),
        (
            "Delayed order",
            "My order appears to be delayed. "
            "Please provide an update on its expected delivery."
        ),
        (
            "Shipment tracking request",
            "I am waiting for my order and would like "
            "to know its current shipping status."
        )
    ],

    "Damaged item": [
        (
            "Product arrived damaged",
            "The product I received appears to be damaged. "
            "I would like assistance with this issue."
        ),
        (
            "Damaged package received",
            "My delivered package contains a damaged item. "
            "Please help me resolve this problem."
        ),
        (
            "Request for damaged item assistance",
            "The item in my order is not in proper condition. "
            "Please advise on the next steps."
        )
    ],

    "Refund": [
        (
            "Refund request",
            "I would like to request a refund for my order. "
            "Please explain the applicable refund process."
        ),
        (
            "Payment refund assistance",
            "I need assistance with obtaining a refund "
            "for my purchase."
        ),
        (
            "Request to initiate refund",
            "Please review my order and help me initiate "
            "a refund request."
        )
    ],

    "Other": [
        (
            "Order assistance required",
            "I need assistance regarding my recent order. "
            "Please help me with my query."
        ),
        (
            "General customer support",
            "I have a question about my purchase "
            "and would appreciate your assistance."
        ),
        (
            "Order-related enquiry",
            "I would like some clarification regarding "
            "my order."
        )
    ]
}

# Priority distributions
priority_options = {
    "Where-is-my-order": ["High", "Medium", "Low"],
    "Damaged item": ["High", "High", "Medium"],
    "Refund": ["Medium", "Medium", "High"],
    "Other": ["Low", "Medium", "Medium"]
}

# Ticket status distributions
status_options = ["Open", "In Progress", "Resolved"]

def generate_created_at(row, category):
    purchase_date = row["purchase_timestamp"]

    if pd.isna(purchase_date):
        purchase_date = pd.Timestamp("2017-01-01")

    if category == "Where-is-my-order":
        base_date = row["estimated_delivery_date"]

        if pd.isna(base_date):
            base_date = purchase_date + pd.Timedelta(days=7)

        return base_date + pd.Timedelta(
            days=random.randint(1, 7)
        )

    if category in ["Damaged item", "Refund"]:
        base_date = row["delivered_at"]

        if pd.isna(base_date):
            base_date = purchase_date

        return base_date + pd.Timedelta(
            days=random.randint(1, 20)
        )

    return purchase_date + pd.Timedelta(
        days=random.randint(1, 30)
    )


# Combine selected orders
category_orders = [
    ("Where-is-my-order", wismo_orders),
    ("Damaged item", damaged_orders),
    ("Refund", refund_orders),
    ("Other", other_orders)
]

ticket_records = []
ticket_number = 1

for category, selected_orders in category_orders:
    for _, row in selected_orders.iterrows():

        subject, description = random.choice(
            templates[category]
        )

        ticket_records.append({
            "ticket_id": f"TKT-SYN-{ticket_number:05d}",
            "customer_id": row["customer_id"],
            "order_id": row["order_id"],
            "category": category,
            "subject": subject,
            "description": description,
            "priority": random.choice(
                priority_options[category]
            ),
            "status": random.choices(
                status_options,
                weights=[30, 25, 45],
                k=1
            )[0],
            "created_at": generate_created_at(
                row, category
            )
        })

        ticket_number += 1

# Validate generated records
tickets_df = pd.DataFrame(ticket_records)

print("\n========== TICKET VALIDATION ==========")
print("Total tickets:", len(tickets_df))
print("Unique ticket IDs:", tickets_df["ticket_id"].nunique())
print("Unique order IDs:", tickets_df["order_id"].nunique())
print("\nCategory distribution:")
print(tickets_df["category"].value_counts())

if len(tickets_df) != 5000:
    raise ValueError("Expected exactly 5000 tickets.")

if tickets_df["ticket_id"].nunique() != 5000:
    raise ValueError("Duplicate ticket IDs found.")

if tickets_df["order_id"].nunique() != 5000:
    raise ValueError("Duplicate order IDs found.")

# Save synthetic tickets to Gold layer
output_file = GOLD_DIR / "synthetic_support_tickets.csv"

tickets_df.to_csv(output_file, index=False)

# Insert into PostgreSQL
with Session(engine) as session:

    existing_count = (
        session.query(SupportTicket)
        .filter(
            SupportTicket.ticket_id.like("TKT-SYN-%")
        )
        .count()
    )

    if existing_count > 0:
        raise RuntimeError(
            f"{existing_count} synthetic tickets already exist. "
            "Insertion stopped to prevent duplicates."
        )

    try:
        session.bulk_insert_mappings(
            SupportTicket,
            ticket_records
        )

        session.commit()

    except Exception:
        session.rollback()
        raise

print("\nSynthetic ticket generation completed!")
print("CSV saved to:", output_file)
print("Tickets inserted into PostgreSQL:", len(ticket_records))
