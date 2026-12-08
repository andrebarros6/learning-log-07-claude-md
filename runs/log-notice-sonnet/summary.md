model: claude-sonnet-5-5  cost: $0.22  turns: 15  time: 1.2 min

I've added `python -m lume casa-notice`. It prints one notice per café in `cafes.csv`, with a line of `=` between them so Inês can cut them apart. The new tests pass (34 in total), and I ran the command on the real books. A typical notice:

```
Café Ponte

Dear João,

From 1 February, Casa goes up from €22.00 to €23.00 a kg, ex VAT.

Your usual weekly order of 6 kg of Casa will come to €138.00, up from €132.00.

Thank you for buying from us.

Inês
Torrefação Lume
```

Decisions you may want to change:

- **What "usual weekly order" means:** the middle value of the café's last 8 orders that included Casa, in whole kg. If it falls between two numbers, it rounds up. Weeks with no Casa aren't counted as 0 kg, and one unusually large order doesn't change the result. The 8 is a constant called `USUAL_ORDER_WEEKS`.
- **Grão Fino has never ordered Casa.** They still get a notice with the new price, but without the line about their usual order. The terms promise notice of Casa price changes, so I didn't leave them out.
- **The cost is for Casa only, ex VAT.** It doesn't include delivery or any other coffees they order.
- **The dates and prices are constants** in `lume/invoicing.py` (`CASA_PRICE_NOW`, `CASA_NEW_PRICE`, `CASA_NEW_PRICE_FROM`), as `CLAUDE.md` asks. The date is 1 February 2027, and the notice just says "1 February".
- **Mercado 23's notice is addressed to the stall and Rui, not "Mercado 23 Lda".** The backlog asks for the company name only on invoices and reminders, and this notice is neither.

The code is in `lume/notices.py`, with tests in `tests/test_notices.py`. I also added the command to the README. Nothing is committed yet.
