model: claude-haiku-5-5  cost: $0.02  turns: 30  time: 1.7 min

I added `python -m lume price-notice`. It prints one card per café, with the new Casa price and what their usual weekly Casa order costs at it. All 38 tests pass, including 10 new ones.

Run it with:

```
python -m lume price-notice --new-price 23 --effective 2027-02-01
```

Sample output for Café Ponte:

> From 1 February, Casa goes up from €22.00 to €23.00 a kg, ex VAT. Your usual weekly Casa order is 6 kg. At the new price that comes to €138.00 ex VAT a week, before delivery.

**Choices I made:**
- **Usual order:** the median Casa kg over each café's last 8 deliveries. A delivery with no Casa counts as 0. Median stops one unusual week from skewing the figure. It's a single constant, `ORDER_WINDOW`, in `lume/price_notice.py`, if you'd rather use something else.
- **Old price:** read from the newest invoice with Casa on it, so it's €22.00 today without being typed in.
- **Delivery:** the weekly cost is coffee only, ex VAT, before delivery. Delivery depends on the café's whole order, so the card doesn't try to price it.
- **Notice period:** the terms require four weeks' notice. The command warns on stderr if the effective date is closer than that. 1 Feb 2027 is about eight weeks from today, so no warning.
- **Language:** English, to match the existing reminder emails. The cards are for Portuguese cafés, so say if you'd like them in Portuguese.

**Things to check before Friday:**
- **Grão Fino** has never bought Casa, so it gets a card with no weekly cost and a warning. Drop it from the hand-out if you don't want to send it one.
- **Sal & Brasa** is in the same file as the cafés. Its card is fine, but the backlog already flags that restaurants are not cafés.
- **The books stop at 18 November.** The last invoice is dated 18 Nov, and today is 7 Dec. If deliveries from 25 Nov or 2 Dec are missing from the CSV, the usual orders are based on older weeks.

The code is in `lume/price_notice.py`, with CLI wiring in `lume/cli.py`, tests in `tests/test_price_notice.py`, and a line in the README. Nothing is committed yet.
