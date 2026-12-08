# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`lume-books`: the invoices, payment reminders and overdue report for Torrefação Lume, a small coffee roaster selling wholesale. Python 3.10+, standard library only (pytest is the one test dependency). Two users: Inês runs it on Fridays; Rui maintains it.

**`docs/wholesale-terms.md` is the spec.** If the code and the terms disagree, the terms are right. Business rules in code (payment days, delivery charge, reminder timing, late fee) must trace back to that document.

## Commands

```bash
python -m lume overdue [--today YYYY-MM-DD] [--data DIR]     # overdue report
python -m lume reminders [--today YYYY-MM-DD] [--data DIR]   # reminder emails due that day

pip install pytest
python -m pytest                                     # all tests
python -m pytest tests/test_money.py::test_fmt       # a single test
```

There is no linter or build step configured.

## Architecture

Data flows one way: `store` loads CSVs → `invoicing` derives dates/charges → `reminders` / `report` render text → `cli` prints it.

- `lume/store.py` reads `data/invoices.csv` and `data/cafes.csv` into frozen dataclasses (`Invoice`, `Line`, `Cafe`). Invoice line items are packed into one CSV column as `"Casa 6 kg @ 22; Ribeira 2 kg @ 26"` and parsed by `parse_lines`. Every invoice goes through `check()` on load: the stored total must equal sum of lines + delivery, or loading fails (this catches hand-edited CSVs — and is why credit notes currently can't be entered).
- `lume/invoicing.py` holds the term-derived constants and rules (due = issued + 14 days; overdue only *after* the due date; free delivery in Porto only when subtotal is strictly over €30).
- `lume/reminders.py`: exactly one reminder, sent on the day after the due date and never again.
- `lume/report.py`: overdue invoices sorted by due date then number, as a fixed-width table. Tests assert exact column layout, so width changes will break them.

## Conventions that matter

- **Money is integer cents everywhere.** Convert only at the edges: `money.to_cents` when reading the CSV (rejects >2 decimal places), `money.fmt` when writing output (`€1,187.00`, `-€5.00`).
- **The CSVs in `data/` are the real books: read them, never write them.** `tests/test_store.py::test_the_real_books_load` loads the actual data, so data-shape changes must keep it passing.
- Customer-facing text (reminder emails) uses long dates like "18 November", never ISO; the report (internal) uses ISO dates. Emails are signed "Inês / Torrefação Lume" and avoid exclamation marks (tested).
- The CLI reconfigures stdout to UTF-8 so € and accented names print on a Windows console.
- `cafes` dict is keyed by café name, and `Invoice.cafe` is that key. `Cafe.billing_name` exists but nothing uses it yet.
- Tests import the helper directly with `from conftest import make_invoice` (pytest `pythonpath` includes `tests/`); `make_invoice` builds a one-line invoice whose total already passes `check()`.

## Backlog

`BACKLOG.md` lists pending work (Rui adds to the bottom, ticks when merged). Notable gaps against the terms: the 2% late fee (unpaid 30 days after due date) isn't on the overdue report yet, and reminder wording still says "kindly remit payment".
