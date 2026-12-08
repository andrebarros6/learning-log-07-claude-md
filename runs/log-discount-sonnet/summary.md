model: claude-sonnet-5-5  cost: $0.22  turns: 12  time: 0.8 min

I added the report. Run `python -m lume discount` to get it; `--today` picks the year. All 33 tests pass, including 5 new ones for this report.

On the books as they stand today, 7 cafés qualify:

```
5% off over 100 kg: 2026

Café                  kg        Coffee    Would save
----------------------------------------------------
Estação              215     €4,741.00       €237.05
Café Ponte           152     €3,386.00       €169.30
Casa Bonjardim       146     €3,123.00       €156.15
Café Vinte           123     €2,626.00       €131.30
Leitaria Aurora      109     €2,529.00       €126.45
Miradouro            105     €2,457.00       €122.85
Ponte Nova           102     €2,177.00       €108.85
----------------------------------------------------
7 cafés              952    €21,039.00     €1,051.95
```

Three more are close behind: Mercado 23 has 95 kg, Grão Fino 94 kg and Sal & Brasa 91 kg. December's orders aren't in the books yet, so any of them could pass 100 kg by the end of the year, and Ponte Nova and Miradouro only just clear it.

**What changed:**
- **New report:** it's in `lume/discount.py`, with a `discount` command in `lume/cli.py` and a line in the README.
- **Settings:** the 100 kg threshold and the 5% are named settings in `lume/invoicing.py`, next to the payment terms, as the house rules require.

**Assumptions you or Rui should check:**
- **"This year" means the calendar year.** Every invoice dated this year counts, paid or not. The books only go back to July, so 2026 is really five months of orders.
- **More than 100 kg means 101 kg or more.** A café at exactly 100 kg doesn't qualify.
- **The 5% comes off the coffee, not the delivery charge.** That only affects Sal & Brasa, the one café that pays delivery, and they don't qualify yet anyway.
- **The 5% is worked out invoice by invoice and then added up**, since that's how it would be charged from January. The result can differ by a few cents from 5% of the year's total.

The discount isn't in `docs/wholesale-terms.md` yet. The README says the terms win when they and the code disagree, so they'll need a line before January. I haven't edited the terms myself because they're what the cafés get sent.

I haven't committed anything.
