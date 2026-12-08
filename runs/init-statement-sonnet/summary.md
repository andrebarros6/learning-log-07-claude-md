model: claude-sonnet-5-5  cost: $0.32  turns: 19  time: 1.2 min

Each café now gets a one-page statement of what it owes: `python -m lume statement "Café Ponte"` prints all their unpaid invoices together. All 33 tests pass, including 5 new ones, and I ran it against the real books. Here is João's statement as of today:

```
Torrefação Lume: statement for Café Ponte, 7 December 2026

Invoice        Date          Due               Amount
-----------------------------------------------------
LUM-2026-0150  7 October     21 October       €184.00  overdue
LUM-2026-0161  14 October    28 October       €206.00  overdue
LUM-2026-0194  4 November    18 November      €210.00  overdue
LUM-2026-0213  18 November   2 December       €184.00  overdue
-----------------------------------------------------
Total open                                    €784.00
of which overdue                              €784.00

Payment is due 14 days after the invoice date, by bank transfer. If you've paid any of these in the last few days, thank you, and please ignore them.

Inês
Torrefação Lume
```

**How it works**
- **Which invoices:** it lists the café's unpaid invoices issued on or before `--today`, oldest first. It shows a total and, if any are overdue, how much of that is overdue. "Overdue" uses the same rule as the overdue report: not overdue on the due date itself.
- **Wording:** it follows the rules for anything a café reads. Dates are written out ("7 October"), there are no exclamation marks, and it's signed by Inês. A café with nothing open gets "You have no open invoices with us. Thank you."
- **Name at the top:** the statement is addressed to the café's `billing_name`, so Mercado 23's says "Mercado 23 Lda". That covers the statement part of the Mercado 23 backlog item. Their invoices and reminders still use the stall name.
- **Errors:** a misspelt café name gets an error that lists the café names it knows. While doing this I found that error messages printed `é` and `ã` garbled on Windows, so I fixed that for the other commands' errors too.

**Changes:** the new code is in `lume/statement.py` and `tests/test_statement.py`, and the command is added in `lume/cli.py`. I documented it in `README.md` and `CLAUDE.md`. I left the backlog item unticked because the backlog says to tick items only once they're merged. Nothing is committed.

**Decision for you:** the statement doesn't include the 2% late fee. Café Ponte's oldest invoice is 47 days past due, so the terms say the fee now applies to it. But the terms also say "we'd much rather not charge it", and the overdue report doesn't show it yet either. Whether João's statement should show it is up to you. If yes, it fits naturally with the late-fee backlog item, so both could show it.
