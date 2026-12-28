<!-- The plan of a study: which gaps of the ledger the team left and which the revival brought in, and why the ledger still gains more rows than it loses. With the measure, the workflow (tools/ledger-origins.js), what scripts alone found on 28 December 2026 (1,014 tests of rows run on the team's code; the source, report, transcript and program of each row gathered; the rows opened for each rung and each 1,000 changed lines), the readings fixed before the run, and the cost. Read by Fable and mended by its findings the same evening. Not run: it waits for the curator's go. -->

# Where the ledger's gaps come from: a plan

The curator asked on 28 December 2026: what fraction of the gaps did the revival cause, and which were in the original tree? Is the ledger growing because the new code is poor, because our checks are, or for another reason? Later that day he added: can scripts gather the evidence that is already paid for?

## 1. What scripts found today

They took no judge, so they are a first signal and no answer.

**The ledger's flow** (`evidence/flow.txt`; without rows that record what works, or a limit of the design)
- Between climb batch 11's landing on 9 October and climb batch 46's on 26 December, 1,133 rows were opened and 846 fixed. The open ones went from 306 to 618.
- It has nearly levelled off. The last five landings opened 188 and fixed 180.
- More than half of that growth (173 of 312) came in three stretches, before the landings of climb batches 38, 42 and 42d. Reviews and probes ran in all three. In the first, 48 rows were made by splitting rows that held two defects.
- Of the 1,133, the rungs' workers found 449, their skeptics 273, probes 142, reviews 141, the gate 12, others 116.

**Against the work done, the flow is steady.** Each rung brings 3 to 6 new rows: 3.7 in October's first batches, 4.6 in the last six. For 1,000 changed lines it fell from 18 to 5, but the late rungs moved much code, and a moved line counts twice. So new rows come at about the pace of the work.

**The team's code still runs.** The commit `sealed-tree` (`75cca6683`) is the team's last commit, ported to today's Java before the revival changed the language. It builds in 48 seconds. So "was it there before us?" is a question that a run can answer.

**1,014 of 1,457 rows have a test that a script could run there** (`evidence/rows.tsv`)
- 57, or 6 %, pass on the team's code. Here the revival may have broken something. By one quick reading, about half of the first 45 look like it. The others are tests that hold something else than their row.
- 202, or 20 %, fail there with the very words that the row quotes. Those gaps are most likely the team's.
- 59, or 6 %, raise the exception that the row names. That is a weaker sign, since another fault can raise it too.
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

**The revival's fraction is N and B together.** It is given for all rows, by age in four quarters, for the rows open today, and with its 95 % interval.

**Beside it stands a second fraction: whose lines held the fault.** The letters ask whether the gap was there before us. But a gap that the team left can sit today in code that we wrote anew and that kept the hole. By its letter it's the team's, and it still says something about our code. So each row also says whose lines they are: the team's, ours or both.

**A third count is needed for the checks,** since many a fault of ours is found and mended before the landing, and never becomes a row. Our own faults are counted from the reviews and from the skeptics' and judges' reports, with the check that found each. This gives two numbers:
- our own faults for each rung and for each 1,000 changed lines, over the months: the quality of the new code;
- the share of them found before the landing: the quality of our checks.

A check of a batch can also leave its find as a row. Skeptics, judges and the gate found 434 of the 1,457. So a row of ours says whether a check of its own batch found it. Then it counts as caught, not as slipped through. And it says if the brief left the case out on purpose. Then it's no fault.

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

The limits below are the coordinator's, fixed before the run so that nobody bends them afterwards. Between two limits the report says "mixed" and gives the number. `tools/numbers.py` makes each number and its reading.

1. **The new code is poor.** Shown if N and B are more than a third of the rows, or if our own faults for each rung and for each 1,000 lines both rise by a quarter from the first third of the batches to the last. Not shown if N and B are under 15 %.
2. **Our checks are poor.** Shown if less than 80 % of our own faults are found before the landing, not shown from 90 % on. For each one that slipped through, the judge names the check that would have shown it. This reading hangs mostly on N and B: with some 200 to 250 faults caught, it turns good only if under about 25 rows slipped through, and poor from about 60. So the list of the missing checks says more than the verdict.
3. **We uncover what the team left.** One repair lets a program run on to the next gap. Shown if H is a fifth of the rows, not shown under a tenth.
4. **We look harder.** Skeptics, probes and reviews are sent out to find gaps. Shown if a skeptic still finds at least three quarters as many old gaps for each rung as in the first batches, not shown under half. Then the store of old gaps is large, and the count of open rows says little about our work. The three stretches of section 1 already point this way.
5. **We count more finely.** One cause gets several rows, and rows are split. Shown from 1.5 rows for each cause, not shown under 1.15.
6. **The standard moved.** Later decisions made gaps of what was fine, such as that both paths must give one answer. Shown if M is a tenth, not shown under a twentieth.
7. **We repair narrowly.** A repair mends the case at hand and leaves its neighbours. Shown if 15 % of the rows share a cause with a row that was closed at the same landing or one of the five before, not shown under 5 %.
8. **Few rows are worth closing.** Shown if a plain program meets less than a quarter of the open rows, not shown from half on. Beside it, why each is still open: a decision, its turn in the plan, not needed, hard, or simply not scheduled.
9. **Our own rule files every find.** The worker's skill says that a limit that no row names is a find, and that each measured defect gets its row. The decision behind it (P-180) asks that a defect is fixed, not only recorded. Nothing asks whether a find is worth a row. Shown if half of the rows are corner cases that give no wrong answer, not shown under a quarter. The number also says how many open rows would be left if such finds had not been filed. That would be a lever for the curator: a limit on what becomes a row.

## 5. The workflow

`tools/ledger-origins.js`, tried with stand-ins for the agents. Scripts do the counting, and agents only judge.

1. **Origin.** 300 rows drawn at random, and all rows whose test passes on the team's code. An agent takes 20 rows. It starts from the packet, runs only what is still open, and gives each row its letter, whose lines they are, its weight, its cause and, for our own faults, the check that was missing. The 24 rows judged by hand go to the judges as examples, marked as the work of one judge that nobody checked. They are not drawn again.
2. **Second look, blind.** Another agent judges every fifth row again, and every row called ours, without seeing the first verdict.
3. **Ruling.** Fable decides where the two differ.
4. **Our own faults,** beside 1 to 3: three agents. They start from a list of 203 faults that exists since 25 December, bring it into one form, and add the rungs and batches that it left out. For three early batches they also read the skeptics' reports whole, to see how much such a list misses.
5. **The numbers,** by code (`tools/numbers.py`), with their intervals. For explanations 3 to 9 they are the whole answer.
6. **Two readers,** each trying to refute one explanation: poor code, and poor checks.
7. **The report,** then Fable as a reader that tries to break it.

**First a trial of 40 rows,** steps 1 to 3 alone: 30 drawn at random and 10 whose test passes on the team's code, so that rows of ours are among them. Here every row is judged twice. The rest starts only if the two judges put at least 32 of the 40 on the same side: the team's (T, H), ours (N, B), or neither (M, X). If they don't, the letters are not clear enough, and the brief is mended first. The trial's verdicts count in the whole study, unless the brief had to be mended.

**Cost, estimated:** the trial about 0.9M tokens, all of it about 6.5M, some 3 % of a week. Judges run programs, so only four work at a time.

**How to start it.** `git worktree add --detach /home/user/fortress-sealed 75cca6683`, `ant compileAll` there, then its prelude compiled: `AnyType`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `CompilerSystem`. The worktree stands built on this machine. Then `python3 tools/draw.py /home/user/fortress-sealed WORK --trial` prints the arguments of the trial, and with `--rest` those of everything after it.

## 6. What it won't show

- Whether our rate of faults is high for work of this kind. Nothing outside the project is compared, and the limits in section 4 are only the coordinator's.
- How many gaps nobody has found yet. Two blind searches of the same area could estimate that. It isn't in the plan or its price.
- Rows R-1 to R-309 are left out. They were found before the revival changed the language, so they are the team's, or came with the port to today's Java.
- A gap that came with that port counts as the team's. The judges can see it by `git diff a874948ac 75cca6683`.
- With 300 rows, a share is known to about 5 points either way, and less well for a quarter of the rows.
- For things that the team's tree could not do at all, only the code says whose fault it is, and that is the weaker evidence.

## 7. What Fable's reading changed

Fable read the first version before any run, tried the measure on 16 rows, and advised to run it with changes (`evidence/fable-on-the-plan.md`). All of them are in:
- A fault that a check found and left as a row was counted twice, as caught and as slipped through. Now the row says so.
- The letter alone hid holes that stand in code of ours. Now each row also says whose lines they are.
- The trial's test of agreement counted harmless differences and looked at few rows twice. Now it looks at all 40, and asks only for the side.
- Narrow repairs were asked for and never counted. Now they are.
- The words that a row quotes and the bare name of an exception were one sort. Now they are two.
- Ten agents were to read again what a list of 25 December mostly holds. Now three start from that list.
- One of three readers is gone. The numbers for "we look harder" and "we count more finely" come from code alone.
- New are the rows for each rung and each 1,000 lines, and the ninth explanation, our own rule of filing.

The coordinator added two things: ten rows that can be ours in the trial, since a random draw would hold hardly any; and the three early batches read whole, since otherwise the late batches would look worse only because their reports were read more closely.
