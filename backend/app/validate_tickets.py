
from sqlalchemy import func
from app.database import SessionLocal
from app.models import SupportTicket, Customer, Order


def validate_tickets():

    db = SessionLocal()

    try:
        print("\n========== TICKET QUALITY VALIDATION ==========")

        # 1. Total tickets
        total = db.query(SupportTicket).count()
        print("\nTotal tickets:", total)

        # 2. Duplicate ticket IDs
        duplicate_ticket_ids = (
            db.query(SupportTicket.ticket_id)
            .group_by(SupportTicket.ticket_id)
            .having(func.count() > 1)
            .count()
        )
        print("Duplicate ticket IDs:", duplicate_ticket_ids)

        # 3. Duplicate order IDs
        duplicate_order_ids = (
            db.query(SupportTicket.order_id)
            .filter(SupportTicket.order_id.isnot(None))
            .group_by(SupportTicket.order_id)
            .having(func.count() > 1)
            .count()
        )
        print("Duplicate order IDs:", duplicate_order_ids)

        # 4. Missing fields
        missing_subjects = (
            db.query(SupportTicket)
            .filter(
                (SupportTicket.subject.is_(None)) |
                (func.trim(SupportTicket.subject) == "")
            )
            .count()
        )

        missing_descriptions = (
            db.query(SupportTicket)
            .filter(
                (SupportTicket.description.is_(None)) |
                (func.trim(SupportTicket.description) == "")
            )
            .count()
        )

        print("Missing subjects:", missing_subjects)
        print("Missing descriptions:", missing_descriptions)

        # 5. Invalid categories
        valid_categories = [
            "Where-is-my-order",
            "Damaged item",
            "Refund",
            "Other"
        ]

        invalid_categories = (
            db.query(SupportTicket)
            .filter(~SupportTicket.category.in_(valid_categories))
            .count()
        )
        print("Invalid categories:", invalid_categories)

        # 6. Invalid priorities
        valid_priorities = ["Low", "Medium", "High"]

        invalid_priorities = (
            db.query(SupportTicket)
            .filter(~SupportTicket.priority.in_(valid_priorities))
            .count()
        )
        print("Invalid priorities:", invalid_priorities)

        # 7. Invalid statuses
        valid_statuses = ["Open", "In Progress", "Resolved"]

        invalid_statuses = (
            db.query(SupportTicket)
            .filter(~SupportTicket.status.in_(valid_statuses))
            .count()
        )
        print("Invalid statuses:", invalid_statuses)

        # 8. Missing customer references
        missing_customers = (
            db.query(SupportTicket)
            .outerjoin(
                Customer,
                SupportTicket.customer_id == Customer.customer_id
            )
            .filter(Customer.customer_id.is_(None))
            .count()
        )
        print("Tickets without valid customers:", missing_customers)

        # 9. Missing order references
        missing_orders = (
            db.query(SupportTicket)
            .outerjoin(
                Order,
                SupportTicket.order_id == Order.order_id
            )
            .filter(Order.order_id.is_(None))
            .count()
        )
        print("Tickets without valid orders:", missing_orders)

        # 10. Category distribution
        print("\nCategory Distribution:")

        categories = (
            db.query(
                SupportTicket.category,
                func.count(SupportTicket.ticket_id)
            )
            .group_by(SupportTicket.category)
            .all()
        )

        for category, count in categories:
            print(f"{category}: {count}")

        # 11. Overall result
        checks = {
            "Total tickets": total == 5000,
            "Duplicate ticket IDs": duplicate_ticket_ids == 0,
            "Duplicate order IDs": duplicate_order_ids == 0,
            "Missing subjects": missing_subjects == 0,
            "Missing descriptions": missing_descriptions == 0,
            "Invalid categories": invalid_categories == 0,
            "Invalid priorities": invalid_priorities == 0,
            "Invalid statuses": invalid_statuses == 0,
            "Invalid customer references": missing_customers == 0,
            "Invalid order references": missing_orders == 0
        }

        print("\n========== VALIDATION SUMMARY ==========")

        for check, passed in checks.items():
            print(f"{check}: {'PASS' if passed else 'FAIL'}")

        if all(checks.values()):
            print("\nALL TICKET QUALITY CHECKS PASSED!")
        else:
            print("\nSOME TICKET QUALITY CHECKS FAILED.")

    finally:
        db.close()


if __name__ == "__main__":
    validate_tickets()
