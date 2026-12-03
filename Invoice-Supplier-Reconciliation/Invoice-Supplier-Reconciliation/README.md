# Autonomous Invoice & Supplier Reconciliation Agent

Production-oriented starter scaffold for an individual developer.

## Stack
Python, FastAPI, Pydantic, SQLAlchemy/SQLite, LangGraph, LangChain + Groq (optional),
PyMuPDF, optional Tesseract OCR, Pandas, ChromaDB scaffold, React + Vite, Pytest.

## Safety
This application reconciles documents and prepares approval recommendations. It does not
authorize or initiate payments. Human approval is required. This is a starter, not a
production-certified accounting system.

## Run backend (Windows PowerShell)
```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn src.reconciliation.api:app --reload
```
Open http://127.0.0.1:8000/docs

## Tests
```powershell
pytest -q
```

## Run frontend
```powershell
cd frontend
npm install
npm run dev
```

Start with the deterministic reconciliation engine and sample payloads in `docs/API_EXAMPLES.md`.
Then add document upload/extraction, policy ingestion for RAG, richer LangGraph routing,
authentication, role-based access, encryption, backups, monitoring and deployment hardening.
