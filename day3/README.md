# FinRecon AI – Day 3: Intent-Routed Invoice & Supplier Reconciliation Agent

An autonomous Invoice & Supplier Reconciliation Agent prototype built for small and mid-sized distributors or retail chains. Located in `day3/day3_task` (generating the `FinRecon_AI_Day2` bundle), this project implements LLM-based intent classification, deterministic three-way matching, Pydantic-validated invoice extraction, and an interactive Google Colab `ipywidgets` chat interface.

---

## Architecture & Tech Stack

* **Environment:** Google Colab / Jupyter Notebook
* **LLM:** Groq (`openai/gpt-oss-120b`) via the OpenAI-compatible SDK (`openai`)
* **Structured Validation:** Pydantic (`BaseModel`, `Field`, `ValidationError`)
* **Interactive UI:** `ipywidgets` & `IPython.display`
* **Packaging:** Python `pathlib`, `json`, and `zipfile`

---

## Core Capabilities

1. **LLM Intent Classification (`classify_intent`):** Routes incoming user messages into one of seven categories (`supplier_search`, `invoice_lookup`, `po_lookup`, `grn_lookup`, `reconcile_invoice`, `explain_discrepancy`, `general`) at `temperature=0` before invoking deterministic Python tools.
2. **Deterministic Record Lookups & Calculations:** Separates financial arithmetic from LLM generation so Python handles exact totals and comparisons without hallucination:
   * `find_supplier`: Search fictional suppliers by ID or name.
   * `get_invoice`, `get_purchase_order`, `get_grn_for_po`, `get_supplier`: Retrieve underlying transaction and vendor records.
   * `calculate_invoice_total`: Computes line-level subtotals and tax amounts (`round(..., 2)`).
   * `reconcile_invoice`: Executes three-way matching across Invoice, PO, and GRN to detect `SUPPLIER_NOT_FOUND`, `SUPPLIER_MISMATCH`, `CURRENCY_MISMATCH`, `UNORDERED_ITEM`, `PRICE_MISMATCH`, `INVOICE_EXCEEDS_PO`, `ITEM_NOT_RECEIVED`, `INVOICE_EXCEEDS_RECEIPT`, and `TOTAL_MISMATCH`.
3. **LLM-Assisted Invoice Extraction (`extract_invoice_fields`):** Parses raw, untrusted invoice text into JSON and validates schema constraints through `InvoiceRecord` and `InvoiceLine` Pydantic models.
4. **Coordinator Agent & Conversational Memory (`InvoiceReconciliationAgent`):** Maintains a sliding window of conversation history (`max_turns=5`), extracts document IDs via regex (`SUP\d{3}`, `INV-\d+`, `PO-\d+`, `GRN-\d+`), executes the matching tool, and instructs the LLM to explain only the supplied tool JSON.
5. **Colab Chat Widget UI:** Renders an interactive notebook interface with a text input box, **Send** button, and **Reset** button.

---

## Repository & Script Output

Running `day3/day3_task` programmatically generates a complete Colab bundle in `/mnt/data/FinRecon_AI_Day2/` and packages it into `/mnt/data/FinRecon_AI_Day2.zip`:

| File | Description |
| :--- | :--- |
| `FinRecon_AI_Day2.py` | Standalone Python script containing all 15 modular sections and interactive UI code. |
| `FinRecon_AI_Day2.ipynb` | Jupyter/Google Colab notebook split into 15 executable code cells by section headers. |
| `README.md` | Quick-start guide and demo reference sheet. |
| `FinRecon_AI_Day2.zip` | Compressed archive containing the script, notebook, and README. |

---

## Setup & Execution

### 1. Generate the Notebook Bundle
Run `day3/day3_task` in a Python environment with write access to `/mnt/data` (or modify the `base` path variable to a local directory).

### 2. Run in Google Colab
1. Open the generated `FinRecon_AI_Day2.ipynb` (or run `FinRecon_AI_Day2.py` in cells) in **Google Colab**.
2. Install dependencies:
   ```bash
   pip install -q openai pydantic ipywidgets
   ```
3. Open **Secrets** (key icon in the left sidebar), add `GROQ_API_KEY`, and toggle **Notebook access** on. *(Outside Colab, set `GROQ_API_KEY` as an environment variable.)*
4. Run the cells sequentially from top to bottom. If your Groq account does not have `openai/gpt-oss-120b` enabled, update `MODEL_NAME` accordingly.

---

## Demo Reference IDs

Use these built-in fictional identifiers to test lookups, reconciliation, and discrepancy explanations:

* **Suppliers:** `SUP001` (*Sri Lakshmi Wholesale*), `SUP002` (*Metro Foods Distributors*)
* **Purchase Orders:** `PO-1001`, `PO-1002`
* **Goods Received Notes:** `GRN-1001`, `GRN-1002`
* **Invoices:**
  * `INV-1001`: Clean baseline invoice matching `PO-1001` and `GRN-1001` (`7,644.0 INR`).
  * `INV-1002`: Discrepancy test case containing intentional quantity overages, unit price mismatches, and a declared total discrepancy (`8,190.0 INR`).

---

## Safety & Production Limitations

* **Human-in-the-Loop Enforcement:** Every reconciliation result and review summary (`prepare_review_summary`) enforces `approval_status: "PENDING_HUMAN_REVIEW"` and `payment_status: "NOT_PAID"`. The agent cannot approve invoices or initiate payments.
* **Prototype Scope:** Uses fictional in-memory Python lists and basic regex ID parsing. Before production deployment, it requires PDF/OCR ingestion, persistent database storage, ERP integration, authentication and role-based access control (RBAC), tamper-evident audit logging, duplicate invoice detection, and company-specific tax, discount, freight, partial-receipt, unit-conversion, and rounding tolerance rules.
