# What the next climb should take up, 17 to 19 September

## The days, before the account was opened

**The method.** On 17 September the curator asked whether the interpreter's fine-grained tests could be reused for the compiled path (53c72a65-5fc3). The coordinator proposed the "ladder": push 381 interpreter tests and 29 library tests through `fortress compile` and `fortress run`, note the phase each reaches and the first missing name, and add the names in the order of the files they stop (b9af4ec9-2242). The curator said to start (f53550b6-c56d). The first run gave 59 passes of 410. That same night the coordinator noted that one missing name was not the largest obstacle, but the cascade through imported library interfaces, and that this spoke for making the interpreter's library compile instead of adding names one by one (a78295ab-ce66). It was recorded as evidence and not put as a question.

**The first climb.** Eight rungs ran one after the other and raised the passes from 59 to 81. The ranking then pointed at the arrays, whose representation was a decision kept for the curator (90911a77-cd95).

**Side by side.** The curator asked whether the rungs must run in sequence (e0b259e8-71fb). Only one of the eight depended on another. What serialized them was the full test run in each rung, so the gain lay in one gate for several rungs (cf91b029-f9ce, 2af0e7ff-6f4f). An attacker of that plan found no merge conflict in the source, but conflicts in the record files, cold caches in each worktree and a limit of two agents at a time (48e16ab3-3f0b).

**The question of this topic.** At 17:15 the curator asked what would realistically be in the next climb, whether parallel work was misguided, and whether some design had to come first (02cb2cd0-1f5e). Three surveys and a synthesis answered (`explorations/coordinator/next-climb.md`, commit 18e4b0c51; told in 2b0b906b-e380):

- 104 of the 303 tests that did not pass waited on the array representation, on `nat` parameters or on the generator tower. All fourteen rungs free of these decisions together moved 38 files, mostly by one phase.
- The small rungs were independent because they were small. The ones that mattered were coupled and could not be cut into parallel rungs.
- The count by first missing name misled. Of 26 files stopping on `ImmutableArray`, only 2 lacked that name alone. `Maybe` stopped 2 files first but was missing in 59 of 139.
- No new pass of the first climb came from adding a missing name.
- Its advice was to run one such batch at most, and to write the design sketch for the arrays. `nat` checking could start at once.

The curator did not answer this. In the same hour the reviews of the eight rungs came in, and the talk went to the two that needed repair (43f804b0-7136, cf4a3e5f-8f79). The curator asked there whether targets were chosen by counting; the coordinator said yes, with the count overstated (40d8d003-7440). The repairs became the trial of the parallel machinery and landed on 19 September (0a5f65ad-66ee).

**Batch 1.** On 19 September the curator left the choice of the next targets to the coordinator (f6432d59-ab0c). It changed the measure: not files unblocked, but how often the two microGPT programs use a name: `MOD` 32, `exp` 8, `log` 7, `round` 3 (ab6d01a4-083d, `CLIMB-BATCH-1.md`). `Maybe` stayed for its cascade, and the timing functions for likely passes. The array sketch stood in the last sentence of that long message. The batch landed: 81 to 85 passes, 15 agents, about three hours. `Maybe` cleared no file. The four rungs ran as four waves, with one agent alone for 55% of the time (3b6e5bbd-0962).

**What it did for microGPT.** Nothing visible. The baseline of the afternoon compiled all eighteen files of the two programs. Every one stopped in the first phase after parsing, on `Array`, `Vector`, `ImmutableArray` or `Char` (5e110840-2224, commit cb55877df).

**Batch 2 and the turn to arrays.** The list of open decisions for batch 2 was unreadable to the curator (bdae94ab-f609). Put as three yes-or-no questions, it said plainly that arrays were the wall and that the batch would not move microGPT (92e1e4d1-6085). The curator said yes to the array design (a9ed8f2a-9398) and then ruled: arrays are `double[]`, and `nat` sizes are not sidestepped (39557e32-042d). In batch 2 the integer conversions had been promised as clearing seven files; checked one by one, it was one (ac9acbde-8c34). The coordinator still advised the batch, as a trial of the rewritten machinery. It started on 20 September with an expected gain of no pass (efe8ea10-b9ed).

**Afterwards.** On 20 September the curator asked whether they had climbed a local minimum. The coordinator said yes: the pass count was easy to measure, the survey of the 17th had already said so, and most names of the two batches went into a library that one library for both paths would delete. The fixes in the code generator stayed useful (a8f646c0-386d and the answer 36c9422f-e9d4).

**For whoever takes this over.** Before a batch, ask what the measuring program stops on, and whether the batch touches it. Count a name only where it is the only one missing. If the large pieces wait on a decision, put this decision first and alone before the curator, instead of filling the time with what can be done without it.

## The account held against the days

Read: `09-17-climb-targets-by-count.yaml`. I did not read the neighbouring accounts, so "missing" means missing in this file.

**1. It ends too early, and so gives a decided question as open.** Its days run to 19 September, but its story stops with the full ladder run at 16:26. Under `open` stands "How arrays are stored", with the sketch "not written yet" when batch 1 landed. Both were settled the same evening. The design was written at 18:24 (c227cbe55, told in 6dcbbaf0-1e01). At 18:32 the curator ruled that arrays are `double[]` and that sizes in types are not sidestepped (39557e32-042d, recorded in ccd5fed01). The trial that the account still asks for, whether the class loader can choose the storage by type, was answered too: stamping out a generic type only renames, so no generic instance can hold a `double[]` (6dcbbaf0-1e01). Somebody who was not there would take the question to the curator again. Somebody who was there misses the turn to which these days led.

**2. It offers as method a step that failed in the same way.** Method 3 says to measure by the goal, and does so by counting how often microGPT uses each name. By that count `MOD` and `exp` came first. But all eighteen files stop before the checker, on the array names, so no use of `MOD` could move them. The survey had said on the 17th that the free rungs do not lead there. The account reports the result under `worked` and does not connect it with the method. A reader with the like work would copy the count of uses. The better question is where the measuring program stops now, and whether the rung touches that place. Compiling the eighteen files answers it; that was done only after batch 1.

**3. It leaves out what the survey advised and what became of it.** The survey said: at most one batch of small rungs, "not a climb of batches", and before anything else a choice between more small rungs and the array sketch (`next-climb.md`, sections 0 and 2). The coordinator put this to the curator at the end of a long message (2b0b906b-e380), got no answer because the repairs took over, named it again in the last sentence of another long message (ab6d01a4-083d), and prepared a second small batch. Only after the curator's complaint about jargon (bdae94ab-f609) did it stand as one plain question (92e1e4d1-6085), and the yes came nine minutes later (a9ed8f2a-9398). This is the most useful lesson of the days: the right finding was there for two days and did not steer the work. The account tells the finding and not that.

**4. Batch 2 is missing.** It was chosen, briefed and offered on 19 September. The record itself said that microGPT would not move and the pass count would stay at 85. One of its rungs had been announced as clearing seven files and cleared one when each was checked (ac9acbde-8c34), which is the account's own subject, a wrong count, happening again. It was still advised, as a trial of the rewritten machinery. On 20 September the coordinator called the climb a local minimum (36c9422f-e9d4). That lies a day outside the account's dates, but one sentence on it would tell the reader how the choice was judged.

**5. `Char` does not wait for the decision about arrays.** The account passes this on as "the coordinator's reading" and lets it stand. The survey already said that `Char` is free of that decision and has a naming question of its own. An hour after the message that the account cites, the list for batch 2 added that the five files contain no `Char` themselves; the name comes in through an imported interface of the interpreter's library (ab7cc0da-d260, item 4; `batch-2-open-decisions.md`, A4). This also shows that the array types alone would not have freed the two programs.

**6. Side by side: the principle is there, the experience is not.** The account says rightly that small rungs are independent because they are small. It does not say what building side by side brought: four rungs in batch 1 ran as four waves, because two agents run at a time and a free slot went to the next worker, and one agent ran alone for 55% of the time (3b6e5bbd-0962). Nor does it say that the gain lies in one full test run for several rungs. If the account of the one gate per batch tells this, a pointer to it is enough.

**7. Small faults.** The commit given for the full run of 19 September, 44a1db973c, holds only the parallelism corrections and three lines of facts. The run is cb55877df6. The two test programs that lacked only `Nothing` did fail, but the full run shows that both reached the next phase, the type check. "Still failed" hides this.

**What it has better than my page.** It explains why the ranking misled, precisely enough to repeat the recount: every undefined name, and a rung credited only if it covers all of them and no other error is left. It says that the compiler's output was already on disk. It tells the check of the ten unrepaired faults against the two programs, which I left out, and why `Maybe` cleared nothing. The other numbers that I checked against the survey, the batch record and the full run are right: 26 and 2, 20 and none, 2 and 59, 139, 303, 104, 14 and 38, 59, 81 and 85.

## Verdict

**Would somebody who was there find the days again?** The first half, yes: the ranking, the recount, batch 1 and its result. The second half, no. The unreadable list, the three plain questions, the ruling on arrays and batch 2 are missing, and with them the end of the story.

**What would somebody with the like work do differently because of it?** They would count all missing names instead of the first one, and sort the rungs by what stands behind them. Both are real gains. But they would also trust a count of uses as the measure of the goal, take the storage of arrays for undecided, and not learn to bring the blocking decision to the curator alone and early.

**Grade: 3.** What it tells is mostly right and clearly explained. It needs a new `open`, a correction of method 3, and an ending.

**What in its build brought this about.** The account is cut around one fault, the wrong count, and its fields run from fault to cause to remedy. So the recount and the count of uses had to appear as the remedy, and the story ends where the remedy was tried. That the remedy fell short, and that the finding was not acted on, has no field of its own. `open` was filled from messages of the 17th and of midday on the 19th, and not checked against the last hours of the days it names.
