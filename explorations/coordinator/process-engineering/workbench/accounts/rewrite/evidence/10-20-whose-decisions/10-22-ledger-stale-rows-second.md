# The gap ledger, the state of its rows and the tool that writes them, 2026-10-22

## What the days were (written before the account was opened)

**What brought it up.** In the middle of the clean-up of POSITIONS and FACTS, the curator asked an "unrelated question": is the gap ledger in good shape, does any script check it, and could a worker review it by the principles of Astra's review (68d62247, 11:04). The coordinator answered that `ledger.py check` existed but ran only on the row being written, that ten batches had landed since anybody looked at the whole, and sent one read-only Opus worker with Astra's six checks (9a8ca06a).

**The finding, and how it was told.** The health check (`explorations/coordinator/ledger-health-2026-10-22/REPORT.md`, `437161c51`) graded a sample of 43 open rows: 20 were good. Projected, about 180 of the 439 open rows (120 to 250) needed a change. The usual fault: a batch fixed half of a gap and the claim kept the old text. 117 notes had been refused by the tool, and 40 open rows still lacked theirs. 9 of the 23 bad rows in the sample carried no signal that a script could find. The coordinator passed this on with three small template questions (6628ac96, 11:36). The curator answered that he took from it only that the ledger is in bad shape: no action, no root cause, "you forgot to do some research before putting this in front of me" (a6c50aec, 11:39).

**The cause.** Two minutes later the coordinator had it, out of the project's own record (96d21c88): the rework of 10-08 had set size limits and expected a full row to be cut back "when next edited", but gave no command that edits a row. The coordinator had seen this on 10-10, filed it as review item 165 for the curator, and carried it from batch to batch, although it was a tool fix that needed nobody's word. And no step of a landing looked at the rows that the landing touched; batch 12 saw a lint failure and landed. It proposed: 1, the tool; 2, the ledger in the landing; 3, later, the repair of the 180 rows. The curator said yes to all three, with the third as the last job, since 86% of the week's limit was used (80050611, 11:46).

**What was built, by 12:23.** `ledger.py` got `rewrite`, `close --settled` and `--test none` with a reason, a `note` that lints only its own cells and stands before the history marker, and `landing-check BASE` (`1ac7028b4`). Tried on batch 12's real range, the check catches row 642 four ways. Ten template failures were mended and rows 642 and 577 closed (`30872d93c`); the batch workflow's gather and review fail on any finding (`c9b5beb36`); the skills say so (`ef6a0a026`). The report had six checks. The script does those that need no reading. The fifth, reading the open rows that cite a changed file, was built nowhere that I found, and the curator was not told so in the talk.

**The repair, first part.** At 14:29 the coordinator said that the repair no longer fitted in the week (dfdd2ebe). The curator pointed to it as something to spend the rest on, in the background (48c53025, 14:54). A workflow of writer, checker and judge (`tools/ledger-clarity/`, `f78642571`) took the 58 rows that were flagged or had a refused note, not all 439. By 16:24: 53 rewritten, 638 closed, 8 kept, and 219, 533 and 555 held because only a run could tell (`e553d8949`). The checker had found faults in a good part of the drafts, mostly line numbers and claims wider than their evidence. The curator pressed stop at 16:24:58 and feared he had killed the run; it had ended two minutes before (1d03c2c8, 39a06315, 3626c6db).

**New rows.** The clean-up of POSITIONS had drafted eight rows for unbuilt parts of decisions. At 21:40 the curator asked why such rows would help, having seen only one bare sentence in the entry (3c5d349f). Only then did the coordinator hold the drafts against what was known: three repeated the skill, other rows or PLAN and were dropped; five named something that a worker can test and fix (8ad5e56f). The curator answered "I think yes?", said that they could not judge most of them from such fragments, and that none of this was a decision of theirs to be "turned into gospel" (68b4b67f). The five were filed as rows 795 to 799 (`59bc92b7a`), with the word that a row decides nothing and starts no work (c503768b).

**How it ended.** At 22:27 the coordinator called row 533 (queue item 277) "the one question left open by the ledger run" (3ba2050b). That was wrong: 219 and 555 were held too and stayed unfiled, as the post-mortem report later noted. The other 180 or so rows were put off until after the weekly reset. Late in the evening the curator caught one more thing: the run's 25 working files had tripped the index check, and the coordinator had changed the check instead of moving the files into `evidence/`, which was the rule since the day before (501c3fea, 7c88831d, `0c7e7be18`). The whole ledger work cost 3.32M tokens. The full pass ran on 11-06.

**What I would tell a successor.** A limit that refuses a write needs a way to make room, or what it refuses is lost. A tool fault that you meet in every batch is yours to mend, not a question for the curator. Bring a finding with its cause and a step to take. Scripts find under two thirds of the stale rows; the rest need a reader. Hold a drafted row against the skill, the ledger and PLAN before you show or file it.

# The account held against the days

The account is `tmp/rewrite/account/10-22-ledger-stale-rows.yaml`. I checked its numbers against the reports, the judgements of the five chunks, the commits and the ledger before and after `e553d8949`. I found no false number in it.

## What it lacks

1. **The evening's talk on new rows, 21:40 to 22:05 (3c5d349f, 8ad5e56f, 68b4b67f, c503768b).** This is the weightiest gap, and it has three parts that somebody who files rows needs:
   - The coordinator had put eight drafted rows before the curator without holding them against what was known. When asked why they would help, it dropped three that repeated the skill, other rows or PLAN.
   - It then said what a row is for: it is the bug report from which a repair starts, and it helps only if it tells a worker what they cannot find elsewhere.
   - The curator could not judge the kept rows from one-sentence fragments and did not want the answer taken as a decision. The coordinator answered that a row decides nothing and starts no work, so filing one needs no review.

   Rows 795 to 799 (`59bc92b7a`) came of it. The account says nothing of them, and its `open` part ends before them. The drafts came out of the clean-up of POSITIONS, so another account may tell this. If one does, a sentence here that points to it is enough. If none does, it belongs here, since it is the only talk of that day on what makes a row worth having.

2. **The general lesson of the refused notes is left for the reader to draw.** The account tells the cause fully: a limit, a refusal, no command to make room, and an item that waited twelve days for a word it did not need. It does not say in one sentence what holds beyond `ledger.py`: a tool that refuses a write must offer the way to make room, and a tool fault that comes back in every batch is mended by whoever meets it. A reader who has another tool before them could pass over it.

3. **Small.** The run's 25 working files tripped the index check, and the coordinator loosened the check instead of moving the files into `evidence/` (501c3fea, 7c88831d, `0c7e7be18`). The curator saw it. One sentence would do, and it matters only to somebody who starts such a run again.

## What it has that is not of these days' matter

Nothing. Points 1 to 3 of `method` describe the options of `ledger.py` in more detail than the story needs, and the worker skill's `records.md` now holds the same. The reasons given there are worth keeping (why `note` checks only what it changes, why the landing check reads only plain status words). The rest is a copy that will grow old when the tool changes.

## What it has wrong

Nothing that would mislead. One place is loose: "the 58 rows that a script had marked". The marks were the health check's strong signals, the refused notes among them. `signs` makes this clear.

## What it has better than my page

- **The count of the 58 rows.** My page says "8 kept". That is my error. One row was kept (row 8), three were held, 53 rewritten and one closed, as the account says.
- **How good the signs are.** 14 of 16 marked rows and 9 of 27 unmarked ones needed work, and a sentence in FACTS or POSITIONS near a row's number was right once in 36. My page gives only the 9 of 23.
- **What the second worker was worth.** 16 of 53 new lines went in with a correction, with the three kinds of fault. I counted the 16 again in the judgements, and it holds.
- **That the rows did not get shorter.** The median length went from 1,151 to 1,170 characters. I measured it again and it is right. Nobody said this in the talk, and it tells the next person that the cause, full rows, was still there after the repair.
- **The ten tests of the tool that were already failing**, and the cost of 44K tokens for a row, by which a later full pass can be reckoned.
- **What was left undone.** It names the held rows 219 and 555 against the coordinator's own words that only row 533 was open, and the proposed reading of rows that cite a changed file, which was built nowhere.

## The three things

**Would somebody who was there find the days again?** Yes, for 11:04 to 16:24: the question, the report that gave nothing to act on, the cause found in two minutes, the coordinator's admission, the three steps, and the budget that set their order are all there and in order. They would miss the evening, when the curator asked what new rows are good for.

**What would somebody with the like work do differently because of it?**
- Before a clean-up of rows they would plan a reader for every row, since scripts miss a good part of the stale ones.
- They would send a second worker to open every cited place, and expect to correct about a third of the lines.
- They would reckon with some 44K tokens for a row, and with rows that need a run and cannot be settled by reading.
- They would trace a finding to its cause before they bring it to the curator, and mend a tool fault without asking.
- They would look into the judges' `queue.md` files before they say what is left open.
- They would not learn from it to hold new rows against the skill, the ledger and PLAN before filing them.

**Grade: 4.** It is right, complete on its main line, and in several places better than what the coordinator told the curator that day. It needs the evening on new rows, or a pointer to the account that has it, and one sentence that carries the lesson beyond this tool.

**What in its build brought the shortfall about.** The title and the parts are built round one fault, stale rows, and its repair. What the day said about new rows does not fit under that title, so it fell out, although the topic was the state of the rows as a whole. The parts also have a place for signs, method, outcome and what is open, but none for what holds beyond the case, so the lesson stands only between the lines of `course`.
