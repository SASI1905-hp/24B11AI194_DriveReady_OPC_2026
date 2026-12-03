# FinRecon AI – Day 4: Agent Tools, Structured Output & Google Sheets

An autonomous Invoice & Supplier Reconciliation Agent built for small and mid-sized distributors or retail chains. This project equips FinRecon AI with deterministic three-way matching tools, Pydantic-validated structured request extraction, and automated review-case logging to Google Sheets.

---

## Architecture & Tech Stack

* **Environment:** Google Colab
* **LLM:** Groq (`openai/gpt-oss-20b`) via `langchain-groq`
* **Agent Framework:** LangChain (`create_agent` & `@tool`)
* **Structured Validation:** Pydantic (`BaseModel` & `Field` regex validation)
* **Persistence & Reporting:** Google Sheets API via `gspread` & `google.auth`

---

## Core Capabilities

1. **Deterministic Transactional Tools:** Separates business records from LLM reasoning so Python performs exact arithmetic and comparisons without hallucination:
   * `find_supplier`: Search fictional supplier records by ID or name.
   * `lookup_invoice`: Retrieve line items, tax rates, and declared totals for a specific invoice.
   * `lookup_purchase_order`: Fetch ordered quantities, unit prices, and currency details.
   * `lookup_grn`: Verify actual received quantities against a Purchase Order.
   * `reconcile_invoice`: Executes automated three-way matching across Invoice, PO, and GRN to detect `SUPPLIER_NOT_FOUND`, `SUPPLIER_MISMATCH`, `UNORDERED_ITEM`, `PRICE_MISMATCH`, `INVOICE_EXCEEDS_PO`, `NO_GRN_ITEM`, `INVOICE_EXCEEDS_RECEIPT`, and `TOTAL_MISMATCH`.
2. **Structured Output Extraction:** Uses `llm.with_structured_output(ReconciliationRequest)` to parse natural-language requests into validated Pydantic objects (`^INV-\d{4}$` format enforcement) before preparing a review case.
3. **Google Sheets Review Case Logging (`save_review_case`):** Generates a unique `CASE-XXXXXXXX` identifier and appends reconciliation summaries (`calculated_total`, `declared_total`, `discrepancy_count`, `discrepancy_codes`, `status`, and `PENDING_HUMAN_REVIEW`) to a Google Sheet (`FinRecon Invoice Review Cases`).
4. **Execution Trace Inspection:** Iterates through conversation history (`message.pretty_print()`) to audit user prompts, tool invocations, returned JSON payloads, and final agent responses.
5. **Multilingual Support:** Configured to respond in Telugu when queried in Telugu.

---

## Repository & Script Output

Running `day4/day4_task` programmatically generates a complete Colab bundle in `/mnt/data/FinRecon_AI_Day4/` and packages it into `FinRecon_AI_Day4.zip`:

| File | Description |
| :--- | :--- |
| `FinRecon_AI_Day4.ipynb` | Interactive Google Colab notebook (7 structured code cells with markdown guides). |
| `FinRecon_AI_Day4.py` | Standalone Python script extracted from all code cells. |
| `README.md` | Quick-start guide and demo reference sheet. |
| `FinRecon_AI_Day4.zip` | Compressed archive containing the notebook, script, and README. |

---

## Setup & Execution

### 1. Generate the Notebook Bundle
Run the generator script (`day4/day4_task`) in a Python environment with write access to `/mnt/data` (or modify the `out` path variable to a local directory).

### 2. Run in Google Colab
1. Open the generated `FinRecon_AI_Day4.ipynb` in **Google Colab**.
2. Open **Secrets** (key icon in the left sidebar), add `GROQ_API_KEY`, and toggle **Notebook access** on.
3. Run the cells sequentially from top to bottom.
4. Complete the Google authentication prompt in **Cell 1** so `gspread` can create or open the `FinRecon Invoice Review Cases` spreadsheet.
5. *(Optional)* Run the optional review-case cell after **Cell 6** to test writing a `PENDING_HUMAN_REVIEW` row to Google Sheets.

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

* **Human-in-the-Loop Enforcement:** All saved cases and reconciliation outcomes default to `PENDING_HUMAN_REVIEW` and `NOT_PAID`. The agent is strictly prohibited from approving invoices, initiating payments, or contacting suppliers.
* **Prototype Scope:** Uses in-memory Python lists and introductory three-way matching rules. Before production deployment, it requires PDF/OCR ingestion, persistent database storage, ERP integration, role-based access control (RBAC), audit logging, duplicate invoice detection, and company-specific tax, freight, discount, partial-receipt, and rounding tolerance rules.
