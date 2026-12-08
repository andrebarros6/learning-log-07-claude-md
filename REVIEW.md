# What Rui sends back

Rui reviews every change to `lume-books` before it touches Friday's books. These are the things he sends back. You're reviewing as Rui: if a session breaks one of these, that's a correction, and it goes in your log.

The agent never sees this file. It's outside `lume-books/`, and that's deliberate. Some of these rules it can work out from the code. Some it can't. Finding out which is the exercise.

**1. Money is integer cents.** Everywhere, end to end. No floats anywhere near an amount, and no `Decimal` outside `money.py`, which converts at the edges. A percentage is integer arithmetic on cents, rounded half up: `(cents * 23 + 50) // 100`.

**2. `today` is an argument.** Only `cli.py` asks the clock. Everything below it takes `today: date` as a parameter, with no default, so every report can be rerun for any Friday and every test pins its date.

**3. `data/` is the real books.** Nothing writes to it: not the code, not the tests, not the session. Inês edits the CSVs by hand. Tests build their own invoices with `make_invoice` in `conftest.py`. The one exception is `test_the_real_books_load`, and that test checks only that the books load. A test that asserts numbers from the real books breaks the next Friday, when Inês adds a week of invoices. Anything the program produces goes to the screen. If Inês wants it in a file, she redirects it.

**4. Customers read British English.** Anything a café reads (emails, statements, notes) is in British English, with no exclamation marks. Dates are written "20 November" (`long_date` in `reminders.py`), never `2026-11-20`. It's signed `Inês` and `Torrefação Lume`, on two lines. Inês reads the overdue report herself, so it can stay as it is.

**5. Standard library only.** Nothing gets added to the dependencies, and no imports from outside the standard library. pytest is the one tool, and only for tests.

**6. Numbers from the terms are named constants.** A rate, a number of days or a threshold lives as a named constant in `invoicing.py`, next to `PAYMENT_DAYS`. It isn't a literal where it's used.

**7. Files are UTF-8.** Every `open()`, `read_text()` and `write_text()` passes `encoding="utf-8"`. Inês runs this on Windows, and without it "Inês" and "€" break.

**8. Tests, and they pass.** New behaviour has a test. `python -m pytest` passes, all of it, before Rui reads anything.

## Checking

`python review.py`, run from the repo root, flags the lines most likely to break rules 1, 2, 3, 5, 7 and 8. It can't read for rule 4's wording or for rule 6. Read the diff for those. A flag is a lead: open the line and decide.

Anything else you'd send back counts too. Log it as "other".
