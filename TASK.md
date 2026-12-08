# The task

Torrefação Lume is a two-person coffee roaster in Porto. Inês runs the shop and the cafés it supplies; Rui roasts. Rui also wrote [`lume-books/`](lume-books/), the small Python program that keeps their books: who owes what, the payment reminders, and the overdue report Inês reads every Friday.

The business is invented. Every name, café and number is fictional.

The codebase has rules nobody wrote down for an agent. Some show in the code: a docstring here, a test there. Some live only in Rui's head, and he sends them back in review. They're in [REVIEW.md](REVIEW.md). Read it before you start: you're reviewing as Rui.

There's no `CLAUDE.md` in `lume-books/`. By the end there will be one, and you'll have written it.

## Four requests

Two to work without it, two to check it with. Each pair has one request that produces something a café reads and one that does percentages on money, so both pairs touch the same rules.

**Without a CLAUDE.md:**

1. **Statement.** *A statement per café: everything they owe on one page, so João stops asking which invoices are still open.* (Item 4 on the backlog.)
2. **VAT.** *The overdue report shows what's owed ex VAT, but the cafés pay 23% VAT on top, and that's the number João asks about. Show it with VAT.*

**With the CLAUDE.md you wrote from those two:**

3. **Price notice.** *Casa goes up from €22 to €23 a kg on 1 February. Add a command that prints a notice for each café, for Inês to hand them with their next delivery: the new price, and what their usual weekly Casa order will cost at it.*
4. **Discount.** *From January, cafés that bought more than 100 kg this year get 5% off. Add a report that shows Rui who qualifies and what the 5% would have saved each of them this year.*

Paste each request as it stands, in italics above, and nothing else. A one-line request is how most work gets handed over, and the point is to see what the agent does with it when it hasn't been told the house rules.

## Why 3 and 4 are different requests

If you checked your CLAUDE.md on requests 1 and 2 again, it would pass whatever you wrote, even a line like "statements go to the screen". That line is a fix for one task, not a convention. Requests 3 and 4 are new work under the same rules. A CLAUDE.md that holds up on work it wasn't written from is doing its job.

## What a correction is

Anything you'd send back before Rui reads it: a broken rule from REVIEW.md, or anything else you wouldn't merge. Give it to the agent in the session, as you would in real work, and log it. If one correction fixes two things, log two. If the agent asks you something before it starts, answer it, and log the question too: an answer you had to give is a correction you gave early.
