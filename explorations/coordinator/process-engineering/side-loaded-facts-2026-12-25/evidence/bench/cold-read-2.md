<!-- Cold read of clean.txt (F-511, F-526, F-528, F-520, F-534): what each entry means to a reader who has only CLAUDE.md and the fortress-repo skill. -->

# Cold read of `clean.txt`

Read: the brief, `clean.txt`, `CLAUDE.md`, the core of the `fortress-repo` skill, and its `references/` (without `revival-changes.md` and `sources.md`) for terms. Nothing else. All five entries are facts.

## F-511, the two CC64 stress programs and the boxed baseline

**Established:** Two Fortress programs in `explorations/cc64-stress/` exercise a complex number type that the program itself declares, a `value object` of two `RR64`. Both compute a Mandelbrot escape count. One, the arithmetic form, only computes with `CC64`, in two counters (a `while` loop over mutable variables, and a tail recursion). The other, the stored form, also writes `CC64` into arrays of three kinds, reads them back, and sums over arrays. Each program has a benchmark form. All four pass their asserts under walk and compiled against the one library. Today every `CC64` and number in them is a boxed object. The compiled benchmark forms give the time to beat, the boxed baseline: 57.0 ms a sweep (`while` counter), 33.8 ms (tail recursion), 99.8 ms (stored form). A sweep goes once over a 512 x 256 grid, 3,610,246 orbit steps.

**Conditions:** One thread; commit `fddda816bc`; compact object headers off. Each figure is a median over two processes. The 33.8 ms hold only for the tail-recursive counter run after the `while` counter in the same JVM. The programs do not touch the sized `vector` and `matrix`.

**Consequence:** These programs show whether `CC64` runs as fast as the native number types, the criterion of P-192. A worker who sets a later time against the baseline must
- remember that `bin/fortress` now has the headers on, so part of a gain is the headers' (F-534);
- run both counters in the same order, and not compare the 33.8 ms with a run of the tail-recursive counter alone;
- allow for the scatter between processes (F-526).
No gated test covers the programs, so a green gate says nothing about them; `oracle.sh` compiles and runs the two programs, not the benchmark forms.

**Evidence:** Runs: `PASS` from each program and each benchmark form on both paths, and a `FAIL` from a compiled copy with a wrong expected total, which shows that the asserts bite. The boxing of compiled values is read in the code. HotSpot's second compilation of the range code was seen in one run of a later version of the benchmark form and is inferred for the baseline.

**Could not resolve:**
- "Both are boxed on both paths." Unclear wording. "Both" can be the two forms, or the `CC64` and the `ZZ32` counts, or the `array1` and the `array2` of the sentence before. I take it as the two forms, with everything in them boxed. The conclusion is the same in each reading.
- "the median of the settled 16-sweep passes of two processes pooled". Unclear wording. "Settled" is not defined: I guess that the passes from before the warm-up ended are dropped, but not how many. "Pass" also has two meanings: here it is a group of 16 sweeps, and in the next sentence "a sweep is one pass over a 512 x 256 grid".
- "with tuple returns `(ZZ32, CC64)`". Unclear wording, small: it does not say whether one counter or both return the tuple.
- "do not compare with a run of that counter alone". The meaning is clear. The entry does not say in which direction the second compilation moves the time; it says that the time alone is not measured, so this is open and not badly worded.
- Whether the baseline can be compared at all with a run on another boot or machine. The skill (`references/records.md`, "Timings and citations") says that a time holds for one machine and one boot. The entry names neither, and "a later time set against it also counts the headers' effect" reads as if the headers were the only trouble. A worker could compare across boots by it.
- The boxing under walk has no stated evidence: the entry gives evidence only for compiled values. Small.

## F-526, the drift and the scatter of the sweep times

**Established:** The sweep times of the compiled CC64 benchmark are noisy in two ways. Inside one process they drift: successive sweeps are correlated, and the tail-recursive counter jumps between two levels 22 to 24 % apart and stays on each for hundreds of sweeps. Between processes with the same code, the times differ as well: the `while` counter's median by 17 % between two processes, the stored form's p10 by up to 39 % over eight processes (25 % over eight with the headers on). The cause of neither is known. For the arithmetic form, three causes of the drift inside a process are excluded: the garbage collector, the compilation of the hot code, and the guest's scheduling of the thread.

**Conditions:** One thread. The three causes were tested in one process for each configuration, on one boot, and only for the drift inside a process, not for the difference between processes. For the stored form, only the subtraction of the pauses was tried. The host (core frequency, other guests) is not tested; there was no canary, no pinning and no controlled load.

**Consequence:**
- One process of each of two builds does not show that a difference within these ranges (up to 17 to 39 %) comes from the change. More than one process of each build is needed.
- The sweeps of one run are not independent samples, so many sweeps do not make up for few processes.
- Turning the collector off or tuning it does not remove the drift.
- A low quantile is the steadier figure for the arithmetic counters; for the stored form none is steady.
- Dropping 50 sweeps as warm-up does not show that compilation has ended.

**Evidence:** Measured: at `ee5b5ce8d1` with logs of the collector, the compilations and the thread's scheduling beside each sweep's time; at `fddda816bc` and `2114edecbe` in runs of several processes.

**Could not resolve:**
- "In the two runs that were compared". Slightly unclear: I take them as the two processes named earlier, which differed only in what they logged. "Run" and "process" then name one thing.
- "50 sweeps dropped as warm-up". Clear in meaning, but it comes as if the reader knew the rule; F-511 speaks of "settled 16-sweep passes" instead. I cannot tell whether the two are the same statistic. F-528 explains the 50.
- How many processes of each build are enough. Not said, and the entry does not say that it is open. The skill points to P-206 for the design of such a measurement; the entry does not.
- C2, OSR, deoptimization, steal, vCPU, canary: known terms, or explained in the entry.

## F-528, the allocation of the boxed benchmark and the collector's share

**Established:** Compiled and boxed, the CC64 benchmark allocates very much: 388 MiB a sweep with the `while` counter, 190 MiB with the tail-recursive counter, about 420 MiB in the stored form. The boxes die young, so G1 costs little: pauses of about 1.5 % of an arithmetic sweep and about 5 % of a stored one. The allocation of a sweep is constant inside a process but differs from process to process (stored form 417 to 484 MiB over ten processes; 329 to 391 MiB over ten with the headers on). Epsilon, which never frees, cannot carry the boxed forms to a steady state on this machine: the 50 warm-up sweeps of the `while` counter alone need about 19 GiB, and the machine has 15 GB.

**Conditions:** One thread; 4 GB heap and headers off, except where the headers are named. The collector's share is from one process of each form and depends on the heap. Epsilon was run with the `while` counter only.

**Consequence:**
- Do not quote the allocation of one process as the program's; give a range over several.
- A p10 or other low quantile measures sweeps without a collection. Whoever compares p10s across a change that alters the allocation (such as unboxing) must give the collector's share beside it, or that part of the gain is missing.
- Do not use Epsilon to get a steady-state time without the collector for the boxed forms; what it gives holds for the first seconds only. If it is used, add `-XX:+AlwaysPreTouch`.

**Evidence:** Measured: G1's logs and the Epsilon runs at `ee5b5ce8d1`; the bytes allocated by each of twenty processes, ten with each headers setting, at `2114edecbe`. The reason for the fourfold time without `AlwaysPreTouch` is inferred.

**Could not resolve:**
- "So with such a heap a run under Epsilon ...". Unclear wording, small: "such a heap" can be the 6 GB heap of the sentence before, or a heap "that holds all that they allocate" two sentences earlier. Only the first makes sense.
- "with a 4 GB heap" against "with 6 GB fixed G1 collected about a sixth as often". One and a half times the heap gives six times fewer collections. I guess that the 4 GB are a maximum below which G1 sizes the heap itself, and that "fixed" sets the smallest size to the largest. The entry does not say so, and the figure looks odd without it.
- "p10" is used without its explanation or a pointer to F-526, which has it. I know the notation, so it did not block me.
- "ten processes" here and "eight processes" in F-526 and F-534, all for the stored form at `2114edecbe`. I cannot tell whether the eight are among the ten.

## F-520, the cost of a written-bit test at each array read

**Established:** In a Java model of the planned unboxed store (a plain `double[]`), a check before each read that the element has been written keeps C2 from vectorising an elementwise loop. For arrays that fit the cache (2^12 elements) that loop then takes 2.0 times as long with `boolean[]` marks and 3.6 times with a `long[]` bitset. A summing loop is not vectorised anyway, so it shows only the test's own cost: nothing measurable (`boolean[]`), or 7 to 38 % (bitset). On 2^20 elements, read from memory, the test costs 7 or 20 % on a sequential read and 13 to 56 % on a strided or random one. At writes, setting a bit for one element makes the write three to four times as long; a `boolean[]` mark, or whole words after a bulk write, costs almost nothing.

**Conditions:** Java, not compiled Fortress, whose boxes, transaction checks and dispatch are left out; one thread; the figures at 2^12 and those of the elementwise loop come from one run each. microGPT was not run with the test.

**Consequence:** This is the price of raising an error at a read of a never-written element, if the store is unboxed: for microGPT, by inference, about a tenth of a training step, chiefly in Adam's update. A worker must not judge the cost from summing loops alone. Whether such a read gives zero or raises is for the curator to decide, so a worker does not choose it. Today the program stops with an error that no `catch` takes (R-1478).

**Evidence:** Timed by `perf-probes/readbit-cost/run.sh` (`acd40089d5`), which asserts each checksum. That the lost vectorisation is the reason is inferred from runs with C2's vectorisation switched off. No test checks it.

**Could not resolve:**
- "the pure-Java program". Not in the skill, which knows three versions of microGPT, all in Fortress. I take it as a rewrite of microGPT in Java that serves as a yardstick. A project term that the entry does not explain.
- "about a tenth of a step". Clear only after a guess: a training step of microGPT, whose time would grow by about a tenth. "Step" is not explained.
- "0.03 to 0.19 ns a read, 7 to 38 %". The range has no stated dimension: I do not know what varies between its ends at 2^12 elements (the order of the reads, the loop, the run).
- The title states as a fact that the test stops the vectorisation; the evidence says that this is inferred. The entry says so itself, so it is no obstacle.

## F-534, compact object headers are on

**Established:** The JVM flag `-XX:+UseCompactObjectHeaders` is on by default for everything that `bin/fortress` starts, compiled runs included, and for the JVMs of the test suites, by a decision of the curator. It stands in the file `bin/fortress_jvm_flags`, which `bin/fortress` and `bin/run` read before `JAVA_FLAGS`. On JDK 25, whose own default is off, the flag alone took the stored CC64 benchmark from 92.3 to 73.0 ms a sweep and about a fifth off its allocation.

**Conditions:** One benchmark, one boot, one thread. The effect on the arithmetic form and on microGPT is not measured. The early-access JDK 28 has the headers on by default.

**Consequence:**
- To switch the headers off for one run, add `-XX:-UseCompactObjectHeaders` to the options in `JAVA_FLAGS`, and keep the options that stand there.
- A hand-written `java` command does not have the flag unless it takes it from that file.
- Timings on JDK 25 and JDK 28 compare only with the same setting.
- A timing on record from before `fd49387e8b` (2026-12-15) ran without the headers and does not compare with a later one, apart from the exceptions named.

**Evidence:** Time and allocation measured at `2114edecbe` by `perf-probes/valhalla-ea/e2/run-e2.sh`, with the variants interleaved. The setting is tested by `JvmFlagsJUTest.java`, in the suite's JVM and in `bin/fortress` and `bin/fortress run`, with `JAVA_FLAGS` unset and set.

**Could not resolve:**
- "`build.xml` passes it to the JVMs of the test suites." Slightly unclear: "it" is the flag, but I cannot tell whether `build.xml` reads `bin/fortress_jvm_flags` or holds a copy. Whoever changes the flag needs to know whether one place or two change.
- "The curator decided it." No number of a position, so a worker cannot look the decision up. The meaning is clear.
- 92.3 ms here and 99.8 ms in F-511 are both the boxed stored form with the headers off. The statistics differ (median of p10s, median of passes), and the entry names its own, so I could settle it, but only by comparing the two entries.

## Summary

- F-511: understood; "Both are boxed", "settled" and the two uses of "pass" are unclear wording; whether the baseline holds beyond its boot is not said.
- F-526: understood; the number of processes that would be enough is not said.
- F-528: understood; "such a heap" and the 4 GB against "6 GB fixed" need a guess.
- F-520: understood; "the pure-Java program" is a project term that neither the entry nor the skill explains.
- F-534: understood; whether `build.xml` reads the flags file or holds its own copy is not said.
