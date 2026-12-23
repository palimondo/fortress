<!-- Where the time went in every climb batch from the ladder climb of 2026-09-17 to climb batch 42d: what the length of a run follows, each gate step's curve with the changes that moved it, what the machine did in the last three gates, what each big change of the workflow was expected to save and what the next batches show, and how much of the last five runs was a true wait; read from the transcripts and git on 2026-12-23. -->

# Where the time went

Every number is in `times.tsv` beside this file, one line for each batch and step. The scripts that read them, and the raw lines, are in `evidence/05/`. Nothing was run or timed for this report.

## The page to read alone

A run has two halves. In the first, workers make the changes and other agents check them. In the second, the changes are merged, tested and pushed.

**The first half is the long one.** In the last five batches it took between 71 and 85 % of the working time. Its length follows one thing: add up the minutes of all its agents, and divide by the number that may run at once. For three months that number was two. In 40 of 43 batches with four changes or more, the first half was within 10 % of that sum. The order of the work made no difference. The number did.

**The second half has doubled.** From climb batch 9 to 15 it took about 65 minutes. In November it took about 75. From the end of November to climb batch 40 it took about 100. In climb batch 42d it took 168. Three things made it longer.
- Since 23 October the merging agent runs the team's 52 demos, one at a time. That takes about half an hour in every batch. Nobody wrote beforehand what it would cost.
- Since 24 November the gate runs the interpreter's test programs compiled. It was expected to add 4 minutes. It added 11 at its first gate, and it takes 59 minutes now.
- On 19 December about 640 test cases moved from the small library's tests to the large library's. That added 5 minutes to the first test suite.

**The machine changes under us.** The same program on the same code took 49 seconds on 20 December and 33 on 22 December, on processors with the same name. In climb batch 42c everything ran about one and a half times slower than the day before. So its gate of 104 minutes would have been about 70 on the machine of the day before. A saving can only be shown by two runs on one machine, close together.

**The last three gates did not fill the machine.** For most of the time one test process ran, and it used less than half of the four processors. That was 47 of 68 minutes in climb batch 42b, 86 of 113 in 42c's second gate, and 80 of 105 in 42d. The gate waited for its own next step, not for the machine. Of the one memory reading inside those gates, 13.5 of 16 GB were free.

**What a new order could give.** In each of the last five runs, about 65 to 110 minutes were spent on work that waited only because it stood in a row. That is about a tenth of the working time. About half of it is in the gate, and a third to a half in the merging agent's demos and record. The rest of the second half is true waiting, or work that the four processors need that long for.

**What more agents could give.** The wait for a free place took 70 to 81 % of the working time. With two agents at work the machine was half to three quarters full. So more places can gain more than a new order of the second half can. But eight places filled the memory, and 16 to 18 programs were killed. Four has run for checkers only, once. For workers it has never run.

**One change made the gate much faster.** It was not a change of the workflow. In October three repairs of the type checker made one step ten times faster, and the first test suite nearly twice as fast.

**Work outside the batch slows it.** On 11 December seven other workers ran beside climb batch 40b's second gate. Its longest step took 125 minutes. Two hours earlier it had taken 29.

## 1. The numbers of every batch

`times.tsv` has 69 batches with a run, the repair batch among them, two that landed without one (13b and 15b), and the ladder climb. For each: the launch, the stops and resumes, the changes ("rungs") and the most agents at once, the end of the last worker and of the last check, the gather, each gate and each of its steps, the rulings and repairs on the merged tree, the commit stage, the push, the landing commit, the post-batch review and the record-landing. `evidence/05/table.py` prints one line for a batch, `waits.tsv` the split of section 5 for 63 batches.

How each kind of number was read, and how good it is:
- An agent's start and end: its first answer and its last transcript line. Exact.
- `ant`'s steps: the start of the call, plus ant's own "Total time". Exact to a few seconds.
- The other steps: until the first call that showed the step's end. A loop looks every 5 seconds. Where the agent was waiting for another log, the end is late, and the line says `poll>`. For the distance stage use `stage.distance`, its own clock.
- A step that a stop killed has a line without an end, `cut` or `none`.

**Missing, and not guessed:**
- The ladder climb of 2026-09-17 has totals only, from `coordinator/iteration-cost.md`.
- Climb batch 3 ended with its review still blocking and was landed by hand: no commit stage, no push line.
- Climb batches 4, 5, 20 and 27 committed and held the push. The coordinator pushed later. The time of that push is not here.
- Before climb batch 24 the record was brought up to date by hand after a landing. Only the review's commit is here. 24's own record-landing is a replay of two days later. Those of 36b, 37 and 37b stopped after the record and went on six days later.
- The machine has no line in the summaries before climb batch 6.
- The count stage's own seconds are in no table. Its times are from the calls.
- The load inside `testFast` and `testSystem` of the last three gates: no agent printed it.
- Step 7's lane times survive for climb batches 42c and 42d only. The older logs are gone.

**The work beside a batch.** The coordinator's other workers ran builds, tests or programs on the same machine. `evidence/05/beside.tsv` counts them for each batch, with their names. While workers of a batch were at work, 32 batches had such company, most of all 42d (19 workers, 128 calls), 16, 39 and 41 (more than 50 calls each). While a gate ran, these did: 4, 6, 6.5, 6.5b, 7C, 8, 9, 16, 28, 30, 33, 40b, 41 and 42d. 40b's was by far the heaviest. In 42d it was a few calls. The skill asks for `nice -n 19` for such work. That does not protect another agent's commands on this machine (`evidence/00-start/nice-between-commands.md`), so none of it was free. The tests of 6b's first gate (14 minutes against 6 at its second) and of 6.5b (22 minutes) ran at a load of 7 to 8. For 6b I found no worker that explains it.

## 2. The curve of each gate step

**The yardstick.** Since climb batch 11 the gate runs the specification's 130 examples, always the same ones, under the interpreter. Their time says how fast the machine was that day, though the interpreter's own library grew beside them. It lies between 42 and 73 seconds to climb batch 42b, except 84 in 40b, and at 94 and 101 in 42c and 42d. Where I say "by the yardstick", I divide by it.

It is not proof of the machine's speed alone. In 42c the second witness agrees: the unchanged base ran microGPT's three programs in 131 seconds against 87 the day before, 1.5 times (`reviews/batch-42c-review.md`, section 6). In 42d it does not. After that gate the unchanged base took 111 seconds, 1.3 times, where the examples say 1.7. Either the machine got faster during that evening, as the later steps suggest, or something made the interpreter's suites slower. I could not tell which.

**The first suite, `testFast`.**
- 5.7 to 6.9 minutes to climb batch 6b, with 1,420 to 1,550 tests.
- 6.8 to 13.5 minutes from climb batch 7 to 15 (21.8 in 6.5b, under other work), as the compiled tests grew and the checker slowed. The distance stage ran beside it from 7 on.
- 11.7 to 5.7 minutes in one step, between climb batches 15 and 15b, on the same tests: the repair of the checker's tree walker (`a0205c1273`, 2026-10-14). By the yardstick the fall is a third, not a half. It fell again with climb batch 16's repairs.
- About 6 times the yardstick from 16 to 24, 7 to 8 from 25 to 27, 8 to 11 from 28 to 35, 12 to 15 from 35b to 42 (10 in 40b). It follows the count of compiled tests (1,224 to 2,146) and the fifth track, the one library's, which came with climb batch 33 and was the second longest track by 41.
- 13.2 to 18.5 minutes at climb batch 42b: tests moved to the one library's track, which grew from 250 to 892 cases, became the longest, and started last.
- 28.8 and 28.0 minutes at 42c and 42d. The number of tests did not change (3,269, 3,278, 3,299). By the yardstick neither did the time. For 42c this is the machine. For 42d see above.

**`testSystem`, the interpreter's suite.** 1.9 minutes for 384 tests, 5.0 for 1,089 at climb batch 42b. It rises evenly with the tests, from 3 to 5 times the yardstick. It jumps where the yardstick jumps: 8 minutes at 42c and 42d. In 40b it took 4.6 minutes at the first gate and 8.0 at the second, beside other work.

**The distance stage, which runs beside `testFast`.** It came with climb batch 7 at 13 minutes and reached 37 at 13b. The checker's repairs took it to 18 at 15b and to 3.6 at 16. Since then it takes 2 to 4.5, and 6 to 7 at 42c and 42d. Climb batch 42c's new integer types added to it: they made the count stage 1.4 to 1.6 times slower on one host (`reviews/batch-42c-review.md`, section 5).

**The checker's count.** About 40 seconds to climb batch 7R, 2 to 3 minutes to 12, 5.5 at 13 and 14, 9.5 at 15, 1.4 at 16. About 2.7 minutes from 22 to 26, 1 to 2.3 since, 3 to 4 at 42c and 42d.

**The last long step.** To climb batch 35b it was the ladder regression: 85 fixed programs, 3 to 5 minutes, always. From climb batch 36 it is step 7, the interpreter's suite compiled. It follows the length of its list, the machine, and how the list is split over its two queues.
- 15 minutes for 284 listed programs at climb batch 36, 18 to 25 to climb batch 40 but 35 at 39d, 36 at 41, 29 at 42.
- 36 at 42b, when 107 programs moved to the longer queue, 326 to 433 (`evidence/02/list-by-library.tsv`).
- 54 and 64 at 42c's two gates, 59 at 42d, for 465 and 477.
- By the yardstick it went from 20 to 35. The list grew by two thirds, and the longer queue from 163 to 489 programs. So most of the growth since November is the list and its split. Of the jump from 36 to 59 minutes in December the longer queue explains a small part: about 10 % more programs. Each program took about half again as long, on the two slow days.

**The two microGPT checks** are in the commit stage. Under the interpreter 1.1 to 2.5 minutes, 4.2 in 39d, and since climb batch 42 about twice as long on the clock, since each program also runs on the old code. Compiled 2.3 to 4.6 minutes, since climb batch 41. The whole commit stage took 2 to 6 minutes in November and 7 to 15 now.

**The gather** is not a gate step, but it has a curve of its own. 19 to 36 minutes from climb batch 8 to 20. 36 to 68 since climb batch 21, the median 46. The demos came with 21b: 21 to 42 minutes a batch, the median 29 (`demos.tsv`).

**The machine.** From climb batch 30 on the container lands on one of two kinds of processor, 2.10 or 2.30 GHz, and the kind changes with a restart. The name does not tell the speed. Climb batch 42c's landed code ran microGPT's three quick programs in 51, 49 and 35 seconds on 20 December, and the same code, as 42d's base, in 46, 33 and 32 on 22 December, both on "2.10GHz, model 207" (the `microgpt-walk` lines of the two summaries). `perf-probes/walk-check-time/REPORT.md` found the same in climb batch 39: every step 1.3 to 1.8 times slower after a restart, also a step that runs none of our code.

## 3. Inside the last three gates

The load is the number of programs that want a processor. Four means full. All readings are in `evidence/05/loads.tsv`: 13 in the three batches.

- **`testFast`, 18, 29 and 28 minutes.** At the start four test processes and the distance stage run together. In 42d that lasted 4 minutes. After 14 minutes only the one library's track was left, and it ran alone for another 14. In 42c alone for 15, in 42b for 7. Just after it ended, 42c's load was 2.2. It waited for one process that works through its tests in a row. The track had also waited 3.8 minutes for a place, since it stands last of five in `build.xml` and four run at once.
- **`testSystem`, 5, 8 and 8 minutes.** Four processes from start to end, 402 to 488 seconds each in 42c and 42d. It uses about 2.7 processors. This is the one step that nearly fills the machine.
- **The specification's examples and the atomic runs, 3 to 4 minutes together.** One process.
- **Step 7, 36, 64 and 59 minutes.** Load 2.2 to 2.8 in five readings, and 1.4 in one while it still built the library. In 42d it built the library for 8 minutes, while the short queue finished in one. Then 489 programs in a row took 51: 40 to compile, 9 to run, 2 for the driver. One process uses 1.6 to 1.8 processors. Free memory 13.5 GB.
- **The count, 2, 4 and 3 minutes.** Alone by rule. It uses 1.6 processors (42b: 105.8 s on the clock, 170.4 s of processor).
- **The agent between the steps:** 2 to 4 minutes in each gate, in no step.
- **The review** ended 1 to 2 minutes after the gate, since it waits for step 7's new programs (`03-around-the-gate.md`).

So the machine was close to full for the first minutes of `testFast` and for `testSystem`. The rest was one process.

The gate's work, spread over four processors with no loss, would need about 32 to 37 minutes in 42b, 52 to 59 in 42c's second gate, and 49 to 57 in 42d (`floor.py`). This is an estimate. It rests on the processors that each command uses, half of them measured. No order of the steps can beat it on that machine.

## 4. The crucial changes, what they promised, and what followed

- **One gate for a whole batch**, 2026-09-18 (`coordinator/batched-climb-plan.md`, section 9). Promised: 582 seconds for each gate not run, and eight rungs in "about two hours against 8h37m". Shown: the gate's part held. The two hours did not. The serial climb took 65 minutes a rung. Climb batches 2 to 8 took about 145 minutes a rung, 9 to 15 about 76, 24 to 35b about 54. The new stages cost more than the gates that they saved, until batches grew. `coordinator/repair-batch-review.md`, section 8, says so for two rungs.
- **The review beside the gate**, 2026-09-19 (`a0fcf0a966`). Promised: 14.7 minutes a batch. Shown: that, until climb batch 36. The reviews take 15 to 30 minutes and ended before the gate or a few minutes after it.
- **The distance stage in the gate**, 2026-09-27 (`d97e1f54a6`). No time promised. It ran as long as both suites, beside them. `testFast` went from 5.8 and 6.1 minutes to 6.8 and 7.8. Load or tests: not separated.
- **One base build for all worktrees, and no second gate for a repair that the gate does not read**, 2026-10-02 (`c5d3bd401a`). Promised: 2 to 3 seconds in place of a build of 145 (`coordinator/build-cache-exploration.md`). Shown: the workers' minutes did not fall, 85 a rung before and 84 and 80 after. Nobody measured the time saved, here or for the build work six days later (`coordinator/process-engineering/measures-judgement.md`, section 2.4: "Not measured."). The second half of the change shows clearly. To climb batch 8, 11 of 15 batches ran the whole gate twice or more. After it, 6 of 52 did because of a repair (18, 31, 35, 38, 40b, 42c), and in ten a repair on the merged tree needed no new gate.
- **The redesign**, 2026-10-08 (`e020159857`). Promised: "Wall time should stay about 5 h". It aimed at tokens. Shown: 4.4 to 5 hours for 11, 12, 14 and 15, 6.4 for 13. The checks of a rung went from 90, 46 and 48 minutes to 25 to 40.
- **The checker's repairs**, 2026-10-10, 14 and 16 (`3c67d5204b`, `a0205c1273`, climb batch 16). Promised for the second: the count from 911 to 352 seconds. Shown: 571 to 325 at the gate, then 83. The whole gate went from 38 minutes to 19 in the gate of 15b, and to 20 to 24 after it. The largest saving on record in the gate. The first came because the count met its limit of 900 seconds. The others follow the curator's word that the checker's speed comes right after its correctness (P-148).
- **The demos in the gather**, from climb batch 21b, 2026-10-23, and in the skill since `98c104b307`. No time written. The skill's source map says "a long run in the background, no time". Shown: about 29 minutes in each of 39 batches since, about 19 hours in all.
- **Step 7 in place of the ladder**, 2026-11-24 (`0308671be8`). Promised: "it adds about 4 minutes to the gate" (`tools/suite-compiled/README.md`), measured at 8 min 19 s for 197 programs. Shown: 15 minutes the same morning, since changes of the same batch let about 85 more programs pass. The gate went from 22 minutes to 33, 53, 47 and 48 in the next four batches, 36b to 37b on a slower machine. The refused ways were priced for 227 programs and never priced again.
- **The compiled microGPT check, and the base beside the walk check**, 2026-12-12 (`7e315dfe7e`, `3cf70eb5ee`). Measured before: 149 s for the first. Shown: 136 to 276 s, and about 2 minutes more for the second.
- **The number of agents**, 2026-12-20 and 21. The tool went from two to eight by itself, and no rung finished in 2 h 22 min. Then two lanes, then four for the eleven checkers. Those took 312 minutes for 1,157 agent-minutes, 3.7 at once. The replay in `parallel-lanes-2026-12-22.md` gives 497 to 821 minutes for workers in four lanes against 671 in two. No run has shown it.
- **No whole suite in a rung, and no repeated tests in the gather**, 2026-12-22 (`0e0d126e3e`, `d63af182e9`). Named: about 7 minutes for the second. No batch has landed with them. The longest track first (`80d2a9b806`, 225 seconds named) was taken back the same night, to wait for this study (`2268fffcaa`, `06-first-changes-held.md`).

## 5. The last five batches: which waits were true

Method. Each minute from the launch to the push gets one class, by script (`waits.py`), from the agents' starts and ends. Minutes for climb batches 41, 42, 42b, 42c and 42d, in this order:

- **Nobody at work:** 0, 2, 0, 0, 1,554. In 42d the run was held for the weekly limit, at the curator's word.
- **An agent that could start waited for a free place:** 412, 419, 469, 762, 909.
- **A true wait in the first half**, for the last workers and checks, with nobody queued: 37, 6, 10, 20, 39.
- **The merge and its build**, which the gate needs: 14, 19, 16, 22, 18.
- **The rest of the gather**, tests, demos and record: 30, 34, 31, 46, 36.
- **The first gate, with the review:** 67, 56, 69, 105, 106.
- **The answer to a red gate or a blocking review:** 0, 14, 0, 126, 0. In 42c 112 of the 126 were a second whole gate after a repair of four lines.
- **The commit stage to the push:** 6, 6, 6, 12, 9.

Taken together:
- **True dependency:** 51, 39, 26, 168 and 57 minutes. Sure to a minute or two, by the definition above. In 42c the second gate counts as true, though its review says that about 40 minutes would have been enough.
- **Only the order of the stages:** about 70, 67, 71, 112 and 98 minutes: the rest of the gather, the commit stage, and the gate less the estimate of section 3. The first two parts are measured. The gate's part, about 27 to 55 minutes, is an estimate, good to about 5 minutes either way. 42c's second gate holds about 55 more.
- **A full machine:** about 33, 29, 34, 50 and 53 minutes of the gate, by the same estimate. In the first half the machine was full only under eight agents.
- **The number of places:** the second line of the list. How much of it more places would win is not settled. Two agents used 2.0 to 2.9 of the 4 processors (`parallel-lanes-2026-12-22.md`). By that, 28 to 50 % of those minutes at best, and less where memory runs out first. This is the least sure figure here.

## The constraints that the times put on a design

### 1. The first half is as long as its agents' minutes divided by the places. Soft; its limit is memory, hard.
- **Today.** Four places, `args.lanes` else 4: `coordinator/climb-batch-workflow.js:427`, `:2260-2275`.
- **Why.** The tool gave two until 19 December. Then it gave eight, and the script took the number over (`4287802c34`). Four is the curator's word: "8 was too much, and we found earlier 2 was too small on a 4-core machine" (2026-12-21 10:27 UTC, `evidence/04/2026-12-20-eight-agents.md`).
- **Does it hold?** Yes. The shell's programs share 13.35 GB, and a checker or library build takes up to 4.
- **If broken.** Killed programs, lost work, times two to four times longer.

### 2. The gate cannot be shorter than its work over four processors. Hard.
- Section 3: about 50 to 57 minutes for 42d's gate, about 26 to 37 for those of 41 to 42b on faster machines. A step moved beside another makes both slower once four processors are busy. Then a time limit can be met: step 7 stops a compile at 120 seconds, and one took 108 at 42c (`02-the-gate.md` and `06-first-changes-held.md` have this).

### 3. The gate waits for the merged build and nothing else of the gather. The rest is order.
- The build stood 14 to 22 minutes after the gather's start, and the gate started 30 to 46 minutes later. `03-around-the-gate.md` gives what else ties them.

### 4. The demos set the length of the gather. Soft.
- **Today.** Once, on the merged tree, by the gather: `climb-batch-workflow.js:1140`.
- **Why there.** Nothing else runs them, and they caught two real faults (`03-around-the-gate.md`). No reason for one at a time was written. A driver for two at a time exists since `52caefb6c8`.

### 5. In both long steps one queue in one process sets the time. Soft.
- `testFast`'s one-library track (`build.xml:1321`) and step 7's longer queue (`tools/suite-compiled/run.sh:102`). Their minutes grow with each test that moves to the one library, and the switch-over will move the rest.

### 6. A stage added without a price grows unseen. Soft.
- The demos had no price. Step 7 had one, for 197 programs, and nobody priced it again at 477. The checker's stages had a figure in the record at every landing (F-240). Its rise at climb batch 13 was seen, and repaired within a week.

### 7. A time compares only with one taken on the same machine, close to it. Hard for every claim of a saving.
- The processor's name is not enough (section 2). A count of processor seconds, or two runs in turn, is. P-206 asks for no quiet machine.

### 8. Work outside the batch takes the batch's processors. Hard while nothing orders the two.
- `nice` does not help (`evidence/00-start/nice-between-commands.md`). Climb batch 40b shows the price: 29 minutes became 125.

### 9. The commit stage's checks hold nothing back, and the push waits for them. Order only.
- 4 to 8 minutes. The walk check runs alone, and the compiled one after it (P-30; `climb-batch-workflow.js:1938-1943`).

### 10. The count alone after step 7. Leftover.
- 1.5 to 4 minutes. `climb-batch-workflow.js:1358` gives the recorded seconds as the reason. `02-the-gate.md` shows that the rule behind it is gone from the skill.

## What I looked for and did not find

- A written time for the demos before they became a rule: not in the commits of 20 to 31 October to the skill, the script and the manual, nor in the skill's source map.
- A run in which the order of the workers changed the length of the first half by more than a few minutes. `process-decisions-review-1.md` and `climb-batch-3-cost.md` had found the same.
- A trend in the workers' minutes for a rung after the shared base build.
- Processor seconds for `testFast`, for step 7 or for a whole gate. Nobody has recorded them.
- Any recording of load or memory over a whole gate. The loop that `parallel-lanes-2026-12-22.md` proposes was not used.

Where my figures differ from an earlier study's: nowhere by more than a minute. Climb batch 42d agrees with `evidence/00-start/tail-of-climb-batch-42d.md`. Its floor of "about 60 minutes" for the gate is mine of 49 to 57.

## Questions that only a measurement would settle

1. **What does each step cost in processor time?** Run the next gate's steps under `time`, and write the user and system seconds into the summary. No extra run. It turns the estimate of section 3 into a figure.
2. **What did the machine do, minute by minute?** One background line in the next gate that writes the load and the memory in use every 30 seconds.
3. **Do three or four places shorten the first half for workers?** The next batch answers it, if its agent-minutes, its killed programs and the machine are written beside two earlier ones.
4. **How much slower does step 7 run beside another suite?** Step 7's list cut to 40 programs, once alone and once beside `testSystem`'s four processes, in one session.
5. **How fast is today's machine?** The specification's 130 examples at the launch, about a minute. With it, a planned length could be corrected before the run and not after it.
