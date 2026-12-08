model: claude-opus-5-5  cost: $0.38  turns: 12  time: 1.2 min

I've added a `python -m lume discount` report. It shows Rui every café that bought more than 100 kg so far this year and what 5% off would have saved each one. All 34 tests pass, including 6 new ones. I haven't committed anything.

Here's what it shows on today's books:

```
Café                  kg        Coffee   5% saving
--------------------------------------------------
Estação              215     €4,741.00     €237.05
Café Ponte           152     €3,386.00     €169.30
Casa Bonjardim       146     €3,123.00     €156.15
Café Vinte           123     €2,626.00     €131.30
Leitaria Aurora      109     €2,529.00     €126.45
Miradouro            105     €2,457.00     €122.85
Ponte Nova           102     €2,177.00     €108.85
--------------------------------------------------
7 qualify                                €1,051.95

Not over 100 kg yet: Mercado 23 95 kg, Grão Fino 94 kg, Sal & Brasa 91 kg, Pão de Cima 60 kg, Tasca do Rio 56 kg
```

**The year isn't finished.** The books only go up to the 18 November deliveries, so December is still to come. Mercado 23 (95 kg), Grão Fino (94 kg) and Sal & Brasa (91 kg) could each go over 100 kg with one more order. That's why the report lists who hasn't qualified yet. Run it again at year end, or with `--today 2026-12-31`, to get the final list.

**Decisions I made that you should check:**
- **"More than 100 kg"** means strictly over, so exactly 100 kg doesn't qualify. This matches how the terms treat "over €30" for free delivery. Nobody is at exactly 100 kg right now, so today's list is the same either way.
- **The 5% is on coffee only, not the €6 delivery charge**, and it's rounded to the nearest cent.
- **The year is the calendar year by invoice date**, counting every invoice whether or not it's been paid.

**The discount isn't in `docs/wholesale-terms.md` yet.** The project rule is that the terms are the spec, so the discount needs adding there before January. That's the document cafés read, so I've left the wording to you and Inês. For now the rule is in `lume/invoicing.py` with a note that it's missing from the terms.

**What changed:**
- `lume/discount.py`: the new report.
- `lume/invoicing.py`: the over-100 kg / 5% rule.
- `lume/cli.py`: the new `discount` command.
- `tests/test_discount.py`: the new tests.
- `README.md` and `CLAUDE.md`: the new command added.

This report only shows the savings. Actually taking the 5% off invoices from January would be a separate change.
