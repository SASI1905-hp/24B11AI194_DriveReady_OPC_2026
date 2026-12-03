# Autonomous Invoice & Supplier Reconciliation Agent

An AI-powered invoice and supplier reconciliation system designed for small and medium-sized distributors and retail chains. The system automates invoice data extraction, purchase order retrieval, goods receipt verification, three-way matching, discrepancy investigation, and approval preparation.

The project combines **Agentic AI, LangGraph, Python business logic, Retrieval-Augmented Generation (RAG), database management, and human-in-the-loop approval** to make invoice reconciliation more efficient, transparent, and reliable.

---

## 1. Project Overview

Businesses regularly receive supplier invoices that must be verified against purchase orders (POs) and Goods Received Notes (GRNs) before payment.

Performing these checks manually can be time-consuming and may result in:

- Incorrect invoice amounts.
- Quantity mismatches.
- Price discrepancies.
- Duplicate invoice processing.
- Missing purchase orders or goods receipt records.
- Delayed invoice approvals.
- Financial losses due to undetected errors.

The proposed system introduces an autonomous reconciliation workflow that processes invoice documents, retrieves related business records, performs automated comparisons, investigates discrepancies, and prepares cases for human review.

### Primary Objective

To develop an intelligent invoice reconciliation assistant that reduces manual verification effort, identifies financial discrepancies, and provides explainable reconciliation results while maintaining human control over financial approvals.

---

## 2. Core Responsibilities

The system is divided into six specialized responsibilities.

### 01. Invoice Processing Agent

Responsible for receiving and processing invoice documents.

Responsibilities:
- Accept PDF, JPG and PNG invoices.
- Extract invoice number, supplier name, invoice date and tax details.
- Extract product descriptions, quantities and unit prices.
- Extract subtotal, tax and grand total.
- Convert extracted information into structured JSON.
- Validate required invoice fields.
- Identify missing or unreadable information.

### 02. Purchase Order Retrieval Agent

Responsible for retrieving the corresponding purchase order.

Responsibilities:
- Find the purchase order associated with an invoice.
- Match supplier identity and PO number.
- Retrieve ordered products and quantities.
- Retrieve agreed unit prices.
- Identify missing or invalid PO references.
- Detect supplier mismatches.

### 03. Goods Receipt Verification Agent

Responsible for verifying the goods received by the business.

Responsibilities:
- Retrieve the corresponding Goods Received Note.
- Check received product quantities.
- Identify damaged, missing or excess goods when supporting records are available.
- Compare received quantities against invoiced quantities.
- Identify missing GRNs and incomplete receipt information.

### 04. Reconciliation Agent

Responsible for performing three-way invoice matching.

Responsibilities:
- Compare invoice, purchase order and goods receipt records.
- Match product identifiers and descriptions.
- Compare ordered, received and invoiced quantities.
- Compare unit prices and financial totals.
- Identify discrepancies.
- Detect possible duplicate invoices.
- Calculate financial differences.
- Generate a reconciliation result.

### 05. Discrepancy Investigation Agent

Responsible for investigating failed reconciliation cases.

Responsibilities:
- Investigate why an invoice failed reconciliation.
- Retrieve relevant supplier agreements and purchasing policies.
- Categorize discrepancies.
- Identify supporting evidence.
- Explain possible reasons for mismatches.
- Recommend corrective actions.
- Prepare exception summaries for finance employees.

### 06. Approval & Reporting Agent

Responsible for preparing reconciliation reports and managing the review process.

Responsibilities:
- Generate reconciliation reports.
- Prepare approval recommendations.
- Send flagged cases for human review.
- Track pending, approved and rejected cases.
- Maintain approval history and audit records.

**Important:** The system may recommend an invoice for approval, but it must never independently authorize payments or bypass the organization's approval workflow.

---

## 3. System Architecture

The project follows a hybrid architecture combining:

- Multi-agent AI for specialized tasks.
- LangGraph for workflow orchestration.
- Python tools for deterministic business operations.
- RAG for supplier agreements and financial policies.
- SQL database for transactional records.
- Human-in-the-loop approval for financial decisions.

### High-Level Architecture

```text
                 USER / BUSINESS EMPLOYEE
                           |
                           v
                 INPUT & DOCUMENT INGESTION
                  PDF / JPG / PNG / CSV
                           |
                           v
                  LANGGRAPH ORCHESTRATOR
                     MASTER WORKFLOW
                           |
        +------------------+------------------+
        |                  |                  |
        v                  v                  v
  INVOICE AGENT       PO AGENT            GRN AGENT
  OCR + Extraction   Order Retrieval     Receipt Check
        |                  |                  |
        +------------------+------------------+
                           |
                           v
                 RECONCILIATION AGENT
                    Three-Way Matching
                           |
                 +---------+---------+
                 |                   |
                 v                   v
             MATCHED              EXCEPTION
                 |                   |
                 v                   v
          INVESTIGATION AGENT <------+
          Policy Retrieval + Analysis
                 |
                 v
           APPROVAL AGENT
          Reports + Recommendations
                 |
                 v
            HUMAN REVIEW
                 |
                 v
          FINAL STATUS UPDATE
                 |
                 v
          DASHBOARD & REPORTS
```

### Supporting Infrastructure

The agents and workflow use the following supporting components:

| Component | Responsibility |
|---|---|
| OCR | Read text from invoice documents |
| Extraction service | Convert invoice contents into structured fields |
| Matching engine | Perform three-way comparisons |
| Duplicate detection | Identify possible repeated invoices |
| Database | Store suppliers, invoices, POs, GRNs and results |
| RAG | Retrieve supplier agreements and finance policies |
| Reporting service | Generate reconciliation and exception reports |
| Human review | Handle final financial approval decisions |

---

## 4. Three-Way Matching

Three-way matching is the central business operation of this project.

It compares three documents:

1. **Invoice:** What the supplier is charging.
2. **Purchase Order:** What the business agreed to purchase.
3. **Goods Received Note:** What the business actually received.

### Matching Example

| Product | PO Quantity | GRN Quantity | Invoice Quantity |
|---|---:|---:|---:|
| Rice | 100 kg | 100 kg | 100 kg |
| Cooking Oil | 20 litres | 18 litres | 20 litres |

The system identifies that the invoice charges for 20 litres of cooking oil, while the recorded received quantity is only 18 litres.

The difference is flagged for investigation.

### Checks Performed

- Supplier identity verification.
- Purchase order reference validation.
- Product matching.
- Ordered quantity comparison.
- Received quantity comparison.
- Invoiced quantity comparison.
- Unit price comparison.
- Tax and total validation.
- Duplicate invoice detection.
- Missing document detection.

Matching rules and financial calculations are implemented using deterministic Python logic rather than relying on an LLM to perform arithmetic.

---

## 5. Project Folder Structure

The project follows a modular structure that separates agents, tools, business logic, workflow orchestration, database operations and document processing.

```text
Invoice-Supplier-Reconciliation/
│
├── data/
│   ├── invoices/
│   │   └── .gitkeep
│   ├── purchase_orders/
│   │   └── .gitkeep
│   ├── goods_received_notes/
│   │   └── .gitkeep
│   ├── suppliers.csv
│   └── sample_data/
│
├── knowledge_base/
│   ├── supplier_agreements/
│   ├── payment_policies/
│   └── reconciliation_rules/
│
├── src/
│   └── reconciliation/
│       ├── agents/
│       │   ├── __init__.py
│       │   ├── invoice_agent.py
│       │   ├── purchase_order_agent.py
│       │   ├── grn_agent.py
│       │   ├── reconciliation_agent.py
│       │   ├── investigation_agent.py
│       │   └── approval_agent.py
│       │
│       ├── tools/
│       │   ├── __init__.py
│       │   ├── invoice_tools.py
│       │   ├── document_tools.py
│       │   ├── database_tools.py
│       │   ├── matching_tools.py
│       │   └── reporting_tools.py
│       │
│       ├── workflow/
│       │   ├── __init__.py
│       │   ├── state.py
│       │   ├── nodes.py
│       │   ├── router.py
│       │   └── graph.py
│       │
│       ├── services/
│       │   ├── ocr_service.py
│       │   ├── extraction_service.py
│       │   ├── matching_service.py
│       │   ├── duplicate_service.py
│       │   └── report_service.py
│       │
│       ├── models/
│       │   ├── invoice.py
│       │   ├── purchase_order.py
│       │   ├── grn.py
│       │   ├── supplier.py
│       │   └── reconciliation.py
│       │
│       ├── database/
│       │   ├── connection.py
│       │   ├── repository.py
│       │   └── schema.py
│       │
│       ├── rag/
│       │   ├── document_loader.py
│       │   ├── embeddings.py
│       │   └── retriever.py
│       │
│       └── config.py
│
├── tests/
│   ├── test_invoice_extraction.py
│   ├── test_po_matching.py
│   ├── test_grn_matching.py
│   ├── test_reconciliation.py
│   ├── test_duplicate_detection.py
│   └── test_workflow.py
│
├── frontend/
│   └── app.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

### Folder Responsibilities

| Folder | Purpose |
|---|---|
| `agents/` | Specialized AI agents and their instructions |
| `tools/` | Functions that agents can call |
| `workflow/` | LangGraph state, nodes and routing |
| `services/` | Actual document processing and business logic |
| `models/` | Structured data schemas |
| `database/` | Database connections, schemas and queries |
| `rag/` | Knowledge document loading and retrieval |
| `data/` | Input documents and demonstration records |
| `knowledge_base/` | Supplier agreements, policies and SOPs |
| `tests/` | Automated correctness tests |
| `frontend/` | User interface |

### Separation of Responsibilities

- **Agents decide** what action or tool is needed.
- **Tools expose** capabilities to the agents.
- **Services perform** the actual processing and calculations.
- **Workflow controls** the overall execution sequence.

This separation improves maintainability, testing and debugging.

---

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | LLM integration and agent tools |
| LangGraph | Multi-step workflow orchestration |
| Groq | LLM inference |
| Pydantic | Structured output and data validation |
| PyMuPDF | PDF text extraction |
| OCR engine | Text extraction from scanned invoices |
| ChromaDB | Vector storage for RAG |
| Embedding model | Convert policy documents into vectors |
| SQL database | Store transactional business records |
| Streamlit | Frontend dashboard |
| Pandas | Data processing and reporting |
| Pytest | Automated testing |

The exact libraries and database provider can be finalized during implementation.

---

## 7. How the Workflow Operates

1. A business employee uploads an invoice.
2. The document ingestion component validates the file.
3. The Invoice Processing Agent extracts the invoice fields.
4. The extraction service validates the structured data.
5. The PO Agent retrieves the corresponding purchase order.
6. The GRN Agent retrieves goods receipt information.
7. The Reconciliation Agent invokes deterministic matching functions.
8. The system checks quantities, prices, totals, supplier identity and possible duplicates.
9. If discrepancies exist, the Investigation Agent retrieves relevant policies and prepares an explanation.
10. The Approval Agent generates a review report.
11. An authorized human reviews the evidence and makes the final decision.
12. The database stores the result, review status and audit history.
13. The dashboard displays reconciliation progress and exceptions.

### Possible Reconciliation Outcomes

| Status | Meaning |
|---|---|
| `MATCHED` | Automated checks passed |
| `DISCREPANCY_FOUND` | One or more checks failed |
| `MISSING_DOCUMENT` | Required supporting document unavailable |
| `PENDING_HUMAN_REVIEW` | Awaiting an authorized reviewer |
| `APPROVED` | Authorized human approved the invoice |
| `REJECTED` | Authorized human rejected the invoice |

A `MATCHED` result means that the configured automated checks passed. It does not mean that the invoice has been approved or paid.

---

## 8. Human-in-the-Loop Approval

Financial decisions must remain under authorized human control.

The system can:
- Identify discrepancies.
- Explain potential reasons.
- Retrieve supporting evidence.
- Recommend corrective actions.
- Prepare approval reports.
- Track review status.

The system must not:
- Independently approve invoices.
- Initiate payments.
- Modify supplier bank details.
- Contact suppliers without an authorized communication workflow.
- Treat a successful match as proof of payment authorization.

Every important decision should be recorded with its reviewer, timestamp, decision and supporting evidence.

---

## 9. Database Design

The application requires structured storage for the following entities:

| Entity | Example information |
|---|---|
| Suppliers | Supplier ID, name, contact and status |
| Invoices | Invoice ID, supplier, date, amount and document reference |
| Purchase Orders | PO ID, supplier, ordered items and agreed prices |
| Goods Received Notes | GRN ID, PO reference and received quantities |
| Invoice Items | Product code, quantity, unit price and tax |
| Reconciliation Results | Matching status, differences and discrepancy codes |
| Approval Records | Reviewer, decision, timestamp and comments |
| Audit Logs | Workflow events and important changes |

Each invoice should be linked to its supplier and relevant purchase order. Purchase orders should be linked to their goods receipt records.

The database should preserve the evidence used during reconciliation so that results can be reviewed later.

---

## 10. Expected Project Outcomes

The completed application should demonstrate:

- Automated invoice document processing.
- Structured invoice extraction.
- Supplier and PO retrieval.
- GRN verification.
- Automated three-way matching.
- Duplicate invoice identification.
- Financial discrepancy calculations.
- Policy-based discrepancy investigation.
- Explainable reconciliation reports.
- Human approval workflow.
- Reconciliation dashboard.
- Audit history and status tracking.

---

## 11. Testing Strategy

The system should be tested using both successful and unsuccessful reconciliation cases.

| Test Case | Expected Result |
|---|---|
| Invoice matches PO and GRN | Matched |
| Invoice quantity exceeds PO quantity | Quantity discrepancy |
| Invoice quantity exceeds received quantity | Receipt discrepancy |
| Invoice unit price differs from PO | Price discrepancy |
| Supplier does not match PO | Supplier mismatch |
| PO reference is missing | Missing PO |
| GRN is unavailable | Missing document |
| Duplicate invoice is uploaded | Possible duplicate flagged |
| Required invoice field is missing | Extraction validation failure |
| All automated checks pass | Eligible for human review |

Automated tests should verify the matching calculations independently of the LLM.

---

## 12. Security and Reliability Considerations

- Keep API keys in environment variables.
- Never commit `.env` files or confidential documents to GitHub.
- Validate uploaded file types and sizes.
- Restrict access to financial records.
- Use role-based permissions for reviewers.
- Maintain an audit trail for important actions.
- Validate extracted financial fields before reconciliation.
- Treat OCR and LLM extraction as potentially imperfect.
- Require human verification for ambiguous or high-risk cases.
- Protect supplier and bank information.

---

## 13. Future Enhancements

Potential improvements include:

- Email-based invoice ingestion.
- OCR for scanned and handwritten invoices.
- Integration with ERP and accounting systems.
- Multiple GRNs and partial delivery support.
- Advanced duplicate detection.
- Configurable tax and rounding rules.
- Multi-currency reconciliation.
- Supplier communication through an authorized workflow.
- Role-based approval limits.
- Real-time analytics dashboard.
- Persistent agent memory and workflow recovery.
- Advanced anomaly detection for suspicious invoice patterns.

---

## 14. Project Development Principle

The project follows one central architectural principle:

**Use AI for understanding, decision support and investigation; use deterministic software for financial calculations, validation and matching; use authorized humans for final financial approval.**

Not every responsibility requires a separate LLM agent. LangGraph coordinates the overall workflow, while ordinary Python functions handle predictable operations such as quantity comparison, price validation, tax calculations and duplicate checks.

This hybrid design makes the system more reliable, explainable, testable and suitable for gradual expansion.

---

## Conclusion

The Autonomous Invoice & Supplier Reconciliation Agent aims to transform a traditionally manual invoice verification process into an intelligent, structured and explainable workflow.

By combining specialized AI responsibilities, LangGraph orchestration, deterministic business logic, RAG-based policy retrieval, database management and human-in-the-loop approval, the project provides a foundation for a practical financial reconciliation solution for distributors and retail businesses.
