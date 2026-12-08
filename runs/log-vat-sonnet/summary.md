model: claude-sonnet-5-5  cost: $0.15  turns: 14  time: 0.6 min

The overdue report now has a **With VAT** column next to the ex-VAT amount, and the total line shows both. All 30 tests pass. Here is the report for 20 November on the real books:

```
Invoice        Café              Due          Days over      Ex VAT    With VAT
-------------------------------------------------------------------------------
LUM-2026-0146  Estação           2026-10-14          37     €264.00     €324.72
LUM-2026-0150  Café Ponte        2026-10-21          30     €184.00     €226.32
LUM-2026-0161  Café Ponte        2026-10-28          23     €206.00     €253.38
...
7 invoices                                                €1,187.00   €1,460.01
```

João's three overdue invoices come to €737.97 with VAT.

**What changed:**
- **`lume/invoicing.py`:** added `VAT_PERCENT = 23` next to the other rates, as `CLAUDE.md` asks. Added a `with_vat()` function that rounds to the nearest cent, with halves going up, using whole-cent integer arithmetic like the other calculations.
- **`lume/report.py`:** VAT is worked out for each invoice, and the with-VAT total is the sum of those rows, so the column adds up if someone checks it by hand.
- **Tests:** added tests for `with_vat` (including the rounding) and updated the report test for the new columns.

**Worth knowing:**
- **The 23% rate isn't in `docs/wholesale-terms.md`.** The terms only say prices are ex VAT, so the rate is in the code but not written down anywhere else. It might be worth adding it to the terms.
- **The reminder email still quotes the amount ex VAT** ("€210.00, was due…"), and João sees that too. I left it alone because you only asked about the report. Changing it to the with-VAT amount is a one-line change if you want it.
- **No late fee has been added**, in line with the house rule.

I haven't committed anything.
