ResolveDesk - System Requirements



1\. Operating System

\- Windows 10/11 (64-bit)



2\. Programming Languages and Runtime

\- Python 3.12 (recommended)

\- Node.js 26.15.0

\- npm 11.21.3



3\. Database

\- PostgreSQL 16.16

\- pgvector extension

\- Docker PostgreSQL image: pgvector/pgvector:pg16

\- Host port: 5433

\- Container port: 5432



4\. Backend Technologies

\- FastAPI

\- Uvicorn

\- SQLAlchemy

\- Psycopg

\- Pandas

\- NumPy

\- Pydantic

\- Python-dotenv

\- Ollama Python client



5\. Frontend Technologies

\- React 19.3.1

\- React DOM 19.3.1

\- Vite 8.4.3

\- React Router DOM 7.18.7

\- Oxlint 1.97.0



6\. Generative AI and RAG

\- Ollama 0.40.25

\- LLM Model: llama3.2:3b

\- Embedding Model: nomic-embed-text

\- Embedding Dimensions: 768



7\. Containerization

\- Docker 29.10.2

\- Docker Compose 5.8.1

\- Docker Desktop with WSL 2



8\. Python Dependencies

Install using:

pip install -r requirements.txt



9\. Frontend Dependencies

Install using:

cd frontend

npm install



10\. AI Model Installation

Run these commands:

ollama pull llama3.2:3b

ollama pull nomic-embed-text



11\. Environment Configuration

\- Configure backend/.env using backend/.env.example.

\- Set the required database connection details.

\- Keep Ollama running for AI features.



12\. Important Notes

\- Python, Node.js, PostgreSQL, pgvector and Ollama must be installed separately.

\- Python packages are managed through requirements.txt.

\- Frontend packages are managed through frontend/package.json.

\- Ollama models must be downloaded separately.

\- Docker deployment uses a separate PostgreSQL container.

\- Python 3.12 is the recommended backend runtime.



Project: ResolveDesk - AI-Assisted E-Commerce Customer Support

Organization: UsefulBI

