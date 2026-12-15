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

## 7. dzaima/APL, flat layout, measured later the same day

At the curator's word ("download the package, measure it, once"), dzaima/APL was fetched again and the flat APL program timed once, by `python-comparison.md`'s section 4 method. This section adds to the table of section 1; the text above stands as written at 07:07Z.

**The figure.** **15.05 ms** a step with Adam, 16 padded positions, against November's 12.98 ms (median of five round means; its rounds 12.63 to 13.16 ms). Today's is 16 % slower and outside November's five rounds, inside today's own 100-step windows (12.83 to 18.44 ms, median 15.38). One run against a median of five, on another boot: F-355's "13 ms under dzaima/APL" is November's figure, and one session today did not reproduce it within November's spread.

    program            step ms, 2026-12-15   step ms, November   positions   load at start   start, UTC
    dzaima/APL flat    15.05                 12.98               16          1.32            08:24:12

- Statistic: the span of `⎕MILLIS` from the end of step 500 to the end of step 2,000, divided by 1,500, as November's "span divided by 1,500"; the clock's resolution is 1 ms. Steps 501 to 1,000 ran at 15.26 ms a step, steps 1,001 to 2,000 at 14.95. The first 100 steps took 17.7 ms a step (November: 15 to 17). The whole process, start-up and load included, took 30.1 s of wall time.
- Losses: the first five printed `3.36596694758485 3.42427278387177 3.17780212545805 3.0663556842242 3.22088308975062`, the oracle's `3.3659669475848504 3.4242727838717717 3.177802125458052 3.066355684224198 3.220883089750623` to the 15 digits dzaima prints; an untimed run of the unmodified program with `5 1000 1` printed the same five.
- With a 1,000-step schedule, the learning rate `LR0×1-step÷NSTEPS` turns negative after step 1,000; the loss rose from 2.06 at step 1,100 to 323 at step 1,200 and printed `∞` from step 1,211 to 2,000 (790 steps). The time a step did not change with it (14.96 ms a step over steps 501 to 1,210, 14.95 over 1,001 to 2,000). November's note records 2,000 steps and losses equal to the oracle's, which needs a schedule of 1,000, but not the schedule; so this run's schedule is a reconstruction (below), and November's run may have diverged in the same way.

**The machine.**

    machine: date 2026-12-15T08:24:08Z, boot 2026-12-15 08:11:25, nproc 4,
             cpu 'Intel(R) Xeon(R) Processor @ 2.30GHz' (family 6, model 173),
             MHz 2300.000 2300.000 2300.000 2300.000
             load at start 1.32 0.61 0.23 (08:24:12; the interpreter's build and the oracle check had just run); after 1.47

Another boot than sections 1 to 4's (06:52:43), so this figure is set beside theirs, never differenced. JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)` (November: 25.0.4.1), with the environment's `_JAVA_OPTIONS` of section 2. `ps` at the start showed only the session's own `claude` process; no other JVM or worker ran.

**The interpreter.** `git clone https://github.com/dzaima/APL.git`, checked out at `5eb0a4205e27afa6122096a25008474eec562dc0` (2021-10-17, "Merge pull request #6 from AndersonTorres/patch-2"), the commit November names and still the repository's head, so the same version. Built by its own `build` script (`javac -encoding UTF-8` over `src/APL`, then `jar cvfe APL.jar APL.Main`) with `javac 25.0.5.1`. `git archive --format=tar.gz 5eb0a420 | sha256sum` gives `5ec924eac6e28c72c450d108f7cce1d05943aefc4c7916b4ce3ceaaf02fe47da` (gzip output can vary between git versions; the commit hash is the identity); the built `APL.jar`, 343,562 bytes, has sha256 `018463e680f2f11692748552e839eb0b9f31c4c4d5dd9811c071671d2466b0d1` (a jar's timestamps make it unique to its build). It sits in a session scratch folder and is not in the repository.

**The program.** `microgpt_flat.apl` is the repository's own file, written from history unmodified: `git show 1ee3b0bc54^:explorations/apl/reference/hsu-flat/microgpt_flat.apl`, 116 lines, sha256 `156bf6240e6698fa61a59354215b54e5e78b2957994790f3c86df0291b89baea`. Beside it in the run folder: `w/` and `docs.txt` copied from `explorations/apl/reference/dzaima/` (unchanged since `1ee3b0bc54^`: `git diff --stat 1ee3b0bc54^ HEAD` on both prints nothing). Reconstructed, because November's note does not record them byte for byte:

1. The timed copy changes one line, the loop's last, `  l}¨⍳RUN` to `  l ⎕MILLIS}¨⍳RUN`, from November's "the loop returning `⎕MILLIS` beside each loss, the one changed line".
2. `nsteps.txt` holds `2000 1000 1`: 2,000 steps from November's method, batch 1 from its configuration, and a schedule of 1,000 because it is the only one under which the first five losses equal the oracle's, as November says they did (the program's own `nsteps_flat.txt` held `5 1000 1`).

The command, from the run folder, with `LANG=C.UTF-8 LC_ALL=C.UTF-8`: `java -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -jar <scratch>/APL.jar -f microgpt_flat_timed.apl`, then a parser over the printed (loss, `⎕MILLIS`) pairs.

**Decisions.**

1. 2,000 steps with the first 500 dropped, as `python-comparison.md`'s section 4 records the method; the brief's "500 steps" is read as November's table's "after 500 steps". Alternative: a 500-step run, a statistic November did not take.
2. Schedule 1,000, as above. Alternative: `2000 2000 1`, which keeps the learning rate positive but leaves the oracle from the third loss on.
3. One run, as asked; the 16 % is not re-measured.

## 8. Scalar Python at the flat programs' shape, measured later the same day

At the curator's go, a twin of the Java baseline in bare CPython was written and timed once: `python-baseline/`, the Java program line for line in floats and lists (section 1's Java row), with the hand-written backward pass, 16 padded positions, the same Adam and hyperparameters, and no NumPy, `array` module or C extension. It answers what section 1's pure-Python row cannot: what bare CPython costs at the shape and the work of the flat programs. Karpathy's `microgpt.py` stays in the table as the historical reference; it differs in method (a graph of scalar `Value` objects) and in work (7.27 positions a step, sequential). This section adds to the table of section 1; the text above stands as written.

**The figure.** **14.82 ms** a step with Adam, the mean of steps 21 to 320, 16 padded positions.

    program                          step ms, 2026-12-15   positions   load at start   start, UTC
    scalar Python (python-baseline)  14.82                 16          0.01            08:33:11

- Statistic: as section 1's pure-Python row and `python-comparison.md`, section 4: a timer (`time.perf_counter`) around each step and its Adam update, 320 steps at batch 1 on documents 0 to 319 from the committed weights, the first 20 dropped, the mean of the 300 others. The first 20 steps averaged 12.09 ms; CPython has no compiler to warm up.
- Spread over the 300 steps: median 14.99, p05 11.21, p25 11.55, p75 17.93, p95 18.71, min 11.00, max 22.54 ms. The steps fall in two groups, about 11 to 12 ms and about 18 ms; per-step times were not kept, so whether the slow steps cluster in time was not seen, and the cause is not known. Every step does the same work: 16 positions, all 16 by 16 attention entries.
- Losses: the first five `3.3659669475848517 3.4242727838717717 3.177802125458052 3.066355684224198 3.2208830897506235`, the Java baseline's printed values and the oracle's to the checks' tolerances; step 320's loss 1.7968500689918918.
- Beside the table, one boot (this one and section 7's): 1.3 times compiled Fortress at one thread (C4 11.80, C5 11.02 ms, sections 1 to 4, another boot, so set beside, not differenced), about level with dzaima/APL flat (15.05 ms, section 7, the same boot); 128 times the Java baseline (0.116 ms), 72 times NumPy (0.205 ms); 15 times faster a step than `microgpt.py` (222.0 ms at 7.27 positions), about 33 times a position (0.93 against 30.5 ms). The fastest steps, 11.0 to 11.5 ms, equal compiled Fortress's steady step.

**Validation, before the timing.** From `explorations/run-c4/src`, as the Java baseline runs: `python-baseline/run.sh quick` printed `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS` and `run.sh check` `VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS`, against the same files as `java-baseline/run.sh` (`apl/reference/dzaima/w/*.txt`, `apl/reference/dzaima/docs.txt`, `run-c/goldens/*`) at the same tolerances (loss and gradient 10^-12, finite differences 10^-8, loaders and the zero count 0). The differences equal the Java baseline's of `REPORT.md`, section 2: losses 8.9e-16 and 4.4e-16, gradient 8.3e-17, P after Adam 1.9e-16, 464 zero entries, finite differences at most 5.2e-10.

**The machine.**

    machine: date 2026-12-15T08:33:11Z, boot 2026-12-15 08:11:25, nproc 4,
             cpu 'Intel(R) Xeon(R) Processor @ 2.30GHz' (family 6, model 173),
             MHz 2300.000 2300.000 2300.000 2300.000
             load at start 0.01 0.23 0.23; after 0.09 0.25 0.24
             Python 3.11.18 (/usr/local/bin/python3)

The boot of section 7, not of sections 1 to 4. `ps` before the run showed only the session's own `claude` process and the container's own services; no JVM, no other worker.

**The command.** `explorations/python-baseline/run.sh bench`, which is `python3 -B bench.py 320 20` from `explorations/run-c4/src` with the machine lines before it. A smoke run of the script with 3 steps (`run.sh bench 3 1`) preceded it, to see the script work; it is not a measurement.

**Decisions.**

1. Sums are explicit loops left to right from 0.0, never the builtin `sum()`, so that the arithmetic order is the Java's in any CPython (3.12 changed `sum()` of floats to a compensated sum). Alternative: `sum()` of a generator, faster and in 3.11 the same order.
2. The Java's four seams (`forRange` and its `RangeBody`) are plain loops here; `dot`, `sum` and `max` stay functions, as the Java's vocabulary has them. The seams serve the Java's variants, which this program has none of. Alternative: keep `forRange` with a closure, one more call a row.
3. The step's lists are allocated once and reused, as the Java's `Work`; Adam updates in place. Alternative: new lists per step, as the Fortress makes new arrays.
4. Locals bound only where the Java holds a local (`m0`, `mr`, `dL`), no further hand-tuning of the interpreted loops: the program is the plain twin, not the fastest CPython. Alternative: hoisting attribute lookups and `range` objects, rewriting inner loops as comprehensions, which would shift the figure by an unmeasured amount.
