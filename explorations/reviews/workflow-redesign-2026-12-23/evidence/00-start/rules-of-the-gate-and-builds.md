<!-- Where each rule of the gate, the suites, the builds, the caches and the worktrees comes from: the rule in a line at file:line, its most direct source, the reason that the source gives, and "no source found" where the trail ends; made on 2026-12-23 for the study of the climb batch workflow. -->

# The rules of the gate, the suites, the builds, the caches and the worktrees, and their sources

How to read it. The word SPEED at the head of a line marks a rule that bears on the length of a run, or on what may run beside what. A file:line is that of `main` at `6c7786e3e9`, 2026-12-23. "The skill" is `.claude/skills/fortress-repo/`, and `gate.md`, `worktrees.md` and the like are its `references/`. "Sources" is `references/sources.md` of the skill, named by the section to grep. Other paths are under `explorations/` unless they begin with a dot, `build.xml` or `bin/`. "The script" is `coordinator/climb-batch-workflow.js`, "the manual" `coordinator/climb-batch-workflow.md`.

A message is named by its UTC time and its session: A is `bdff267d`, to 2026-09-17; B is `fe616d40`, from 2026-09-08. "His" is the curator's own message, "answer" the coordinator's. To print one whole: `python3 -B evidence/01/transcript.py show 2026-10-02T19:27` (worker 01's script; it takes about two minutes, since it reads both transcript branches). For a decision: `coordinator/tools/facts-extract.sh 'history:P-103'`.

The builds and the caches have a report of their own since, `07-builds-and-caches.md` two folders up, which weighs each constraint; here are only the sources.

A commit is printed by `git log -1 <hash>`. Its message is often the longest account of the reason.

## 0. What surprises, in one place

1. **Step 7's two lanes were made for two lists of like size, and one list is now all but empty.** It began with 121 programs under the prelude and 76 under the one library (`0308671be8`). Climb batch 42b moved 107 over at once (`ad11144a60`, 2026-12-19). Today it is 3 and 474 (`386ad87512`). The README still gives the reason for the lanes, "the two libraries side by side", with the times of the first form. See 2.3.
2. **The number "about 4 minutes more for the gate" is still in step 7's README**, and "about 8 minutes" in the gate's prompt (the script `:1350`). Step 7 took about 59 minutes at climb batch 42d's gate. See 2.1.
3. **The copy of the one library's jars that the README turned down is made today**, for another reader. See 2.4.
4. **Step 7 runs at one thread, and no decision says so.** It comes from `env.sh` through an old driver. P-125 puts the two suites at four. See 2.6.
5. **"testFast and testSystem never at once" had two reasons in September.** One is that they delete each other's folder, which still holds. The other is that both filled four CPUs, which the fifth track changed. See 1.10.
6. **The checker count runs alone only so that its seconds are clean.** The curator's P-206 of 2026-12-20 rules out that very ground. See 4.1.
7. **Two rules of the build name a cause that is gone or fixed:** "prune after every file" of step 7 (R-1130 is closed), and "never a warm cache for a worktree" of September, which held the work back for two weeks and was false. See 2.5 and 5.1.

## 1. The gate's steps (`gate.md`)

**1.1 What the gate is: every step on one tree, green only if all pass.** `gate.md:3`. The first form is `explorations/protocol.md` at `505d3ba480` (2026-08-22): `ant testSystem` and `ant testFast` with zero failures, on a clean build. The four-thread runs and the ladder regression came with `a0fcf0a966` (2026-09-19), at the curator's "go" of 2026-09-19T14:54:14 (B) to six plain decisions of 14:53:40 (B, answer). The protocol's rule went into the skill at `fe4dcc1e4e` (2026-10-13), so sources' pointer to "`protocol.md` hard rule" now needs `git show fe4dcc1e4e^:explorations/protocol.md`.

**1.2 If a step fails, run the rest.** `gate.md:3`. Source: sources, "The cold reads' fixes, 2026-10-08", the `gate.md` line; it points to the gate role's "Run the full gate once ... and report what it says". Reason given: so that the summary holds every step's result. No measurement or event behind it was found (looked in sources, the manual's "Gate", `a0fcf0a966`).

**1.3 SPEED. The gate runs once, on the merged tree, and no other agent of a batch runs a whole suite.** `gate.md:17`, `tests-running.md:69` and `:73`. His words: 2026-12-22T13:49:11 (B), "we have a gate step when we are running the suit, and the workers should be running only code that change in them, not the whole suit", and 13:50:58 (B), "we work in parallel and then amortize the cost of the whole should run only at the end". The answer of 13:55:48 tells how the rule was lost: the first script of 19 September had it, `e32af006d7` (30 September) loosened it, `e020159857` (8 October) dropped it, and 521 agents then ran 505 suites. Landed by `b00817dca2`; sources, "No whole suite in a climb batch, 2026-12-22".

**1.4 SPEED. The gate need not run again while nothing changed under `ProjectFortress/`, `Library/` or `build.xml` but test files.** `gate.md:19-26`. His words: 2026-09-29T08:57:31 (B), "we are being overly pedantic for no good reason with like how the gates are set up"; `history:P-114` holds the rest; the commit `c83f08aece` gives the three times, 08:47, 08:52 and 08:57. The rule left POSITIONS for the skill on 2026-10-13. The measured case: climb batch 8's second gate, 1,467 s for a repair of one sentence of the specification, its tables the same but for the times (`coordinator/build-cache-exploration.md`, section 4, last row, and section 5). What counts as a test file, and which stages read which folder: the manual, "A repair of tests and records only".

**1.5 The last landed gate is the one whose summary a commit added (`--diff-filter=A`).** `gate.md:21`, `tools/gate-functions.sh:26-30` and `:92-108`. Commits `72bb0f8189` (2026-12-05) and `b9b61c2a2f` (2026-12-07). Reason: a rewrite of row citations touched every landed table, so both gates of climb batch 38 compared the distance with climb batch 10's (`reviews/batch-38-review.md`, finding 3).

**1.6 Step 1: look at the disk, clear under 1 GB, stop under 500 MB; and the warning that a sweep of `/tmp/fortress*rats` can break a live run.** `gate.md:32`. The floor of 500 MB is in `coordinator/ladder-workflow.js:20` (`94cbbb9f33`, 2026-09-17), the 1 GB in `coordinator/repair-batch-workflow.js:483` (`aebca84cf8`, 2026-09-18). The event: 723 parser folders of 5.8 MB filled the disk on 2026-09-15 (`experiment/env.sh`, the comment above its sweep; `history:F-192`). No source gives a reason for the two numbers. The danger of the sweep was shown by a run: `coordinator/process-engineering/build-efficiency.md`, section 5.5. Since `e3623bfec0` (2026-11-30, R-702) a run deletes its own folder, unless it is killed with SIGKILL (F-423), so the folders pile up no more.

**1.7 SPEED. Step 2: empty `TEST-RESULTS`, then `ant compileAll`.** `gate.md:33`. Both from `coordinator/repair-batch-workflow.js:484` (`aebca84cf8`). No reason is given for the emptying. Inferred from the code: `gate_summary` reads every `TEST-*.txt` there, so an old one would count. The build was 57 s then; since `4e0f344216` (2026-10-08) it takes 3 to 4 s where the gather built the same code.

**1.8 SPEED. Step 3: the library order, about 100 s, only if the build emptied the caches.** `gate.md:34`. Until 2026-10-08 it ran at every gate, about 145 s, since each build deleted the caches. The condition is from `build-efficiency.md`, section 7 (sources, "gate.md", "Step 3's library order only after ..."). In a batch the gather's build has filled the caches, and the gate keeps them, unless a repair changed code (`reviews/batch-42c-review.md:175`).

**1.9 SPEED. Step 3: two copies of the caches for step 7, made before anything else compiles into them.** `gate.md:34-38`. `0308671be8` (2026-11-24); before it the same copy served the ladder regression (`a0fcf0a966`, "plus a copy of the fresh library cache"). Reason: they save about 145 s of compiling the prelude (`tools/suite-compiled/run.sh:30-32`; sources, "P-103's gate, 2026-11-24"). "Before anything else" comes from the compiled tests of step 6, which write into these caches. After 2.3's change they serve three listed programs and the tries under the prelude.

**1.10 SPEED. Step 4: `testFast`, then `testSystem`, never both at once.** `gate.md:40`, `tests-running.md:39`. First in `ladder-workflow.js:22` (`94cbbb9f33`, "Never run two ant targets at once"). The reasons are in `coordinator/iteration-cost.md:132`, proposal D-T5 (2026-09-17), "Not recommended": both targets delete `test-caches` when they start and share `test-tmp` and `TEST-RESULTS`; and the two then filled four CPUs, so that the best case saved 29 s a gate. The first reason stands today (`build.xml:1287`, `:1544`). The second was measured before the fifth track: at climb batch 42d's gate one JVM ran alone for the last 14 minutes of `testFast` (`tail-of-climb-batch-42d.md` beside this file).

**1.11 SPEED. Step 4: then `ant testSpecData`, every example green.** `gate.md:40`. P-124; his "Yep. Option one." of 2026-10-04T20:27:30 (B), to the question of 20:24:58. It is a step after the others only by the order of writing; no source says why there. Two things that the rules do not say, read in `build.xml:1474-1498` and in `build-efficiency.md:530`: it runs in one JVM in the tree's own `default_repository/caches`, not in private caches, and it takes the shell's `FORTRESS_THREADS`, not the pinned four. So "both ant suites have private caches" (`build-and-caches.md:71`) does not cover it.

**1.12 Step 5: the summary is written by a fixed command and compared with the last landed one; a count that falls, or a suite that is gone, is red.** `gate.md:41`, `gate-functions.sh:50-96`. `coordinator/repair-batch-review.md`, section 10, items 3 and 4, and `coordinator/process-decisions-review-1.md`, gap 1, taken with the six decisions of 2026-09-19T14:53:40 (B): "if the test suite ever silently loses tests, we see it". The rows are read from the result files, because the parallel tracks mix their lines in ant's log (`git show a0fcf0a966:explorations/coordinator/climb-batch-workflow.md`, "Gate").

**1.13 The shards of `testSystem` are compared by their sum.** `gate.md:41`. Climb batch 2's gate went red because two new files moved the others along the shards: `compile-ladder/climb-batch-2/JUDGE-gate.md`, section 1; F-105.

**1.14 The four compiled tracks are compared by their sum, with a `COUNT SUMMED` line.** `gate.md:41`. `62978c980a` (2026-12-15), before climb batch 42 moved tests from one folder to another; `coordinator/CLIMB-BATCH-42.md`, "The merge".

**1.15 SPEED. Step 6: 24 programs, each compiled once and run three times at four threads; a timeout is tried once more.** `gate.md:45-66`. Decision 3 of 2026-09-19T14:53:40 (B, answer), his "go" at 14:54:14: the suites then ran at one thread, so a race on the compiled path could show nowhere. "A timeout on a loaded box is re-run once, then red" is the answer of 13:11:34. The first reason went when the suites moved to four threads (P-125, 2026-10-08). The reason that holds since is in `coordinator/CLIMB-BATCH-30.md`, "The atomic runs" and item B2: each is a test of a race or of a block that may never end; three runs find more than one, and only these runs have a time limit, which the suites' run step has not. The list grew from 13 with R-417's test (`70ac397dd0`) and with climb batches 30 and 31. Why three, and not two or five: no source found. It costs about 2.5 minutes now.

**1.16 Step 6 needs the library's jars in the tree's caches, and writes there.** `gate.md:47`. By reading: the loop sets no private folder. So a step that reads or empties `default_repository/caches` cannot run beside it. No source states this.

**1.17 The landed folder, the list and the tables go in a commit that changes nothing else that the gate reads.** `gate.md:9`. The commit stage, step 1 (the manual, "Commit, and the push held"); sources, "The cold reads' fixes, 2026-10-08". Reason: 1.4's command compares with that commit.

**1.18 The machine's lines in the summary.** `gate.md:7`, `gate-functions.sh:63`. `compile-ladder/rung-flat-tower/machine.sh`, since `e020159857` (2026-10-08): a time is read against its machine (the manual, "Gate", step 5). The shell must be set up whole: climb batch 26's gate was not, and landed a false line (`reviews/batch-26-review.md`, process finding 3).

## 2. Step 7, the interpreter's suite on the compiled path (`gate.md:68-81`, `coordinator/tools/suite-compiled/`)

**2.1 SPEED. The step exists, and grows with the compiled path.** P-103, its sentences of 2026-11-23. The passage: 23:45:16 (B, answer, what step 7 does), 23:50:04 (the words), his cut of one sentence at 23:51:09, his yes at 23:51:57. "At the switch-over, every program of the suite runs on both paths" is his too, so the list is meant to reach about 1,100 programs. It replaced a comparison of printed output with a baseline (`coordinator/process-engineering/output-comparisons-2026-11-23.md`). Its price then, 8 min 19 s, "about 4 minutes" more than what it replaced: `tools/suite-compiled/README.md`, "The gate's minutes". The prices since: 29 and 36 minutes (`reviews/batch-42b-review.md`, section 5), 54 and 63 (`reviews/batch-42c-review.md`, section 6), about 59 (`reviews/batch-42d-review.md:71`).

**2.2 A program is judged by its own verdict; FAIL and MISSING are red; the `XXX` prefix is not turned round.** `gate.md:70`, `:79`, `tools/suite-compiled/judge.py:4-31`. P-103; the rules are the walk harness's, `FileTests.java`. Which library: one where it passes there, else the prelude; "the coordinator's reading, not the curator's words" (`compile-ladder/suite-compiled-2026-11-24/REPORT.md`, "For the gate").

**2.3 SPEED. The two libraries run at once, and each library's programs one after another.** `run.sh:19`, `:102-104`. Reason: README, "The gate's minutes", the way "The two libraries one after the other: about 15 minutes, 11 more than the ladder" was weighed and not taken. It rested on 136 programs in 6 min 28 s beside 91 in 5 min 32 s. The balance is gone since `ad11144a60` (section 0, item 1). No source weighs more than one lane for one library. Nothing was found that forbids it: the driver takes its folders from two variables, `OUT` and `LADDER_ROOT` (`run.sh:84`), and each lane has its own.

**2.4 SPEED. The one library is compiled here again, by itself, before its programs, though `testFast` has just compiled it.** `run.sh:32-33`, `:90-100`. README, "The gate's minutes", fourth way: a copy from `testFast`'s onelibrary track saves 167 s, "Not taken", for two reasons: the copy must come between the two suites, and that folder also holds the track's own programs. The first reason is gone: since `7e315dfe7e` (2026-12-12) the gate makes just this copy, `tmp/gate-batch-<N>/onelib-jars`, between the two suites, for the compiled microGPT check. The second stands, and the prune by the pristine copy (2.5) would keep those programs' entries. The compile took about 8 minutes at climb batch 42d. On the 16 files that differ between the two builds: `compare-library-builds.txt` beside this file (jars that differ by their entries' dates alone, one tree that differs by source positions, and `com.sun.fortress.nativeHelpers-*.tfi`). `coordinator/build-cache-exploration.md:22` already says that every compile rewrites that last file and the native wrappers, and F-591 that nothing reads it. F-354 says when two cold compiles give the same classes.

**2.5 SPEED. After each program, the caches are put back to the library's own.** `run.sh:20-21`, `:27-30`, `:86`. README, "The gate's minutes", last paragraph, and "The first run": one program passed or failed by what was compiled before it (R-1130), while the old driver cleaned after every tenth. R-1130 is closed; no commit was traced for the fix (climb batch 39c). The wider reason still has evidence: what a compile writes can depend on the folder (`reviews/disk-caches-2026-12-22/REPORT.md`, section 3). The price is a `find` for each file, "no second at the gate's scale".

**2.6 SPEED. One thread, a heap of 2 GB, 120 s for a compile and 60 s for a run.** `run.sh:21`, `compile-ladder/repair-r1-atomic-static/run-subset.sh:31`, `:38-39`. The limits come from the first ladder, `07345e5b62` (2026-09-17; `compile-ladder/REPORT.md:38`), the one thread from `experiment/env.sh` (`49eb9d9140`, 2026-09-08), which the driver sources. No source gives a reason for any of the four, and no decision puts this step at one thread: P-125 names the two suites. Looked in: P-103 and its history, the README, `0308671be8`, `compile-ladder/REPORT.md`, sources. Mark: the rule in P-125, "never hidden by running at one thread", reads against it. The 120 s limit is near: one program took 78 s and 108 s at the last two gates (`tail-of-climb-batch-42d.md`).

**2.7 SPEED. Each program that the batch added or changed is tried under both libraries.** `gate.md:72`, `run.sh:9-11`, `:51-62`. README, "The gate's minutes": about 1 minute for 15 programs; without it a new test waits for a rung to list it. Trying every program of the suite at each gate was priced at about 45 minutes and not taken. A changed `.test` alone counts since `87bf8e8f6b` (README, "A program whose `.test` alone changed").

**2.8 A program whose run fails is linked and run again.** `run.sh:21-27`. `56f6cc7403` and `98b3593c05` (R-1284), `02e975c847` (R-1594); README, "A program that imports a library component outside the fourteen". Only after a failure, so that no passing verdict changes (`tests/oddJuxt.fss`).

**2.9 A program leaves the list only if its file is gone or a rung declared it; a renamed one is judged under its new name and is not red.** `gate.md:72`. README, "The step"; `9b2cb3471f`, `4cbd1b1c8e` (`reviews/batch-38b-review.md`, Part 1, finding 3).

**2.10 SPEED. The step comes after step 6 and before the count.** The script `:1350`, `:1358`. No source gives a reason for its place after step 6. It took the place of the ladder regression, which stood there since `a0fcf0a966`. Its folders are its own; what it reads of the tree is `build`, `build-one`, the sources, `git` and, once, the copies of step 3 (`run.sh:18-35`).

## 3. The suites in `build.xml`

**3.1 SPEED. `testFast` runs its suites in tracks, four at once, each JVM with its own caches.** `build.xml:1219-1326`. `e0f550094e` (2026-08-21), measured in `test-suite-speedup.md`, "Results: interventions 2-4": 8 min 53 s to 5 min 23 s. Reason for private caches: a suite empties the shared folder in the middle of a run, and nothing locks it (the same note, "Ranked interventions", 2). Threads for tests inside one JVM were looked at and ruled out: "Dead ends (measured/verified, don't revisit)".

**3.2 SPEED. The onelibrary track starts when one of the four others ends.** `build.xml:1319-1323`, `tests-running.md:20`. `c7ba100d14` (climb batch 33, 2026-11-17), when it held 3 tests. No reason is given for the last place beyond "four at once"; `coordinator/CLIMB-BATCH-34.md:364` foresaw "about 200 seconds more in that group". It is the longest now, 1,451 s of 28 minutes. `80d2a9b806` put it first on 2026-12-23, and `2268fffcaa` took that back, "Nothing was found wrong with it", until this study is in.

**3.3 SPEED. Every track and shard starts from empty caches.** `build.xml:1224`, `:1287`, `:1544`. Measured and kept on purpose: `build-efficiency.md`, section 8.1: warm caches halve both suites, but a compile of a program never rebuilds a library component that changed, "and the gate could pass a broken library"; a seed of the library alone saved about 20 s of 8 min 42 s. That was before the onelibrary track. The price today is counted in `reviews/disk-caches-2026-12-22/REPORT.md`, section 2.4: one gate builds or analyses the library thirteen times. What sound entries would allow: its section 4 and section 7, "After S5".

**3.4 SPEED. `testSystem` runs in four shards, by every fourth file of the sorted list.** `build.xml:1504-1550`. `e0f550094e`: the shards saved no wall time then, 2 min 8 s either way, and were "kept for cache isolation".

**3.5 SPEED. Both suites run at four threads, pinned in `build.xml`.** `build.xml:1225-1231`, `:1267`, `:1526`. P-125; his words of 2026-10-08T15:53:33 (B), "we turned off parallelism, which is the native part of Fortress", and 18:11:36, "So yeah, pin it to four. That's good." The pin itself, against a run that depends on its shell: `a0fcf0a966`. The one-thread pin of August had the reason that four interpreters should not fight over four CPUs (`e0f550094e`). Both suites were no slower at four: `coordinator/process-engineering/suites-at-four-threads.md`.

**3.6 The run steps of compiled tests get `-Xmx4g -Xss64m`.** `build.xml:1232-1239`, `:1268`. `840368f922`; `build-efficiency.md`, section 6.1: without it, one test overflowed its stack in 8 of 12 runs at four threads.

**3.7 SPEED. Each JVM gets 768 MB and a 32 MB stack.** `build.xml:150`, `:40`. The team's own values: both lines are in `build.xml` at `5a68404fdf` (2012-07-19). No reason is recorded. F-107 says what the three heaps of the project mean for a test.

**3.8 SPEED. Each suite deletes the whole of `test-caches` when it starts; a target of one track deletes only its own.** `build.xml:1287`, `:1544`, `:1139-1142`. From `e0f550094e`; the narrow form from `4e0f344216`. It is what forbids `testFast` beside `testSystem`, and what makes the copy of 2.4 stand between them.

**3.9 `testOneLibrary` and the onelibrary track compile the fourteen components first.** `build.xml:1185-1195`, `ProjectFortress/one_library_tests/OneLibraryComponents.test`. `f6469d96ec` (climb batch 34b, 2026-11-21): a program compiled against the one library had no jars to run with.

## 4. The count, the distance and microGPT (`coordinator/tools/`)

**4.1 SPEED. The checker count: at every gate, its total never red, and alone, after step 7.** `tools/checker-count/run.sh:1-66`, the script `:1358`. That it is measured: P-39, his "Agreed, option 1" of 2026-09-26T12:24:01 (B); the stage, `7b93130a97` (2026-09-22). That it runs alone: `reviews/batch-36b-review.md`, process finding 1: beside step 7 it took 140 s, and the figure went into F-240 with no word of it; `20b6332e9b` (2026-11-29). So the ground is the recorded seconds, not the verdict. Mark: P-206 (his words of 2026-12-14T15:42:19, his yes of 2026-12-20T09:50:23, both B) calls "nothing can run beside it" folklore, and it came three weeks later. No lock, no pause of other work for the checker's timing: his 2026-10-17T10:29:05 (B); sources, "Climb batch 16's changes".

**4.2 SPEED. The distance stage starts right after the build, beside `testFast`, and is read last.** `tools/distance/run.sh:1-73`, the manual, "The distance stage". `d97e1f54a6` (2026-09-27); P-39. It then took 789 s on an idle machine and is never red, so it was put beside the suites and not on the critical path. It has its own caches and temporary folder. Load moves its seconds: 1,075 s beside the suites against 931 s (2026-10-16T10:42:18, B, answer). It took 362 s at the last gate (F-240).

**4.3 SPEED. The walk check of microGPT: three quick programs, one after another, at one thread, after the gate.** `tools/mg-run.sh:1-42`. P-30. His words: 2026-10-08T17:49:22 (B), "it needs to run under a minute"; 2026-12-09T15:07:33, two minutes for the three, each timed against its own last run; 2026-12-10T14:25:32, "counted individually, per program". One after another: `f3d5bfd10f`, from `perf-probes/walk-check-time/REPORT.md`, section 6. The run of the base's program before each: `3cf70eb5ee`. That microGPT is no step of the gate: P-29.

**4.4 SPEED. The compiled check of microGPT: at the commit stage, never beside the walk check, turning nothing red.** `tools/mg-compiled.sh:1-45`. `7e315dfe7e` (2026-12-12); the reasons, with "why the commit stage and not the gather" and "why not beside the walk check": `compile-ladder/plan-41/gate-step.md`, "Where it runs"; the need: `reviews/batch-40b-review.md`, Part 2, process finding 1. The ground for keeping it apart is P-30's timing of the walk check alone.

## 5. Worktrees, the base build and the old code (`worktrees.md`)

**5.1 SPEED. A worktree is seeded from one built base, in about 3 s, never built clean.** `worktrees.md:34-47`, `coordinator/tools/seed-worktree.sh:1-44`. His words: 2026-10-02T19:27:59 (B), "can't we devise some mechanical script that copies the cache and adjusts whatever has the path built in ... share it between each rung like from the same baseline", and 19:50:37, "We don't want to re be rebuilding stuff that doesn't need to be rebuilt". The decision with its design: `history:P-104`, "Nothing is built or run twice on the same code", moved to the skills on 2026-10-13. Built by `fc81949e82`; measured in `coordinator/build-cache-exploration.md`, section 1. The price before it: 245 of 425 builds were avoidable, 7.3 hours (`coordinator/process-engineering/cache-sharing.md`, section 4).

**5.2 SPEED. Why it was called impossible from 2026-09-17 to 2026-10-02.** `cache-sharing.md`, section 1, its part "THE LEAP". A review measured that a cache file's name holds a hash of the source's path (`coordinator/batched-climb-review.md:24`), and wrote that a worktree starts cold "whatever is copied into it". Nobody had tried to rename the files. He had asked for it on 09-17 and on 2026-09-30T11:38:57 (B). A reader of the old plan or of `coordinator/remote-container.md` still meets the claim.

**5.3 The parts of a cache that hold the path, and what the script does with each.** `seed-worktree.sh:18-36`, `:111-176`. `build-cache-exploration.md`, section 1. The jars run unchanged; their path is debug text only.

**5.4 SPEED. The dates of the base's files go onto the worktree's.** `seed-worktree.sh:24-37`, `:179-204`. `5b0a82d97e` (2026-10-03), on his "if it's better, then let's use it"; `build-cache-exploration.md`, section 6, "The dates of the tracked files": one Java edit cost 143 s before and 77 s after. It also mended a false green: a branch whose Java differed from the base ran the base's classes, with no warning.

**5.5 SPEED. The one library's build and caches are copied too.** `worktrees.md:36`, `seed-worktree.sh:18-20`. `88f286dc30` (2026-11-24); F-404 and its history; `reviews/batch-35b-review.md`, process finding 3: without them the first `ant` call built the Scala again and emptied both caches.

**5.6 SPEED. One base build for a batch, made once before the launch, about 200 s, and then left alone.** `worktrees.md:6-28`, the manual, "Before the launch", step 2. `history:P-104`; `build-cache-exploration.md`, section 5. The walk run at the end warms walk's caches, by the same section. The three checks on an existing one are those that the seed script makes (`seed-worktree.sh:54-65`; sources, "worktrees.md").

**5.7 SPEED. No two agents compile into one caches folder.** `worktrees.md:12`, `:34`. `test-suite-speedup.md`, "Ranked interventions", 2 (2026-08-21): "UNSAFE without cache isolation (mid-run wipes + no locking anywhere in the cache layer". For worktrees: `history:P-104`, and `cache-sharing.md`, section 2, "Designs considered", 2. Ledger row R-1616 gives the mechanism: an entry is written in place, and a second process can read it half written ("no run" shows that part). For runs side by side, each with its own folder is the way taken everywhere (3.1, 2.3, the demo driver).

**5.8 SPEED. The old code runs from the base build with a private copy of its caches: 0.04 s and 36 MB.** `worktrees.md:49-64`, `coordinator/tools/old-fortress.sh:1-25`. `5b0a82d97e`; `build-cache-exploration.md`, section 6, "Old code from the base build", with the trace that shows that nothing it writes stays. Two at once were run and passed.

**5.9 In the base build, run nothing but this section's commands.** `worktrees.md:66`. The brief of a batch, and the automatic permission check, which refused the base build's harness in climb batch 38 (`compile-ladder/rung-walk-generic-method-load/REPORT.md`, sections 2 and 13; sources, "After climb batch 38's run 1").

**5.10 A tree's build is reused only through the script; never a symlink.** `worktrees.md:47`, `seed-worktree.sh:88-90`. `batched-climb-review.md`, finding 2; measured again in `cache-sharing.md`, section 3 ("Symlinked build confirmed broken"). Hard links were ruled out there too, since Java writes the entries in place (section 2).

**5.11 A run step reads `FORTRESS_CACHES`, not `-Dfortress.caches`.** `worktrees.md:68`. F-113; R-1618; `compile-ladder/rung-return-type-rule/REPORT.md:90`.

## 6. Building, the caches and the library order (`build-and-caches.md`)

**6.1 SPEED. The build empties the caches when the implementation changed, and keeps them otherwise.** `build-and-caches.md:57`, `:119`, `build.xml:400-434`. Two layers of reason. The team's: "clean the cache under every recompilation", Eric Allen, `41729bc3a5` (2009-06-19), since Fortress never checks an entry against the compiler; `reviews/disk-caches-2026-12-22/REPORT.md`, section 1, last lines, for the team's words. The revival's: `4e0f344216` (2026-10-08) keeps them where the built classes are byte for byte the same; the rule, with what each cache depends on, is `build-efficiency.md`, section 2, and the saving, 20 s to 4 s, section 5.1. A finer rule was weighed and not built, for want of a proof for each cache (section 8.2).

**6.2 SPEED. The caches cannot be kept through a change of the compiler by a flag.** The old flag `-Dcache0=/nonexistent` is gone from the skill: `build-efficiency.md`, "Questions for the curator", 3. The reason against keeping: `build-cache-exploration.md`, section 6, "Keeping the caches through a rebuild": a stale entry stays, unseen.

**6.3 SPEED. scalac compiles every Scala file, about 19 s, and only when an input changed; javac only what changed.** `build-and-caches.md:118`, `:121`. `build-efficiency.md`, sections 2 and 5.1. Up to about 140 s beside other builds: `testing-practices.md`, practice 3.

**6.4 SPEED. The library order: five compiles in a fixed order, 100 to 110 s.** `build-and-caches.md:75-98`. The order: `repo-internals.md`, "Compile order matters". The times: `build-cache-exploration.md`, section 1. When it is needed: the same note, section 2, and `build-efficiency.md`, section 7. The check of the five jars: F-17, R-1242; the cause is not known.

**6.5 `fortress link` in place of the library order for a program of one's own, and not under `FORTRESS_LIBRARY=one`.** `build-and-caches.md:77-82`. Sources, "The disk caches and the checker's growth, 2026-12-22"; F-449; R-1540. "Nobody has tried it" for the one library (`81e6c6a540`). Yet step 7 does so since `56f6cc7403`: its driver links a failed program under the one library, and `mg-compiled.sh` links all three of its programs there. Mark: the rule's reason does not match what the tools do.

**6.6 SPEED. Which runs read the tree's own caches, and which have private ones.** `build-and-caches.md:71`. `build-cache-exploration.md`, section 2, "Which runs read"; `build-efficiency.md:530`. Mark: `ant testSpecData` reads and fills the tree's own, and the rule's list leaves it out (1.11). So do the atomic runs of the gate (1.16).

**6.7 SPEED. One caches folder holds one library's jars; `caches-one` for the other library.** `build-and-caches.md:73`, `build.xml:43-46`. `c7ba100d14` (climb batch 33); `reviews/batch-33-review.md`, section 2, S1, for the variable and not the property. Shown by a run on 2026-12-22: `disk-caches-2026-12-22/REPORT.md`, section 3.3, item 5. This is what doubled the library work since November, his point of 2026-12-23T03:41 (the folder's `README.md`). It ends with the switch-over.

**6.8 An entry is valid if no source that it depends on is newer; after `mv` or `cp -p`, `touch`.** `build-and-caches.md:53`. F-589; `repository/GraphRepository.java:576-650`; R-1613.

**6.9 SPEED. A program's compile never builds a changed library component; which step to take after which edit.** `build-and-caches.md:125-133`. `build-cache-exploration.md`, section 2, each case run. The later cases: R-1611, R-1615; sources, "The disk caches and the checker's growth". This is the hole that keeps the tracks cold (3.3).

**6.10 Do not delete the caches to cure a symptom.** `build-and-caches.md:102`, `:142`. `build-cache-exploration.md`, section 2, "The rules for a worker". It had grown into "never wipe", which the curator called a dogma in a comment of 2026-10-05, and was bounded to what was measured (sources, "build-and-caches.md", "The rule on wiping").

**6.11 After a kill, delete the half-written entries.** `build-and-caches.md:151`. R-1616; `disk-caches-2026-12-22/REPORT.md`, section 3.4.

**6.12 The lines that set up each call.** `build-and-caches.md:15-31`. `experiment/env.sh`; sources, "build-and-caches.md", "Setting up each call": every Bash call is a new shell. The JVM's temporary folder in the tree's `tmp/`, so that no agent's sweep of `/tmp` breaks another's run: `build-efficiency.md`, section 5.5. `FORTRESS_THREADS=1` there is `env.sh`'s of 2026-09-08 (`49eb9d9140`), with no reason given.

## 7. Waits, long commands and what runs beside a batch (`session.md`)

**7.1 SPEED. An agent's wait is 240 s at most, and the only call of its message.** `session.md:19`, `:32-44`. The cache's life of five minutes: `history:F-204`; `coordinator/process-engineering/p1-cost.md`. The cap went from 270 to 240 s after one wait lost 361K tokens: `reviews/batch-25-review.md:356-358`. The single call: climb batch 42d, about 470K tokens a round (sources, "The disk caches ...", "One wait in a message, 2026-12-22"). `wait_for` sees the end of a step within 5 s, so the cap costs turns and not minutes.

**7.2 The Bash tool stops a call at 120 s, at most 600 s, and refuses `sleep N` before a command.** `session.md:17`. `testing-practices.md`, practice 6.

**7.3 Long commands in the literal `nohup bash -c` form, with a last line `EXIT=`; the setup lines apart.** `session.md:24-30`. The literal form: `reviews/batch-11-review.md`, section 3, nine refusals of the function that it replaced. The setup lines apart: `reviews/batch-22c-review.md`, finding 8.

**7.4 SPEED. A run beside a batch goes under `nice -n 19`, one JVM at a time.** `session.md:48`. `f78a45dde5`. The passage: his 2026-10-16T10:39:28 (B), "this machine is probably sleeping the whole time ... Prove me wrong"; the answer of 10:42:18, with the machine measured at 74 to 97 % busy. Mark, new on 2026-12-23: `nice` orders only the threads of one Bash call here, so the rule never protected a batch (`nice-between-commands.md` beside this file, with what does work). This bears on any plan to run two steps of the gate beside each other at different priorities.

**7.5 SPEED. Start a JVM only with 6 GB available.** `session.md:50`. The same answer: 15 GB, no swap, a JVM may take 4 GB, and the batch runs two. The number 6 itself: "measured and settled by the coordinator, 2026-10-16" (sources, "Climb batch 16's changes"); no measurement was found on file.

**7.6 SPEED. A timed run of the checker takes no lock and waits for no other work.** `session.md:51`. His 2026-10-17T10:29:05 (B), "we don't need to run it 3 times. That's also over-engineering in this case"; P-148; now P-206 too.

**7.7 A running script is replaced by `mv`, never edited in place.** `session.md:46`. Sources, "The skill batch of 2026-12-14": a worker's report of 2026-12-13, not named closer. Inferred: `run.sh` may change on `main` while a batch runs, up to the start of step 7, since the gate runs the main tree's copy.

**7.8 Kill by process id, only what runs under your tree.** `session.md:53-57`. Seen in the session: `pkill -f` killed its own call (sources, "session.md").

**7.9 After a stop, a step whose log has ended is done.** `session.md:59-66`. The manual, "An agent that comes back with nothing"; `testing-practices.md`. The gate role leans on it: a resumed gate takes over a step by its log (the script `:1330`, `recoverGate`).

**7.10 A refusal of the permission check is not worked around.** `session.md:68-71`. `reviews/fortress-repo-outline.md`, decision 5, default (a); `testing-practices.md`, question 2.

## 8. Running tests (`tests-running.md`)

**8.1 SPEED. In a batch: your own tests, and those that name or use what you changed.** `tests-running.md:71-78`. See 1.3.

**8.2 SPEED. Outside a batch: a change of the checker, of walk or of a shared phase runs its whole suites, once, after the last edit.** `tests-running.md:80-88`. `history:P-104`, "its suite run once"; `e32af006d7` (2026-09-30). The onelibrary track added for a checker change: `68a92f5fa4`, after `reviews/batch-42-review.md:150` (judge-gate.1), where the gate alone found the fault, at 447K tokens and 14 minutes. A code generator's change runs none: the script's text named the checker and walk only, and the question to the curator was never answered (sources, "Where the sources disagree or are stale").

**8.3 SPEED. The 52 team demos run once in a batch, on the merged tree, two at a time.** `tests-running.md:58-62`, `compile-ladder/rung-team-demos/run-demos.sh`. P-79, his 2026-09-29T15:49:10 and 2026-10-20T11:52:00 (B). That no suite holds them is a finding (F-283), not a decision. Once and not in each rung: `0e0d126e3e`, sources, "No whole suite in a climb batch"; the same lines tell of 32 minutes one at a time, 13 of them with nothing else to do. Two at a time, each lane with its own caches: `52caefb6c8`; R-1616; the script's header.

**8.4 SPEED. `harness-one.sh` keeps its cache between calls: 17 s, then 4 s.** `tests-running.md:113-117`. `4e0f344216`; `build-efficiency.md`, sections 1, 4.1 and 5.4. Its key, the build's stamp and a hash of all library sources, is "the best validity test in the project" (`disk-caches-2026-12-22/REPORT.md`, section 2.4). What the cold starts cost before: `harness-cache-cost.md`.

**8.5 `junit.sh` clears the named components' entries before and after, and runs at four threads.** `tests-running.md:139-144`, `compile-ladder/climb-batch-N/merged-tests/junit.sh:1-25`. Its header; `build-efficiency.md`, section 4.2. Its clean-up misses some names (section 8.2, "A defect in `junit.sh`'s clean step").

**8.6 New tests of one folder run together in one JVM, since a test can pass alone and fail beside others.** `tests-running.md:150`. The manual, "Rules weighed by what they cost against what they protect", item 6. The case: `reviews/batch-N-review.md:109` and `:290`, which name climb batch 6.5's (`reviews/batch-6.5-review.md`, item 78).

**8.7 SPEED. A run test against the one library needs the fourteen jars; three ways to have them.** `tests-running.md:128-132`. Sources, "Climb batch 34b's landing" (F-396, `build.xml`, `reviews/batch-34b-review.md`, Part 3, item 6). The third way reads `testFast`'s own folder after the suite: the reuse that step 7 does not make (2.4) is thus already a rule for a worker.

**8.8 SPEED. A target for each track, with private caches.** `tests-running.md:158-164`. `build-efficiency.md`, section 3.10; the need: seven agents had written their own scripts for it (`testing-practices.md`, practice 2).

**8.9 Every `ant` test target builds first.** `tests-running.md:32`. `4e0f344216`; `build-efficiency.md`, section 5.3: before, a Java edit was tested on stale classes.

**8.10 What the suites do not check.** `tests-running.md:90-97`. `reviews/skills-distillation-audit.md`, item A12; `coordinator/map/test-coverage.md`, C.1 and C.3, of 2026-09-16; three of the six points were taken from the map and not checked again.

**8.11 SPEED. No resident compiler.** Not a rule of the skill, but it closes one road to a faster step 7. P-150, his 2026-10-16T07:39:59 and 09:15:00 (B); F-234. It was measured for the commands that a worker types. F-234 says of itself: "What runs inside the suites and the stages was not measured." Step 7 starts at least two JVMs for each of its programs, so the decision's ground does not reach it, though its words do.

## 9. Rules with no source, or whose source ends early

- The gate's floors of 1 GB and 500 MB (1.6).
- Three atomic runs, and not another number (1.15).
- Step 7's one thread, 2 GB heap, 120 s and 60 s (2.6), and its place after step 6 (2.10).
- One lane for each library's list (2.3): no source weighs it.
- The place of `testSpecData` after the suites (1.11).
- 6 GB before a JVM starts (7.5): a measurement is named, and none is on file.
- `FORTRESS_THREADS=1` in the setup lines (6.12).
- "Run every step after a failure" (1.2): the coordinator's, with no event behind it.

Looked in, for each: sources, the POSITIONS and FACTS histories by the rule's words, `git log -S` on the file that holds the rule, and the commit that brought it.
