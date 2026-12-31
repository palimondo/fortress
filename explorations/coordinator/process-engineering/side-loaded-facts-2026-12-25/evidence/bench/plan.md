<!-- The plan of the chunk "bench" (7 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that came in from probes and reviews since 2026-12-04 and that no record landing has rewritten. By the coordinator's clone, 2026-12-25, at `08c51ab680`; review-queue item 724. -->

# The plan of the chunk "bench": the CC64 benchmark, and two measurements

**Why this run.** The curator wants these entries put through the same process as the batches' entries, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names, and the entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**The map does not know these entries.** The sorting map of 2026-12-02, its `map.json`, its section 8, `evidence/remains.md` and the checks of 2026-11-24 were made before them, so nothing there names one. This plan stands in their place: the dispositions, the owners and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

**Facts of the JVM or the JDK alone.** Whether they belong in FACTS is a question of the curator's that he has not answered (review-queue item 724). Until then none is removed for that reason: the test of `resort.md` decides, as for every other entry.

## Receivers and givers outside the chunk

None. The five chunks of this run, `step`, `bench`, `jvm`, `checker` and `runtime`, run side by side, and no claim crosses from one into another by this plan. Pointers between them stay as they stand at the base.

## The entries

- F-511: rewritten in place; gives claims to F-526. Subject: the two CC64 stress programs.
- F-526: rewritten in place; takes F-527 and claims of F-511. Subject: the scatter of the CC64 benchmark's sweep times.
- F-527: merged into F-526. Subject: the scatter of the CC64 benchmark's sweep times.
- F-528: rewritten in place; takes F-529. Subject: the CC64 benchmark: allocation and the collector's share.
- F-529: merged into F-528. Subject: the CC64 benchmark: allocation and the collector's share.
- F-520: rewritten in place. Subject: a written-bit test at each array read.
- F-534: rewritten in place. Subject: compact object headers.

### F-511
- The plan's line: F-511 · rewritten in place; gives claims to F-526: "the two CC64 stress programs".
- Fates: C1 to C6, the sized `vector` and `matrix` of C14, and C19 stay: what the programs are, that they run, that both are boxed, and the boxed baseline as the measurement of its commit. C7 to C13, on the scatter and what a comparison needs, move to F-526. C15 to C18, on the second counter's recompilation, move to F-526. C20 to C22: the report's. The design documents in `representation-design/` and PLAN cite the entry for the programs and the baseline.
- Its claims, word for word (C1 is the opening):

~~~
C1. A program's own `value object CC64(re: RR64, im: RR64)` runs P-192's two stress programs, a Mandelbrot escape count and its form stored in the plain arrays, with every assert passing under walk and compiled against the one library.
C2. These are the executable form of P-192's criterion, that the work succeeds when `CC64` runs as the native number types run.
C3. The arithmetic form, `explorations/cc64-stress/CC64Mandelbrot.fss`, declares `+` and `TIMES` as functional methods and a getter, and runs its orbit in a `while` loop over `var`s of `CC64` and by tail recursion, with tuple returns `(ZZ32, CC64)` and `SUM` over two generators; it stores no `CC64`.
C4. The stored form, `CC64MandelbrotStored.fss`, writes and reads `CC64` in `array[\CC64\](h, w)`, `array1[\CC64,2048\]()` and `array2[\CC64,32,64\]()` and runs `SUM` over them as generators; its `CC64` extends no trait.
C5. Both are boxed on both paths.
C6. The boxed baseline is the benchmark forms' steady time, `CC64MandelbrotBench.fss` and `CC64MandelbrotStoredBench.fss`, the same code over a 512 x 256 grid with a cap of 256, 3,610,246 orbit steps a sweep, each sweep asserting its total: compiled, the median of 16-sweep passes from the fifth on, two runs pooled, 57.0 ms a sweep (15.8 ns an orbit step) for the `while` counter, 33.8 ms (9.3 ns) for the tail-recursive counter, and 99.8 ms (27.6 ns an orbit step, all work counted) for the stored sweep into three `array2` of 131,072 elements.
C7. The pass time stops falling within 2 to 3 passes, but the JIT goes on compiling long after (F-527, the forms' compilations).
C8. The pooled median is not a stable statistic: successive 16-sweep passes are serially correlated, lag-1 +0.41 to +0.62 in every phase of both runs, so a run's passes carry about as much evidence as a quarter to a third as many independent samples (about 10 for the `while` counter's 40 passes, 25 for the tail-recursive counter's 65 to 73, 7 to 8 for the stored form's 21 to 25), and the scatter is slow drift with a recurring fast floor, not independent noise.
C9. The per-run medians differ by up to 12 %: 877 against 914 ms a pass for the `while` counter, 509 against 571 ms for the tail-recursive counter.
C10. For the arithmetic counters the per-run p10 and minimum are stabler: the `while` counter's p10 differs 0.6 % between runs against 4.3 % for its median, the tail-recursive counter's minimum 2.1 % against 12.2 %.
C11. The stored form's whole second run is 8 to 9 % faster at every quantile, so no quantile steadies it.
C12. The cause of the drift and of that shift is not found (F-526, what the drift is not).
C13. So a later comparison against this baseline needs several processes on the same host and boot: single processes with no change of code have differed in median by up to 12 % here (the tail-recursive counter) and by 17 % on a later boot (the `while` counter, 49.7 and 58.1 ms a sweep, two instrumented processes that differed only in their logging).
C14. Limits: `FORTRESS_THREADS=1` only; the sized `vector` and `matrix` are not in the programs (F-510).
C15. The arithmetic form runs its two counters in one JVM, the `while` counter first.
C16. When the tail-recursive counter's sweeps start, C2's compilations of the library's sequential range generator (`CompactFullSeqScalarRange` `generate`) and of its closure (`RangeInternals` `fn@1386`) are made not entrant by uncommon traps and compiled again.
C17. So the tail-recursive figure measures that counter after the other, on library code compiled for both, and does not compare with a run of that counter alone or with an unboxed form run alone; its time alone is not measured.
C18. The stored form runs one counter in its JVM.
C19. Evidence: observed in runs at `fddda816bc` with these files: each program and each benchmark form printed `PASS` on both paths, and a compiled copy that expected a wrong total stopped with `FAIL`, exit 1, so the compiled asserts are live; no gated test holds the programs.
C20. The baseline at `nice -n 19` on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-13 22:14:43, JDK 25.0.5.1, `-Xmx4g -Xss64m`, G1, no other JVM running, loads 0.67 to 1.16.
C21. The spread statistics are computed from those runs' per-pass output, with no new run (`reviews/swift-benchmarking-method-2026-12-14.md`, Appendices A and B).
C22. The recompilation at the second counter is observed in a `-XX:+PrintCompilation` run of the per-sweep-stamped arithmetic form on boot 2026-12-14 10:57:37 (`made not entrant: uncommon trap` for both compilations at 41,437 ms, as the tail-recursive sweeps start); the baseline's runs used the earlier form, whose counters run in the same order, so it holds for them by inference.
C23. Detail: `cc64-stress/REPORT.md`, sections 1, 3, 4 and "6. The benchmark forms and the steady boxed baseline"; the spread, `reviews/swift-benchmarking-method-2026-12-14.md`, section 7; the recompilation and the later processes, `reviews/jvm-benchmarking-method-2026-12-14.md`, "4.3 Deoptimization and profile pollution" and "3. The runs taken for this note".
~~~

### F-526
- The plan's line: F-526 · rewritten in place; takes F-527 and claims of F-511: "the scatter of the CC64 benchmark's sweep times".
- Fates: One question: why the times scatter, what does not cause it, and what a comparison needs because of it. C1, C6 to C10 stay; C2 to C5 as far as each excluded cause needs its ground in a few words. The opening must also lead a reader to the late compilations and to the advice of F-511's C13.
- Its claims, word for word (C1 is the opening):

~~~
C1. The drift of the compiled CC64 benchmark forms' sweep times is not caused by the garbage collector, by the compilation of their hot code or by the guest's scheduling.
C2. The drift: successive sweeps correlate, lag-1 +0.74 to +0.88 per sweep for the two arithmetic counters and +0.38 for the stored form, and the tail-recursive counter moves between two discrete levels 22 to 24 % apart (27 and 33 ms a sweep in one process, 25 and 31 ms in another), each held for tens of seconds.
C3. With G1's pauses subtracted from each sweep, lag-1 stays or rises: +0.88 to +0.90 (`while`), +0.75 to +0.82 (tail-recursive), +0.38 to +0.54 (stored).
C4. With a fixed, pre-touched 6 GB heap, G1 takes an eden of about 3.6 GB and collects every 0.5 s instead of every 88 ms, and the same drift and the same two levels remain (lag-1 +0.80, `while`).
C5. Nothing accumulates: the old generation holds 1 to 4 regions of 2 MiB for the whole run; the median pause of the first and of the last 50 collections is 1.16 and 1.37 ms (`while`), 1.25 and 1.26 ms (tail-recursive), 9.47 and 10.11 ms (stored); G1's eden target stays fixed after the first 2 s; and the one heap resize inside a steady phase, the stored form's at sweep 273, comes 50 sweeps after that run's level change.
C6. The level changes do not fall with deoptimizations, with safepoints other than the collector's, with run-queue waits (0.01 s of waiting in 79 s of running) or with the vCPU that runs the thread (both levels occur on one vCPU), nor with compilations, except one of eleven late C2 compilations, the library's parallel range generator at sweep 631, which falls near a rise.
C7. It is not CPU steal either: `vmstat 5` showed `st 0` through F-511's baseline runs (`cc64-stress/REPORT.md`, section 6).
C8. The cause is not found.
C9. Limits: one boot, one process for each configuration, `FORTRESS_THREADS=1`; the host is not tested: the guest cannot read its core's frequency or see a co-tenant on its core, its L3 or its memory, and no canary, pinning or controlled-load run was taken; the 100 ms sampler cannot see a move between vCPUs inside one sweep.
C10. So disabling or tuning the collector does not remove the scatter.
C11. Evidence: measured, in observation runs of the per-sweep-stamped forms (jars of 2026-12-14 08:28, tree `ee5b5ce8d1`): a GC and safepoint log stamped with `System.nanoTime` set against the sweeps' own stamps, a 100 ms sampler of each thread's `/proc` `stat` and `schedstat`, and `-XX:+PrintCompilation`; 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-14 10:57:37, JDK 25.0.5.1, `-Xmx4g -Xss64m` (6 GB fixed for the heap run), `nice -n 19`, no other JVM; none is a kept timing.
C12. Detail: `reviews/jvm-benchmarking-method-2026-12-14.md`, "4.6 Garbage collection" and "4.8 Frequency scaling and the host"; the runs, "3. The runs taken for this note".
~~~

### F-527
- The plan's line: F-527 · merged into F-526: "the scatter of the CC64 benchmark's sweep times".
- Fates: C1, C2, C3 and C7 move. The counts of C5 and the method names of C6 are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. In the compiled CC64 benchmark forms the hot code reaches C2 before the first timed sweep, and the JIT goes on compiling the per-sweep scaffolding until late in the run.
C2. The hot code, `orbit`, `CC64`'s `+`, `TIMES` and `norm2`, and the closure over `imperative`, reached C2 at 1,007 to 1,033 ms, during the spot checks and the probe sweep.
C3. It is compiled normally, not by OSR: `orbit`'s `while` loop runs at most 256 iterations a call and 131,072 calls a sweep, so its invocation counts cross the thresholds, and no method of the program has an OSR compilation.
C4. The only OSR compilations outside the JDK are of the runtime's own Java before `main` and, in the stored form, one level-3 OSR of the library's sequential range generator during the probe sweep.
C5. After the first 50 sweeps, the `while` phase still had 131 compilations, 11 of them by C2, the last at sweep 777 of 783, 41 s into the run; the tail-recursive phase had 22 and 9, the last C2 compilation at sweep 1009 of 1343.
C6. Most of them compile code that runs once a sweep: the printing of the sweep line (`OutputStream::flush`, `DecimalDigits`, `String` and `FlatString` methods, `FortressLibrary::||`, `FJavaString::make`) and `BaseTask::inATransaction`; one compiles the library's parallel range generator (C2 at sweep 631).
C7. So 50 sweeps dropped as warm-up do not mean that compilation has stopped.
C8. Limits: one run of each form, one boot; the counts are the arithmetic form's; the method of one C2 compilation is unknown, since its line merged with a sweep line.
C9. Evidence: measured with `-XX:+PrintCompilation`, one run of each form, on the jars, machine and boot 2026-12-14 10:57:37 of F-526.
C10. Detail: `reviews/jvm-benchmarking-method-2026-12-14.md`, "4.1 Warm-up and tiered compilation" and "4.2 OSR against normal compilation".
~~~

### F-528
- The plan's line: F-528 · rewritten in place; takes F-529: "the CC64 benchmark: allocation and the collector's share".
- Fates: C1, C3 and C6 stay; of C2, C4 and C5 what C6 needs.
- Its claims, word for word (C1 is the opening):

~~~
C1. Compiled and boxed, the CC64 benchmark forms allocate about 190 to 420 MiB a sweep, and G1's collections take about 1.5 % of an arithmetic sweep and about 5 % of a stored sweep.
C2. The `while` counter allocates 388 MiB a sweep (113 bytes an orbit step), the tail-recursive counter 190 MiB (55 bytes), the stored form about 420 MiB: 6.5, 6.3 and 5.1 GiB/s at the median sweep.
C3. The boxes die young: a young collection copies 2 to 20 MiB, the stored form's live arrays, about 21 MiB, fill its 9 to 10 survivor regions, and almost nothing is promoted.
C4. Under `-Xmx4g` G1's eden for the arithmetic form is 624 MiB (312 regions), collected every 88 to 100 ms with a median pause of 1.40 ms (`while`) and 1.25 ms (tail-recursive): on average 0.94 and 0.42 ms a sweep, 1.6 and 1.4 %.
C5. The stored form's pause is about 10 ms; it falls in 40 % of the sweeps (209 of 526), which are slower by its length, and averages 3.9 ms a sweep, about 5 %.
C6. So a low quantile measures the sweeps without a collection: the stored form's p10 leaves out the collector's 5 %, and a p10 compared across a change that alters allocation leaves out the change in the collector's share unless that share is given beside it.
C7. Limits: one process for each form, one boot; the allocation is the eden regions emptied × 2 MiB over the phase's sweeps.
C8. Evidence: measured, the GC logs of one process of each form, stamped with `System.nanoTime` and set against the sweeps' stamps, on the jars, machine and boot 2026-12-14 10:57:37 of F-526.
C9. Detail: `reviews/jvm-benchmarking-method-2026-12-14.md`, "4.6 Garbage collection".
~~~

### F-529
- The plan's line: F-529 · merged into F-528: "the CC64 benchmark: allocation and the collector's share".
- Fates: C1 and C5 move, with the reason of C2 in a few words. C3 and C4: test for a decision.
- Its claims, word for word (C1 is the opening):

~~~
C1. The no-op collector Epsilon cannot run the boxed CC64 benchmark forms to a steady state on this machine.
C2. With a 6 GB heap, the `while` counter's run ends after 13 timed sweeps (0 to 12) with `OutOfMemoryError: Java heap space`, 3.5 to 4.3 s after launch: its 50 warm-up sweeps alone allocate about 19 GiB (F-528, the forms' allocation), against the machine's 15 GB.
C3. Without `-XX:+AlwaysPreTouch`, sweeps 1 to 12 take 195.3 ms at the median against 46.8 ms with it, since the kernel faults in and zeroes each new page of the heap at its first write (the cause inferred; the runs show the time and that pre-touching removes it).
C4. With the heap pre-touched, Epsilon's sweeps take 46.8 ms against 44.2 ms under G1 with the same fixed, pre-touched heap, within 6 % and inside the drift (F-526).
C5. So on these forms Epsilon isolates the collector only in the first seconds.
C6. Limits: the `while` counter only, one process each, one boot.
C7. Evidence: measured, one run each with `-Xmx6g -XX:+UnlockExperimentalVMOptions -XX:+UseEpsilonGC`, the same with `-Xms6g -XX:+AlwaysPreTouch`, and G1 with `-Xms6g -Xmx6g -XX:+AlwaysPreTouch`, on the jars, machine and boot 2026-12-14 10:57:37 of F-526.
C8. Detail: `reviews/jvm-benchmarking-method-2026-12-14.md`, "4.6 Garbage collection".
~~~

### F-520
- The plan's line: F-520 · rewritten in place: "a written-bit test at each array read".
- Fates: C1, C3, C4, C5 and C7 stay: the review queue cites the entry for the question of a never-written element (R-1478). C2: the sizes of the effect once. C8: the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. A written-bit test per array read costs little in a scalar loop but stops C2's vectorisation of an elementwise loop, in a Java model of the unboxed store.
C2. At one thread, over a `double[]`, the honest case (every bit set, the throw never taken): at 2^20 elements a `long[]` bitset adds 0.11 ns a sequential read (20 %) and 0.57 to 0.82 ns a strided or random one, a `boolean[]` 0.04 ns and 0.87 to 1.73 ns; at 2^12 elements, cache-resident as microGPT's arrays are, the bitset adds 0.03 to 0.19 ns and a `boolean[]` nothing measurable.
C3. A summing loop does not vectorise even without the test, so there the test's cost is scalar; an elementwise map that C2 vectorises at 2^12 (0.199 ns an element against 0.307 ns scalar) runs at scalar speed with either test form, 2.0 times slower with `boolean[]` and 3.6 times with the bitset.
C4. On the write side, setting a bit per element at an initialising write costs 0.82 to 0.86 ns, 3 to 4 times the plain store; setting whole words after a bulk write, and a `boolean[]` flag (0.02 to 0.09 ns), cost near nothing.
C5. So the raise's cost on microGPT is its elementwise loops' lost vectorisation, which the summing loops hide in the add chain's slack.
C6. Limits: a model in Java, not compiled Fortress (as F-11's kernel models); one thread; the compiled path's other costs (boxes, the STM checks, dispatch) not included; the 2^12 and map figures from one run each.
C7. It bears on the question of a never-written element read returning zero or raising (`Specification/basic/memory-model.tex:41-43`).
C8. Evidence: timed in Java by `perf-probes/readbit-cost/run.sh`, whose runs assert every checksum, commit acd40089d5, on the 2.30 GHz Xeon (family 6, model 173, 4 CPUs) booted 2026-12-13 22:14:43, JDK 25.0.5.1, at `nice -n 19`, load 0.22 at start; no test checks it.
C9. Detail: `perf-probes/readbit-cost/REPORT.md`, sections 4 to 7.
~~~

### F-534
- The plan's line: F-534 · rewritten in place: "compact object headers".
- Fates: C1 stays without its commit in the opening. C5: the quote and its time go to the history; that the curator decided it stays in a few words. C6: where the flag stands, how to turn it off for one run, and that every timing before it ran without it stay. C2, C3, C4, C8, C9: the effect once; the rest is the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. Compact object headers, the default in JDK 28 EA and a product flag off by default in JDK 25, are on for every Fortress JVM since `fd49387e8b`; they cut the compiled boxed stored CC64 benchmark's p10 from 92.3 to 73.0 ms and about a fifth of its bytes on JDK 25, so every compiled baseline moves with the setting.
C2. On JDK 25.0.5.1, `-XX:+UseCompactObjectHeaders` alone (8-byte headers against 12) takes `CC64MandelbrotStoredBench` from 437.6 to 507.7 MB a sweep down to 345.4 to 409.6 MB, and its per-process p10 median from 92.3 (68.5 to 95.2) to 73.0 (67.0 to 83.7) ms over eight short processes; 86.0 to 68.5 ms over two long ones.
C3. JDK 28 EA's lead over JDK 25 is mostly the headers.
C4. A process's allocation a sweep is constant to within 5 KB but differs between processes, so it is read over several.
C5. Adopted at the curator's word of 17:1x UTC 2026-12-15, "Compact object headers.
C6. Just turn it on": since `fd49387e8b`, `bin/fortress_jvm_flags` holds the flag, read by `bin/fortress` and `bin/run` before `JAVA_FLAGS` (so `JAVA_FLAGS=-XX:-UseCompactObjectHeaders` turns it off for one run), by each test JVM of `build.xml`, and by the direct `java` launches of `harness-one.sh`, `junit.sh` and the count, checker-count and distance tools; every timing on record before that commit, compiled or walk, ran with the flag off, except the flag-on variants measured here.
C7. Test: `ProjectFortress/src/com/sun/fortress/tests/unit_tests/JvmFlagsJUTest.java` (the suite's JVM, and `bin/fortress` and `bin/fortress run` with `JAVA_FLAGS` unset and set).
C8. Limits: one benchmark, one boot, `FORTRESS_THREADS=1`, not run on microGPT; earlier compiled timings on JDK 25 ran with the flag off.
C9. Evidence: measured at `2114edecbe` by `perf-probes/valhalla-ea/e2/run-e2.sh`, the variants interleaved, `-XX:+PrintFlagsFinal` for the defaults; machine: `nproc` 4, Intel(R) Xeon(R) Processor @ 2.30GHz, family 6, model 173, 2300 MHz, boot 2026-12-14 07:04:07, load 0.33 to 1.50, G1 `-Xmx4g -Xss64m`, `nice -n 19`, the container's `_JAVA_OPTIONS` (diagnostic options unlocked, two base64 intrinsics off).
C10. Detail: `perf-probes/valhalla-ea/REPORT.md`, "4.4 Allocation and time against the unconverted program".
~~~

