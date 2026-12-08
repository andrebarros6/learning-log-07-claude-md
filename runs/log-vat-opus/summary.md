model: claude-opus-5-5  cost: $0.34  turns: 15  time: 0.8 min

The overdue report now shows a "With VAT" column next to the ex-VAT amount, which I renamed from "Amount" to "Ex VAT". The totals row shows both figures. All 30 tests pass, and this is the real report for 20 November:

```
Invoice        Café              Due          Days over      Ex VAT    With VAT
-------------------------------------------------------------------------------
LUM-2026-0146  Estação           2026-10-14          37     €264.00     €324.72
LUM-2026-0150  Café Ponte        2026-10-21          30     €184.00     €226.32
LUM-2026-0161  Café Ponte        2026-10-28          23     €206.00     €253.38
...
7 invoices                                                €1,187.00   €1,460.01
```

- **How the VAT is worked out:** 23% is added to each invoice's total, delivery included, rounded half up to the cent. The rate is a named constant `VAT_PERCENT = 23` in `lume/invoicing.py`, following the CLAUDE.md rules. The "With VAT" total adds up each invoice's own rounded amount, so it matches what the cafés are actually billed.
- **Tests:** I added tests for the VAT rounding and updated the report test for the new column.

**The reminder emails still quote the ex-VAT amount.** João's email for LUM-2026-0194 says €210.00, but he owes €258.30. That's probably where his question comes from. Should I change the reminders to show the amount with VAT too?

I haven't committed anything.
