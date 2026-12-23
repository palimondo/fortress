<!-- Each time since August 2026 that running tests or test programs several at once was raised, measured or decided, and what of it touched the gate's step 7 (nothing beyond its two queues): a Sonnet scout, 2026-12-23, at the curator's question of 08:40 UTC. -->

# Running test programs several at once: what was investigated (searched 2026-12-23; no build, no test run)

## What he most likely remembers (my inference)
Two episodes fit "in parallel, threads equal cores". Neither covers step 7.

A. 2026-08-21, the test-suite speed-up: 4 processes for 4 CPUs, 1 Fortress thread each. The closest to the same programs (testSystem runs `tests/` under walk).
B. 2026-12-10, the microGPT walk check: "normal thread count that takes the full machine" against side by side. The closest to his wording about thread count.

## 1. Each time it was raised

### 2026-08-21: testFast tracks and testSystem shards (built)
His words (branch `transcripts`, session bdff267d):
- 17:52: "The tests are always running for quite long. Can't we improve the test suite runtime?"
- 19:27: "OH, do the full optimization, all your suggested parts, not just first one;-)"
Record `explorations/test-suite-speedup.md`; commit `e0f550094e` (also `4b1e500ca9`, one cache wipe).
- At once: 4 JUnit tracks of testFast; 4 shards of testSystem, `FORTRESS_THREADS=1` each, private caches.
- 4 CPUs, JDK 25: testFast 8m53s -> 5m23s (11 min before the one-wipe change); tracks 300, 243, 321, ~40 s; user time 17m39s.
- testSystem 2m08s -> 2m08s, no gain: "the interpreter's work-stealing runtime already saturated the machine ... (~404 s user either way)". Kept for cache isolation. No memory figure.
- Rejected there: threading tests inside one JVM (global System.out swap, static singletons); `run` cannot reuse a JVM ("Second classloader detected!!").
- Decided: his go for all parts.

### 2026-09-17: the two suites at once, and rungs side by side
- `explorations/coordinator/iteration-cost.md` D-T5 (line 132): refused testFast beside testSystem (shared folders, little to gain; study evidence 01 says 29 s). Line 126 (D-T2) advised against FORTRESS_THREADS > 1.
- His words 15:27 (live transcript, dictated): "we have the option to do things in, in parallel" (about rungs in worktrees). Built as the batch workflow.

### 2026-09-19 and 10-08: Fortress threads inside the suites (not processes)
- 09-19 06:54: "So I'm leaning towards running parts of that with higher thread count."
- 10-08 `process-engineering/suites-at-four-threads.md`: both suites green at 4 threads; became P-125 (`FORTRESS_THREADS=4` pinned in build.xml). testSystem then = 4 shards x 4 threads.
- 10-08 `build-efficiency.md` 8.1: warm shard caches, testSystem 2m21s -> 1m11s, measured, not built.

### 2026-09-29: probes side by side
- 11:12: "I don't want to put in a general rule that would slow down progress r running parallel." Workers' probes have used `xargs -P 2/3/4` on Fortress programs since at least 09-27 (no timing study).

### 2026-10-16: asked whether the suites already share one compiler
- 07:45: "So you are saying that we have already parallelized the runs of the test suite, and that this ... is already the same compiler instance per shard". Answer 07:47: yes in parallel; one JVM per suite/shard; each compiled test's run step is a fresh JVM.
- 11-24 `process-engineering/fresh-jvm-commands.md`: resident compiler not worth it (P-150).

### 2026-12-08 to 12-10: the microGPT walk checks (measured, decided, built)
- 12-08 22:41: "They should all run in parallel, because if they are already multi-threaded, then it would probably not help us on a machine like this one. I believe this has only 4 cores." Commit `fdf26a6c05`: three at once 106-117 s (pair alone 53 s).
- 12-10 15:07: "but also 4 threads should be parallel, so wouldn't it be faster to run them at normal thread count that takes the full machine and run them in sequence? Like, let that worker figure that out."
- `explorations/perf-probes/walk-check-time/REPORT.md` sections 5-6, 2.30 GHz, 4 CPUs:

| form | whole check, wall | APL / C4 / C5 s |
|---|---|---|
| 3 at once, 1 thread | 57-95 s | 56-95 / 43-87 / 41-84 |
| 1 after another, 1 thread | 80 s (load 4.5) | 32 / 25 / 23 |
| 3 at once, 4 threads | 76 s | 75 / 55 / 45 |
| 1 after another, 4 threads | 152-166 s | 63-68 / 56-62 / 32-35 |

  One program at 1 thread keeps ~2 cores busy (walk ~1, JIT+GC ~1). At 4 threads each took about 2x as long, 57-84 s system CPU against 3.4 s; cause not looked for.
- Built: `f3d5bfd10f` (mg-run.sh one after another, 1 thread).

### 2026-12-20 to 12-23: agents and the batch's end
- 12-21 10:27: "make it match the number of cores is my point." Agents, not programs: 4 lanes (`6f3d58c5d9`).
- 12-22 `process-engineering/parallel-lanes-2026-12-22.md`: 8 agents: >=18 processes killed; shell memory limit 13.35 GiB; step 7's suite used 1.6 CPUs.
- 12-22 `52caefb6c8`: team demos two at a time (`run-demos.sh`); commit says "Tried on a stub of bin/fortress, not yet on walk."
- 12-23 03:21: "Can't we speed up tail end of climb batch workflow by parallelizing independent parts?" 03:41: "... But not compromise integrity."
- 12-23 `80d2a9b806` (testFast longest track first), reverted `2268fffcaa`, held as patch D.
- 12-23 study: patch A, step 7 in several lanes, a stub, not on main; gain estimated 20-25 min from load, not run (`evidence/06`, 1st table and section A).
- 12-23 08:40 (today): "Didn't we investigate running these in parallel at the count of threads equal cores? (Scout go)"

## 2. Step 7 alone, September to 2026-12-22
I found NO investigation, proposal or measurement of more than its two queues.
- 11-24 `suite-compiled/README.md`, "The gate's minutes" (`0308671be8`): weighed two libraries one after the other (~15 min against 8m19s side by side) and four other variations; not more queues.
- The driver is a serial loop from the first ladder (`07345e5b62`, 09-17); no written reason.
- Nearest thing: 12-22 compile of 39 listed programs in ONE JVM (one after another, a probe on checker cost): 58 s CPU against 76 s with patches (`perf-probes/checker-library-growth`; coordinator transcript 12-22 11:40). Not parallel.
- The study of 12-23 reports the same ("A run or a proposal of more than one queue for one library before 2026-12-22": not found, evidence 02).
Looked: his messages (`origin.kind=human`) in the backup's top-level and `.parts` transcripts and branch `transcripts`; text, prompts and commands of all backup jsonl lines naming step 7 / suite-compiled / "compiled suite", filtered for parallel words; INDEX `index:parallel`, `index:suite`; git log of the two scripts and build.xml; the listed reports.
Limits: commit `077ca259a5` of `transcripts-blinded` not extracted separately (the backup's worktree gave human messages for 10-22 to 12-06); the text filter needed both words in one paragraph.

## 3. Gain or cost of several of these programs at once
None for step 7's compiled programs: no seconds, no memory per program, no count of failures or timeouts.
Nearby evidence, not a substitute:
- Two queues side by side: 6m28s (136 prelude) beside 167 s + 5m32s (91 one-library), 8m19s whole (11-24). One queue since 12-19 is ~433 programs vs 3.
- Climb batch 40b's second gate: step 7 ran 2 h at load 15-24, 395 programs, green, no timeout (`evidence/02`, 13).
- Heaps: step 7's programs 2 GB, run steps and library build 4 GB; real peak per program not recorded. Time limit 120 s; `RationalTest` took 88, 108, 78 s in the last three runs.
- Walk (other path): 4 shards no gain (08-21); 3 programs at once on 4 CPUs each ~1.7x slower (12-10).
- Smallest test proposed: three slow compiles at once, each in its own pristine copy, ~3 min (`evidence/02`, "What only a measurement would settle", 1).

## Against the study of 12-23
It already has both episodes: his 08-21 and 12-10 words are quoted in `evidence/01-words-and-choices.md` (lines 55, 159), and `test-suite-speedup.md` and `walk-check-time/REPORT.md` are cited in `evidence/00-start`. My added detail is the thread-count table of the 12-10 probe and the 08-21 no-gain result for the shards; a grep found no other mention of either in the study's answer on step 7.
