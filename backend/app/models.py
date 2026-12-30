
from sqlalchemy import Text, Column, String, DateTime, ForeignKey, Float
from app.database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String(50), primary_key=True, index=True)
    customer_unique_id = Column(String(50), nullable=False, index=True)
    zip_code_prefix = Column(String(10))
    city = Column(String(100))
    state = Column(String(10))


class Order(Base):
    __tablename__ = "orders"

    order_id = Column(String(50), primary_key=True, index=True)
    customer_id = Column(
        String(50),
        ForeignKey("customers.customer_id"),
        nullable=False
    )
    order_status = Column(String(30), nullable=False)
    purchase_timestamp = Column(DateTime)
    approved_at = Column(DateTime)
    delivered_at = Column(DateTime)
    estimated_delivery_date = Column(DateTime)


class SupportTicket(Base):
    __tablename__ = "support_tickets"

    ticket_id = Column(String(50), primary_key=True, index=True)
    customer_id = Column(
        String(50),
        ForeignKey("customers.customer_id"),
        nullable=False
    )
    order_id = Column(
        String(50),
        ForeignKey("orders.order_id"),
        nullable=True
    )
    category = Column(String(50), nullable=False)
    subject = Column(String(200))
    description = Column(Text)
    priority = Column(String(20), default="Medium")
    status = Column(String(30), default="Open")
    created_at = Column(DateTime)


class RefundRequest(Base):
    __tablename__ = "refund_requests"

    refund_id = Column(String(50), primary_key=True, index=True)
    ticket_id = Column(
        String(50),
        ForeignKey("support_tickets.ticket_id"),
        nullable=False
    )
    order_id = Column(
        String(50),
        ForeignKey("orders.order_id"),
        nullable=False
    )
    refund_amount = Column(Float, nullable=False)
    reason = Column(Text)
    status = Column(String(30), default="Pending")
    requested_at = Column(DateTime)
    reviewed_at = Column(DateTime)
    reviewed_by = Column(String(50))


class Product(Base):
    __tablename__ = "products"

    product_id = Column(String(50), primary_key=True, index=True)
    product_category_name = Column(String(100))
    product_name_length = Column(Float)
    product_description_length = Column(Float)
    product_photos_qty = Column(Float)
    product_weight_g = Column(Float)
    product_length_cm = Column(Float)
    product_height_cm = Column(Float)
    product_width_cm = Column(Float)


class OrderItem(Base):
    __tablename__ = "order_items"

    order_id = Column(
        String(50),
        ForeignKey("orders.order_id"),
        primary_key=True
    )
    order_item_id = Column(String(10), primary_key=True)
    product_id = Column(
        String(50),
        ForeignKey("products.product_id"),
        nullable=False
    )
    seller_id = Column(String(50))
    shipping_limit_date = Column(DateTime)
    price = Column(Float, nullable=False)
    freight_value = Column(Float, nullable=False)


class OrderPayment(Base):
    __tablename__ = "order_payments"

    order_id = Column(
        String(50),
        ForeignKey("orders.order_id"),
        primary_key=True
    )
    payment_sequential = Column(String(10), primary_key=True)
    payment_type = Column(String(50))
    payment_installments = Column(Float)
    payment_value = Column(Float, nullable=False)
