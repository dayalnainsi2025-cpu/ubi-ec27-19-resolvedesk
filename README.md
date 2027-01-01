# ResolveDesk v1.0

**AI-Assisted E-Commerce Customer Support**

ResolveDesk is an AI-assisted customer support application prototype that combines ticket management, an agent workspace, refund-request review, and a Retrieval-Augmented Generation (RAG) assistant grounded in support policy documents.

[![ResolveDesk CI](https://github.com/dayalnainsi2025-cpu/ubi-ec27-19-resolvedesk/actions/workflows/ci.yml/badge.svg)](https://github.com/dayalnainsi2025-cpu/ubi-ec27-19-resolvedesk/actions/workflows/ci.yml)
---

## Table of Contents

1. Overview
2. Features
3. Technology Stack
4. System Architecture
5. Repository Structure
6. Prerequisites
7. Installation and Setup (Docker)
8. Data Pipeline and Database Initialization
9. RAG and AI Model Setup
10. Run Locally Without Docker
11. Application URLs
12. Troubleshooting
13. Continuous Integration
14. Limitations
15. Future Enhancements

---

## 1. Overview

ResolveDesk brings customer-support workflows into one interface.

- Browse, search and manage support tickets.
- Create support tickets through the application and backend API.
- View customer and order context in the agent console.
- Generate AI-assisted response drafts using local Ollama models.
- Retrieve relevant policy passages with source metadata.
- Review refund requests through a dedicated interface.

The application uses React, FastAPI, PostgreSQL with pgvector, and Ollama.

## 2. Features

### Ticket Management
- View and search support tickets.
- Filter tickets by category, priority and status.
- Create new support tickets.
- Validate customer and order identifiers through the backend.

### Agent Console
- View customer and order information.
- Generate AI-assisted customer response drafts.
- Review and edit generated replies.
- Display retrieved policy references.

### RAG-Based AI Assistant
The RAG workflow includes:
1. Loading policy documents.
2. Splitting documents into meaningful text chunks.
3. Generating embeddings using `nomic-embed-text`.
4. Storing embeddings in PostgreSQL using pgvector.
5. Retrieving relevant policy chunks.
6. Assessing whether the retrieved evidence is sufficient.
7. Generating answers using `llama3.2:3b`.

### Refund Review
- View refund requests.
- Display customer, order and refund information.
- Review request details and statuses.

## 3. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React 19, Vite 8 |
| Backend | Python, FastAPI, Uvicorn |
| Database | PostgreSQL 16 |
| Vector Search | pgvector |
| ORM | SQLAlchemy |
| Data Processing | Pandas, NumPy |
| LLM | Ollama, llama3.2:3b |
| Embeddings | nomic-embed-text |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |

## 4. System Architecture

```text
React + Vite Frontend
         |
         | HTTP
         v
      FastAPI
         |
         +------------------+
         |                  |
         v                  v
    PostgreSQL           Ollama
     + pgvector         LLM + Embeddings
         |                  |
         +--------+---------+
                  |
             RAG Pipeline
        Retrieve / Assess / Generate
```

## 5. Repository Structure

```text
ubi-ec27-19-resolvedesk/
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- backend/
|   |-- app/
|   |   |-- rag/
|   |   |   |-- document_loader.py
|   |   |   |-- embedding_store.py
|   |   |   |-- retriever.py
|   |   |   |-- answer_generator.py
|   |   |   |-- evaluation scripts
|   |   |
|   |   |-- main.py
|   |   |-- database.py
|   |   |-- models.py
|   |   |-- clean_data.py
|   |   |-- build_gold.py
|   |   |-- build_gold_enriched.py
|   |   |-- load_data.py
|   |   |-- load_transaction_data.py
|   |   |-- generate_tickets.py
|   |   |-- generate_refund_requests.py
|   |
|   |-- data/
|   |   |-- bronze/
|   |   |-- silver/
|   |   |-- gold/
|   |
|   |-- policies/
|   |-- .env.example
|   |-- Dockerfile
|   |-- init.sql
|
|-- frontend/
|   |-- src/
|   |-- public/
|   |-- package.json
|   |-- package-lock.json
|   |-- Dockerfile
|
|-- screenshots/
|-- docker-compose.yml
|-- requirements.txt
|-- SYSTEM_REQUIREMENTS.md
|-- README.md
```

## 6. Prerequisites

### Recommended software

Install the following software on your Windows 10/11 computer:

| Software | Recommended version |
|---|---|
| Git | Latest |
| Git LFS | Latest |
| Docker Desktop | Latest |
| Python | 3.12 |
| Node.js | 24 |
| npm | Included with Node.js |
| Ollama | Latest |

Useful installation links:

- Git: https://git-scm.com/downloads
- Git LFS: https://git-lfs.com/
- Docker Desktop: https://www.docker.com/products/docker-desktop/
- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/
- Ollama: https://ollama.com/download

Docker Desktop should be running before executing Docker commands.

## 7. Installation and Setup (Docker)

Docker is the recommended way to run ResolveDesk because it starts PostgreSQL with pgvector, the FastAPI backend and the React frontend.

### Step 1: Clone the repository

Open PowerShell:

```powershell
git lfs install
git clone https://github.com/dayalnainsi2025-cpu/ubi-ec27-19-resolvedesk.git
cd ubi-ec27-19-resolvedesk
git lfs pull
```

Git LFS downloads the datasets stored using Git Large File Storage.

### Step 2: Download the AI models

Install Ollama and open PowerShell.

Download the models:

```powershell
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Verify:

```powershell
ollama list
```

### Step 3: Start Ollama for Docker

The backend container needs to communicate with Ollama running on the Windows host.

In a PowerShell window, run:

```powershell
$env:OLLAMA_HOST="0.0.0.0:11434"
ollama serve
```

Keep this terminal running while using AI features through Docker.

Only expose Ollama on a trusted network and apply appropriate firewall restrictions.

### Step 4: Start the application

Open another PowerShell window at the project root.

Build and start all containers:

```powershell
docker compose up -d --build
```

Check container status:

```powershell
docker compose ps
```

Wait until the database reports healthy and the backend and frontend are running.

### Step 5: Initialize and load project data

The application containers create the database tables, but the sample data must also be loaded.

Run the commands in the following order:

```powershell
docker compose exec backend python -m app.clean_data
```

```powershell
docker compose exec backend python -m app.build_gold
```

```powershell
docker compose exec backend python -m app.build_gold_enriched
```

```powershell
docker compose exec backend python -m app.load_data
```

```powershell
docker compose exec backend python -m app.load_transaction_data
```

```powershell
docker compose exec backend python -m app.generate_tickets
```

```powershell
docker compose exec backend python -m app.generate_refund_requests
```

These commands process the supplied datasets, populate PostgreSQL and generate the synthetic support and refund records.

**Important:** Run the data-loading commands only once for a fresh database. Several scripts intentionally stop when records already exist to prevent duplicate insertion.

### Step 6: Generate policy embeddings

After the database and policy table are initialized, run:

```powershell
docker compose exec backend python -m app.rag.embedding_store
```

This command:
- Loads the five Markdown policy documents.
- Splits the documents into chunks.
- Generates 768-dimensional embeddings.
- Stores the chunks and embeddings in PostgreSQL.

Make sure Ollama is running and `nomic-embed-text` is available.

### Step 7: Open ResolveDesk

Open your browser:

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- Swagger documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

The AI-assisted response feature requires Ollama to remain available.

---

## 8. Data Pipeline and Database Initialization

ResolveDesk follows a Bronze-Silver-Gold data engineering approach.

### Bronze Layer
Contains the original Olist e-commerce CSV datasets.

### Silver Layer
Run:

```powershell
python -m app.clean_data
```

This step:
- Cleans customer and order datasets.
- Renames columns.
- Removes duplicate identifiers.
- Converts timestamp fields.
- Validates customer-order relationships.

### Gold Layer
Run:

```powershell
python -m app.build_gold
```

This creates the customer-order master dataset and calculates delivery status.

### Enriched Gold Layer
Run:

```powershell
python -m app.build_gold_enriched
```

This enriches the master dataset with product, order-item and payment information.

### Synthetic Support Data
Run:

```powershell
python -m app.generate_tickets
python -m app.generate_refund_requests
```

The project generates 5,000 synthetic support tickets and refund requests based on the processed order data.

### Database Loading

The loading scripts are:

```powershell
python -m app.load_data
python -m app.load_transaction_data
```

They populate customers, orders, products, order items and payment information.

---

## 9. RAG and AI Model Setup

ResolveDesk uses five Markdown policy documents stored under `backend/policies/`.

| Model | Purpose |
|---|---|
| llama3.2:3b | AI response generation |
| nomic-embed-text | Text embeddings |

Embedding dimensions: 768.

To index the policy documents:

```powershell
python -m app.rag.embedding_store
```

The database uses pgvector to store and retrieve policy embeddings.

The RAG assistant uses retrieved policy evidence to generate grounded response drafts. When evidence is insufficient, the system can abstain rather than invent policy information.

---

## 10. Run Locally Without Docker

If you prefer to run the frontend and backend directly on Windows, you can use this alternative setup.

You must have Python 3.12, Node.js, PostgreSQL with pgvector, and Ollama installed.

### Step 1: Configure PostgreSQL

Create a database named:

```text
resolvedesk_db
```

Enable the vector extension:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Initialize the policy table using the SQL in:

```text
backend/init.sql
```

The backend creates its SQLAlchemy model tables when the FastAPI application starts.

### Step 2: Configure the backend

From the project root:

```powershell
Copy-Item backend\.env.example backend\.env
```

Edit `backend/.env` with your PostgreSQL credentials:

```env
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=resolvedesk_db
```

### Step 3: Install backend dependencies

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r ..\requirements.txt
```

### Step 4: Run the backend

From the `backend` directory:

```powershell
python -m uvicorn app.main:app --reload
```

### Step 5: Install frontend dependencies

Open another PowerShell window at the project root:

```powershell
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

### Step 6: Load data and index policies

With PostgreSQL and Ollama running, execute the data pipeline and embedding commands from the `backend` directory in the order described in Sections 8 and 9.

---

## 11. Application URLs

| Service | URL |
|---|---|
| React Frontend | http://localhost:5173 |
| FastAPI Backend | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| Health Endpoint | http://localhost:8000/health |

---

## 12. Troubleshooting

### 1. Docker daemon is not running

**Error:** Cannot connect to the Docker daemon.

**Solution:**
- Open Docker Desktop.
- Wait until Docker reports that it is running.
- Verify:

```powershell
docker info
```

### 2. Port already in use

**Error:** Address already in use or port allocation failed.

ResolveDesk uses:
- 5173: Frontend
- 8000: Backend
- 5433: Docker PostgreSQL

Check port usage:

```powershell
netstat -ano | findstr :8000
```

Replace `8000` with the port you need to investigate. Stop the conflicting application or adjust the corresponding port mapping.

### 3. PostgreSQL connection failed

Check:
- The database container is running.
- The database is healthy.
- The database credentials match the configuration.
- The backend is using the correct database host and port.

For Docker, inspect:

```powershell
docker compose logs db
```

```powershell
docker compose logs backend
```

For local execution, verify the values in `backend/.env`.

### 4. Python ModuleNotFoundError

**Error:** No module named 'app' or another Python module.

**Solution:**
- Activate the Python virtual environment.
- Change to the `backend` directory.
- Install dependencies:

```powershell
pip install -r ..\requirements.txt
```

Run application modules using:

```powershell
python -m app.module_name
```

### 5. Ollama connection failed

**Error:** Could not connect to Ollama.

**Solution:**
- Confirm Ollama is installed.
- Keep the Ollama service running.
- Verify installed models:

```powershell
ollama list
```

- Download missing models:

```powershell
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

For Docker, ensure Ollama is listening on the host interface and accessible through `host.docker.internal:11434`.

### 6. Policy embeddings are missing

**Problem:** The AI assistant cannot retrieve relevant policy information.

**Solution:**

Run the embedding indexing command again:

```powershell
docker compose exec backend python -m app.rag.embedding_store
```

For local execution, run it from `backend`:

```powershell
python -m app.rag.embedding_store
```

Check that the five policy files exist and that the database has the `vector` extension.

### 7. Dataset file not found

**Error:** FileNotFoundError while processing CSV datasets.

**Solution:**
- Ensure Git LFS is installed.
- Run:

```powershell
git lfs pull
```

- Check that the expected files exist in `backend/data/bronze/`.

### 8. Duplicate data insertion

**Error:** The script reports that records already exist.

**Solution:**

Several data-loading and generation scripts prevent duplicate insertion.

Do not rerun the pipeline on a database that already contains data.

For a fresh Docker test database, you can remove the existing database volume and recreate it:

```powershell
docker compose down -v
docker compose up -d --build
```

**Warning:** `docker compose down -v` permanently deletes the Docker database volume and its stored data. Only use it when you intentionally want a fresh database.

### 9. Frontend dependencies or build errors

From the frontend directory:

```powershell
npm install
npm run lint
npm run build
```

If dependencies are inconsistent, try:

```powershell
npm ci
```

### 10. Frontend cannot communicate with backend

Check:
- The backend is running.
- The backend health endpoint responds.
- The frontend is configured to call the correct API URL.
- The backend CORS configuration allows the frontend origin.

---

## 13. Continuous Integration

GitHub Actions is configured in:

```text
.github/workflows/ci.yml
```

The workflow performs:
- Frontend dependency installation.
- Frontend linting.
- Frontend production build.
- Backend dependency installation.
- Backend Python syntax compilation.

The CI workflow does not replace integration testing against a live PostgreSQL database or Ollama service.

---

## 14. Current Scope and Limitations

- AI-generated replies are drafts intended for human review.
- Reply approval confirmation is currently a frontend interaction; it does not send messages to customers or persist approval records in PostgreSQL.
- Refund review actions are a frontend prototype, not a live payment/refund integration.
- Dashboard summary values are configured summary values rather than a complete live analytics aggregation.
- Full AI functionality requires a running Ollama service and indexed policy embeddings.

## 15. Future Enhancements

- Persist agent reply approval decisions.
- Integrate a customer messaging service.
- Implement backend refund review endpoints.
- Add automated backend and frontend tests.
- Improve monitoring, logging and error handling.
- Extend deployment and production-readiness features.

---

## Screenshots

## Application Screenshots

### Dashboard and Support Tickets
![Support Tickets](screenshots/Support_tickets.webp)

### Agent Console
![Agent Console](screenshots/Agent_console.webp)

### AI-Generated Reply
![Generate AI Reply](screenshots/Generate_AI_reply.webp)

### Create New Ticket
![Create New Ticket](screenshots/Create_new_ticket.webp)

### Refund Approvals
![Refund Approvals](screenshots/Refund_approvals.webp)

### Refund Rejection
![Refund Approval Rejection](screenshots/Refund_approvals_reject.webp)

### Approved Reply
![Reply Approved](screenshots/Reply_approved.webp)

### Backend API Documentation
![ResolveDesk API](screenshots/ResolveDesk_API.webp)

They include:
- Support ticket management
- Agent console
- AI response generation
- Reply approval interface
- Refund review
- Ticket creation
- FastAPI Swagger documentation

---

**Project:** ResolveDesk – AI-Assisted E-Commerce Customer Support  
**Organization:** UsefulBI  
**Repository:** https://github.com/dayalnainsi2025-cpu/ubi-ec27-19-resolvedesk
