# Step 7 with one, two and three programs at a time, 2026-12-23, 10:39 to 10:59 UTC

**Two queues would end the whole step's programs in about 34 minutes instead of 48, three in about 32.** No verdict changed, nothing timed out, and memory is no obstacle. The gain stops there because one program at a time already keeps 2.7 of the four processors busy, not 1.7, so no number of queues can make the step more than about 1.5 times as fast.

## The runs

46 programs of the one library's list of this morning's gate: 42 by one in twelve (lines 6, 18, ... 498 of the 501), and the four slow ones, which that sample had missed. None was left out. The order of the runs is the order of the columns.

| | one queue | three | two | one again |
|---|---|---|---|---|
| start to end, s | 330.5 | 233.1 | 239.1 | 323.9 |
| of it before the first program (the driver's `Integer1` check), s | 8.9 | up to 21.7 | up to 13.8 | 9.2 |
| processors busy, of 4 | 2.68 | 3.87 | 3.66 | 2.69 |
| processor seconds | 885 | 902 | 874 | 873 |
| all compiles added up, s | 275 | 522 | 370 | 268 |
| all runs added up, s | 39 | 87 | 60 | 39 |
| peak memory without the page cache, MiB (limit 13,674) | 1,031 | 1,982 | 1,419 | 960 |
| largest JVM, MiB resident | 1,050 | 1,003 | 926 | 979 |
| load, median and peak (1 min; the peak of the last two is left from the run before) | 2.9, 3.3 | 7.8, 8.7 | 6.3, 7.7 | 3.0, 5.0 |
| `RationalTest` compile, s | 35.1 | **59.4** | 43.8 | 33.9 |
| `SmallIntegerTypes` | 16.4 | 25.7 | 21.2 | 15.2 |
| `NumberMixedEqualityWalk` | 14.4 | 25.4 | 18.2 | 13.4 |
| `NativeHelperFamilyRR32Walk` | 14.4 | 26.9 | 19.0 | 13.4 |
| slowest run of a program, s (limit 60) | 1.5 | 3.1 | 2.5 | 1.6 |
| verdicts and exit codes unlike the gate's | none | none | none | none |
| timeouts, kernel kills, other JVMs seen | 0 | 0 | 0 | 0 |

45 programs pass and one fails, `NativeHelperShiftPowerWalk`, as in the gate, where it was a tried program. Every compile and run output is the same, byte for byte, as the gate's. Each program's seconds in all four runs: `numbers.txt`.

## The whole step by these numbers

The mean of the 42 stands for the 497 programs that are not the four slow ones; the four are added as measured; the sum is divided by the queues, and the `Integer1` check added. For one queue this gives 2,893 and 2,865 s. The gate took 2,912 s (08:48:57 to 09:37:29), so the sample stands well for the list.

| | programs | with the library's build of 4 minutes before |
|---|---|---|
| one queue | 48 min | 52 min |
| two | 34 min | 38 min |
| three | 32 min | 36 min |

So two queues save about 14 minutes and three about 16. The design of `A` expected 20 to 25.

## The 120 s limit

With three queues a slow compile takes 1.6 to 1.9 times as long as alone, with two 1.3 to 1.4 times. `RationalTest` came to half the limit. A program that takes about 65 to 70 s alone would reach 120 s with three queues, one of about 90 s with two. By that, `RationalTest` as it was before climb batch 43 (78 to 108 s) would have been cut with three queues, and at 108 s with two. The limit is also the check on the compiler's speed, so more queues make that check stricter and dependent on what runs beside a program.

## How it was done

- `measure.sh main sample.txt 1 3 2 1`, with `make-driver.py`, `sampler.py` and `analyse.py`, all in this folder. `sample.txt` is the list.
- The driver is step 7's own, with the changes that `run.sh` makes to it, and three more: a queue claims each program by making a numbered folder, so all queues take from one list; times are in milliseconds; each program's whole time is written too. The gate's `judge.py` gave the verdicts.
- Each queue had its own caches (a fresh copy of the gate's `pristine` folder, under 0.3 s for all, outside the times), temporary folder, outputs and results. All read one clean copy for the prune.
- The code is the gate's: nothing outside `explorations/` and `.claude/` differs between `c6a052e766` and `d45047655a`, and the build's stamp equals that of the main tree's caches. The main tree was used; nothing was written into it.
- Memory is `total_rss` of the shell commands' cgroup, read every 0.5 s with the JVMs then running. Before each run no JVM ran and the machine was 0.01 to 0.03 processors busy. Four programs were tried first, with one queue and with three (`trial/`, `four.txt`).
- `time` on single programs, afterwards: 2.0 to 2.5 processors in a compile, 2.7 to 3.2 in a run.

## What it does not show

- Whether three is really better than two. They are 6 s apart, and the two runs of one queue are 7 s apart. Each was run once.
- A rare fault. 46 programs ran once each with two and once with three queues. Whether two processes can lose an error (REPORT.md, section 7) was not tried, nor a queue that is killed.
- The step's own surroundings: the prelude's queue, which ran beside for its first 38 s this morning, and the checker's count, if it moves beside the step. With three queues the processors are full, so whatever runs beside takes its time from them.
- The three slowest at the same moment. In the run with three queues others ran beside `RationalTest`; the processors were full then too.
- A peak of memory shorter than half a second. A JVM may grow to 2 GB of heap; none passed 1.05 GB.
- The library's build: the 4 minutes are the brief's figure. It took 207 s at this morning's first gate.
- Any way to spend fewer processor seconds a program, which is now the larger lever: about 19 s each, whatever the number of queues.
