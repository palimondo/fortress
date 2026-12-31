# Cold read of `clean.txt`: F-511, F-526, F-528, F-520, F-534

Read with `CLAUDE.md`, the `fortress-repo` skill's core, and lookups in its `references/` (not `revival-changes.md`, not `sources.md`). Nothing else was opened: no cited report, no other entry, no history.

Each open point is marked **[wording]** (I could read it two ways, or the text does not say) or **[concept]** (a term that I lack and did not find in the skill). "Blocks" means that I could act wrongly on it. "Minor" means that I guessed, and think that the guess is right.

## F-511, the two CC64 stress programs and the boxed baseline

**Established:** Two Fortress programs under `explorations/cc64-stress/` compute a Mandelbrot escape count with a complex number type that the program itself declares, `value object CC64`. They are the yardstick for P-192, that `CC64` should run as fast as the native number types. `CC64Mandelbrot.fss` (the arithmetic form) keeps no `CC64` in an array. It runs the orbit once by a `while` loop and once by tail recursion. `CC64MandelbrotStored.fss` (the stored form) writes and reads `CC64` in arrays. Each has a benchmark form, `...Bench.fss`. All four pass their asserts under walk and compiled against the one library. Today each `CC64` is a boxed object on both paths. The baseline that a later unboxing is measured against is the time of the compiled benchmark forms at `fddda816bc`: a median of 57.0 ms a sweep (`while`), 33.8 ms (tail-recursive) and 99.8 ms (stored). A sweep is one pass over a 512 x 256 grid.

**Conditions:** One thread. Compact object headers were off. The 33.8 ms hold only for the tail-recursive counter run second, after the `while` counter in one JVM, because the JIT compiles the library's range code again at that point. The sized `vector` and `matrix` are not covered. No gated test runs the programs.

**Consequence:** Compare a later time with the baseline only if it ran the same two counters in the same order. `bin/fortress` now turns the headers on, so such a comparison also counts the headers' gain, unless they are turned off for the run (F-534 gives the flag). Never compare a run of the tail-recursive counter alone with 33.8 ms. Since processes scatter (F-526), one run against the baseline shows little. `oracle.sh` compiles and runs the two programs, but not the benchmark forms, so those must be run by hand.

**Evidence:** Observed in runs: `PASS` from each program and form on both paths, and `FAIL` from a compiled copy with a wrong expected total. Boxing of the compiled values is read in the code. The second compilation of the range code was observed in one run of a later version of the form, and is inferred for the baseline's runs.

**Could not resolve:**

- "in the median 57.0 ms a sweep": the median of one process's sweeps, or over several processes? F-526 says that process medians differ by up to 17 %, so it decides how far the baseline can be trusted. **[wording]** Blocks a comparison near that size.
- "the library's range code is compiled again when the second counter starts", and "The second compilation": I take it as HotSpot's JIT. In this project "compiled" mostly means `fortress compile`, and the same entry uses it so ("a compiled copy", "Compiled values"). Only the title of the last cited section, "Deoptimization", settles it. **[wording]** Minor.
- "Both are boxed on both paths": "both" is grammatically the two forms, but what is boxed is the `CC64` values. The evidence sentence covers only the compiled path; nothing says how walk's half is known. **[wording]** Minor.
- "the `while` counter", "the tail-recursive counter": "counter" is not introduced. I take it as the function that counts the escape steps, not a counter variable. **[wording]** Minor. "The stored form runs one counter" does not say which kind (`while` or recursion).
- What the `SUM`s add up is not said. The skill (`library.md`) says that a `SUM` at a program's own number type ends in `CastError` on both paths (R-436). So "runs `SUM` over the last two as generators" can be a sum of `CC64` that works against that row, or a sum of some number computed from each element. I assume the second. **[wording]** Would mislead somebody who writes a similar program.
- "the programs do not use the sized `vector` and `matrix`" comes after `array1[\CC64,2048\]()` and `array2[\CC64,32,64\]()`, which have sizes too. The skill says that at a program's own number type these factories give plain arrays, so it fits, but the entry alone looks contradictory. **[wording]** Minor.

## F-526, the scatter of the CC64 benchmark's sweep times

**Established:** The compiled CC64 benchmark's sweep times are not steady, for two separate reasons to doubt them. Inside a process, successive sweeps are correlated, and the tail-recursive counter jumps between two levels 22 to 24 % apart, for hundreds of sweeps at a time. Between processes with the same code on the same boot, medians differ by up to 17 %, and the stored form's p10 by more (68.5 to 95.2 ms). The cause is not known. For the drift inside a process, three are excluded: the garbage collector, the JIT compilation of the hot code, and the scheduling of the thread in the virtual machine.

**Conditions:** One thread. The causes were tested in one process for each configuration on one boot, and only for the drift inside a process. Nothing is known about the cause between processes. The host (CPU frequency, other guests on the core, cache and memory) could not be tested.

**Consequence:** Sweeps of one run are not independent samples, so no confidence interval from them. One process of each of two builds does not show a difference of this size to come from the change, so several processes of each are needed. Do not try to cure the drift by tuning or disabling the collector. For the arithmetic counters a low quantile is somewhat steadier than the median; for the stored form no quantile helps. Dropping 50 sweeps as warm-up does not prove that compilation has ended.

**Evidence:** Measured: at `ee5b5ce8d1` in runs that logged collector, compilations and scheduling beside each sweep, and at `fddda816bc` and `2114edecbe` in runs of several processes.

**Could not resolve:**

- "the median differed by up to 17 %": of which form or counter? The next sentence gives the stored form's p10 a range of 39 % (68.5 to 95.2). So either the 17 % is for other forms, or the stored form's median is much steadier than its p10. Then "a difference of that size" can mean 17 % or 39 %. **[wording]** Blocks: this is the number that a worker would use to judge a result.
- The changes of level are stated for the tail-recursive counter, but the evidence against compilation is "only one of the `while` counter's eleven late compilations by C2 falls near one". Does the `while` counter change level too, or were its compilations held against the other counter's level changes? If the first, the entry never says that the `while` counter has levels. **[wording]** Blocks a check of the exclusion.
- "The `while` counter's eleven late compilations by C2" against "For the `while` counter, C2 has compiled it before the first timed sweep". I guess that the eleven are of other code, during that counter's sweeps. The words also allow recompilations of the counter itself, which would contradict the second sentence. **[wording]**
- Which form or counter the collector's exclusion was tested on (pauses subtracted, larger heap) is not said. "one process for each configuration" does not name the configurations. **[wording]** Minor.
- "compact object headers" has no pointer here; F-534 explains it. A reader who prints only F-526 has to know the JVM feature. **[wording]** Minor.
- The entry says what is not enough (two single processes) and gives no number of processes that is, nor a pointer to a method, apart from the detail reports. The skill points to P-206 for that. **[wording]** Minor.

## F-528, allocation and the collector's share in the boxed CC64 benchmark

**Established:** Because each `CC64` is boxed, a compiled sweep allocates 388 MiB (`while`), 190 MiB (tail-recursive) or about 420 MiB (stored). The boxes die young. G1 takes about 1.5 % of an arithmetic sweep and 5 % of a stored one. A process allocates a constant amount in each sweep, but the amount differs from process to process: 417 to 484 MiB for the stored form with headers off, 329 to 391 MiB with them on.

**Conditions:** One thread, 4 GB heap, headers off, one process of each form for the collector's share. The share depends on the heap: with 6 GB fixed, G1 collected about a sixth as often. Epsilon was tried with the `while` counter only.

**Consequence:** Do not quote one process's allocation as the program's; give a range over processes. In the stored form a p10 sees only sweeps without a collection, so when a change alters the allocation (as unboxing does), report the collector's share beside the p10. Do not use Epsilon to get a steady state of the boxed forms: the heap runs out first. If Epsilon is used, use `-XX:+AlwaysPreTouch`, or the first writes of the heap's pages make a sweep four times as slow.

**Evidence:** Measured: G1 logs and Epsilon runs at `ee5b5ce8d1`, and the bytes allocated by ten processes of each setting at `2114edecbe`. The reason for the slow sweeps without pre-touch is inferred.

**Could not resolve:**

- "the 50 warm-up sweeps of the `while` counter alone allocate about 19 GiB, and with a 6 GB heap that counter stopped with `OutOfMemoryError` after 13 timed sweeps". At 388 MiB a sweep, 6 GB holds about 15 sweeps, so it cannot reach a timed sweep after 50 warm-up sweeps. The Epsilon run must have had one to three warm-up sweeps, or the 13 count all sweeps. The entry does not say. **[wording]** The conclusion holds either way, but the sentence contradicts itself as it stands.
- "Epsilon isolates the collector only in the first seconds": I read it as "a comparison with Epsilon shows what the collector costs, but only for the first seconds of a run". "Isolates the collector" can also be read as "keeps it out of the measurement". **[wording]** Minor.
- "the collector's share": the pauses, or also the CPU time of G1's concurrent threads? The figures fit pauses (two collections of 10 ms in five sweeps). **[wording]** Minor.
- F-528 speaks of ten processes at `2114edecbe`; F-526 and F-534 speak of eight processes at the same commit, with the same headers on and off. Are these the same runs? **[wording]** Minor.
- Why the allocation differs between processes is neither explained nor said to be unknown. **[wording]** Minor.

## F-520, the cost of a written-bit test at each array read (Java model)

**Established:** A Java model of the planned unboxed storage (`double[]`) tests before each element read whether that element was ever written. In a loop that works elementwise, this test stops HotSpot's C2 from using vector instructions. At 2^12 elements, the size class of microGPT's arrays, the loop takes 2.0 times as long with a `boolean[]` of marks and 3.6 times with a `long[]` bitset. A summing loop is not vectorised in any case, so it shows only the test itself: nothing measurable with `boolean[]`, 7 to 38 % with the bitset. On 2^20 elements the reads wait for memory, and the test adds 7 to 20 % (sequential) or 13 to 56 % (strided, random). On the writing side, setting one bit for each element makes the write three to four times as long, a `boolean[]` mark costs almost nothing, and marking whole words after a bulk write costs nothing measurable.

**Conditions:** Java, not compiled Fortress, so without boxes, transaction checks and dispatch. One thread. The 2^12 figures and the elementwise figures are from one run each. All marks are set, so it is the cost for a correct program. microGPT was not run with the test.

**Consequence:** Raising an error at a read of a never-written element is not free: it would cost the vectorisation of microGPT's elementwise loops (inferred). Do not judge that cost by a summing loop. A worker does not decide whether such a read raises; the curator does (R-1478). If marks are built, set them in bulk after a bulk write, and choose `boolean[]` for arrays that fit the cache.

**Evidence:** Timed at `acd40089d5` by `perf-probes/readbit-cost/run.sh`, whose runs check their sums. That the test is what stops the vectorisation is inferred from runs with C2's vectorisation switched off. No test checks it.

**Could not resolve:**

- "whether such a read raises is the curator's to decide (R-1478, the error that no `catch` takes)": the gloss speaks of an error that exists, the sentence of one that is still undecided. I cannot tell what a read of a never-written element does today (perhaps it raises a Java error that no Fortress `catch` can take), nor whether the open choice is "raise or not" or "make it catchable or not". **[wording]** Blocks: a worker on arrays has to know today's behaviour and the open question.
- "13 to 56 % to a strided or random one, where the bitset is the cheaper mark": does "where" cover the strided and random reads only, or all reads at 2^20 elements? **[wording]** Decides which mark one would choose for a large sequential read.
- Which loop the 2^20 reads were timed in (summing or elementwise) is not said. **[wording]** Minor.
- "store" has two senses: "the unboxed array store" is the storage (the skill uses "array store" so), "makes the store take three to four times as long" is the write. **[wording]** Minor.
- "an initialising write": the first write of an element, or a separate operation of the array library? The skill does not have the term. **[concept]** Minor.
- The JDK and the machine are not named, though the claim is about what C2 does. **[wording]** Minor.

## F-534, compact object headers are on

**Established:** The JVM flag `-XX:+UseCompactObjectHeaders` (smaller object headers) is on for every JVM that `bin/fortress` starts, for walk and for compiled runs, and for the test suites' JVMs. It stands in the file `bin/fortress_jvm_flags`. `bin/fortress` and `bin/run` put its content before `JAVA_FLAGS`, so `JAVA_FLAGS` can override it. On JDK 25 the flag alone took the boxed stored CC64 benchmark from 92.3 to 73.0 ms a sweep and its allocation down by about a fifth.

**Conditions:** The gain was measured on one benchmark, one boot, one thread. Its effect on the arithmetic form and on microGPT is not measured. A `java` command written by hand does not get the flag unless it takes in the file.

**Consequence:** Do not compare a timing from before `fd49387e8b` (headers off) with a later one, compiled or walk. To compare fairly, use the same setting on both sides, for example `JAVA_FLAGS=-XX:-UseCompactObjectHeaders` for one run. When JDK 25 and JDK 28 EA are compared, set the flag explicitly, because their defaults differ. For a hand-written `java` command (the skill gives some), add the flag. Do not remove the flag: it is the curator's decision.

**Evidence:** Time and allocation measured at `2114edecbe` by `perf-probes/valhalla-ea/e2/run-e2.sh`, the variants interleaved. The setting is held by `JvmFlagsJUTest`, in the suite's JVM, `bin/fortress` and `bin/fortress run`, with `JAVA_FLAGS` unset and set.

**Could not resolve:**

- "The curator decided it" gives no `P-` number, so I cannot find the decision or its limits. **[wording]** Minor for the work, but it is the one claim with no place to look.
- "each the median of eight processes' p10": "p10" is explained only in F-526, which this entry does not cite. I know it from there: for each process, the time that a tenth of its sweeps stay under, then the median of the eight. **[wording]** Minor, but F-534 alone does not give it.
- "except this measurement's runs with the flag, so it does not compare with a later timing": "it" is the older timing, not "this measurement"; needs a second reading. **[wording]** Minor.
- "JDK 28 EA": early-access build, I assume. The skill names only JDK 25, and the entry does not say what the project uses JDK 28 for. **[concept]** Minor.

## Across the entries

- The cited detail paths (`reviews/...`, `perf-probes/...`, `cc64-stress/REPORT.md`) lack the leading `explorations/`, while other paths in the same entries have it (`explorations/cc64-stress/`, `explorations/coordinator/tools/...`). I take them as relative to `explorations/`; the entries do not say so.
- F-511's stored baseline is 99.8 ms (median) and F-534's stored starting point is 92.3 ms (median of p10s, another commit). Both entries name their statistic, so I can tell them apart, but only with F-526 beside them.
- The language terms that I looked up in the skill and found: one library, walk, compiled path, functional method, value object, generators and `SUM`, `array1`/`array2`, transaction checks, dispatch, gate, `oracle.sh`, `bin/run`.
