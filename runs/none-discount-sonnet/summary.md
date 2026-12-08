model: claude-sonnet-5-5  cost: $0.19  turns: 14  time: 0.9 min

I added a report. Rui runs `python -m lume discount` and it lists who qualifies and what 5% would have saved each of them. The 28 existing tests and 8 new ones in `tests/test_discount.py` all pass.

**Seven cafés have bought more than 100 kg so far this year.** Together, 5% would have saved them €1,051.95:

| Café | kg | 5% saving |
|---|---|---|
| Estação | 215 | €237.05 |
| Café Ponte | 152 | €169.30 |
| Casa Bonjardim | 146 | €156.15 |
| Café Vinte | 123 | €131.30 |
| Leitaria Aurora | 109 | €126.45 |
| Miradouro | 105 | €122.85 |
| Ponte Nova | 102 | €108.85 |

(Earlier I said five cafés were over 100 kg; it's seven.)

**The year isn't over, so this list can still grow.** The books run to 18 November and today is 7 December. Mercado 23 needs 6 more kg, Grão Fino 7 and Sal & Brasa 10, and one or two December orders would get them there. The report also lists everyone below the line with how many kg they still need. Run it again on 31 December, or with `--today 2026-12-31`, for the final list.

**Choices I made that you or Rui should check:**
- **5% of the coffee only, not delivery.** Sal & Brasa is the only customer with delivery charges, and it doesn't qualify yet, so this doesn't change any number above.
- **"More than 100 kg" means 101 or more.** A café on exactly 100 kg doesn't qualify.
- **"This year" means invoices dated 2026, paid or not.** It counts what they bought, not what they've paid for.
- **Sal & Brasa is included** even though it's a restaurant. Leave it out if the discount is only for cafés.

**The terms don't mention the discount yet.** The README says the terms win when they disagree with the code, so add the discount to `docs/wholesale-terms.md` before January. I haven't changed that file, because it's the document customers see.

The code is in `lume/discount.py`, with the new command in `lume/cli.py` and a line in the README. I haven't committed anything.
