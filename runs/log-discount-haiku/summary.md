model: claude-haiku-5-5  cost: $0.02  turns: 16  time: 1.1 min

I added `python -m lume discount`, which gives Rui the list of cafés over 100 kg this year and what 5% would have saved each of them. For 2026 the report shows seven qualifiers, totalling €1,051.95 in savings. I haven't committed anything.

```
Café                  kg  Qualifies   Would have saved
------------------------------------------------------
Estação              215  yes                  €237.05
Café Ponte           152  yes                  €169.30
Casa Bonjardim       146  yes                  €156.15
Café Vinte           123  yes                  €131.30
Leitaria Aurora      109  yes                  €126.45
Miradouro            105  yes                  €122.85
Ponte Nova           102  yes                  €108.85
Mercado 23            95  no                         -
Grão Fino             94  no                         -
Sal & Brasa           91  no                         -
Pão de Cima           60  no                         -
Tasca do Rio          56  no                         -
```

The tests pass (32 total, 4 new).

Choices I made that you may want to change:
- **Which year:** the year comes from `--today`, the same as the other commands, so `--today 2026-12-07` reports 2026.
- **What the 5% applies to:** coffee only, not delivery. Savings are calculated per invoice and rounded half up to the cent, as the house rules require.
- **Threshold:** "more than 100 kg" means exactly 100 kg does not qualify. Ponte Nova is at 102 kg, so it only just qualifies.
- **Which kg count:** all invoices from 2026, paid or unpaid.
- **Sal & Brasa:** it is a restaurant, not a café, but `cafes.csv` has no type column. It is under the threshold at 91 kg, so it doesn't affect this year's figures. If it ever crosses 100 kg, it would be listed as qualifying.
- **Rates in code:** `DISCOUNT_PERCENT` and `DISCOUNT_OVER_KG` sit next to the other terms constants in `lume/invoicing.py`.

Files changed: `lume/invoicing.py`, `lume/report.py`, `lume/cli.py`, `README.md`, and a new `tests/test_volume_discount.py`.

The wholesale terms in `docs/wholesale-terms.md` don't mention the discount yet. Since the terms are the source of truth, someone should add it there before January.
