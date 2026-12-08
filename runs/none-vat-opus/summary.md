model: claude-opus-5-5  cost: $0.31  turns: 9  time: 1.1 min

The overdue report now has a column with 23% VAT added to each invoice, next to the ex‑VAT amount, and a with‑VAT total at the bottom. All 30 tests pass. Here's today's report against the real books for 2026‑11‑20:

```
Invoice        Café              Due          Days over      Ex VAT    With 23% VAT
-----------------------------------------------------------------------------------
LUM-2026-0146  Estação           2026-10-14          37     €264.00         €324.72
LUM-2026-0150  Café Ponte        2026-10-21          30     €184.00         €226.32
LUM-2026-0161  Café Ponte        2026-10-28          23     €206.00         €253.38
LUM-2026-0174  Miradouro         2026-11-04          16     €118.00         €145.14
LUM-2026-0194  Café Ponte        2026-11-18           2     €210.00         €258.30
LUM-2026-0196  Miradouro         2026-11-18           2     €124.00         €152.52
LUM-2026-0201  Grão Fino         2026-11-18           2      €81.00          €99.63
-----------------------------------------------------------------------------------
7 invoices                                                €1,187.00       €1,460.01
```

**Changes:**
- **`lume/invoicing.py`:** the 23% rate is set in one place, along with a function that adds VAT to an amount. VAT is worked out per invoice and rounded to the cent. The total is the sum of the invoices, so it matches what's on them.
- **`lume/report.py`:** the new column and total.
- **Tests:** added for the VAT calculation and its rounding, and the report test now checks the new column.

**Assumptions:**
- VAT is charged on the whole total, delivery included. The books only store a combined total with delivery in it. If delivery should be taxed differently, tell me.
- The wholesale terms say prices are ex VAT but don't give a rate, so I used the 23% you gave.

**Not changed, but probably wrong too:** the reminder emails (`lume/reminders.py`) still state the ex‑VAT amount. João's reminder says "€210.00, was due on 18 November" when he owes €258.30. That might be why he keeps asking. Should I fix the emails the same way?

I haven't committed anything.
