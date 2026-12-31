<!-- The check of the re-sort of the chunk "bench" of FACTS (F-511, F-526, F-527, F-528, F-529, F-520, F-534), 2026-12-25, at `9d7aa9b752`: each new entry against its sources, the cold reader's answers, the coverage of every claim of plan.md, the rules of resort.md, and what the new text adds. -->

# The check of the chunk "bench"

"The JVM note" is `reviews/jvm-benchmarking-method-2026-12-14.md`, "the Swift note" `reviews/swift-benchmarking-method-2026-12-14.md`, "the CC64 report" `cc64-stress/REPORT.md`, "the Valhalla report" `perf-probes/valhalla-ea/REPORT.md`, "the read-bit report" `perf-probes/readbit-cost/REPORT.md`. No Fortress program was run.

## In short

| Entry | Fidelity | Comprehension | Coverage | Rule |
|---|---|---|---|---|
| F-511 | 1 failure, 1 small | 2 wordings | 1 failure | pass |
| F-526 (takes F-527) | 3 failures, 1 in the note line | 3 wordings | 2 failures | pass |
| F-528 (takes F-529) | 1 failure | 1 wording | pass | pass |
| F-520 | 1 failure, 1 small | 3 wordings | pass | pass |
| F-534 | 1 failure (a false sentence) | 3 wordings | pass | pass |

The most serious ones: F-534 says that every earlier timing ran with the headers off, which F-533's timings contradict; F-526 gives as the reason why the host is not tested one that no source gives, and drops that no canary was run; F-526 drops which forms the excluded causes were tested on; F-528 says "cannot" where the source says "on this 15 GB machine".

## The mechanical checks

- An opening that holds `R-N`, `P-N` or `F-N`: none printed.
- A row that names an entry or a decision: no `proposals.rewrite` and no `proposals.add`. None needed: no row cites an entry of the chunk.
- `clean.txt`, `proposals.md` and `proposals.apply` hold the same five lines.
- `record.py apply` on a scratch copy of the record took the whole file: F-511, F-526, F-528, F-520 and F-534 rewritten, F-527 and F-529 merged. The writer had not tried it. `record.py check` was not usable there: the copy lacks the reports and the git history. The judge's trial stands for it.

## F-511

**Fidelity**

1. Failure. "`array1[\CC64,2048\]()` and `array2[\CC64,32,64\]()`, and runs `SUM` over the last two as generators." No `SUM` runs over an `array2` of `CC64`. In `CC64MandelbrotStored.fss` the generators are `SUM[n <- ns2] n`, over the `array2[\ZZ32, 32, 64\]` of counts; `SUM[n <- ns1] n`, over the `array1` of counts; and `SUM[z <- zs1] z.re` and `SUM[z <- zs1] (if z.norm2 <= 4.0 then 1 else 0 end)`, over the `array1` of `CC64`. The writer narrowed the old sentence, but not far enough. A worker on the generators of a sized two-dimensional array would take the case at a program's own type for covered. It also answers the cold reader's question on R-436, since what is added is a number.
   Proposed: "It runs `SUM` over arrays as generators: over the `array1` of `CC64`, adding a number computed from each element, and over the `array1` and the `array2` of the `ZZ32` counts."
2. Small. "so a later time set against it also counts what the headers save": that they save time is shown for the stored form only (F-534, "the effect on the arithmetic form ... is not measured"). Proposed: "also counts the headers' effect".

Everything else holds: the programs (both files), the times (the CC64 report, section 6), the headers (its command line sets no flag, and JDK 25's default is off), the order of the counters and the two kinds of evidence for it (the JVM note, 4.3), the wrong total (section 1, "What `CC64MandelbrotStored.fss` asserts", last paragraph), the byte oracle (`oracle.sh`'s header, "compiled on the one library and run").

**Coverage**

3. Failure. C6 has "the median of 16-sweep passes from the fifth on, two runs pooled". The new text has only "in the median", and `proposals.md` does not list the rest as removed. It changes a decision: how much a difference from 57.0 ms means. Two processes stand behind each figure, and F-526 and F-534 give another statistic, a p10. The cold reader marked it as blocking ("the median of one process's sweeps, or over several processes?").
   Proposed: "measured at `fddda816bc`, each figure the median of the settled 16-sweep passes of two processes pooled: 57.0 ms a sweep for the `while` counter, 33.8 ms ... and 99.8 ms ...". "From the fifth on" was off by one, as the assessment found; "settled" avoids it.

All other claims stand where `proposals.md` says. The removals pass the test: the time per orbit step follows from two figures that stay; the warm-up of 2 to 3 passes is answered by F-526; the machine is in the section that the entry names; "the same host and boot" is stated in `fortress-repo`, `references/records.md`, "Timings and citations", and no `sources.md` cites F-511 for it.

**Comprehension**

- "is compiled again": in this project "compiled" means `fortress compile`. Wording: "HotSpot compiles the library's range code again when the second counter starts", and in the evidence "That second compilation by HotSpot was observed ...".
- "The stored form runs one counter": add "the `while` one" (`CC64MandelbrotStoredBench.fss` has only `orbit`).
- "Both are boxed on both paths": the reader found the right meaning. The words stay, since `representation-design/01-table-and-codegen.md:458` quotes them.
- The sized `array1` against the sized `vector`: the pointer to F-510 answers it. No change.

## F-526, with F-527

**Fidelity**

1. Failure. "the host is not tested, since the guest cannot read its core's frequency or see what other guests do to its core, cache and memory". The sources do not give this as the reason, and it reads as "cannot be tested". The JVM note, section 1: "the host (frequency, a co-tenant on the core or its memory), which only a canary can test"; section 4.8: "What cannot be observed must be measured by its effect: a canary". The runs were not taken because their time was an open question to the curator (its "Decisions"). The old C9 had both halves: "and no canary, pinning or controlled-load run was taken". See 5.
2. Failure, a condition dropped. "Three causes of the drift inside a process are excluded", said of "the compiled CC64 benchmark", which here is both forms. For the stored form the note reports one of the tests only, the subtraction of the pauses (4.6, the table's last row). The larger heap (`g1-fixed`), the compilations against the changes of level (4.1, `pc-arith`) and the scheduling (4.8, `obs-arith`) are reported for the arithmetic form. The old F-527 had "the counts are the arithmetic form's" in its limits (C8), and `proposals.md` does not list its removal. Whoever looks for the cause of the stored form's drift would skip causes that nobody set against it. This also answers the cold reader's fourth point.
3. Failure, a condition dropped. "Between processes that ran the same code on one boot, the median differed by up to 17 %." The source of the 17 % is 49.7 and 58.1 ms for the `while` counter, in `pc-arith` and `obs-arith`, "two instrumented processes that differed only in their logging" (F-511's C13). The logging is a possible part of the difference, and the counter is not named.
4. The note line of `proposals.apply` would write a false correction into the history: "the levels are held for hundreds of sweeps (the JVM note, section 6), not for tens of seconds", and `proposals.md` says that "no section that was read says" the latter. The note's section 1 says: "The tail-recursive counter switches between two discrete levels ... for tens of seconds at a time." At about 30 ms a sweep the two say nearly the same. The entry's words are sound; the note line and `proposals.md` drop the "correction".

**Coverage**

5. Failure. C9's "no canary, pinning or controlled-load run was taken" is gone, and `proposals.md` lists C9 as kept under "Limits". Its decision: what to run next to find the cause.
6. Failure, small. C6's "safepoints other than the collector's" is removed because "the report's section 8 lists what was tested", but the entry does not name section 8. Add "8. What could not be verified or reached" to the JVM note's sections in "Detail".

Proposed limits for 1, 2 and 5: "Limits: one thread; the causes were tested in one process for each configuration, on one boot, and say nothing about the differences between processes; for the stored form, only the subtraction of the pauses is reported; the host is not tested: the guest cannot read its core's frequency or see what other guests do to its core, cache and memory, and no canary, a fixed piece of work timed beside the benchmark, was run; a move between vCPUs inside one sweep would not have been seen."

The rest of the coverage holds, F-527's removals (C4, C5's counts, C6's names) and F-511's C7 to C13 included. The correction of the CPU steal is right (the Swift note, "What it is not": "beside run 4 (the only run with such a log)"), and so is the narrowing of "before the first timed sweep" to the `while` counter (4.1 names `orbit` and the closure over `imperative`, not `countOrbit`).

**Comprehension**

- "a difference of that size" can be 17 % or 39 %, which the reader marked as blocking. Wording, with 3 above: "Between two processes that ran the same code on one boot and differed only in what they logged, the median of the `while` counter differed by 17 %. The stored form's p10, the time that a tenth of its sweeps stay under, ran from 68.5 to 95.2 ms over eight processes, a range of 39 %, and from 67.0 to 83.7 ms, 25 %, over eight with compact object headers on (F-534). So one process of each of two builds does not show that a difference within these ranges comes from the change."
- "only one of the `while` counter's eleven late compilations by C2 falls near one": the reader could not tell whether the `while` counter changes level, nor whether the eleven are of the counter's own code. It does change level (4.8: "44 to 47 ms in sweeps 50 to 169, 59.9 ms in sweeps 370 to 409"), and the one is of the library's parallel range generator (4.1). Wording: "the changes of level, which the `while` counter shows too, do not fall together with deoptimizations; and of the eleven compilations by C2 after the first 50 sweeps of the `while` counter, only one, of the library's parallel range generator, falls near a change of its level."
- "compact object headers" without a pointer: "(F-534)", as above.
- How many processes are enough: rightly not said. P-206 and the benchmark suite's design hold it.

## F-528, with F-529

**Fidelity**

1. Failure. "Epsilon, the collector that frees nothing, cannot carry the boxed forms to a steady state". The source has a condition: "For the boxed forms Epsilon cannot reach steady state on this 15 GB machine" (the JVM note, section 1), and "against 15 GB of memory" (4.6). `proposals.md` removes the machine's memory "since the heap that was given is named", but the 6 GB heap is not what makes it impossible. With a heap over 19 GiB the warm-up fits. The assessment's reason, that Epsilon frees nothing, is a good one, if the sentence says what follows from it.
2. The ranges in MiB are converted right: 417.3 to 484.2 and 329.4 to 390.6. The heap as a condition of the collector's share is sound (4.6: a six times longer period under 6 GB).

**Comprehension**

- "the 50 warm-up sweeps ... allocate about 19 GiB, and with a 6 GB heap that counter stopped ... after 13 timed sweeps": the reader saw a contradiction. The 50 are the first 50 timed sweeps, which the statistics drop, and the 13 are the first of them ("13 timed sweeps of the `while` counter (0 to 12, after the spot checks and the probe)", the note's "For FACTS").
  Wording, with 1: "Epsilon, the collector that frees nothing, carries the boxed forms to a steady state only with a heap that holds all that they allocate: the first 50 sweeps of the `while` counter, which the statistics drop as warm-up, alone allocate about 19 GiB, more than the container's memory. With a 6 GB heap that counter stopped with `OutOfMemoryError` after 13 sweeps."
- Small: "each of the ten processes" in the evidence is twenty, ten with each setting: "each of the twenty processes". The eight processes of F-526 and F-534 are the short ones among these ten.
- Why the allocation differs between processes: the Valhalla report infers "the JIT's per-process decisions" (4.4). It may stand as "(by inference from what the JIT decides in each process)". It changes no decision, so its absence is no failure.

**Coverage:** every claim of F-528 and F-529 and F-534's C4 stand where `proposals.md` says. F-529's C4 changes no decision that the collector's share does not settle. C3 is rightly kept.

**Rule:** the opening holds the allocation and the collector's share. It passes as what all its claims share, and leads a searcher for either; a searcher for Epsilon arrives by "garbage collector".

## F-520

**Fidelity**

1. Failure. "So on microGPT the test would cost the vectorisation of the elementwise loops, which a timing of summing loops alone does not show". Beside "2.0 times" and "3.6 times" and with no size, it lets a reader conclude that microGPT would slow down by such a factor. The evidence shows much less: of the hot loops of the pure-Java microGPT's step "only Adam's update is vectorised" (`java-baseline/REPORT.md`, section 5), and `reviews/uninit-read-peers-2026-12-14.md`, section 8, infers "about 10 µs a step there, 9 % of today's baseline". The assessment named this narrowing. The writer left it out on purpose, because the review holds it, but the entry does not point to the review. It has a decision: review-queue item 675 weighs the raise by this cost and cites F-520 for it, and is the next item for the curator.
   Proposed: "So on microGPT the test would cost the vectorisation of its elementwise loops, chiefly Adam's update, by inference about a tenth of a step of the pure-Java program (`reviews/uninit-read-peers-2026-12-14.md`, section 8); a timing of summing loops alone does not show it. microGPT was not run with the test."
2. Small. "timed at `acd40089d5`": the runs were taken at `5a47d4a7d1` (the read-bit report, section 2), and `acd40089d5` is the commit that brought in the probe. Wording: "timed by `perf-probes/readbit-cost/run.sh` (`acd40089d5`), whose runs assert every checksum".

The figures hold (sections 4 to 7), and both corrections of the old text are right: a strided or random read, and the store with the bit against the bit alone.

**Comprehension**

- "13 to 56 % to a strided or random one, where the bitset is the cheaper mark": the reader could not tell which mark is cheaper for a sequential read at 2^20 elements. There it is the `boolean[]`. The old C2 gave each mark its figure. Wording: "the test adds 7 % (`boolean[]`) or 20 % (bitset) to a sequential read of the summing loop, and 13 to 27 % (bitset) or 21 to 56 % (`boolean[]`) to a strided or random one." It also says which loop was timed there.
- "whether such a read raises is the curator's to decide (R-1478, the error that no `catch` takes)": the reader could not tell what happens today, and marked it as blocking. Wording: "whether such a read gives a zero or raises is the curator's to decide; today it stops the program with an error that no `catch` takes (R-1478)."
- "At an initialising write": listed by the reader as a concept. Wording: "When an element is first written". "store" has two senses in the entry: "makes the store take" becomes "makes the write take".
- The JDK and the machine: the report's, rightly.

**Coverage:** every claim stands as `proposals.md` says. R-1478 holds the section of the specification that C7 named with line numbers.

## F-534

**Fidelity**

1. Failure, a false sentence. "Every timing on record from before `fd49387e8b` (2026-12-15), compiled or walk, ran with the headers off, except this measurement's runs with the flag". The old text said "ran with the flag off". That is not the same: JDK 28 EA has the headers on without the flag, as this entry says two sentences before. The Valhalla report's runs on JDK 28 EA are of 2026-12-14 (`2114edecbe`, section 2: "JDK 28 EA runs with `UseCompactObjectHeaders` true by default"), and F-530, F-531 and F-533 hold their times, F-533 of the compiled stored benchmark.
   Proposed: "Every timing on record from before `fd49387e8b` (2026-12-15), compiled or walk, ran with the headers off, except this measurement's runs with the flag and the runs on JDK 28 EA, so an older timing does not compare with a later one." It also mends the "it" that the reader read twice.

The rest holds. `bin/fortress` and `bin/run` put the file's lines before `JAVA_FLAGS`. Each `<junit>` of the root `build.xml` has the flag (twelve of twelve, by a parse of the file). `JvmFlagsJUTest` has the suite's JVM and the four runs. "The curator decided it" is his word, printed by `show.py`: `2026-12-15T17:16:29`, "Compact object headers. Just turn it on".

**Comprehension**

- "p10" is not explained in the entry, and the entry does not say that the processes' ranges overlap (68.5 to 95.2 against 67.0 to 83.7 ms), since its ranges moved to F-526. One pointer mends both: "each the median of eight processes' p10 (F-526, what a p10 is and how far the processes lie apart)".
- "`JAVA_FLAGS=-XX:-UseCompactObjectHeaders` turns it off for one run": true, and in the old text too, but written so it replaces the heap and the stack that `JAVA_FLAGS` holds from the skill's setup, or the scripts' own defaults. The pair then differs in two things, and F-528 says that the collector's share depends on the heap. Wording: "so `-XX:-UseCompactObjectHeaders`, added to the options in `JAVA_FLAGS`, turns it off for one run".
- "JDK 28 EA": "the early-access JDK 28 (EA)" at its first use.
- "The curator decided it" with no number: no entry of POSITIONS holds it. The history does. No change.

**Coverage:** the claims stand as `proposals.md` says. C3's removal passes: which JDK to compare with which is decided by "only with the same setting", and no live file cites it. The list of tools in C6 passes too: `harness-one.sh`, `junit.sh` and the count tools read the file today, and the sentence on a `java` command tells a worker what to look for.

## Concepts that the reader lacked

- C2 and p10: in `concepts.md`, with the right places (`fortress-repo`, `SKILL.md`, and `references/records.md`, "Timings and citations"). The reader did not stumble on C2. The skill holds neither today, so F-534 needs the pointer above until it does.
- None to add. "Initialising write" and "JDK 28 EA" are wording in one entry each.

## Repoints

Right: `PLAN.md:161`, `01-table-and-codegen.md:458` and `:498`. No other live line cites one of the seven for a claim that moved. One addition for the applier: PLAN's line says "by 12 %, and by 17 % on a later boot", and F-526 no longer holds the 12 %. So the line becomes "differed in median by up to 17 % (F-526)".

## Two rules, sentence by sentence

- No line number, no restated row, no status word, no pointer that runs the wrong way, no entry outside the chunk written, no rule of work written into an entry. F-526's "one process of each of two builds does not show ..." is what the fact means, not a procedure.
- F-511's sentence on `oracle.sh` names a tool of the revival. It stays: it says what still runs the programs, which is evidence of this entry, and a worker who changes or moves them breaks that tool. The skill says only that the tool compiles "a fixed set".

## What the new text adds

Lengths in characters, whole lines.

| Entry | Old | New | Opening old | Opening new |
|---|---|---|---|---|
| F-511 | 4,989 | 2,857 | 231 | 153 |
| F-526 | 2,817 | 2,964 | 166 | 131 |
| F-527 | 1,804 | merged | 169 | |
| F-528 | 1,591 | 2,179 | 177 | 142 |
| F-529 | 1,274 | merged | 104 | |
| F-520 | 1,866 | 1,960 | 154 | 128 |
| F-534 | 2,197 | 1,543 | 313 | 141 |
| all | 16,538 | 11,503 | 1,314 | 695 |

| Entry | Sentence added | Where it came from | At its source | Decision |
|---|---|---|---|---|
| F-511 | the baseline ran with the headers off, and what that does to a comparison | assessment, finding 1 | holds, but "save" (fidelity 2) | against which time an unboxed form is set |
| F-511 | "Processes that run the same code differ in their times (F-526 ...)" | pointer to where C7 to C13 went | holds | how much one run shows |
| F-511 | "That compiled values are boxed is read in the code." | the shape, kind of evidence | holds (`01-table-and-codegen.md`, "Every value is a box") | whether to trust it |
| F-511 | `oracle.sh` compiles and runs the two programs | assessment | holds | whether the programs can be changed or moved |
| F-526 | the ranges of the p10 over eight processes | F-534's C2 | hold (4.4) | whether one p10 of each build shows a gain |
| F-526 | the tests say nothing about the differences between processes | assessment, finding 2 | holds (the JVM note, section 3) | where to look for that cause |
| F-526 | "since the guest cannot read ..." | the writer's link of two clauses of C9 | does not hold (fidelity 1) | |
| F-526 | hot code compiled before the first timed sweep for the `while` counter only | F-527, narrowed | holds (4.1, 4.3) | whether a sweep of the other two measures settled code |
| F-528 | the allocation with the headers on, over ten processes | F-534's C2 | holds | which allocation a new one is set against |
| F-528 | the share depends on the heap, "a sixth as often" | assessment | holds (4.6) | whether 5 % holds under another heap |
| F-520 | that the lost vectorisation is inferred from runs with it switched off | the shape, kind of evidence | holds (section 6) | whether to trust it without the machine code |
| F-534 | a `java` command by hand has the flag only if it reads the file | assessment | holds | how to start a JVM for a measurement |
| F-534 | timings on the two JDKs compare only with the same setting | the Valhalla report, "For FACTS", item 5 | holds | how to compare the two JDKs |

Each sentence that holds passes the test of "What stays, and what is removed".
