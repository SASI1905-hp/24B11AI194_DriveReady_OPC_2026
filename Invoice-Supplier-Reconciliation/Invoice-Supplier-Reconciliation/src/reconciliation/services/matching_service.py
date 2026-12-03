from uuid import uuid4
from ..models.domain import Discrepancy, ReconciliationResult

def total(items):
    return round(sum(i.quantity * i.unit_price * (1 + i.tax_rate / 100) for i in items), 2)

def key(item):
    return item.product_code.strip().lower() if item.product_code else " ".join(item.description.lower().split())

def reconcile(invoice, po, grn, price_tolerance_percent=0, quantity_tolerance=0):
    issues = []
    if invoice.supplier_id != po.supplier_id:
        issues.append(Discrepancy(code="SUPPLIER_MISMATCH", severity="high",
            message="Invoice supplier differs from PO supplier.", expected=po.supplier_id, actual=invoice.supplier_id))
    if invoice.currency != po.currency:
        issues.append(Discrepancy(code="CURRENCY_MISMATCH", severity="high",
            message="Invoice currency differs from PO currency.", expected=po.currency, actual=invoice.currency))
    po_items, grn_items = {key(x): x for x in po.items}, ({key(x): x for x in grn.items} if grn else {})
    for item in invoice.items:
        k = key(item)
        ordered = po_items.get(k)
        if not ordered:
            issues.append(Discrepancy(code="UNORDERED_ITEM", severity="high",
                message=f"{item.description} is not present on the PO.", actual=item.description))
            continue
        allowed_delta = max(0.01, ordered.unit_price * price_tolerance_percent / 100)
        if abs(item.unit_price - ordered.unit_price) > allowed_delta:
            issues.append(Discrepancy(code="PRICE_MISMATCH", severity="medium",
                message=f"Unit price differs for {item.description}.", expected=str(ordered.unit_price),
                actual=str(item.unit_price), financial_impact=round((item.unit_price-ordered.unit_price)*item.quantity, 2)))
        if not grn:
            issues.append(Discrepancy(code="MISSING_GRN", severity="high",
                message="No GRN is linked to this PO."))
        elif k not in grn_items:
            issues.append(Discrepancy(code="ITEM_NOT_RECEIVED", severity="high",
                message=f"{item.description} is missing from the GRN."))
        elif item.quantity - grn_items[k].quantity > quantity_tolerance:
            excess = item.quantity - grn_items[k].quantity
            issues.append(Discrepancy(code="INVOICE_EXCEEDS_RECEIPT", severity="high",
                message=f"Invoiced quantity exceeds received quantity for {item.description}.",
                expected=str(grn_items[k].quantity), actual=str(item.quantity),
                financial_impact=round(excess*item.unit_price, 2)))
    calc = total(invoice.items)
    if invoice.declared_total is not None and abs(calc-invoice.declared_total) > 0.01:
        issues.append(Discrepancy(code="TOTAL_MISMATCH", severity="high",
            message="Declared invoice total differs from calculated line total.",
            expected=str(calc), actual=str(invoice.declared_total),
            financial_impact=round(invoice.declared_total-calc, 2)))
    return ReconciliationResult(
        reconciliation_id="REC-"+uuid4().hex[:12].upper(),
        invoice_id=invoice.invoice_id, po_id=po.po_id, grn_id=grn.grn_id if grn else None,
        matched=not issues, status="matched" if not issues else "exception",
        discrepancies=issues, invoice_total_calculated=calc)
