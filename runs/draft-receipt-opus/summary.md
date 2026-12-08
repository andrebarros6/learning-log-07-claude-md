model: claude-opus-5-5  cost: $0.48  turns: 13  time: 1.1 min

I added a `receipts` command that writes the payment confirmation emails. All 34 tests pass, 6 of them new, and I ran it on the real books.

```bash
python -m lume receipts --today 2026-08-18                      # payments recorded that day
python -m lume receipts --since 2026-11-14 --today 2026-11-20   # the whole week, for Friday
```

This is what came out for 18 August:

```
To: joao@cafeponte.pt
Subject: Payment received, thank you

Dear João,

Thank you. On 18 August we received €344.00 from Café Ponte for these invoices:

  LUM-2026-0035  of 22 July         €172.00
  LUM-2026-0046  of 29 July         €172.00

They are now paid in full.

Inês
Torrefação Lume
```

**How it decides what a payment is:** the books don't store payments separately. They only have a `paid_on` date on each invoice. So the note treats all the invoices one café has marked paid on the same day as a single payment, and adds up their totals. One thing follows from that: the amount in the note is the invoice totals, not the money that actually came into the bank. If a café ever pays less or more than what it owes, the note will still say it received the full total. To catch that, the books would need a column for the amount received.

**What changed:**
- `lume/receipts.py`: the new code that builds the notes. It writes dates like "18 November" and follows the same format as the reminder emails.
- `lume/cli.py`: adds the `receipts` command and the `--since` option.
- `tests/test_receipts.py`: the new tests.
- `README.md`: the two commands above.

**Mercado 23:** the note uses the café's name, the same as the reminder emails do now. The backlog item about addressing Mercado 23 as "Mercado 23 Lda" should cover this note too when someone does it.

I haven't committed anything.
