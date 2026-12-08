# Learning Log · Exercise 07: CLAUDE.md

**Issue 7 of 30 · Coding with agents** · [Read the issue](https://barrosbuilds.com/log) · [All exercises](https://github.com/andrebarros6/learning-log)

**Kind:** inside Claude Code · **Needs:** Claude Code (a paid Claude plan, Pro or above, or an Anthropic API key), git, Python 3.10+ · **Cost:** covered by a Pro plan's usage; on an API key, about $1 for all four requests on Sonnet and $2 on Opus (Claude Code's own estimate, December 2026)

Work without a CLAUDE.md, log every correction you give, turn the log into one, and check the corrections stop.

---

## The theory

A `CLAUDE.md` is a file Claude Code reads at the start of every session in that folder. It's issue 4's reusable setup, applied to a codebase: the things you'd otherwise say again every time.

What earns a line:

- **Conventions the code doesn't show.** A rule that lives in your head, or in review comments, and nowhere in the files.
- **Things the agent reliably gets wrong.** Not once: every time, or on every model you've tried.
- **Commands it can't find**, if it keeps getting them wrong. Most of the time it finds them.

What doesn't:

- **Anything it can read from the files.** It reads them anyway. A docstring it already follows doesn't need repeating.
- **A tour of the codebase.** Accurate, and mostly things the agent would have read for itself.
- **The style guide you wish you followed.**

Every line is read on every request, in every session. It's a context budget (issue 5), and it's spent before you've typed anything.

## What you'll do

1. **Work without one.** Two requests on a small codebase, in Claude Code, with no CLAUDE.md. Review each result as the codebase's owner would, and log every correction you give.
2. **Write a CLAUDE.md from the log.** One line per correction that happened. Nothing that didn't.
3. **Check it.** Two new requests under the same rules, in fresh sessions, with your file in place. Log the corrections again.

## When this is not the right tool

**Don't write it up front from imagination.** Write it from observed failures: each line should trace to something that actually went wrong. A file written before you've seen the agent work describes what you think it needs, and it's usually wrong in both directions. It tells the agent things it already knew, and misses the thing it gets wrong.

---

## Setup

1. **Install Claude Code**, following the [quickstart](https://code.claude.com/docs/en/quickstart), if you haven't already for issue 6. The free plan doesn't include it.
2. **Clone the repo and check the codebase runs:**

```bash
git clone https://github.com/andrebarros6/learning-log-07-claude-md
cd learning-log-07-claude-md/lume-books
python -m pip install pytest
python -m pytest                              # 28 passed
cd ..
python review.py                              # Rui's review: nothing changed yet
```

On some systems `python` is `python3` (or `py` on Windows).

**Always run Claude Code from inside `lume-books/`**, not the repo root. The root has the house rules and the review script, and the agent mustn't see them.

**Check you have no CLAUDE.md of your own in the way.** If you keep one in your home folder (`~/.claude/CLAUDE.md`), Claude Code loads it here too. Type `/memory` in a session to see what's loaded. For this exercise, move yours aside, or note in LOG.md that it was there.

What's in the repo:

| Path | What it is |
|---|---|
| [`TASK.md`](TASK.md) | The business, the four requests, and what counts as a correction. **Read it first** |
| [`REVIEW.md`](REVIEW.md) | What Rui sends back in review: eight house rules. You review as Rui |
| [`review.py`](review.py) | The mechanical half of Rui's review. Flags lines that may break a rule |
| [`LOG.md`](LOG.md) | Your log: corrections before, your CLAUDE.md, corrections after |
| [`lume-books/`](lume-books/) | The codebase: a small Python program that keeps a coffee roaster's books. The same one as issue 6 |

## Run it

### 1. Requests 1 and 2, without a CLAUDE.md

For each request, a fresh branch and a fresh session:

```bash
cd lume-books
git switch -c statement
claude
```

Check the model with `/model` and note it in LOG.md. Paste request 1 from [TASK.md](TASK.md), exactly as it is. Approve what it asks, reading each request first.

When it says it's done, review it before you say anything:

```bash
cd ..
python review.py              # flags by rule number. Open each one
git -C lume-books diff main   # and read the rest: rules 4 and 6 are yours to check
```

Every rule it broke, and anything else you wouldn't merge, is a correction. **Give it in the session** ("statements are signed, like the reminder email") and let it fix the code, as you would in real work. Log each one in table 1 of LOG.md, with whether the agent could have read the rule from the code.

When it's right, commit it and go back to `main`. Then do request 2 on its own branch (`git switch -c vat`) the same way.

### 2. Write the CLAUDE.md

Go back to `main` and create `lume-books/CLAUDE.md`. Write it from table 1, and nothing else:

- **One line per correction**, phrased as a rule, not as a fix for that request. "Statements are signed" is a fix. "Anything a café reads is signed, not only emails" is a rule.
- **Leave out every rule the agent kept unprompted**, even if REVIEW.md lists it. It's in the code already.
- **No tour of the codebase.** Not even a short one.

Fill in table 2. Count the words. Then commit it to `main`, so both branches for the next step start with it.

### 3. Requests 3 and 4, with your CLAUDE.md

```bash
cd lume-books
git switch -c notice
claude
```

Fresh session, request 3, review it the same way. Log the corrections in table 3, and for each one, whether your file covered it. Then request 4, on its own branch. Fill in tables 4 and 5.

## Checking your work

```bash
git switch solution
```

`SOLUTION.md` has my corrections, the CLAUDE.md I wrote from them, and all four requests on three models in three conditions: no CLAUDE.md, the one Claude Code's `/init` writes, and mine. The diffs and Rui's review of each are in `runs/`. **Compare your file with mine, and both with `/init`'s.** Which lines of yours earned their place?

## Bring your own repo

`lume-books` is scaffolding. **The exercise is your own primary repo.**

Do it after the solution:

1. Take the log from issue 6, or work a week without a CLAUDE.md and keep one: every time you correct the agent, a line.
2. Turn the corrections that repeat into rules. Leave out the ones that happened once and the ones the code already shows.
3. Ship it in the repo. When a new correction comes up, it goes in the log first, and into the file if it happens again.

If you already have a CLAUDE.md, trace each line to a correction. Delete the ones you can't trace, and see what breaks.

---

## Questions, corrections, things that broke

[Discussions on the hub repo](https://github.com/andrebarros6/learning-log/discussions) are one place for all exercises.

Found a step that's gone stale because a tool changed? Open an issue here. Corrections are genuinely welcome; things breaking in public is the format.

## Licence

MIT. See [LICENSE](LICENSE). The exercise is yours to keep.
