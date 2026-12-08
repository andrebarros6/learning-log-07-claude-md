model: claude-opus-5-5  cost: $0.37  turns: 12  time: 1.2 min

I added the report as a new command, `python -m lume discount`. On the real books for 2026, **7 customers qualify, and 5% off would have saved them €1,051.95 in total**:

```
Café                  Kg       Coffee    5% saving
--------------------------------------------------
Estação              215    €4,741.00      €237.05
Café Ponte           152    €3,386.00      €169.30
Casa Bonjardim       146    €3,123.00      €156.15
Café Vinte           123    €2,626.00      €131.30
Leitaria Aurora      109    €2,529.00      €126.45
Miradouro            105    €2,457.00      €122.85
Ponte Nova           102    €2,177.00      €108.85
--------------------------------------------------
7 qualify            952   €21,039.00    €1,051.95

Not over 100 kg:
Mercado 23 95 · Grão Fino 94 · Sal & Brasa 91 · Pão de Cima 60 · Tasca do Rio 56
```

The full test suite passes (37 tests), including 9 new ones for the discount report. Nothing is committed yet.

**Choices I made where the request didn't say. Please check these with Rui:**
- **The 5% is on the coffee only, not the delivery charge.** Including delivery would change the savings only slightly, since almost every customer is in Porto and gets free delivery.
- **"More than 100 kg" means 101 kg or more.** Exactly 100 kg doesn't qualify.
- **Every invoice dated in the year counts, paid or not.** It's what they bought.
- **The saving is rounded to the cent on each invoice**, because that's how the discount would show up on real invoices.
- **Restaurants are included.** Sal & Brasa is on the list (91 kg, so it doesn't qualify this year).

**Things worth knowing:**
- **The books only start in July 2026.** So "this year" means about six months of buying. If they bought from you before July, some customers near the line, like Mercado 23 (95 kg) or Grão Fino (94 kg), may really be over 100 kg.
- **The discount isn't in `docs/wholesale-terms.md` yet.** The README says the terms are the authority, so I left them for Inês and Rui to write. That's also where they'd settle the questions above.
- **This is only the report.** Actually taking 5% off January's invoices still has to be built.

The code is in `lume/discount.py` and the tests are in `tests/test_discount.py`. I also added the command to the CLI and the README. It defaults to the current year, and `--year` picks a different one.
