<!-- The plan of a study: how many gaps of the ledger are ours, and why the ledger still gains more rows than it loses. One question for each row: is the bug in the team's original code? Everything else is ours. With what scripts alone found on 28 December 2026 (the flow has levelled off; 1,014 tests of rows run on the team's code; about one in ten of the open rows of the edited files closed by a batch), the measure, the workflow (tools/ledger-origins.js), the readings fixed before the run, and the cost. First comes a pilot of 40 rows, judged by Sonnet and by Opus; the whole run waits for the curator's go. -->

# Where the ledger's gaps come from: a plan

The curator asked on 28 December 2026: what fraction of the gaps did the revival cause, and which were in the original tree? Is the ledger growing because the new code is poor, because our checks are, or for another reason? Later that day he added: can scripts gather the evidence that is already paid for?

**What a gap and a row are:** `fortress-repo`, `references/records.md`, "The gap ledger". `evidence/how-the-ledger-came-about.md` has his own words on both.

## 1. What scripts found today

They took no judge, so they are a first signal. All of them count rows, and one gap can have several.

**Are we still opening more than we close? Hardly, since climb batch 43** (`evidence/flow.txt`; without rows that record what works, or a limit of the design)
- The last five landings opened 188 rows and fixed 179. The open ones went from 609 to 618.
- The growth lies before that. From climb batch 11's landing on 9 October to climb batch 46's on 26 December, 1,133 rows were opened and 821 fixed, and the open ones went from 306 to 618.
- More than half of that growth (173 of 312) came in three stretches, before the landings of climb batches 38, 42 and 42d. Reviews and probes ran in all three. In the first, 48 rows were made by splitting rows that held two defects.
- A rung brings 3 to 6 new rows: 3.7 in October's first batches, 4.6 in the last six. So new rows come at about the pace of the work.
- Of the 1,133, the rungs' workers found 449, their skeptics 273, probes 142, reviews 141, the gate 12, others 116.

**We mend about one in ten of the rows that lie where we work** (`evidence/factors.txt`). By the curator's decision P-180, each rung also fixes the open rows that cite the files that it edits, if they need no decision. A batch meets some 100 to 210 such rows. Of all these, batch by batch, it closed:
- 6 % before that decision (197 of 3,316, climb batches 11 to 36);
- 8 % while each batch record asked for it (224 of 2,665, climb batches 36b to 42d);
- 10 % since the role files of 23 December, which left the order out until the 28th (109 of 1,041, climb batches 43 to 46).

A row can cite a file for another method of it, and some of these rows need a decision or a design, so nobody could close them all. The study finds out how many (section 4, 6). And of the rows that probes, reviews and others opened, half were still open three landings later (195 of 379). Of those that the rungs' own workers, skeptics and gates opened, two thirds were (407 of 625).

**248 of the 554 open rows from R-310 on have no test in a suite.** For 176 of them nothing in the tree shows the gap, only a command or a text in the row. The others have a program outside the suites. He wants a row to come with "a reproducer test case" (`a640137c-43c5`), and a repair that somebody makes by the way goes unnoticed without one.

**The team's code still runs.** The commit `sealed-tree` (`75cca6683`) is the team's last commit, ported to today's Java before the revival changed the language. It builds in 48 seconds. So a run can show a bug in the original code.

**1,014 of 1,457 rows have a test that a script could run there** (`evidence/rows.tsv`)
- 57, or 6 %, pass on the team's code. Most of these are likely to be ours.
- 201, or 20 %, fail there with the row's own words.
- 60, or 6 %, raise the exception that the row names. That is a weaker sign, since another fault can raise it too.
- 696, or 69 %, fail there in some other way. Somebody has to read these.

**24 random rows by hand** (`evidence/pilot.md`): 15 show the same gap in the original tree, 8 are not settled by a run alone, 1 is a faulty test of ours, and none ran right there. Whose code holds the bug was not asked.

## 2. The measure

**Is the bug in the team's original code?** If it is, the row is **theirs**. Everything else is **ours**.

That's the curator's rule: "We wrote it, it has a bug in it, it's ours." (`d51aa533-a6d7`) And: "Theirs is only bug in the original code." (`75a7fb4d-55bf`) We want to see where our work has to get better, and every excuse for a bug of ours would hide one such place. So there is none, and the judges get none.

**The answer to his question is the share that is ours,** with its interval. It is given for all rows, for the open and the fixed ones, by age, and by the part of the system.

**A second count is needed for the checks,** since many a fault of ours is found and mended before the landing, and never becomes a row. Our own faults are counted from the reviews and from the skeptics' and judges' reports, with the check that found each. This gives two numbers:
- our own faults for each rung and for each 1,000 changed lines, over the months: the quality of the new code;
- the share of them found before the landing: the quality of our checks.

For a row of ours, the judge names the check that would have shown the bug before the landing.

## 3. What a script can gather, and what it can't

His question: can the evidence of each row be pulled together by a script, so that nobody pays for it twice? **Yes, for three of four rows all of it** (`tools/evidence.py`, about 20 minutes; `evidence/coverage.txt`). For the 1,457 rows:
- **The row as it was filed,** with its commit: all.
- **The source lines:** 78 %, as they stood in the commit that the row names. 70 % by file and line, 7 % by a method's name.
- **The report:** 98 % have a report, a skeptic's text or a review that names the row.
- **The transcript:** 99 %. For 70 % it's the one in which the row got its number. For nearly all, the script also finds who first wrote the claim's words. In a look at 14, 11 were the finder and 3 a later writer of the record.
- **The program:** 85 % lie in the tree or in git. 12 % stand only as a few words in the row, and 3 % nowhere. For most of these the finder's transcript holds programs (199 of 218), but only 58 are named in the row.
- **All four:** 74 %.

`tools/packet.py N` prints all of this for a row, with how its test ends on the team's code.

**What it can't do is find the bug.** `git blame` names whoever touched a line last, but somebody has to find the faulty place first, and we moved many of the team's lines. So a judge reads each row.

## 4. Why the ledger can grow, and what would show it

Each of these is a way by which the language comes to have more or fewer gaps, or by which we come to know of them. Only the fourth is about counting. The limits are the coordinator's, fixed before the run so that nobody bends them afterwards. Between two limits the report says "mixed" and gives the number. `tools/numbers.py` makes each number and its reading.

1. **The new code is poor.** Shown if more than a third of the rows are ours, or if our own faults for each rung and for each 1,000 lines both rise by a quarter from the first third of the batches to the last. Not shown if ours are under 15 %.
2. **Our checks are poor.** Shown if less than 80 % of our own faults are found before the landing, not shown from 90 % on. A row that no check could have shown, as with a thing that nobody has begun, stays out of this count. The list of the missing checks says more than the verdict.
3. **We look harder, and find what was in the original code.** Skeptics, probes and reviews are sent out to find gaps, and each repair lets a program run on to the next one. Shown if a skeptic still finds at least three quarters as many bugs of the original code for each rung as in the first batches, not shown under half. The three stretches of section 1 already point this way.
4. **We count more finely.** This adds rows, not gaps. Shown from 1.5 rows for each repair, not shown under 1.15. A script says 1.3 today, so it is mixed: 804 fixed rows were closed by some 609 repairs. The 48 rows made by splits come on top.
5. **We repair narrowly.** A repair mends the case at hand and leaves others that the same rule governs. By script, 420 rows name as a neighbour a row that was closed at the same landing or one of the five before. The judge says for each such row in his hands if one repair should have covered both. Shown if that holds for 15 % of all rows, not shown under 5 %.
6. **We don't mend as we go.** His words of 24 November: "Why aren't we fixing things as we go?" (`c7bf1876-9895`). Section 1 has what scripts can count. The judge adds why each open row is still open: it waits for a decision, for its turn in the plan, for a design, or nobody has planned it. By P-180 the last is no reason, but a departure. Shown if a third of the open rows are unplanned, not shown under a tenth.

## 5. The workflow

`tools/ledger-origins.js`. Scripts do the counting, and agents only judge. Each agent first reads what a gap and a row are. The judges' brief is `tools/origin.md`.

**First a pilot of 40 rows, which also tries the model.** His words: "I'd rather try in small pilot to use Sonnet 5.6 instead. It apparently is very good at such task" (`75a7fb4d-55bf`). So two agents of Sonnet 5.6 judge the 40 rows, and two of Opus 5.6 judge the same ones, at the same effort, and neither sees the other's answers. 30 rows are drawn at random, and 10 from those whose test passes on the team's code, so that rows of ours are among them.
- The script says on how many rows the two give the same answer, and lists each row on which they differ, with what each saw.
- The coordinator reads these rows against the code, and five of those on which the two agree, and says who was right. The answers go to `judged/settled.jsonl`, and the account to `evidence/pilot-of-the-judges.md`.
- **The limit, fixed before the pilot:** Sonnet judges the whole run if it was wrong on at most 4 of the 40 rows. Else Opus does.

**Then the whole run, at his go:**
1. **The judges,** of the model that the pilot bore out: 300 rows drawn at random, and all 57 whose test passes on the team's code, less the pilot's. An agent takes 20 rows. It starts from the packet and runs only what reading leaves in doubt.
2. **Our own faults,** beside 1: three agents. They start from the list of 203 faults that exists since 25 December (`evidence/faults-pool.jsonl`), bring it into one form, and add the rungs and batches that it left out. For three early batches they also read the skeptics' reports whole, to see how much such a list misses.
3. **The numbers,** by code (`tools/numbers.py`), with their intervals. For explanations 3 to 6 they are the whole answer.
4. **One reader** tries to refute that the new code is poor and that our checks are.
5. **The report.**
6. **A fresh reader** judges 20 of the rows anew before it opens the answers, which gives the judges' rate of error, and then tries to break the report.

2, 4, 5 and 6 run on Opus. A judge can find that a gap is gone on `main` today. These rows come back as a list, and the coordinator has them closed.

**Cost, estimated:** the pilot about 1M tokens, half of them Sonnet's, which count half. The whole run about 6M, and with Sonnet as the judge it takes some 2 % of a week. Judges run programs, so only four work at a time.

**How to start it.** `git worktree add --detach /home/user/fortress-sealed 75cca6683`, `ant compileAll` there, then its prelude compiled: `AnyType`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `CompilerSystem`. The worktree stands built on this machine. Then `python3 tools/draw.py /home/user/fortress-sealed WORK --pilot` prints the arguments of the pilot, and with `--whole sonnet` or `--whole opus` those of everything after it.

## 6. What it won't show

- How many gaps nobody has found yet, and so if the ledger can shrink for good. Two blind searches of the same area could estimate that. It isn't in the plan or its price.
- Whether our rate of faults is high for work of this kind. Nothing outside the project is compared, and the limits in section 4 are only the coordinator's.
- Rows R-1 to R-309 are left out. They were found before the revival changed the language.
- With 300 rows, a share is known to about 5 points either way, and to about 10 where only a part of the rows is asked.

## 7. How this plan came about

Fable read the first version twice on 28 December. The first time it had not read what our skill calls a gap, and at the curator's word everything that followed from that reading was undone. This version is the first one with the changes of the second reading, for which Fable had read the ledger's rules, his decisions and how the ledger came about. Its text is `evidence/fable-second-reading.md`. What was taken of it, what was checked and what came out differently is in `evidence/what-was-taken.md`.

On 29 December the curator set the measure right, twice (`d51aa533-a6d7`, `75a7fb4d-55bf`). A row had first got one of seven letters, which counted a hole that we had kept, or a case that our own build left out, as the team's. "We don't play this blame game. We wrote it, it has a bug in it, it's ours." The next version still asked who had written last, had an answer of its own for what nobody had built, and asked beside it if the original tree had had the gap already. "Theirs is only bug in the original code. All the rest is retarded lawyering." So there is one question now. What only fed the others is gone too: the explanation that later decisions moved the standard, and the weight and reach of a row. In the same message he asked for Sonnet 5.6 in a small pilot, and Fable has no part in the run any more.
