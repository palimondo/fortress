<!-- The cross-implementation comparison of microGPT's training step re-run once, 2026-12-15, at the curator's word ("we can remeasure them just once ... Just to confirm our numbers are correct"): the pure-Java baseline, NumPy's flat program, pure Python and the compiled Fortress step of C4 and C5 at one thread, one after another in one session on one boot, by the commands of python-comparison.md, section 4, and of compile-ladder/plan-42/probes/base-measures/REPORT.md, section 3; dzaima/APL skipped, its jar no longer on the machine. -->

# The yardsticks re-measured, 2026-12-15

**In short.** One run each, one boot, one session, nothing else running beside them. Java 0.116 ms a step with Adam, NumPy 0.205 ms, compiled Fortress 11.80 ms (C4) and 11.02 ms (C5) at one thread: each within a few per cent to about 10 per cent of the record's figures (F-355, F-508). Pure Python took 222 ms a step (30.5 ms a position), 1.7 times November's 132 ms (18.2 ms a position): the one yardstick that did not reproduce. dzaima/APL was not run: neither `APL.jar` nor the APL programs are on this machine (`find / -xdev -iname APL.jar` and `-name microgpt_flat.apl` print nothing), and the brief says not to reinstall.

## 1. The table

The step is a training step at batch 1 with the Adam update. Positions are those the step computes: the flat programs (Java, NumPy, C4, C5) compute 16 padded positions; pure Python computes each document's own, 1 + its length, a mean of 7.27 over the timed steps (`python-comparison.md`, sections 1 and 2). Load is the 1-minute load average at the start of the run.

| program | step ms, 2026-12-15 | step ms, November / record | positions | load at start | start, UTC |
|---|---:|---:|---:|---:|---|
| Java (`run.sh bench 5 5`, `train5` / 5, median of 5 fork medians) | **0.116** | 0.113 (F-355; 0.1125 in `python-comparison.md`) | 16 | 0.78 (bench's own line; 0.50 a second earlier) | 07:02:21 |
| NumPy flat (`microgpt_flat.py`), median of steps 501 to 5,500 | **0.205** | 0.2012 (median of 5 round medians) | 16 | 1.34 | 07:02:59 |
| pure Python (`microgpt.py`), mean of steps 21 to 320 | **222.0** | 132.5 (median of 5 round means) | 7.27 | 1.34 | 07:03:01 |
| dzaima/APL flat | not run | 12.98 | 16 | – | – |
| Fortress C4, compiled, `FORTRESS_THREADS=1`, fastest of steps 100 to 300 | **11.80** | 10.81 (F-508, median of 5 rounds) | 16 | 1.10 | 07:04:11 |
| Fortress C5, compiled, `FORTRESS_THREADS=1`, fastest of steps 100 to 300 | **11.02** | 10.05 (F-508, median of 5 rounds) | 16 | 1.08 | 07:04:26 |

Beside the headline figures, from the same runs:

- Java: `train5` fork medians 569.39, 590.90, 605.10, 565.60, 580.56 µs (per step 0.113 to 0.121 ms); `step1` (no Adam) fork medians 102.79, 104.75, 109.92, 101.54, 104.93 µs, median 104.75 (November: 100.91 to 103.33). Cold five-step process 75.7 ms (median of 5; November REPORT: 72 ms).
- NumPy: mean 0.2233 ms (November 0.2176); p05 0.196, p25 0.199, p75 0.231, p95 0.330 ms (November: 0.195, 0.198, 0.225, 0.29).
- Pure Python: median 206.2 ms, min 75.8, max 659.5; 30.52 ms a position (November: 18.2).
- C4: median step 15.75 ms over steps 100 to 300 (F-508: 12.60, median of rounds). C5: median step 12.44 ms (F-508: 11.07).
- Ratios today, one session: C4 / Java 102, C5 / Java 95; NumPy / Java 1.8; pure Python / Java 1,910 a step, about 4,200 a position.

Every program printed the oracle's first losses: NumPy and the two Fortress programs 3.365966947584851 and 3.4242727838717717 (NumPy's second printed 3.424272783871772), pure Python 3.3659669475848504 and 3.4242727838717717; the Fortress runs exited `rc=0` and reached step 300's loss 2.3178453530768595, as in F-508's rounds.

## 2. The machine

    machine: date 2026-12-15T07:02:21Z, boot 2026-12-15 06:52:43, nproc 4,
             cpu 'Intel(R) Xeon(R) Processor @ 2.30GHz' (family 6, model 173),
             MHz 2300.000 2300.000 2300.000 2300.000

the same lines at every run's start (the five runs 07:02:21 to 07:04:36 UTC). JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)`, the JDK of F-508 (November's comparison: OpenJDK 25.0.4.1). The environment sets `_JAVA_OPTIONS=-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`, which every JVM printed; neither script unsets it, and microGPT does no base64. CPython 3.11.18, NumPy 2.4.6 (its bundled OpenBLAS, no thread setting), as in November. `FORTRESS_THREADS` unset for Java and Python, 1 for C4 and C5. At the start no other JVM and no other worker ran (`ps aux` showed only the session's own `claude` process; load 0.06 ten minutes after boot); the loads above are the runs' own decaying averages.

## 3. The commands

The Python sources are the repository's own files, written from history into scratch, unmodified, with the hashes `python-comparison.md` records: `git show 1ee3b0bc54^:explorations/apl/reference/hsu-flat/microgpt_flat.py` (sha256 `c57d651b…7f0c`) and `git show 5ded475c94^:explorations/astra/worker/reference/microgpt.upstream.py` (sha256 `d47d88c2…ccee`); `input.txt` a copy of `explorations/names.txt` (sha256 `0a30b555…cc4d`).

1. Java: `JAVA_BASELINE_OUT=<scratch>/jbo explorations/java-baseline/run.sh bench 5 5`, section 4's command.
2. NumPy: a driver executes `microgpt_flat.py` up to its self-test section with `steps=5500`, then runs the script's own loop body with `time.perf_counter` around `step` and the three Adam lines, 5,500 steps at batch 1, the first 500 dropped; section 4's method.
3. dzaima/APL: not run (above).
4. Pure Python: a driver executes `microgpt.upstream.py` cut at its sampling section, its loop limited to 320 steps of its 1,000-step schedule, with a timer around the loop body (forward, backward, Adam); the first 20 dropped; section 4's method.
5. Fortress: in the base build `/home/user/fortress-base41` at `b8fccfd90d` (`git diff --stat b8fccfd90d..main -- ProjectFortress Library` prints nothing at `fa7f999b0e`, so no code changed since; the base build's `git status --porcelain` printed nothing), on its layouts already built by `run.sh … build c4` and `build c5` for F-508:

       explorations/perf-probes/naive-costs/run.sh /home/user/fortress-base41 steps c4 1 300 time-c4-t1-yard-r1
       explorations/perf-probes/naive-costs/run.sh /home/user/fortress-base41 steps c5 1 300 time-c5-t1-yard-r1
       python3 explorations/perf-probes/naive-costs/table.py /home/user/fortress-base41/tmp/mgc/out 100 min

   `JAVA_FLAGS=-Xmx4g -Xss64m`, `FORTRESS_LIBRARY=one`, as F-508's rounds.

## 4. What differs from November and from F-508

- **Java, NumPy: the same.** 0.116 against 0.113 ms (+3 %), the fastest fork 0.113; NumPy 0.205 against 0.201 ms (+2 %). F-355's 0.113 ms and its 0.20 ms stand.
- **Compiled Fortress: the same within one run's spread.** C4 11.80 ms lies inside F-508's own five rounds (9.73 to 12.13 ms); C5 11.02 ms lies 0.6 ms above its highest round (9.49 to 10.42), 10 % above the median. One run against a median of five, on another boot: F-508's 10.81 and 10.05 ms stand; "about 10 ms at one thread" holds.
- **Pure Python: 1.7 times slower.** 222 ms a step against 132.5, and 30.5 against 18.2 ms a position, at the same mean positions (7.27) and the same CPython. Under the brief's rule a re-run is owed only past 2x, so it was not run again; the cause is not known. The step times spread widely (75.8 to 659.5 ms), as in November (p05 76, p95 205), but the whole distribution sits higher. So F-355's "132 ms in pure Python" and its ratios (1,200 times a step, 2,600 a position) are a November figure that one session today did not reproduce; today's are 222 ms, 1,910 and about 4,200.
- **dzaima/APL: not measured.** Its 13 ms in F-355 is November's alone.
- Machine: November's comparison ran on a machine 7 hours up with another worker building beside it (load 1.6 to 5.4); this one ran 10 minutes after boot, alone (load at most 1.34, its own). The CPU lines are the same model name and MHz; November recorded no family and model.

## 5. Decisions

1. Reused the base build's existing C4 and C5 layouts and links (F-508's `build`), not rebuilt: the tree is unchanged since and `run.sh steps` reads only them. Alternative: `run.sh build c4|c5` again, which re-lays out the same commit.
2. Java's headline is the median of the five forks' `train5` medians over 5, as `python-comparison.md` took it; the November REPORT's 0.113 took 10 forks. Alternative: the fastest fork, 0.113.
3. Pure Python not re-run (1.7x, under the brief's 2x).

## 6. Defects

None.
