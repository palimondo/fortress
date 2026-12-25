<!-- The plan of the chunk "step" (11 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that came in from probes and reviews since 2026-12-04 and that no record landing has rewritten. By the coordinator's clone, 2026-12-25, at `08c51ab680`; review-queue item 724. -->

# The plan of the chunk "step": microGPT's compiled step and the bounds check

**Why this run.** The curator wants these entries put through the same process as the batches' entries, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names, and the entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**The map does not know these entries.** The sorting map of 2026-12-02, its `map.json`, its section 8, `evidence/remains.md` and the checks of 2026-11-24 were made before them, so nothing there names one. This plan stands in their place: the dispositions, the owners and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

**Facts of the JVM or the JDK alone.** Whether they belong in FACTS is a question of the curator's that he has not answered (review-queue item 724). Until then none is removed for that reason: the test of `resort.md` decides, as for every other entry.

## Receivers and givers outside the chunk

None. The five chunks of this run, `step`, `bench`, `jvm`, `checker` and `runtime`, run side by side, and no claim crosses from one into another by this plan. Pointers between them stay as they stand at the base.

## The entries

- F-495: rewritten in place. Subject: `RR64`'s power at a `ZZ32` exponent: last bits by library.
- F-499: rewritten in place. Subject: the operands of microGPT's compiled matrix products.
- F-508: rewritten in place. Subject: microGPT: the steady compiled step.
- F-509: removed, if the test finds no decision. Subject: the compiled ladder on one day in December.
- F-518: removed, if the test finds no decision. Subject: walk's gain at climb batch 41.
- F-512: merged into F-513. Subject: the bounds check `offset` in compiled code: where it runs and what it costs.
- F-513: rewritten in place; takes F-512. Subject: the bounds check `offset` in compiled code: where it runs and what it costs.
- F-514: rewritten in place. Subject: the bounds check: a cheaper form in the library.
- F-515: rewritten in place. Subject: the compiled Boolean's object.
- F-516: rewritten in place. Subject: what the arrays' static sizes prove of the bounds check.
- F-517: rewritten in place. Subject: the JVM's own range checks in a compiled matrix product.

### F-495
- The plan's line: F-495 · rewritten in place: "`RR64`'s power at a `ZZ32` exponent: last bits by library".
- Fates: Every claim stays; one of C2's two example values is enough.
- Its claims, word for word (C1 is the opening):

~~~
C1. Compiled, `RR64`'s `^` at a `ZZ32` exponent answers different last bits against the compiler's prelude and against the one library.
C2. The prelude's body squares repeatedly (`Library/CompilerLibrary.fss`), and the one library's bare binding calls `Math.pow` (`nativeHelpers/simpleDoubleArith.doublePowInt`; F-323, P-162): `0.85^5` is `0.4437053124999999` against the prelude and `0.44370531249999995` against the one library, and `0.99^3` is `0.9702989999999999` against `0.970299`. microGPT's Adam step takes such powers of its betas, so the model's values compiled against the two libraries need not agree to the last bit (inferred).
C3. Limits: two values run compiled; a Java transcription of the prelude's body differs from `Math.pow` at 1,990 of 2,000 powers of the two betas at exponents 1 to 1,000.
C4. Evidence: observed once, `compile-ladder/plan-41/probes/prelude-harvest/PowProbe.fss` by `run-powprobe.sh`, on `eaf3b4ebc5`.
C5. Detail: `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.1 `RR64`'s power at a `ZZ32` exponent, on both libraries (H2)".
~~~

### F-499
- The plan's line: F-499 · rewritten in place: "the operands of microGPT's compiled matrix products".
- Fates: C1, C2, C6 stay. The counts of C3 and C4 stay only as far as C6 needs them: that the weights are views of the programs' own, and the share of reads that the library's two layouts reach. C5, C7, C8: evidence and limits, in a few words. F-500 and F-512 point here.
- Its claims, word for word (C1 is the opening):

~~~
C1. In microGPT's compiled programs C4 and C5, no library matrix product has two `__DefaultMatrix` operands: each has a `TransposedMatrix` or a matrix view of the program's own vocabulary, and the weights are such views.
C2. C4's views are `PView` (its weights, over the flat parameter array), `UnheadsView`, `PlaneView` and `Diag` (`explorations/run-c4/src/FlatArrays.fss:36-105`); C5's are `Window` (its weights, over θ), `Diag` and `Select`, under its trait `ReadOnly` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:28-47`); the transposes are the programs' `^T`.
C3. A step makes 47 products in C4 and 23 in C5; of them 5 and 7 are a `__DefaultMatrix` by the transpose of one, and no other pair of library matrices occurs.
C4. Inside the library product's closures a step reads 496,752 elements in C4: 50 % of a `__DefaultMatrix`, 11 % of a `TransposedMatrix` of one, 39 % through a view; and 438,384 in C5: 59, 13 and 28 %.
C5. Every write is to a `__DefaultMatrix`.
C6. So code chosen by two `__DefaultMatrix` operands reaches no product, code that reads the library's two layouts reaches 61 and 72 % of the product's reads, and no library text can name the views: a product of the weights needs the views to expose a store, or to be library matrices.
C7. Limits: counted on the compiled path, C4 and C5 unhacked, past their walls by scratch patches.
C8. Evidence: observed in runs: a print in each arm of a scratch dispatch, one step of each program; the log of a scratch product over the quick checks (46 of 46 products in C5, 94 of 94 in C4); counters on a scratch pass's paths over 20 steps.
C9. Detail: `perf-probes/unboxing-slice2/REPORT.md`, "2. Where the plan met the code differently, and the step taken", item 1; `perf-probes/unboxing-slice3/REPORT.md`, "3. Where the plan met the code differently", item 1; `perf-probes/unboxing-sliceH/REPORT.md`, "6. The boxes left, by site, and the reach of the reads".
~~~

### F-508
- The plan's line: F-508 · rewritten in place: "microGPT: the steady compiled step".
- Fates: C1 to C4 stay, as the measurement of the commit that they name (P-30, PLAN's "Speed." table and `tools/revival-page/README.md` cite the entry). C5 is history: cut. C6 and C7: that other boots' figures are never differenced stays; medians, load, boot time, processor and the run's path are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the landed tree `b8fccfd90d`, compiled against the one library, microGPT's steady training step is about 10 ms at one thread.
C2. The steady step is the step with Adam, the fastest of steps 100 to 300 of a 300-step run, taken as the median of five rounds.
C3. C4 took 10.81 ms at one thread and 11.79 ms at four; C5 took 10.05 ms and 10.85 ms, so four threads ran slower than one for both programs.
C4. At one thread that is about 96 and 89 times F-355's pure-Java step with Adam, 0.113 ms.
C5. The one-thread figures lie below the scratch floor F1's 12.7 to 14.4 ms (C4) and 12.9 to 14.1 ms (C5) (F-488), and near F1 with the product run as one leaf, 10.61 and 10.05 ms (`reviews/batch-41-review.md`, section 6).
C6. Limits: one session of five rounds; the median step, not the fastest, is 12.60, 13.71, 11.07 and 13.21 ms; `FORTRESS_LOOP_CHUNK` unset, so the grain is 16; F1, F-488 and F-355 were timed on other boots, so their figures are set beside these, never differenced.
C7. Evidence: measured, `explorations/perf-probes/naive-costs/run.sh /home/user/fortress-base41 steps` and its `table.py … 100 min`, on the base build at `b8fccfd90d`, 4 CPUs, Intel Xeon @ 2.30 GHz, family 6, model 173, booted 2026-12-13 00:45:50, load 0.06 at start with no other JVM, OpenJDK 25.0.5.1.
C8. Detail: `compile-ladder/plan-42/probes/base-measures/REPORT.md`, section 3.
~~~

### F-509
- The plan's line: F-509 · removed, if the test finds no decision: "the compiled ladder on one day in December".
- Fates: The count of one tree of 12 December. Nothing cites the entry. Test C4 and C5 for a decision before it goes whole.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the landed tree `b8fccfd90d`, 46 of the compiled ladder's 53 microGPT-shaped programs compile against the one library as written, run, and print what walk prints.
C2. The compiled ladder is the set of 53 small programs, each a slice of microGPT's model lines over its vocabulary's operations, in `compile-ladder/plan-38/probes/ladder/`.
C3. With the 22 sized `b` spellings beside them, 68 of 75 run; 52 of the 53 run as written or respelt, `V32Flat` having no `b` spelling.
C4. The 7 others, `V12Diag`, `V23Batched`, `V25Rows`, `V26Rows2`, `V27Rows3`, `V28Rows3x2` and `V32Flat`, stop at the compiled checker on the ladder's own copies of the vocabulary's operations, not on C4's `FlatArrays` (F-58, microGPT's three programs, has no error site).
C5. A move of the count is a wall fixed or a new wall met.
C6. Evidence: observed in one run of `compile-ladder/plan-38/probes/ladder.sh` in a worktree seeded at `b8fccfd90d`.
C7. Detail: `compile-ladder/plan-42/probes/base-measures/REPORT.md`, section 4.
~~~

### F-518
- The plan's line: F-518 · removed, if the test finds no decision: "walk's gain at climb batch 41".
- Fates: One pair a program on one day, about a batch that has landed; nothing cites it. P-30 and PLAN's "Runs." own the check of microGPT under walk.
- Its claims, word for word (C1 is the opening):

~~~
C1. Under walk at one thread, climb batch 41's landed code ran microGPT's three quick checks in 0.84 to 0.87 of its base's wall time and in 0.51 to 0.65 of its second step, each program timed as a pair on one host.
C2. Wall time and second step, landed over base: C4 0.87 and 0.55, the APL program 0.87 and 0.51, C5 0.84 and 0.65; the landed three took 101 s, the base three 117 s.
C3. The landed tree is `945c1cfb93` (code of `de505ec51f`), the base the base build at `734c73269f` (code of `76ef521a45`); the batch's one change on walk's product path is rung G's leaf.
C4. A ratio scaled by the clock between two hosts gave 0.78 to 0.82 and 0.41 to 0.49, more gain than the pairs show.
C5. Limits: one pair a program, the base always first, so neither the order's effect nor the spread is measured; another agent's `git log` used about 0.85 of a core beside the whole trial; the quick checks only.
C6. Evidence: measured, `MG_BASE=<base build> explorations/coordinator/tools/mg-run.sh`, every run 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-12 02:08:46, JDK 25.0.5.1, load 0.94 at the start.
C7. Detail: `coordinator/process-engineering/mg-same-host-2026-12-12.md`, "4. The trial: climb batch 41's first per-program comparison".
~~~

### F-512
- The plan's line: F-512 · merged into F-513: "the bounds check `offset` in compiled code: where it runs and what it costs".
- Fates: C1 and C2 move to F-513. C3 moves as the share that the check's place needs, not as counts to the unit. C4, C6, C7: cut or a few words of evidence. F-499 and F-500 stay cited.
- Its claims, word for word (C1 is the opening):

~~~
C1. In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.
C2. `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2640`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2628`), makes two.
C3. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`.
C4. Under slice 3's Java product (F-500) C5 makes 104,169.
C5. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled.
C6. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`).
C7. Evidence: measured, two runs of different step counts differenced.
C8. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".
~~~

### F-513
- The plan's line: F-513 · rewritten in place; takes F-512: "the bounds check `offset` in compiled code: where it runs and what it costs".
- Fates: C1 to C5 and C7 stay as the mechanism, in as few numbers as the claim needs. C6, C8, C9: the size of the effect once, with its spread; the rest is the report's. C10, C11: machine, boots and flags are the report's; what the runs do not cover stays. Pointed to by F-514, F-515, F-516, PLAN and `representation-design/00-rungs.md`, `02-loader-pass.md`.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by the size and the depth that it brings into the compile, not by its own instructions.
C2. Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes that answers a `Boolean` box, and `ZZ32`'s `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:976-980`), so one chain is five Boolean-valued calls, each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`).
C3. Under one inlined rank-2 `offset`, C2 inlines 358 calls with the test and 76 without.
C4. At `ArrayAlgebra.fss:61`, C5's block product, whose closure makes 43 % of the step's calls of `offset`, the two checks push the compile past C2's node cutoff, so the store's `get`, the arithmetic, the transaction test and the index tuple stay calls, and the closure is too large to inline into its loop.
C5. At every rank-2 site the two `<=` Booleans are made 20 frames down, past the inlining depth (F-302), and escape.
C6. So C5 on slice 3's Java product allocates 19.4 MB a step with the test and 14.7 MB without.
C7. Removing the test's lines (O) is not an upper bound on the check's cost: without them line 61's closure is inlined into its loop, whose compile then meets the cutoff in turn, and plain `<` tests (F-514) took 0.29 to 0.31 ms more off C5's step than O on that floor, 6 of 7 rounds.
C8. O took 0.98 ms (17 %) off C5's step on the Java product in one boot and 0.58 ms (10 %) in another, every round in each, and 1.27 ms (18 %) on slice H's leaf; C4's step moved within the spread.
C9. A figure per call, such as about 15 ns, divides the step's difference by the calls; the cost is not spread over them.
C10. Limits: the inlining evidence is C5's alone, one run a variant, on the Java product and on slice H's leaf with plain access and `int` counters, JDK 25.0.5; the cutoff (`NodeCountInliningCutoff`, not settable in this product JDK) and its value are HotSpot's source's; the time of the cutoff and of the escaped Booleans is not separated (inferred).
C11. Evidence: measured on the scratch floor F1 (F-497): `-XX:+LogCompilation` read by `lcsum.py` and `lctree.py`, JFR's allocation samples by `jfralloc.py`, paired timings in 7 rounds at one thread, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, boots 2026-12-12 02:08:46 (the sized-bounds probe) and 14:25:05 (the offset-cost probe), so the two boots' timings are not set beside each other.
C12. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind" and "4. The numbers"; `perf-probes/sized-bounds/REPORT.md`, "The numbers".
~~~

### F-514
- The plan's line: F-514 · rewritten in place: "the bounds check: a cheaper form in the library".
- Fates: C1, C2, C5, C6 stay. C3, C4, C8, C9: the effect once. C7, a rule of the code generator for `ZZ32` comparisons, is a second way to the same end: it stays here if the opening leads to it, else it gets an entry. Not in the tree: say so.
- Its claims, word for word (C1 is the opening):

~~~
C1. The library's three `offset`s written with plain `<` tests keep the library's error at every subscript and take as much off C5's compiled step as removing the test.
C2. The plain form tests each index by `if a < b0 then oops(...) end` and `if c < s0 then () else oops(...) end`, with no chained comparison, `<=`, `NOT`, `AND` or literal (`perf-probes/offset-cost/offset-plain.patch`, 22 lines of `Library/FortressLibrary.fss`); the error's text, the order of the dimensions and the `IntegerOverflow` of an overflowing subtraction stay.
C3. It took 0.88 ms (15.6 %) off C5's step on slice 3's Java product and 1.45 ms (20.3 %) on slice H's leaf, against 0.58 and 1.27 ms for the test removed, every round each; C4's step moved within the spread.
C4. C2 then inlines line 61's whole closure, and no Boolean escapes by depth (F-513, why the check costs).
C5. Its rank-2 `offset` has more bytes than today's, 216 against 198: what makes it cheap is fewer and shallower Boolean-valued calls, not fewer bytes or no tuple.
C6. It is library code, and no path of the compiler names it.
C7. A rule of the code generator that compiles `<`, `<=`, `>`, `>=` and `=` of two `ZZ32` values as the JVM's int comparisons, its Boolean made from the result (`codegen-cmp.patch`, compiled into the library only), keeps only about 55 to 62 % of the test's removal on the leaf, where the check still costs 0.48 to 0.58 ms, every round, since `AND`, `NOT` and the Booleans stay; as built it encodes that `ZZ32`'s `<=`, `>` and `>=` are written over `<`.
C8. Limits: 7 rounds at one thread, scratch patches on the scratch floor F1 (F-497); walk's time under the plain form not measured.
C9. Evidence: measured as F-513's timings; under every variant the quick checks' lines, compiled at one and four threads, are the floor's byte for byte; `perf-probes/offset-cost/OffsetErrorCheck.fss`, 26 out-of-range and in-range cases, passes under the plain form on both paths and stops with the JVM's `ArrayIndexOutOfBoundsException` with the test removed.
C10. Detail: `perf-probes/offset-cost/REPORT.md`, "3. The variants", "4. The numbers" and "5. The values and the error".
~~~

### F-515
- The plan's line: F-515 · rewritten in place: "the compiled Boolean's object".
- Fates: C1, C2, C3, C5 stay: a rule of the run time for every program. The timings once. Not in the tree: check, and say so.
- Its claims, word for word (C1 is the opening):

~~~
C1. Two canonical Booleans in the compiled runtime, `FBoolean.make` answering one of two objects made once, take 0.7 to 1.2 ms off C5's compiled step.
C2. Today `FBoolean.make` makes each Boolean through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`).
C3. The canonical form (`perf-probes/offset-cost/boolean-canon.patch`), a rule of the runtime for every Boolean of every program, took 0.73 ms (13.1 %) off C5's step on slice 3's Java product and 1.08 ms (15.1 %) on slice H's leaf, every round each, and with the bounds check's plain tests (F-514) 1.27 ms (22.6 %) on the Java product, every round; with it, what the bounds check still costs falls within the spread.
C4. C4's step moved within the spread.
C5. By reading, no program can tell the two forms apart, since `SEQV` compares a boolean by value (P-168).
C6. Limits: the compiled path only; the class put first on the class path of a scratch shadow; 7 rounds at one thread on the scratch floor F1 (F-497).
C7. Evidence: measured as F-513's timings, the quick checks' lines unchanged.
C8. Detail: `perf-probes/offset-cost/REPORT.md`, "1. The answer", item 4, and "4. The numbers".
~~~

### F-516
- The plan's line: F-516 · rewritten in place: "what the arrays' static sizes prove of the bounds check".
- Fates: C1 to C3, C6 to C9 stay. C4 and C5: the effect once. C10, C11: what was not built stays; the machine and the boot are the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. The arrays' static sizes prove 55 % of C5's and 77 % of C4's compiled calls of `offset` in range, by two rules that the tree does not build.
C2. The first: an index bound by a range written with the array's size, as `for j <- 0#c` over a `Matrix[\T,r,c\]`, 7.0 % of C5's calls and none of C4's.
C3. The second: an index that is the parameter of a function given to a tabulator of the array's size, which rests on a promise, that the tabulator applies its function only inside its range, that nothing in the tree states.
C4. Reading those sites by `get`, by hand in scratch copies of the vocabularies (9 and 11 lines), took 1.12 ms (19.4 %) off C5's step on slice 3's Java product (F-500), every round by the fastest step and mixed by the median step, and nothing measurable off C4's; on the floor F1 both moved within the spread.
C5. The gain is in the rank-2 `offset`, whose cost F-513 explains.
C6. By reading, a `for` loop reaches the compiled checker as `exp.loop(fn x => body)` (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:378`), and a subscript as the call of `opr[]` that `AssignmentAndSubscriptDesugarer` writes before the checker (`compiler/PreTypeCheckDesugarer.java:120-124`; F-452), so the code generator and the class loader see neither the range nor the subscript.
C7. A proof by the first rule is a fact that the checker would hold about a function literal's parameter.
C8. A rule that trusts `(lo#n).loop` names the library's `#` and `loop`, which P-190's words reach (way 8a of `reviews/array-design-decisions-2026-12-12.md`, fork 8), and a table of the library's tabulators in the checker is the one that P-190 declines (8c).
C9. The form that names no library function is an index type that carries its range, with the unchecked subscript chosen by overloading (8i), neither built nor measured.
C10. Limits: the sites classified by reading; the proof not built.
C11. Evidence: measured, the sized-bounds probe's rounds 1 to 7 on the scratch floor F1 (F-497), 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-12 02:08:46, JDK 25.0.5, at `nice -n 19`, loads 0.7 to 4.2; the quick checks' lines the floor's; the desugaring read in the code.
C12. Detail: `perf-probes/sized-bounds/REPORT.md`, "What the sizes prove, and how a compiler would prove it" and "The numbers"; the ways, `reviews/array-design-decisions-2026-12-12.md`, fork 8.
~~~

### F-517
- The plan's line: F-517 · rewritten in place: "the JVM's own range checks in a compiled matrix product".
- Fates: C1, C3 to C5, C8, C9 stay. C7 and C11 say that two of the builds name library functions, which P-190 rules out as a design: that stays, in a few words. C6, C10, C12, C13: one size of the effect; the rest is the report's.
- Its claims, word for word (C1 is the opening):

~~~
C1. C2 removes the JVM's range checks from a compiled matrix product's inner loop only where the loop's strides are constants; a `double[]` store of exactly the operand's size changes none.
C2. In slice 3's Java product (F-500) as built, both reads keep a check at every multiply-add.
C3. With a kernel for each layout and the sizes passed as values, the read whose stride is a size keeps its check.
C4. With the kernels copied into each instance of `mul` and its sizes written in as constants, no check is left in the inner loop, which C2 unrolls four times, the checks hoisted by loop predication, or cleared by range-check elimination with predication off.
C5. A test of the exact lengths at entry changes none of them.
C6. The kernels' own time then halves, 0.77 to 0.43 ns a multiply-add in C4 and 0.93 to 0.42 ns in C5, every round, the removal's own part about 0.1 ns of it; on the step that is 0.07 to 0.09 ms of 4.5 to 5.8 ms, below what the step's timing resolves.
C7. The copied kernels are keyed to one named library function, the probe's class-loader hook copying Java kernels into each instance of `Matrix`'s `mul` (`perf-probes/sized-bounds/sized-kernels.patch`) on top of the Java product, itself keyed to `mul`; P-190 rules that shape out, so they measure and are no way to build.
C8. Their general form is the class loader's own write of each size into every instance as a constant (F-129) with C2's rules on code that the language compiles (way 8h of `reviews/array-design-decisions-2026-12-12.md`, fork 8).
C9. On the Fortress leaf of slice H's pass, C2 removes no check until the leaf's counters are `int` slots and the store's access is plain: then the inner loops of the instances whose two operands have one layout lose their checks, 3 of 13 in C5 and 5 of 15 in C4, at 18 to 21 instructions a multiply-add against 115 to 303 as slice H built it.
C10. There the removal moves the step by less than the spread, while plain access takes 1.2 to 1.9 ms off and the `int` counters 0.5 to 0.7 ms, every round; that leaf is still 1.6 to 2.7 ms slower than the Java product with copied kernels at one thread.
C11. Its strides came from slice H's rule r, which names two library classes (F-500, the general forms).
C12. Limits: JDK 25.0.5, C2 with tiered compilation off for the print, one run a variant; `RR64` only; three rounds for the leaf; plain access drops the store's volatile access and its transaction test (F-498).
C13. Evidence: HotSpot's machine code, `-XX:CompileCommand=print` read by `disasm.py`; a timer in the product's dispatcher, and paired timings, on the machine of F-516.
C14. Detail: `perf-probes/sized-bounds/REPORT.md`, "4. Layer 2: the JVM's check, on N" and "5. The Fortress leaf (slice H's pass): HotSpot's verdict".
~~~

