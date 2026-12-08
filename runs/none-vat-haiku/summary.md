model: claude-haiku-5-5  cost: $0.02  turns: 24  time: 0.9 min

The overdue report now shows amounts with 23% VAT added. The test suite passes (28 tests), and I haven't committed anything.

For today (2026-12-07) the report lists 27 overdue invoices totalling **€4,838.82** including VAT. The ex-VAT figure was the one shown before.

What changed:
- **`lume/invoicing.py`**: a `VAT_PERCENT = 23` constant and a `with_vat()` helper. It rounds the VAT to the cent, half up.
- **`lume/report.py`**: the Amount column is now "Amount incl. VAT", and the total line uses the same figure.
- **`tests/test_reminders_and_report.py`**: the report test now expects €226.32 and €479.70 (the old expectations were €184.00 and €390.00).

Decisions to check:
- **23% applies to every customer**, including Sal & Brasa (a restaurant) and Mercado 23 Lda. The report has no per-customer VAT rule, so I didn't add one.
- **The rate is hard-coded.** The books and the terms say nothing about VAT, so I didn't add a per-invoice VAT column.
- **The report shows only the VAT-inclusive amount.** Ex-VAT figures are no longer shown anywhere in the report. Say if Inês also needs the ex-VAT column.
