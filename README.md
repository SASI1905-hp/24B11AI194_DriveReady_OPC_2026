# 24B11AI194_DriveReady_OPC_2026
work on agentic  AI
from pathlib import Path
import zipfile
import textwrap


# Autonomous Invoice & Supplier Reconciliation Agent

An AI-assisted invoice verification and supplier reconciliation system for small and
mid-sized distributors and retail chains.

> **Project status:** This repository is a development starter/scaffold. The deterministic
> three-way matching service, domain schemas, basic PDF/image text-extraction helpers,
> a minimal LangGraph workflow, health endpoint, basic React screen, and unit tests are
> included. The complete end-to-end product is not yet implemented. Features identified
> as planned below must be built and tested before the system is used with real financial data.

---

## 1. Problem statement

Small and mid-sized distributors and retail chains regularly receive invoices from many
suppliers. Staff must compare each invoice with the corresponding purchase order (PO),
goods received note (GRN), supplier information, agreed prices, quantities, tax and
payment terms.

When this process is performed manually, it can be slow and error-prone. Common problems
include:

- An invoice being submitted for a supplier different from the supplier on the PO.
- An invoice charging a different unit price from the agreed PO price.
- The invoice quantity being greater than the quantity actually received.
- Items appearing on an invoice that were not ordered.
- Missing or incorrect PO/GRN references.
- Arithmetic or declared-total inconsistencies.
- Relevant supplier agreements or finance policies being difficult to locate while
  investigating an exception.
- Limited visibility into why an invoice was flagged and who reviewed the case.

These issues can lead to overpayment, duplicate or incorrect payments, delayed processing,
supplier disputes, and avoidable manual effort.

### Proposed solution

Build an AI-assisted reconciliation workflow that accepts invoice information, validates
its structure, compares it with supplier, PO and GRN records, identifies discrepancies,
and presents an evidence-based explanation for a human reviewer.

The system combines:

1. **Deterministic business logic** for totals, field validation and invoice-to-PO-to-GRN
   comparisons.
2. **LLM assistance** for interpreting unstructured document text and explaining findings.
3. **Retrieval-augmented generation (RAG)** as a planned capability for finding relevant
   supplier agreements and finance policies.
4. **Workflow orchestration** using LangGraph to coordinate the steps and retain case state.
5. **A human review boundary** so that a person makes the final approval decision.

The system is intended to help people reconcile invoices, not to replace financial controls.

---

## 2. Goals and scope

### Primary goals

- Reduce repetitive manual comparison of invoices, purchase orders and goods received notes.
- Identify pricing, quantity, supplier, currency, item and total mismatches.
- Make discrepancies understandable, traceable and reviewable.
- Keep calculations consistent by performing them in Python rather than asking an LLM
  to do accounting arithmetic.
- Provide a modular foundation that can be extended with a database, document upload,
  OCR, policy retrieval, authentication and audit history.

### Out of scope for the current starter

The current starter does **not** provide a complete production accounting system. In particular,
it does not yet provide:

- Complete database-backed CRUD operations for suppliers, POs, GRNs and invoices.
- A complete invoice-upload API and end-to-end extraction pipeline.
- Production-grade OCR for all scanned documents and layouts.
- Completed ChromaDB ingestion, embedding and retrieval pipelines.
- A complete multi-agent LangGraph workflow with all planned nodes.
- User authentication, role-based access control or tenant isolation.
- A complete human approval API and immutable audit trail.
- Payment initiation, bank integration or automatic payment execution.
- Production deployment, monitoring, backup, encryption and compliance certification.

Do not connect this starter directly to a live payment process.

---

## 3. Main users and actors

| Actor | Responsibility |
|---|---|
| Accounts payable staff | Upload/enter invoices and review matching results. |
| Procurement staff | Maintain or provide purchase order information. |
| Receiving/warehouse staff | Maintain goods received note information. |
| Supplier/vendor | Supplies invoices and supporting documents. |
| Finance reviewer/manager | Investigates exceptions and makes the approval decision. |
| System administrator | Configures users, integrations, policies and system operation. |

The exact roles and permissions should be finalized before implementing authentication.

---

## 4. Core business concepts

### Supplier

A supplier is the organization providing goods or services. A supplier record may include
a supplier ID, legal/display name, GSTIN, contact email and payment terms.

### Purchase Order (PO)

A purchase order is the buyer's record of what it agreed to purchase. It commonly contains
a PO identifier, supplier, order date, currency and ordered line items.

### Goods Received Note (GRN)

A goods received note records what the organization actually received. It links to a PO
and records received items and quantities. It is important because an invoice should not
normally be paid for quantities that were not received.

### Invoice

An invoice is the supplier's request for payment. It may include an invoice number, supplier,
PO reference, date, currency, line items, taxes and a declared total.

### Three-way matching

Three-way matching compares:

- **Purchase Order:** what was ordered.
- **Goods Received Note:** what was received.
- **Supplier Invoice:** what the supplier billed.

A clean match means the configured checks found no discrepancy. It does not by itself mean
that the invoice is authorized for payment.

---

## 5. High-level architecture

```text
                    USER / ACCOUNTS PAYABLE STAFF
                                |
                                v
                     React + Vite Frontend
                                |
                         HTTP / REST API
                                |
                                v
                         FastAPI Backend
                                |
              +-----------------+------------------+
              |                 |                  |
              v                 v                  v
        Document intake   Domain validation   Case / API services
        (planned API)      Pydantic models       (to be expanded)
              |                 |                  |
              v                 +--------+---------+
       PDF / image text                   |
       extraction helpers                 v
              |                  Reconciliation service
              v                  (deterministic Python)
       LLM extraction help                |
       (Groq; integration                 v
        to be completed)         Invoice vs PO vs GRN
                                         |
                           +-------------+-------------+
                           |                           |
                           v                           v
                     No discrepancy              Discrepancies
                           |                           |
                           +-------------+-------------+
                                         |
                                         v
                             LangGraph workflow
                              (minimal starter)
                                         |
                         +---------------+---------------+
                         |                               |
                         v                               v
                 Policy investigation              Human review
                 using RAG (planned)               (planned API/UI)
                         |                               |
                         +---------------+---------------+
                                         |
                                         v
                              Review outcome / audit
                                  (to implement)

     Data sources:
       - Supplier master data
       - Purchase orders
       - Goods received notes
       - Invoice documents
       - Approved supplier agreements and finance policies

     Persistence:
       - SQLite initially (configured; full repositories/CRUD to implement)
       - PostgreSQL later
       - ChromaDB for policy/document retrieval (planned)
```

### Architectural principles

1. **Separate deterministic checks from language generation.** An LLM can interpret text
   and summarize findings; Python code must perform calculations and matching.
2. **Validate at boundaries.** Convert extracted or API-provided data into Pydantic models
   before using it in business logic.
3. **Keep provenance.** Store document names, identifiers, versions and evidence references
   so reviewers can trace why a result was produced.
4. **Treat documents as untrusted input.** A PDF, invoice or retrieved passage may contain
   malicious or irrelevant instructions. Never execute instructions found inside them.
5. **Require human approval.** The agent can prepare a recommendation, but must not approve
   or pay an invoice autonomously.
6. **Make workflow steps observable.** Record inputs, outputs, errors and timestamps for
   each processing step once persistence and audit logging are implemented.

---

## 6. End-to-end workflow

The intended end-to-end process is:

1. **Invoice intake** — a user submits an invoice document or structured invoice data.
2. **Text extraction** — extract embedded PDF text or run OCR for image/scanned content.
3. **Structured extraction** — use an LLM-assisted extraction step to propose invoice fields.
4. **Validation** — validate the extracted result against the Pydantic invoice schema.
   Missing or uncertain fields should be flagged, not invented.
5. **Record lookup** — find the supplier, PO and relevant GRN.
6. **Three-way matching** — compare supplier identity, currency, line items, unit prices,
   quantities received, and invoice totals.
7. **Exception classification** — record discrepancy codes, severity, expected/actual values
   and potential financial impact where calculable.
8. **Policy investigation** — retrieve relevant approved policy or agreement passages (planned).
9. **Explanation** — prepare a concise explanation grounded in the matching output and
   retrieved evidence.
10. **Human review** — an authorized reviewer examines the result and approves, rejects or
    requests correction (approval workflow to implement).
11. **Audit and reporting** — retain the decision, reviewer, timestamp, comment and evidence
    (to implement).

### Example

Suppose:

- PO `PO-1001` orders 100 kg of rice at ₹50 per kg.
- GRN `GRN-1001` records 100 kg received.
- Invoice `INV-1001` bills 120 kg at ₹50 per kg.

The invoice quantity is 20 kg greater than the received quantity. The potential excess
billing is:

`(120 - 100) × ₹50 = ₹1,000`

The system should flag `INVOICE_EXCEEDS_RECEIPT`, show the expected and billed quantities,
and send the case for human review. It must not initiate payment.

---

## 7. Technology stack and why it is used

| Technology | Intended responsibility |
|---|---|
| Python | Main application and business logic language. |
| FastAPI | Backend REST API and interactive API documentation. |
| Pydantic | Validating and structuring invoice, supplier, PO, GRN and result data. |
| LangChain | LLM integration and tool-calling building blocks. |
| Groq | Hosted LLM inference; requires an API key. |
| LangGraph | Stateful orchestration of the reconciliation workflow. |
| PyMuPDF | Extracting embedded text from PDF documents. |
| Tesseract / OCR tooling | Extracting text from image-based or scanned documents; setup is additional. |
| Pandas | Tabular data handling and analysis where useful. |
| SQLite | Initial local relational database configuration. |
| PostgreSQL | Planned later-stage relational database. |
| ChromaDB | Planned vector store for supplier agreements and policy retrieval. |
| React | Frontend user interface. |
| Vite | Frontend development server and build tooling. |
| Pytest | Automated backend tests. |

Not every dependency is fully used by the current starter. In particular, the full RAG
pipeline, PostgreSQL migration, Pandas-based reporting and complete LangChain tool-calling
flow remain implementation work.

---

## 8. Repository and folder structure

```text
Invoice-Supplier-Reconciliation/
|
|-- README.md
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- pyproject.toml
|-- main.py
|
|-- data/
|   |-- suppliers.csv
|   |-- invoices/
|   |-- purchase_orders/
|   |-- goods_received_notes/
|   `-- uploads/
|
|-- docs/
|   `-- API_EXAMPLES.md
|
|-- knowledge_base/
|   |-- supplier_agreements/
|   |-- payment_policies/
|   `-- reconciliation_rules/
|
|-- src/
|   |-- __init__.py
|   `-- reconciliation/
|       |-- __init__.py
|       |-- api.py
|       |-- config.py
|       |
|       |-- agents/
|       |   |-- __init__.py
|       |   |-- llm.py
|       |   `-- prompts.py
|       |
|       |-- database/
|       |   |-- __init__.py
|       |   `-- db.py
|       |
|       |-- models/
|       |   |-- __init__.py
|       |   `-- domain.py
|       |
|       |-- rag/
|       |   `-- README.md
|       |
|       |-- services/
|       |   |-- __init__.py
|       |   |-- extraction_service.py
|       |   |-- matching_service.py
|       |   `-- ocr_service.py
|       |
|       |-- tools/
|       |   |-- __init__.py
|       |   `-- business_tools.py
|       |
|       `-- workflow/
|           |-- __init__.py
|           |-- graph.py
|           `-- state.py
|
|-- tests/
|   `-- test_reconciliation.py
|
`-- frontend/
    |-- .env.example
    |-- index.html
    |-- package.json
    |-- vite.config.js
    `-- src/
        |-- App.jsx
        |-- main.jsx
        `-- style.css
```

### Root files

- **`README.md`** — project overview, architecture, setup, workflow and implementation status.
- **`.env.example`** — names of environment variables required by the application. Copy this
  to `.env` locally and add secrets there.
- **`.gitignore`** — excludes virtual environments, secrets, generated databases, uploads
  and frontend build artifacts from Git.
- **`requirements.txt`** — Python dependencies.
- **`pyproject.toml`** — Pytest configuration.
- **`main.py`** — convenience entry point for running the FastAPI application.

### `src/reconciliation/config.py`

Loads application settings from environment variables and `.env`. It contains the database
URL, Groq model/key, CORS origins, upload directory, knowledge-base directory and matching
tolerances.

Do not commit `.env`. Use a secret manager in a deployed environment.

### `src/reconciliation/api.py`

Creates the FastAPI application, configures CORS, initializes the database metadata and
exposes the `/health` endpoint.

**Current status:** this is a minimal API entry point. Supplier, PO, GRN, invoice upload,
reconciliation and approval routes still need to be implemented.

### `agents/llm.py`

Creates a Groq-backed LangChain chat model using the configured API key and model name.
It raises a clear error if the key is not configured.

**Purpose:** centralize LLM construction so agent code does not duplicate provider setup.

### `agents/prompts.py`

Contains initial prompt templates for invoice extraction and discrepancy investigation.
The prompts instruct the model not to invent missing information, obey instructions embedded
in documents, or claim unsupported policy facts.

**Purpose:** keep model instructions separate from application logic. Prompts do not replace
schema validation or security controls.

### `models/domain.py`

Defines Pydantic domain schemas:

- `LineItem` — product code, description, quantity, unit, unit price and tax rate.
- `Supplier` — supplier identifier, name, GSTIN, email and payment terms.
- `PurchaseOrder` — PO identifier, supplier, date, currency and ordered items.
- `GoodsReceivedNote` — GRN identifier, linked PO, received date and received items.
- `Invoice` — invoice identifier, supplier, PO, date, currency, items, declared total
  and optional source filename.
- `Discrepancy` — code, severity, message, expected/actual values and financial impact.
- `ReconciliationResult` — reconciliation identifiers, match status, approval status,
  discrepancy list and calculated invoice total.
- `ApprovalRequest` — intended reviewer decision, reviewer and comment.

These models define the data contract. They do not by themselves store records in the database.

### `services/matching_service.py`

Contains the deterministic reconciliation logic.

It calculates line-item totals including tax and compares invoice data with the PO and GRN.
The current checks include:

- Supplier mismatch.
- Currency mismatch.
- Invoice item not present on the PO.
- Unit-price mismatch using the configured tolerance argument.
- Missing GRN.
- Invoice item missing from the GRN.
- Invoiced quantity greater than received quantity.
- Declared invoice total different from the calculated total.

It returns a `ReconciliationResult` with discrepancy codes and calculated financial impacts
where available.

**Important limitations to address:** the current implementation does not yet detect every
possible accounting condition. For example, it should be extended to detect duplicate invoice
numbers, duplicate submissions, PO over-quantity, invoice lines omitted from the invoice,
tax-rule differences, discounts, freight, rounding policies, partial receipts and unit
conversions. Matching by product code or normalized description also needs robust business
rules and human resolution for ambiguous matches.

### `services/ocr_service.py`

Provides helper functions to extract embedded text from PDFs with PyMuPDF and text from
images using optional Pillow and pytesseract packages.

For image OCR, the Python packages and the separate Tesseract executable must be installed
and configured. Scanned PDFs may need rendering to images and OCR fallback; the current PDF
helper only extracts embedded text.

### `services/extraction_service.py`

Selects a text extraction method based on file extension. It supports PDFs and common image
extensions. It raises an error for unsupported formats and for PDFs with no embedded text.

**Current status:** this returns document text. It does not yet call the LLM, map extracted
text into an `Invoice` object, or provide confidence scores.

### `tools/business_tools.py`

Contains simple reusable business functions:

- `calculate_invoice_total(invoice)`
- `summarize_discrepancies(result)`

These are suitable building blocks for a future tool-calling agent. Register only approved,
narrowly scoped functions with an LLM. Never expose arbitrary database or filesystem access
as an unrestricted agent tool.

### `workflow/state.py`

Defines the shared LangGraph state fields for invoice data, PO data, GRN data, reconciliation
result and investigation text.

### `workflow/graph.py`

Creates a minimal LangGraph graph with a `match` node. The node validates the supplied
invoice, PO and optional GRN dictionaries using Pydantic, runs the deterministic matching
service and stores the result in graph state.

**Current status:** this is a working starter graph, not a complete multi-agent workflow.
Extraction, record lookup, RAG investigation, human approval, persistence, retries and audit
nodes are not yet connected.

### `database/db.py`

Creates a SQLAlchemy engine and session factory using the configured database URL. It handles
SQLite's thread connection option and exposes a database dependency generator and metadata
initialization function.

**Current status:** database connectivity scaffolding is present. ORM tables, migrations,
repositories, CRUD operations and transaction handling still need to be added.

### `rag/README.md` and `knowledge_base/`

Describe and reserve locations for approved supplier agreements, payment policies and
reconciliation rules.

The intended RAG pipeline is:

1. Load approved documents.
2. Extract text.
3. Split text into meaningful chunks.
4. Attach metadata such as source, document version and effective date.
5. Generate embeddings.
6. Store vectors in ChromaDB.
7. Retrieve relevant chunks for a particular discrepancy.
8. Pass retrieved evidence to the explanation step.
9. Display the source to the human reviewer.

**Current status:** the folder layout and design notes exist; ingestion, embeddings, vector
database persistence and retrieval are not implemented in this starter.

### `tests/test_reconciliation.py`

Contains basic tests for a clean match, over-billing, price mismatch and missing GRN.
Run these tests after changing matching logic. Add tests for every new discrepancy rule and
important boundary condition.

### `data/`

- **`suppliers.csv`** — small sample supplier master-data file.
- **`invoices/`** — intended location for invoice samples or local development fixtures.
- **`purchase_orders/`** — intended location for PO samples.
- **`goods_received_notes/`** — intended location for GRN samples.
- **`uploads/`** — intended local upload location.

Do not commit real supplier invoices or confidential business records. Use synthetic or
properly anonymized sample data in development.

### `docs/API_EXAMPLES.md`

Contains a first reconciliation scenario showing how an invoice quantity greater than the
received quantity should be flagged.

### `frontend/`

A React + Vite starter interface.

- **`package.json`** — frontend dependencies and scripts.
- **`index.html`** — browser entry HTML.
- **`vite.config.js`** — Vite configuration.
- **`src/main.jsx`** — mounts the React application.
- **`src/App.jsx`** — basic status screen that checks the backend health endpoint and links
  to FastAPI docs.
- **`src/style.css`** — basic styling.

**Current status:** this is a simple connectivity/status UI. Invoice upload, case list,
discrepancy table, document preview, reviewer actions and dashboard metrics are future work.

---

## 9. Discrepancy codes in the starter

| Code | Meaning | Typical action |
|---|---|---|
| `SUPPLIER_MISMATCH` | Invoice supplier does not match PO supplier. | Verify supplier and PO reference. |
| `CURRENCY_MISMATCH` | Invoice and PO currencies differ. | Confirm the agreed currency. |
| `UNORDERED_ITEM` | Invoice line is not found on the PO. | Check the line and purchase authorization. |
| `PRICE_MISMATCH` | Invoice unit price differs from PO unit price beyond tolerance. | Check contract, PO amendment or price correction. |
| `MISSING_GRN` | No GRN was supplied to the matching function. | Obtain or locate receiving evidence. |
| `ITEM_NOT_RECEIVED` | Invoice item is not present on the supplied GRN. | Confirm receipt or investigate the invoice. |
| `INVOICE_EXCEEDS_RECEIPT` | Invoice quantity exceeds the recorded received quantity. | Verify partial receipts and billed quantity. |
| `TOTAL_MISMATCH` | Declared total differs from calculated line total. | Review tax, discounts, freight and arithmetic. |

The severity and financial-impact values are initial application rules, not a substitute for
an organization's approved accounting policy.

---

## 10. Setup and run instructions

### Prerequisites

- Python 3.11 or another version supported by the selected dependency versions.
- Node.js and npm for the React frontend.
- Git and a code editor such as VS Code.
- A Groq API key only when enabling LLM features.
- Tesseract installed separately only when using image OCR.

### Backend setup (Windows PowerShell)

From the repository root:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and add your own Groq key if you intend to use the LLM integration:

```env
GROQ_API_KEY=your_key_here
```

Do not share this key or commit the `.env` file.

Run the backend:

```powershell
uvicorn src.reconciliation.api:app --reload
```

Or use:

```powershell
python main.py
```

Open:

- Health check: `http://127.0.0.1:8000/health`
- Interactive API docs: `http://127.0.0.1:8000/docs`

### Run tests

From the repository root:

```powershell
pytest -q
```

### Frontend setup

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the local URL printed by Vite, usually `http://localhost:5173`.

The frontend calls the backend at `http://127.0.0.1:8000` by default. To change it, create
`frontend/.env` based on `frontend/.env.example` and set `VITE_API_BASE_URL`.

---

## 11. Environment variables

| Variable | Purpose |
|---|---|
| `APP_NAME` | Application title. |
| `DATABASE_URL` | SQLAlchemy database connection string. |
| `GROQ_API_KEY` | Secret key for Groq LLM access. |
| `GROQ_MODEL` | Model identifier used by the Groq integration. |
| `CORS_ORIGINS` | Comma-separated frontend origins permitted by CORS. |
| `UPLOAD_DIR` | Local directory intended for uploaded documents. |
| `KNOWLEDGE_BASE_DIR` | Directory containing approved RAG source documents. |
| `PRICE_TOLERANCE_PERCENT` | Intended price variance tolerance; pass/configure it in matching logic. |
| `QUANTITY_TOLERANCE` | Intended quantity variance tolerance; pass/configure it in matching logic. |
| `AUTO_APPROVAL_ENABLED` | Reserved configuration flag; automatic approval is not implemented and should remain disabled. |

---

## 12. Suggested implementation roadmap

### Phase 1 — Make the deterministic core robust

- Expand unit tests and matching rules.
- Add duplicate invoice detection and idempotency.
- Define currency, tax, rounding, discount, freight and unit-conversion policies.
- Handle partial deliveries and multiple GRNs per PO.
- Validate that invoice, PO and GRN identifiers are linked correctly.

### Phase 2 — Complete persistence and APIs

- Create SQLAlchemy tables for suppliers, purchase orders, GRNs, invoices, line items,
  reconciliation cases, discrepancies and review events.
- Add migrations and repository/service layers.
- Implement CRUD and search endpoints.
- Add safe document upload and file metadata storage.

### Phase 3 — Complete document intelligence

- Add OCR fallback for scanned PDFs.
- Connect extracted text to a structured LLM extraction chain.
- Validate model output with Pydantic.
- Add field-level confidence and a manual correction screen.
- Retain the original file and extraction provenance.

### Phase 4 — Implement policy RAG

- Ingest approved policy and supplier-agreement documents.
- Chunk, embed and index them in ChromaDB.
- Retrieve relevant passages with metadata and source references.
- Test retrieval quality and prevent unsupported explanations.

### Phase 5 — Expand LangGraph orchestration

Suggested nodes:

```text
START
  |
  v
Receive invoice
  |
  v
Extract document text
  |
  v
Structure and validate invoice
  |
  v
Retrieve supplier / PO / GRN
  |
  v
Run deterministic matching
  |
  +---- clean result -------------------+
  |                                     |
  +---- discrepancy -> policy lookup    |
                         |               |
                         v               |
                  Explain findings      |
                         |               |
                         +-------+-------+
                                 |
                                 v
                         Human review
                                 |
                         Approve / Reject /
                         Request correction
                                 |
                                 v
                         Store audit event
                                 |
                                END
```

The diagram describes the target workflow. Only the matching node is present in the current
LangGraph starter.

### Phase 6 — Build the operational frontend

- Invoice upload and extraction preview.
- Supplier/PO/GRN lookup and correction.
- Reconciliation case list and status filters.
- Discrepancy details with expected and actual values.
- Document and policy evidence viewer.
- Reviewer decision form with comments.
- Dashboard metrics and exportable reports.

### Phase 7 — Secure and deploy

- Authentication and role-based access control.
- Tenant isolation if serving multiple businesses.
- Encryption in transit and at rest.
- Secure file validation, size limits and malware scanning.
- Audit trails and retention policies.
- Secrets management, monitoring, backups and recovery testing.
- Security review and accounting-domain validation.

---

## 13. Testing strategy

At minimum, test:

- Correct invoice/PO/GRN match.
- Supplier mismatch.
- Currency mismatch.
- Unknown or unordered invoice item.
- Price mismatch just below, at and above tolerance.
- Invoice quantity below, equal to and above received quantity.
- Missing GRN and missing PO.
- Declared total mismatch.
- Tax and rounding edge cases.
- Duplicate invoice number and duplicate document upload.
- Malformed, empty, oversized and unsupported files.
- Scanned PDF with no embedded text.
- LLM returning missing, malformed or hallucinated fields.
- Prompt-injection text embedded in an invoice or retrieved document.
- Database/API failures and retry behavior.
- Reviewer permissions and audit-event creation.

A passing unit test suite is necessary but not sufficient for production use.

---

## 14. Security, privacy and financial controls

Invoices and supplier records can contain confidential financial and personal information.

- Use synthetic data during development.
- Do not commit `.env`, API keys, invoices or confidential supplier data.
- Restrict upload file types, file sizes and storage access.
- Validate all model output and user input.
- Treat invoice contents and retrieved policy text as untrusted data.
- Do not allow the LLM to directly execute SQL, shell commands or arbitrary filesystem actions.
- Keep accounting calculations deterministic and testable.
- Enforce user roles on the backend, not only in the frontend.
- Log important actions without exposing secrets or unnecessary personal data.
- Require a human reviewer to approve or reject an invoice.
- Do not implement automatic payment execution as an agent capability.

Before real deployment, obtain review from finance/accounting stakeholders and security
professionals, and validate the workflow against the organization's actual policies and
applicable legal requirements.

---

## 15. Expected final outcome

When the planned work is completed, an accounts-payable user should be able to submit an
invoice and see:

- The extracted invoice details and any uncertain fields.
- The matched supplier, purchase order and goods receipt.
- A clear match/exception result.
- Each discrepancy with its code, explanation and expected/actual values.
- Potential financial impact where it can be calculated reliably.
- Relevant supplier-agreement or policy evidence.
- A human review decision and its audit history.

The system should make reconciliation faster and more transparent while preserving human
control over financial decisions.

---

## 16. Quick project summary

**Project:** Autonomous Invoice & Supplier Reconciliation Agent

**Problem:** Manual invoice checking across supplier, PO and goods-received records is
time-consuming and can miss pricing, quantity and document inconsistencies.

**Solution:** A modular AI-assisted workflow that extracts invoice information, validates
it, performs deterministic three-way matching, retrieves policy evidence (planned), explains
exceptions and sends cases to a human reviewer.

**Core technologies:** Python, FastAPI, Pydantic, Groq, LangChain, LangGraph, PyMuPDF,
Tesseract/OCR, SQLite/PostgreSQL, ChromaDB, React, Vite and Pytest.

**Safety principle:** AI assists with extraction and investigation; deterministic code
performs financial comparisons; a human makes the final approval decision.
"""

out_dir = Path("/mnt/data/invoice_readme_delivery")
out_dir.mkdir(exist_ok=True)
md_path = out_dir / "README.md"
md_path.write_text(textwrap.dedent(readme).lstrip(), encoding="utf-8")

# Also produce an updated copy of the original project ZIP with the detailed README at its root.
source_zip = Path("/mnt/data/Invoice-Supplier-Reconciliation.zip")
updated_zip = out_dir / "Invoice-Supplier-Reconciliation-with-README.zip"
with zipfile.ZipFile(source_zip, "r") as zin, zipfile.ZipFile(updated_zip, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        if item.filename == "Invoice-Supplier-Reconciliation/README.md":
            continue
        zout.writestr(item, zin.read(item.filename))
    zout.writestr("Invoice-Supplier-Reconciliation/README.md", md_path.read_bytes())

print(f"Created detailed README: {md_path}")
print(f"Created updated project ZIP: {updated_zip}")
print(f"README size: {md_path.stat().st_size:,} bytes")
