model: claude-opus-5-5  cost: $0.55  turns: 22  time: 1.8 min

I added a `statement` command. It prints every unpaid invoice for one café as a ready-to-send email. All 38 tests pass, including 9 new ones, and I've checked it against the real books.

```
python -m lume statement "Café Ponte" [--today YYYY-MM-DD]
```

For João today (7 December) it lists 4 open invoices totalling **€784.00**. The oldest is LUM-2026-0150 from 7 October, and all four are past their due date. The email has the same format as the reminders: dates written out like "21 October", signed "Inês / Torrefação Lume", no exclamation marks, and it says "Please pay by bank transfer" rather than "kindly remit".

**How it works:**
- **What it lists:** every unpaid invoice for the café, oldest first. Ones past their due date are marked "overdue", followed by a total and a line saying how much is overdue.
- **Who it's addressed to:** the billing name, so Mercado 23's statement goes to "Mercado 23 Lda". Reminders still use the stall name; that's a separate backlog item.
- **Typing the name:** case and accents don't matter, so `cafe ponte` works. A name it doesn't recognise gets an error listing all the cafés. While doing this I found that error messages showed accented names as garbage characters on the Windows console, and fixed that.
- **No open invoices:** it says there's nothing open and thanks them.

**Your call: the 2% late fee isn't on the statement.** Under the October terms, two of João's invoices (LUM-2026-0150 and LUM-2026-0161) are more than 30 days past due, so the fee applies to them. I left it off because the terms say you'd rather not charge it, and nothing in the books records a fee being charged. If you want it shown, it's a small change, and it should probably go in together with the late-fee backlog item for the overdue report.

**Changes:**
- New code in `lume/statement.py` and new tests in `tests/test_statement.py`.
- `lume/cli.py` has the new command.
- I added the command to the README and CLAUDE.md.
- I left the backlog item unticked, because the backlog says to tick items only when they're merged.

Nothing is committed yet.
