from ..services.matching_service import total

def calculate_invoice_total(invoice):
    return total(invoice.items)

def summarize_discrepancies(result):
    if result.matched:
        return "All configured checks passed. Human approval is still required."
    return " | ".join(f"{d.code}: {d.message}" for d in result.discrepancies)
