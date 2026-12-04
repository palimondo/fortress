# Cold read: runtime chunk

File read: `explorations/coordinator/overnight-2026-12-04/runs/chunks/runtime/clean.txt`, 28 entries, all facts.
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and term look-ups in the skill's `references/` (`compiler.md`, `records.md`, `gate.md`, `interpreter.md`, `library.md`, `build-and-caches.md`, `tests-running.md`). Nothing else read.

---

## F-9

- **Established:** By default `fortress typecheck` checks a program against the compiler's prelude. Only with `FORTRESS_LIBRARY=one` does it check against the one library, which walk runs. So by default a typecheck result tells you nothing reliable about a walk program. R-69 is the ledger row for this gap and holds a walk program that the default check refuses. Separately, walk cannot run the checker itself today, for three reasons: walk runs with type checking (and the Scala checker) switched off, the old Java checker has been removed, and walk's evaluator has no case for the `CoercionInvocation` nodes that the checker inserts.
- **Conditions:** The default holds when the variable is unset. With the selection, the check uses the one library (the command calls `useCompilerLibraries()`, which follows the selection, F-381). The walk limits hold "as it stands", that is, until P-12 is built.
- **Consequence:** To type-check a walk program, run `FORTRESS_LIBRARY=one fortress typecheck`. Do not use the default check as evidence about walk programs. P-12 (walk runs the checker on its own programs after the switch-over) is not built yet. It needs the checker turned on in walk and a walk case for `CoercionInvocation`.
- **Evidence:** Reading `Shell.java`; R-69's program; `compiler/StaticChecker.java:228-229`; reading, for the `CoercionInvocation` point (R-833). The entry names no test.
- **Could not resolve:**
  - "Under the selection, `f(i: Index)` passes the check." Unclear wording. Which program is this: R-69's, or a separate example? And was it run, or concluded from reading? The next sentence is "Read in `Shell.java`", which suggests it was concluded from reading, but "passes" sounds like an observed run. If it was run, the entry gives no command.
  - "by reading (R-833)". Unclear scope: does "by reading" cover only the `CoercionInvocation` clause, or all three reasons?
  - The title calls "the compiler's prelude, `Library/CompilerLibrary.fsi`" a single file, but the skill says the prelude is three files (`CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`). Minor wording point.

## F-11

- **Established:** The code generator boxes every number, so a compiled `RR64` loop contains no primitive `dadd`/`dmul`. Java models of microGPT's three kernels put boxed elements at 6.3× (dot product), 6.5× (matrix product) and 2.6× (row lift) the cost of `double[]`. In a hot compiled loop, C2's escape analysis removes temporary boxes, including a helper's result passed to another helper, provided inlining reaches each box's constructor chain (F-302). One box per iteration survives for each assignment to a mutable variable: 16 bytes for a `ZZ32`, 24 for an `RR64`. Against the prelude, none of the kernels compiles, because it has no arrays (R-305). Against the one library, only the dot product compiles and runs, in a hand-written loop (`OneLibraryDot.test`). Its time is in F-358.
- **Conditions:** The kernel ratios come from Java models, not compiled Fortress. The box-removal observations were made once: under the older prelude, whose number types were traits; on one small probe (`HelperCalls.fss`); with no timing; on a machine at load 20 to 25. They have not been repeated since the number types became value objects. No test checks them.
- **Consequence:** Unboxed `double`/`double[]` is the lever against the representational cost. A mutable accumulator still allocates every iteration. The escape-analysis claims may not hold for the current value-object classes and must be observed again before anyone relies on them.
- **Evidence:** Java models (`perf-probes/kernels/REPORT.md` §2, §4); `javap`, C2's inlining log and JFR's byte counts on the probe (`perf-probes/helper-calls/REPORT.md` §2–5); `OneLibraryDot.test` for the compile.
- **Could not resolve:**
  - "row lift": the third kernel is named but not described. Unclear wording, or a model-program term I lack. The skill does not define it.
  - "The library's form and the prelude's allocate the same." Unclear wording: the form of what? It could mean the one library's number classes against the prelude's, or the library's version of the kernel code against the prelude's.
  - "the main representational cost" (title). "Main" rests on the Java models. F-358 says boxing explains 6 to 7 of a ~100× gap, with the rest unmeasured. The entry does not say what "representational" includes or excludes (closures? transaction checks?), so how "main" relates to F-358 is left to the reader.

## F-12

- **Established:** The scalar loop `bench1t` (20 million `seq` iterations of `acc := acc 0.9999999 + 0.0000001` on a `var acc: RR64`) took 0.74 s compiled: the median of three loop-only runs, at one thread, in one session. Reading its bytecode shows three costs. The `seq` loop becomes the prelude's `countedseqloop`, an in-order recursive split over boxed indices with a closure call per element. Every value is boxed. The accumulator sits in a volatile cell and pays a transaction check on each read and write. The report counts four allocations per iteration, an interface call to the native wrapper, and casts. No share of the 0.74 s is attributed to any cost.
- **Conditions:** One session. Times from different sessions on this machine are not comparable. It ran against the compiler's prelude (`countedseqloop` is the prelude's).
- **Consequence:** Compare 0.74 s only with times taken in the same session. Do not claim any share of it for boxing, the generator or the cell. The entry gives no same-session companion time, so on its own the figure cannot be compared with anything.
- **Evidence:** Median of three runs (`compile-ladder/rung0/REPORT.md`, "The four timings"); bytecode reading (`perf-probes/boxing/REPORT.md` §4, §5). No test.
- **Could not resolve:**
  - "the part that unboxed doubles and `double[]` would attack": the loop is scalar and holds no array, so how `double[]` bears on it is unclear. Unclear wording.
  - "Within the boxing and the cell, the report counts four allocations …". Two readings: these costs fall inside the boxing and cell costs, or they come in addition. And do the four allocations include the generator's boxed indices? Unclear wording.
  - "the native wrapper": not defined in the skill. It may be the wrapper generator's class around a helper (`compiler.md`, "Natives"). Implementation term, inferable but not confirmed.
  - The entry gives neither the code state (commit; number types as traits or as value objects) nor the machine. Missing condition.

## F-19

- **Established:** By the specification, the iterations of a `for` loop, the elements of a tuple, and the arguments and operands of calls and operators may run in parallel, and a program must assume that they do. A `for` loop is sequential only if every generator is `seq(…)` or `sequential(…)`. An implementation may also run them one after another, so a program cannot count on parallelism either. No program under `explorations/` (model programs and probes) uses `spawn` or `also do`. The tests under `ProjectFortress/` use both.
- **Conditions:** This is the specification's rule. Each path's actual forking is in F-350.
- **Consequence:** Write no program that depends on the order, or on the concurrency, of these constructs. Use `seq` for an ordered loop. In the exploration programs, parallelism comes only from loops, tuples and arguments.
- **Evidence:** Specification sections `for.tex`, `tuple-expr.tex`, `operator-app.tex` and `parallelism.tex`; a grep for `spawn` and `also do`.
- **Could not resolve:** none.

## F-350

- **Established:** Each path has its own forking rule.
  - Walk: tuple elements, operands and call arguments become tasks only where `TupleTask.worthSpawning` says it is worth it. Every block of `do … also do … end` becomes a task, with no such check.
  - Compiled: all these groups fork through `CodeGen.genParallelExprs`. It joins every forked arm before an exception leaves; the exception that leaves is the first thrower in arm order; arms not yet forked never run; a `VirtualMachineError` leaves without the joins. Call arguments (plain and dotted) fork only where `ParallelismAnalyzer` marked them. The analyzer marks no call written in the prelude's files, so the prelude's reductions are sequential (R-982). It also judges a call by where its function is declared, so it skips a function declared later in the file (R-987).
  - A `for` over a range without `seq` is split into `do/also do` blocks. In the one library (which walk runs), a parallel `ZZ32` range is split only when it holds more than 16 elements (`grainSize`), and a strided range is split to single elements. Compiled, the first block runs in place and the others fork only where `forkIfProfitable` says so. The prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK` elements, 1 by default.
  - Compiled against the one library, a reduction over more than 16 elements forks its halves, and no arm is left running when an exception leaves. `FORTRESS_THREADS` sizes the pool. microGPT's vectors are 16, 16, 4 and 4 wide, so a reduction over one of them forks nothing on either path.
- **Conditions:** The microGPT conclusion is by reading, not by a run. Walk's forking was read in the code, not run.
- **Consequence:** Do not expect parallel speed-up from microGPT's vector reductions. Do not rely on argument evaluation order. On the compiled path, the exception that leaves a parallel group is deterministic in arm order.
- **Evidence:** Code reading (`Evaluator.forDo`, `TupleTask`, `CodeGen`, `BaseTask`, `RangeInternals.fss`); tests `AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled` and `ParRangeGrainWalk`; the reports cited.
- **Could not resolve:**
  - "a reduction over more than 16 elements forks its halves" seems to contradict the earlier "each other block forks only where `BaseTask.forkIfProfitable` judges it worth it". Does it always fork, or only when `forkIfProfitable` agrees? Unclear wording.
  - "it counts a call by where its function is declared, not by its work": the analyzer's rule is only half stated. `compiler.md` adds that arguments fork where two or more of them are calls of functions the program declares. From the entry alone, a reader cannot tell which calls get marked. Unclear wording.
  - "A `for` loop over a range without `seq` runs by splitting the range into `do … also do … end` blocks": on both paths, or as the one library's code only? The following sentences split by library and path. Unclear wording.
  - "a reduction over one of them forks nothing on either path": the scope is vector reductions only. F-356 says the one library's matrix product splits down to single elements, and microGPT's products are 16×16 to 64×16, so microGPT does fork in its matrix products. The entry does not say so, and a reader can take "forks nothing" for the whole model. Unclear scope.

## F-302

- **Established:** C2 inlines only down to a depth limit. A temporary box whose constructor chain lies beyond the limit is not removed by escape analysis. At JDK 25's default `MaxInlineLevel=15`, a frame at depth d inlines when d ≤ 16. With the limit lowered to 8, a loop of two nested helper calls rose from 33 to 96 bytes per iteration. When number types were traits, `+` reached `Object.<init>` at depth 12 (10 for "a top-level binding"), so an operator called from more than 4 further inlined frames kept its boxes. Those chains ran through springboards, which chain along each trait's first `extends` entry (`CodeGen.forTraitDecl`). Now the prelude's box is the class of a value object over the payload class `FZZ32`, which extends `FValue` and no springboard, so the constructor chain no longer follows the type's `extends` entries. Its depth is not measured.
- **Conditions:** Observed once, on the same probe and under the same machine conditions as F-11. The trait-era figures do not describe today's value-object form.
- **Consequence:** Keep constructor chains shallow so that escape analysis removes temporaries. Whether today's form stays within the limit is unknown and needs measuring.
- **Evidence:** `perf-probes/helper-calls/REPORT.md` §3, §4; `compiler/runtimeValues/FZZ32.java`; F-388.
- **Could not resolve:**
  - "springboard": not in the skill. An implementation concept I lack. From context, it is a generated class that a trait's implementing classes extend, chained along each trait's first `extends` entry. That is inference, not something the entry states.
  - "a frame at depth d inlines when d is at most 16" at `MaxInlineLevel=15`: one off from the flag's value, and the entry gives no depth-counting convention (is the root at depth 0 or 1?). Unclear wording.
  - "a top-level binding at 10": a top-level native (`builtinPrimitive`) binding, or a top-level variable? Unclear wording.
  - "The prelude's box is now the class of its value object, over the payload class `FZZ32`": the singular names only `ZZ32`. Does this hold for all seven number types over their own payload classes (`FRR64`, …)? Unclear wording.

## F-351

- **Established:** A compiled `atomic` block or `atomic e` runs in a transaction.
  - `atomic e` is compiled as the block that holds `e` and has that block's limits (R-322).
  - The transaction tracks mutable variables and array elements; an element of `FortressArrayStore` is keyed by array and index.
  - It records no read of its own write. It records a read of an ancestor's write with that write, a read of a committed value with that value, and a read of an empty element with a mark.
  - Validation covers the transaction and every ancestor. It runs at a read after the global lock has moved, and at a commit that did not get the lock at its snapshot.
  - An abort names the transaction whose read failed; `abort()` names none.
  - The block's handler (`BaseTask.leaveTransaction`) catches everything. It ends the transaction and then:
    - restarts the block for an abort that names this transaction, or names none, or for any abort at the outermost block;
    - on a `LabelExit`, commits and rethrows the exit, or takes the abort path if that commit fails;
    - rethrows anything else, a nested transaction first handing its reads to its parent.
  - A nested commit hands both reads and writes to its parent, even when it wrote nothing.
  - Exception-table order puts nested handlers first.
  - A nested block sees a plain write by another thread that runs its outer block (R-984).
- **Conditions:** Compiled path only. Read in the code, and gated by the listed tests.
- **Consequence:** A worker can rely on nested-transaction semantics, restart and exit-commit as described, and the listed tests guard them. R-984 marks an isolation gap.
- **Evidence:** `Transaction.java`, `BaseTask.java`, `CodeGen.forAtomicBlock`/`forAtomicBlockHelper`/`forTry`; nine compiled tests and `ArrayStoreJUTest`; two rung reports.
- **Could not resolve:**
  - "once the global lock has moved" and "a commit that did not get the lock at its snapshot": these imply a global versioned lock (a sequence clock) whose value a transaction records as its snapshot. The skill does not define it. An implementation concept, partly inferable; unclear wording.
  - "A nested block sees a plain write by another thread that runs its outer block (R-984)". Two readings: (a) a thread forked inside the same outer atomic block writes without `atomic`, and the nested block sees that write; or (b) a different thread running the same outer block's code concurrently. Nor does the entry say whether this is a defect (the row suggests so) or intended.
  - "… and throws everything else on, after a nested transaction has handed its reads to its parent": which branch does the "after" clause attach to, the last branch only or all of them? It reads best as the last only. Unclear wording, minor.

## F-355

- **Established:** `java-baseline/` holds a pure-Java microGPT. It is the flat program translated line for line, using `double[]` and plain loops on one thread with only the JDK, and it passes the flat program's 7 quick and 40 full checks against the same references and tolerances. One step at batch 1 takes about 0.10 ms after warm-up without Adam, and 0.113 ms with it (fork medians 100.8 to 104.0 µs over 10 fresh JVMs). As cold processes it takes 72 ms for five steps and 77 ms for the quick check. The baseline is careful scalar Java, not the fastest possible: HotSpot vectorises none of its matrix products, and the Vector API in the products alone gives 75 µs. In one session, a step with Adam took 0.113 ms here, 0.20 ms in NumPy, 13 ms in dzaima/APL and 132 ms in pure Python (which computes 7.3 positions per step against 16). It keeps the Fortress source's arithmetic, except that sums of more than 16 terms are added in a different order.
- **Conditions:** Measured once on a shared 4-CPU machine with OpenJDK 25. No test checks the timings.
- **Consequence:** A compiled Fortress step is to be measured against about 0.1 ms. This is P-7's baseline.
- **Evidence:** `java-baseline/run.sh` and `run.sh bench`; `java-baseline/REPORT.md` §4, §5; `python-comparison.md` §1.
- **Could not resolve:**
  - "pure Python is about 1,200 times slower than this baseline": 132 / 0.113 ≈ 1,170 per step. But Python computes 7.3 positions per step against 16. Is the ratio per step, as raw division suggests, or normalised per position? Unclear wording.

## F-356

- **Established:** A Java model of microGPT's step, built in the fork/join shape that the library and compiled runtime give parallel work (with unboxed arrays), runs 19 to 80 times slower than plain loops at the library's grains. At those grains it takes 19 to 32× on one thread, 55× on two and 80× on four. With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8× slower. The library's range stops splitting at 16 elements, but its matrix `mul` splits to single elements. Threads gain only from about a 128×128 product with blocks of 64, or a dot product of about 260,000 elements with a grain of 1,024. microGPT's products are 16×16 to 64×16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of that cost. The model's times are a floor for compiled Fortress with this structure.
- **Conditions:** Measured once on a shared 4-CPU machine. Every configuration passes the checks.
- **Consequence:** Give the matrix product a grain. Parallel library code will not speed microGPT up at its sizes.
- **Evidence:** `java-baseline/run.sh steps`, `kernels` and `scale`; `java-baseline/REPORT.md` §6.
- **Could not resolve:**
  - "with its vocabulary on a `ForkJoinPool`": what is the baseline's "vocabulary"? Probably its set of array operations or kernels. Unclear wording.
  - This entry's "matrix product splits down to single elements" means microGPT does fork under the one library, which a reader of F-350's "forks nothing on either path" would not expect. Not a contradiction (F-350 speaks of vector reductions), but the two entries do not point to each other on this.

## F-357

- **Established:** `FlatData.parseFloat`, the flat program's own reader of its weight files, is not correctly rounded. It accumulates digits in a double and scales once. 699 of the 4,192 initial parameters differ from the nearest double, by up to 2 ulp.
- **Conditions:** Shown on a Java port of the parser that keeps its arithmetic. No Fortress was run.
- **Consequence:** A port of the model must port this parser to start from the same parameters, as the Java baseline does. No check depends on it, because the loader check reads its reference through the same parser.
- **Evidence:** `java-baseline/run.sh parse` output (quoted in the entry); `java-baseline/REPORT.md` §3.
- **Could not resolve:** none.

## F-358

- **Established:** In a scratch tree that had been switched onto the one library by hand, a compiled loop `s += a[i] b[i]` over two `Array1` of 1,000 `RR64` (5 million iterations in the program's own `seq` loop) took 1.4 s as a process and 39.8 s under walk. With a one-line program's time subtracted, that is about 0.8 s and 36 s: compiled about 45× faster than walk. Java over `double[]` takes 7.5 ms cold and 4.4 ms warm, so compiled Fortress is of the order of 100× slower than Java. Boxing explains 6 to 7 of that factor (F-11). The rest is unattributed: the store wrapper's read with its checks and `cast`, the range's closure per iteration, the transaction check and the accumulator's box.
- **Conditions:** One run each. The runs were in different sessions at different loads, with JIT warm-up included in the 0.8 s and the verifier off. Order of magnitude only. It ran no matrix, no library reduction and no parallel loop, so it says nothing about microGPT's kernels. The same loop runs on `main`, untimed.
- **Consequence:** Do not quote these figures beyond an order of magnitude, and do not extend them to microGPT.
- **Evidence:** `compile-ladder/plan-31/probes/switch-rehearsal.md` §5; `reviews/plan-review-2026-11-10.md` §7.3; `java-baseline/REPORT.md` §7.
- **Could not resolve:** none that blocks. "the store's wrapper" is inferable as the array's `FortressArrayStore` wrapper.

## F-418

- **Established:** Under walk, a spawned thread whose body throws defers its exception, as the specification says. `ready` answers `true`, `wait` returns, and `val` throws the exception (`SpawnTask.compute` keeps the exception and `result()` throws it). On the compiled path, `spawn` does not compile (R-82). The compiler's prelude declares no `Thread`.
- **Conditions:** Walk only.
- **Consequence:** A walk program can observe a spawned thread's failure through `val`. No compiled program can spawn yet.
- **Evidence:** `SpawnTask.java`; `parallelism.tex`; test `tests/SpawnAbruptCompletionWalk.fss`.
- **Could not resolve:**
  - "Under the one library, `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` until it does": this holds on the compiled path only. Walk runs the one library, and the walk behaviour above works there. The sentence does not say "compiled". It is resolvable through F-335, but unclear wording here.
  - "which ends at one thread and at four": "ends" presumably means terminates without hanging, or passes. Unclear wording, minor.

## F-34

- **Established:** Against the one library, the code generator refuses none of the declarations of the fourteen components that the distance stage checks. The measure script gave 0 refused, 754 emitted and no component failure on `f3439cf7ce` without its patch, as on `285efad802` with it. `OneLibraryComponents.test` (run first by the onelibrary track in every gate) compiles the fourteen to jars, so any refusal turns the gate red. The script skips dispatch methods, so it never reaches `String`'s two `concatAndBalanceIfNecessary` calls with `s1 asif String`. `String`'s real compile under the selection is clean, and both calls run the `(String, String)` body (F-325). The script runs no emitted class, so it cannot see load-time or verifier failures (as R-1137's), which still stand between the jars and a run.
- **Conditions:** `FORTRESS_LIBRARY=one`, with the distance stage's setting (F-53). Measured once on each commit.
- **Consequence:** A new refusal in those components is caught by the gate. Load and verifier failures are not caught by this measure.
- **Evidence:** `codegen-measure.sh` (command given; its patch no longer applies in full and the script goes on without it); `OneLibraryComponents.test`; reports cited.
- **Could not resolve:**
  - "the checker's failures caught per declaration, and the bound `Any`": what is "the bound `Any`" here? Type parameters bounded by `Any` rather than `Object`? Unclear wording.
  - "the measure's patch": what the patch changes is never said, only that it no longer applies in full. Unclear wording.
  - "A declaration counts at its first wall, and some hold a second": with 0 refused, the relevance is unclear. Perhaps it explains earlier non-zero counts. Unclear wording, minor.

## F-58

- **Established:** On `c0c35b4f9e`, the compiled checker against the one library found 42 distinct error sites in C4's own files: `FlatArrays` 31, `FlatData` 3, `MicroGptFlat` 8, `MicroGptFlatQuick` 0. Of `FlatArrays`' 31, 23 are the `Index`-bound error ("The static argument I does not satisfy the corresponding bound Index") in seven generic declarations (P-156). `MicroGptFlat`'s 8 are `DOT`, `view` and `gather` on arrays without sizes, and a scalar juxtaposed with such an array. The counts are floors: after the two `gather` sites in `step`, the checker reports nothing, although later `^T` uses would be refused. Some forms raise no error: numeral powers, `1.0 s` (a float numeral juxtaposed with a `ZZ32`, which checks as `RR64`'s product), `matShape`'s `if` of pairs, and `matOffset`'s sum. The APL program's four files had 54 sites on `832f7d0d91`, where its grammar's api crashed the checker.
- **Conditions:** Measured once each. Not recounted since. No test.
- **Consequence:** C4 does not type-check under the compiled checker. Per P-87, the model's text stays as written, so the checker and the library must change instead. The index bound is the largest single cause.
- **Evidence:** `model-closure/run.sh check`; `plan-32/probes/model-diffs.md` §2, §3, §5 (gives each site's line); `model-closure-check.md` §1; `switch-rehearsal.md`.
- **Could not resolve:**
  - "No run has counted them on a later commit" against "The model's four later diffs … add no site and remove none": if no later run counted, how is the effect of the four diffs established, by reading or by small programs? Unclear evidence.
  - "arrays without sizes": array types whose static parameters carry no sizes? The skill mentions size static parameters but not this phrase. A language concept I partly lack.
  - "where its grammar's api crashed the checker": is 54 a full count, or one cut short by the crash? Unclear wording.
  - "`1.0 s`" first reads as "1.0 seconds". The entry's own gloss resolves it.

## F-61

- **Established:** `perf-probes/prelude/REPORT.md` names three steps to making the interpreter's library the compiler's. (1) The checker checks `nat` and `int` static parameters (F-67). (2) The library api's errors from the number and comparison tower are cleared (F-131). (3) The native bindings move to the compiled path's helpers (F-32). The report's run stopped in the library's apis, so these steps omit the components' errors, which the distance to the switch-over counts (F-53). No minimal array type added to the prelude can serve C4's `FlatArrays` (R-305).
- **Conditions:** The fact is that the report says this. The entry does not claim the steps are sufficient, and it does not say whether they are done.
- **Consequence:** Unclear. A worker cannot tell from the entry which steps remain. Do not add an array shim to the prelude for C4.
- **Evidence:** Reading the report (§5 steps, §4 array shim).
- **Could not resolve:**
  - The current status of each step (done, partial, open) is not stated. The entry only points to F-67, F-131 and F-32. The skill core says the compiled checker already finds no error in the interpreter's library, which suggests step 2 may be done. Unclear wording: present-tense status missing.
  - "the number and comparison tower": the skill says numbers are siblings, not a tower. Does "tower" here mean the api's trait hierarchy for numbers and comparisons, or an older design? Two readings.
  - "the distance to the switch-over": a measure (F-53), inferable from the skill's "distance stage" but not defined as such.

## F-86

- **Established:** The compiled checker types a varargs parameter as `ImmutableArray[\T, ZZ32\]` and applies a varargs declaration by the specification's expansion rule: one declaration per possible number of arguments. Over the interpreter's library, a body uses the parameter as that array. The prelude declares no `ImmutableArray`, so under it every use of such a parameter is refused (R-604). F-390 covers the code generator's side.
- **Conditions:** Compiled checker. The prelude refuses; the one library accepts.
- **Consequence:** Varargs bodies work against the one library only.
- **Evidence:** `overloading.tex`; tests `compiler_tests/Varargs*` and `XXXVarargs*`; `rung-checker-defects/REPORT.md` §4.
- **Could not resolve:** none.

## F-335

- **Established:** The one library binds `Thread`'s `wait`, `ready`, `stop`, a private `valAny(): Any` (wrapped by a public `val(): T = cast[\T\](valAny())`), `abort` and `printTaskTrace` to helpers in `nativeHelpers/runtime`. Each binding is a bare `builtinPrimitive` call (P-58, P-169), and `val` follows P-162's public-around-private pattern. Walk's loader maps the six helper names to its own glue (`OWN_OPERATIONS` in `NativeApp.java`), so walk's behaviour is unchanged. On the compiled path, `abort` throws `TransactionAbortException` inside a transaction and does nothing outside one. `printTaskTrace` prints `Task: <class>` for each task from the current one to the primordial task. To get each task's parent, its helper reads `BaseTask.parent` by reflection, a worker's choice made because the brief kept `runtimeSystem/` out of bounds. `Thread`'s four methods raise `FailCalled "spawn is not compiled yet"` until `spawn` compiles.
- **Conditions:** One library. The `FailCalled` behaviour is compiled only.
- **Consequence:** The reflection read is a worker's choice, not a curator decision, so it is open to revision. When `spawn` compiles, these helpers need real bodies.
- **Evidence:** `NativeApp.java`; tests `RuntimeOwnOperationsWalk` and `RuntimeOwnOperationsCompiled`; `rung-runtime-threads/REPORT.md` §1 and §11 decision 6.
- **Could not resolve:** none that blocks. "bare" binding is inferable as a body that is only the `builtinPrimitive` call.

## F-352

- **Established:** As far as I can tell, a lookup in the checker's trait table (`TraitTable.scala`) that searches by the names of the prelude's apis is still in the code, and no compiled test exercises it.
- **Conditions:** Not stated.
- **Consequence:** Cannot determine. Must it be removed at the switch-over? Does it break under the one library? Is it harmless?
- **Evidence:** Only the pointers `TraitTable.scala`, F-391 and `switch-rehearsal.md` "W3" (R-942, "the team's search hack").
- **Could not resolve:**
  - "The trait table's search by the prelude's api names": what is searched, for what, and why it matters. Unclear wording. The entry relies on its pointer.
  - "stays": stays relative to what? It survived a change that removed something else, or it will stay after the switch-over? Two readings.
  - What a worker should do about it is not said. This entry does not stand on its own.

## F-381

- **Established:** `fortress compile` reads the one library when `FORTRESS_LIBRARY=one` or `-Dfortress.library=one` is set. Unset, every command reads the prelude. The selection is read once per JVM, so one JVM serves one library. `Shell.useCompilerLibraries()` follows the selection, but the two class path scripts follow only the environment variable. Under the selection, caches go in `default_repository/caches-one`. A program compiled under the selection runs against the one library's jars, which the onelibrary track of `testFast` compiles first.
- **Conditions:** One library per JVM. The scripts ignore the `-D` property.
- **Consequence:** Set the environment variable, not just the property, or the run looks in the wrong caches. Do not mix libraries in one JVM.
- **Evidence:** `ProjectProperties.compiledPathUsesOneLibrary`; tests `OneLibraryHalf`, `OneLibraryPrintBig`, `OneLibraryRunHello` and `XXXOneLibraryRunHalf`; the reports cited.
- **Could not resolve:** none.

## F-390

- **Established:** The code generator passes a varargs parameter's arguments as one `ImmutableArray[\T, ZZ32\]` of the library in use, as the last JVM parameter. The array is built at the call, or in a dispatch-method branch where another declaration of the name takes as many arguments, and is filled in order with `init`. A single tuple argument passes its elements. A call reaches the declaration by the expansion rule. Against the prelude, the generator refuses with 'Can't compile VarArgs yet'. Under the one library it still stops on a varargs method, or on a generic varargs function, that sits beside another declaration of the same name with as many parameters (R-1086, R-1228). A spread argument `f(1, ys...)` is silently dropped on both paths (R-1085). The library's reachable varargs declarations (`println`, `assert`) compile. Element indices match `init` because the one library's `ZZ32` is `FZZ32`. With the verifier on, programs calling varargs declarations run, except when printing a number via `println` (R-1098, where the repair rule is open).
- **Conditions:** One library. The exceptions listed above.
- **Consequence:** Avoid spread arguments and the two overload shapes. `println` of a number is a known failure.
- **Evidence:** `NamingCzar.varargsParamType`, `CodeGen.evalVarargsArgs`/`emitVarargsArray`, `OverloadSet.VarargsExpansion`; six `OneLibraryVarargs*` tests, `XXXOneLibraryRunVarargs`, and two prelude `XXX` tests; the reports cited.
- **Could not resolve:**
  - "each class holding a method once (F-409)": presumably a fix so that no class holds a duplicate method, which the verifier rejects. As written it is a dangling qualifier. Unclear wording, minor.
  - "So under the selection the library's varargs declarations … compile": the "so" does not follow from the stop cases just listed. It reads as "these do not fall into the stop cases". Minor.

## F-396

- **Established:**
  - Under `FORTRESS_LIBRARY=one`, the onelibrary track first compiles the one library's fourteen components to jars in one `.test`. Programs compiled against them run with the verifier on: `Hello`, a varargs call, a range reduction and a string comparison.
  - Runtime classes that name a library's types exist in two sets under the same names: `build` for the prelude, and `build-one` from `src-one` for the one library (twelve classes, listed), first on the class path under the selection.
  - The one library's seven number types other than `QQ`, plus `Boolean`, `Char` and `FlatString`, are objects whose classes the generator writes over payload classes. All of them are value objects except `FlatString`. The number payload classes serve both libraries, so they need nothing in the second set.
  - Known departures from walk, each with a row: `println` of a number or boolean (R-1098); a reduction over a zip of two lists, and `=` of two empty lists (R-1137); `Vector`'s `+`/`-` (R-643) and `copy` (R-1138); a failing `assert` with a message (R-1140); `s[2:]` (R-1149); an array literal of radix-point numerals at a declared `RR64` array type (R-1151).
  - R-995: a built-in type carried by a hand-written class has two names at run time.
  - F-408: `self` calls in `QQ comprises { Ratio }` take `Ratio`'s declaration.
- **Conditions:** One library, compiled path.
- **Consequence:** A change to a `src-one` class must be mirrored in its twin (skill). Expect the listed departures. Load and verifier failures are where switch-over walls appear.
- **Evidence:** The tests listed; the reports and skeptic table cited.
- **Could not resolve:**
  - "A built-in type that a hand-written class carries, other than an object over a payload class, has two names at run time": what are the two names? The class in `build` and the class in `build-one`, or a Fortress name and a Java name? Unclear wording.
  - "takes `Ratio`'s declaration in every JVM": why "in every JVM"? Did it once vary by JVM or load order? Unclear wording, minor.

## F-410

- **Established:** Against the one library, the compiled runtime answers `asString` with the library's own method. The second set's `FValue.asString` is typed at `fortress.FortressLibrary.String` through an interface `String` added to the stub traits in `src-one/fortress/FortressLibrary.java`, so a generic body's `asString` call on a payload class resolves there and runs the object's getter. `FValue.toString` reads `asFlatString` for strings (for example a `CatString`). An uncaught exception's report prints the exception's own `asString`. `FException` computes that text lazily, when the report first asks for it and never at the throw. Outside the task pool, it computes the text in a root task of its own.
- **Conditions:** One library, compiled path.
- **Consequence:** A program's own `asString` shows in generic code and in uncaught-exception reports. A throw never runs `asString`.
- **Evidence:** Five `one_library_tests` (`OneLibraryRunGenericAsString`, `OneLibraryUncaught*`, `OneLibraryThrowRunsNoAsString`); the report and `SKEPTIC.md`.
- **Could not resolve:**
  - "the stub traits of `src-one/fortress/FortressLibrary.java`": not in the skill. A concept I lack, inferable as hand-written Java interfaces standing in for Fortress traits.
  - "`FValue.toString` reads `asFlatString` for a string whose `asString` is the string itself, as a `CatString`": the "as a `CatString`" is ambiguous. Is it an example of such a string, or does it say what `toString` returns? Unclear wording, minor.

## F-97

- **Established:** Gate step 7 runs the interpreter's suite on the compiled path. Each program is judged by its own verdict, never against an earlier run (P-103). It runs every program listed in `suite-compiled.tsv` under that program's library. It also tries, under both libraries, each `tests/` program that the batch added or changed. A listed program that fails is red, unless a rung declared it leaving (`expectedMoves`). A tried program that passes joins the list. MicroGPT's 18 components are not compiled in step 7. At climb batch 35b's gate, the last to measure them, all 18 stopped at disambiguation under the prelude with 'Array is undefined.'
- **Conditions:** Gate only.
- **Consequence:** Step 7 is no measure of microGPT. A rung that expects a listed program to fail must declare it.
- **Evidence:** The tool's README; `climb-batch-35b/gate/ladder/microgpt-phase.md`.
- **Could not resolve:** none that blocks. Which 18 components make up microGPT is not spelled out (the skill names only the program files), a minor gap.

## F-109

- **Established:** Against the prelude, the compiler refuses two gated walk tests. `CoercionRedispatchRungC.fss` writes `SUM[\ZZ32\]` (an approved test line), and the prelude's `SUM` takes no static argument. `expTest.fss` writes `(1/256).asRR64`, and the prelude declares `asRR64()` only on `ZZ32` and `NN32`. Both are in step 7's list under the one library.
- **Conditions:** Prelude refuses; one library passes.
- **Consequence:** Do not edit the tests to suit the prelude. Run them compiled under the one library.
- **Evidence:** Observed in the rung's ladder runs; `rung-flat-tower/REPORT.md` §15 (which uses the getter's earlier name, `asFloat`).
- **Could not resolve:** none. "approved test line" is inferable as a line the curator approved and so fixed.

## F-117

- **Established:** A compiled mutable variable's cell holds `fortress.AnyType.Any`, not `FValue`, because a compiled closure is not an `FValue`. This was a worker's choice among three options. A tuple-typed `var` holds and reads back a tuple, cast to the boxed tuple class on read. An arrow-typed `var` ran only in probes that were not kept.
- **Conditions:** Compiled path. The arrow-typed case is untested.
- **Consequence:** Tuple-typed `var`s are gated. Arrow-typed `var`s are not, so the title's "compiles and runs" for arrow type rests on discarded probes. A worker relying on it should add a test.
- **Evidence:** `VarCodeGen.castCellValue`; tests `AtomicTopLevel*Var`, `MutableTopLevelVarInLoop` and `TupleLocalVarCompiled`; the reports cited.
- **Could not resolve:** none.

## F-373

- **Established:**
  - The compiled path runs `label`/`exit`. Each evaluation of a label block gets a fresh target. `exit` throws `LabelExit.of(value, target)`, and closures and tasks capture the target like an immutable variable.
  - A group of forked arms joins its arms before the exit passes. At four threads, every forked iteration of a parallel `for` finishes or exits, and the label's value is the first arm's exit in arm order. At one thread, the later iterations do not run.
  - No `catch` takes an exit. An exit out of `atomic` commits (F-401). The one library's `Indexed.indexOf` compiles unmodified.
  - Open differences that the specification does not settle: recursion re-entering a block (compiled exits the evaluation where the exit's function was made, R-1042), and an exit after its block completed (compiled ends the program with an uncaught `LabelExit`, R-1041). Walk lets `catch Exception` take an exit, which the specification does not (R-1040).
  - Limits: `finally` does not run on the exit's way (R-890); a label block as a later call argument fails verification (R-322); a label block whose value mixes a numeral and a number stops the code generator (R-340).
- **Conditions:** Compiled path.
- **Consequence:** Avoid the three limits. Do not rely on either answer to the two open cases.
- **Evidence:** `CodeGen.forLabel`/`forExit`, `LabelExit.java`; test `LabelExitCompiled`; the report.
- **Could not resolve:** none.

## F-374

- **Established:** A compiled object's `var` field (or `var` value parameter) is a `MutableFValue` cell in a `public final` JVM field, made by the constructor. Each access checks `BaseTask.inATransaction()` and goes through the transaction or the cell, as a top-level `var` does. Loop bodies and closures in the object's methods capture the cell. So `atomic` tracks `var` fields, and every access pays the check, outside `atomic` too (R-641). Non-`var` fields hold plain values. A `value` object with a `var` field is forbidden by the specification but not refused: `V(1) === V(1)` is `false` (R-112).
- **Conditions:** Compiled path. The cell is the batch planner's default, not a curator decision.
- **Consequence:** A change to the transaction's variable code reaches fields automatically. A new kind of nested context must capture a `var` field's cell as it does a top-level `var`'s. Give value objects no `var` field.
- **Evidence:** Tests `AtomicFieldCompiled`, `VarFieldCapturedCompiled` and `AtomicExprCompiled`; the report's "What changed and why" and "The bytecode".
- **Could not resolve:**
  - "fork A1 of `coordinator/CLIMB-BATCH-31.md`, 'Forks the batch takes'": here "fork" means a design alternative. Everywhere else in this chunk (F-350, F-356, F-373) "fork" means starting a parallel task. A homonym in one chunk. Readable, but a reader can stumble on it.

## F-401

- **Established:** On both paths, an exit out of an `atomic` block commits the block's transaction and keeps its writes: compiled in `BaseTask.leaveTransaction`, walk in `FortressTaskRunner.doItOnce`. A failed commit reruns the block. Any other exception discards the writes. A nested commit hands its writes to the outer block, which stores them on the same exit. Neither path tells a late exit (to a completed label block) from a normal one, so a late exit also commits (R-1041). Under walk, a `tryatomic` with no enclosing `atomic` passes exits and exceptions out unchanged: the exit keeps its writes, and a caught exception's writes are discarded.
- **Conditions:** Both paths. The `tryatomic` behaviour is walk only.
- **Consequence:** A program may exit out of an atomic block (the specification allows it), and the writes are kept.
- **Evidence:** `atomic.tex`; tests `ExitOutOfAtomicWalk`, `ExitOutOfAtomicCompiled`, `ExitOutOfTryAtomicWalk` and `ThrowOutOfTryAtomicWalk`; the two reports.
- **Could not resolve:** none.
