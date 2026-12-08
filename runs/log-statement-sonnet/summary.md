model: claude-sonnet-5-5  cost: $0.28  turns: 22  time: 1.4 min

I've added a statement for each café: one page with every invoice they still owe, the date and due date of each, which ones are overdue, and the total. All 34 tests pass, including the 6 new ones.

```bash
python -m lume statement "Café Ponte"       # one café
python -m lume statement                    # every café that owes anything
python -m lume statement --today 2026-11-20 # the books as they stood on that day
```

João's statement as of today, from the real books:

```
Statement for Café Ponte
7 December 2026

Invoice         Date          Due               Amount
------------------------------------------------------
LUM-2026-0150   7 October     21 October       €184.00  overdue
LUM-2026-0161   14 October    28 October       €206.00  overdue
LUM-2026-0194   4 November    18 November      €210.00  overdue
LUM-2026-0213   18 November   2 December       €184.00  overdue
------------------------------------------------------
Total owed                                     €784.00

All of it is past its due date.
Please pay by bank transfer, quoting the invoice numbers.
If you've already paid any of these, thank you, and let us know so we can update our books.

Inês
Torrefação Lume
```

How it follows the house rules and the terms:
- **Late fee:** it's never added to the total or mentioned, even for invoices more than 30 days past due like 0150.
- **Signature:** every statement ends with Inês and Torrefação Lume, including the "no open invoices" version.
- **Name and dates:** the heading uses the billing name, so Mercado 23 gets "Mercado 23 Lda". Dates are written out, never ISO.
- **Past dates:** with `--today`, an invoice counts as open if it had been issued by that day and wasn't yet paid.

The code is in `lume/statement.py`, with the new command in `lume/cli.py`, tests in `tests/test_statement.py` and a usage line in `README.md`. Dates are shown without the year, the same as the reminders. That's fine now, but an invoice from December will be ambiguous on a January statement.

I haven't committed, and I haven't ticked the item in `BACKLOG.md` because Rui ticks items when they're merged.
