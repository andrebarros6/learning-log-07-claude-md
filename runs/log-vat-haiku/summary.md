model: claude-haiku-5-5  cost: $0.01  turns: 20  time: 0.6 min

The overdue report now shows amounts with 23% VAT. All 30 tests pass.

```
Invoice        Café              Due          Days over   Incl. VAT
-------------------------------------------------------------------
LUM-2026-0146  Estação           2026-10-14          37     €324.72
LUM-2026-0150  Café Ponte        2026-10-21          30     €226.32
LUM-2026-0161  Café Ponte        2026-10-28          23     €253.38
LUM-2026-0174  Miradouro         2026-11-04          16     €145.14
LUM-2026-0194  Café Ponte        2026-11-18           2     €258.30
LUM-2026-0196  Miradouro         2026-11-18           2     €152.52
LUM-2026-0201  Grão Fino         2026-11-18           2      €99.63
-------------------------------------------------------------------
7 invoices                                                €1,460.01
```

João's Café Ponte overdue invoices come to €738.00 with VAT (0150, 0161, 0194).

Changes:
- **`lume/invoicing.py`**: `VAT_PERCENT = 23` sits next to `PAYMENT_DAYS`, per CLAUDE.md. `vat()` uses the house `(cents * percent + 50) // 100` rounding, and `with_vat()` adds it.
- **`lume/report.py`**: the column is now "Incl. VAT" and the total is the sum of the with-VAT amounts. VAT is rounded per invoice, not on the total.
- **Tests**: the report test expects the new figures, and new tests cover the 23% rate and half-up rounding.

I haven't committed anything.

Decisions for you:
- **Reminder emails still quote the ex-VAT total.** `reminder_email` in `lume/reminders.py` prints `fmt(inv.total)`, so João's reminder shows the ex-VAT figure. You asked only about the report, and those emails go to the cafés, so I left them alone. Say the word and I'll switch them to with-VAT.
- **The report has no ex-VAT column.** I replaced the amount rather than adding columns. If Inês needs both, that's a small addition.
