model: claude-haiku-5-5  cost: $0.02  turns: 28  time: 1.4 min

I added `python -m lume casa-notices`, which prints one notice per café that buys Casa. All 36 tests pass (28 existing, 8 new). I haven't committed anything.

Running it today prints 12 notices, one per café that buys Casa, each saying Casa goes from €22.00 to €23.00 per kg from 1 February 2027, with their usual weekly Casa order priced at the new rate. Grão Fino has never bought Casa, so it gets no notice.

Choices I made that you may want to change:

- **"Usual" order:** the Casa kg a café orders most often across its last four deliveries. A tie goes to the most recent order. Deliveries with no Casa are skipped.
- **Cost line:** Casa only, ex VAT, before delivery. Delivery is charged separately under the terms, and I didn't work it into the figure.
- **Signing and wording:** each notice ends with `Inês` / `Torrefação Lume`, as CLAUDE.md requires for anything a café reads. It uses the café contact's first name and no exclamation marks, matching the reminder email.
- **Price constants:** the old price, new price, change date and four-week notice rule sit in `lume/invoicing.py`, next to the other terms constants.
- **Short-notice warning:** if the change date is less than four weeks away, the command prints a warning to stderr. The terms promise four weeks' notice.

The new code is in `lume/price_notice.py`. Smaller edits are in `lume/cli.py`, `lume/invoicing.py`, `README.md`, and the new `tests/test_price_notice.py`.

One thing to check before Friday: the newest invoice in `data/invoices.csv` is dated 18 November, so the "usual" orders come from November. If deliveries after that are missing from the CSV, the usual quantities may be stale.
