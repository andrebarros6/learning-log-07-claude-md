model: claude-opus-5-5  cost: $0.37  turns: 15  time: 0.9 min

The overdue report now shows a "With VAT" column next to the existing amount, which I've renamed "Ex VAT". The bottom line has both totals too. All 29 tests pass.

```
Invoice        Café              Due          Days over      Ex VAT    With VAT
-------------------------------------------------------------------------------
LUM-2026-0146  Estação           2026-10-14          51     €264.00     €324.72
LUM-2026-0150  Café Ponte        2026-10-21          44     €184.00     €226.32
...
27 invoices                                               €3,934.00   €4,838.82
```

- **The calculation:** 23% is added to each invoice's total, delivery included, and rounded to the nearest cent, so it should match what the café sees on its invoice. The report total adds up those rounded amounts.
- **Where the rate lives:** I put it in one place, `VAT_PERCENT = 23` in `lume/invoicing.py`. `docs/wholesale-terms.md` only says prices are ex VAT and never gives the 23% figure, so a comment there explains where the number comes from.
- **Tests:** I updated the report test for the new column and added one that checks the rounding.

**Decision for you:** the reminder email still gives the ex-VAT amount ("€210.00, was due on 18 November"), so João is told a figure lower than what he actually owes. I left it alone because you only asked about the report. Changing it to the with-VAT amount is a one-line change — should I do it?

I haven't committed anything.
