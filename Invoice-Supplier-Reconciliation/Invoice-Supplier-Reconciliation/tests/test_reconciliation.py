from datetime import date
from src.reconciliation.models.domain import Invoice, PurchaseOrder, GoodsReceivedNote
from src.reconciliation.services.matching_service import reconcile

def records(qty=10, received=10, price=50):
    po = PurchaseOrder(po_id="PO1", supplier_id="S1", order_date=date(2026,12,1),
        items=[dict(product_code="R1", description="Rice", quantity=10, unit="kg", unit_price=50)])
    grn = GoodsReceivedNote(grn_id="G1", po_id="PO1", received_date=date(2026,12,2),
        items=[dict(product_code="R1", description="Rice", quantity=received, unit="kg", unit_price=50)])
    inv = Invoice(invoice_id="I1", supplier_id="S1", po_id="PO1", invoice_date=date(2026,12,3),
        items=[dict(product_code="R1", description="Rice", quantity=qty, unit="kg", unit_price=price)],
        declared_total=qty*price)
    return inv, po, grn

def test_matching_passes():
    i,p,g = records()
    assert reconcile(i,p,g).matched

def test_overbilling_detected():
    i,p,g = records(qty=12)
    result = reconcile(i,p,g)
    assert not result.matched
    assert any(x.code == "INVOICE_EXCEEDS_RECEIPT" for x in result.discrepancies)

def test_price_mismatch_detected():
    i,p,g = records(price=55)
    assert any(x.code == "PRICE_MISMATCH" for x in reconcile(i,p,g).discrepancies)

def test_missing_grn_detected():
    i,p,_ = records()
    assert any(x.code == "MISSING_GRN" for x in reconcile(i,p,None).discrepancies)
