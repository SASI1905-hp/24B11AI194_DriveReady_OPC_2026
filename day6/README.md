# Day 6 – Autonomous Invoice & Supplier Reconciliation Agent

An autonomous Invoice & Supplier Reconciliation Agent built with LangGraph, focused agents, deterministic three-way matching tools, and ChromaDB RAG for accounts-payable policies. Designed for small and mid-sized distributors or retail chains (`day6/day6_task`, stored as a Jupyter notebook JSON for `Invoice_Supplier_Reconciliation_Agent_Day6.ipynb`).

---

## Architecture & Workflow

```
START ──▶ classify ──┬──▶ reconciliation ──▶ END
                     ├──▶ supplier ────────▶ END
                     ├──▶ policy ──────────▶ END
                     └──▶ other ───────────▶ END
```

* **Environment:** Google Colab
* **LLM:** Groq (`openai/gpt-oss-20b`, `temperature=0.1`) via `langchain-groq`
* **Orchestration & Routing:** LangGraph (`StateGraph`, `ReconciliationState`, conditional routing via `ReconciliationIntent` Pydantic structured output)
* **Focused Agents:** LangChain `create_agent` with scoped toolsets (`reconciliation_agent`, `supplier_agent`, `policy_agent`)
* **Policy Knowledge Base (RAG):** ChromaDB in-memory collection (`invoice_supplier_reconciliation_knowledge`)
* **Financial Arithmetic:** Python `decimal.Decimal` (`ROUND_HALF_UP`, `0.01` tolerance)

---

## Core Capabilities

1. **Intent Classification & Conditional Routing:** Classifies incoming queries into four routes (`reconciliation`, `supplier`, `policy`, `other`) using `llm.with_structured_output(ReconciliationIntent)` and dispatches to a single focused agent.
2. **Deterministic Three-Way Matching (`reconcile_invoice`):** Compares Supplier Invoices against Purchase Orders (POs) and Goods Received Notes (GRNs) using exact `Decimal` arithmetic to flag:
   * Missing invoice, PO, supplier, or GRN records
   * Supplier mismatches between invoice and PO
   * Unordered SKUs or missing GRN lines
   * Invoiced quantities exceeding ordered or received quantities
   * Unit-price variances exceeding `0.01`
   * Line-item arithmetic mismatches against `declared_total`
   * Potential duplicate invoices matching supplier, PO, and declared total
3. **Scoped Agent Tooling:**
   * **Reconciliation Agent:** `reconcile_one_invoice`, `list_unreviewed_invoices`
   * **Supplier Agent:** `list_suppliers`, `get_supplier_details`
   * **Policy Agent:** `search_ap_policy` (queries ChromaDB across 6 AP SOP topics: three-way matching, invoice discrepancies, duplicate review, supplier onboarding, approval/payment controls, and audit trails)
4. **Graph Streaming & Inspection:** Streams node-by-node state updates (`stream_mode="updates"`) across test prompts and renders a Mermaid workflow diagram.

---

## Setup & Execution

1. Open `day6/day6_task` (or `Invoice_Supplier_Reconciliation_Agent_Day6.ipynb`) in **Google Colab**.
2. Open **Secrets** (key icon in the left sidebar), add `GROQ_API_KEY`, and toggle **Notebook access** on.
3. Run the cells sequentially from top to bottom:
   ```bash
   !pip install -q langchain langchain-groq langgraph chromadb pydantic
   ```
4. Customize `my_message` in **Step 13** to test custom reconciliation, supplier, policy, or mixed-language queries.

---

## Demo Reference IDs

Use these built-in fictional identifiers to test the graph routes:

* **Suppliers:**
  * `SUP-001` (*Metro Wholesale Foods*, groceries, `active`)
  * `SUP-002` (*Northstar Packaging*, packaging, `active`)
  * `SUP-003` (*FreshRoute Distributors*, produce, `pending_review`)
* **Purchase Orders:** `PO-1001`, `PO-1002`, `PO-1003`
* **Goods Received Notes:** `GRN-7001`, `GRN-7002`, `GRN-7003`
* **Invoices:**
  * `INV-9001`: Clean baseline match against `PO-1001` and `GRN-7001` (`12,500.00 INR` -> `MATCHED`).
  * `INV-9002`: Discrepancy test case (`500` units invoiced vs. `480` received on `GRN-7002`, unit price `12.40` vs. `12.00` on `PO-1002` -> `REVIEW_REQUIRED`).
  * `INV-9003`: Baseline match against `PO-1003` and `GRN-7003` (`6,000.00 INR` -> `MATCHED`).
  * `INV-9004`: Intentional duplicate test case matching `SUP-001`, `PO-1001`, and `12,500.00 INR` (`REVIEW_REQUIRED`).

---

## Safety & Production Limitations

* **Human-in-the-Loop Enforcement:** Every reconciliation result returns `MATCHED` or `REVIEW_REQUIRED` purely as a data-check status. The system never approves invoices, alters supplier bank details, posts journal entries, emails suppliers, or initiates payments.
* **Prototype Scope:** Uses fictional in-memory Python lists and an ephemeral ChromaDB instance. Production deployment requires ERP integration, OCR/document ingestion, persistent storage, tax/freight/currency normalization, RBAC, and immutable audit logging.
