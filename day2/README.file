# FinRecon AI – Day 2: Invoice & Supplier Reconciliation Agent

An autonomous Invoice & Supplier Reconciliation Agent prototype built for small and mid-sized distributors and retail chains. Located in `day2/day2_task`, this generator script packages a standalone Python script (`Invoice_Reconciliation_Agent_Day2.py`) and a quick-start guide into a downloadable ZIP archive for Google Colab.

---

## Architecture & Tech Stack

* **Environment:** Google Colab
* **LLM:** Groq (`openai/gpt-oss-120b`) via the OpenAI-compatible SDK (`openai`)
* **Structured Validation:** Pydantic (`BaseModel`, `Field`, `ValidationError`)
* **Interactive UI:** `ipywidgets` & `IPython.display`
* **Packaging & Utilities:** Python `pathlib`, `json`, `re`, `functools`, `time`, and `zipfile`

---

## Core Capabilities

1. **LLM Intent Classification (`classify_intent`):** Classifies user messages at `temperature=0` into eight categories (`supplier_search`, `invoice_lookup`, `po_lookup`, `grn_lookup`, `reconcile_invoice`, `explain_discrepancy`, `extract_invoice`, `general`) before dispatching deterministic tools.
2. **Deterministic Record Lookups & Calculations:** Separates financial arithmetic from LLM generation so Python handles exact totals and comparisons without hallucination:
   * `find_supplier`: Search fictional supplier records by ID or name.
   * `get_invoice`, `get_purchase_order`, `get_grn_for_po`, `get_supplier`: Retrieve underlying invoice, PO, GRN, and supplier records.
   * `calculate_invoice_total`: Computes line-item subtotals and tax amounts (`round(..., 2)`).
   * `reconcile_invoice`: Executes three-way matching across Invoice, PO, and GRN to detect `PO_NOT_FOUND`, `SUPPLIER_NOT_FOUND`, `SUPPLIER_MISMATCH`, `CURRENCY_MISMATCH`, `UNORDERED_ITEM`, `PRICE_MISMATCH`, `INVOICE_EXCEEDS_PO`, `ITEM_NOT_RECEIVED`, `INVOICE_EXCEEDS_RECEIPT`, and `TOTAL_MISMATCH`.
3. **LLM-Assisted Invoice Extraction (`extract_invoice_fields`):** Parses pasted, untrusted invoice text into JSON and validates schema constraints through `InvoiceRecord` and `InvoiceLine` Pydantic models, returning `VALIDATED` or `NEEDS_MANUAL_CORRECTION`.
4. **Coordinator Agent & Conversational Memory (`InvoiceReconciliationAgent`):** Maintains a sliding window of conversation history (`max_turns=5`), extracts document IDs via regex (`SUP\d{3}`, `INV[- ]?\d+`, `PO[- ]?\d+`, `GRN[- ]?\d+`), runs the corresponding lookup or reconciliation tool, and prompts the LLM to explain only the supplied JSON result.
5. **Colab Chat Widget UI:** Renders an interactive notebook interface with a text input field, **Send** button, and **Reset Chat** button.

---

## Repository & Script Output

Running `day2/day2_task` programmatically generates the project folder `/mnt/data/Invoice_Reconciliation_Agent_Day2/` and packages it into `/mnt/data/Invoice_Reconciliation_Agent_Day2_Code.zip`:

| File | Description |
| :--- | :--- |
| `Invoice_Reconciliation_Agent_Day2.py` | Complete Python script containing demo records, Pydantic models, three-way matching logic, coordinator agent, quick tests, and `ipywidgets` chat UI. |
| `README.md` | Quick-start setup guide and demo reference sheet. |
| `Invoice_Reconciliation_Agent_Day2_Code.zip` | Compressed archive bundling the Python script and README. |

---

## Setup & Execution

### 1. Generate the Code Bundle
Run `day2/day2_task` in a Python environment with write access to `/mnt/data` (or update the `root` and `zip_path` variables to a local directory).

### 2. Run in Google Colab
1. Open a new notebook in **Google Colab** and upload or paste the contents of `Invoice_Reconciliation_Agent_Day2.py`.
2. Install required dependencies in the first cell:
   ```bash
   !pip install -q openai ipywidgets pydantic
   ```
3. Open **Secrets** (key icon in the left sidebar), add `GROQ_API_KEY`, and toggle **Notebook access** on.
4. Run the script from top to bottom. *(If `openai/gpt-oss-120b` is unavailable in your Groq account, update `MODEL_NAME` accordingly.)*

---

## Demo Reference IDs

Use these built-in fictional identifiers to test lookups, three-way matching, and discrepancy explanations:

* **Suppliers:** `SUP001` (*Sri Lakshmi Wholesale*), `SUP002` (*Metro Foods Distributors*)
* **Purchase Orders:** `PO-1001`, `PO-1002`
* **Goods Received Notes:** `GRN-1001`, `GRN-1002`
* **Invoices:**
  * `INV-1001`: Clean baseline invoice matching `PO-1001` and `GRN-1001` (`7,644.0 INR` calculated vs. `8,190.0 INR` declared; `GRN-1001` records `18` litres received vs. `20` invoiced).
  * `INV-1002`: Discrepancy test case containing intentional quantity overages (`120` kg billed vs. `100` kg ordered/received), unit price mismatches (`55.0` vs. `50.0`), and a declared total discrepancy (`8,190.0 INR`).

---

## Safety & Production Limitations

* **Human-in-the-Loop Enforcement:** Every reconciliation result and review summary (`prepare_review_summary`) sets `approval_status: "PENDING_HUMAN_REVIEW"` and `payment_action: "NOT_AVAILABLE"`. The agent is strictly prohibited from approving invoices or initiating payments.
* **Prototype Scope:** Uses fictional in-memory Python lists and basic regex ID parsing. Before production deployment, it requires PDF/OCR ingestion, persistent database storage, ERP integration, authentication and role-based access control (RBAC), tamper-evident audit logging, duplicate invoice detection, and company-specific tax, discount, freight, partial-receipt, and rounding tolerance rules.
