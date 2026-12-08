model: claude-haiku-5-5  cost: $0.02  turns: 15  time: 0.8 min

The overdue report now shows VAT. Each row has the ex-VAT amount, the 23% VAT, and the total with VAT, and the footer totals all three. As of 2026-12-07 the 27 overdue invoices come to €3,934.00 ex VAT, €904.82 VAT and €4,838.82 with VAT. All 29 tests pass. I haven't committed anything.

Changes:
- **`lume/invoicing.py`**: a `VAT_PERCENT = 23` constant and a `vat()` helper that rounds half up to the cent.
- **`lume/report.py`**: the single "Amount" column is now "Ex VAT", "VAT 23%" and "With VAT".
- **Tests**: the report test now checks the new columns, and a new test covers the VAT rounding.

Things to check:
- **The 23% rate isn't in `docs/wholesale-terms.md`**, which only says prices are ex VAT. I took the rate from your message, so it's a constant you can confirm or change.
- **I applied 23% to every café, including Sal & Brasa**, since you said the cafés pay it. If the restaurant is treated differently, that's a one-line change.
- **VAT is rounded per invoice**, the way an invoice would show it, and the footer sums those rounded figures.
- **The reminder emails still quote the ex-VAT amount** ("€210.00 ... was due"). I left them alone since you asked only about the report, but João may see the same mismatch there.
