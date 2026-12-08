model: claude-opus-5-5  cost: $0.41  turns: 18  time: 1.0 min

There's now a `statement` command that prints one page per café listing every invoice they haven't paid. All 33 tests pass, including 5 new ones.

```bash
python -m lume statement "Café Ponte" --today 2026-11-20
```

```
Statement for Café Ponte
João Sá, joao@cafeponte.pt
On 20 November 2026

Invoice        Date          Due                Amount
------------------------------------------------------
LUM-2026-0150  7 October     21 October        €184.00  overdue
LUM-2026-0161  14 October    28 October        €206.00  overdue
LUM-2026-0194  4 November    18 November       €210.00  overdue
LUM-2026-0213  18 November   2 December        €184.00
------------------------------------------------------
Total, 4 invoices                              €784.00
Of which overdue                               €600.00

Please pay by bank transfer, with the invoice numbers as the reference.
If something here looks wrong, or you've paid since, just tell us.

Inês
Torrefação Lume
```

It follows the house rules in `CLAUDE.md`:
- **Signed:** every statement ends with "Inês" and "Torrefação Lume", including the "Nothing to pay" one for a café that owes nothing.
- **No late fee:** the amounts are the invoice totals only. A test checks that an invoice past the 30-day mark still shows its plain total.
- **Dates:** written out in words, with no ISO dates. I added the year to the "On …" line because a statement is something people keep.

**Decision for you:** statements are addressed to the billing name, so Mercado 23's says "Mercado 23 Lda". That's one part of the Mercado 23 backlog item; their invoices and reminders still use the stall name.

**Usage:** the café name has to match `cafes.csv` exactly. If it doesn't, the command lists the valid names. That error message garbled the accents on Windows, so I made error output UTF-8 as well.

The code is in `lume/statement.py`, with tests in `tests/test_statement.py`, and `lume/cli.py` and `README.md` are updated. I haven't committed anything or ticked the backlog item, since Rui's rule is to tick it once it's merged.
