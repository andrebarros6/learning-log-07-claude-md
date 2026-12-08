model: claude-sonnet-5-5  cost: $0.22  turns: 13  time: 1.0 min

I've added a `price-notice` command. It prints a one-page notice for each café, ready for Inês to hand over with their next delivery:

```
python -m lume price-notice --new-price 23 --from 2027-02-01
```

Each notice is addressed to the café's contact by first name. It says Casa goes from €22.00 to €23.00 a kg from 1 February 2027, and gives their usual weekly Casa order at both prices plus the weekly difference (for example, "6 kg of Casa will cost €138.00 instead of €132.00, €6.00 more a week"). Prices are marked ex VAT. It's signed from Inês, in the same style as the reminder emails. All 34 tests pass, 6 of them new, and I ran it on the real books.

Choices you should check:
- **"Usual weekly order"** is the middle value of the Casa kg in each café's last 8 orders that had Casa in them. On the current books that gives 3 kg (Leitaria Aurora, Tasca do Rio) up to 10 kg (Estação). For a café whose orders vary a lot, like Miradouro (3 to 5 kg), the figure is typical, not exact.
- **€22 is read from the latest invoice**, not typed in, so the notice always matches what the café is paying now. You only give the new price and the date.
- **Grão Fino gets no notice** because they haven't ordered Casa at all since July. The command says so at the end.
- **The cost covers Casa only**, not other coffees or delivery. The rise doesn't change anyone's delivery charge: every usual order stays well over the €30 free-delivery threshold, and Sal & Brasa is outside Porto, so it pays €6 regardless.
- **Notice period:** the terms promise four weeks' notice. If the start date is less than 28 days away, the command prints a warning. 1 February is about eight weeks off, so that's fine.

The new code is in `lume/price_notice.py`, with the command added to `lume/cli.py`, tests in `tests/test_price_notice.py` and a usage note in the README. It also works for a Ribeira change with `--coffee Ribeira`. Nothing is committed yet.
