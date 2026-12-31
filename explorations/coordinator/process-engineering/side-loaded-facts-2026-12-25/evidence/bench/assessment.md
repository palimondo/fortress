<!-- The assessment of the chunk "bench" (F-511, F-526, F-527, F-528, F-529, F-520, F-534) for the re-sort of FACTS, at `08c51ab680`, 2026-12-25: what each entry's sources settle, which checks fail, and where the rules of resort.md depart from plan.md. -->

# The assessment of the chunk "bench"

Read for it: the seven entries with their citing lines and histories; the cited sections of `cc64-stress/REPORT.md`, `reviews/swift-benchmarking-method-2026-12-14.md` ("the Swift note" below), `reviews/jvm-benchmarking-method-2026-12-14.md` ("the JVM note"), `perf-probes/readbit-cost/REPORT.md` and `perf-probes/valhalla-ea/REPORT.md`; the four programs; `bin/`, `build.xml` and `JvmFlagsJUTest.java`. Nothing was run. Section 8 of the map, `remains.md` and the checks of 2026-11-24 name none of the seven. `C1` and so on are the claim numbers of `plan.md`.

## In short

| Entry | Scope | Present meaning | Evidence | Comprehension | Ownership | Consistency | Disposition |
|---|---|---|---|---|---|---|---|
| F-511 | fail | fail | pass, one kind missing | fail | fail | fail (F-534, F-526) | reorganize |
| F-526 | fail | pass | fail (C7) | fail | fail | fail (Swift note) | reorganize, takes F-527 |
| F-527 | fail | pass | fail (C1, C2 for two of three counters) | pass | fail | fail (F-511) | reorganize, merged into F-526 |
| F-528 | fail | fail | pass | pass | pass | fail (F-534) | reorganize, takes F-529 |
| F-529 | fail | pass | pass | pass | fail | pass | reorganize, merged into F-528 |
| F-520 | fail | pass | pass, one inference unmarked | fail | pass | pass | reword |
| F-534 | fail | fail | pass, one inference unmarked | pass | fail | fail (F-528) | reorganize |

All seven go to rewrite. No entry is marked investigate: each doubt was settled by a read, or the claim can be narrowed to what the source holds. The open questions are at the end.

## Four findings that cross the entries

1. **The baseline and the allocation figures were taken with compact object headers off, and no entry but F-534 says so.** F-511's runs are of 2026-12-13, F-528's of 2026-12-14; `fd49387e8b`, which turned the headers on, is of 2026-12-15, 17:36 UTC. On the stored form the headers alone take about a fifth off the time and the bytes (`valhalla-ea/REPORT.md`, section 4.4). A worker who times an unboxed form on today's tree against F-511's 99.8 ms counts that fifth as a gain of the unboxing. So F-511 and F-528 each need the condition, with a pointer to F-534 (compact object headers).
2. **What the runs exclude is a cause of the drift inside one process, not of the differences between processes.** The JVM note took one process for each configuration (its section 3), so it says nothing on why whole processes differ. F-511's C12 already sends both questions to F-526: "The cause of the drift and of that shift is not found (F-526, what the drift is not)." The merged F-526 must tie C1 and C3 to C7 to the drift inside a process, and say of the differences between processes only that their cause is not found.
3. **The processes differ by more than F-511 says.** F-511 gives "up to 12 %" and "17 % on a later boot", in medians. Over the eight short processes of `valhalla-ea/REPORT.md`, section 4.4, the stored form's p10 runs from 68.5 to 95.2 ms with the headers off (39 %) and from 67.0 to 83.7 ms with them on (25 %), one boot, the variants interleaved. The figures stand in F-534's C2, but what they show about scatter is F-526's subject. Without them a reader takes 12 to 17 % for the bound, or takes the p10 for a stable statistic (F-511's C10).
4. **A process's allocation is its own.** F-534's C4, "A process's allocation a sweep is constant to within 5 KB but differs between processes, so it is read over several", belongs to F-528, see F-534 below.

## F-511: reorganize

**Settled**
- C1, C3, C4: hold, by the programs and sections 1, 3 and 4 of the CC64 report. The compiled asserts were shown live on the arithmetic form only (section 1, "a copy of the arithmetic form with 19047 expected").
- C4, "its `CC64` extends no trait": true of both forms (section 2: "the stored form's CC64 is the same bare `value object` as the arithmetic form's"). As it stands, it suggests that the other form's `CC64` extends one. That plain arrays ask for no trait is F-510's claim.
- C5, "Both are boxed on both paths": still so. No rung that unboxes has landed (`representation-design/00-rungs.md`, "What has landed": the clean-up rungs alone), and F-11 holds that the code generator boxes every number. The entry names no kind of evidence for it. The sources: read in the code (`representation-design/01-table-and-codegen.md`, the paragraph "Every value is a box"), and for the compiled stored form observed, since a JFR recording counts `CC64` objects among the allocations (`valhalla-ea/REPORT.md`, section 4.4, on JDK 28 EA).
- C6: the three figures hold (section 6, "The steady baseline"). "from the fifth on" is off by one: the passes are numbered from 0 and passes 0 to 4 are dropped (Swift note, Appendices A and B), so the sixth is the first counted. The words leave the entry by the plan in any case.
- C19, "no gated test holds the programs": holds; no file under `ProjectFortress/` names them. But the byte oracle, `explorations/coordinator/tools/byte-oracle/oracle.sh`, compiles both on the one library and runs them at one thread, and a failed assert ends in exit 1, which it counts as a failed step. Both printed `PASS` there on 2026-12-25 (`perf-probes/facts-fields/evidence/oracle.txt`). Worth a few words: a worker who changes or moves the programs breaks that tool. Nothing reruns them under walk.

**Fails**
- Scope: "The boxed baseline is the benchmark forms' steady time" has neither its commit beside it nor the headers' setting (finding 1).
- Present meaning: C7 to C18 tell how the baseline was examined, in 16-sweep passes that the forms' per-sweep lines have since replaced (section 7 of the report: "section 6's medians are superseded as the statistic").
- Comprehension: "fn@1386" is a line number in a class's name. The pass statistics of C8 to C11 (lag-1 for each phase, how many independent samples) are the report's.
- Ownership: two subjects, the programs with their baseline, and the scatter of their times.
- Opening: it holds a number, "runs P-192's two stress programs", and two claims. It must lead both readers here, the one who looks for the CC64 stress programs and the one who looks for their boxed baseline.
- C2 restates P-192, whose own text names the two forms and the criterion. A pointer with a few words takes its place.

**Where the rules depart from the plan**
- C15 to C18, the second counter's recompilation: the plan moves all to F-526. C15 and C17 are the condition under which C6's figure 33.8 ms holds, and C6 stays. By `resort.md`, "Where a claim goes", a condition stays with its claim. It is also no scatter: a reader of F-526's opening would not look there for an effect of the order of two counters. So one sentence stays in F-511, beside the 33.8 ms: the counter ran second in the same JVM, on library code that was compiled again for both counters, so the figure does not compare with a run of that counter alone, whose time is not measured. C16's class names and C22's stamps are the report's. C18, that the stored form runs one counter, takes a few words. The kind of evidence: observed in one run of the per-sweep form, inferred for the baseline's runs, whose counters run in the same order (C22).
- C13: the same host and boot is a rule of work, and `fortress-repo`'s `references/records.md`, "Timings and citations", states it ("Two timings that do not name the same CPU lines and boot time are not comparable"). No `sources.md` cites F-511 for it, so nothing is to repoint. What the fact means for these forms stays, in F-526: a difference between single processes that is within their own spread shows nothing. It should read as that meaning and not as a procedure, since how the measurements are designed is still open with the curator (PLAN, "The benchmark suite's design"; P-206).
- F-511 needs the pointer to F-526 beside the baseline. Without it a reader sets one run against 57.0 ms.

## F-526: reorganize, takes F-527 and F-511's C7 to C13

**Settled**
- C2 to C6: hold, by sections 1, 3, 4.1, 4.6 and 4.8 of the JVM note.
- C7, **beyond its source**: "`vmstat 5` showed `st 0` through F-511's baseline runs". The Swift note, section 7, "What it is not", says that the `vmstat` log was taken "beside run 4 (the only run with such a log)". Run 4 is the run with the collector's log, which the baseline leaves out (CC64 report, section 6: "Run 4 carried the collector log and is left out"). The report's own "throughout" does not say which run. So: in one run of the arithmetic form beside the baseline's, with the collector's log on. On the later boot the guest had 4.33 s of steal in 5,186 CPU-seconds since it started (JVM note, section 4.8), so steal is small, not nil.
- C9: each limit holds and is needed. The one that matters most for a decision is that the host is not tested.

**Fails**
- Scope: C1 says "The drift", and C2 defines it inside a process, but the merged entry will hold the differences between processes too (finding 2).
- Evidence and consistency: C7, above.
- Comprehension: "lag-1 +0.74 to +0.88" is used with no word on what it shows. One size and "successive sweeps are correlated" is enough; the rest is the report's.
- Ownership: F-527, and C7 to C13 of F-511, answer the same question.
- Opening: C1 is true but names only what is excluded. The merged opening has to lead to three things: the drift inside a process, the differences between processes, and that no cause is found. Nothing more.

**What the merged entry needs from the givers**
- F-511's C8 to C10, in a sentence each: a run's sweeps or passes are not independent samples; medians of processes differ (finding 3 has the range); a low quantile is steadier for the arithmetic counters. For the stored form it is not: there the p10 moves with the process (C11, and finding 3).
- C10 of F-526, that disabling or tuning the collector does not remove the scatter: stays, a decision of whoever designs the measurement.
- F-527: below.

## F-527: reorganize, merged into F-526

**Settled**
- C1 and C2 hold **for the `while` counter only**. The JVM note, section 4.1, gives the times 1,007 to 1,033 ms for `orbit`, the operators and the closure over `imperative`, from the arithmetic form's run. The program's one probe sweep runs the `while` counter (`CC64MandelbrotBench.fss`, `run`). The tail-recursive counter has run only the nine spot cells before its first timed sweep, and as its sweeps start the library's range code is thrown away and compiled again (section 4.3; F-511's C16). For the stored form no section gives a time. So "In the compiled CC64 benchmark forms the hot code reaches C2 before the first timed sweep" is wider than its evidence, and F-511's C16 says otherwise for the second counter.
- C3: holds for both forms' own methods (section 4.2).
- C5 to C7: hold, from one run of the arithmetic form.

**Fails**
- Scope, evidence and consistency: C1 and C2, above.
- Ownership: it answers F-526's question, why the times scatter and what a warm-up shows.

**For the merge:** C1 narrowed to the `while` counter; C3 in a few words (compiled normally, not by on-stack replacement); C7 with its ground in a few words, that code which runs once a sweep, such as the printing of the sweep's line, is still being compiled late in the run. C4 goes: it is about code that ran before the first timed sweep, and changes no decision that C3 does not. C5's counts, C6's method names and C8's merged line are the report's.

## F-528: reorganize, takes F-529 and F-534's C4

**Settled**
- C1 to C6: hold, by section 4.6 of the JVM note, for one process of each form with the headers off.
- The stored form over ten processes with the headers off allocates 437.6 to 507.7 MB a sweep, about 417 to 484 MiB, and with them on, which is today's setting, 345.4 to 409.6 MB (`valhalla-ea/REPORT.md`, section 4.4). So the "about 420 MiB" of C1 and C2 is the low end for its setting. F-528 counts in MiB and F-534 in MB: use one unit.

**Fails**
- Scope: "allocate about 190 to 420 MiB a sweep" reads as the forms' property and is one process's figure.
- Present meaning: the figures are of the setting before the headers (finding 1).
- Consistency: with F-534's C2 and C4, above.
- Opening: it holds four figures and two claims. It has to lead to the allocation and to the collector, since a searcher for Epsilon arrives by the collector.

**For the rewrite**
- C6 is the entry's use: it stays, with the stored form's pauses, which fall into two of five sweeps, as its ground.
- The collector's share depends on the heap: with a heap fixed at 6 GB, G1 collected about a sixth as often (section 4.6). So "under G1 with a 4 GB heap" is a condition of C1 and stays, although the plan sends flags to the report.
- C3's "the boxes die young" stays in a few words: it is why nothing accumulates (F-526's C5).

## F-529: reorganize, merged into F-528

**Settled**
- C1 to C5: hold, by section 4.6.
- C3 has a decision, so it stays in one sentence. The JVM note recommends Epsilon for the unboxed form, as a check that it allocates nothing, and whoever then runs it without `-XX:+AlwaysPreTouch` times the kernel's page faults: four times the sweep here. The cause is inferred, as C3 says.
- C4 has none: that the collector's own cost is small on these forms is F-528's C1 already. It goes.

**Fails**
- Scope: "on this machine" in the opening. The reason is not the machine alone: Epsilon frees nothing, so the heap must hold all that the run allocates, and 50 warm-up sweeps of the `while` counter allocate about 19 GiB. In that form the claim does not age.
- Ownership: it is one consequence of how much the forms allocate.

**For the merge:** keep "boxed" beside C1 and C5. The limit holds for the boxed forms, and the same section says that Epsilon suits a form that allocates nearly nothing.

## F-520: reword

**Settled**
- C2 to C4: the figures hold, by sections 4 to 7 of the probe's report.
- C4, "costs 0.82 to 0.86 ns, 3 to 4 times the plain store": by section 7 the bit adds 0.82 to 0.86 ns, and the store with the bit takes 3.2 to 4.2 times the plain store's time. As written, the added cost alone seems to be 3 to 4 times.
- C5 is an inference and is not marked as one: "So the raise's cost on microGPT is its elementwise loops' lost vectorisation, which the summing loops hide in the add chain's slack." No run measured microGPT with the test. What narrows it: in the pure-Java microGPT, C2 vectorises none of the matrix products (F-355), and the loop that it does vectorise is Adam's update (`reviews/uninit-read-peers-2026-12-14.md`, "Where the sources give no answer", which infers about 10 µs of a step of about 113 µs).
- C7: the question is still open, and is the curator's to decide (R-1478, a read of a never-written element stops the program with an error that no `catch` takes; review-queue item 675). The row holds the specification's section, so the pointer replaces the path with its line numbers.

**Fails**
- Scope: "costs little in a scalar loop" does not hold for a scalar loop that gathers from memory: at 2^20 elements the test adds 13 to 56 % to a strided or random read (section 4), and at 2^12 the bitset adds 37 to 38 % (section 5). It holds for the `boolean[]` test on arrays that fit the cache. The opening's one claim is the lost vectorisation, in a Java model.
- Comprehension: "hide in the add chain's slack" needs the report to be understood; "(as F-11's kernel models)" tells a reader nothing. In C3 "runs at scalar speed ... 3.6 times" puzzles: the plain loop at scalar speed takes 1.5 times (0.307 against 0.199 ns), and the rest is the test itself.
- A line number: "`Specification/basic/memory-model.tex:41-43`".

**For the rewrite**
- What stays by the plan stays. C4 stays: it decides which mark a store would take, if the raise is chosen.
- Review-queue item 675 holds its own copy of the sizes at 2^12 and of the 2.0 and 3.6 times, so cutting C2 here leaves the item whole. Its citations of F-520 stay right.

## F-534: reorganize

**Settled**
- C2: the figures hold (section 4.4).
- C6: the flag stands in `bin/fortress_jvm_flags`, read by `bin/fortress` and `bin/run` before `JAVA_FLAGS`, so the caller's value wins, and passed to each `<junit>` of `build.xml`. All read in the files at `08c51ab680`.
- "every Fortress JVM" is **wider than the tree**. These launchers in `bin/` build their own flags and do not read the file: `runOpt`, `runCollect`, `runOptCollect`, `debugOpt`, `BytecodeOptimize`, `fortress_leaks`, `fortress-old`, `pfjava`. Three unit tests also start `java` directly without it (`NodeHashJUTest`, `RatsTempDirJUTest`, `ComponentStoreJUTest`). So: the JVMs of `bin/fortress`, compiled runs included, and of the test suites.
- C6's list of tools is short today: `tools/suite-compiled/run.sh` and several probes read the file too. A list of sites ages. What holds without one: a `java` command written by hand gets the flag only if it reads that file. A worker who measures with such a command needs that sentence.
- C5: no entry of POSITIONS holds the decision (none names compact object headers), so the entry keeps, in a few words, that the curator decided it. His words and their time are already in the entry's history, in the note of 2026-12-15, 17:36.
- C7: the test holds what C7 says: the suite's JVM, and `bin/fortress` and `bin/fortress run` with `JAVA_FLAGS` unset and set.

**Fails**
- Scope: "are on for every Fortress JVM", above; and "so every compiled baseline moves with the setting", an inference from one benchmark at one thread. Neither microGPT nor the arithmetic counters were run with and without the flag, which only the last sentences say.
- Present meaning: "Adopted at the curator's word of 17:1x UTC 2026-12-15, "Compact object headers. Just turn it on"" is history.
- Ownership: C4 is about the benchmark's allocation, not about headers.
- Consistency: with F-528, finding 1.
- Opening: a commit, three figures and two claims.
- "earlier compiled timings on JDK 25 ran with the flag off" in C8 repeats C6.

**Where the rules depart from the plan**
- C4: the plan leaves it to the report. It has a decision, in how many processes to read an allocation, and `valhalla-ea/REPORT.md`, "For FACTS", item 4, names the error that it prevents ("taking one process's allocation as the program's"). It qualifies F-528's figures, each from one process, so it moves to F-528, with its evidence (ten processes of the stored form with the headers off) and its section, 4.4.
- C3, that JDK 28 EA's lead over JDK 25 is mostly the headers: the few words "the default in JDK 28 EA" keep what a reader needs to compare the two. The sentence itself can go.
- The commit `fd49387e8b` stays in the body: the reader needs it, or its date, 2026-12-15, to tell whether a timing on record ran with the headers.

## The lines that cite them

No entry of FACTS or POSITIONS outside the chunk points to one of the seven, and no row and no skill does.

- `explorations/coordinator/PLAN.md:161`: the first "F-511's" (the baseline) stays. "(F-511)" after "single processes with no code change differed in median by 12 %, and by 17 % on a later boot, and the tail-recursive figure is measured after the other counter in the same JVM" carries two claims: the first goes to F-526, the second stays F-511's, if the departure above is followed.
- `PLAN.md:83` and `:141`: F-511 for the two programs, right as they are.
- `explorations/representation-design/01-table-and-codegen.md:458` quotes F-511 word for word, "Both are boxed on both paths", and then cites it for the scatter with figures that the entry gave up on 2026-12-14 ("differ by up to 9 %", "or a difference well beyond 10 to 15 %"): that citation goes to F-526, and its words are out of date. `:498`, "in several runs on one host and boot (F-511)": F-526. `:36`, `:431`, `:504`, `:515` and `:584`, and `02-loader-pass.md:26`, `:312` and `:378`: F-511, right as they are.
- `explorations/coordinator/pages/arrays-in-fortress.html:1542`, `:1557` and `:2095`: F-511, right as they are.
- `explorations/coordinator/review-queue.md:327` and `:334`: F-520, right as they are.
- F-526, F-528 and F-529: no line outside the chunk but in finished reports and in records of the process. F-527: one finished report.

## Open questions

None of them stops the rewrite.

1. When does the tail-recursive counter's own code reach C2, and when does the stored form's? No section says, and the logs are not in the tree. A run of each form with its compilations logged to a file would settle it. Until then F-527's claim holds for the `while` counter.
2. Why do whole processes differ? The runs on record cannot say (finding 2).
3. How much do compact object headers move the two arithmetic counters and microGPT's step? Not measured. PLAN places it with the benchmark suite's design.
