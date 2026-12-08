model: claude-haiku-5-5  cost: $0.02  turns: 20  time: 1.3 min

The statement is built. Running `python -m lume statements` writes one one-page text file per café, and each lists only that café's unpaid invoices, oldest due first, with the total owed.

I checked the real books as of 7 December 2026. Café Ponte's four open invoices total €784.00, and Mercado 23's two total €198.00, both matching a hand sum of the CSV. Sal & Brasa has nothing open, so its statement says so.

What the statement contains:
- **Bill to:** the café's `billing_name`, so Mercado 23 shows as "Mercado 23 Lda".
- **Per invoice:** number, issue date, due date, status (due in N days / due today / overdue N days) and amount.
- **Total owed:** the sum of the open invoices, with the count.
- **Signature:** `Inês` and `Torrefação Lume` on two lines, as CLAUDE.md requires for anything a café reads.

Choices I made that you may want to change:
- **No late fee** appears anywhere, per CLAUDE.md. Inês still decides that case by case.
- **Every café gets a file**, including ones with nothing open, so the set of files is always the same.
- **"All amounts ex VAT"** is printed on each statement. The terms say prices are ex VAT, but I didn't see that stated on the invoices themselves, so check that line.
- **No bank details** are printed, because the data has none. The line just says "Please pay by bank transfer." Add the account details if you want João to have them on the page.
- **Credit notes** aren't handled. Damaged-bag credits are still a manual CSV edit, so a statement for a café with a credit would not show it.

Changes, all uncommitted:
- `lume/statement.py` (new): the statement builder and file writer.
- `lume/cli.py`: adds the `statements` command, with `--out` defaulting to `statements/`.
- `tests/test_statement.py` (new): 7 tests for the open-only filter, no late fee, status wording, billing name, signature and file output. All 35 tests pass.
- `README.md`: documents the command.
- `.gitignore`: ignores `statements/`.

I didn't tick the backlog item, since it says to tick once merged. Say if you want me to commit this to `start`.

Sample output for Café Ponte is in `<a temporary folder>/statements/`.
