<!-- Probe of the rise of microGPT's quick walk check from 55/48/45 s at climb batch 39c (5591d372a1) to 93/83/76 s at climb batch 39d (f7f7f7edc4): the recorded times of runs 1 to 4, what ran on the machine during run 4's gate and commit stage, a paired measurement of the two landed builds, the CPUs that each quick program uses and the thread count's effect, and a recommended form for the check. -->

# The walk check's rise at climb batch 39d: the machine's placement, not the code

**Answer.** The code did not slow the check down. In paired, interleaved runs on this machine, the builds at `5591d372a1` (A) and `f7f7f7edc4` (B) took the same time: 68.9 s mean wall each over six runs of the three at once, 168.7 and 170.3 s of CPU. The gate's count stage took 72.0 and 71.8 s on A, and 71.4 and 70.6 s on B. Nothing else ran beside run 4's check: its load at start was 0.08, and only the specification's `genSource` overlapped the last 9 to 26 s of it. Run 4 ran on a slow VM placement. After the VM restart at 05:15:27 UTC on 2026-12-10, every step of run 4's gate and commit stage took 1.3 to 1.8 times as long as on run 3's 2.30 GHz host, and the programs' timed steps 1.8 to 2.3 times. That includes `ant tex`, which runs `pdflatex` and no code of the tree: 64 s against 39 and 42 s. The placement was also slower than the 2.10 GHz placement of the same morning before 05:15. There the count stage took 90.2 s on A's code; on run 4's gate, after the restart, it took 131 s. The review traced the rise to the machine, and that holds. Its mechanism, a clock 1.1 times slower, explains only a small part of it. The VMs that report "2.10GHz" have run 1.1 to 1.9 times slower than the 2.30 GHz ones. Their speed differs between placements that report the same CPU model, and nothing recorded tells these placements apart. No fix belongs in the tree.

Where it runs: worktrees `/home/user/fortress-walktime-a` (A, detached at `5591d372a1`, run 3's landing) and `/home/user/fortress-walktime-b` (B, at `f7f7f7edc4`, run 4's landing), each built by `ant compileAll` ('BUILD SUCCESSFUL', 1 min 22 s and 58 s, both caches 'started again, empty'), each checked by `bin/fortress explorations/claude_demo.fss` (exit 0, prints `SUM[i <- 1#100] i = 5050`). The programs, the library and the tools are the same in both: `git diff --stat 5591d372a1 f7f7f7edc4 -- explorations/coordinator/tools/mg-run.sh explorations/run-c4 explorations/apl explorations/run-c5 explorations/compile-ladder/rung-flat-tower/machine.sh bin default_repository ProjectFortress/LibraryBuiltin Library` prints nothing. The machine for every measurement here: `nproc` 4, `Intel(R) Xeon(R) Processor @ 2.30GHz` (family 6, model 173, stepping 1), `cpu MHz 2300.000`, `openjdk version "25.0.5.1" 2026-11-17`, `FORTRESS_THREADS=1` unless a row says otherwise. The VM restarted at 12:49 UTC. Climb batch 40's run 1 ran beside every measurement, two agents building and running suites. Every run here ran under `nice -n 19`, with the 1-minute load at its start beside it (1.98 to 10.79).

## 1. The recorded times, runs 1 to 4 of climb batch 39

### The hosts

The gates' `# machine` lines, the distance stage's `#machine` row and the walk check's headers name two hosts. The VM restarts are in the coordinating session's notes ('The machine's last start: 04:37:03 UTC on 2026-12-09', 'VM RESTART 00:41:49 UTC 12-10', 'VM RESTART 05:15:27 UTC 12-10') and the review (`explorations/reviews/batch-39d-review.md`, section 9).

| span (UTC) | host, as `/proc/cpuinfo` names it | what ran there |
|---|---|---|
| 12-09 00:26:05 to 04:37:03 | 2.10 GHz | the Fable C5's quiet walk-check run at 00:27 (`explorations/run-c5/fable/fast-2026-12-08.md`, section 5); run 1's distance stage, 04:26:54 to 04:29:31 |
| 12-09 04:37:03 to 12-10 00:41:49 | 2.30 GHz | the rest of run 1's gate and its walk check; runs 2 and 3 whole |
| 12-10 00:41:49 to 05:15:27 | 2.10 GHz | run 4's rungs and first skeptics; rung C's timing of the count stage |
| 12-10 05:15:27 to 12:49 | 2.10 GHz | run 4's second skeptics, gather, gate, review and commit stage, with its walk check |
| 12-10 12:49 onward | 2.30 GHz (family 6, model 173) | this probe |

### The steps

Sources: `explorations/compile-ladder/climb-batch-39*/gate/summary.txt` (the `# … Total time` lines and the `# microgpt-walk` lines) and `gate/distance.txt` (`#seconds`). The other spans are file times (`stat -c '%w | %y'`) in the main tree's `tmp/gate-batch-39*/`: atomic runs from `atomic.txt`'s birth to its last write, step 7 from `suite-compiled.txt`'s, the count stage from `checker-count/`'s birth to `checker-count.txt`'s last write, `genSource` and `tex` from the `Total time:` lines of `spec-genSource.txt` and `spec-tex.txt`.

| step | run 1 (39) | run 2 (39b) | run 3 (39c) | run 4 (39d) | run 4 / run 3 |
|---|---|---|---|---|---|
| host | 2.10, then 2.30 from testFast on | 2.30 | 2.30 | 2.10 (after 05:15:27) | |
| `compileAll` (nothing to build) | 3 s | 4 s | 1 s | 3 s | |
| distance stage | 153 s (2.10, load 0.27) | 149 s (load 0.33) | 132 s (load 0.25) | 235 s (load 0.20) | 1.78 |
| `testFast` | 10 min 23 s | 11 min 42 s | 10 min 43 s | 16 min 29 s | 1.54 |
| `testSystem` | 3 min 48 s | 4 min 3 s | 3 min 46 s | 5 min 32 s | 1.47 |
| `testSpecData` | 47 s | 51 s | 46 s | 66 s | 1.43 |
| atomic runs | 109 s | 121 s | 107 s | 143 s | 1.34 |
| step 7 | 18 min 40 s | 24 min 14 s | 22 min 9 s | 34 min 44 s | 1.57 |
| count stage | 72 s | 79 s | 77 s | 131 s | 1.70 |
| walk check, APL / C4 / C5 | 45 / 38 / 27 (C5 rc=1) | 53 / 44 / 42 | 55 / 48 / 45 | 93 / 83 / 76 | 1.69 / 1.73 / 1.69 |
| load at the check's start | 0.06 | 0.80 | 0.04 | 0.08 | |
| spec `genSource` (the tree's ForegTask) | 33 s | – | 33 s | 50 s | 1.52 |
| spec `tex` (perl, bibtex, `pdflatex` twice; no code of the tree) | 42 s | – | 39 s | 64 s | 1.64 |

In run 4 every step slowed, by 1.34 to 1.78. That includes `tex`, which runs no Java and no code of the tree (`Specification/fortress/build.xml:70-79`). Run 4's `tex` ran from 08:16:31 to 08:17:35, after the walk check had ended at 08:16:06, and nothing else ran beside it (section 2). The spec's text grew between the runs: the `pdflatex` log is 1,026,424 bytes against run 3's 1,011,477, 1.5 % more.

The walk check's own clocks show where the time went. Each program prints its two timed steps and its total from its own start. `secs` minus `total` is the load phase from an empty cache:

| run, host | APL: secs, total, step 1 / step 2 ms | C4 | C5 |
|---|---|---|---|
| run 1, 2.30 | 45, 15, 4437 / 4052 | 38, 18, 4742 / 4053 | rc=1 at 27 s |
| run 2, 2.30 | 53, 19, 5623 / 5345 | 44, 21, 5825 / 4568 | 42, 21, 6539 / 5205 |
| run 3, 2.30 | 55, 20, 5109 / 5128 | 48, 22, 6997 / 4762 | 45, 22, 7230 / 5085 |
| run 4, 2.10 | 93, 37, 10989 / 9118 | 83, 45, 12320 / 9808 | 76, 42, 13628 / 11488 |

Run 4's second steps, the model's work with the JIT warm, took 1.8 to 2.3 times run 3's. The quiet run on the other 2.10 GHz placement, 2026-12-09 00:27, took 6.0 s for that step in all three programs (`fast-2026-12-08.md`, section 5: 'In run 5 the second steps took 6.0 s for this form, 5.9 s for C4 and 6.0 s for the APL program'). The three at once took 69 / 58 / 55 s there.

### The same test on two placements that both report 2.10 GHz

- **Count stage.** Rung C timed it on run 4's first placement, before the 05:15:27 restart. On the base build `fortress-base39d`, A's code, it took 90.2 s real and 129.3 s user, at load 0.26, at 02:48:11. On C's change it took 80.5 s at load 4.21 (`explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md`, section 6). On the second placement, the gate's count stage took 131 s, 08:07:42 to 08:09:53, with nothing beside it: the gate's `ps` and `uptime` at 08:10:14 show only the session's process, at a load of 1.31. Same tool, same host string: 1.45 times slower. Section 3 shows the code alike.
- **Distance stage.** It took 153 s on the 12-09 placement in run 1 and 235 s in run 4.
- **The two placements against the 2.30 host.** The count stage took 77 s on the 2.30 host in run 3 and 90.2 s on the first placement: 1.17 times. On the second placement it took 131 s: 1.70 times.

The record's other gates show the same spread. Gates on a 2.10 GHz host ran 1.13 to 1.61 times as long as the nearest gates on a 2.30 GHz host. For `testFast`: 36 against 36b, 8 min 35 s and 12 min 40 s; 33b against 33, 7 min 53 s and 8 min 53 s. For the distance stage: 117 against 188 s, and 122 against 190 s. These come from each `climb-batch-*/gate/summary.txt` and `distance.txt`, read by their `# machine` and `#machine` lines. Run 4 sits at the slow end of that spread.

## 2. What ran on the machine during run 4's gate and commit stage, 05:15 to 08:19 UTC

Source: the timestamps of every `.jsonl` under `/root/.claude/projects/*/`, and the Bash calls in them, read by script (section 7, "Commands"). Run 4's workflow is `wf_69e81c23-880`, under `fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/`. Its journal holds one `launched`, 15 `started` and 13 `result`. The journal carries no times. The agents' transcripts give them:

| agent (journal label) | span | JVM work |
|---|---|---|
| skeptic E, first launch | 04:52:39 to 05:15:21, stopped by the restart | probes |
| skeptic H, first launch | 04:56:04 to 05:15:23, stopped by the restart | probes |
| VM restart | 05:15:27 | every process stopped |
| skeptic H, second launch | 05:15:50 to 05:44:29 | walk probes in `fortress-walk-rules-triage` (a `nohup nice` run from 05:21:52), harness runs |
| skeptic E, second launch | 05:15:51 to 05:36:32 | compiled probes and `javap` in `fortress-compiled-exits-tasks` |
| skeptic A | 05:36:34 to 06:04:24 | probes in `fortress-spec-triage-export`; at 05:49:47 it killed its own `git log -S` search over the history, started at 05:47:37 |
| gather | 06:04:24 to 07:05:39 | the merged tree's build and tests, the 52 demos 06:20 to 07:02, the specification |
| gate | 07:05:39 to 08:11:14 | the steps one after another. The distance stage ran beside `testFast`, as in runs 1 and 3. |
| review | 07:05:41 to 08:14:12 | none: `git`, `sed`, `grep` and `cat` only |
| commit | 08:14:12 to 08:19:07 | `mg-run.sh` 08:14:33 to 08:16:06; `genSource` 08:15:40 to 08:16:31; `tex` 08:16:31 to 08:17:35 |
| coordinating session | – | journal polls, the transcript backup's `git` run at 05:15:48, arming check-ins at 06:36. Its next JVM, the build of `fortress-base40`, started at 08:19:38. |

No other session wrote in the window. Climb batch 40's Fable check, `1da5c1be…`, wrote nothing between 01:01:19 and 09:07:10. No other project folder under `/root/.claude/projects/` has an entry between 05:10 and 08:20. The gate agent's own checks show no stray process:

- 07:05:48: `ps -eo pid,etime,args | grep -E "ant|java|fortress"` lists only `/opt/claude-code/bin/claude`.
- 07:22:31: load 2.91, from `testFast` and the distance stage.
- 07:57:07: load 2.54, from step 7.
- 08:10:14: load 1.31; `ps --sort=-pcpu` heads with the session's process at 1.2 %.
- 08:14:33, the walk check's start: 'loadavg 0.08 0.93 2.11' in its header.

Run 3's gate stage had the same arrangement. Its gate agent ran from 22:23:09 to 23:06:34 with the review beside it, from 22:23:11 to 23:11:42, and the commit agent followed, from 23:11:42 to 23:14:59. The only difference was in the commit stage: run 3 started its specification after the check, while run 4's `genSource` overlapped the check's last 9 s (C5), 16 s (C4) and 26 s (APL). That overlap cannot explain C5's first step, which took 13.6 s, all of it before 08:15:40. C5's own work began at 08:15:07, since it ended at 08:15:49 with a total of 42 s.

## 3. The paired measurement: A = `5591d372a1`, B = `f7f7f7edc4`

### Commands

Every run is under `nohup nice -n 19`, with `TMPDIR` set to B's `tmp/`. The scripts are in section 8.

    bash tmp/wt/pairs.sh 3 2               # round 1: A, B, A, B, A, B of mg-run.sh, then flat, apl, c5 alone: A, B, A, B
    bash tmp/wt/pairs.sh 3 3 "B A" -r2     # round 2: the same with B first, three pairs alone
    bash tmp/wt/count-pair.sh 2            # the count stage, explorations/coordinator/tools/checker-count/run.sh: A, B, A, B

"Together" is each tree's own `explorations/coordinator/tools/mg-run.sh <dir> <label> 1`, unchanged. "Alone" is `alone.sh`, which runs one program exactly as `mg-run.sh`'s `run()` runs it, with an empty private cache, the same directory, `FORTRESS_SOURCE_PATH` and `JAVA_FLAGS`, and timeout. `cpuwrap.py` records each run's wall time, its CPU (user plus system, over its waited children) and the 1-minute load at its start. It also records `/proc/stat` over the run: the CPUs busy on the whole machine and the steal share. Every program printed '7 PASS, 0 FAIL of 7 -- ALL PASS'.

### The three at once (`mg-run.sh`)

Each cell gives the program's `secs`, its in-program total, and its step 1 / step 2 ms.

| run | start | load | CPUs busy (machine) | steal | wall | CPU | APL | C4 | C5 |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 14:36:16 | 6.88 | 3.61 | 0.37 % | 76.5 | 174.7 | 77 (21; 5310/5117) | 69 (27; 8837/4987) | 65 (26; 10172/5982) |
| B1 | 14:37:33 | 7.52 | 3.90 | 0.49 % | 65.5 | 180.6 | 65 (21; 7205/5006) | 58 (24; 5124/6020) | 54 (25; 6243/5994) |
| A2 | 14:38:38 | 8.82 | 3.77 | 0.42 % | 64.5 | 167.5 | 64 (20; 6523/4450) | 56 (22; 6044/5059) | 54 (20; 6256/6096) |
| B2 | 14:39:43 | 7.98 | 3.49 | 0.24 % | 57.4 | 163.7 | 57 (17; 4909/4683) | 51 (23; 5033/4531) | 49 (24; 7009/4660) |
| A3 | 14:40:40 | 7.14 | 3.75 | 0.33 % | 58.5 | 167.4 | 59 (21; 5882/4587) | 53 (29; 8238/4819) | 50 (30; 10311/6059) |
| B3 | 14:41:39 | 7.76 | 3.46 | 0.32 % | 55.8 | 169.0 | 56 (17; 4874/4363) | 50 (21; 6067/4793) | 46 (20; 6651/4852) |
| B1' | 14:49:03 | 4.31 | 3.96 | 0.40 % | 94.9 | 172.7 | 95 (25; 6717/4925) | 87 (41; 11962/5270) | 84 (41; 13993/6858) |
| A1' | 14:50:38 | 8.55 | 3.96 | 0.32 % | 92.9 | 170.3 | 92 (25; 8410/4307) | 86 (40; 11338/7299) | 82 (43; 16693/8147) |
| B2' | 14:52:11 | 10.64 | 3.94 | 0.35 % | 74.9 | 168.3 | 75 (24; 8574/4317) | 69 (32; 7468/6394) | 64 (31; 9167/8615) |
| A2' | 14:53:26 | 10.79 | 3.89 | 0.47 % | 60.8 | 169.3 | 61 (21; 6168/4693) | 54 (27; 8290/5207) | 51 (26; 9923/6330) |
| B3' | 14:54:27 | 8.99 | 3.59 | 0.41 % | 64.9 | 167.7 | 65 (17; 4591/4150) | 60 (27; 7193/4448) | 57 (27; 12124/4949) |
| A3' | 14:55:32 | 8.89 | 3.69 | 0.32 % | 60.4 | 162.7 | 61 (19; 5250/4570) | 54 (22; 6353/4697) | 50 (22; 6265/6489) |

A: wall 58.5 to 92.9 s, mean 68.9 s; CPU 162.7 to 174.7 s, mean 168.7 s. B: wall 55.8 to 94.9 s, mean 68.9 s; CPU 163.7 to 180.6 s, mean 170.3 s.

### Each program alone

| program | A: wall, CPU (s), five runs | B: wall, CPU (s), five runs | load at start | A mean wall / CPU | B mean wall / CPU |
|---|---|---|---|---|---|
| C4 (`MicroGptFlatQuick`) | 26.1/47.2, 25.9/46.5, 29.2/50.7, 24.7/46.0, 27.4/50.9 | 26.8/50.9, 28.1/51.3, 27.6/48.0, 25.6/47.0, 25.9/46.9 | 2.64 to 8.31 | 26.7 / 48.3 | 26.8 / 48.8 |
| APL (`MicroGptAplQuick`) | 31.6/64.7, 36.3/66.0, 31.5/66.3, 32.1/67.3, 31.8/67.0 | 35.3/67.7, 39.2/65.4, 32.2/68.1, 32.8/69.0, 32.7/70.0 | 2.18 to 4.36 | 32.7 / 66.3 | 34.4 / 68.0 |
| C5 (`MicroGptQuick`) | 27.9/46.4, 35.1/47.6, 22.4/43.5, 24.7/48.5, 22.8/45.0 | 29.2/45.6, 30.7/45.4, 23.0/44.6, 24.5/49.7, 23.5/46.5 | 1.98 to 5.73 | 26.6 / 46.2 | 26.2 / 46.4 |

The in-program steps alone were 4.4 to 6.1 s (step 1) and 4.2 to 5.2 s (step 2) on both builds. The in-program totals were 14 to 18 s on both.

### The count stage (the checker, as the gate runs it)

| run | start | load | wall | CPU | table |
|---|---|---|---|---|---|
| A1 | 15:04:53 | 1.66 | 72.0 | 123.5 | '#total 0', '#crash none' |
| B1 | 15:06:05 | 1.50 | 71.4 | 122.2 | same |
| A2 | 15:07:17 | 1.34 | 71.8 | 121.0 | same |
| B2 | 15:08:28 | 1.89 | 70.6 | 117.3 | same |

### What it shows, and whether a quiet machine is needed

B is not slower. For the three at once, the mean wall is the same, 68.9 s, and B's CPU is 1 % more than A's. Alone, C4 and C5 differ by 1 % of CPU or less. APL alone used 2.7 % more CPU on B, but the five runs of each overlap (A 64.7 to 67.3 s, B 65.4 to 70.0 s). The count stage is equal. Run 4 was 1.7 times slower than run 3. A code cost of even 1.2 times would stand out of these runs at any of the loads seen here. So a quiet machine is not needed to clear the code of run 4's rise. One would be needed only to resolve a difference of a few per cent, such as APL's 2.7 %. That lies below what the check is for (P-30: "a major performance regression"), so it was not profiled: the brief asked for a profile only if B measured slower.

## 4. The cause

The machine caused the rise, through the VM's placement after the restart of 05:15:27 UTC on 2026-12-10. The clock did not cause it.

- The code is cleared (section 3).
- No other work ran beside the check, and run 3's gate stage had the same arrangement (section 2).
- On that placement a program with no code of the tree, `pdflatex`, ran 1.64 times longer than on run 3's host. The walk check ran 1.69 to 1.73 times longer, and the other Java steps 1.34 to 1.78 times (section 1).
- Two placements that both read "Intel(R) Xeon(R) Processor @ 2.10GHz" ran the same count stage in 90.2 s (before the restart) and 131 s (after it). The quick programs' second step took 6.0 s on the placement of 12-09 00:27, and 9.1 to 11.5 s in run 4.

What made that placement slow is outside what the VM recorded. The 2.10 GHz host's family and model number were never written down. The transcripts hold them only for the 2.30 GHz host, family 6, model 173, in five agents' machine lines of 2026-12-09. Neither `/proc/stat`'s steal nor the boot time was recorded with run 4's timings. Today's runs show 0.18 to 0.49 % steal on the 2.30 host. Whether the slow placement was another CPU generation behind the same model string, or a busier physical host, no record can tell.

**The fix.** No change of the tree. Section 6 gives a change to the check's printing, so that a timing names its placement. The batch-39d review's verdict, "The rise is the machine's", holds. Its mechanism, "a 2.10 GHz host in place of run 3's 2.30 GHz", does not: the clock ratio is 1.10, and the measured factor between hosts is 1.1 to 1.9.

## 5. The CPUs that each quick program uses, and the thread count

This section answers the coordinator's addition. Every run is on B, once each. `S4` is the one exception: it ran twice, because its first run started at load 8.11 against the others' 2.07 to 4.61, which made that run unclear. `threads.py` (section 8) reads every thread of every JVM below the run each 0.25 s, from `/proc/<pid>/task/<tid>/stat` (utime plus stime), and keeps each thread's last reading. Its sums for a run fall within 1 % of `cpuwrap.py`'s total (1.5 to 2.6 s short). In the tables below, "main" is the launcher's thread (`java`). It runs the load phase: parse, phases and, for APL, the template parser's generation and `javac`. "Pool" is walk's `FortressTaskRunnerGroup`, a `ForkJoinPool` (`interpreter/evaluator/tasks/FortressTaskRunnerGroup.java:16-31`), sized by `Driver.getNumThreads` from `FORTRESS_THREADS` (`interpreter/Driver.java:525-535`). It runs the program from `group.invoke(evTask)` (`Driver.java:561-569`). "JIT" is the `C1 CompilerThre`/`C2 CompilerThre` threads. "GC" is the `GC Thread#n`/`G1 …` threads.

### At `FORTRESS_THREADS=1`

Each program alone, one after another, form S1, 15:14:44, load 4.50:

| program | wall (secs) | CPU (s) | cores busy | main | pool (workers with CPU) | JIT | GC |
|---|---|---|---|---|---|---|---|
| C4 | 25 | 45.7 | 1.93 | 5.9 | 17.3 (1) | 20.0 | 2.5 |
| APL | 32 | 64.9 | 2.07 | 10.7 | 19.2 (1) | 31.2 | 3.6 |
| C5 | 23 | 45.1 | 2.00 | 6.1 | 15.9 (1) | 20.9 | 2.1 |

The same three at once, `mg-run.sh`, form T1, 15:09:45, load 2.07:

| program | wall (secs) | CPU (s) | cores busy | main | pool | JIT | GC |
|---|---|---|---|---|---|---|---|
| APL | 56 | 66.0 | 1.19 | 11.5 | 18.6 (1) | 32.9 | 2.8 |
| C4 | 43 | 48.6 | 1.15 | 6.6 | 18.4 (1) | 21.6 | 1.8 |
| C5 | 41 | 46.5 | 1.15 | 6.5 | 15.6 (1) | 22.4 | 1.9 |

The check is not single-threaded. Walk has one pool thread at `FORTRESS_THREADS=1`, and one program alone keeps about two cores busy. About one core is walk's: the main thread during the load, then the single pool worker. About one more is the JVM's own: 20 to 31 s of JIT compiling (two C2 threads and one C1 thread) and 2 to 4 s of GC, about as much CPU as walk's own threads. So the three at once ask for about six cores of four. Each ran at 1.15 to 1.19 cores, and APL took 56 s against 32 s alone. With two programs, about four cores of demand met four cores. That is why the two-program check was a fair measure and the three-program one is not.

### At `FORTRESS_THREADS=4`

| form, start, load | program | secs | in-program total; step 1/2 ms | CPU (s) | pool (workers with CPU) | JIT |
|---|---|---|---|---|---|---|
| T4, three at once, 15:10:42, 4.61 | APL / C4 / C5 | 75 / 55 / 45 | 34; 4205/4940 · 33; 5116/4013 · 24; 5524/4258 | 105.7 / 69.5 / 53.5 | 55.7 (11) / 40.2 (12) / 24.5 (9) | 35.3 / 20.4 / 21.0 |
| S4, one after another, 15:11:58, 8.11 | APL / C4 / C5 | 68 / 62 / 35 | 48; 5161/4751 · 51; 5786/4833 · 27; 4836/3740 | 136.7 / 130.7 / 83.4 | 91.5 (12) / 95.7 (13) / 52.0 (12) | 31.6 / 21.3 / 21.4 |
| S4 again, 15:16:23, 2.30 | APL / C4 / C5 | 63 / 56 / 32 | 36; 4256/4150 · 47; 5260/4344 · 24; 4756/4208 | 110.3 / 113.6 / 65.8 | 61.4 (11) / 86.4 (12) / 36.3 (11) | 33.3 / 19.5 / 21.4 |

At four threads each program alone took about twice as long as at one: APL 63 s against 32, C4 56 against 25, C5 32 against 23, in the S4 run at load 2.30 against S1 at 4.50. Its two timed steps took no longer. The extra time is in the rest of the program: the in-program total was 24 to 47 s against 15 to 17 s, from the loader, the corpus and the comparisons over the 4,192 parameters. The pool ran 11 to 13 workers with CPU for a pool of four, and the whole spent 57 to 84 s of system CPU against 3.4 s at one thread. So walk's parallel parts do not pay for these programs. Section 7 lists this under "For FACTS". This probe did not look for the cause.

## 6. The check's form: a recommendation

This section answers the curator's addition, through the coordinator. All the forms ran on B on the 2.30 GHz host, beside climb batch 40's two agents. The spreads below take the A and B runs of section 3 together, since they measure alike.

| form | runs | whole check, wall | APL | C4 | C5 | load at start |
|---|---|---|---|---|---|---|
| T1: three at once at 1 thread (today's) | 13 | 55.8 to 94.9 s (57.0 s at load 2.07) | 56 to 95 s (×1.70) | 43 to 87 s (×2.02) | 41 to 84 s (×2.05) | 2.07 to 10.79 |
| S1: one after another at 1 thread | 1 whole run; 10 runs of each program alone | 80.2 s at load 4.50 (the program means of section 3 sum to 87 s) | 31.5 to 39.2 s (×1.24) | 24.7 to 29.2 s (×1.18) | 22.4 to 35.1 s (×1.57; 22.4 to 30.7 without the one run at 3.9 busy CPUs) | 1.98 to 8.31 |
| T4: three at once at 4 threads | 1 | 76.3 s | 75 s | 55 s | 45 s | 4.61 |
| S4: one after another at 4 threads | 2 | 165.9 s and 151.6 s | 68, 63 s | 62, 56 s | 35, 32 s | 8.11, 2.30 |

The curator expected the three one after another at four threads to take no longer than side by side. Measured, they took 152 to 166 s against today's 57 s, because walk at four threads runs these programs about twice as long (section 5).

**Recommended: S1.** Run the three one after another, each at `FORTRESS_THREADS=1`, each from its empty private cache as now.

- Each program then has the machine to itself: about two cores, of which one is the JIT's. Its time no longer depends on the other two programs. Its spread under loads of 2 to 8 was 1.2 to 1.6 times, against 1.7 to 2.0 times for side by side.
- It costs about 20 to 25 s more than today's form on this host: 80 to 87 s against 57 to 69 s. That stays under P-30's two minutes on a 2.30 GHz host. On a placement like run 4's, 1.6 to 1.9 times slower, it would take about 130 to 165 s, so the two-minute limit holds for the fast placement only.
- It adds no lock, no repeat and no wait for an idle machine. It is the same three runs in sequence.

**What `mg-run.sh` should print** for the comparison, one line for each program after its run, from what the script already has:

    MicroGptAplQuick secs=32 total=17 step2=4628ms threads=1 load=4.50 | Intel(R) Xeon(R) Processor @ 2.30GHz 2300.000 MHz family 6 model 173 boot 2026-12-10T12:49Z | last landing (climb-batch-39d): secs=93 step2=9118ms on Intel(R) Xeon(R) Processor @ 2.10GHz 2100.000 MHz | another host: no ratio

The line holds each program's `secs`, its second step's ms, the thread count and the 1-minute load at its start. It also gives the CPU's model name, MHz, family and model (`/proc/cpuinfo`'s `cpu family` and `model`), and the boot time (`uptime -s`). The placement changes only at a VM restart, so the boot time tells two placements with the same model string apart. Last, it gives the last landing's line for the same program, read from the newest `climb-batch-*/gate/summary.txt`, and a ratio only when the two lines name the same host. The second step is the steadiest figure: it took 4.2 to 5.2 s alone across 30 runs at loads 2 to 8, with the JIT warm and no load phase. The gate summary's `# microgpt-walk` lines should carry these lines, not only `VERDICT:` and `rc= secs=`, which name no host (the batch-39d review's Part 2, process finding 2, asks for the same). The commit stage's `ant tex` time, 39 to 42 s on the 2.30 host and 64 s on run 4's placement, involves no code of the tree. It is a free measure of the host's speed and could be printed beside the check.

This is a recommendation; the form is the curator's decision (section 7, "Questions for the curator").

## 7. Points for the record

**Defects.** None in the tree. The code at `f7f7f7edc4` measures alike `5591d372a1` (section 3).

**Decisions.**
- I measured on B's and A's own builds, not on the base builds `fortress-base39d`/`fortress-base40`, because the brief forbids runs in `fortress-base40`. The two worktrees are built at the same commits.
- Every run went under `nice -n 19` beside the batch (fortress-repo `session.md`). So these are screening measures under load 1.98 to 10.79, as the brief allows.
- I did not profile with JFR. The brief asks for a profile only if B is slower, and B is not.
- I stopped the four-forms script after its first round, when the coordinator's last message asked for one run of each measurement. I repeated S4 once, because its first run started at load 8.11. Round 2 of the A/B pairs (B first) had already run before that message. It is kept, and it agrees with round 1.

**Sentences of the specification made false.** None.

**For FACTS.**
1. On B at `FORTRESS_THREADS=1`, each quick microGPT program alone keeps about two cores busy (1.93 to 2.07). Walk's main thread and its single pool worker use 22 to 30 s of CPU. The JVM's JIT threads (two C2, one C1) use 20 to 31 s, and GC 2 to 4 s. So the three at once ask for about six cores of four, and each program's time depends on the other two. Evidence: `threads.py` over `alone.sh` and `mg-run.sh` on `f7f7f7edc4`, 2.30 GHz host, once each (section 5). Limit: measured once, at load 2.07 and 4.50. A later worker would get wrong the reading that `FORTRESS_THREADS=1` means one busy core.
2. Under walk at `FORTRESS_THREADS=4`, each quick program alone takes about twice its wall time at 1 thread (APL 63 against 32 s, C4 56 against 25, C5 32 against 23). Its two timed steps take no longer. The rest of the program takes 24 to 47 s against 15 to 17 s. The pool runs 11 to 13 workers with CPU for a pool of four, with 57 to 84 s of system CPU. Evidence: section 5, two runs at loads 8.11 and 2.30, on `f7f7f7edc4`. A later worker would get wrong the choice to raise the walk check's thread count for speed. The cause was not investigated.
3. VM placements that report the same `model name` ("Intel(R) Xeon(R) Processor @ 2.10GHz") ran the gate's count stage in 90.2 s (12-10, before 05:15:27, A's code, load 0.26) and 131 s (after it, with nothing beside it). On the 2.30 GHz host the count stage takes 70.6 to 72.0 s on both A and B. Evidence: rung C's REPORT.md, section 6; `climb-batch-39d` gate file times; section 3. Limit: one run per placement. A later worker would get wrong a comparison of timings across a VM restart by the model name alone.
4. The walk check and the count stage take the same time on `5591d372a1` and `f7f7f7edc4` (section 3, 12 runs of the check, 10 of each program alone, 4 of the count stage, under load).

**Commands worked out.**
- `python3 -I cpuwrap.py <label> -- <cmd>`: the wall time, the children's CPU, the load at start and end, and `/proc/stat`'s busy CPUs and steal over a run (section 8).
- `python3 -I threads.py <label> -- <cmd>`: the CPU of each JVM below a run, by thread class (section 8).
- A transcript's Bash calls in a time window, with their result times: a Python read of each line's `timestamp`, its `tool_use` blocks named `Bash`, and its `tool_result` blocks by `tool_use_id`. Also the window of each `.jsonl` under `/root/.claude/projects/*/` (`os.walk`, the first and last `timestamp` within the window).

**Rules for the skills.**
- `references/records.md`, "Timings and citations": name with each timing the boot time (`uptime -s`) and the CPU's `cpu family` and `model` as well as its model name and MHz. Compare a timing only with one from the same placement. Evidence: item 3 above.
- `references/interpreter.md` says "If it is unset, the pool has half the CPUs" and implies one busy core at `FORTRESS_THREADS=1`. Add that the JVM's JIT keeps about one more core busy per program (item 1).

**Questions for the curator** (decisions not taken).
- The check's form: S1 (one after another at 1 thread, about 80 to 87 s on the 2.30 host, each program's time its own) or today's T1 (57 to 69 s, each time depending on the other two). S1 is recommended. On a slow placement S1 may pass P-30's two minutes.
- What `mg-run.sh` and the summary's `# microgpt-walk` lines should print: the line in section 6, with a ratio only against the same host.

## 8. The scripts

All of them were kept under B's `tmp/wt/`, which is scratch.

`cpuwrap.py`:

    import os, sys, time, resource, subprocess
    lab = sys.argv[1]; cmd = sys.argv[sys.argv.index('--') + 1:]
    def stat():
        f = open('/proc/stat').readline().split()[1:]
        v = list(map(int, f)); return v
    def la(): return open('/proc/loadavg').read().split()[0:3]
    s0 = stat(); l0 = la(); t0 = time.time(); st = time.strftime('%H:%M:%S', time.gmtime(t0))
    rc = subprocess.call(cmd)
    t1 = time.time(); s1 = stat(); l1 = la()
    ru = resource.getrusage(resource.RUSAGE_CHILDREN)
    d = [b - a for a, b in zip(s0, s1)]; tot = sum(d[:8]) or 1
    busy = (d[0] + d[1] + d[2] + d[5] + d[6]) / tot * 4       # user nice system irq softirq, of 4 CPUs
    print(f"TIMING {lab} start={st} wall={t1-t0:.1f} cpu={ru.ru_utime+ru.ru_stime:.1f} user={ru.ru_utime:.1f} sys={ru.ru_stime:.1f} "
          f"load0={'/'.join(l0)} load1={'/'.join(l1)} busyCPUs={busy:.2f} steal%={d[7]/tot*100:.2f} rc={rc}", flush=True)

`alone.sh <tree> <flat|apl|c5> <work-dir> <label>`, one program as `mg-run.sh`'s `run()` runs it:

    set -u
    TREE=$1; K=$2; W=$3; L=$4
    cd "$TREE"
    export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH" FORTRESS_HOME="$TREE"
    unset JAVA_TOOL_OPTIONS
    export FORTRESS_THREADS=${WT_THREADS:-1}
    case $K in
      flat) D=explorations/run-c4/src; P=MicroGptFlatQuick.fss; SP= ;;
      apl)  D=explorations/apl/mg; P=MicroGptAplQuick.fss; SP= ;;
      c5)   D=explorations/run-c5/fable; P=check/MicroGptQuick.fss; SP="src;lib;../../run-c4/src;../src" ;;
    esac
    mkdir -p "$W"; W=$(cd "$W" && pwd)
    t=$(basename "$P" .fss)
    R=$(mktemp -d "$W/run-$t-XXXX"); C="$R/caches"; T="$R/tmp"; mkdir -p "$C" "$T"
    printf '\0\0\0\0' > "$C/global.map"
    o="$W/$t.txt"
    {
      bash explorations/compile-ladder/rung-flat-tower/machine.sh "$L $t"
      start=$(date +%s)
      ( cd "$D" || exit
        [ -n "$SP" ] && export FORTRESS_SOURCE_PATH=";$SP;$(sed -n 's/^fortress\.source\.path=;*//p' "$FORTRESS_HOME/default_repository/configuration")"
        FORTRESS_CACHES="$C" JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T ${JFR_FLAGS:-}" \
          timeout -k 10 600 "$FORTRESS_HOME/bin/fortress" "$P" < /dev/null )
      echo "rc=$? secs=$(( $(date +%s) - start ))"
    } > "$o" 2>&1
    grep -q -- '-- ALL PASS' "$o" && grep -q '^rc=0 ' "$o"

`seq.sh <tree> <threads> <work-dir> <label>`: `for k in flat apl c5; do WT_THREADS=$2 bash alone.sh $1 $k $3 $4; done`.

`pairs.sh <rounds together> <rounds alone> [order] [tag]`. For each round, and for x in the order (default `A B`), it runs `python3 -I cpuwrap.py together$tag-$x$i -- bash $TREE_x/explorations/coordinator/tools/mg-run.sh <dir> wt-$x$i 1`. Then, for each of flat, apl and c5, for each round and x, it runs `python3 -I cpuwrap.py alone$tag-$k-$x$i -- bash alone.sh $TREE_x $k <dir> wt-$x$i`. After each run it prints each program's `rc= secs=`, `total` and the two steps' ms from its output.

`count-pair.sh <rounds>`. For each round, and for x in A B, it sets up the call in tree x as `build-and-caches.md` says, then runs `python3 -I cpuwrap.py count-$x$i -- bash explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`.

`forms.sh`. For T1 and T4 it runs `python3 -I cpuwrap.py <form> -- python3 -I threads.py <form> -- bash $B/explorations/coordinator/tools/mg-run.sh <dir> <label> <threads>`, and for S1 and S4 the same with `bash seq.sh $B <threads> <dir> <label>`.

`threads.py`:

    import os, sys, time, subprocess
    lab = sys.argv[1]; cmd = sys.argv[sys.argv.index('--') + 1:]
    HZ = os.sysconf('SC_CLK_TCK')
    def kids(root):                       # every process below root
        pp = {}
        for p in os.listdir('/proc'):
            if not p.isdigit(): continue
            try:
                s = open(f'/proc/{p}/stat').read(); pp[int(p)] = int(s[s.rindex(')') + 2:].split()[1])
            except Exception: pass
        out, todo = set(), [root]
        while todo:
            x = todo.pop()
            for c, q in pp.items():
                if q == x and c not in out: out.add(c); todo.append(c)
        return out
    def cat(c):
        if c.startswith(('C1 CompilerThre', 'C2 CompilerThre')): return 'jit'
        if c.startswith(('GC Thread', 'G1 ')): return 'gc'
        if c in ('VM Thread', 'VM Periodic Tas', 'Signal Dispatch', 'Finalizer', 'Reference Handl', 'Common-Cleaner',
                 'Notification Th', 'Attach Listener', 'Service Thread', 'Monitor Deflati', 'Sweeper thread'): return 'vm'
        if c.startswith('ForkJoinPool'): return 'pool'
        return 'prog'
    t0 = time.time(); l0 = open('/proc/loadavg').read().split()[0]
    p = subprocess.Popen(cmd); procs = {}; ks, lastscan = set(), 0
    while p.poll() is None:
        now = time.time()
        if now - lastscan >= 1: ks, lastscan = kids(p.pid) | {p.pid}, now
        for pid in ks:
            try:
                if os.readlink(f'/proc/{pid}/exe').split('/')[-1] != 'java': continue
                d = procs.get(pid)
                if d is None:
                    a = open(f'/proc/{pid}/cmdline').read().split('\0'); nm = [x for x in a if x.endswith('.fss')]
                    d = procs[pid] = {'name': os.path.basename(nm[-1]) if nm else ' '.join(a[-2:]), 'first': now, 'thr': {}}
                d['last'] = now
                for tid in os.listdir(f'/proc/{pid}/task'):
                    try:
                        s = open(f'/proc/{pid}/task/{tid}/stat').read()
                        comm = s[s.index('(') + 1:s.rindex(')')]; f = s[s.rindex(')') + 2:].split()
                        d['thr'][tid] = (comm, int(f[11]) + int(f[12]))       # utime + stime, in ticks
                    except Exception: pass
            except Exception: pass
        time.sleep(0.25)
    # then, per JVM: the sum of each class's last readings, divided by HZ, and the sum over the JVM's sighted span
