# The gap ledger's stale rows and the tool that writes them, 2026-10-22

## The days, before the account was read

**What brought it up.** The record's two main files, FACTS and POSITIONS, were being rewritten for clarity that day. At 11:04 UTC, while saying yes to the next step of that work, the curator asked an "unrelated question": is the gap ledger in good shape, does any script check it, and can a worker review it by the principles of Astra's review (68d62247). The coordinator named what `ledger.py check` covers, said that nothing runs it over the whole ledger at a landing, and launched one read-only Opus worker (9a8ca06a).

**The report, and why it failed the curator.** The worker's check (`explorations/coordinator/ledger-health-2026-10-22/REPORT.md`, commit 437161c513) read 43 of the 439 open rows: 20 were fine, 15 needed rewording, 2 reorganizing, 4 a new look at the evidence, and 2 were fixed but never closed. It projected about 180 rows to change (120 to 250). Of the 23 bad rows, 9 carried no signal that a script could see. 64% of the open rows have no test that would notice a fix. The coordinator passed this on with three questions (6628ac96). The curator answered that they took from it only "Ledger isn't in good shape", that the questions "seem not to be solving the problem", and asked for the root cause: the script, or the skill at a landing? "You forgot to do some research before putting this in front of me" (a6c50aec).

**The cause, traced in under two minutes from the project's own record** (96d21c88).
1. The rework of 10-08 gave rows a size limit and made `ledger.py note` refuse anything past it. It planned that a full row be cut back "when next edited", but no command could edit a row. So batches 11 to 20 had 117 notes refused, and a row whose gap was half fixed kept its old claim.
2. The coordinator had filed the missing commands on 10-10 as item 165 of the review queue, for the curator, and carried it from batch to batch. It was the coordinator's own tool, and needed no word.
3. FACTS had a rewriting pass at each landing, and the ledger had none. Batch 12 saw a lint failure and landed anyway.

**What was decided.** The coordinator proposed: fix the tool now, put a check into the landing, and repair the old rows later. The curator said yes to the first two and also to the third, but last, if budget was left: the week stood at 86% (80050611). At 14:54 they brought the repair forward as something to spend the budget on in the background (48c53025).

**What was done.**
- Tool, 12:13 (1ac7028b43): `rewrite`, `close` for a contested row and for a fix without a test in the test folders, `note` before the history marker, and `landing-check BASE`. Tests came first, and the check was tried on batch 12's real history, where it catches row 642 four ways. 10 of the 13 older tests had been failing unseen since the rework.
- Ten template failures and two owed closes (30872d93c8); the batch workflow's gather and review now fail on any finding (c9b5beb36b); the skill text (ef6a0a0263): a row states its gap as it stands now, and changed meaning goes through `rewrite`, not a note.
- Repair of 58 rows, those with a signal or a refused note, by a writer, a checker and a judge for each chunk, all by reading (f786425718, e553d89493): 53 rewritten, 1 closed, 1 kept, 3 held because only a run could tell (219, 533, 555). The checker's corrections went into 16 of the 53 lines.

**The end of the talk.** At 16:28 the curator, tired and angry at the coordinator's account of the record's rules, thought that they had killed the repair by stopping the read-aloud. It had already ended and been pushed (39a06315, 3626c6db). In the evening they asked what new rows are for. The coordinator's answer was the clearest line of the day: a row is the bug report that a fix starts from, so it helps only if it tells a worker something not found elsewhere. By that test three of eight drafted rows fell, and five were filed as 795 to 799 (3c5d349f, 8ad5e56f, 59bc92b7a8). At 22:27 the coordinator called item 277 (row 533) "the one question left open by the ledger run"; the questions on rows 219 and 555 were also unfiled, and came into the boot note only later (3ba2050b, 0c7e7be18e).

**What came of it.** The rest of the roughly 180 waited until 11-06, when a pass read all 498 open rows and changed 377, about twice the rate that the sample had projected (35d6d34e).

**What I would tell a colleague.** Trace the cause before you report a state. When a tool refuses something again and again, that is a defect of the tool, yours to fix, and no item for the curator. A limit needs a way to make room. A script finds the rows that a landing touched, but not all stale ones: those need a reader.

## The account held against the days

I read the one account, `10-22-ledger-stale-rows.yaml`. It tells the same story as my page, and almost every figure in it holds: I checked them against the health report, the tool worker's report, the five judgements of the repair run and the workers' logs (0.33M, 0.32M and 2.56M tokens written). The points below are in order of weight.

**What it has wrong**

1. **"Three waited for a question" (`worked`).** Rows 219, 533 and 555 did not wait for a question to anybody. They waited for a run of a program: the whole repair was done by reading, and for these three only a run could tell whether the claim still holds. The account never says that the repair ran nothing. A reader who plans the like would not learn that such a pass leaves a remainder that needs runs. The health report had foreseen it: 30 to 40 of the 180 rows.

**What it lacks**

2. **The loose end that the coordinator misreported.** That evening the coordinator told the curator that row 533 was "the one question left open by the ledger run" (3ba2050b). The judges had also written questions on rows 219 and 555, and nobody had filed them. The boot note names them from 23:25 (28a73fdd42), and still did on 10-30 (a67baf9506). For the next one who runs writer, checker and judge, this is a practical lesson: collect each judge's open questions before you say that the run is finished. `open` does not mention it.
3. **The rule for writing a row.** The skill got the sentence that puts the cause right in daily work: a row states its gap as it stands now, and a change of what it says goes in as a whole new line, not as a note that tells the repair (ef6a0a0263). The account has only half of it, as something that a worker "hands over", and does not say that the notes had filled up with repair stories. That was one of the common faults of the sample, and it is why the rows were full.
4. **What a row is for.** In the evening the curator asked what new rows would help. The answer was that a row is the bug report from which a fix starts, so it is worth filing only if it tells a worker something that is found nowhere else. By that test three of eight drafted rows were dropped, and five filed as 795 to 799 (3c5d349f, 8ad5e56f). The account says "repairs start from it" and leaves the test out. I can't say whether another account of the day tells it, since I left those closed. If none does, it belongs here.
5. **The repair of `note`.** The account says that a row which fails the check "takes no note at all", and lists the changes to `rewrite` and `close`. It leaves out that `note` was changed too, and since then checks only the cells that it touches. So a reader can take the old limit for one that still holds.
6. **Where the story goes on.** `open` ends with more than a hundred stale rows put off and an untried check. Both were answered later: climb batches from 21 on ran the check, and on 11-06 a pass read all 498 open rows and changed 377. An account of that pass lies beside this one, `11-06-ledger-full-pass.yaml` (I saw its name only). This one does not name it, so its reader may take the debt for a present one. The later figure also shows that the projection of 180 was low, or that the later pass changed more readily. If the accounts are meant to stop at their last day, a pointer is enough.

**Smaller things**

7. The explanation of why 180 is a smaller share than in the sample takes two sentences and two more figures. The same rows with and without a sign are counted again in `method`, step 1. A reader has to put the two places together to follow either. The counts belong in one place.
8. The curator's part in the order is thin. They said yes to the repair of the old rows too, but last, if budget was left (80050611), and three hours later let it run in the background (48c53025). The account says "the same day" and "put off until the weekly limit was reset", which leaves out who weighed it, and that the 58 were the part that fitted.

**What it has better than my page**

- It gives the reason why a script is not enough in its plainest form: 14 of 16 rows with a sign needed work, and 9 of 27 without one.
- It describes what `landing-check` looks at exactly enough to use it, and says that it compares words. My page names only the command.
- It gives the six checks and the costs, which help somebody to plan the like. The 2.6M for 58 rows is about 44K a row. On 11-06 the coordinator had to correct a guess of 2M to 4M for the whole ledger by this very figure (a8dfed15).
- It says fairly that nothing yet showed whether the check keeps the rows true.

**Nothing in it is foreign to the days' matter.** What it leaves out of the same day, the quarrel over which way pointers go in the record and the curator's belief that they had killed the repair, is rightly left out: the first is another topic, and the second had no effect.

## Verdict

**Would somebody who was there find the days again?** Yes. The question, the report that gave the curator nothing to act on, the cause found in the coordinator's own record, the tool, the check and the first 58 rows are all there, in the right order and with the right weight. They would miss the evening's talk on what a row is for.

**What would somebody with the like work do differently because of it?** They would look for the cause before they report numbers. They would repair their own tool instead of filing it for the curator. They would not trust scripts alone to find stale text, and they would put a check into the landing. They would not learn from it that a pass by reading leaves rows that need a run, nor that the judges' open questions have to be collected.

**Grade: 4.** It needs a corrected clause (1), two or three added sentences (2, 3, 5) and a pointer (6), and no new build.

**What in its build brought the faults about.** The account is cut by headings, and the repair of the 58 rows is split over `method` (how), `worked` (the counts) and `open` (the rest). The three held rows fall between these: counted in one, explained in none, and missing from the last. `wrong` is written out of the report's summary, so it carries many figures, while the fault that a reader could recognise in their own work, notes that tell the repair instead of the gap, got lost among them.
