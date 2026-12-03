from langgraph.graph import StateGraph, END
from .state import ReconciliationState
from ..models.domain import Invoice, PurchaseOrder, GoodsReceivedNote
from ..services.matching_service import reconcile

def match_node(state):
    invoice = Invoice.model_validate(state["invoice"])
    po = PurchaseOrder.model_validate(state["purchase_order"])
    grn_data = state.get("grn")
    grn = GoodsReceivedNote.model_validate(grn_data) if grn_data else None
    result = reconcile(invoice, po, grn)
    return {"result": result.model_dump(mode="json")}

def build_graph():
    graph = StateGraph(ReconciliationState)
    graph.add_node("match", match_node)
    graph.set_entry_point("match")
    graph.add_edge("match", END)
    return graph.compile()

reconciliation_graph = build_graph()
