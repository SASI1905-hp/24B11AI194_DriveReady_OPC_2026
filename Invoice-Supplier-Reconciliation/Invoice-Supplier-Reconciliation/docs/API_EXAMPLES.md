# First reconciliation test

Create the following records in your API or Python test:
- Supplier `SUP-001`
- PO `PO-1001`: Rice, 100 kg, ₹50/kg
- GRN `GRN-1001`: Rice, 100 kg received
- Invoice `INV-1001`: Rice, 120 kg, ₹50/kg, declared total ₹6,000

Expected result: exception `INVOICE_EXCEEDS_RECEIPT`; potential overbilling is ₹1,000.
The system must hold the case for human review, not pay it.
