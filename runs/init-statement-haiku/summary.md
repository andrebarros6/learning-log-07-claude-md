model: claude-haiku-5-5  cost: $0.03  turns: 26  time: 2.1 min

The per-café statement is done. Run `python -m lume statement` to print one page per café, or add `--cafe "Café Ponte"` for one. All 40 tests pass: the 28 existing ones and 12 new ones.

Here is Café Ponte's statement on the real books as of 7 December 2026:

```
Invoice        Issued       Due          Status                 Amount  Late fee
LUM-2026-0150  7 October    21 October   47 days overdue       €184.00     €3.68
LUM-2026-0161  14 October   28 October   40 days overdue       €206.00     €4.12
LUM-2026-0194  4 November   18 November  19 days overdue       €210.00         -
LUM-2026-0213  18 November  2 December   5 days overdue        €184.00         -
Invoices (4)                                                             €784.00
Late fees                                                                  €7.80
Total owed                                                               €791.80
```

Choices I made that you may want to change:

- **Late fee included.** The terms say 2% on invoices still unpaid 30 days after their due date, so the statement adds it per invoice. On the day an invoice reaches 30 days overdue, the fee applies.
- **Outstanding invoices only.** Paid invoices are left off. Invoices not yet due are included, marked "due in N days".
- **Addressed to billing name.** The header uses `billing_name`, so Mercado 23 shows "Mercado 23 Lda". That covers the Mercado 23 backlog item, so Rui may want to tick it.
- **English, as the reminders are.** The statement follows the reminder emails' English and long-date style. If João reads Portuguese, say so and I'll translate it.
- **Plain text on stdout.** It matches the other commands. I didn't add a PDF or a file output.

Changed files: `lume/statement.py` (new), `lume/invoicing.py` (late-fee rule), `lume/cli.py` (the `statement` command and `--cafe`), `tests/test_statement.py` (new), plus a line each in `CLAUDE.md` and `README.md`. The CSVs are untouched. Nothing is committed yet, and I didn't tick the backlog item since that's Rui's call.
