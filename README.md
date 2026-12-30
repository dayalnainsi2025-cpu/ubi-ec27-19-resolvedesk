# ResolveDesk v1.0

**AI-Assisted E-Commerce Customer Support**

ResolveDesk is a customer-support application prototype that combines
ticket management, an agent workspace, refund-request review screens,
and a retrieval-augmented generation (RAG) assistant grounded in support
policy documents.

[![ResolveDesk
CI](https://github.com/dayalnainsi2025-cpu/ubi-ec27-19-resolvedesk/actions/workflows/ci.yml/badge.svg)](https://github.com/dayalnainsi2025-cpu/ubi-ec27-19-resolvedesk/actions/workflows/ci.yml)

------------------------------------------------------------------------

## Overview

ResolveDesk brings customer-support workflows into one interface:

-   Browse and search support tickets.
-   Create support tickets through the application and backend API.
-   View ticket and order context in an agent console.
-   Generate policy-grounded AI response drafts using a local Ollama
    model.
-   Retrieve relevant policy passages and display their source metadata.
-   Review refund requests in a dedicated interface.

The project is built as a React frontend with a FastAPI backend,
PostgreSQL storage, and a local Ollama-based RAG workflow.

## Application Screenshots

### Support ticket management

The ticket workspace displays ticket identifiers, customer identifiers,
categories, priorities, statuses, and actions.

![Support tickets](screenshots/Support_tickets.webp)

### Agent console

The agent console brings ticket details, customer context, an order
timeline, and the AI-assisted reply workflow together.

![Agent console](screenshots/Agent_console.webp)

### AI-assisted response generation

Agents can provide a customer question and request an AI-generated
response draft. Retrieved policy sources and similarity scores are
displayed with the draft to support review.

![Generate AI reply](screenshots/Generate_AI_reply.webp)

### Reply review state

The interface supports editing and approving an AI-generated reply. In
the current prototype, the approval confirmation is a frontend
interaction; it does not send a message to a customer or persist an
approval record in PostgreSQL.

![Reply approved](screenshots/Reply_approved.webp)

### Refund request review

The refund interface presents request details, customer and order
identifiers, refund amounts, reasons, and request statuses.

![Refund approvals](screenshots/Refund_approvals.webp)

A separate screenshot shows the refund review interface with a request
action.

![Refund request review](screenshots/Refund_approvals_reject.webp)

### Backend API documentation

FastAPI provides interactive API documentation through Swagger UI. The
documented routes include health, dashboard, database check, ticket
retrieval, ticket creation, and the AI question endpoint.

![ResolveDesk API Swagger UI](screenshots/ResolveDesk_API.webp)

### Ticket creation interface

An additional screenshot of the ticket creation form is included in the
`screenshots/` directory.

------------------------------------------------------------------------

## Key Features

### 1. Ticket management

-   View support tickets and their key attributes.
-   Search and filter the ticket list in the frontend.
-   Create tickets through the application.
-   Backend ticket creation validates the supplied customer and, when
    provided, order identifiers.

### 2. Agent console

-   View ticket and order context.
-   Enter a customer question.
-   Generate an AI-assisted response draft.
-   Review and edit the generated response.
-   View retrieved policy-source metadata.

### 3. Policy-grounded RAG assistant

The RAG workflow uses: 1. Policy document loading and chunking. 2.
Ollama embeddings generated with `nomic-embed-text`. 3. PostgreSQL
`pgvector` storage and cosine-distance retrieval. 4. Retrieval of
relevant policy chunks. 5. Evidence sufficiency assessment and
controlled abstention when the retrieved context does not adequately
answer the question. 6. Answer generation using `llama3.2:3b`, with
policy-source metadata returned by the API.

The assistant is designed to use retrieved policy context rather than
invent policy rules. The generated answer is a draft for agent review.

### 4. Refund review interface

-   Display refund requests and their status.
-   View request details such as customer, order, amount, and reason.
-   Present review actions in the frontend.

**Implementation note:** The current refund approval/rejection interface
is a frontend prototype. Do not interpret its displayed actions or
status changes as a completed payment/refund transaction or a persisted
backend approval workflow.

------------------------------------------------------------------------

## Technology Stack

  Layer               Technologies
  ------------------- ---------------------------------------------
  Frontend            React 19, Vite 8, React Router
  Backend             Python, FastAPI, Uvicorn
  Database            PostgreSQL, SQLAlchemy, pgvector extension
  Generative AI       Ollama, `llama3.2:3b`
  Embeddings          Ollama, `nomic-embed-text` (768 dimensions)
  Data processing     Python, pandas, NumPy
  API documentation   FastAPI Swagger UI / OpenAPI
  CI                  GitHub Actions

## System Architecture

``` text
                 ┌────────────────────────────┐
                 │       React + Vite         │
                 │  Dashboard / Tickets /     │
                 │  Agent Console / Refunds   │
                 └─────────────┬──────────────┘
                               │ HTTP
                               ▼
                 ┌────────────────────────────┐
                 │        FastAPI API         │
                 │  Ticket endpoints          │
                 │  AI question endpoint      │
                 └───────┬───────────┬────────┘
                         │           │
                         ▼           ▼
              ┌────────────────┐  ┌─────────────────┐
              │  PostgreSQL    │  │  Ollama         │
              │  SQLAlchemy    │  │  LLM + Embedding│
              │  pgvector      │  │  Models         │
              └────────────────┘  └────────┬────────┘
                                           │
                                           ▼
                                ┌────────────────────┐
                                │ Policy RAG pipeline│
                                │ Retrieve / Assess  │
                                │ / Generate answer  │
                                └────────────────────┘
```

## Data Engineering

The repository contains data-processing scripts and CSV datasets
organized into `backend/data/bronze`, `backend/data/silver`, and
`backend/data/gold`.

The backend application includes scripts for data inspection, cleaning,
Gold-layer preparation, enriched data generation, support-ticket
generation, refund-request generation, validation, and loading data into
PostgreSQL.

The repository includes sample datasets tracked with Git LFS. The
generated support data includes 5,000 support tickets and 1,000 refund
requests. Policy documents are stored under `backend/policies/` and are
processed into policy chunks for retrieval.

## Repository Structure

``` text
ubi-ec27-19-resolvedesk/
├── .github/
│   └── workflows/
│       └── ci.yml
├── backend/
│   ├── app/
│   │   ├── rag/
│   │   │   ├── answer_generator.py
│   │   │   ├── document_loader.py
│   │   │   ├── embedding_store.py
│   │   │   ├── retriever.py
│   │   │   └── evaluation scripts and results
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── main.py
│   │   └── data engineering scripts
│   ├── data/
│   │   ├── bronze/
│   │   ├── silver/
│   │   └── gold/
│   ├── policies/
│   └── requirements.txt
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── screenshots/
└── README.md
```

## Prerequisites

Install the following before running the application:

-   Python 3.12 or a compatible Python version.
-   Node.js 24 (or a compatible version supported by the installed Vite
    release) and npm.
-   PostgreSQL with the `vector` extension available.
-   Ollama.

Pull the models used by the RAG workflow:

``` bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Ensure the Ollama service is running before using the AI endpoint.

## Configuration

Create `backend/.env` using the following template. Replace the
placeholder values with your local PostgreSQL settings.

``` dotenv
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=resolvedesk_db
```

Do not commit the real `.env` file or database credentials.

Create the database `resolvedesk_db` in PostgreSQL, then enable the
vector extension in that database:

``` sql
CREATE EXTENSION IF NOT EXISTS vector;
```

The backend's SQLAlchemy models initialize the application's mapped
tables when the FastAPI application starts. The policy embedding
workflow also expects the `policy_chunks` table to have a PostgreSQL
vector column.

## Run Locally

### 1. Start the backend

Open a terminal at the repository root:

``` powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create `backend/.env` as described in the Configuration section. Start
the API:

``` powershell
python -m uvicorn app.main:app --reload
```

Backend URLs:

-   API root: `http://127.0.0.1:8000/`
-   Health check: `http://127.0.0.1:8000/health`
-   Swagger UI: `http://127.0.0.1:8000/docs`

### 2. Start the frontend

Open a second terminal at the repository root:

``` powershell
cd frontend
npm ci
npm run dev
```

Open the local frontend URL printed by Vite (normally
`http://localhost:5173/`).

### 3. Use the AI support endpoint

With PostgreSQL and Ollama running, the AI endpoint is available at:

``` text
POST http://127.0.0.1:8000/api/ask
```

Example request body:

``` json
{
  "question": "What should I do if my order has not arrived?"
}
```

The endpoint returns an answer and metadata for the retrieved policy
sources. The policy chunks must be loaded and embedded in PostgreSQL
before retrieval can return useful policy context. Use the RAG scripts
in `backend/app/rag/` for the project's policy loading and embedding
workflow.

------------------------------------------------------------------------

## Continuous Integration

A GitHub Actions workflow is configured at `.github/workflows/ci.yml`.
It runs on pushes and pull requests targeting `main`.

The current workflow: - Installs frontend dependencies using `npm ci`. -
Runs the frontend lint command. - Builds the frontend. - Installs
backend dependencies from `backend/requirements.txt`. - Compiles the
backend Python files to check syntax.

A passing workflow confirms these checks; it does not replace
integration testing against a live PostgreSQL database or Ollama
service.

## Current Scope and Limitations

-   AI-generated responses are drafts intended for human review.
-   The reply approval confirmation shown in the UI is not currently
    connected to a customer messaging service and does not persist
    approval state in PostgreSQL.
-   Refund review actions are presented in the frontend prototype and
    are not a live payment/refund integration.
-   The dashboard summary values are currently returned by the API as
    configured summary values; they should not be treated as a live
    analytics aggregation unless connected to the relevant database
    queries.
-   Running the full application requires local PostgreSQL and Ollama
    services; the GitHub Actions workflow performs build, lint,
    dependency, and syntax checks only.

## Future Enhancements

-   Persist agent reply approval decisions in PostgreSQL.
-   Integrate an authorized customer messaging service for sending
    approved replies.
-   Implement backend refund review endpoints and persistent approval
    history.
-   Add automated backend and frontend tests, including integration
    tests.
-   Add containerized deployment with Docker Compose.
-   Extend monitoring, logging, and operational error handling.

## License

No license has been specified for this repository. All rights reserved
unless a license is added by the repository owner.
