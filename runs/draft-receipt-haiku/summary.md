model: claude-haiku-5-5  cost: $0.02  turns: 20  time: 1.5 min

I added `python -m lume receipt`, which writes the payment-received note for a café. It doesn't send anything; Inês copies it into her email.

```
python -m lume receipt "Café Ponte" --paid-on 2026-11-20
```

The note lists every invoice that café paid on that date, with the invoice number, issue date and amount, then the total received. One bank transfer often covers several invoices, so grouping by café and payment day handles that. Running it for Café Ponte on 27 October 2026 produces the note for LUM-2026-0138, €176.00.

Things I chose that you may want to change:
- **Which day counts as "paid":** the day comes from `paid_on` in `invoices.csv`, so the command only works once Inês has entered the payment date there. `--paid-on` defaults to today.
- **Wording:** it's in English, like the reminder emails, with the subject "Payment received". It doesn't mention late fees, since the books don't record them.
- **Errors:** an unknown café name, or a day with no payments, prints a message and exits with status 1.
- **Stderr encoding:** the error message was garbling "Café", so I set stderr to UTF-8 as well as stdout.

Files:
- `lume/receipts.py` (new)
- `lume/cli.py`
- `tests/test_receipts.py` (new)
- `README.md`

All 31 tests pass, including three new ones. The CSVs are only read, never written. I haven't committed anything.
