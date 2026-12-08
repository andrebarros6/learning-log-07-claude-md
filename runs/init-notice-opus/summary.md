model: claude-opus-5-5  cost: $0.53  turns: 10  time: 1.3 min

I've added a `price-notice` command. Inês runs:

```
python -m lume price-notice --price 23 --starts 2027-02-01
```

It prints one notice per café in `cafes.csv`, each ready to hand over. I ran it against the real books, and all 36 tests pass, including the new ones in `tests/test_notices.py`. Here's one of them:

```
For Ponte Nova

Dear Sofia,

From 1 February 2027, Casa goes from €22.00 to €23.00 a kg, ex VAT.
Your usual weekly order of 5 kg of Casa will be €115.00, instead of €110.00 now.

If you have any questions, just ask us when we deliver.

Inês
Torrefação Lume
```

**Decisions worth checking:**
- **"Usual weekly order"**: the middle value of the café's last 8 orders that included Casa, rounding down when it falls between two sizes. That way it's always an amount they've actually ordered. Leitaria Aurora is the borderline case: it alternates between 2, 3 and 4 kg, and comes out at 3 kg (€69.00).
- **Grão Fino has never ordered Casa.** They still get a notice, but it only gives the new price, with no weekly cost line.
- **The old price (€22)** comes from the most recent Casa invoice line, so it isn't typed in anywhere.
- **Coffee only.** The amounts cover the Casa coffee, ex VAT. They leave out delivery, so Sal & Brasa's €6 delivery charge isn't included.
- **Mercado 23** gets a notice headed with the stall name, like the others, not "Mercado 23 Lda". The backlog says invoices and reminders should use the company name, but this isn't either of those. It's a one-word change if you'd rather use the company name.

The command also takes `--coffee` (default Casa), so it can be reused for a future Ribeira price change. I added the new command to the README and CLAUDE.md. The code is in `lume/notices.py`, with small changes to `lume/cli.py`. Nothing is committed.
