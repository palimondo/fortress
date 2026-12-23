<!-- How many batch agents to run at once on the machine of 4 CPUs and 15 GB: four for climb batch 42 run 4's skeptics; for the next run's rung workers three, or four once a limit of two 4 GB JVMs at a time is in the tools; measured on the first launch of run 4, which ran eight at once, against the resume and runs 2 and 3, which ran two; 2026-12-22. -->

# How many agents at once

Written 2026-12-22 for the coordinating session, then the curator. It sets `args.lanes` of `climb-batch-workflow.js`. No command was run for it beyond reading transcripts and logs.

## Where it stands, 2026-12-23

- **Four at once, the rung workers too,** by the curator's word of 12-23. Climb batch 43's run 1 was the first to do so: four fit, with no agent's program killed for memory (`../../reviews/workflow-redesign-2026-12-23/REPORT.md`, "Where it stands" and section 7). So "three" for workers, below, is overtaken.
- The lock for two 4 GB programs at once (the last section) was not needed and is not built. The rebuilt workflow keeps no log of the load; it asks once, at a run's end, whether the system killed a program.
- What stays: eight is wrong; a timing beside other lanes compares only with one taken in the same window; the disk is a limit of its own.

## The answer

- **The skeptics of run 4, now: `lanes: 4`.** Expect the eleven to take about two thirds of the time that two lanes would take, roughly 3 to 5 hours against 4 to 7. A fifth lane gains 15 minutes in one replay below and loses time in the other, with more kills for memory.
- **The rung workers of the next run: `lanes: 3` with the tools as they are, or 4 once the tools let only two of the 4 GB JVMs run at once.** Workers run more commands side by side than skeptics do, so four of them can fill the memory.
- **Eight is wrong for both.** Four agents already keep the four CPUs nearly full, and eight lose work to kills.
- The true limit is memory, and then CPU, not the number of agents. The limit on the 4 GB JVMs is the better control (last section).

## What eight at once did (22:33 to 00:55 UTC, 2026-12-20 to 21)

A recording of the load exists after all: the agents printed `uptime` and `free` as they worked, 75 readings under eight.

| | eight at once | two at once (run 4 resumed) | two (runs 2 and 3) |
|---|---|---|---|
| load average over 15 minutes, median (highest) | 19.6 (26.0) | 6.0 (12.5) | 4.1 and 3.7 (9.2) |
| memory in use, median (highest) of `free` | 9 GB (13) | not usable: many readings are copies of old output | 1 GB (5) |
| processes killed by the kernel for memory | at least 18 | none | none |

**The same commands on the same base took 2 to 4 times as long as with two.**

| command | eight | two (run 4 resumed) |
|---|---|---|
| count stage (`checker-count/run.sh`) | 452 to 591 s, median 540 (11 runs) | 221 to 297 s, median 267 (6 runs) |
| `ant testQuick` | 2,854 and 2,921 s | 733 to 1,107 s (5 runs) |
| `ant testSpecData` | 421 s | 114 and 116 s |
| `AnyType` in the one library's build | 50 to 378 s, median 277 (12) | 44 to 172 s, median 64 (9) |
| `FortressBuiltin` in it | 98 to 190 s, median 142 (13) | 41 to 99 s, median 49 (9) |
| `FortressLibrary` in it | 381 and 502 s (2 finished) | 211 to 356 s, median 251 (9) |
| `ant compileAll` after an edit | median 289 s (24) | 69 and 96 s; 15 to 72 s in runs 2 and 3 |

The control is one count stage that rung G3 started at 22:35, before the others had started a heavy command: 190 s, on the same boot as the 540 s. So the difference is the load, not the host. Under eight a count got 0.5 of a CPU, where it uses 1.2 to 1.6. Its CPU time did not grow (median about 280 s, against 310 s with two), so sharing the CPUs cost no extra CPU time. The loss was in what was killed.

**What was killed.** The shell commands share a memory limit of 13.35 GiB (the cgroup `claude-code-bash`), and the kernel kills the largest process when they pass it. The victims held 2.6 to 4.2 GB each, all JVMs started with `-Xmx4g`:

- the distance stage: all 5 runs that were started were killed, so no rung had a distance table when the launch was stopped; under two lanes, 9 of 9 finished;
- the count stage: 6 runs;
- the build of the one library: 7. None of the builds that step 7's tool (`suite-compiled/run.sh`) started finished (7 logs): they were killed, met the tool's limit of 900 s, or were stopped by their agent as too slow. Under two lanes, 9 of 9 finished.

The killed runs whose logs are left had run 9 minutes each on average, at least 13 % of all the time that commands ran. Agents also held back by hand: rung Z4 spent 8 % of its time in loops that waited for free memory.

**Finished work.** No rung of the eight finished in 2 h 22 min. In the same span from their start, two lanes finished four rungs in run 2 and two in run 3. When the eight were taken over, they needed another 749 agent-minutes at two lanes. The three rungs that two lanes started from nothing in that run took 102, 100 and 27. The evidence does not give a clean rate of work per hour: the launch was stopped by hand, and its first hours held more editing and fewer suites than the resume did.

## Where an agent's time goes

By the transcripts, from the first answer to the last, with parallel commands counted once:

| agent | runs | time | waiting on the model | waiting on commands |
|---|---|---|---|---|
| rung worker, eight at once | 8, stopped | 142 min | 21 % | 77 % |
| rung worker, two at once | 33 | 76 min | 30 % | 69 % |
| skeptic, two at once | 24 | 40 min | 45 % | 52 % |
| gather | 2 | 58 min | 53 % | 45 % |
| gate | 2 | 86 min | 5 % | 95 % |
| review, beside the gate | 2 | 87 min | 25 % | 74 % |

Everything else (short commands, file reads) is 1 to 3 %. The model answered at the same speed under eight: 6,400 tokens a minute of model time, against 7,000.

**What the commands use** (`time`, run 4's rung A3 under two lanes, user and system time over real): count 1.4 CPUs (1.2 to 1.6 in the other rungs), distance 1.3, `testQuick` 1.8, `testOneLibrary` 1.6, `testSystem` 2.7, the demos 1.3, step 7's suite 1.6. The count, the distance and the one library's build reach about 4 GB each. An `ant` suite runs up to five JVMs of 0.6 to 1.1 GB.

**How full two lanes left the machine.** The resumed workers ran 2.1 heavy commands at once between them, because each starts several suites side by side. They asked for about 3.3 CPUs, and used about 2.9 of the 4. So in a stage of closing checks, no number of lanes can gain more than about 1.4 times. Skeptics and fresh workers in runs 2 and 3 used 2.0 to 2.5, which leaves room for 1.6 to 2 times.

## The replay

`parallel-lanes-2026-12-22-sim.py` replays each agent's own sequence of model time and commands at other numbers of lanes. Commands share 4 CPUs. A kill sets its agent back 8 minutes. At two lanes it gives back what was observed (307 minutes against 306, 486 against 485, 305 against 316, 512 against 492).

Run 4's tree checks more slowly than runs 2 and 3's, so their command times are stretched by 1.6, about the ratio of the suites' medians. Minutes for the whole stage, with the range from the likelier to the worst guess of the kills:

| lanes | run 3's skeptics | run 2's skeptics | run 3's workers | run 2's workers |
|---|---|---|---|---|
| 2 | 404 | 244 | 671 | 432 |
| 3 | 304 | 190 | 515 to 541 | 354 |
| 4 | 260 to 292 | 165 | 497 to 821 | 323 to 333 |
| 5 | 267 to 338 | 150 | 654 to 799 | 287 to 318 |
| 8 | 281 to 318 | 141 to 150 | 767 to 810 | 348 to 387 |
| 4, no kills, commands wait for memory | 265 | 165 | 486 | 317 |

For the resumed, check-heavy workers of run 4, no number of lanes beats two by more than about 1.25 times, even without a kill.

## How sure, and what would show it wrong

- Fairly sure: for skeptics, four beats two, and eight does not beat four by much. The skeptics of two runs agree.
- Less sure: three against four for workers. It turns on how often four agents' peaks of memory meet, and nobody has run three or four here. The memory figures in the replay are peaks for each kind of command, not measured curves, and the kill rate is fitted to one launch at eight.
- The eight and the two of run 4 ran on two boots of the machine (it restarted at about 01:31 UTC), both at 2.1 GHz. The control above is within one boot.
- The two launches did not do the same work. The command tables above compare like with like. The rungs' finishing times do not.
- The timings that a rung reports (P-148's smoke timing) mean nothing at a load of 20. At four lanes they will still move, so a base and a change must be timed in the same window.

Signs that four is too many for the skeptics: `dmesg | grep -c 'Memory cgroup out of memory'` above zero, or `rc=137` in a skeptic's log. If two kills come within an hour, resume with 3. This loop records what was missing this time, at no cost:

    while sleep 30; do echo "$(date -u +%T) $(cut -d' ' -f1-3 /proc/loadavg) $(cat /sys/fs/cgroup/memory/process_api/*/claude-code-bash/memory.usage_in_bytes)"; done >> tmp/machine-load.txt

The usage it prints includes the file cache, so read it against `free`.

**The disk is a second limit, whatever the lanes.** 9.8 GB is free now. Run 3's disk went from 12 GB at its first skeptic to 6 GB at the gate. The resume returns run 4's disk check from the journal (26.5 GB, on 2026-12-20), so the script will not notice.

## The limit on heavy commands

The smallest change that would make four lanes safe for workers: before the JVM with `-Xmx4g` starts in `checker-count/run.sh`, `distance/run.sh` and the one-library build of `suite-compiled/run.sh`, take one of two lock files in `/tmp` with `flock`, and print how long it waited. These three tools started at least 14 of the 18 killed processes. The locks sit inside the tools, so no brief changes.

- Two such JVMs (8 GB) leave 5 GB for the suites' smaller ones.
- The wait must fall outside the tool's own `timeout`, and outside the time that a rung reports.
- It works only in worktrees seeded from a base that has it, so it helps the next run and not run 4's skeptics.
- It is not built or tested.
