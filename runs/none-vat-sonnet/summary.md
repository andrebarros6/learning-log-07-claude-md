model: claude-sonnet-5-5  cost: $0.18  turns: 23  time: 0.7 min

The overdue report now has a 23% VAT column. I kept the ex-VAT amount next to it, so Inês sees both figures. All 30 tests pass, and on 20 November the report looks like this:

```
Invoice        Café              Due          Days over      Ex VAT     Inc VAT
-------------------------------------------------------------------------------
LUM-2026-0146  Estação           2026-10-14          37     €264.00     €324.72
LUM-2026-0150  Café Ponte        2026-10-21          30     €184.00     €226.32
LUM-2026-0161  Café Ponte        2026-10-28          23     €206.00     €253.38
...
-------------------------------------------------------------------------------
7 invoices                                                €1,187.00   €1,460.01
```

**What changed:**
- **`lume/invoicing.py`:** added the 23% rate and a `with_vat()` function that adds VAT and rounds to the nearest cent, with half a cent rounding up.
- **`lume/report.py`:** the report has "Ex VAT" and "Inc VAT" columns. VAT is worked out on each invoice and the results are added up, so the inc-VAT total matches the rows exactly.
- **Tests:** I updated the report test and added tests for the VAT calculation and its rounding.

**Check before relying on it:**
- **Rounding:** I assumed your actual invoices round VAT per invoice, to the nearest cent with half a cent going up. If your invoicing software does it differently, some figures could be a cent off what João sees.
- **Same rate on everything:** 23% is applied to the whole total, delivery included.

The reminder email still shows the ex-VAT amount. For example, the one going to João for LUM-2026-0194 says €210.00, but he owes €258.30. Want me to change that to the inc-VAT figure too?

I haven't committed anything.
