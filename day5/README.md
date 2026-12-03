# FinRecon AI – Day 5: Conversation Memory & RAG Reconciliation Assistant

An autonomous Invoice & Supplier Reconciliation Agent built for small and mid-sized distributors or retail chains. This project upgrades FinRecon AI with multi-user conversation memory (`thread_id`), Retrieval-Augmented Generation (RAG) over finance SOPs using ChromaDB, deterministic three-way matching tools, and optional PDF policy ingestion.

---

## Architecture & Tech Stack

* **Environment:** Google Colab
* **LLM:** Groq (`openai/gpt-oss-20b`) via `langchain-groq`
* **Agent & Memory Framework:** LangChain & LangGraph (`InMemorySaver`)
* **Vector Database:** ChromaDB (local in-memory collection)
* **PDF Extraction:** PyMuPDF (`fitz`)
* **Validation & Serialization:** Pydantic & Python `json`

---

## Core Capabilities

1. **Thread-Isolated Conversation Memory:** Uses LangGraph's `InMemorySaver` and `thread_id` so multiple finance reviewers (e.g., `finance_user_ravi`, `finance_user_sravani`) maintain separate, non-overlapping investigation histories.
2. **Policy-Grounded RAG (`search_reconciliation_knowledge`):** Queries ChromaDB to retrieve company SOPs (three-way matching, approval rules, duplicate checks, quantity/price discrepancy handling, missing documents) rather than guessing procedures.
3. **Deterministic Transactional Tools:** Separates business records from policy documents so Python handles exact arithmetic and comparisons without LLM hallucination:
   * `find_supplier`: Search fictional supplier records by ID or name.
   * `lookup_invoice`: Retrieve line items, taxes, and declared totals for a specific invoice.
   * `lookup_purchase_order`: Fetch ordered quantities, unit prices, and currency details.
   * `lookup_goods_received_note`: Verify actual received quantities against a PO.
   * `reconcile_invoice`: Executes automated three-way matching across Invoice, PO, and GRN to flag price mismatches, quantity overages, missing receipts, or total discrepancies.
4. **Optional SOP PDF Ingestion:** Allows authorized users to upload a text-based PDF policy document, chunks it with overlap (`800` chars / `120` overlap), and upserts it into the active ChromaDB collection.
5. **Multilingual Support:** Configured to respond in Telugu when queried in Telugu.

---

## Repository & Script Output

Running `day5/day5_task` programmatically generates a complete Colab bundle in `/mnt/data/FinRecon_AI_Day5/` and packages it into `FinRecon_AI_Day5.zip`:

| File | Description |
| :--- | :--- |
| `FinRecon_AI_Day5.ipynb` | Interactive Google Colab notebook (15 structured markdown and code cells). |
| `FinRecon_AI_Day5.py` | Standalone Python script extracted from all code cells. |
| `README.md` | Quick-start guide and demo reference sheet. |
| `FinRecon_AI_Day5.zip` | Compressed archive containing the notebook, script, and README. |

---

## Setup & Execution

### 1. Generate the Notebook Bundle
Run the generator script (`day5/day5_task`) in a Python environment with write access to `/mnt/data` (or modify the `out` path variable to a local directory).

### 2. Run in Google Colab
1. Open the generated `FinRecon_AI_Day5.ipynb` in **Google Colab**.
2. Open **Secrets** (key icon in the left sidebar), add `GROQ_API_KEY`, and toggle **Notebook access** on.
3. Run the cells sequentially from top to bottom. *(Note: ChromaDB will download its default lightweight embedding model on the first run.)*
4. *(Optional)* Run **Cell 14** and **Cell 15** only if you have an authorized, text-readable SOP or supplier policy PDF to test custom RAG ingestion.

---

## Demo Reference IDs

Use these built-in fictional identifiers to test transaction lookups and reconciliation scenarios:

* **Suppliers:** `SUP001` (*Sri Lakshmi Wholesale*), `SUP002` (*Metro Foods Distributors*)
* **Purchase Orders:** `PO-1001`, `PO-1002`
* **Goods Received Notes:** `GRN-1001`, `GRN-1002`
* **Invoices:**
  * `INV-1001`: Clean baseline invoice matching `PO-1001` and `GRN-1001` (`7,644.0 INR`).
  * `INV-1002`: Discrepancy test case containing intentional quantity overages, unit price mismatches, and a declared total discrepancy (`8,190.0 INR`).

---

## Safety & Production Limitations

* **Human-in-the-Loop Enforcement:** All reconciliation outcomes default to `PENDING_HUMAN_REVIEW` and `NOT_PAID`. The agent is strictly prohibited from approving invoices, initiating payments, or contacting suppliers.
* **Prototype Scope:** Uses in-memory Python lists, volatile LangGraph `InMemorySaver` state, and an ephemeral ChromaDB instance. Before production deployment, it requires persistent database storage, ERP integration, role-based access control (RBAC), OCR for scanned PDFs, tamper-evident audit logging, and expanded matching tolerances (freight, discounts, partial/multiple GRNs, and rounding rules).
