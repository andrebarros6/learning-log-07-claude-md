model: claude-haiku-5-5  cost: $0.02  turns: 15  time: 1.2 min

I added `python -m lume price-notice`, which prints one notice per café for Inês to hand over with their next delivery. The full suite passes (37 tests, up from 28), and the CSVs are untouched. I haven't committed anything.

Run it like this:

```
python -m lume price-notice --casa 23 --effective 2027-02-01
```

Each notice gives the new price and the cost of the café's usual weekly Casa order at that price, for example:

> From 1 February, Casa will be €23.00 per kg, ex VAT, before delivery.
> At that price, your usual weekly order of 6 kg of Casa comes to €138.00 a week, ex VAT.

Choices I made that you may want to change:

- **Usual order:** the median of each café's last eight Casa deliveries. The median keeps one unusual week from skewing it. A half-kg median is handled, so 5.5 kg prints as €126.50.
- **Grão Fino** has never ordered Casa, so it gets no notice. The command says so on stderr.
- **Delivery** is not included in the weekly cost. Porto's free-delivery threshold depends on the whole order, not just Casa, so I left it out and the notice says "before delivery".
- **Notice period:** the terms require at least four weeks' notice. If `--effective` is closer than that to today, the command prints a warning. It still prints the notices.
- **Format:** the notices are plain letters with no To or Subject lines, since they are printed. They follow the same tone rules as the reminder emails: no exclamation marks, signed by Inês.

The code is in `lume/price_notice.py`, with the CLI wiring in `lume/cli.py` and tests in `tests/test_price_notice.py`. I also added the command to the README and CLAUDE.md.
