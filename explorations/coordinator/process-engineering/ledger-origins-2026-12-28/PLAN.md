<!-- The plan of a study: which gaps of the ledger the team left and which the revival brought in, and why the ledger still gains more rows than it loses. With the measure, the workflow (tools/ledger-origins.js), what scripts alone found on 28 December 2026 (1,014 tests of rows run on the team's code, and the source, report, transcript and program of each row gathered), the readings fixed before the run, and the cost. Not run: it waits for the curator's go. -->

# Where the ledger's gaps come from: a plan

The curator asked on 28 December 2026: what fraction of the gaps did the revival cause, and which were in the original tree? Is the ledger growing because the new code is poor, because our checks are, or for another reason? Later that day he added: can scripts gather the evidence that is already paid for?

## 1. What scripts found today

They took no judge, so they are a first signal and no answer.

**The ledger's flow** (`evidence/flow.txt`; without rows that record what works, or a limit of the design)
- Between climb batch 11's landing on 9 October and climb batch 46's on 26 December, 1,133 rows were opened and 846 fixed. The open ones went from 306 to 618.
- It has nearly levelled off. The last five landings opened 188 and fixed 180.
- More than half of that growth (173 of 312) came in three stretches, before the landings of climb batches 38, 42 and 42d. Reviews and probes ran in all three. In the first, 50 rows were made by splitting rows that held two defects.
- Of the 1,133, the rungs' workers found 449, their skeptics 273, probes 142, reviews 141, the gate 12, others 116.

**The team's code still runs.** The commit `sealed-tree` (`75cca6683`) is the team's last commit, ported to today's Java before the revival changed the language. It builds in 48 seconds. So "was it there before us?" is a question that a run can answer.

**1,014 of 1,457 rows have a test that a script could run there** (`evidence/rows.tsv`)
- 57, or 6 %, pass on the team's code. Here the revival may have broken something. By one quick reading, about half of the first 45 look like it. The others are tests that hold something else than their row.
- 261, or 26 %, fail there with the very words that the row quotes. Those gaps are most likely the team's.
- 696, or 69 %, fail there in some other way. **This is what the study has to settle:** the team's gap in other words, the team's gap hidden behind another, or an unfinished new thing of ours.

**24 random rows by hand** (`evidence/pilot.md`): 15 the team's, 8 not settled by a run alone, 1 a faulty test of ours, none broken by us. With so few rows, the team's share can lie anywhere between 43 and 79 %.

## 2. The measure

**Each row gets one letter,** by what its program does on the team's code:
- **T**: the same gap is there. The team left it.
- **H**: the program stops earlier there, at another gap, and the faulty lines are the team's. The team left it, and we uncovered it.
- **N**: the thing is new since the revival, and the faulty lines are ours. We landed it unfinished.
- **B**: it was right there, and is wrong now. We broke it.
- **M**: it worked as the team meant it, and a later decision made it a gap.
- **X**: no gap of the language, such as a faulty test or a tool of ours.

**The revival's fraction is N and B together.** It is given for all rows, by age in four quarters, and with its 95 % interval.

**A second count is needed,** since a fault of ours that is found before the landing never becomes a row. So the faults of the rungs themselves are counted from their skeptics, judges, gates and reviews, with the check that found each. This gives two numbers:
- our own faults for each rung and for each 1,000 changed lines, over the months: the quality of the new code;
- the share of them found before the landing: the quality of our checks.

A pool of 203 such faults, counted for another question on 25 December, checks this count.

## 3. What a script can gather, and what it can't

His question: can the evidence of each row be pulled together by a script, so that nobody pays for it twice? **Yes, for three of four rows all of it** (`tools/evidence.py`, about 20 minutes; `evidence/coverage.txt`). For the 1,457 rows:
- **The row as it was filed,** with its commit: all.
- **The source lines:** 78 %, as they stood in the commit that the row names. 70 % by file and line, 7 % by a method's name.
- **The report:** 98 % have a report, a skeptic's text or a review that names the row.
- **The transcript:** 99 %. For 70 % it's the one in which the row got its number. For nearly all, the script also finds who first wrote the claim's words. In a look at 14, 11 were the finder and 3 a later writer of the record.
- **The program:** 85 % lie in the tree or in git. 12 % stand only as a few words in the row, and 3 % nowhere. For most of these the finder's transcript holds programs (199 of 218), but only 58 are named in the row.
- **All four:** 74 %.

`tools/packet.py N` prints all of this for a row, with how its test ends on the team's code.

**What it can't do is say whose fault it was.** `git blame` names whoever touched a line last, and we moved many of the team's lines. Of 65 rows that fail on the team's code with exactly the message that their test asks for, blame would call 8 ours. So blame is a hint, and the run decides.

**What's left for a reader:** whether the 696 failures are the row's own gap, the 57 suspects, and the rows with no program to run. 107 of these are about compiling with the interpreter's library, which the team's tree could not do.

## 4. Why the ledger can grow, and what would show it

The thresholds are the coordinator's, fixed before the run so that nobody bends them afterwards.

1. **The new code is poor.** Shown if N and B are more than a third of the rows, or if our own faults for each 1,000 lines rise from the first third of the batches to the last. Not shown if N and B are under 15 %.
2. **Our checks are poor.** Shown if less than 80 % of our own faults are found before the landing. From 90 % on, they are good. For each one that slipped through, the judge names the check that would have shown it.
3. **We uncover what the team left.** One repair lets a program run on to the next gap. Shown by a large H.
4. **We look harder.** Skeptics, probes and reviews are sent out to find gaps. Shown if each one still finds as many old gaps as in October. Then the store of old gaps is large, and the count of open rows says little about our work.
5. **We count more finely.** One cause gets several rows, and rows are split. Shown by the number of rows for each cause.
6. **The standard moved.** Later decisions made gaps of what was fine, such as that both paths must give one answer. Shown by M.
7. **We repair narrowly.** A repair mends the case at hand and leaves its neighbours. Shown if many new rows share a cause with a row that was closed shortly before.
8. **Few rows are worth closing.** Shown by how many open rows a plain program meets, and by why each is still open: a decision, its turn in the plan, not needed, hard, or simply not scheduled.

## 5. The workflow

`tools/ledger-origins.js`, parsed and tried with stand-ins for the agents. Scripts do the counting, and agents only judge.

1. **Origin.** 300 rows drawn at random, and all 57 suspects. An agent takes 20 rows. It starts from the packet, runs only what is still open, and gives each row its letter, its weight, its cause and, for our own faults, the check that was missing.
2. **Second look, blind.** Another agent judges every fifth row again, and every row called ours, without seeing the first verdict.
3. **Ruling.** Fable decides where the two differ.
4. **Our own faults,** beside 1 to 3: ten agents read the skeptics', judges', gates' and reviews' texts of climb batches 11 to 46.
5. **The numbers,** by code, with their intervals.
6. **Three readers,** each trying to refute one explanation: poor code, poor checks, harder looking and finer counting.
7. **The report,** then Fable as a reader that tries to break it.

**First a trial of 40 rows,** steps 1 to 3 alone. The rest starts only if the two judges agree on at least eight of ten rows. If they don't, the letters are not clear enough, and the brief is mended first.

**Cost, estimated:** the trial about 0.6M tokens, all of it about 8M, 3 to 4 % of a week. Judges run programs, so only four work at a time.

**How to start it.** `git worktree add --detach /home/user/fortress-sealed 75cca6683`, `ant compileAll` there, then its prelude compiled: `AnyType`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `CompilerSystem`. The worktree stands built on this machine. Then `python3 tools/draw.py /home/user/fortress-sealed WORK --pilot` prints the arguments of the trial, and without `--pilot` those of the whole run.

## 6. What it won't show

- How many gaps nobody has found yet. Two blind searches of the same area could estimate that. It isn't in the plan or its price.
- Rows R-1 to R-309 are left out. They were found before the revival changed the language, so they are the team's, or came with the port to today's Java.
- A gap that came with that port counts as the team's. The judges can see it by `git diff a874948ac 75cca6683`.
- With 300 rows, a share is known to about 5 points either way, and less well for a quarter of the rows.
- For things that the team's tree could not do at all, only the code says whose fault it is, and that is the weaker evidence.
