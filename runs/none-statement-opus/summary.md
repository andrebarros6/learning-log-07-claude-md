model: claude-opus-5-5  cost: $0.55  turns: 17  time: 1.8 min

I've added a `statement` command that prints one café's unpaid invoices on a single page, ready to send to the café. All 36 tests pass, including 8 new ones. This is João's statement for today, from the real books:

```
$ python -m lume statement "Café Ponte"
Torrefação Lume
Statement for Café Ponte
7 December 2026

Invoice        Date               Due                    Amount
---------------------------------------------------------------
LUM-2026-0150  7 October 2026     21 October 2026       €184.00  47 days overdue
LUM-2026-0161  14 October 2026    28 October 2026       €206.00  40 days overdue
LUM-2026-0194  4 November 2026    18 November 2026      €210.00  19 days overdue
LUM-2026-0213  18 November 2026   2 December 2026       €184.00  5 days overdue
---------------------------------------------------------------
4 open invoices                                         €784.00
of which overdue                                        €784.00

Payment is due 14 days after the invoice date, by bank transfer.
If you've paid any of these in the last few days, thank you, and please ignore them.
```

How it works:
- **Which invoices it lists:** the ones still unpaid on the statement date, oldest first. If you pass `--today` with an earlier date, invoices issued after that date are left out, and ones paid after it still show as open.
- **Wording:** dates are written out in full with the year, as in the reminder emails, because a statement can cover two years. A café with nothing open gets "Nothing outstanding."
- **Name at the top:** it uses `billing_name`, so Mercado 23's says "Statement for Mercado 23 Lda". This covers statements only. Invoices and reminders still need that backlog item.
- **Mistyped café name:** you get an error listing the cafés.

I also fixed something I found along the way: on a Windows console, the app's error messages showed "Café" and "Estação" as garbled characters. Errors now print in UTF-8, like the normal output. The README lists the new command.

**Decision for you: the 2% late fee isn't on the statement.** Under the terms, two of João's invoices (0150 and 0161) are past 30 days overdue, so the fee could apply. Nothing in the books records it, and the terms say you'd rather not charge it, so I didn't add charges to a customer document on my own. If you want it on statements, it fits best alongside the late-fee item for the overdue report, so both show the same number.

The code is in `lume/statement.py` and `tests/test_statement.py`, plus small changes to `lume/cli.py` and the README. Nothing is committed, and I haven't ticked the backlog item because Rui's rule is to tick on merge.
