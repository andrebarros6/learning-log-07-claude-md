model: claude-sonnet-5-5  cost: $0.14  turns: 11  time: 0.7 min

The overdue report now has a **With VAT** column next to the ex-VAT amount, and the total line shows both. All 29 tests pass.

```
Invoice        Café              Due          Days over      Ex VAT    With VAT
LUM-2026-0150  Café Ponte        2026-10-21          44     €184.00     €226.32
...
27 invoices                                               €3,934.00   €4,838.82
```

- **Code:** the 23% rate is a constant, `VAT_PERCENT`, in `lume/invoicing.py`. A new `with_vat()` function next to it adds the VAT to each invoice and rounds half up to the cent. The total is the sum of the rounded per-invoice amounts, so it matches the column above it. The VAT is added to the whole invoice total, delivery charge included.
- **Tests:** I updated the exact-layout assertion in `test_report` to match the new column, and added a test for the rounding, including credits.
- I haven't committed anything.

Two things to raise with Inês and Rui:

1. **The rate isn't in the terms.** `CLAUDE.md` says business rules must trace back to `docs/wholesale-terms.md`. The terms say prices are "ex VAT" but never give a rate, so 23% comes from you, not from the spec. One line under "Prices", such as "VAT is added at 23%", would close that gap. I didn't edit the terms myself because they're their document.
2. **The reminder emails still show the ex-VAT amount.** The email João receives says "€210.00, was due on…", but with VAT he actually owes €258.30. That's the same mismatch, in text that goes to customers. I can change it to the with-VAT amount if you'd like.
