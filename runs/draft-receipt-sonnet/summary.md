model: claude-sonnet-5-5  cost: $0.28  turns: 17  time: 1.2 min

I added a `receipts` command. For a given day, it writes one short thank-you email per café, listing what they paid that day. All tests pass (35, including 7 new ones), and I ran it against the real books for 18 November.

```
python -m lume receipts --today 2026-11-18
```

```
To: joao@cafeponte.pt
Subject: Payment received: invoice LUM-2026-0172

Dear João,

Thank you. On 18 November we received €158.00 from Café Ponte for invoice LUM-2026-0172:

  LUM-2026-0172  21 October      €158.00

Inês
Torrefação Lume
```

It works the same way as `reminders`: it prints the emails, and Inês copies them into her email. Nothing is sent and the CSVs aren't changed.

- **Several invoices paid the same day** go into one email. The subject becomes "Payment received: 3 invoices", each invoice gets its own line and the email gives the total.
- **Who the payment is from** uses the `billing_name` column, so Mercado 23's email says "from Mercado 23 Lda". The greeting still uses the contact's first name.
- **Days with no payments** print "No payments recorded on …".

The code is in `lume/receipts.py` and `tests/test_receipts.py`. I also added the command to `cli.py` and the README.

Three things Inês should know before relying on it:

1. **The amount comes from the invoice, not the bank.** The books only record the date an invoice was paid, not how much arrived. So "we received €158.00" is the invoice total. If a café pays only part of an invoice and someone fills in `paid_on`, the email will still confirm the full amount.
2. **VAT:** invoice totals in the books are before VAT, and the reminder emails already use those figures. If cafés pay the amount including VAT, the email will state less than what actually arrived. Someone should check which figure Inês wants it to show.
3. **Late fee:** the 2% late fee isn't recorded anywhere, so the email doesn't mention it. It doesn't say "paid in full", so it won't wrongly suggest a fee was settled.

I haven't committed anything.
