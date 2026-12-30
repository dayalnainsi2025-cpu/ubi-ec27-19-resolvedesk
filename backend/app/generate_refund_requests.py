
from sqlalchemy import func

from app.database import SessionLocal
from app.models import SupportTicket, OrderItem, RefundRequest


def generate_refund_requests():

    db = SessionLocal()

    try:
        print("\n========== GENERATING REFUND REQUESTS ==========")

        # Prevent duplicate generation
        existing_count = db.query(RefundRequest).count()

        if existing_count > 0:
            raise Exception(
                f"Refund table already contains {existing_count} records. "
                "Stopping to prevent duplicate insertion."
            )

        # Fetch all Refund-category tickets
        refund_tickets = (
            db.query(SupportTicket)
            .filter(SupportTicket.category == "Refund")
            .order_by(SupportTicket.ticket_id)
            .all()
        )

        print("Refund-category tickets found:", len(refund_tickets))

        refund_records = []

        for ticket in refund_tickets:

            # Calculate merchandise value for the associated order
            order_value = (
                db.query(func.sum(OrderItem.price))
                .filter(OrderItem.order_id == ticket.order_id)
                .scalar()
            )

            if order_value is None:
                raise Exception(
                    f"No order items found for order {ticket.order_id}"
                )

            if order_value <= 0:
                raise Exception(
                    f"Invalid refund amount for order {ticket.order_id}"
                )

            refund_records.append({
                "refund_id": f"REF-SYN-{len(refund_records) + 1:05d}",
                "ticket_id": ticket.ticket_id,
                "order_id": ticket.order_id,
                "refund_amount": float(order_value),
                "reason": ticket.description,
                "status": "Pending",
                "requested_at": ticket.created_at,
                "reviewed_at": None,
                "reviewed_by": None
            })

        # Insert all requests in one transaction
        db.bulk_insert_mappings(RefundRequest, refund_records)

        db.commit()

        print("Refund requests inserted:", len(refund_records))
        print("Initial status: Pending")
        print("Refund amount basis: Order merchandise value (BRL)")

        print("\nALL REFUND REQUESTS GENERATED SUCCESSFULLY!")

    except Exception as e:
        db.rollback()
        print("\nERROR:", str(e))
        raise

    finally:
        db.close()


if __name__ == "__main__":
    generate_refund_requests()
