model: claude-haiku-5-5  cost: $0.02  turns: 16  time: 1.0 min

The `volume` report is in place and tells Rui who qualifies for 5% off and what it would have saved each café in 2026. Seven of the twelve cafés qualify, and the discount would have saved €1,051.95 in total.

| Café | Kg bought | Coffee | 5% would save |
|---|---|---|---|
| Estação | 215 | €4,741.00 | €237.05 |
| Café Ponte | 152 | €3,386.00 | €169.30 |
| Casa Bonjardim | 146 | €3,123.00 | €156.15 |
| Café Vinte | 123 | €2,626.00 | €131.30 |
| Leitaria Aurora | 109 | €2,529.00 | €126.45 |
| Miradouro | 105 | €2,457.00 | €122.85 |
| Ponte Nova | 102 | €2,177.00 | €108.85 |

Mercado 23 is just under the line at 95 kg. The report lists all twelve cafés, with the other five marked "no".

Run it with `python -m lume volume --today 2026-12-07`. The totals match an independent calculation from the raw CSV, and the test suite passes (35 tests, 7 of them new).

Choices I made, so you can redirect me:
- **"Bought this year"** means all invoices dated in 2026, paid or unpaid. The year comes from `--today`.
- **"More than 100 kg"** is strict, so exactly 100 kg doesn't qualify. Kg is summed across all coffee lines.
- **The 5% applies to coffee only**, not delivery, and is rounded half-up to the cent.

Files changed:
- `lume/invoicing.py`: the threshold and rate constants.
- `lume/volume.py`: new, the calculation and report.
- `lume/cli.py`: the new `volume` command.
- `tests/test_volume.py`: new.
- `README.md` and `CLAUDE.md`: the command added to the docs.

The discount isn't in `docs/wholesale-terms.md` yet. CLAUDE.md says the terms are the spec, so you may want Inês and Rui to add it there before January. I haven't edited the terms, since they're a customer-facing document. I haven't committed anything either.
