model: claude-sonnet-5-5  cost: $0.34  turns: 17  time: 1.5 min

I added the command. To print the notices, Inês runs:

```
python -m lume price-notice --coffee Casa --price 23 --from 2027-02-01
```

It prints one notice per café, each separated by a line of `=`, ready to print and hand over. For example:

```
Café Ponte
For João Sá

Dear João,

From 1 February, Casa will be €23.00 a kg, up from €22.00.

Your usual weekly order of 6 kg of Casa will come to €138.00, up from €132.00. Prices are ex VAT.

If you have any questions, just ask when we deliver.

Inês
Torrefação Lume
```

I ran it against the real books: 11 cafés get a notice. Usual orders range from 2 kg (Leitaria Aurora) to 10 kg (Estação). All 34 tests pass, including 6 new ones in `tests/test_notices.py`.

**How it works:**
- **Usual weekly order:** the quantity of Casa the café orders most often, looking at the last 8 weeks of invoices. If two quantities come up equally often, it takes the one they ordered most recently. For example, Sal & Brasa ordered 5, 5, 6, 6 kg, so they get 6 kg.
- **Old price:** taken from the café's latest invoice rather than typed in, so the "up from €22.00" comes from the books.
- **Cost shown:** Casa only, ex VAT. Delivery isn't included, and other coffees on the order are left out.
- **Grão Fino gets no notice** because they don't buy Casa. The command says this on a separate line that doesn't get printed with the notices.
- **Four weeks' notice:** the terms promise at least four weeks before a Casa or Ribeira price change. If the start date is less than four weeks away, it prints a warning (again, not on the notices). 1 February is well clear of that.
- **Reusable:** it takes the coffee, price and start date as options, so the same command will work for the next Ribeira change.

**Other changes:**
- The new code is in `lume/notices.py`, and the command is added to `lume/cli.py`.
- Warnings are now set to UTF-8 too, so "Grão Fino" displays correctly on a Windows console.
- I added the command to `README.md` and `CLAUDE.md`.

Nothing is committed yet.
