<!-- The plan of a study: how many gaps of the ledger stand in code that we wrote, how many the original tree had already, and why the ledger still gains more rows than it loses. With what scripts alone found on 28 December 2026 (the flow has levelled off; 1,014 tests of rows run on the team's code; about one in ten of the open rows of the edited files closed by a batch), the measure, the workflow (tools/ledger-origins.js), the readings fixed before the run, and the cost. Not run: it waits for the curator's go. -->

# Where the ledger's gaps come from: a plan

The curator asked on 28 December 2026: what fraction of the gaps did the revival cause, and which were in the original tree? Is the ledger growing because the new code is poor, because our checks are, or for another reason? Later that day he added: can scripts gather the evidence that is already paid for?

**What a gap and a row are.** A gap is a place where the Fortress in the tree fails what it is meant to be. A row is the bug report on one gap, open only until somebody repairs it. `evidence/how-the-ledger-came-about.md` has his own words on both.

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
- 10 % since the role files of 23 December, which no longer ask (109 of 1,041, climb batches 43 to 46).

A row can cite a file for another method of it, and some of these rows need a decision or a design, so nobody could close them all. The study finds out how many (section 4, 8). And of the rows that probes, reviews and others opened, half were still open three landings later (195 of 379). Of those that the rungs' own workers, skeptics and gates opened, two thirds were (407 of 625).

**248 of the 554 open rows from R-310 on have no test in a suite.** For 176 of them nothing in the tree shows the gap, only a command or a text in the row. The others have a program outside the suites. He wants a row to come with "a reproducer test case" (`a640137c-43c5`), and a repair that somebody makes by the way goes unnoticed without one.

**The team's code still runs.** The commit `sealed-tree` (`75cca6683`) is the team's last commit, ported to today's Java before the revival changed the language. It builds in 48 seconds. So "was it there before us?" is a question that a run can answer.

**1,014 of 1,457 rows have a test that a script could run there** (`evidence/rows.tsv`)
- 57, or 6 %, pass on the team's code. Here something got worse with us, or the test holds something else than its row.
- 201, or 20 %, fail there with the row's own words. The original tree most likely had these gaps already.
- 60, or 6 %, raise the exception that the row names. That is a weaker sign, since another fault can raise it too.
- 696, or 69 %, fail there in some other way. **This is what the study has to settle.**

**24 random rows by hand** (`evidence/pilot.md`): 15 show the same gap in the original tree, 8 are not settled by a run alone, 1 is a faulty test of ours, and none ran right there. With so few rows, the share that the original tree had already can lie anywhere from 43 % up. Who wrote the code was not asked.

## 2. The measure

He asked for two things, and each row answers both.

**Who wrote the code that holds the fault?** His rule is: "We wrote it, it has a bug in it, it's ours." (`d51aa533-a6d7`) We want to see where our work has to get better, and an excuse for a bug of ours would hide that. So a gap belongs to whoever last wrote the code in which it stands, as it was when the row was filed. What we wrote anew is ours with the holes that it kept, what we built is ours with the cases that it leaves out, and a check of ours is ours with the valid programs that it stops. Moving a line is not writing it. The answers are **ours**, **the team's**, and **not built** where nobody has begun the thing.

**Did the original tree have the gap already?** That's a plain fact beside the first, and no excuse. A run on the team's code answers it where a run can reach the place, and reading their lines answers it elsewhere.

**The first number is the share that is ours.** Beside it stands the share that the original tree had already. The two overlap: a hole that we kept is in both. Both are given for all rows, and also:
- for the rows that a run on the team's code can settle and for those without such a test (433 of 1,457), where more stands on reading;
- for the open rows and the fixed ones;
- by age, and by the part of the system.

**A second count is needed for the checks,** since many a fault of ours is found and mended before the landing, and never becomes a row. Our own faults are counted from the reviews and from the skeptics' and judges' reports, with the check that found each. This gives two numbers:
- our own faults for each rung and for each 1,000 changed lines, over the months: the quality of the new code;
- the share of them found before the landing: the quality of our checks.

A fault can also be known before the landing, be put off, and get its row, as it should. So a row of ours says whether somebody in its own batch had found it. It stays ours, and it counts as caught, not as slipped through.

## 3. What a script can gather, and what it can't

His question: can the evidence of each row be pulled together by a script, so that nobody pays for it twice? **Yes, for three of four rows all of it** (`tools/evidence.py`, about 20 minutes; `evidence/coverage.txt`). For the 1,457 rows:
- **The row as it was filed,** with its commit: all.
- **The source lines:** 78 %, as they stood in the commit that the row names. 70 % by file and line, 7 % by a method's name.
- **The report:** 98 % have a report, a skeptic's text or a review that names the row.
- **The transcript:** 99 %. For 70 % it's the one in which the row got its number. For nearly all, the script also finds who first wrote the claim's words. In a look at 14, 11 were the finder and 3 a later writer of the record.
- **The program:** 85 % lie in the tree or in git. 12 % stand only as a few words in the row, and 3 % nowhere. For most of these the finder's transcript holds programs (199 of 218), but only 58 are named in the row.
- **All four:** 74 %.

`tools/packet.py N` prints all of this for a row, with how its test ends on the team's code.

**What it can't do is say who wrote the code that holds the fault.** `git blame` names whoever touched a line last, and we moved many of the team's lines. It also needs somebody to find the faulty place first. So blame is a hint, and a judge reads what the last change did there.

**What's left for a reader:** whether the 696 failures are the row's own gap, the 57 that pass, and the rows with no program to run. 107 of these are about compiling with the interpreter's library, which the team's tree could not do.

## 4. Why the ledger can grow, and what would show it

Each of these is a way by which the language comes to have more or fewer gaps, or by which we come to know of them. Only the fifth is about counting. The limits are the coordinator's, fixed before the run so that nobody bends them afterwards. Between two limits the report says "mixed" and gives the number. `tools/numbers.py` makes each number and its reading.

1. **The new code is poor.** Shown if more than a third of the rows are ours, or if our own faults for each rung and for each 1,000 lines both rise by a quarter from the first third of the batches to the last. Not shown if ours are under 15 %.
2. **Our checks are poor.** Shown if less than 80 % of our own faults are found before the landing, not shown from 90 % on. For each one that slipped through, the judge names the check that would have shown it. This reading turns on a few dozen rows, so the list of the missing checks says more than the verdict.
3. **We uncover what was there.** One repair lets a program run on to the next gap. Shown if a fifth of the rows were in the original tree already where no program of that time could reach them, so that only reading shows them there. Not shown under a tenth.
4. **We look harder.** Skeptics, probes and reviews are sent out to find gaps. Shown if a skeptic still finds at least three quarters as many old gaps for each rung as in the first batches, not shown under half. Then the store of old gaps is large. The three stretches of section 1 already point this way.
5. **We count more finely.** This adds rows, not gaps. Shown from 1.5 rows for each repair, not shown under 1.15. A script says 1.3 today, so it is mixed: 804 fixed rows were closed by some 609 repairs. The 48 rows made by splits come on top.
6. **The standard moved.** Later decisions made gaps of what was fine, such as that both paths must give one answer. The judge names the decision. Shown if a tenth of the rows are gaps only by such a decision, not shown under a twentieth.
7. **We repair narrowly.** A repair mends the case at hand and leaves others that the same rule governs. By script, 420 rows name as a neighbour a row that was closed at the same landing or one of the five before. Being a neighbour is not enough, so the judge says for each such row in his hands if one repair should have covered both. Shown if that holds for 15 % of all rows, not shown under 5 %.
8. **We don't mend as we go.** His words of 24 November: "Why aren't we fixing things as we go?" (`c7bf1876-9895`). Section 1 has what scripts can count. The judge adds why each open row is still open: it waits for a decision, for its turn in the plan, for a design, or for nobody. By P-180 the last is no reason, but a departure. Shown if a third of the open rows wait for nobody, not shown under a tenth.

## 5. The workflow

`tools/ledger-origins.js`, tried with stand-ins for the agents. Scripts do the counting, and agents only judge. Each agent reads first what a gap and a row are.

1. **Origin.** 300 rows drawn at random, and all 57 whose test passes on the team's code. An agent takes 20 rows. It starts from the packet, runs only what is still open, and answers the two questions for each row, with its weight, for a row of ours the check that was missing, and for an open row what it waits for.
2. **Second look, blind.** Another agent judges every row called ours again, and a fifth of the others, without seeing the first verdict.
3. **Ruling.** Fable decides where the two differ.
4. **Our own faults,** beside 1 to 3: three agents. They start from the list of 203 faults that exists since 25 December (`evidence/faults-pool.jsonl`), bring it into one form, and add the rungs and batches that it left out. For three early batches they also read the skeptics' reports whole, to see how much such a list misses.
5. **The numbers,** by code (`tools/numbers.py`), with their intervals. For explanations 3 to 8 they are the whole answer.
6. **One reader** tries to refute that the new code is poor and that our checks are. Both stand on the same faults.
7. **The report,** then Fable as a reader that tries to break it.

A judge can find that a gap is gone on `main` today. These rows come back as a list, and the coordinator has them closed.

**First a trial of 40 rows,** steps 1 to 3 alone: 30 drawn at random and 10 whose test passes on the team's code, so that rows of ours are likely among them. Here every row is judged twice. The rest starts only if the two judges agree on at least 32 of the 40 on each of the two questions. If they don't, the brief is mended first. The trial's verdicts count in the whole study, unless the brief had to be mended.

**Cost, estimated:** the trial about 0.9M tokens, all of it about 6.5M, some 3 % of a week. Judges run programs, so only four work at a time.

**How to start it.** `git worktree add --detach /home/user/fortress-sealed 75cca6683`, `ant compileAll` there, then its prelude compiled: `AnyType`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `CompilerSystem`. The worktree stands built on this machine. Then `python3 tools/draw.py /home/user/fortress-sealed WORK --trial` prints the arguments of the trial, and with `--rest` those of everything after it.

## 6. What it won't show

- How many gaps nobody has found yet, and so if the ledger can shrink for good. Two blind searches of the same area could estimate that. It isn't in the plan or its price.
- Whether our rate of faults is high for work of this kind. Nothing outside the project is compared, and the limits in section 4 are only the coordinator's.
- Rows R-1 to R-309 are left out. They were found before the revival changed the language, so the original tree had them, or they came with the port to today's Java.
- A gap that came with that port counts as the original tree's. The judges can see it by `git diff a874948ac 75cca6683`.
- With 300 rows, a share is known to about 5 points either way, and to about 10 where only a part of the rows is asked.

## 7. How this plan came about

Fable read the first version twice on 28 December. The first time it had not read what our skill calls a gap, and at the curator's word everything that followed from that reading was undone. This version is the first one with the changes of the second reading, for which Fable had read the ledger's rules, his decisions and how the ledger came about. Its text is `evidence/fable-second-reading.md`. What was taken of it, what was checked and what came out differently is in `evidence/what-was-taken.md`.

On 29 December the curator read what the coordinator had told him of the measure, and said: "We don't play this blame game. We wrote it, it has a bug in it, it's ours." Until then a row got one of seven letters, which counted a hole that we had kept, or a case that our own build left out, as the team's. The letters and their special cases are gone. The two plain questions of section 2 took their place.
