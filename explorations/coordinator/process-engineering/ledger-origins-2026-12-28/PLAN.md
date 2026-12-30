<!-- The plan of a study: is our way of working too loose, and where has it to be constrained, so that there are fewer bugs before the optimization work? For each open row of the gap ledger and a sample of the closed ones: a bug of ours, a bug of the team's, or a missing thing, and who worked right beside it and left it. With what scripts found (the flow has levelled off; of 625 open rows, 195 had one of our changes in their very method; about one in ten of the open rows of the edited files closed by a batch), the measure, the workflow (tools/ledger-origins.js), the readings fixed before the run, and the cost. First comes a pilot, two rounds of 40 rows, judged by Sonnet and by Opus. -->

# Where the ledger's gaps come from: a plan

**What it's for.** The curator wants to know if our way of working is too loose, and if he has to constrain it much more during the coding, so that the implementation is good enough. He wants fewer bugs by the end of the consolidation, before the optimization work begins (29 December). So the report ends in an answer: where our process let bugs of ours through, or left known gaps lying; at which step; how many; and which constraint would have stopped them, each with its number.

**How it began.** On 28 December he asked: what fraction of the gaps did the revival cause, and which were in the original tree? Is the ledger growing because the new code is poor, because our checks are, or for another reason? And can scripts gather the evidence that is already paid for?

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
- 10 % since climb batch 43's record of 23 December dropped the order (109 of 1,041, climb batches 43 to 46).

A row can cite a file for another method of it, and some of these rows need a decision or a design, so nobody could close them all. The study finds out how many (section 4, 6). And of the rows that probes, reviews and others opened, half were still open three landings later (195 of 379). Of those that the rungs' own workers, skeptics and gates opened, two thirds were (407 of 625).

**We often work in the very method of a known gap and leave the gap** (`tools/touched.py`, `evidence/worked-beside.json`). A script follows the method around each place that a row names through every later commit. Of the 625 open rows, 195 had at least one change of ours in that method since they were filed. Rungs made 387 of these changes. The briefing or the section of the rung named the row in 43 of them. The briefing or a report named it
- in 37 of 108 before the decision P-180 of 23 November;
- in 96 of 128 while each batch record asked for it;
- in 19 of 151 since climb batch 43's record of 23 December dropped the order (`evidence/after-batch-42.md`).

Not each of these changes had to do with the gap. The judges read them one by one (section 2).

**248 of the 554 open rows from R-310 on have no test in a suite.** For 176 of them nothing in the tree shows the gap, only a command or a text in the row. The others have a program outside the suites. He wants a row to come with "a reproducer test case" (`a640137c-43c5`), and a repair that somebody makes by the way goes unnoticed without one.

**The team's code still runs.** The commit `sealed-tree` (`75cca6683`) is the team's last commit, ported to today's Java before the revival changed the language. It builds in 48 seconds. So a run can show a bug in the original code.

**1,014 of 1,457 rows have a test that a script could run there** (`evidence/rows.tsv`)
- 57, or 6 %, pass on the team's code. Most of these are likely to be ours.
- 201, or 20 %, fail there with the row's own words.
- 60, or 6 %, raise the exception that the row names. That is a weaker sign, since another fault can raise it too.
- 696, or 69 %, fail there in some other way. Somebody has to read these.

**24 random rows by hand** (`evidence/pilot.md`): 15 show the same gap in the original tree, 8 are not settled by a run alone, 1 is a faulty test of ours, and none ran right there. Whose code holds the bug was not asked.

## 2. The measure

**Is it a bug, or is something missing?** His words: "Missing thing needs different classification from a bug" (29 December). Missing is what nobody has built, or what the code itself refuses with a message that it isn't built yet. It waits for somebody to begin it, is counted by itself, and is nobody's bug. Code that is there for a thing and passes over a case, dies at it or answers wrongly has a bug: whoever wrote it left that hole. A row about a wrong test, tool or text is counted apart too.

**Whose bug is it?** The line with the bug decides. If it stands as the team wrote it, it's theirs, also where we moved it. If we wrote or changed it, it's ours. His words: "We wrote it, it has a bug in it, it's ours." (`d51aa533-a6d7`) "Theirs is only bug in the original code." (`75a7fb4d-55bf`) "If the lines is the same as they wrote it, it's team's." (`6b3814f2-8a2c`)

**Did we work beside it and leave it?** That's his special note: "deliberately kept bug or failure to engage with a ledger gap's row during a work in affected part of the code" (`6b3814f2-8a2c`). It holds for every row, whosever the bug, and for missing things. The judge reads each change that the script found in the affected method while the row was open, and answers for every one: `kept`, with the reason, `missed`, or `elsewhere` if it didn't work at the place after all. The last is in no count. The script asks again for a change that has no answer. If the briefing had named the row, missing it is the worker's failure. If not, it's the planner's.

**The numbers** are given for the open rows, where all are judged, and for the closed ones, with an interval, and by age and by the part of the system.

**A second count is needed for the checks,** since many a fault of ours is found and mended before the landing, and never becomes a row. Our own faults are counted from the reviews and from the skeptics' and judges' reports, with the check that found each. This gives two numbers:
- our own faults for each rung and for each 1,000 changed lines, over the months: the quality of the new code;
- the share of them found before the landing: the quality of our checks.

For a bug of ours, the judge names the check that would have shown it before the landing. So each bug and each row that was left leads to a step of our work: the planning, the worker, the skeptic, the merge, the gate.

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

1. **The new code is poor.** Shown if more than a third of the rows are bugs of ours, or if our own faults for each rung and for each 1,000 lines both rise by a quarter from the first third of the batches to the last. Not shown if they are under 15 %.
2. **Our checks are poor.** Shown if less than 80 % of our own faults are found before the landing, not shown from 90 % on. A bug that no check could have been expected to show stays out of this count. The list of the missing checks says more than the verdict.
3. **We look harder, and find what was in the original code.** Skeptics, probes and reviews are sent out to find gaps, and each repair lets a program run on to the next one. Shown if a skeptic still finds at least three quarters as many bugs of the original code for each rung as in the first batches, not shown under half. The three stretches of section 1 already point this way.
4. **We count more finely.** This adds rows, not gaps. Shown from 1.5 rows for each repair, not shown under 1.15. A script says 1.3 today, so it is mixed: 804 fixed rows were closed by some 609 repairs. The 48 rows made by splits come on top.
5. **We repair narrowly.** A repair mends the case at hand and leaves others that the same rule governs. By script, 420 rows name as a neighbour a row that was closed at the same landing or one of the five before. The judge says for each such row in his hands if one repair should have covered both. Shown if that holds for 15 % of all rows, not shown under 5 %.
6. **We don't mend as we go.** His words of 24 November: "Why aren't we fixing things as we go?" (`c7bf1876-9895`). Section 1 has what scripts can count. The judge adds why each open row is still open: it waits for a decision, for its turn in the plan, for a design, or nobody has planned it. By P-180 the last is no reason, but a departure. Shown if a third of the open rows are unplanned, not shown under a tenth. Beside it stand the rows that we worked beside and left.

## 5. The workflow

`tools/ledger-origins.js`. Scripts do the counting, and agents only judge. Each agent first reads what a gap and a row are. The judges' brief is `tools/origin.md`.

**First a pilot, which also tries the model.** His words: "I'd rather try in small pilot to use Sonnet 5.6 instead. It apparently is very good at such task" (`75a7fb4d-55bf`). So two agents of Sonnet 5.6 judge 40 rows, and two of Opus 5.6 judge the same ones, at the same effort, and neither sees the other's answers. 30 of the rows are open and 10 closed, all drawn at random.
- The script says on how many rows the two give the same verdict, and lists each row on which they differ, with what each saw. It does the same for who worked beside a gap and left it.
- The coordinator reads these rows against the code, and says who was right. The answers go to `judged/settled.jsonl`, and the account to `evidence/pilot-of-the-judges.md`.
- **The limit, fixed before the pilot:** Sonnet judges the whole run if its verdict was wrong on at most 4 of the 40 rows. Else Opus does.

**The first round** ran on 29 December. Sonnet was wrong on 6 of the 40 rows, Opus on 2. Sonnet's six are one error: it said "missing" where code is there and passes over a case. The brief allowed that, so it was mended. So was the question who worked beside a gap, since each model had left out about half of the listed changes.

**The second round** is the same on 40 new rows, by the mended brief and with the same limit. Nothing is judged for the pilot alone: the 80 rows belong to the whole run, and count there as Opus judged them, with the settled ones over it. `tools/rounds.py` prints both rounds side by side.

**Then the whole run:**
1. **The judges,** of the model that the pilot bore out: all 625 rows that are open on 29 December, and 200 drawn at random from the 903 closed ones from R-310 on, less the pilot's 80 (`evidence/drawn.json`). An agent takes 20 rows. It starts from the packet and runs only what reading leaves in doubt.
2. **Our own faults,** beside 1: three agents. They start from the list of 203 faults that exists since 25 December (`evidence/faults-pool.jsonl`), bring it into one form, and add the rungs and batches that it left out. For three early batches they also read the skeptics' reports whole, to see how much such a list misses.
3. **The numbers,** by code (`tools/numbers.py`), with their intervals. For explanations 3 to 6 they are the whole answer.
4. **One reader** follows the bugs of ours, and the rows that were left, through the steps of our work, tries to refute what the numbers seem to say, and names the constraints that would have stopped the most, counted case by case.
5. **The report.** It begins with the answer to what the study is for.
6. **A fresh reader** judges 20 of the rows anew before it opens the answers, which gives the judges' rate of error, and then tries to break the report.

2, 4, 5 and 6 run on Opus. A judge can find that a gap is gone on `main` today. These rows come back as a list, and the coordinator has them closed.

**Cost, estimated:** the first round wrote 1.1M tokens, 0.5M of them Sonnet's, which count half. The second is about the same, and some 0.2M for the commits that are asked for again. The whole run about 10M: 38 judges at some 230K each, and six agents of Opus. With Sonnet as the judge that is some 3 % of a week, with Opus some 5 %. Judges run programs, so only four work at a time.

**How to start it.** `git worktree add --detach /home/user/fortress-sealed 75cca6683`, `ant compileAll` there, then its prelude compiled: `AnyType`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `CompilerSystem`. The worktree stands built on this machine. The rows are drawn already (`tools/draw.py --draw`). `python3 tools/draw.py /home/user/fortress-sealed WORK --second` prints the arguments of the pilot's second round, and with `--whole sonnet` or `--whole opus` those of everything after it.

## 6. What it won't show

- How many gaps nobody has found yet, and so if the ledger can shrink for good. Two blind searches of the same area could estimate that. It isn't in the plan or its price.
- Whether our rate of faults is high for work of this kind. Nothing outside the project is compared, and the limits in section 4 are only the coordinator's.
- Of the rows R-1 to R-309, only the open ones are in. The closed ones were found before the revival changed the language.
- A change of ours beside a gap is found only where the row names a place in the code, and a method that moved to another file is lost. So the number of rows that we left is a lower bound.
- For the closed rows, 200 of 903, a share is known to about 7 points either way. For the open ones there is no such interval, only the judges' own errors.

## 7. How this plan came about

Fable read the first version twice on 28 December. The first time it had not read what our skill calls a gap, and at the curator's word everything that followed from that reading was undone. This version is the first one with the changes of the second reading, for which Fable had read the ledger's rules, his decisions and how the ledger came about. Its text is `evidence/fable-second-reading.md`. What was taken of it, what was checked and what came out differently is in `evidence/what-was-taken.md`.

On 29 December the curator set the measure right, twice (`d51aa533-a6d7`, `75a7fb4d-55bf`). A row had first got one of seven letters, which counted a hole that we had kept, or a case that our own build left out, as the team's. "We don't play this blame game. We wrote it, it has a bug in it, it's ours." The next version still asked who had written last, had an answer of its own for what nobody had built, and asked beside it if the original tree had had the gap already. "Theirs is only bug in the original code. All the rest is retarded lawyering." And: "Missing thing needs different classification from a bug." So a row is a bug, by whose line it is, or a missing thing. What only fed the older questions is gone too: the explanation that later decisions moved the standard, and the weight and reach of a row.

On the same day he added the special note on gaps that we worked beside and left, chose every open row and a sample of the closed ones, asked for Sonnet 5.6 in a small pilot in place of Fable, and said what the study is for. So Fable has no part in the run any more.
