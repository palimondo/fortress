<!-- The CC64 stress test of P-192, built and measured on 2026-12-13 from `main` at 13e683a145 (programs run unchanged at fddda816bc, which changed only record files): a Mandelbrot program whose own `value object CC64(re: RR64, im: RR64)` is generated and never stored, and a stored form that holds CC64 in the library's plain arrays; both pass their asserts under walk and compiled on the one library, with no trait declared on CC64, and the sized `Vector`/`Matrix` need `Number` and `MultiplicativeRing[\CC64\]` and then stop at `+` (R-1356). -->

# The CC64 stress test: what it is and where it runs today

The curator's criterion of 2026-12-13 (P-192): the array and representation work succeeds when a program's own value type runs as the built-in number types run, by the same general mechanism, measured by a complex number `value object CC64(re: RR64, im: RR64)` in two forms. This folder holds the two forms and the probes of what the library asks of CC64. Everything here is boxed today; the timings are the boxed baseline.

## 1. What was built

| file | what it is |
|---|---|
| `CC64Mandelbrot.fss` | The arithmetic form. Adapted from `explorations/mandelbrot_swifty.fss`: `value object CC64` with `+`, `TIMES` and a getter `norm2`, an imperative orbit (`while`) and a functional one (tail recursion), over a 64 x 32 grid of [-2,2) x [-2,2), cap 64 iterations. No CC64 is stored in an array. |
| `CC64MandelbrotStored.fss` | The stored form. The same CC64 and orbit; the grid of `c`, the escape counts and the final `z` written into library arrays by three factories, `array2[\CC64,32,64\]()`, `array1[\CC64,2048\]()` (row-major) and the plain `array[\CC64\](h, w)`, and every checksum read back from them. |
| `CC64MandelbrotBench.fss`, `CC64MandelbrotStoredBench.fss` | The two forms at benchmark size for the compiled path, with one stamped line a sweep: sections 6 and 7. |
| `../perf-probes/bench-stats.py` | The distribution statistics of benchmark samples, per process and across processes: section 7. |
| `probes/VectorBare.fss`, `VectorNumber.fss`, `VectorRing.fss`, `VectorNumberRing.fss`, `MatrixBare.fss` | What `vector`/`matrix` (the sized `Vector`/`Matrix`) ask of CC64: CC64 extending nothing, `Number` alone, `MultiplicativeRing[\CC64\]` alone, both. Each builds a `vector[\CC64,4\]()` and a `matrix[\CC64,2,2\]()`, writes and reads elements, then calls the library's `v + v`. |

The expected values come from a Python reference that repeats the same IEEE operations in the same order (`(z TIMES z) + c`, `c = (-2.0 + k dx, -2.0 + r dy)`, `dx = 1/16`, `dy = 1/8`, both exact).

### What `CC64Mandelbrot.fss` asserts

- the total of all escape counts over the grid is 19046, by the imperative counter and by the functional counter, each summed by `SUM[r <- 0#h, k <- 0#w]`;
- 215 cells reach the cap of 64;
- seven spot cells, each its count by both counters and its final `z` exactly (`z = CC64(zre, zim)`, which falls back to `SEQV`, field by field, since CC64 declares no `=`): (16,32) c=0: 64, z=0; (16,0) c=-2: 64, z=(2,0); (0,0) c=-2-2i: 1, z=(-2,-2); (16,16) c=-1: 64, z=0; (20,40) c=0.5+0.5i: 5, z=(3.28515625, 1.34375); (12,40): 5, z=(3.28515625, -1.34375); (10,22) c=-0.625-0.75i: 5, z=(1.8624238581709314, 1.6546916337064204);
- `(1+2i)(3+4i) = -5+10i`;
- then 5 timed repetitions of both totals, each asserting 19046; it prints `PASS` last.

### What `CC64MandelbrotStored.fss` asserts

- the row-major sequential sum of the final `z.re` is -470.30029335429936 exactly (the reference `ref`);
- `array2`: the stored counts total 19046 (by `SUM` over the indices, and by `SUM[n <- ns2] n`, the array as a generator), 215 at the cap, the stored `z.re` sum within 1e-9 of `ref` (a parallel `SUM` may add in another order), and at every one of the 2048 cells the stored `c`, count and final `z` equal a fresh computation (`checkAt`); two spot reads;
- `array1`: the same total and `z.re` sum by indices, and by the array as a generator (`SUM[n <- ns1] n`, `SUM[z <- zs1] z.re`, `SUM[z <- zs1] (if z.norm2 <= 4.0 then 1 else 0 end)` = 215), and the per-cell check;
- `array` (plain, 2-D, `a[r, k]`): the same total, `z.re` sum and per-cell check;
- 5 timed stored passes (`storedPass`: build an `array2` of `c`, write counts and `z` into two more, `SUM` the counts), each asserting 19046; `PASS` last.

The compiled asserts are live: a copy of the arithmetic form with 19047 expected, compiled and run under the one library, stopped with `FAIL: imperative total of escape counts is 19046` and `FortressException: class fortress.FortressLibrary$FailCalled`, exit 1 (scratch copy, not committed).

## 2. What CC64 had to extend, per container

Setup of every run: the lines of the skill's build-and-caches part (JDK 25, `FORTRESS_THREADS=1`, `TMPDIR` and `-Djava.io.tmpdir` at `tmp/`), run from this folder; compiled runs with `FORTRESS_LIBRARY=one`, whose `default_repository/caches-one` held the fourteen components' jars of the current build (stamps equal).

| container | walk | compiled, one library |
|---|---|---|
| `array[\CC64\](h, w)` (plain `Array[\E,(ZZ32,ZZ32)\]`) | nothing | nothing |
| `array1[\CC64,n\]()` (`Array1`) | nothing | nothing |
| `array2[\CC64,m,n\]()` (`Array2`) | nothing | nothing |
| `vector[\CC64,n\]()` (`Vector`) | nothing checked (see below) | `Number` and `MultiplicativeRing[\CC64\]` |
| `matrix[\CC64,m,n\]()` (`Matrix`) | nothing checked | `Number` and `MultiplicativeRing[\CC64\]` |

So the plain arrays ask nothing: the stored form's CC64 is the same bare `value object` as the arithmetic form's, with no `extends`. `array1` and `array2` at CC64 give plain arrays (their `typecase` builds a vector or matrix only at the eight number types, F-229), which is what lets them take a CC64 that is no ring.

For `Vector` and `Matrix`, the compiled checker's refusals, verbatim (`FORTRESS_LIBRARY=one ../../../bin/fortress compile P.fss`, exit 255):

CC64 extending nothing (`probes/VectorBare.fss`):

    VectorBare.fss:10:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound Number.
    VectorBare.fss:14:7-21:
        Ill-formed type: Vector[\CC64,4\]
        The static argument CC64 does not satisfy the corresponding bound MultiplicativeRing[\CC64\].
    VectorBare.fss:14:7-21:
        Ill-formed type: Vector[\CC64,4\]
        The static argument CC64 does not satisfy the corresponding bound Number.
    File VectorBare.fss has 3 errors.

`extends Number` (`probes/VectorNumber.fss`):

    VectorNumber.fss:10:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound MultiplicativeRing[\CC64\].
    ...
    File VectorNumber.fss has 2 errors.

`extends MultiplicativeRing[\CC64\]` (`probes/VectorRing.fss`):

    VectorRing.fss:23:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound Number.
    ...
    File VectorRing.fss has 2 errors.

`matrix` alone, CC64 extending nothing (`probes/MatrixBare.fss`):

    MatrixBare.fss:8:7-24:
        Ill-formed call of matrix:
        The static argument CC64 does not satisfy the corresponding bound Number.
    File MatrixBare.fss has 1 error.

At a call, the checker names only the first unmet conjunct of the bound `{ Number, MultiplicativeRing[\T\] }` (`Number` first), and does not report the `matrix` call of a file whose `vector` call it already refused (VectorBare reports line 10 and the `typecase` type at line 14, not the `matrix` call at line 18). At a written type (`typecase v of Vector[\CC64,4\]`) it names both.

What `extends { Number, MultiplicativeRing[\CC64\] }` then obliges the author to declare (`probes/VectorNumberRing.fss` compiles, exit 0): the abstract members `getter one()`, `opr TIMES(self, other: CC64)`, `opr ^(self, other: AnyIntegral)` (`Library/FortressLibrary.fsi:284-288`) and `opr +` (`:272`). `zero` and both `-` have defaults: a variant without `zero` and either `-` (scratch `MinB`) compiled too, exit 0; by reading `:269-275`, a call of `-` there would recurse between the two defaults (no run shows it). Leaving out `^` is refused on both paths, verbatim:

    walk:  Object CC64 does not define an abstract method declared in type MultiplicativeRing:
           /home/user/fortress/Library/FortressLibrary.fss:380:5-381:1: ^(AnyIntegral):CC64
    compiled:  The inherited abstract method ^(self:(MultiplicativeRing[\T\] & {T}),other:AnyIntegral):T from the trait MultiplicativeRing[\CC64\]

`^` must also be written without arithmetic on its `AnyIntegral` argument: `if other <= 0 then ... else self TIMES (self^(other - 1)) end` (the form of `explorations/complex_ring.fss`, which runs under walk) is refused by the compiled checker, `Could not check call to operator <=` / `Could not check call to operator -`, `(AnyIntegral, NaturalNumeral[\1,10,0\])` matching none of the listed overloads. `AnyIntegral` declares no `<=` or `-` (`Library/FortressLibrary.fsi:468-470`). The probes use `typecase other of e: ZZ32 => powZ(self, e) else => throw CastError end`, as the library's `QQ` `^` dispatches by `typecase` (`Library/FortressLibrary.fss:698-701`).

Once built, the `Vector`'s own operators fail at CC64 on both paths. `v + v` in `probes/VectorNumberRing.fss`: walk stops with `CastError` at `Library/FortressLibrary.fss:36:13-27`, context `:2805:9-78`; compiled, `FortressException: class fortress.FortressLibrary$CastError with string Cast error` at `fortress.FortressLibrary$\=Vector?VectorNumberRing\%CC64,4?$DefaultTraitMethods.+?0(/home/user/fortress/Library/FortressLibrary.fss:2805)`. This is ledger R-1356 (the `+` of `Vector` casts `ivmap`'s plain-array result to `Vector`; the row names `Vector`'s five sites at `:2804-2808`), found before; walk's ring-only case is R-53. Construction, element writes and reads of `vector` and `matrix` at CC64 work on both paths once the bound is met.

Walk checks no bound at these calls: with CC64 extending nothing, `vector[\CC64,4\]()` and `matrix[\CC64,2,2\]()` build, `typecase v of Vector[\CC64, 4\]` answers true for a type that is not well-formed, and elements are written and read; `v + v` then stops at `Failed to find any matching overload, args = (CC64,CC64)` at `Library/FortressLibrary.fss:2805:66` (the library's `+` at `T` reaches only `AdditiveGroup`'s and the number types' `+`, not CC64's own). R-53's notes say walk does not check `Number` at a factory call; these probes show it checks `MultiplicativeRing` there neither.

## 3. Walk results

`../../bin/fortress P.fss` from this folder, at 13e683a145 + these files:

    $ ../../bin/fortress CC64Mandelbrot.fss
    imperative total 19046 in 436 ms
    functional total 19046 in 299 ms
    rep 0: imperative 191608 us, functional 184377 us
    ...
    PASS                                   (wall 5.7 s)

    $ ../../bin/fortress CC64MandelbrotStored.fss
    rep 0: stored pass 318636 us
    ...
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS                                   (wall 8.2 s)

Both pass every assert.

## 4. Compiled results (one library)

`FORTRESS_LIBRARY=one ../../bin/fortress compile P.fss`, then `FORTRESS_LIBRARY=one ../../bin/fortress run P`:

    $ FORTRESS_LIBRARY=one ../../bin/fortress compile CC64Mandelbrot.fss         # exit 0, no output
    $ FORTRESS_LIBRARY=one ../../bin/fortress run CC64Mandelbrot
    imperative total 19046 in 283 ms
    functional total 19046 in 9 ms
    ...
    PASS                                   (wall 1.1 s)

    $ FORTRESS_LIBRARY=one ../../bin/fortress compile CC64MandelbrotStored.fss   # exit 0, no output
    $ FORTRESS_LIBRARY=one ../../bin/fortress run CC64MandelbrotStored
    ...
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS                                   (wall 1.8 s)

No wall: both forms check, generate, load and run compiled, with every assert passing, the value object, its functional-method operators, tuple returns `(ZZ32, CC64)`, `while` with `var` of CC64, the tail-recursive counter, `SUM` over two generators, and the plain, `Array1` and `Array2` factories at CC64 (writes, reads, the arrays as generators) included. The only walls met are those of section 2: the bound of `vector`/`matrix` (by design, F-151), `AnyIntegral` arithmetic in `^`, and `Vector`'s `+` (R-1356). No ledger row holds `CC64` (`ledger-find:CC64`: not found).

## 5. Timings: the first rough cut (superseded by section 6)

This was the first cut, on the checked programs' toy grid: five passes of a few ms each, still inside the JIT's warm-up. Section 6 replaces it as the baseline.


One run of each, with in-process repetitions, `FORTRESS_THREADS=1`, at fddda816bc (no code change from 13e683a145). Machine: `nproc` 4; `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 173`, `cpu MHz: 2300.000`; boot 2026-12-13 22:14:43 (`uptime -s`); load at start 1.52 1.03 0.47 (the 1-minute figure from this task's own walk runs just before; no other JVM was running at the check after); JDK `openjdk version "25.0.5.1" 2026-11-17`, build 25.0.5.1+2-1-24.04.1-Ubuntu. The machine was not quite idle and the reps are short, so the numbers are rough.

One pass = 2048 cells, 19046 orbit steps.

| program, pass | compiled reps (us) | compiled median | walk reps (us) | walk median |
|---|---|---|---|---|
| arithmetic, imperative | 3916, 2932, 2968, 2702, 1678 | 2.9 ms | 191608, 182211, 194152, 178505, 180985 | 182 ms |
| arithmetic, functional | 1867, 1339, 1226, 1009, 1234 | 1.2 ms | 184377, 184181, 191699, 183808, 182074 | 184 ms |
| stored pass (array2 x 3) | 9572, 3109, 2738, 2621, 2391 | 2.7 ms | 318636, 411105, 320946, 309051, 316239 | 319 ms |

The compiled reps still fall from rep to rep (HotSpot has not settled in five passes of a few ms), so the medians overstate the steady state; the first unrepeated compiled pass of the imperative counter took 283 ms (class loading and the first instantiations). Per orbit step, the compiled imperative median is about 150 ns and the functional about 65 ns, each step allocating boxed CC64 and RR64 objects. A later measurement of the unboxed work should raise `reps` (a top-level constant in each program) or the grid, and set both runs side by side in one session.

## 6. The benchmark forms and the steady boxed baseline

(Its medians are superseded as the statistic by the diagnosis that section 7 cites; the per-sweep lines of section 7 are the sample unit from now on.)

This section replaces section 5's table as the boxed baseline that the unboxing work is measured against. Section 5 stays as the first rough cut: its grid was a toy, and its five passes of a few ms never left the JIT's warm-up.

### What was built

| file | what it is |
|---|---|
| `CC64MandelbrotBench.fss` | The arithmetic form at benchmark size: the same CC64, orbit and counters as `CC64Mandelbrot.fss`, over a 512 x 256 grid of [-2,2) x [-2,2) (dx = 1/128, dy = 1/64, both exact) with a cap of 256: 3,610,246 orbit steps a sweep, 12,533 cells at the cap. |
| `CC64MandelbrotStoredBench.fss` | The stored form at the same size: a sweep builds the grid of `c` into `array2[\CC64,256,512\]()`, writes the counts and final `z` into an `array2` of `ZZ32` and one of CC64, reads six spot cells back and `SUM`s the stored counts. |

How a run goes:
- The arithmetic benchmark first checks nine spot cells, each by both counters, with its exact final `z`, at (128,256), (128,0), (0,0), (160,320), (80,176), (100,200), (150,150), (90,300) and (200,100). Counts 256, 256, 1, 5, 5, 256, 8, 16 and 3, from the same Python reference as before.
- Then one probe sweep picks the pass length. A pass is 16 sweeps if the probe took under 2 s, which is the compiled case: about 1 s a pass, so a few collector pauses or a scheduling hiccup weigh less. A pass is 1 sweep if the probe took longer, which is walk.
- Then each counter runs timed passes for a time budget: 40 s each for the arithmetic form, 45 s for the stored form. Each counter gets at least 2 passes and at most 400. Every sweep asserts the pinned total 3,610,246, so the imperative and functional counters agree on every sweep. The stored sweeps also assert their spot cells.
- So walk runs the same code with the same checks, at 2 passes of 1 sweep each.

Walk check, once each (`nice -n 19 ../../bin/fortress P.fss`): `CC64MandelbrotBench` printed `PASS` in 147 s (a sweep about 28 s: imperative 27.6 and 28.2 s, functional 29.6 and 29.3 s). `CC64MandelbrotStoredBench` printed `PASS` in 116 s (a stored sweep about 37 s).

Compiled: `FORTRESS_LIBRARY=one nice -n 19 ../../bin/fortress compile P.fss` (exit 0, no output for each), then `FORTRESS_LIBRARY=one nice -n 19 ../../bin/fortress run P`, both printing `PASS`.

### Machine

- Commit: fddda816bc (tree) with these files; `FORTRESS_THREADS=1`; `JAVA_FLAGS="-Xmx4g -Xss64m"` (the skill's setup), default collector (G1).
- `nproc` 4; `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 173`, `cpu MHz: 2300.000`; boot 2026-12-13 22:14:43.
- JDK `openjdk version "25.0.5.1" 2026-11-17`, build 25.0.5.1+2-1-24.04.1-Ubuntu.
- Run at `nice -n 19`. Other agents share this machine, but during these runs no other JVM was running: `ps` showed none. Load averages at the starts and ends of the runs ranged from 0.67 to 1.16 (first figure of `/proc/loadavg`), which is this benchmark's own single thread plus the session.

### The warm-up curve

Compiled run 2, ms per 16-sweep pass, from the first pass:

    imperative: 1313 1060 914 882 839 806 806 958 1073 1058 977 988 ...
    functional:  546  515 467 467 506 502 519 579 552 504 462 545 ...
    stored:     2448 1986 1835 1938 1700 1890 1805 1879 1728 1992 1893 1582 ...

Run 3:

    imperative: 1284 1028 902 756 764 874 748 817 940 952 1020 950 ...
    functional:  626  571 580 570 553 570 584 572 521 632 580 608 ...
    stored:     2099 1441 1353 1453 1392 1459 1393 1366 1595 1397 1351 1357 ...

The probe sweeps before them took 265 ms and 239 ms (imperative), and 891 ms and 1034 ms (stored). A settled sweep takes about 57 ms and 100 ms.

The JIT settles within the first two or three passes, which is 35 to 50 sweeps counting the probe, or about 2 to 3 s of running. After that no trend remains, but the passes do not come within a few per cent of each other. They scatter about plus or minus 10% without trend: the standard deviation over the mean is 6 to 12% per phase.

- The scatter is not the collector. A diagnostic run of the arithmetic benchmark logged the collector (`-Xlog:gc`): 866 young pauses, 1.26 s in all, about 1.5% of the run.
- It is not CPU steal: `vmstat 5` showed `st 0` throughout, with one core busy.
- Medians also differ between runs: the imperative counter's was 877 ms, 914 ms and 955 ms in three runs (the last with the logging on).
- So a comparison against this baseline needs several runs, or a difference well beyond 10 to 15%.
- The cause of the scatter is not found; it may be the virtual machine's host. No run here separates it.

### The steady baseline (boxed)

The table gives the median of the passes from pass 5 on, from compiled runs 2 and 3 pooled. Run 4 carried the collector log and is left out.

| benchmark | passes pooled | median per 16-sweep pass | per sweep | per orbit step | p10 to p90 per pass | median run 2, run 3 |
|---|---|---|---|---|---|---|
| arithmetic, imperative (`while`, `var z: CC64`) | 79 | 912 ms | 57.0 ms | 15.8 ns | 774 to 1019 ms | 877, 914 ms |
| arithmetic, functional (tail recursion) | 138 | 540 ms | 33.8 ms | 9.3 ns | 468 to 632 ms | 509, 571 ms |
| stored (3 x `array2` of 131,072 elements, build, write, read, `SUM`) | 46 | 1597 ms | 99.8 ms | 27.6 ns (all work per orbit step) | 1398 to 1840 ms | 1659, 1537 ms |

For the walk check, a sweep takes about 28 s (arithmetic) and 37 s (stored), roughly 500 and 370 times the compiled sweep. Walk's time does not matter (P-29).

## 7. Per-sweep instrumentation, the statistics script, and `_JAVA_OPTIONS`

`explorations/reviews/swift-benchmarking-method-2026-12-14.md`, section 7, diagnoses section 6's scatter.
- The 16-sweep pass is the wrong sample unit: successive passes are serially correlated, with lag-1 from +0.41 to +0.62.
- The pooled median is the wrong statistic.
- Two runs are too few.

So **section 6's medians are superseded as the statistic.** Restating that baseline as per-run p10 and minimum, from the data already taken, is the review's proposal 1 and a task for a record worker; it is not done here. This section adds the review's proposals 2 and 3. No timing was taken, because the machine is busy with other work.

### Per-sweep stamps (proposal 2)

Each timed sweep of `CC64MandelbrotBench.fss` (both counters) and `CC64MandelbrotStoredBench.fss` now prints one line:

    <label> sweep <i>: <us> us at <ns>

- `<label>` is `imperative`, `functional` or `stored`.
- `<i>` counts the timed sweeps of the phase from 0, as passes × sweeps + sw.
- `<us>` is the sweep's time, from `nanoTime()` before the sweep to `nanoTime()` after it and after its assert. The `println` of the line before is excluded: `s0` is reset after printing.
- `<ns>` is the `nanoTime()` stamp at the sweep's end, as a `ZZ64`.

The pass lines, the budget and the walk check are unchanged. The pass time now includes the 16 `println`s.

A run with a 1 ns budget and one pass, from a scratch copy (not a timing), printed:

    imperative sweep 0: 285405 us at 5066002486542
    imperative sweep 1: 65940 us at 5066068676519
    ...
    imperative pass 0: 1969541 us
    stored sweep 0: 182849 us at 5089396112068

Both files compile with `FORTRESS_LIBRARY=one` (exit 0).

### `explorations/perf-probes/bench-stats.py` (proposal 3)

The script reads one file per process, of lines of the form `<label> (pass|sweep|step) <i>: <us> us [at <ns>]`, or, with `--appendix`, the review's Appendix A series.
- Warm-up: it drops 5 passes, or 50 sweeps or steps (`--warmup N` overrides).
- Per process and series, it prints n, min, p05, p10, q1, median, q3, p90 and max (R-1 quantiles), the count above Q3 + 1.5 IQR, lag-1, n_eff and the delta-encoded ventiles.
- Across processes, it prints the median and the range of the per-process p10.

Its first test is Appendix A:

    $ python3 explorations/perf-probes/bench-stats.py --appendix explorations/reviews/swift-benchmarking-method-2026-12-14.md
    run 2 | while pass (dropped 5): n 39, min 760.0, p05 772.0, p10 775.0, q1 794.0, median 877.0, q3 978.0, p90 1059.0, max 1179.0 ms; above Q3+1.5IQR 0; lag-1 +0.60, n_eff 9.9
    run 1 | while sweep (dropped 50): n 273, min 50.6, p05 53.1, p10 54.3, q1 56.4, median 61.1, q3 63.6, p90 66.4, max 83.3 ms; above Q3+1.5IQR 6; lag-1 +0.62, n_eff 64.7
        ventiles, delta-encoded (ms): 50.6 +2.5 +1.2 +0.5 +0.7 +0.9 +1.5 +0.8 +1.3 +0.7 +0.4 +0.6 +0.6 +0.4 +0.6 +0.3 +0.5 +1.1 +1.2 +3.0 +13.9
    across processes, per-process p10:
      stored pass: 2 processes, median 1427.0 ms, range 1367.0 to 1487.0 ms (8.8 %)
      tail-recursive pass: 2 processes, median 482.5 ms, range 463.0 to 502.0 ms (8.4 %)
      while pass: 2 processes, median 772.5 ms, range 770.0 to 775.0 ms (0.6 %)

Its per-run rows reproduce the review's section 7 tables: the same min, p10, q1, median, q3, p90, max, lag-1 and n_eff for runs 2 and 3, and the same n, quantiles, fence counts and lag-1 for run 1. The p10 spreads between runs, 0.6 %, 8.4 % and 8.8 %, are the review's too.

### `_JAVA_OPTIONS`

Every JVM here prints `Picked up _JAVA_OPTIONS: ...`. Its full value:

    $ echo "$_JAVA_OPTIONS"
    -XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock

**Where it comes from: the container's launcher.**
- It is not set by any profile or by the repository: `/etc/environment`, `/etc/profile`, `/etc/bash.bashrc`, `/root/.bashrc`, `/root/.profile`, the Claude settings files and the repository's `bin/` and tools hold no such setting.
- It is already in the environment of PID 361. That process is a `/bin/sh` (`/usr/bin/dash`) whose parent is PID 1, `/process_api --firecracker-init`, the VM's init process. From PID 361 it passes to `/usr/local/bin/environment-manager` (PID 362) and to the Claude Code process.
- PID 1's own environment cannot be read (`Permission denied`), and the `environment-manager` binary does not contain the string. So the variable is set by the platform's process API when it starts the session. Its environment also sets `JAVA_HOME=/usr/lib/jvm/java-21-openjdk-amd64`, which the skill's setup lines override.

**What it disables:** HotSpot's intrinsic stubs `_base64_encodeBlock` and `_base64_decodeBlock`. These are hand-written vector routines, AVX2/AVX-512 on x86, that replace `java.util.Base64.Encoder.encodeBlock` and `java.util.Base64.Decoder.decodeBlock` when they are compiled. Without them those two methods run as ordinary JIT-compiled Java. `-XX:+UnlockDiagnosticVMOptions` only permits the diagnostic flag and changes no code generation. This is read from the flags' names and HotSpot's intrinsic list; no run of mine shows it.

**Does it touch numeric code?** Not plausibly. Only Base64 encoding and decoding change, and neither the CC64 forms, the library's arithmetic nor the runtime's number classes call `java.util.Base64` on the hot path. That `Base64` is not reached was checked by reading, not by a run.

**Why it is set:** not found. It may work around a defect of the AVX-512 Base64 stub on this CPU (family 6, model 173). Changed nothing.

**Note of 2026-12-14:** found: the platform's mitigation of CVE-2026-114938, a heap overflow in HotSpot's AVX-512 Base64 decode intrinsic. The curator recalled it as a recent AI-discovered vulnerability, and a search confirmed it.

It is still worth recording among the JVM options of every kept timing, as the review's proposal 5 says.

## Defects

- R-1356 (seen again, no new row): the library's `Vector` `+` raises `CastError` at a program's own number type, on both paths; reproduced by `probes/VectorNumberRing.fss` (walk at `Library/FortressLibrary.fss:36`, compiled at `:2805`).
- R-53 (seen again): walk builds a `Vector` and a `Matrix` at an element type outside the bound; the probes extend its note from `Number` to `MultiplicativeRing` too: walk checks neither conjunct at `vector`/`matrix`, and its `typecase` matches the ill-formed `Vector[\CC64,4\]`. No new row: the row holds the gap (walk checks no static bound at a factory call).
- No new defect: both programs run on both paths.

## Decisions

- The benchmark size is a 512 x 256 grid with a cap of 256, run as 16-sweep passes of about 1 s compiled under a time budget of 40 to 45 s, so that each phase gives 26 to 80 settled passes. Alternatives: a single larger grid, which walk could not check in minutes; or the toy grid with many repetitions, whose 2 to 60 ms passes scattered more (an earlier compiled run at 1 sweep a pass gave passes of 55 ms plus or minus 10 to 20% and hit the 400-pass cap for the functional counter). The curator's instruction asked that the JIT settle and that walk still check the program. Acted on: one file per form, whose probe sweep chooses 16 sweeps a pass compiled and 1 under walk, so that both paths run the same code and asserts.
- The baseline is the pooled median of two default-flag runs from pass 5 on. The collector-logging run is excluded because it changes the flags.

- The grid is 64 x 32 with a cap of 64 (the Swifty port's grid; its cap of 16 raised so that 215 cells reach it and the orbit loop dominates), so that walk runs each program in 6 to 8 s. Alternatives: a larger grid, which walk would take minutes on. No decision of the curator sizes it; the brief asks for seconds.
- The stored form's CC64 extends nothing, since the plain arrays ask nothing; the sized `Vector`/`Matrix` were probed apart (`probes/`) rather than made part of the stored form, because their `+` stops on both paths (R-1356) and the brief asks for the stored form to pass.
- Float checksums of parallel `SUM`s are asserted within 1e-9 of a sequential reference, which is asserted exactly; every other value is asserted exactly. A parallel reduction may add in another order (the skill's "Parallelism" section).
- `^` in the probes dispatches by `typecase` on `ZZ32` and throws `CastError` otherwise, since the compiled checker refuses arithmetic on `AnyIntegral`.

## For FACTS

- A program's own `value object CC64(re: RR64, im: RR64)` with functional-method `+` and `TIMES` runs a Mandelbrot escape count (while loop with `var` of CC64, tail recursion, tuple returns, `SUM` over two generators) with every assert passing under walk and compiled on the one library (`FORTRESS_LIBRARY=one`), and so does its stored form through `array`, `array1` and `array2` at CC64 (element writes and reads, the arrays as generators of `SUM`). Limits: `FORTRESS_THREADS=1` only; boxed on both paths; at 13e683a145/fddda816bc on the 2.30 GHz Xeon model 173 host. A later worker would otherwise assume the compiled path has a wall here and look for one. Evidence: `explorations/cc64-stress/CC64Mandelbrot.fss` and `CC64MandelbrotStored.fss`, their run lines in sections 3 and 4. Detail: this report, sections 1, 3, 4.
- The plain arrays (`array`, `array1`, `array2`) take a program's own value object that extends no trait, on both paths; the sized `vector` and `matrix` take it, compiled, only if it extends `Number` and `MultiplicativeRing[\T\]`, and then oblige `one`, `TIMES`, `^` (on `AnyIntegral`, written without arithmetic on it) and `+`. The compiled checker names only the first unmet conjunct at a call. Walk checks neither conjunct (R-53). Once built, `Vector`'s `+` raises `CastError` on both paths (R-1356). Evidence: `explorations/cc64-stress/probes/*.fss`, the refusals in section 2. Detail: section 2.
- The boxed baseline of the CC64 benchmarks was measured compiled on the one library, `FORTRESS_THREADS=1`, at fddda816bc on the 2.30 GHz Xeon (family 6, model 173) booted 2026-12-13 22:14:43, JDK 25.0.5.1. Over a 512 x 256 grid with a cap of 256 (3,610,246 orbit steps a sweep), the median sweep takes 57.0 ms for the imperative counter (15.8 ns a step), 33.8 ms for the functional one (9.3 ns a step) and 99.8 ms for the stored sweep. Limits: the JIT settles within 2 to 3 passes of 16 sweeps; after that passes scatter by about 10% and run medians by up to about 10%, from a cause not found (not the collector, not steal); one thread only. A later worker comparing an unboxed run against this baseline must use the same benchmark files, several runs, and the same host and boot. Evidence: `explorations/cc64-stress/CC64MandelbrotBench.fss` and `CC64MandelbrotStoredBench.fss`, whose output prints each pass. Detail: section 6. The first rough cut, section 5, is superseded.

## Commands

- `python3 explorations/perf-probes/bench-stats.py FILE...` (one benchmark output per JVM process), or `--appendix NOTE` for a review's Appendix A series: section 7.
- Where `_JAVA_OPTIONS` comes from: `tr '\0' '\n' < /proc/<pid>/environ | grep JAVA`, walking up the parents from the shell's PPID (`ps -o ppid= -p <pid>`).

- Expected values: a Python script that repeats the orbit with the same operation order (`(zr*zr - zi*zi) + cre`, `(zi*zr + zr*zi) + cim`) gives the totals, spot cells and row-major `z.re` sum. Not committed (scratch); the numbers are in the asserts.

## Rules for the skills

- A float literal with an exponent such as `1.0e-9` is a parse error in a Fortress program ("Syntax Error: a numeral contains letters and does not have a radix specifier"); write `0.000000001`.
- A one-line `typecase x of T => a else => b end` is a syntax error; the arms go on their own lines.
- A program's `opr ^(self, other: AnyIntegral)` that compares or subtracts on `other` passes walk and is refused by the compiled checker; dispatch on `other` by `typecase` instead.
- `nanoTime()` returns `ZZ64` in the one library (`Library/FortressLibrary.fsi:2716`) and `RR64` in the compiler's prelude (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:23`); divide by `DIV` to print whole milliseconds (`/` gives a `QQ`, printed as a fraction).

## Questions for the curator

- Decision not taken: whether the stress test's stored form should also hold CC64 in a `Vector`/`Matrix` (the "number" containers, which need `extends { Number, MultiplicativeRing[\CC64\] }`) once R-1356 is repaired. Alternatives: (a) the plain arrays only, as now, which ask nothing of CC64 and so test the store at a type that is no number; (b) add a `Vector[\CC64,n\]` leg, which tests the library's algebra at a program's own number type too. The evidence: section 2. Acted on: (a).
