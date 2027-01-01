from datetime import datetime
from uuid import uuid4
from pydantic import BaseModel
from fastapi import HTTPException

from pydantic import BaseModel
from app.rag.answer_generator import generate_answer

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from app.database import Base, engine
from app import models

from app.models import SupportTicket, Customer, Order
from app.database import SessionLocal

Base.metadata.create_all(bind=engine)

class CreateTicketRequest(BaseModel):
    customer_id: str
    order_id: str | None = None
    category: str
    subject: str
    description: str
    priority: str = "Medium"
    
app = FastAPI(
    title="ResolveDesk API",
    description="Backend API for AI-Assisted E-Commerce Customer Support",
    version="1.0.0"
)

# Allow the React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173","http://127.0.0.1:5173",],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to ResolveDesk API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "ResolveDesk"
    }



@app.get("/api/dashboard")
def get_dashboard():
    return {
        "total_tickets": 5000,
        "open_tickets": 128,
        "resolved_tickets": 4672,
        "pending_approvals": 12
    }
@app.get("/api/database-check")
def database_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "success",
            "message": "PostgreSQL connection successful!",
            "database": "resolvedesk_db"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
        
@app.get("/api/tickets")
def get_tickets():
    db = SessionLocal()

    try:
        tickets = (
            db.query(SupportTicket)
            .order_by(SupportTicket.created_at.desc())
            .all()
        )

        return [
            {
                "ticket_id": ticket.ticket_id,
                "customer_id": ticket.customer_id,
                "order_id": ticket.order_id,
                "category": ticket.category,
                "subject": ticket.subject,
                "description": ticket.description,
                "priority": ticket.priority,
                "status": ticket.status,
                "created_at": (
                    ticket.created_at.isoformat()
                    if ticket.created_at else None
                )
            }
            for ticket in tickets
        ]

    finally:
        db.close()

@app.post("/api/tickets")
def create_ticket(request: CreateTicketRequest):
    db = SessionLocal()

    try:
        # Verify customer exists
        customer_exists = db.query(Customer).filter(
            Customer.customer_id == request.customer_id
        ).first()

        if not customer_exists:
            raise HTTPException(
                status_code=404,
                detail="Customer ID not found."
            )

        # Verify order exists, if provided
        if request.order_id:
            order_exists = db.query(Order).filter(
                Order.order_id == request.order_id
            ).first()

            if not order_exists:
                raise HTTPException(
                    status_code=404,
                    detail="Order ID not found."
                )

        ticket = SupportTicket(
            ticket_id=f"TKT-{uuid4().hex[:8].upper()}",
            customer_id=request.customer_id,
            order_id=request.order_id,
            category=request.category,
            subject=request.subject,
            description=request.description,
            priority=request.priority,
            status="Open",
            created_at=datetime.now()
        )

        db.add(ticket)
        db.commit()
        db.refresh(ticket)

        return {
            "status": "success",
            "message": "Ticket created successfully.",
            "ticket_id": ticket.ticket_id
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()
        
class AskRequest(BaseModel):
    question: str


@app.post("/api/ask")
def ask_question(request: AskRequest):
    try:
        result = generate_answer(request.question)

        return {
            "status": "success",
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }