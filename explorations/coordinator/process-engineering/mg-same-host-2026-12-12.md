<!-- The microGPT walk check timed against the base on the same host, 2026-12-12: review queue item 662's (c) built into `tools/mg-run.sh` (`MG_BASE`) and the commit stage's step 0, tried once on the 2.30 GHz host with climb batch 41's base build against `main`'s head, which gives climb batch 41's first per-program comparison (C4, the APL program and C5 at 0.87, 0.87 and 0.84 of the base's time, their second steps at 0.55, 0.51 and 0.65), with the cost added to the commit stage and a proposal, not built, for the same pairing in the compiled check. An Opus worker of the coordinator's, on the branch `tool-mg-same-host-2026-12-12` cut from `main` at `945c1cfb93`. -->

# The walk check against the base, on the same host

## 1. What changed, and why

P-30 asks that each of microGPT's three quick programs be timed on its own, against its own last run, to spot a major regression. Until now `mg-run.sh` compared each program only with the last landing's line, and gave a ratio only where both lines name the same CPU. The container alternates between a 2.10 GHz Xeon (model 207) and a 2.30 GHz Xeon (model 173), so no landing has given a ratio yet: at climb batch 41 every line read 'host differs: no ratio' (`explorations/compile-ladder/climb-batch-41/gate/summary.txt:170-174`; review queue item 662; `explorations/reviews/batch-41-review.md`, Part 1, finding 2). Item 662's (c), which the brief asks for, runs the base's programs on the same host at each landing.

The changes, all outside the original tree:

- **`explorations/coordinator/tools/mg-run.sh`.** With `MG_BASE=<a built tree>`, each program runs twice, one run right after the other: first the base tree's program, by the base's own `bin/fortress` (`FORTRESS_HOME` set to the base) from the base's own folder, then this tree's program. Both runs are made the same way: an empty private cache, the same threads, `JAVA_FLAGS` and timeout. Between the two runs the script only reads the base's output and prints this tree's machine line. The landed program's `rc=` line gains a segment after its host: the base's secs, total, step2, load and JVMs beside it, then the ratios of the landed secs and step2 to the base's. A program is marked `SLOWER` where its secs are twice the base's or more. The line then gives the last landing's segment, as before. The base's output goes to `<work-dir>/base/<name>.txt`, where the commit stage's `grep ... <work-dir>/*.txt` and the workflow's `mgPassed` never read it. So a failure of the base's run changes no exit, and lists nothing. The `all 3` line now sums the landed runs' secs, so that P-30's two minutes still apply to the landed tree's three runs, and it ends with the base's sum and the whole run's wall time. Without `MG_BASE`, the script prints what it printed before, except that the `all 3` secs are now the sum of the three programs' secs, not the loop's wall time. The two differ by the machine lines between the runs, about 1 s.
- **`explorations/coordinator/climb-batch-workflow.js`, the commit stage's step 0.** Its command now starts with `MG_BASE=' + BASE_BUILD + '`, so the batch's base build (`args.baseBuild`) reaches the check. The text of step 0 and the comment above `commitRole` now describe the pairs and the new time. The commit stage could already reach the base build: `BASE_BUILD` is a global of the script (`:65` at `945c1cfb93`), and step 4 of the same brief names it as "the coordinator's" build that stays (`:2108` there). The manual says that the base build stays until the coordinator removes it after the landing (`climb-batch-workflow.md:83`).
- **`explorations/coordinator/tools/workflow-scenarios.js`.** It gets one more check of the commit brief: step 0's guarded `nohup` line must start `( MG_BASE=<the base build> .../mg-run.sh ...`. Its header lists the check.
- **`explorations/coordinator/climb-batch-workflow.md`**, the manual's step 0, says the same as the script's step 0.

**Why base first, then landed.** The landed line goes into the gate summary (`# microgpt-walk`), and is written when its run ends. With the base's run first, that line can hold the base's figures and the ratio. The two runs of a pair are adjacent, so drift in the load or in the host's speed reaches both of them.

## 2. Reading the tools and the record (task 1)

- `mg-run.sh`, before this change, ran the three programs one after another through `run()`. Each `rc=` line held the program's figures, then the host, then `compare()`, which reads the last landing's line and gives a ratio only on the same CPU model name, family, model and threads (`mg-run.sh` at `945c1cfb93`, `:77-98`). `mg-compiled.sh` has the same `compare()`, and it already has `MG_TREE=<a built tree>`, which runs another tree's `bin/fortress` on that tree's programs.
- Step 0 starts `mg-run.sh` in the background, and step 1 waits for it up to 10 minutes. Step 0b starts `mg-compiled.sh` only after step 0's `EXIT=` line, and step 1 waits for it up to 15 minutes. Both append their `VERDICT` and `rc=` lines to the summary (`climb-batch-workflow.js:2088-2098` at `945c1cfb93`). `mgPassed` fails a check whose text holds fewer than three `-- ALL PASS`, or any `-- FAILED` or `rc=[1-9]` (`:2751`). So the base's lines must stay out of that text, and the new segment never writes `rc=`.
- `workflow-scenarios.js` checks four things about step 0: that it starts the quick check and never `full` (`:619-620`); that it is guarded against a second start (`:671`); that step 0b comes after step 0's `EXIT=` (`:621-624`); and how a failure is listed (M1 to M3, MC1 to MC3).
- What the reports say about timing:
  - Each quick program at one thread keeps about two cores busy, one of them the JIT's. Three programs at once ask for about six of the four cores, so they run one after another. One program alone varied by 1.2 to 1.6 times under loads of 2 to 8. Two hosts that report the same CPU model ran 1.1 to 1.9 times apart (`explorations/perf-probes/walk-check-time/REPORT.md`, sections 1, 5 and 6). The skill accepts only a pair taken in one run as a measure of a difference (`fortress-repo`, `records.md`, "Timings and citations").
  - At climb batch 40b, and again at 41, a probe ran beside the check (`reviews/batch-40b-review.md`, Part 1, finding 1; `reviews/batch-41-review.md`, process finding 3).
  - At climb batch 41, the per-program comparison gave no ratio (finding 2). Scaled by the clock, the review estimated 0.78, 0.82 and 0.80 for the secs, and 0.41, 0.49 and 0.49 for step2. That reading is inferred (section 6 of that review).

**How the tools are best changed for (c).** Make the smallest change in the tool that already holds the comparison. Run the base inside `mg-run.sh`, interleaved by program, in the same way as the landed tree's run, so that each pair runs back to back. Pass the base build through the one path the commit stage already has: `BASE_BUILD`, as `MG_BASE`, the same form as `MG_LAST` and `MG_TREE`. Keep the base's output out of everything that the summary and `mgPassed` read. A separate script, or base runs after all three landed runs (item 662's wording, "after the walk check"), would put minutes between a program's base run and its landed run. The pair would then lose the one property that makes it a measure.

## 3. The commands

Every command below ran in my worktree, `/home/user/fortress-mgsh`, after the setup lines of `fortress-repo`'s `build-and-caches.md`.

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress /home/user/fortress-mgsh tool-mg-same-host-2026-12-12 main
    ant compileAll                     # 'Caches ... kept' (both), 'BUILD SUCCESSFUL', 'Total time: 2 seconds': the copied build is main's
    nohup bash -c '( MG_BASE=/home/user/fortress-base41 explorations/coordinator/tools/mg-run.sh /home/user/fortress-mgsh/tmp/mg-trial trial-41 ) > tmp/mg-trial.txt 2>&1; echo EXIT=$? >> tmp/mg-trial.txt' >/dev/null 2>&1 &
    node explorations/coordinator/tools/workflow-scenarios.js                       # 'problems: 0', exit 0
    node explorations/coordinator/tools/workflow-scenarios.js /home/user/fortress/explorations/coordinator/climb-batch-workflow.js   # main's script: 'problems: 60', each the new MG_BASE check

The seed's base was the main tree. It was clean, and its build was the gate's of 09:55 UTC. Its code equals `main`'s head: `git diff --name-only de505ec51f 945c1cfb93 -- ProjectFortress Library bin build.xml default_repository/configuration explorations/run-c4 explorations/run-c5 explorations/apl` prints nothing.

The base build, `/home/user/fortress-base41`, is detached at `734c73269f`, not at the batch's `args.base` `76ef521a45`. Its code is the same: `git diff --name-only 734c73269f 76ef521a45` lists files only under `explorations/coordinator`, `explorations/perf-probes`, `explorations/reviews`, `explorations/compile-ladder` and the ledger. The record already says so (`CLIMB-BATCH-41.md:701`; `batch-41-review.md:2`). The segment names the base build's own HEAD, so the trial's lines read `734c73269f`.

**The base build stays as it was.** I took `git -C /home/user/fortress-base41 status --porcelain --ignored` before and after the trial. Both outputs are the same, and `status --porcelain` prints nothing. `find /home/user/fortress-base41 -newer <the trial's start stamp> -type f` finds no file. Seven directories have a new modification time, the program folders, `Library` and `LibraryBuiltin`, because the parser makes and deletes its error logs beside each file it parses (`compiler/Parser.java:352-372`), as `old-fortress.sh`'s header says.

**The script's other branches**, which the trial does not reach, I ran on stub trees in my scratchpad, where `bin/fortress` is a shell script that prints a verdict. The script is not committed. The branches:
- no `MG_BASE`: the old form;
- a base that fails: 'failed there (exit 1; <its file>) | no ratio', and the exit still 0;
- a base that is not built, and a work folder inside the base: no base run, and the reason given;
- a base without one of the programs: 'no explorations/apl/mg/MicroGptAplQuick.fss there';
- a landed program that fails: the exit 1, and the summary's grep reading three landed `VERDICT` and three landed `rc=` lines, none of the base's;
- the next landing reading this line format through `MG_LAST`: 'same host: x1.00 secs', so `last_line` still takes the secs from the first segment and the host from the second.

## 4. The trial: climb batch 41's first per-program comparison

**The machine.**
- `nproc` 4; `model name : Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family : 6`, `model : 173`, `cpu MHz : 2300.000`.
- Boot 2026-12-12T02:08:46Z, by `uptime -s` and `/proc/stat`'s btime. This is the boot and host of climb batch 41's landing (`climb-batch-41/gate/summary.txt:170`).
- `openjdk version "25.0.5.1" 2026-11-17`, `FORTRESS_THREADS=1`, `JAVA_FLAGS -Xmx4g -Xss64m`, 14 GB available memory.
- The 1-minute load at the start was 0.94, at 12:32:03 UTC.

**What ran beside it.** No other JVM: `jvms-beside=0` at the start of each of the six runs. But another agent's `git log --all -Snon-bounds-checked ...`, in `/home/user/fortress-fork8`, ran from 12:30:50 UTC to after 12:40:41, at 82 to 85 % of one core, beside the whole trial (`ps -o lstart,etimes,pcpu`). Since it was there for both runs of every pair, it loads both sides. It also explains part of why this trial's landed times run 1.10 to 1.17 times the landing's on the same boot (below). I ran nothing else beside the trial.

**The lines** (`tmp/mg-trial.txt`, run by the command in section 3; hosts shortened here to "2.30 GHz, model 173"):

    rc=0 secs=33 MicroGptFlatQuick total=20 step2=3570ms threads=1 load=1.89 jvms-beside=0 | 2.30 GHz, model 173 | base on this host (fortress-base41 at 734c73269f): secs=38 total=25 step2=6545ms | x0.87 secs, x0.55 step2 | last landing (climb-batch-41): secs=30 step2=2903ms threads=1 on ... model 173 boot 2026-12-12T02:08Z | same host: x1.10 secs, x1.23 step2
    rc=0 secs=41 MicroGptAplQuick total=21 step2=3746ms threads=1 load=2.98 jvms-beside=0 | 2.30 GHz, model 173 | base on this host (fortress-base41 at 734c73269f): secs=47 total=26 step2=7356ms | x0.87 secs, x0.51 step2 | last landing (climb-batch-41): secs=35 step2=3416ms ... | same host: x1.17 secs, x1.10 step2
    rc=0 secs=27 MicroGptQuick total=14 step2=4168ms threads=1 load=3.24 jvms-beside=0 | 2.30 GHz, model 173 | base on this host (fortress-base41 at 734c73269f): secs=32 total=19 step2=6380ms | x0.84 secs, x0.65 step2 | last landing (climb-batch-41): secs=24 step2=3132ms ... | same host: x1.12 secs, x1.33 step2
    all 3: secs=101 passed=3 of 3 | under P-30's two minutes | base: secs=117 passed=3 of 3, wall 219 s
    EXIT=0

Every run, all three on each side, printed 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS'.

| program | base (734c73269f) secs / total / step2 | landed (945c1cfb93) secs / total / step2 | landed ÷ base, secs / step2 | load at start, base / landed | started (UTC), base / landed |
|---|---|---|---|---|---|
| C4, `MicroGptFlatQuick` | 38 / 25 / 6,545 ms | 33 / 20 / 3,570 ms | 0.87 / 0.55 | 0.94 / 1.89 | 12:32:03 / 12:32:42 |
| APL, `MicroGptAplQuick` | 47 / 26 / 7,356 ms | 41 / 21 / 3,746 ms | 0.87 / 0.51 | 2.49 / 2.98 | 12:33:15 / 12:34:02 |
| C5, `MicroGptQuick` | 32 / 19 / 6,380 ms | 27 / 14 / 4,168 ms | 0.84 / 0.65 | 3.29 / 3.24 | 12:34:43 / 12:35:15 |
| the three | 117 s | 101 s | 0.86 | | 12:32:03 to 12:35:42 |

**What it shows.**
- Climb batch 41 made each quick program faster under walk: 13 to 16 % in wall time, and 35 to 49 % in the second step.
- The batch's one change on walk's product path is rung G's leaf (`reviews/batch-41-review.md`, section 6). The clock-scaled reading of the review had 0.78 to 0.82 and 0.41 to 0.49. The pair, measured on one host, shows less gain than that reading.
- The landed three took 101 s, under P-30's two minutes.
- Against climb batch 41's own landing line, on the same host and boot, the landed tree ran 1.10 to 1.17 times as long. The code is the same, so this is the session's load (the `git log` beside it) and the time of day. It is exactly the drift that a pair taken in one run cancels and a comparison between landings does not.
- Each pair ran once, and the base always ran first. Neither the order's effect nor the spread was measured.

## 5. The cost added to the commit stage

- **Step 0's time.** The base's three runs, plus about 1 s of machine lines: 118 s in the trial (219 s whole against the landed 101 s), with one core of `git log` beside it.
- **In general.** About the landed three's time again, since a base's code is one batch older. That is about 80 to 110 s on a quiet 2.30 GHz host, and up to about 1.9 times that, about 150 to 210 s, on a slow 2.10 GHz placement (`walk-check-time/REPORT.md`, section 6). The whole of step 0: about 160 to 220 s on the 2.30 GHz host, and up to about 420 s on the slow placement.
- **Where it shows.** Step 1 waits for step 0 before it appends the walk lines and starts step 0b, so the commit stage ends later by the base's time, unless step 1's own work outlasts the check. Step 1's limit of 10 minutes for step 0 still covers the slow placement. Step 0b, the compiled check, starts that much later. Its own 15 minutes are unchanged.
- **Disk.** One more set of run folders under `tmp/gate-batch-<N>/microgpt-walk/base/`, about 90 MB: the trial's whole folder, both sides, was 178 MB.

## 6. The compiled check (step 0b): the same pairing, proposed and not built

**How it would be done.** In `mg-compiled.sh`, the same `MG_BASE` would apply. `prog()` would take the tree and the jars folder as arguments: today it reads `FORTRESS_HOME`, which `MG_TREE` sets for the whole run. Each program would then be laid out, built and run first from the base tree, with the base's jars, under `<work-dir>/base/`, and then from the landed tree. The landed `rc=` line would gain the same segment: the base's `secs`, `link`, `total` and `step2`, and their ratios. Where the base stops at a wall, it would give that wall, with 'no ratio'. In the workflow, step 0b's command would take `MG_BASE=' + BASE_BUILD + '` as step 0's now does. `workflow-scenarios.js` would get the same check as for step 0.

**The base's jars.** Each base program needs the one library's fourteen jars of the base's code. The gate copies only the landed tree's jars (`ONELIB_JARS`).
- The base build can hold them in `default_repository/caches-one`. `/home/user/fortress-base41` does, 14 jars, because its planner built it with `OneLibraryComponents.test` 'OK (14 tests)' (`CLIMB-BATCH-41.md:797`). But the manual's "Before the launch", step 2, does not ask for it.
- So, to build the pairing, add that test to step 2, once per batch, before the launch: `FORTRESS_LIBRARY=one bin/fortress junit ProjectFortress/one_library_tests/OneLibraryComponents.test`, in the base build, about 3 minutes, with nothing beside it.
- The tool would then copy `$BASE/default_repository/caches-one` into each base run's private caches, as it copies the gate's jars today. That is a read of the base, and every write goes under `<work-dir>`.
- Where the base build holds no jars, the tool would compile them into `<work-dir>/base/onelib-jars`, 3 to 7.5 minutes at the commit stage, and say so.

**What it would cost.**
- About the landed three again. At climb batch 41's landing that was 143 s: C4 40 s, the APL program 50 s, C5 52 s (`climb-batch-41/gate/summary.txt:176-181`). That is 2 to 4 minutes on a quiet 2.30 GHz host, and up to about 1.9 times that on the slow placement.
- With jars compiled at the commit stage, add another 3 to 7.5 minutes. Step 1's 15-minute wait for step 0b could then run out on the slow placement: 2 × 4 × 1.9 + 7.5 is about 23 minutes. So the jars belong before the launch, or the wait goes to about 25 minutes.
- Nothing was run for these figures. They are read from the record.

**What it would measure, and its limit.**
- A compiled quick check's `secs` is mostly the build: the checker, the code generator, the link. Its two step times are the JIT's warm-up (F-488: the first step 2.2 to 3.6 s, the next two 60 to 409 ms; the step settles by about step 60). So a pair of quick checks would show a regression of the build and of the warm-up, not of the compiled step, which is the next phase's measure.
- A pair that does measure the steady step would run, per program, the speed probes' driver (`C4Steps.fss`, `C5Steps.fss` beside `explorations/perf-probes/naive-costs/run.sh`, at `MG_STEPS` of about 100 to 300) on the base and then on the landed tree, in step 0b's layouts. It would report the median of the steps after about step 60, with the ratio. It would cost about one more link per program and per side, plus 300 steps at about 13 to 28 ms each (F-488), so about 1 to 2 minutes in all. That is read and not run.
- At climb batch 41's base, the three compiled programs stopped at their walls (`CLIMB-BATCH-41.md:235`, F-491), so a compiled pair would have given no ratio this time. From the next batch on, its base, climb batch 41's landing, compiles all three.

## 7. The items of every report

**Defects.** None found. No run shows any defect in the tools that I changed or read.

**Sentences of the specification made false.** None. The change touches no file of the original tree.

**Decisions.**
1. *How the base reaches the script.* I chose an environment variable, `MG_BASE`. The alternatives were a positional argument, which would clash with `[threads]` and `full` in any position, and a second script, which would separate the pair. The sibling scripts' `MG_LAST` and `MG_TREE` are environment variables.
2. *The order within a pair.* Base first, then landed, for every program. The alternatives were landed first, or alternating by program. Base first lets the landed line, which the summary keeps, hold the ratio when it is written. The order's own effect is not measured. No decision of the curator covers it.
3. *Where the base runs.* The base's programs run in place, in the base build, by the base's `bin/fortress`, with a private empty cache under the work folder. That is the same command as the landed side's, and the same environment that `old-fortress.sh` sets. The alternatives were to call `old-fortress.sh` itself, which would copy the base's caches into a missing folder and so differ from the landed side's empty cache, or to copy the programs out of the base. The base's `status --ignored` is unchanged after the trial (section 3).
4. *A base that fails.* It gives 'no ratio', changes no exit, and lists nothing. The base passed its own landing's check, and listing it would make the landing answer for the base.
5. *SLOWER for the pair.* Twice the base's time or more, the same rule as for the last landing. A tighter bound for a pair, such as 1.25 times, is a question below. P-30 speaks of "a major performance regression".
6. *P-30's two minutes.* They apply to the sum of the landed runs' secs, in both modes. Before, they applied to the loop's wall time, which held only the landed runs.
7. *`MG_BASE` and `full`.* `MG_BASE` also applies with `full`, so a full check with a base takes twice as long. Only a person who sets the variable gets that. The commit stage never passes `full`.
8. *Where the segment goes.* After the host and before the last landing's segment. The next landing's `last_line` reads only the first two segments, as the stub-tree run through `MG_LAST` showed.
9. *The worktree's seed.* I seeded my worktree from the main tree, which is clean and built at `main`'s code, in 4 s. The other way was to seed from the base build and run `ant compileAll`. My no-op build afterwards confirms the copy.
10. *The manual.* I also changed the manual's step 0, beside the brief's two files, so that it does not contradict the script.
11. *The base's load in the segment.* After the trial, I added `load=` and `jvms-beside=` of the base's run to the segment. This is the only code change after the trial: the trial's lines lack those two fields, and the stub trees show them. The rest of the edits after the trial are header comments.

**Points to report.** The brief names none. Two points need the coordinator's hand:
- P-30's wording, "against its own last run", now reads "against the base, on the same host, and against the last landing where the host matches". Item 662 says that (c) changes P-30's form. POSITIONS and the review queue are not mine to write.
- The skill's passages below.

**For FACTS.** One fact, a measurement:
- *The fact.* Under walk at `FORTRESS_THREADS=1`, climb batch 41's landed code (`main` at `945c1cfb93`, whose code is `de505ec51f`) ran microGPT's three quick checks in 0.87 (C4), 0.87 (the APL program) and 0.84 (C5) of the base's wall time, and in 0.55, 0.51 and 0.65 of its second step. The base is the base build at `734c73269f`, whose code is that of `76ef521a45`. Each program was taken as a pair, base then landed, on one host in one session.
- *Limits.* One pair a program, with the base always first. Another agent's `git log` used about 0.85 of a core beside the whole trial. The order's effect and the spread are not measured. It shows only walk, and only the quick checks.
- *The choice that a later worker would get wrong without it.* Reading batch 41's 'host differs: no ratio' as an unmeasured effect, or taking the review's clock-scaled 0.78 to 0.82 (secs) and 0.41 to 0.49 (step2) as the batch's gain. Measured as a pair, the gain is smaller.
- *The numbers.* The six runs' secs, totals and step2 in section 4.
- *Evidence.* The trial's lines, by the command in section 3. Measurement on `nproc` 4, a Xeon @ 2.30GHz, family 6, model 173, booted 2026-12-12T02:08:46Z, JDK 25.0.5.1, a load of 0.94 at the start.
- *Detail.* Section 4 of this note.

**Commands.** In section 3. The two that this skill does not give:
- `MG_BASE=<base build> explorations/coordinator/tools/mg-run.sh <work-dir> <label>`: the walk check in pairs. It takes about 3.5 minutes on the 2.30 GHz host, so run it with `nohup` and `wait_for`, as the trial did.
- `seed-worktree.sh /home/user/fortress <new worktree> <branch> main`: seeds from the main tree when it is clean and built at `main`'s code. The script's own checks accept it.

**Rules for the skills** (not edited; for the skill writer):
- `fortress-repo`, `references/interpreter.md:179`, says "The script runs the three quick checks one after another. Together they can take longer than the Bash tool's 120 s (`session.md`, "The Bash tool and waits"). For the quick checks, give the script's Bash call a `timeout` of 300000 ms." It should add: with `MG_BASE=<base build>`, the script first runs each program of the base build and then the same program of your tree, so the run takes about twice as long, 219 s in the trial. Start it then as a long command (`session.md`, "Long commands"). The evidence is section 4.
- The same file, `:187`, says "Each landing compares the two to check P-30. Two hosts of one CPU model can differ in speed (...), so their ratio shows a regression only roughly. The script gives the ratio only if both lines name the same CPU model and thread count." It should add that, with `MG_BASE`, the time line also gives the base's time on the same host and the ratio of the two, a pair taken in one run, and that the commit stage passes the batch's base build. The ratio to the last landing stays as it is. The evidence is `mg-run.sh`'s header and section 4.

**Questions for the curator** (decisions not taken):
1. *P-30's text for (c).* Should the comparison be "against the base, on the same host, at each landing, and against the last landing where the host is the same"? The default, as built here: yes, both comparisons are printed. The alternative: the base pair only, dropping the comparison between landings. The cost: none more, and a clause of P-30. It is needed by the next landing's commit stage, which now runs the pairs.
2. *The bound for SLOWER in a pair.* Twice the base's time (the default, as built), or a tighter bound such as 1.25 times, now that the two runs share a host and a load? The alternative needs one constant in `mg-run.sh` and one P-30 clause. With one pair a program, its spread is not measured, so a tighter bound may flag noise.
3. *The compiled pairing* (section 6). Build it for the quick checks, at about 2 to 4 minutes more per landing with the base's jars made before the launch? Or build a steady-step pair from the speed probes' drivers, at about 1 to 2 minutes, which measures the next phase's figure? Or neither, as now? The default: neither, until the curator chooses. The brief asked that it not be built.

## Short version

- `mg-run.sh` with `MG_BASE=<base build>` runs each quick program of the base right before the same program of the landed tree, on one host. The landed line gives the base's time and the ratio. P-30's two minutes stay on the landed three.
- The commit stage's step 0 passes `MG_BASE=<args.baseBuild>`. `workflow-scenarios.js` checks it: 0 problems on the new script, 60 on main's.
- The trial, on the 2.30 GHz Xeon, model 173, booted 02:08:46Z, at a load of 0.94 at the start, with another agent's `git log` beside it:
  - landed ÷ base, secs: C4 0.87, the APL program 0.87, C5 0.84;
  - landed ÷ base, step2: 0.55, 0.51, 0.65;
  - the landed three in 101 s, the base three in 117 s.
- It costs about 118 s more at the commit stage on this host.
- The compiled pairing is not built: about 2 to 4 minutes more with the base's jars made before the launch, and it measures the build and the JIT's warm-up, not the steady step.
