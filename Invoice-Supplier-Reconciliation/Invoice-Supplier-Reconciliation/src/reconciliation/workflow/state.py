from typing import TypedDict

class ReconciliationState(TypedDict, total=False):
    invoice: dict
    purchase_order: dict
    grn: dict | None
    result: dict
    investigation: str
