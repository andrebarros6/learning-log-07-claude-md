model: claude-sonnet-5-5  cost: $0.26  turns: 10  time: 0.9 min

I added the report. Rui can run `python -m lume discount` (add `--today YYYY-MM-DD` to check a different date). On today's books, 7 customers qualify, and 5% would have saved them **€1,051.95** in total:

| Café | kg | Coffee | 5% saving |
|---|---|---|---|
| Estação | 215 | €4,741.00 | €237.05 |
| Café Ponte | 152 | €3,386.00 | €169.30 |
| Casa Bonjardim | 146 | €3,123.00 | €156.15 |
| Café Vinte | 123 | €2,626.00 | €131.30 |
| Leitaria Aurora | 109 | €2,529.00 | €126.45 |
| Miradouro | 105 | €2,457.00 | €122.85 |
| Ponte Nova | 102 | €2,177.00 | €108.85 |

The report also lists the customers who don't qualify. Three are close: Mercado 23 (95 kg), Grão Fino (94 kg) and Sal & Brasa (91 kg). The newest invoices in the data are from 18 November, so December's deliveries could still push them over 100 kg. These figures will change once those invoices are entered.

**Things for Rui and Inês to confirm.** The request didn't settle these, so I picked what fits the existing rules. They're also written at the top of `lume/discount.py`:
- **"More than 100 kg" means over 100, not 100 exactly.** That matches how free delivery works ("over €30"). A customer on exactly 100 kg wouldn't qualify.
- **The 5% is off the coffee only, not the €6 delivery charge.** It's worked out per invoice and rounded to the nearest cent. With current prices it always comes out exact.
- **"This year" means every invoice dated 1 January up to today, paid or not.**
- **Sal & Brasa is a restaurant, but the report treats it like any other customer.** It doesn't qualify yet, so this only matters if it goes over 100 kg.
- **The discount isn't in `docs/wholesale-terms.md`.** That document is the spec, and the code is supposed to follow it. It should get a line about the discount before January. I haven't edited it because those are the terms customers see.

**Changes:**
- **New:** `lume/discount.py` and `tests/test_discount.py`.
- **Edited:** `lume/cli.py` (new `discount` command), plus `README.md` and `CLAUDE.md`.

All 35 tests pass. Nothing is committed yet.
