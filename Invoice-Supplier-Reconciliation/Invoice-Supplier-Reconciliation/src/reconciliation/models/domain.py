from datetime import date, datetime, timezone
from enum import Enum
from pydantic import BaseModel, ConfigDict, Field

class ApprovalStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class LineItem(BaseModel):
    product_code: str | None = None
    description: str
    quantity: float = Field(ge=0)
    unit: str = "unit"
    unit_price: float = Field(ge=0)
    tax_rate: float = Field(default=0, ge=0, le=100)

class Supplier(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    supplier_id: str
    supplier_name: str
    gstin: str | None = None
    email: str | None = None
    payment_terms: str | None = None

class PurchaseOrder(BaseModel):
    po_id: str
    supplier_id: str
    order_date: date
    currency: str = "INR"
    items: list[LineItem]

class GoodsReceivedNote(BaseModel):
    grn_id: str
    po_id: str
    received_date: date
    items: list[LineItem]

class Invoice(BaseModel):
    invoice_id: str
    supplier_id: str
    po_id: str
    invoice_date: date
    currency: str = "INR"
    items: list[LineItem]
    declared_total: float | None = None
    source_filename: str | None = None

class Discrepancy(BaseModel):
    code: str
    severity: str
    message: str
    expected: str | None = None
    actual: str | None = None
    financial_impact: float = 0

class ReconciliationResult(BaseModel):
    reconciliation_id: str
    invoice_id: str
    po_id: str
    grn_id: str | None = None
    matched: bool
    status: str
    approval_status: ApprovalStatus = ApprovalStatus.pending
    discrepancies: list[Discrepancy] = []
    invoice_total_calculated: float
    created_at: datetime = datetime.now(timezone.utc)

class ApprovalRequest(BaseModel):
    decision: ApprovalStatus
    reviewer: str
    comment: str = ""
