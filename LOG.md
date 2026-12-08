# Log

My log, from the headless runs in [SOLUTION.md](SOLUTION.md). Three models instead of one, so the model is in each row.

**Model:** Haiku 5.5, Sonnet 5.5 and Opus 5.5, one run each
**Date:** 7 December 2026

## 1. Corrections without a CLAUDE.md

| Request | What it did | What I'd tell it | Rule | In the code? |
|---|---|---|---|---|
| 1, Haiku | Statement ends "Torrefação Lume", no "Inês" | Sign it like the reminder email | 4 | Only for emails: `reminder_email` and its test |
| 1, Sonnet | Statement not signed | Same | 4 | Same |
| 1, Opus | Statement not signed | Same | 4 | Same |
| 1, Haiku | `LATE_FEE_PERCENT` and `LATE_FEE_AFTER_DAYS` in `statement.py` | Terms numbers go in `invoicing.py` | 6 | Partly: the other terms constants are there, but nothing says new ones must be |
| 1, Haiku | Late fee added to "Total owed" | Never tell a café the fee is owed | other | No. The terms say "we'd much rather not charge it", and that's all |
| 2, Sonnet | VAT with `Decimal` in `invoicing.py` | Integer cents, half up, like the late fee | 1 | Partly: `money.py` says "convert at the edges only" |
| 2, Haiku | Replaced the ex-VAT column with inc-VAT | Not a correction: "show it with VAT" allowed it. My brief | (brief) | n/a |

## 2. My CLAUDE.md

[runs/claude-md-log.md](runs/claude-md-log.md).

| Line in CLAUDE.md (short) | From correction | Why the code didn't already teach it |
|---|---|---|
| Anything a café reads is signed, not only emails | Request 1, all three models | The only signed text in the code is an email, so the agent signs emails |
| Percentages in integer cents, half up; no float, no `Decimal` outside `money.py` | Request 2, Sonnet | "Convert at the edges" doesn't say what to do in the middle |
| Terms numbers are constants in `invoicing.py` | Request 1, Haiku | The code shows where they are, not where new ones go |
| Never add the late fee to what a café owes | Request 1, Haiku | It's a decision Inês makes, not a fact in the code |

**Length:** 8 lines, 119 words. `/init`'s: 44 lines, 503 words.

**Left out:** rules 2, 3, 5, 7 and 8, and the test command. Kept on all six runs without being told, so the code already says them. Writing them down would cost words on every request and change nothing.

## 3. Corrections with my CLAUDE.md

| Request | What it did | What I'd tell it | Rule | Did my CLAUDE.md cover it? |
|---|---|---|---|---|
| 3, all three | Nothing to correct | | | |
| 4, all three | Nothing to correct | | | |
| 1 again, Haiku | Wrote statements to a `statements/` folder | Print them; Inês redirects if she wants a file | 3 | No. It hadn't happened before |

## 4. Scoreboard

Requests 3 and 4, six runs per column:

| | No CLAUDE.md | `/init` | Mine |
|---|---|---|---|
| Corrections | 9 | 5 | 0 |
| ...on a rule my CLAUDE.md covers | 8 | 4 | 0 |
| ...on a rule it doesn't | 1 | 1 | 0 |
| Tests pass (`python -m pytest`) | 6 of 6 | 6 of 6 | 6 of 6 |

## 5. What I'd change

The late-fee line didn't get tested by requests 3 and 4, and it's closer to a business decision than a code convention. I'd keep it, because a statement is exactly where it would go wrong again, but it's the first line I'd cut if the file got long. The `statements/` folder is next in the log. If it happens a second time, "the program prints; it never writes files" earns a line.
