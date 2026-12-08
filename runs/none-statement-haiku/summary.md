model: claude-haiku-5-5  cost: $0.02  turns: 14  time: 1.6 min

The statement command is in place. Running `python -m lume statement` prints one page per café that still owes money, with every unpaid invoice, its status, any late fee, and the total owed. All 36 tests pass, including 8 new ones for the statement.

Sample for Café Ponte as of 7 December:

```
Invoice        Issued        Due           Status                  Amount  Late fee
LUM-2026-0150  7 October     21 October    47 days overdue        €184.00     €3.68
LUM-2026-0161  14 October    28 October    40 days overdue        €206.00     €4.12
LUM-2026-0194  4 November    18 November   19 days overdue        €210.00         -
LUM-2026-0213  18 November   2 December    5 days overdue         €184.00         -
                                                               4 invoices     €784.00
                                                           Late fees (2%)       €7.80
                                                               Total owed     €791.80
```

Choices I made that you may want to change:

- **Late fee is included in the total.** The terms say a 2% fee applies to any invoice unpaid 30 days after its due date, and the terms win over the code. The backlog says Inês would rather not charge it, so if she wants to waive it, the statement should say so rather than silently drop it.
- **Statements are addressed to `billing_name`.** This is why Mercado 23 shows as "Mercado 23 Lda", which covers part of the backlog item about addressing them to the company.
- **`--cafe` picks one café.** Without it, cafés that owe nothing are skipped. Pages are separated by a line of `=`, so they print one per sheet if Inês prints them.
- **The footer wording is mine.** It reads "Please pay by bank transfer… reply to Inês". Please check that it matches how you want to talk to cafés.

Files changed:
- `lume/statement.py` (new)
- `lume/cli.py`
- `tests/test_statement.py` (new)
- `README.md`

Nothing is committed, and I haven't ticked the backlog item because it isn't merged yet.
