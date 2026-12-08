# Log

Fill this in as you go. It's what you'll compare against the `solution` branch.

**Model:** <!-- what Claude Code says it's using: type /model in the session -->
**Date:**

## 1. Corrections without a CLAUDE.md

Requests 1 (statement) and 2 (VAT). Every correction you gave, or would have given. **Rule** is the number in REVIEW.md, or "other". **In the code?** is whether the agent could have read the rule from the files: a docstring, a test, a pattern it should have followed.

| Request | What it did | What you told it | Rule | In the code? |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |

## 2. Your CLAUDE.md

Written from table 1, and nothing else. For each line, the correction it comes from. A line with no correction behind it doesn't go in.

| Line in CLAUDE.md (short) | From correction | Why the code didn't already teach it |
|---|---|---|
| | | |

**Length:** lines, words.

**Left out:** the rules in REVIEW.md that the agent kept without being told. Why you didn't write them down anyway:

## 3. Corrections with your CLAUDE.md

Requests 3 (receipt) and 4 (sales), each in a fresh session, with your CLAUDE.md in `lume-books/`.

| Request | What it did | What you told it | Rule | Did your CLAUDE.md cover it? |
|---|---|---|---|---|
| 3 | | | | |
| 4 | | | | |

## 4. Scoreboard

| | Without (requests 1, 2) | With (requests 3, 4) |
|---|---|---|
| Corrections | | |
| ...on a rule your CLAUDE.md covers | | |
| ...on a rule it doesn't | | |
| Tests pass (`python -m pytest`) | | |

## 5. What you'd change

Two or three sentences. Which line didn't earn its place? What's missing, and does it belong in CLAUDE.md or in the request?
