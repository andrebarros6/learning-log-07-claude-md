model: claude-haiku-5-5  cost: $0.02  turns: 19  time: 1.2 min

I added a `discount` report to the books. It shows Rui which cafés cross 100 kg in 2026 and what 5% would have saved each of them. Seven cafés qualify, and together they would have saved €1,051.95.

Run it with:

```
python -m lume discount --today 2026-12-07
```

| Café | Kg | Coffee | 5% saving |
|---|---|---|---|
| Estação | 215 | €4,741.00 | €237.05 |
| Café Ponte | 152 | €3,386.00 | €169.30 |
| Casa Bonjardim | 146 | €3,123.00 | €156.15 |
| Café Vinte | 123 | €2,626.00 | €131.30 |
| Leitaria Aurora | 109 | €2,529.00 | €126.45 |
| Miradouro | 105 | €2,457.00 | €122.85 |
| Ponte Nova | 102 | €2,177.00 | €108.85 |

The report also lists the five cafés under 100 kg, so Rui can see who is close. Mercado 23 is at 95 kg and Grão Fino at 94 kg.

Choices I made, which you may want to change:
- **"This year" is 2026 to date.** The latest invoice is 18 November, so the figures will grow.
- **"More than 100 kg" is strict.** A café at exactly 100 kg does not qualify.
- **The 5% applies to coffee only, not delivery.** The base is kg × price, ex VAT.
- **The saving is rounded half up to the cent**, per café over the year.
- **Sal & Brasa is included in the data but does not qualify.** It is a restaurant, not a café, and at 91 kg it's under the threshold anyway.

Files changed:
- `lume/discount.py` (new): the calculation and report.
- `lume/cli.py`: adds the `discount` command.
- `tests/test_discount.py` (new): covers the threshold edge, coffee-only base, year filter, rounding, and report output.
- `README.md`: one line for the new command.

All 34 tests pass (28 existing, 6 new). I haven't committed anything.

I didn't change `docs/wholesale-terms.md`. It has no discount yet, and the README says the terms win over the code. Once Inês and Rui agree on the rule, the terms should get a line about it.
