model: claude-opus-5-5  cost: $0.59  turns: 22  time: 1.9 min

I've added the report. Run it with `python -m lume discount` (add `--today` to pick a different day). All 35 tests pass, including 7 new ones. On today's books:

```
Café                  kg        Coffee    5% saves
--------------------------------------------------
Estação              215     €4,741.00     €237.05
Café Ponte           152     €3,386.00     €169.30
Casa Bonjardim       146     €3,123.00     €156.15
Café Vinte           123     €2,626.00     €131.30
Leitaria Aurora      109     €2,529.00     €126.45
Miradouro            105     €2,457.00     €122.85
Ponte Nova           102     €2,177.00     €108.85
--------------------------------------------------
7 qualify            952    €21,039.00   €1,051.95

Not over yet: Mercado 23 95 kg, Grão Fino 94 kg, Sal & Brasa 91 kg, Pão de Cima 60 kg, Tasca do Rio 56 kg
```

**Decisions Rui should check.** Each one changes who qualifies or how much they save:
- **"More than 100 kg" means 101 kg or more.** Exactly 100 doesn't count. Ponte Nova (102) and Miradouro (105) only just qualify.
- **The 5% is off the coffee only, not the delivery charge.** It's worked out on each invoice, rounded half up to the cent, and added up for the year.
- **Unpaid invoices count.** They're still coffee the café bought.
- **The year runs from 1 January up to today.** December isn't over, so Mercado 23 (95 kg), Grão Fino (94) and Sal & Brasa (91) could still go over 100 kg. That's why the report lists them.
- **Sal & Brasa is included** even though it's a restaurant. It's in `cafes.csv` like everyone else.

**What changed:**
- `lume/invoicing.py`: the 100 kg limit and the 5% are named settings there, next to `PAYMENT_DAYS`. There's also a small half-up percentage helper that uses whole cents only.
- `lume/report.py`: the new report.
- `lume/cli.py`: the new `discount` command.
- `README.md`: one line showing how to run it.
- `tests/test_discount.py`: the new tests.

The report is only for Rui and isn't sent to cafés, so it doesn't end with Inês's signature. Nothing is committed.

The README says the terms win when the code and the terms disagree, and `docs/wholesale-terms.md` doesn't mention this discount yet. Inês and Rui sign that document, so I didn't edit it. They'll want to add the discount before January.
