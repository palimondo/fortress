<!-- Every time since August 2026 that the climb batch workflow itself failed, not a rung's code: what happened, how long it took to be seen, the guard that came of it, which guards answer no event, what came back, what was tried before to run more at once, and which tests depend on load; 2026-12-23, for the study before the workflow's redesign. -->

# What went wrong, and the guards that came of it

Read on 2026-12-23 from the record, the reviews, git and the transcripts, on `main` at 2575c16bec. Nothing was built or run. "The script" is `explorations/coordinator/climb-batch-workflow.js`, "the manual" is `climb-batch-workflow.md` beside it, "the skill" is `fortress-repo` unless another is named. "Step 7" is the gate's longest step, which compiles and runs the interpreter's test programs. "Evidence:" names files in `evidence/04/`, which hold the quotes, the times and the commits. Batches are climb batches.

## In short

**Running things side by side has failed in five ways. Each has its own cause and needs its own guard.**

1. **Memory ran out.** All commands together may use 13.35 GiB, and one of our large Java programs takes up to 4 GB. On 20 December eight agents worked at once. The system killed at least 18 programs, and in 2 hours 22 minutes no rung finished. What counts is the number of large programs, not the number of agents.
2. **Two programs used one folder of compiled results.** Nothing locks that folder. One program can empty it, or leave something in it that changes another's verdict. Almost all of these cases were silent.
3. **Two writers worked in the main tree.** Three times the coordinator's commits crossed a running landing. Once they pushed a rung's library change 31 minutes before the gate had passed it.
4. **A time limit was reached because the machine was busy.** A slow program then counts as a failed one.
5. **A kill or a stop took more than it was meant to.** One agent killed another's programs by their name. A restart of the machine throws away a step that writes its result only at its end.

**What this means for work side by side**

- The two large test suites cannot run together as they are built. Both delete the same two folders. No accident is on record; nobody has tried.
- The stages that measure (the checker count, the distance to the switch-over) and step 7 have folders of their own. By their folders they can run beside anything that does not rebuild the tree. Memory and time limits hold them.
- In step 7 no program is meant to need the one before it. Programs that run at once each need a folder of their own.
- The gate reads nothing of the record: not the ledger, not FACTS, not the reports.

**Two guards do not do what we thought.** Work beside a batch ran at the lowest priority, to spare the batch. On this machine that spares nothing: the system divides the processors by command, not by priority. And the checker count waits for step 7 only to keep its seconds clean, for a rule that the skill has since dropped and that the curator called folklore.

**What came back.** A guard that a tool enforces has not failed again. A guard that is only a sentence has: the waits that cost a whole context came back in eight later batches, programs beside timed stages in seven, commits under a landing in three.

**A test that "fails only under load" was not one.** It was written down so in batch 33 and left. In batch 42c it turned a gate red on a quiet machine. The cause was the order in which the thread pool hands out tasks.

## The constraints

Each has: today, why, whether the reason holds, what breaks, and its kind. Hard: it cannot be otherwise as things are built. Soft: a cost or a risk to weigh. Leftover: the reason is gone.

### 1. The large Java programs that run at once must fit in 13.35 GiB

- **Today.** The script holds the rungs' work to `args.lanes`, else 4 (`:427`, `:2263-2281`). The `coordinator` skill says 3 for a run with rung workers and 4 for skeptics only (`delegating.md:102`). Nothing counts the programs themselves. In the gate, the large pairs are the distance beside `testFast` (`:1332`) and step 7's two libraries.
- **Why.** Batch 42d's first launch, 2026-12-20 22:33 to 00:55 UTC. The tool that runs the script started eight agents, where it had held 74 runs to two; the script set no number. The guards are 4287802c34 and 6f3d58c5d9, the second at the curator's word: "8 was too much, and we found earlier 2 was too small on a 4-core machine". One such kill was seen with two agents, in batch 2. Evidence: `2026-12-20-eight-agents.md`, `killed-compile-exit-zero.md`; the measurements are in `process-engineering/parallel-lanes-2026-12-22.md`.
- **Holds?** Yes. The count, the distance and the build of the one library each start with `-Xmx4g` and reach about 4 GB. The programs that a track of `testFast` starts get `-Xmx4g` too (`build.xml:1269`). Eleven skeptics in four lanes ran without a kill on 12-22. Three or four rung workers have never been tried.
- **If broken.** A killed stage shows as `rc=137`, a table with no total, or a missing jar. The distance is never red, so its loss is a lost result and not a red gate. In step 7 a compile that the kernel killed is called "compile timed out", a red line with a false reason (`judge.py:104-109`; report 06, section 1, point 7). A loop of commands can still end with 0.
- **Kind.** Hard. The number 4 is soft.

### 2. The processors are shared by command, and `nice` changes nothing between two agents

- **Today.** `session.md:48`: a run beside a batch goes under `nice -n 19`, with one JVM command at a time and 6 GB free.
- **Why.** f78a45dde5, 2026-10-16, after the curator asked whether the machine was idle. No event led to it.
- **Holds?** Not the `nice`. Measured on 2026-12-23: the kernel gives each Bash call an equal share first (`evidence/00-start/nice-between-commands.md`). The same setting stood on 2026-12-14 08:15 UTC, on an earlier start of the machine. The other two halves of the rule do not rest on it and stand. Evidence: `nice-was-no-guard.md`.
- **What this changes in the record.** Batch 16's review wrote that the probes at nice 19 "cost a timed run less than the load average they add". That is not so. The same excuse stands behind runs beside batches 19, 40 and 41. No verdict rests on it, only seconds.
- **If the guard is trusted.** A worker's one command beside a full gate takes as much of the processors as `testFast` with its five programs, if that is one command too. That follows from the kernel's rule; it was not measured on a gate.
- **Kind.** The `nice` is a leftover. That commands share evenly is hard, unless a command lowers its own session.

### 3. `testFast`, `testSystem` and `testSpecData` never at once in one tree

- **Today.** Script `:1337`, "never both at once"; manual `:264`; `tests-running.md:39`.
- **Why.** Each of the first two deletes the whole of `ProjectFortress/test-caches` at its start (`build.xml:1287`, `:1544`), and all three delete `ProjectFortress/test-tmp` at their end (`:1325`, `:1551`, and in `:1473-1498`). Named on 2026-08-21, when the tracks were made. No accident is on record. Evidence: `2026-08-21-suites-share-folders.md`.
- **Holds?** Yes, by the build file of today. The second reason of September, that both fill four cores, holds less: `testFast` now ends with one track alone for many minutes (report 05 has the times).
- **If broken.** The second suite empties the caches under the first: red lines of missing files. The shared temporary folder does the same to a run that has just made its parser.
- **Kind.** Hard as built. What binds is two folder names, not the tests.

### 4. One writer for each caches folder

- **Today.** Each worktree, each stage that measures, each track and each shard has its own (`build.xml:1244-1281`, `:1509-1537`).
- **Why.** The cache code has no lock, and writes an entry in place. A run killed while it writes leaves half an entry, which counts as valid and stops every later run (R-1616, open). Evidence: `what-one-stage-leaves-in-the-caches.md`.
- **Holds?** Yes. Two writers at once in one folder were never tried on purpose; that entries can mix is read from the code.
- **If broken.** "bug! Error reading node type", with no file named, for every later run; or another program's jar runs (R-1612).
- **Kind.** Hard.

### 5. Nobody else compiles in the main tree's caches while the gate runs

- **Today.** The gate copies `default_repository/caches` for step 7 "before anything else compiles into the caches" (`:1336`). `testSpecData` and the atomic runs (`:1283-1310`) then use that folder itself. The review is told that the gate runs beside it (`:1199-1204`), but not to keep out of that folder.
- **Why.** Batch 28: a jar of the gather's test was in the copy that the gate took. Batch 29: the review ran three programs in the gate's caches. No verdict changed. One can: R-1130 did that in step 7's trial, and R-1576, R-1540 and R-1604, open, are of the same kind.
- **Holds?** Yes. The private folder that batch 28's review asked for was never built, and report 07 found eleven jars of tests in the copy of batch 42d (its constraint 6). Since d63af182e9 the gather runs no rung's test, so that road is nearly closed. The review's is open.
- **If broken.** Nothing shows, or one program changes its verdict for no reason in the batch.
- **Kind.** Hard for whoever writes there. A run with a private caches folder is free of it.

### 6. No build in a tree while a stage reads that tree's build

- **Today.** The gate builds once, at step 2, and starts the distance only then (`:1332`). Every suite's target builds first.
- **Why.** Batch 6.5: a probe's distance stage in the main tree "was stopped when the gather's commit changed the library and the gate rebuilt the tree". Evidence: `main-tree-commits-beside-the-gather.md`.
- **Holds?** Yes. On an unchanged tree a second build compiles nothing and keeps the caches, by their stamp (4e0f344216). With a changed source it empties them beside whatever runs.
- **If broken.** A stage dies, or a table mixes two states of the library, with no sign.
- **Kind.** Hard.

### 7. From the gather's start to the push, one writer of code in the main tree

- **Today.** `coordinator` skill, `batch.md:96`. The gather looks at `git status` once, at its start (`:1116`). A held `index.lock` is tried again (`:1070`).
- **Why.** Batch 20: the coordinator's boot note took the gather's staged patch and pushed it. Again in batches 27, 30 and 40. The ban was made as wide as the whole run on 10-20, and the curator cut it to its present width on 11-07: "Just let it write. It was never a problem ... Simplify the thing as it was before." Evidence: `2026-10-20-gathers-index-in-a-boot-note.md`, `main-tree-commits-beside-the-gather.md`.
- **Holds?** Yes. The index and the branch are one for all. The review commits beside the gate, by named paths, with no trouble on record.
- **If broken.** Ungated code on `origin/main`, or a commit that holds another's edit. Nothing turns red; reviews found all but one.
- **Kind.** Hard for two agents that stage and commit code. Soft for two that commit different files, each in one command that names its paths.

### 8. The tree that the gate reads does not change under it

- **Today.** The review keeps its corrections inside `explorations/`; another path makes the gate stale and it runs again (`:1199-1204`, manual `:228`). Paths that no stage reads are set apart.
- **Why.** Batch 8: a second whole gate for one sentence of the specification, 24 minutes; then c5d3bd401a. Evidence: `whole-stages-run-again.md`.
- **Holds?** Yes. Some files under `explorations/` are read too: step 7's list and tools, the last landed tables, the tools of the count and the distance.
- **If broken.** A green gate of a tree that is not the one that lands: a false green.
- **Kind.** Hard.

### 9. In step 7 every program starts from the clean copy

- **Today.** The driver goes back to the clean copy after every file (`tools/suite-compiled/run.sh:86`). Each library has its own caches folder and temporary folder.
- **Why.** 2026-11-24: `OverloadSingleParamUnbounded` passed or failed by what ran before it (R-1130); 0308671be8.
- **Holds?** Yes. R-1130 no longer shows, but its cure was never traced (report 07). The return to the clean copy deletes what a program added and does not restore what it changed (report 06, section 1, point 5).
- **If broken.** A verdict that depends on the order: a red or a green that nobody can repeat.
- **Kind.** Hard. Its other side is a freedom: with a folder each, neither the order of the programs nor their company should matter.

### 10. A time limit judges the program only while the machine is about as free as when the limit was set

- **Today.** Step 7: 120 s a compile, 60 s a run, 900 s for the library's build (`run-subset.sh:37-38`, `run.sh:97`), no second try. The count: 900 s. The distance: 5,400 s. The atomic runs: 300 s a compile and 120 s a run, with one second try.
- **Why.** The limits date from the ladder climb, 2026-09-17, and a0fcf0a966. No event asked for their numbers. The danger is known from R-532, a test of 146 to 581 s by the load, and from batch 42d, where no library build of step 7's tool finished. Evidence: `time-limits-met-under-load.md`.
- **Holds?** Yes, and at one place the margin is thin. `RationalTest` compiled in 108 s and 78 s at the last two gates, of 120. The next took 53 and 40. The library's build took 499 and 478 s, of 900. Evidence: `step7-margins.txt`. At batch 40b's second gate step 7 took two hours at a load of 15 to 18, and passed.
- **If broken.** A red line. If the library's build is cut, all of the nearly 500 programs under it are MISSING, red.
- **Kind.** That a timeout is red is hard. The numbers are soft.

### 11. A result must outlive the agent that waits for it

- **Today.** Every long command runs under `nohup`, writes its log and ends it with `EXIT=`. The next agent takes over a finished or running step (`:2071`, `:2073-2190`).
- **Why.** Verdicts lost to `tail`, to a chain whose last command alone was logged, and to stops. The platform stops the session after 13 hours at most, and at other times (`evidence/03/stops.txt`). Evidence: `shell-lines-that-lost-a-verdict.md`.
- **Holds?** Yes. In batch 42 a suite outlived the stop and was taken over whole. A restart of the machine kills it all the same: in 38b 8.5 minutes of step 7 were lost, since `judge.py` writes only at the end. That step now takes about an hour, and nothing was changed.
- **If broken.** A lost result and a stage run again. One hole can cost hours: after a commit under `Specification/`, the next agent trusts no older log (report 06, section 1, point 4).
- **Kind.** Hard.

### 12. A table is compared with the last landed one, found by the commit that added it

- **Today.** `tools/gate-functions.sh:92-125`; the suites' counts are compared by sums over tracks and shards (`:67-90`).
- **Why.** Both gates of batch 38 compared with batch 10's table, and only the review saw it. Batch 2 was red by the arithmetic of shards alone. Evidence: `wrong-comparands.md`, `shell-lines-that-lost-a-verdict.md`.
- **Holds?** Yes. Any new split of a suite, or a stage that writes to another folder, meets this again.
- **If broken.** A false "fewer tests than before", or a loss that reads as a gain.
- **Kind.** Hard.

### 13. New tests run in the company in which the gate runs them

- **Today.** The new tests of one folder in one JVM (`tests-running.md:150`, manual `:316`).
- **Why.** Batches 6.5 and 31: a test passed alone and failed in the suite. Batches 35 and 39b: the hash order of one JVM decided. Evidence: `tests-that-depend-on-their-company.md`.
- **Holds?** Yes. Those causes are repaired; the class is not closed. R-745, open: two tests fail when the whole of `tests/` runs in one JVM at four threads. The four shards hide it.
- **If broken.** Another cut of a suite can turn a test red, or hide a defect, with no edit of code.
- **Kind.** Soft: any cut is allowed, but its first run can show old defects.

### 14. After a repair, a stage runs again only if it reads what changed

- **Today.** The tables of the script (`:1424-1447`) and the manual, `:238-253`.
- **Why.** Gates that ran whole for little, 20 to 54 minutes each. Evidence: `whole-stages-run-again.md`.
- **Holds?** Yes. One finding is not built: in batch 42c the repair edited walk alone, and step 7, the atomic runs, the count and the distance, which "read nothing of walk", ran again for about 70 minutes.
- **If broken one way,** time is lost. **The other way,** a false green: the list of what a stage reads must be right.
- **Kind.** Soft for the time, hard for the list.

### 15. A second gate must not take the first one's folders for its own

- **Today.** No line of the script says so. Step 7 takes a library that it finds in its folder, whichever code made it. At batch 42c the second gate's agent moved 17 outputs aside by its own care (report 06, section 1, points 1 to 3).
- **Why.** Not an event yet; found by report 06 on 12-23. It belongs here because it is the fault of batch 38, a stage that measured the old code, waiting to come back.
- **If it comes.** A false green: the repair tested on the library of the code before it.
- **Kind.** Hard, and open.

### 16. Free disk for every tree before the launch

- **Today.** 1.5 GB a rung and 4 GB for the main tree, measured by the first stage (`:453`, `:2200-2235`); 1 GB before the gate; 500 MB inside step 7's driver.
- **Why.** Batch 27: over two hours without disk, 0.42M tokens, one rung landed with no skeptic, and the gate stopped at its own check. Evidence: `2026-11-07-disk-full-batch-27.md`.
- **Holds?** Yes, with a gap: a resumed run reads the disk from its journal. On 12-22 the journal said 26.5 GB and the disk had 9.8. More copies of caches at once take from the same space, about 70 MB for a copy of the one library's.
- **If broken.** "No space left on device", empty transcripts, a journal with a torn line.
- **Kind.** Hard.

### 17. Stop a program by its process id, and only your own

- **Today.** `session.md`, "Stopping processes".
- **Why.** Batch 6.5b: one rung's kill by name took another's two runs. Batch 38b: the coordinator stopped a working run. A sweep of parser folders could do the same. Evidence: `2026-09-29-kill-by-name.md`, `2026-12-07-stop-on-a-false-hang.md`, `2026-10-08-sweep-of-live-parsers.md`.
- **Holds?** Yes. It is a sentence. The gate's sweep by hand under 1 GB free still reaches live folders.
- **If broken.** A run that ends with no `EXIT=` line and no cause.
- **Kind.** Hard.

### 18. Work goes to a pushed branch as it is made

- **Today.** The briefs of the rungs and skeptics; the manual, `:335`.
- **Why.** 2026-09-17: the container was lost with 798K tokens of uncommitted work. Evidence: `2026-09-17-container-lost.md`.
- **Holds?** Yes. The main tree is the exception: from the gather to the commit stage the landing's commits stand on one disk only, since code must not reach `origin/main` before the gate (constraint 7).
- **If broken.** Work is lost.
- **Kind.** Hard.

### 19. The three branches are pushed in one command

- **Today.** `PUSH_COMMAND` (`:1903`).
- **Why.** Batch 33b: the third of three pushes printed a fatal line (594909d625).
- **Holds?** Yes; it has not come back.
- **If broken.** The branch from which a lost container is rebuilt falls behind `main`.
- **Kind.** Hard.

### 20. An agent waits less than 240 seconds at a time, in a message of its own

- **Today.** `session.md`; script `:543`.
- **Why.** After about five minutes the prompt cache is gone, and the next request writes the whole context again. 27 batches paid, 90.6M tokens in all, two thirds of it before 29 September; in 42d it was 20.0M of the 35.26M tokens written. Evidence, counted later the same day over every run: `../08-tokens-and-waits.md`, which corrects the nine batches that `waits-past-the-prompt-cache.md` lists.
- **Holds?** Yes. It costs tokens, not correctness.
- **If broken.** Only the bill shows it. The more stages one waiting agent holds, the more waits it makes.
- **Kind.** Soft, and the dearest of all.

### 21. The checker count waits for step 7, and the compiled microGPT check for the walk check

- **Today.** Script `:1358`: the count "never beside step 7 or another step of yours ... a timing that the record keeps runs with nothing beside it (the skill's records.md, 'Timings and citations')". Script `:1941`: the compiled check "never beside" the walk check.
- **Why.** Batch 36b: the count took 140 s beside step 7 against 66 s before, on two different hosts. No verdict changed. For microGPT, P-30 compares each program's time with its own last run.
- **Holds?** Not for the count. The curator, 2026-12-14 15:42 UTC, called "you need a silent machine" folklore. The skill then dropped the rule that the script still cites, and P-206 says that "no method asks for an idle machine". The count's table is a number of errors, which load cannot change. P-206 names P-30's check as well, so the reason is weaker there too; but its seconds would then be compared across two loads. Evidence: `timed-stages-beside-other-work.md`.
- **If removed.** The count's seconds in F-240 get noisier. Constraint 1 still counts: the count can take 4 GB, step 7's library build 4 GB, each of its programs up to 2 GB.
- **Kind.** Leftover for the count, apart from memory. Soft for microGPT.

### 22. Sentences that no longer hold

- Script `:547`, in every brief: "two agents running at a time". The lanes are four.
- Script `:1350`, on step 7: "about 8 minutes". It took 59 in batch 42d.
- The script's 4 lanes against the skill's 3 for a run with rung workers. A launch that names no number gets 4.
- **Kind.** Leftover.

## Faults that stand open today

- Two gates in one folder (constraint 15), and the logs that a commit under `Specification/` makes old (11): report 06, section 1, points 1, 2 and 4.
- A driver of step 7 that stops among the tried programs leaves the gate green (the same, point 6).
- `junit.sh:25` clears `caches` and not `caches-one`, so batch 41's stale pass can come again (report 07, constraint 13).
- The review may run programs in the caches that the gate uses (constraint 5).
- The gather looks at the tree once (constraint 7).
- The disk reading of a resumed run is the old one (constraint 16).

## The events, in order of time

Each: what happened; how it was seen, and when; the guard. The eleven red gates are sorted by step in `evidence/02/red-gates.md`. Seven of them had, in whole or in part, a cause other than a defect that the batch brought into the code: batches 2, 3, 6.5, 31, 38, 39b and 42c.

- **09-15, before the batches.** 723 parser folders filled the disk. Seen at once. A sweep; the cause removed later. `2026-09-15-disk-parser-folders.md`
- **09-17, ladder climb.** `tail` threw a suite's verdict away three times, 21.7 minutes. Seen at each run's end. `shell-lines-that-lost-a-verdict.md`
- **09-17, first parallel run.** The container lost with four agents' work. Seen at once. `2026-09-17-container-lost.md`
- **09-19, batch 1.** An interrupt killed both rungs. Seen at once. Same file.
- **09-20, batch 2.** A compile killed for memory in a loop that ended with 0. Seen by the missing jar. `killed-compile-exit-zero.md`
- **09-20, batch 2.** A red gate by the arithmetic of shards; a log lost after a `cd`. Seen by the gate's judge. `shell-lines-that-lost-a-verdict.md`
- **09-28, batch 6.5.** A test passed alone and failed in the suite, seen at the gate. A probe in the main tree under the gather, seen when it stopped. `tests-that-depend-on-their-company.md`, `main-tree-commits-beside-the-gather.md`
- **09-29, batch 6.5b.** One rung killed another's runs by name; two time limits met at a load of up to 36. The loss seen in 12 minutes, the cause at the review. `2026-09-29-kill-by-name.md`, `time-limits-met-under-load.md`
- **09-30, batch 7b.** Skeptics stopped by the weekly limit were read as refusals. Seen after the resume. `wrong-comparands.md`
- **10-02, batch 8.** A wait of 289 s, 464K tokens; a whole gate again for one sentence. Seen by the review. `waits-past-the-prompt-cache.md`, `whole-stages-run-again.md`
- **10-03 and 10-08, outside a batch.** A seeded tree and the suites could run old classes. Found by reading, before harm. `what-one-stage-leaves-in-the-caches.md`
- **10-08.** The sweep could delete a live run's parser. Foreseen on 09-17, shown on purpose three weeks later. `2026-10-08-sweep-of-live-parsers.md`
- **10-20, batch 20.** A boot note carried a rung's code to `origin/main` before the gate. Seen in a minute by the gather. `2026-10-20-gathers-index-in-a-boot-note.md`
- **Batches 20, 22c, 24.** Two agents, one scratch file name. Seen by the reviews. `scratch-files-of-one-name.md`
- **11-07, batch 27.** The disk full. Seen by the agents at once, freed after two hours. `2026-11-07-disk-full-batch-27.md`
- **11-08 and 11-09, batches 28 and 29.** Other runs' files in the caches that the gate used. Seen by the reviews; harmless. `what-one-stage-leaves-in-the-caches.md`
- **11-10, batch 30, and 12-10, batch 40.** The coordinator's commits and edits crossed the landing. Seen by the reviews. `main-tree-commits-beside-the-gather.md`
- **11-17, batch 31.** A test that depended on its company; the whole gate again for two test files. Seen at the gate. `tests-that-depend-on-their-company.md`, `whole-stages-run-again.md`
- **Batch 31b.** A skill update under the run made six false items. Seen by the review. 8109b61c63.
- **Batch 33b.** Three pushes, the third with a fatal line. Seen at once.
- **11-23, batch 35.** Nine failures by a tie in the JVM's hash order: a true defect. Seen at the gate; no rung had run that track.
- **11-24.** Step 7's verdict by what ran before. Seen in its trial. `what-one-stage-leaves-in-the-caches.md`
- **Batches 34b and 35b.** A suite deleted jars that another agent needed; the seeding left out a folder. Seen by the agents. Same file.
- **11-29, batch 36b.** The count beside step 7. Seen by the review. `timed-stages-beside-other-work.md`
- **Batches 37b, 38b, 42b.** Step 7 left a program untried with no red line. Seen by the reviews. `wrong-comparands.md`
- **12-07, batch 38.** The wrong comparand twice, seen by the review; a count made stale by its own repair, seen at the gate, 71 minutes. Same file.
- **12-07 and 12-08, batch 38b.** A working run stopped, 0.59M tokens; the container rebuilt; a restart in the middle of step 7. `2026-12-07-stop-on-a-false-hang.md`, `shell-lines-that-lost-a-verdict.md`
- **12-09, batch 39b.** A listed program failed by the draw of a hash order, 48.8 minutes. Seen at the gate. `tests-that-depend-on-their-company.md`
- **12-11, batch 40b.** The coordinator's probes beside the second gate, at the curator's word; step 7 took about 2 hours. Seen at once, and accepted. `timed-stages-beside-other-work.md`
- **12-12, batch 41.** A run passed on a jar left in `caches-one`. Seen by the rung, which had expected a failure. No guard.
- **12-20, batch 42c.** The barrier test, red on a quiet machine. Seen at the gate; 2 h 6 min with the defect beside it. `r-1069-the-barrier.md`
- **12-20, batch 42d.** Eight agents. The agents saw the kills at once and told nobody; the curator asked after 2 hours 43 minutes. `2026-12-20-eight-agents.md`
- **12-20 to 12-22, batch 42d.** 42 lost prompt caches. Seen by the review. `waits-past-the-prompt-cache.md`
- **12-23.** `nice` found to protect nothing, two months after the rule. `nice-was-no-guard.md`
- **The stops** of the session and restarts of the machine, in about half of the batches from 6.5 on, 0.24M to 1.45M tokens each: `evidence/03/stops.txt` and the reviews.

**How they were seen.** The gate turned red for the tests that depend on order, for the stale count and for the shards. The agents met the kills, the full disk and the lost logs. The review after the batch found the rest: the shared caches, the crossed commits, the wrong table, the untried programs, the spoiled seconds. No gate would have shown any of those.

## The guards, and the event that each answers

The sources of each rule are in `evidence/00-start/rules-of-the-workflow.md` and `rules-of-the-gate-and-builds.md`. In brackets is the batch or the date of the event.

- **In the script:** the lanes `:427` (42d); the disk floor `:453` (27); one skill part a call, a wait alone, probes under a limit `:543` (26, 36b); own scratch, about `:566` (24); the look at the tree `:1116` (30); the atomic runs' own lines `:1310` (6.5b, 31); the copies before anything compiles `:1336` (step 7's trial); the copy of the jars `:1337` (34b, then 41's microGPT check); the count after step 7 `:1358` (36b); the stage tables `:1424-1447` (38); one push `:1903` (33b); three tries of an agent `:2006` (6); a limit's words `:2007` (7b); a running command taken over `:2071` (stops).
- **In the runners and the build file:** the clean copy for each program (11-24); private caches and temporary folders (by design in September, and the sweep of 10-08); the count's copy of the checker made at each run, and the last table by the commit that added it (38); sums over shards and tracks (2); the refusal to seed from an unbuilt base (10-03); the stamp on the caches (10-08); the suites' threads and JVM flags pinned (R-640, P-125).
- **In the skills and the manual:** named paths in one commit (20); nothing in the main tree from the gather to the push (20, 30); stop by process id (6.5b); short waits (8 and after); new tests in one JVM (6.5); no whole suite in a rung (7b, 42); no `tail` (09-17).
- **Guards with no event found:** the two suites never at once (a reason in the build file instead); the try again on `index.lock`; one distance a gate and "never a second beside it" (`:1332`); the compiled microGPT check never beside the walk check (`:1941`, by its design); the numbers 1 GB, 500 MB, 120 s, 60 s and 5,400 s; the second try of an atomic run (an answer of 2026-09-19); `nice`, one JVM and 6 GB beside a batch.

## What came back after its guard, and why

- **Waits past the prompt cache:** batch 8, then 13, 25, 26, 28, 31, 35b, 36b, 40, 42b, 42d, 43. To 40 each time in a form that the sentence did not name: a longer sleep, a comparison in the foreground, a program that hung, the model's own time beside the wait. In 42d and 43 the sentence named the form, several waits in one message, and was broken all the same.
- **Programs beside a timed stage:** 16, then 28, 29, 29b, 40, 40b, 41, 42d. The review's brief never got the rule. The reason itself has gone since.
- **Commits in the main tree under a landing:** 20, then 27, 30, 40. The coordinator broke its own rule while keeping its notes. The look that would catch it happens once.
- **Tests that depend on their company:** 6.5, 31, 35, 39b. Not a guard that failed. Each was another defect, and the suite in one JVM is what finds them.
- **The barrier test:** 33, then 42c. The row said "under load", so nobody looked for the cause.
- **Whole suites in rungs:** 7b, 42, 42d. The rule allowed one run for each new state of the code, and there were many states.
- **Step 7 leaving a program out:** 37b, 38b, 42b. Three different holes in one list, each closed after it was met. A fourth is open.
- **Not come back:** the stamp on the caches, the one push, the clean copy, the sums, the last table by its commit, private folders. A tool enforces each.

## Earlier tries to run more at once

- **Four tracks in `testFast`, 2026-08-21** (4b1e500ca9, e0f550094e). 11 minutes to 5:23. It asked for separate caches first. Kept. Tests in threads of one JVM were ruled out, since the harness swaps the standard output of the whole JVM. Four shards in `testSystem` won no time then, and were kept to keep the runs apart.
- **The two suites at once, priced 2026-09-17** (`iteration-cost.md`, D-T5). A floor of 445.9 s against 583, 29 s in practice. Refused for the shared folders and the full cores.
- **One gate for a batch, 2026-09-17** (`batched-climb-plan.md`). 58.2 of 77.6 minutes saved; 111 had been claimed. Kept.
- **Two rungs at a time, 2026-09-18.** Measured: the tool allowed two on four cores. It was the tool's number, not a choice. The first run at two took longer than the serial way, for the three stages that it added at the end (`repair-batch-review.md`, sections 7 to 9). Eight on 12-20 broke memory. Four since.
- **The review beside the gate, 2026-09-19** (a0fcf0a966). 14.7 minutes a batch. Kept. Its price: the gate's caches shared with the review's programs (29, 40), and the rule of the stale gate.
- **The distance beside the suites** (d97e1f54a6). Kept; its seconds are written down as taken under load.
- **Four threads inside the suites, 2026-10-08** (`suites-at-four-threads.md`). Refused in September, then done: no failure, both faster. Kept (P-125).
- **Suites from filled caches, 2026-10-08** (`build-efficiency.md`, 8.1). `CompilerJUTest` 515 to 274 s, `testSystem` 2:21 to 1:11. Refused: an edit of the library could pass on old jars.
- **A lock for all timed runs, 2026-10-16** (6c14730295). Taken back the next day (9a6a922e57), at the curator's word against too much strictness.
- **Step 7's two libraries at once, 2026-11-24.** Kept: 8:19 against about 15 minutes. The jars of `testFast` in place of a second build, 167 s then, were not taken, since that folder also holds the track's own programs (`suite-compiled/README.md`). The two builds have since been compared: every class is the same (`evidence/00-start/compare-library-builds.txt`).
- **The count beside step 7, batch 36b.** Taken back the same day, for its seconds only.
- **The three microGPT walk checks at once.** 57 to 95 s, against 80 to 94 one after another. Taken back 2026-12-10 (f3d5bfd10f), so that each has its own time (P-30).
- **The demos in two lanes, 2026-12-22** (52caefb6c8), each with its own caches folder. Kept.
- **At most two 4 GB programs at once.** Drawn in a design for batch 11, and again in `parallel-lanes-2026-12-22.md`. Never built.
- **The one library's track first in `testFast`, 2026-12-23** (80d2a9b806). Taken back within the hour for this study (2268fffcaa); report 06 has it.

## Tests and programs that depend on load, timing or order

- **R-1069**, the barrier test: fixed. F-613 is what it taught: a test whose N tasks must run at once on N threads forks N - 1.
- **R-1004**, an expected failure that hung on a race; red once, in a rung of batch 32. Fixed.
- **R-532**, `ReflectiveQuickCheckTest`, 146 to 581 s by the load. Its limit is now 1,200 s.
- **R-745**, open: two tests of `tests/` fail when the folder runs in one JVM at four threads. The four shards avoid it.
- **R-986**: the demo `Generator2Demo` overflows on some of its random data, about once in 100 runs. Outside the gate.
- **R-430**: under walk, the order of two names in an ambiguity message changes from run to run.
- **R-640**: a stack overflow in 8 of 12 runs without the suites' JVM flags. The pin answers it.
- **R-1576, R-1540, R-1604**, open: a compile's output or verdict depends on what the caches hold.
- **18 programs whose output changes from run to run**, in `tools/count-run/unstable.txt`. The suites judge by asserts, so they do not turn red.
- **`XXX` tests under walk** pass on any exception, unless a key names the message. So a race that raises reads as the expected failure (`suites-at-four-threads.md`).
- **`RationalTest`** in step 7, for its 108 of 120 s.
- **How the suites deal with them.** Four threads, pinned, one run each, no second try. The gate adds 24 programs with `atomic`, three runs each, with one more try after a timeout. By P-125 a test that fails when run in parallel is written wrong or shows a defect; either is fixed.

## Parts that do not depend on each other

- **Step 7's programs among themselves**, with one caches folder and one temporary folder a lane (constraint 9, and its two weak places).
- **The count, the distance and step 7 among themselves.** Private caches and temporary folders; all three only read the build and the sources. Memory binds them (constraint 1).
- **Each of those three and either suite.** The suites touch `test-caches` and `test-tmp`, which none of the three reads. Seen in practice for the distance at every gate since d97e1f54a6.
- **`testSystem` and `testSpecData`** share only `test-tmp`; their caches differ. The judge of batch 42c proposed them side by side for an edit of walk (`batch-42c-review.md:308`).
- **The gate and the writing of the record.** No step of the gate reads the ledger, FACTS, POSITIONS or a report.
- **Not independent, though they look so:** the atomic runs and `testSpecData`, which both work in `default_repository/caches`; and the compiled microGPT check with `testSystem`, by the jars that the gate copies between the suites.

## Looked for and not found

- Two suites that ran at once in one tree, or two agents that compiled at once into one caches folder and broke each other. The nearest are batches 28 and 29.
- An `index.lock` failure in any batch.
- A time limit that turned a landed gate red. Limits were met only in rungs, and by the eight agents.
- A kill for memory with two agents after 2026-09-20, or in a gate.
- The measurement behind the floors of 1 GB and 500 MB, behind 120 s and 60 s, and behind the 6 GB of `session.md:48`.
- The kernel's setting that defeats `nice` before 2026-12-14.
- A false green by a fault of the workflow that reached `main` and was found later in the code. The wrong table of batch 38 and the untried programs hid nothing, by their reviews.
- Where I looked: the reviews and records of the batches, both source maps, git by the guards' words, and the transcripts of the batches from 38b on for `Killed`, `rc=137`, `No space left` and `EXIT=124`. The transcripts before December were read only where a review names a message.

## Only a measurement would settle

1. **How near is the gate to the memory limit?** `testFast`'s programs and the distance add up to about 12 GB by the sizes in `parallel-lanes-2026-12-22.md`. The smallest: write the memory in use every 30 s through one gate, with the loop of that document, and read `dmesg` at the end.
2. **Do three or four rung workers get killed?** The same loop through the next run. The replay says 515 to 541 minutes for three, and 497 to 821 for four.
3. **How much does a neighbour slow step 7's longest compile?** `RationalTest` compiled three times beside one 4 GB stage, and three times beside two more compiles, against its 120 s.
4. **How are the processors shared in a gate?** `testFast` for five minutes beside one niced worker's build, once as now and once with the worker's session lowered; read each session's processor time.
5. **Do two writers tear a caches folder?** One scratch folder, two walks of two programs at once from empty, ten times; then each entry read back.
6. **Can the two suites run beside each other with folders of their own?** One run of both on a scratch tree, each with its own `test-caches` and `test-tmp`: verdicts and minutes.
7. **Does load change what the atomic runs find?** The program of R-1004 before its fix, 50 runs alone and 50 beside a suite.
