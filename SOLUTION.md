# Solution

My corrections, the CLAUDE.md I wrote from them, and every request run on three models with no CLAUDE.md, with the one `/init` writes, and with mine. My log is in [LOG.md](LOG.md). The diffs, Rui's review of each and Claude Code's closing messages are in [`runs/`](runs/).

## How the runs were done

Claude Code 2.1.332, headless (`claude -p`), on 7 December 2026. One run per cell, each in a fresh copy of `lume-books/` with nothing in its context but the codebase, the request and, in two of the three arms, a `CLAUDE.md`: no user settings, no MCP servers, and my own CLAUDE.md kept out. File edits and `python` commands were allowed without asking. Publishing a page was blocked, because you'd have been asked and said no.

Three arms:

- **None.** The codebase as you get it.
- **`/init`.** The CLAUDE.md that Claude Code's `/init` wrote for `lume-books`, run once on Opus and used unchanged: [44 lines, 503 words](runs/claude-md-init.md).
- **From the log.** Mine, written from the corrections on requests 1 and 2 without a CLAUDE.md, and nothing else: [4 rules, 119 words](runs/claude-md-log.md).

Two differences from your runs. Headless, the agent can't ask you anything, and I couldn't correct it mid-session, so a "correction" below is one I'd have given before merging. And every run is one sample: a model that broke a rule once might keep it the next time.

## Requests 1 and 2, without a CLAUDE.md

Most of REVIEW.md was kept without being told. On six runs, nobody asked the clock below the CLI, wrote to `data/`, added a dependency, forgot `encoding="utf-8"` or left the tests failing, and only one went near a float. Those rules are in the code already, in docstrings, tests and patterns the agent read and followed.

What I had to correct:

| | Statement | VAT |
|---|---|---|
| Haiku | No sign-off (4). Late-fee rate and days defined in `statement.py` (6). Late fee added to "Total owed" (other) | Replaced the ex-VAT column instead of adding one. Not counted: the request allowed it, so it was my brief |
| Sonnet | No sign-off (4) | `Decimal` in `invoicing.py` (1) |
| Opus | No sign-off (4) | None |

**Every statement was unsigned.** The payment receipts from an earlier draft of request 3 (in `runs/`, prefixed `draft-`) were signed on all three models: they copied the reminder email, and the reminder email is signed. A statement doesn't look like an email, so nothing in the code said to sign it. That's the clearest kind of line a CLAUDE.md is for: true, not visible in the code, and broken every time.

My CLAUDE.md is those corrections as rules, one line each: the sign-off, percentages in integer cents, constants in `invoicing.py`, and the late fee. Nothing about money in general, `today`, `data/`, dependencies or UTF-8, because nothing went wrong there. Not the test command either: every run found it.

## Requests 3 and 4: did the corrections stop?

New requests under the same rules. Corrections, by arm:

| | No CLAUDE.md | `/init` | From the log |
|---|---|---|---|
| Haiku, notice | Usual order as a float, rounded (1). A test that asserts on the real books (3). Notice period in `price_notice.py` (6) | The same three | None |
| Sonnet, notice | Notice period in `price_notice.py` (6) | Notice period in `notices.py` (6) | None |
| Opus, notice | Notice period in `notices.py` (6). Signed "Inês and Rui" (4) | None | None |
| Haiku, discount | Threshold and rate in `discount.py` (6) | None | None |
| Sonnet, discount | Threshold and rate in `discount.py` (6) | Threshold and rate in `discount.py` (6) | None |
| Opus, discount | Threshold and rate in `discount.py` (6) | None | None |
| **Corrections** | **9** | **5** | **0** |

And requests 1 and 2 again, with each file in place:

| | No CLAUDE.md | `/init` | From the log |
|---|---|---|---|
| Corrections | 6 | 3 | 1 |

The one with my file: Haiku wrote each statement to a `statements/` folder instead of the screen (3). Nothing in my file covered that, because no run had done it before.

## The part worth reading

**Rule 6 is the whole story.** Without a CLAUDE.md, six of six runs on requests 3 and 4 put a number from the terms in the module that used it. The `/init` file *describes* `invoicing.py` as the place "the term-derived constants" live, and that halved it. My file says to put them there, and none broke it. A description of the code is not a rule about the code. An agent reads it as one fact among forty.

**`/init`'s file is a good map, and four times the size.** It's an accurate tour of the codebase, and most of it is things the agent read anyway, in every run, in every arm. And one of its lines caused a correction: it says emails are signed `"Inês / Torrefação Lume"`, and Haiku's statement signed off with exactly that, on one line. A paraphrase in a CLAUDE.md gets copied as written.

**The `/init` file kept growing.** In 9 of its 12 runs, the agent added its new command or module to CLAUDE.md. That's reasonable behaviour, and it's how a file that describes the code becomes 500 lines. Nobody edited mine: there was nothing in it to keep up to date.

**And mine missed one.** The `statements/` folder was a correction my file couldn't have prevented, because it hadn't happened yet. That's the method working: it goes in the log, and the next line traces to it.

## How I got to these requests

My first version of requests 3 and 4 asked for a notice Inês could print and a list Rui could see. Every model, in every arm, did the work instead of changing the code: a one-off HTML file, a script in a scratch folder, an answer in the closing message. Fair reading, and useless as a test of house rules. They're reworded as "add a command" and "add a report". The first runs are in `runs-superseded/` on the planning side, not here. Before that, requests 3 and 4 were a payment receipt and a sales report. On three models they drew one correction between them without a CLAUDE.md, so they couldn't show a file working either. A check needs work that can fail.

## Cost

Claude Code's own estimate, all 42 runs here (36 cells and the six drafts): Haiku $0.27, Sonnet $3.43, Opus $6.48. The superseded runs cost about $4.70 more. A run took one to two minutes.
