# Cold read 2: chunk "runtime" (clean.txt)

Read with only `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and the skill's references other than `revival-changes.md` and `sources.md` (I looked terms up in `compiler.md`, `gate.md`, `records.md`, `interpreter.md`, `library.md`, `tests-running.md`, `tests-writing.md`, `build-and-caches.md`, `worktrees.md`). All 28 entries are facts.

Words that recur and that the skill does not define: **rung**, **climb batch**, **ladder runs**, **skeptic**, **batch planner**, **rehearsal**, **probe**. From context I took a rung to be one unit of work with its own brief and report, a skeptic to be a reviewing agent, and the rehearsal to be the scratch-tree switch to the one library that F-396 and F-358 describe. None of them blocked a reading except where I note it below.

---

## F-9 `fortress typecheck` checks against the compiler's prelude unless `FORTRESS_LIBRARY=one`

- **Established:** By default `fortress typecheck` checks a program against the compiled path's own prelude (`CompilerLibrary.fsi` and its siblings), not against the library that walk runs. With `FORTRESS_LIBRARY=one` it checks against the one library. `Shell.useCompilerLibraries()` decides this and follows the selection. Walk itself does not run the checker and cannot do so now: it runs with type checking off, the old Java checker is gone, and walk has no case for the `CoercionInvocation` nodes that the Scala checker inserts.
- **Conditions:** Until the switch-over, and whenever the variable is unset. Walk's inability is established by reading the code, not by a run.
- **Consequence:** Without the variable, a typecheck failure says nothing about a walk program. Set `FORTRESS_LIBRARY=one` to typecheck a walk program. P-12 (walk runs the checker after the switch-over) needs work: a way to turn the checker on in walk, and evaluator cases for `CoercionInvocation`.
- **Evidence:** Reading `Shell.java`. R-69 records the default check's error on a walk program, `Vector is undefined.` (its probe is gone). R-69's notes record that `f(i: Index)` passes under the selection. Reading for walk's limits: `compiler/StaticChecker.java:228-229` and R-833.
- **Could not resolve:**
  - "the Java checker": wording. I guess it means a type checker in Java that the team had before the Scala one, but the skill never names one.
  - "it runs with type checking and the Scala checker off": two switches or one? The wording is unclear.
  - "`f(i: Index)` passes the check": wording. The example has no context, so I cannot tell whether `f` is a program's function or a library one, or what made it fail by default.
  - "the compiler's prelude, whose library api is `Library/CompilerLibrary.fsi`": the skill says the prelude is three files. Naming one api as "its library api" is a little confusing, but it did not block me.

## F-11 The code generator boxes every number; boxing is the main representational cost

- **Established:** Every number on the compiled path is a heap object. A compiled `RR64` loop does no primitive `dadd` or `dmul`. In Java models of microGPT's kernels, boxed elements make a dot product 6.3× slower than `double[]`, a matrix product 6.5× slower and a row-wise `rmsn` 2.6× slower. In a hot loop, C2's escape analysis removes temporary boxes when inlining reaches each box's constructor chain. One box is still allocated for each assignment to a mutable variable on each iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. A helper costs the same whether the one library's `builtinPrimitive` or the prelude's `import java` reaches it, because both produce the same bytecode.
- **Conditions:** The allocation behaviour was seen once, on one probe program. At that time the prelude's number types were traits, and it has not been looked at since they became value objects. There was no timing, on a heavily loaded machine. The kernel ratios come from Java models, not compiled Fortress. Against the prelude no array kernel compiles at all (R-305). Against the one library only the dot-product shape compiles (`OneLibraryDot.test`), and nothing compiles the matrix product or the row lift.
- **Consequence:** Unboxed numbers and `double[]` storage are the lever for array-kernel speed. Do not rely on the escape-analysis or bytes-per-iteration figures for the current value-object form without measuring again. No test guards any of this.
- **Evidence:** `javap`, C2's inlining log and JFR allocation bytes on `perf-probes/helper-calls/HelperCalls.fss`, and Java kernel models (`perf-probes/kernels/REPORT.md` §2 and §4; `perf-probes/helper-calls/REPORT.md` §2–5).
- **Could not resolve:**
  - "the main representational cost": wording. F-358 attributes only 6–7 of a ~100× gap to boxing. "Representational" presumably excludes the closure, wrapper and transaction costs, but the entry does not say what else counts as representational. A reader could take "main" to mean "main cost overall".
  - "the prelude's `import java` alias": I read "alias" as the name under which the prelude imports a helper, but the skill does not use the word.
  - Whether "escape analysis removes every temporary box" is a present claim or one from the trait era: unclear. The last sentence says "the boxes were observed" only in the trait era, but it is not clear whether that covers the escape-analysis sentence too.

## F-12 Scalar `RR64` loop `bench1t`: 0.74 s compiled

- **Established:** `bench1t`, a sequential loop of 20 million iterations of `acc := acc 0.9999999 + 0.0000001` on a `var acc: RR64`, took 0.74 s compiled: the median of three loop-only runs at one thread, in one session. Its bytecode pays for the prelude's `countedseqloop` (a recursive split over boxed indices, with one closure call per element), for boxing every value, and for a transaction check on each read and write of the accumulator's volatile cell (R-641). The report counts four allocations per iteration, an interface call to the native wrapper, and casts.
- **Conditions:** One session, one thread, compiled against the compiler's prelude (I infer this from `countedseqloop`; the entry does not say it). Times from different sessions are not comparable. No part of the 0.74 s is attributed to any single cost.
- **Consequence:** Use 0.74 s only against a time taken in the same session. The named costs are candidates for removal, but none has a measured share.
- **Evidence:** Timing and bytecode reading in `compile-ladder/rung0/REPORT.md` ("The four timings") and `perf-probes/boxing/REPORT.md` §4–5.
- **Could not resolve:**
  - "Within the boxing and the cell, the report counts four allocations per iteration, an interface call to the native wrapper and the casts, the part that unboxed doubles and `double[]` would attack.": wording. I had to reparse it. `double[]` is odd for a scalar loop that holds no array.
  - Which library and which number representation (traits or value objects) the timing was taken under: not stated.

## F-19 By the specification, loop iterations, tuple elements and arguments may run in parallel

- **Established:** By the specification, the iterations of a `for` loop, the elements of a tuple, and the arguments or operands of a call may run in parallel, so a program must assume that they do. They may also run in sequence, so a program cannot count on parallelism either. A `for` loop is sequential only if every generator is `seq(g)` or `sequential(g)`. No program under `explorations/` (the model programs and probes) uses `spawn` or `also do`, but tests under `ProjectFortress/` use both.
- **Conditions:** Always, by the specification. The `explorations/` claim is by grep.
- **Consequence:** Write code that is correct under any interleaving and under sequential order. The model programs get their parallelism only from loops, tuples and arguments.
- **Evidence:** `Specification/basic/expressions/for.tex`, `tuple-expr.tex`, `operator-app.tex`, `evaluation/parallelism.tex`, and a grep.
- **Could not resolve:** nothing.

## F-350 Each path forks parallel work by a rule of its own

- **Established:**
  - **Walk:** forks a tuple's elements, an operator's operands and a call's arguments only where `TupleTask.worthSpawning` says it is worth it. It makes every arm of `do … also do … end` a task, with no check.
  - **Compiled:** forks a tuple's elements, operands and arguments only where `ParallelismAnalyzer` marks them. All parallel groups go through `CodeGen.genParallelExprs`: the first arm runs in place, each later arm is offered to `forkIfProfitable`, and every forked arm is joined before an exception leaves. The exception that leaves is that of the first arm, in order, that threw. Arms not yet forked do not run. A `VirtualMachineError` skips the joins.
  - **The analyzer:** marks a group only when two or more elements are calls that it counts. It never counts calls written in the prelude's files, so the prelude's reductions are sequential (R-982). It skips a function declared later in the file (R-987).
  - **Ranges:** a `for` over a range without `seq` splits into `do … also do` blocks. The one library splits a `ZZ32` range only above 16 elements (`grainSize`), and a strided range down to single elements. The prelude's `parloop` splits down to `FORTRESS_LOOP_CHUNK`, 1 by default.
  - **The model:** microGPT's vectors (16, 16, 4, 4 wide) therefore fork nothing in a reduction on either path.
- **Conditions:** The compiled forks were checked by tests. Walk's forks and the microGPT widths are established by reading the code only. The grain of 16 is the one library's.
- **Consequence:** This implements P-175 (call arguments fork, ranges stop at a grain). Do not expect parallel speed-up from reductions over microGPT's vectors. The matrix product is different (F-356). `FORTRESS_THREADS` sizes the pool.
- **Evidence:** Code reading (`Evaluator.forDo`, `TupleTask`, `CodeGen.evalArg`, `genParallelExprs`, `BaseTask.forkIfProfitable` and `joinIfForked`, `Library/RangeInternals.fss`). Tests `compiler_tests/AlsoArmThrowsJoinsCompiled`, `CallArgumentsForkCompiled` and `tests/ParRangeGrainWalk`. Report: `compile-ladder/rung-forked-arguments/REPORT.md`; widths in `reviews/batch-30-review.md` §2.
- **Could not resolve:**
  - "it skips a function declared later in the file": later than what? I read it as later than the call, but the entry does not say.
  - "a reduction over more than 16 elements splits into two halves, a call's two arguments, which can fork": compressed wording. I read it as "the two halves are the two arguments of one call, so they can fork as arguments", but it took a second reading.
  - "an exception leaves no arm running" seems to contradict the earlier statement that a `VirtualMachineError` leaves without the joins. It probably means ordinary exceptions only.

## F-302 C2 inlines only down to a depth limit; boxes past it are not removed

- **Established:** HotSpot's C2 inlines calls only to a fixed depth. With JDK 25's default `MaxInlineLevel=15`, a frame at depth d inlines when d ≤ 16. A temporary box whose constructor lies deeper than that is not removed by escape analysis. Lowering the limit to 8 raised a two-helper loop from 33 to 96 bytes per iteration. In the old trait form of the prelude's numbers, `+` reached `Object.<init>` at depth 12, so an operator called through more than 4 further inlined frames kept its boxes. Those chains were deep because each box extended a chain of "springboards" that followed the trait's `extends` entries. Today each prelude number box is a value-object class over a payload class (as `FZZ32`), which extends `FValue` directly, so the chain no longer follows `extends` entries. Its depth has not been measured.
- **Conditions:** Seen once, on the F-11 probe, in the trait era. Nothing is known for the value-object form.
- **Consequence:** Keep constructor chains and call nesting in hot code shallow, or boxes survive. The old depth-12 figure should not be used for current code. Measure first.
- **Evidence:** C2 inlining logs and allocation counts on the probe (`perf-probes/helper-calls/REPORT.md` §3–4). Code reading of `CodeGen.forTraitDecl` and `compiler/runtimeValues/FZZ32.java`. F-388.
- **Could not resolve:**
  - "springboard": a code-generator concept that I lack and could not find in the skill. I can follow that it is a class in the box's superclass chain made per trait, but not what it is for.
  - "at depth 12, a top-level binding at 10": wording, readable two ways. Either a top-level binding's `+` reached `Object.<init>` at 10, or the binding itself sat at depth 10. Which reading is meant changes the "more than 4 further frames" arithmetic.
  - "`MaxInlineLevel=15` … inlines when d is at most 16": the off-by-one is stated but not explained (depth counted from the root?). It did not block me.
  - "The prelude's box is now the class of its value object, over the payload class `FZZ32`": singular. I assume the same holds for every number type over its own payload class (`FRR64` for `RR64`), but the entry names only `FZZ32`.

## F-351 A compiled `atomic` block runs in a transaction that tracks variables and array elements

- **Established:** A compiled `atomic` block or `atomic e` runs in a software transaction. The transaction tracks mutable variables and elements of the one library's `FortressArrayStore` (keyed by array and index through `TXReadSlot` and `TXWriteSlot`).
  - **Reads:** A transaction does not record a read of its own write. It records a read of an ancestor's write or of the committed value together with what it saw, and an empty element with a mark.
  - **Validation:** Validation covers the transaction and all its ancestors. It happens on a read after the global lock has changed, and at a commit that could not take the lock at its snapshot.
  - **Aborts:** An abort names the transaction whose read failed; `abort()` names none.
  - **The handler (`BaseTask.leaveTransaction`):**
    - It ends the transaction and restarts the block on an abort that names this transaction, names none, or reaches the outermost block.
    - On a `LabelExit` it commits and rethrows the exit, or takes the abort path if the commit fails.
    - It rethrows anything else.
    - A nested transaction passes its reads to its parent, and a nested commit passes its reads and writes even when it wrote nothing.
    - Nested handlers come first in the exception table.
  - **The open gap:** A nested block is not atomic against a plain write by another thread of its outer block (R-984).
  - `atomic e` is compiled through `forAtomicBlock` and has the atomic block's limits (R-322).
- **Conditions:** Compiled path. Array elements are tracked only for the one library's array store. R-984 is open.
- **Consequence:** A worker may rely on nested-transaction semantics as described, but not on atomicity of a nested block against concurrent writes within the same outer block. An `atomic` block or expression as a later call argument still fails verification (R-322). F-380 gives the numerals in it.
- **Evidence:** Code reading (`runtimeSystem/Transaction.java`, `BaseTask.java`, `CodeGen.forAtomicBlock`, `forAtomicBlockHelper`, `forTry`). Nine compiled tests and `ArrayStoreJUTest`. Reports `rung-compiled-transaction` and `rung-atomic-expr-field`.
- **Could not resolve:**
  - "once the global lock has moved" and "a commit that did not get the lock at its snapshot": jargon from the STM's design (a version clock?). I lack the concept, and the skill does not explain it. The gist (something changed since the snapshot) is guessable.
  - "and throws everything else on, after a nested transaction has handed its reads to its parent": ambiguous. Does the handing-over happen only for "everything else", or in every branch?
  - "a plain write that another thread of its outer block makes": unclear. Is it a write outside any transaction, or a write in the outer transaction by a parallel task inside the outer block?
  - "`atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`": ambiguous. Is it the enclosing block, or a block made to hold `e`? I read the second.

## F-355 The pure-Java microGPT baseline: about 0.10 ms a step

- **Established:** `java-baseline/` holds a pure-Java line-for-line port of the flat microGPT. It uses `double[]` and plain loops on one thread, and passes the same 7 quick and 40 full checks.
  - **Speed:** A training step at batch 1 takes about 0.10 ms warm without Adam (medians of 100.8–104.0 µs across 10 fresh JVMs) and 0.113 ms with Adam. Cold, the five-step run takes 72 ms and the quick check 77 ms.
  - **Not the fastest Java:** HotSpot does not vectorise its matrix products, and the Vector API in those products gives 75 µs.
  - **Other implementations, in one session:** NumPy 0.20 ms, dzaima/APL 13 ms, pure Python 132 ms (which does 7.3 positions a step against 16). So Python is about 1,200× slower per step and 2,600× per position.
  - **Arithmetic:** It keeps the Fortress source's arithmetic, except that sums of more than 16 terms are added in a different order.
- **Conditions:** Measured once, on a shared 4-CPU machine with OpenJDK 25. No test checks the timings.
- **Consequence:** This is P-7's baseline. Compiled Fortress's step is to be measured against about 0.1 ms.
- **Evidence:** `java-baseline/run.sh` and `run.sh bench`. `java-baseline/REPORT.md` §4–5 and `python-comparison.md` §1.
- **Could not resolve:** Minor wording, nothing blocking.
  - "fork medians": I took a fork to be a fresh JVM.
  - Whether the 75 µs Vector API figure is with or without Adam: not stated.
  - "computes 7.3 positions a step against 16": understandable as less work per step, but terse.

## F-356 In the library's fork/join shape, a Java model of the step runs 19–80× slower

- **Established:** A Java model of the microGPT step was run in the fork/join shape that the library and the compiled runtime give parallel work: tasks on a `ForkJoinPool`, ranges stopping at 16 elements, and the matrix product splitting to single elements. It is 19–32× slower than the plain-loop step on one thread, 55× on two and 80× on four. Stopping the matrix product at blocks of 16 brings it to 1.4–4.8× slower. Threads only pay off for products of about 128×128 with blocks of 64, or dot products of about 260,000 elements with a grain of 1,024. microGPT's products are 16×16 to 64×16.
- **Conditions:** Measured once on a shared 4-CPU machine. Unboxed arrays. All configurations pass the checks.
- **Consequence:** These are lower bounds for compiled Fortress in this structure. At microGPT's sizes the library's parallel shape costs time at any thread count. The missing grain on the matrix product (`Library/FortressLibrary.fss`, the matrix's `mul`) is the largest part of the cost.
- **Evidence:** `java-baseline/run.sh steps`, `kernels`, `scale`. `java-baseline/REPORT.md` §6.
- **Could not resolve:**
  - "with its vocabulary on a `ForkJoinPool`": two readings. It could be microGPT's token vocabulary (microGPT has one), or the model's set of operations. I took it to mean its operations.
  - What varies across "19 to 32" and "1.4 to 4.8": runs, thread counts, or kernels? Not stated.

## F-357 `FlatData.parseFloat` is not correctly rounded

- **Established:** The flat program's own weight-file parser builds the mantissa digit by digit in a double and scales once. As a result, 699 of the 4,192 initial parameters are up to 2 ulp away from the correctly rounded double.
- **Conditions:** Shown on a Java port that keeps the parser's arithmetic. No Fortress run was made for it.
- **Consequence:** A port of the model must port this parser too, to start from the same parameters, as the Java baseline does. No check is affected, because the loader check reads its reference through the same parser.
- **Evidence:** `java-baseline/run.sh parse` printed "4192 numbers, 699 differ from Double.parseDouble, the worst by 2.0 ulp". `java-baseline/REPORT.md` §3.
- **Could not resolve:** nothing.

## F-358 A compiled `Array1` dot loop against the one library: about 45× faster than walk, about 100× slower than Java

- **Established:** The loop `s += a[i] b[i]` ran 5 million iterations over two 1,000-element `RR64` arrays, compiled against the one library in a scratch tree that was switched by hand. Net of startup it took about 0.8 s compiled against 36 s under walk. Java over `double[]` takes 4.4–7.5 ms. By the Java models, boxing accounts for a factor of 6–7 of the gap to Java. The rest is spread, unmeasured, over the array store's wrapper (checks and `cast`), the range's per-iteration closure, and the accumulator's transaction check and box.
- **Conditions:** One run each, in different sessions and loads. The compiled time includes JIT warm-up, and the verifier was off. It is only an order of magnitude. It says nothing about matrices, library reductions or parallel loops.
- **Consequence:** Treat about 100× as a rough gap, not a measurement to compare against. `OneLibraryDot.test` runs the same shape on `main` but does not time it.
- **Evidence:** `compile-ladder/plan-31/probes/switch-rehearsal.md` §5, `reviews/plan-review-2026-11-10.md` §7.3, `java-baseline/REPORT.md` §7.
- **Could not resolve:** "Boxing explains 6 to 7 of that factor" is an inference from the Java models, not a measurement on this loop. The following clause says so, but "explains" reads stronger than the evidence. Minor.

## F-418 Under walk, a spawned thread that completes abruptly defers its exception

- **Established:** Under walk, when a `spawn`ed thread's body throws, `ready` returns `true`, `wait` returns, and `val` rethrows the exception, as the specification says. On the compiled path `spawn` does not compile (R-82). Against the one library, `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled`. The compiler's prelude has no `Thread`.
- **Conditions:** Walk only for the deferral. On the compiled path, until `spawn` compiles.
- **Consequence:** A worker can rely on this under walk. Compiled programs cannot use threads yet.
- **Evidence:** `interpreter/evaluator/tasks/SpawnTask.java` (`compute`, `result()`), `Specification/basic/evaluation/parallelism.tex`, test `tests/SpawnAbruptCompletionWalk.fss`, report `rung-walk-load-coercion-spawn`.
- **Could not resolve:** "which ends at one thread and at four": wording. I read it as "terminates (does not hang) when run at 1 and at 4 threads", but "ends" could also mean the test finishes with runs at those thread counts.

## F-34 Against the interpreter's library, the code generator refuses none of the fourteen components' declarations

- **Established:** On commit `f3439cf7ce`, under `FORTRESS_LIBRARY=one`, the code-generator measure over the fourteen components that the distance stage checks gave 0 declarations refused, 754 emitted and no component failure. This was without the measure's old patch. The same result was earlier obtained on `285efad802` with the patch. `OneLibraryComponents.test`, which the onelibrary track runs first in every gate, compiles the fourteen to jars, so any new refusal turns the gate red.
- **Conditions:** The measure skips dispatch methods and runs none of the emitted classes, so it cannot see load-time or verifier failures (like R-1137's), which still stand between the jars and a run. Measured once on each commit. The patch no longer applies whole, and the script then runs without it.
- **Consequence:** Compile-time walls in the library are cleared. Remaining obstacles are run-time or load-time ones. `String`'s two `concatAndBalanceIfNecessary` calls with `s1 asif String`, which the measure does not reach, compile cleanly in the real compile (F-325).
- **Evidence:** `FORTRESS_LIBRARY=one explorations/compile-ladder/plan-31/probes/planner/codegen-measure.sh <scratch-worktree> <out-dir>`. Reports `rung-first-run-one-library` ("The stages"), `plan-34/probes/measure-285efad802.txt`, `plan-31/PROBES.md` §3. Test `OneLibraryComponents.test`.
- **Could not resolve:**
  - "The measure's setting is the distance stage's (F-53): the checker's failures caught per declaration, and the bound `Any`.": unclear wording. I can guess that "failures caught per declaration" means one declaration's checker failure does not stop the others. But "the bound `Any`" could mean that unbounded type parameters take `Any`, or that generic supertypes take `Any` as their static argument (as `compiler.md` says the code generator does). The entry does not say which.
  - "the rehearsal's naming tables": "rehearsal" is not defined in this entry. I resolved it only from F-358 and F-396.
  - "A declaration counts at its first wall, and some hold a second.": I understood it as describing how the measure counts. With 0 refused it is not clear why it matters now.

## F-58 Under the compiled checker against the one library, C4 has error sites of its own

- **Established:** On commit `c0c35b4f9e`, the compiled checker against the one library found 42 distinct error sites in C4's own files: `FlatArrays` 31, `FlatData` 3, `MicroGptFlat` 8, quick check 0.
  - **`FlatArrays`:** 23 are the index bound (`I` not declared `extends Index`, P-156) in seven generic declarations; the other 8 are listed elsewhere.
  - **`MicroGptFlat`:** all 8 come from arrays without sizes (`DOT`, `view`, `gather`, and a scalar beside such an array).
  - **The model's later diffs:** four later model diffs change nothing.
  - **The counts are floors:** the checker stops reporting in `step` after two `gather` sites.
  - **The scratch tree:** with the index bound written and `gather`'s bound widened, 17 sites remained, 15 of them unsized arrays.
  - **No site:** several constructs give none: numeral powers, `1.0 s`, `matShape`'s `if` of pairs, and `matOffset`'s sum.
  - **The APL program:** it had 54 sites on `832f7d0d91`, where its grammar's api crashed the checker. It has not been counted since.
- **Conditions:** Each count measured once, on old commits. No test checks it.
- **Consequence:** C4 cannot pass the checker under the one library until its helpers write the `Index` bound (P-156) and the sized-array question (decision D, under P-87) is settled. The model's text stays unchanged per P-87. Recount before relying on the numbers.
- **Evidence:** `compile-ladder/plan-31/probes/model-closure/run.sh check`. `plan-32/probes/model-diffs.md` §2, §3, §5; `plan-31/probes/model-closure-check.md` §1; `switch-rehearsal.md`.
- **Could not resolve:**
  - "decision D, its sized array types, is open": "decision D" is unclear wording. The entry does not say where decision D is recorded or who owns it. I only gather that it concerns giving the model sized array types.
  - "each applied to that tree in turn": ambiguous. Cumulatively one after another, or each one alone?
  - "where its grammar's api crashed the checker": I cannot tell whether 54 is a complete count or a floor because of the crash.

## F-61 The prelude report names three steps to making the interpreter's library the compiler's

- **Established:** `perf-probes/prelude/REPORT.md` names three steps to making the interpreter's library the compiled path's library:
  1. The checker checks `nat` and `int` static parameters.
  2. The library api's number and comparison errors are cleared.
  3. The native bindings move to compiled-path helpers.

  Steps 1 and 2 are done (F-67; F-53's distance is 0). Step 3 is open (F-32). The report stopped at the apis, so its steps do not cover errors in the components, which the distance does count. Separately, no minimal array type added to the prelude could serve C4's `FlatArrays`.
- **Conditions:** "Today", per F-67 and F-53.
- **Consequence:** The remaining step to the switch-over is the natives' move (consistent with the skill's "The switch-over waits for walk's natives"). Do not try to give the prelude an array shim for C4.
- **Evidence:** Reading the report (§5, the steps; §4, the array shim). R-305.
- **Could not resolve:**
  - "F-53, the distance at 0": the "distance to the switch-over" is not defined in the skill. I take it to be the distance stage's error total. Wording, minor.
  - "the number and comparison tower": the skill insists the numbers are siblings, not a tower. I assume "tower" means the trait hierarchy of the algebra and comparison traits, but the word clashes with the skill.

## F-86 The compiled checker types a varargs parameter as `ImmutableArray[\T, ZZ32\]`

- **Established:** The compiled checker gives a varargs parameter the type `ImmutableArray[\T, ZZ32\]`. It applies a varargs declaration as if it were one declaration for each possible argument count, by the specification's expansion rule. Under the one library, a body can use the parameter as that array. Under the prelude, which has no `ImmutableArray`, every use of such a parameter is refused (R-604).
- **Conditions:** The checker side. The code generator side is in F-390.
- **Consequence:** Varargs work only under the one library. Under the prelude, do not write them except in an `XXX` test.
- **Evidence:** `Specification/basic/overloading.tex`. Tests `compiler_tests/Varargs*` and `XXXVarargs*`. `rung-checker-defects/REPORT.md` §4.
- **Could not resolve:** nothing.

## F-335 Under the one library, `Thread`'s methods, `abort` and `printTaskTrace` bind helpers of `nativeHelpers/runtime`

- **Established:** The one library binds `Thread`'s `wait`, `ready` and `stop`, a private `valAny(): Any` (wrapped by a public `val(): T = cast[\T\](valAny())`), `abort` and `printTaskTrace` to six helpers of `nativeHelpers/runtime`. Each body is a bare `builtinPrimitive` call. Walk does not call those helpers: its loader maps the six names to its own glue through `OWN_OPERATIONS` in `NativeApp.java`, so walk's behaviour is unchanged.
  - On the compiled path, `abort` throws `TransactionAbortException` inside a transaction and does nothing outside one.
  - `printTaskTrace` prints `Task: <class>` for each task up to the primordial one, reading `BaseTask.parent` by reflection. That was a worker's choice, because `runtimeSystem/` was out of scope.
  - The four `Thread` methods raise `FailCalled` "spawn is not compiled yet".
- **Conditions:** One library. Thread methods until `spawn` compiles (R-82).
- **Consequence:** Bindings follow P-58, P-169 and P-162 (a public declaration around a private bare binding). A worker can call `abort` and `printTaskTrace` on the compiled path, but not use threads.
- **Evidence:** `interpreter/glue/NativeApp.java`. Tests `tests/RuntimeOwnOperationsWalk`, `compiler_tests/RuntimeOwnOperationsCompiled`. `rung-runtime-threads/REPORT.md` §1 and §11 decision 6.
- **Could not resolve:** nothing that blocked me. "the rung's brief" uses project jargon, but it is clear enough.

## F-352 The checker's trait table still falls back to the team's search hack

- **Established:** When a type name is not in the checker's current trait table, `TraitTable.scala` looks it up by simple name in `CompilerBuiltin`, `CompilerLibrary` and `CompilerAlgebra`. No compiled test exercises that fallback.
- **Conditions:** Not stated. I cannot tell whether the fallback is reached under `FORTRESS_LIBRARY=one`, only under the prelude, or under both.
- **Consequence:** Not stated. I infer that the switch-over, which deletes those three files, must remove or replace this search, and that a change to it is untested. The entry does not say so.
- **Evidence:** Only a pointer to `switch-rehearsal.md` W3 and F-391. The entry names no test (none exists) and no command or output, as the record's form asks.
- **Could not resolve:**
  - What the fact means for the work (missing consequence).
  - Under which library it applies (missing condition).
  - "the team's search hack": understood as a name for this fallback.

## F-381 The compile command reads the one library where `FORTRESS_LIBRARY=one` or `-Dfortress.library=one` selects it

- **Established:** `fortress compile` uses the one library when the environment variable or the system property selects it. A JVM reads the choice once, so it serves one library. `Shell.useCompilerLibraries()` follows the choice. The two class-path scripts read only the environment variable. Under the selection the caches are `default_repository/caches-one`. A program compiled so can run against the one library's jars, which the onelibrary track builds first.
- **Conditions:** Unset, the compile-side commands use the compiler's prelude.
- **Consequence:** Use the environment variable, not just the property, if the program will also be run. The run scripts would otherwise look in the wrong caches (`build-and-caches.md` confirms this). Do not mix libraries in one JVM.
- **Evidence:** `ProjectProperties.compiledPathUsesOneLibrary`. Tests `one_library_tests/OneLibraryHalf.test`, `OneLibraryPrintBig.test`, `OneLibraryRunHello.test`, `XXXOneLibraryRunHalf.test` (`ant testOneLibrary`, `testFast`). Reports `rung-library-selector`, `rung-first-run-one-library`, `plan-31/probes/probe-y.md` §2.
- **Could not resolve:** "Unset, every command reads the compiler's prelude" is overbroad as worded. The skill (`compiler.md`) says walk and `test` call `useInterpreterLibraries()`, so they read the interpreter's library always. I read "every command" as "every command that calls `useCompilerLibraries()`".

## F-390 The code generator passes varargs arguments as one `ImmutableArray[\T, ZZ32\]`

- **Established:**
  - **The convention:** The code generator passes the varargs part of a call as one JVM parameter, an `ImmutableArray[\T, ZZ32\]` of the library in use, after the plain parameters. The array is built at the call, or in a dispatch method's branch when another declaration of the same name takes the same number of arguments. It is filled in order with `init`, as walk does. A single tuple argument passes its elements. Calls resolve by the expansion rule.
  - **Under the prelude:** the declaration is refused ('Can't compile VarArgs yet').
  - **Under the one library:**
    - The code generator still stops on a varargs method, or a generic varargs function, next to another declaration with as many parameters (R-1086, R-1228).
    - Spread arguments `f(1, ys...)` are silently dropped on both paths (R-1085).
    - The library's own varargs declarations, such as `println` and `assert`, compile.
    - Element indices made by `FZZ32.make` agree with `init`.
    - With the verifier on, varargs calls run, except `println` of a number (R-1098).
- **Conditions:** One library for everything that works. Exceptions as listed.
- **Consequence:** Give a varargs method its own name if another declaration has the same arity. Do not use spread arguments. Do not `println` a number in a one-library run test.
- **Evidence:** `NamingCzar.varargsParamType`, `CodeGen.evalVarargsArgs`, `emitVarargsArray`, `OverloadSet.VarargsExpansion`. Tests `one_library_tests/OneLibraryVarargs*.test` (six), `XXXOneLibraryRunVarargs.test`, `compiler_tests/XXXVarargsCodeGeneration.test`, `XXXVarargsMethodCodeGeneration.test`. Reports `rung-varargs`, `rung-first-run-one-library`, `reviews/batch-33b-review.md` §2.
- **Could not resolve:**
  - "each class holding a method once (F-409)": unclear wording. I guess there was a defect where a class held a duplicate method and failed verification, but the clause does not say so.
  - "So under the selection the library's varargs declarations that a program reaches, such as `println` and `assert`, compile.": the "So" does not follow from the stop cases just listed. I read it as "these are not among the stop cases".
  - "with as many parameters": `compiler.md` adds "the varargs parameter counted as one". The entry leaves the counting rule out.

## F-396 The one library compiles to jars over a second set of run-time classes, and programs compiled against them run

- **Established:** Under `FORTRESS_LIBRARY=one`, the onelibrary track first compiles the one library's fourteen components to jars in one `.test`. Programs compiled against them run with the verifier on (`Hello`, a varargs call, a range reduction, a string comparison).
  - **The two sets of run-time classes:** classes that name library types come in two sets under the same names. `build/` serves the prelude. `build-one/` is built from `src-one/` and goes first on the class path under the selection. The second set is twelve named classes.
  - **The number types:** the one library's seven number types other than the trait `QQ`, and `Boolean`, `Char` and `FlatString`, are objects whose classes extend payload classes. All are value objects except `FlatString`.
  - **Known departures from walk, each with a row:**
    - `println` of a number or boolean (R-1098, repair rule open);
    - a reduction over a zip of two lists, and `=` of two empty lists (R-1137);
    - `Vector` `+` and `-` (filed at R-643, cause untraced), and `copy` (R-1138);
    - a failing `assert` with a message (R-1140);
    - `s[2:]` (R-1149);
    - a radix-numeral array literal at a declared `RR64` array type, which the checker refuses (R-1151).
  - **R-995 (latent):** a built-in type carried by a hand-written class has two run-time names, with RTTI and descriptors disagreeing, though no program shows it yet.
  - **F-408:** a call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM.
  - **History:** an earlier hand-made rehearsal met the switch-over's walls one behind another.
- **Conditions:** One library. Each departure stands until its row is fixed.
- **Consequence:** A one-library run test must avoid the listed constructs. If you change a class that `src-one` also holds, change both copies (the skill says this too). Walls can hide behind one another, so passing one does not mean the next is clear.
- **Evidence:** Nine tests in `one_library_tests/` (`OneLibraryComponents`, `RunHello`, `CatchHelperRaises`, `RunStringEquality`, `VarargsArguments`, `RangeReduction`, `Arr`, `RunGenericAsString`, `RunHelperRaiseSingleton`). Code: `NamingCzar.java`, `Library/FlatString.fss`. Reports `rung-first-run-one-library`, `rung-one-library-run-walls` with its `SKEPTIC.md`, and `switch-rehearsal.md` §2 and §6.
- **Could not resolve:**
  - "The seven number types need no class of the second set, since their payload classes over `FValue` serve the object classes for either library": this seems to contradict the list above, which puts `FValue` in the second set. I cannot tell whether it means "need no class of their own in the second set" or something else. Unclear wording.
  - "which the rung's skeptic saw die in the same closure": "skeptic" is a project role that I lack (I guess a reviewing agent). "the same closure" presumably means the zip reduction's closure. Readable, but jargon.
  - "A built-in type that a hand-written class carries, other than an object over a payload class, has two names at run time …": dense. I followed it only roughly: RTTI names the trait's interface, while method descriptors name the Java class. I cannot tell which types this covers (`JavaString`? arrays?).
  - "A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM": I cannot tell whether this is a departure, a fix, or a guarantee. "In every JVM" suggests it once varied between JVMs, but the entry does not say so.

## F-410 Against the one library, the compiled run time answers `asString` by the object's own method

- **Established:** Under the one library, `asString` in a generic body and in the report of an uncaught exception call the object's own `asString`, typed at the library's `String`.
  - The second set's `FValue.asString` is typed at `fortress.FortressLibrary.String`, through an interface `String` added to the stub traits in `src-one/fortress/FortressLibrary.java`. So a generic call on a payload class runs the object's getter.
  - `FValue.toString` uses `asFlatString` for a string value such as a `CatString`.
  - `FException` computes the report's text only when the report first asks for it, never at the throw. Outside the task pool it does so in a root task of its own.
- **Conditions:** One library, compiled path.
- **Consequence:** Generic `asString` and the reports of uncaught exceptions work under the one library. A thrown exception's `asString` does not run at the throw.
- **Evidence:** Tests `one_library_tests/OneLibraryRunGenericAsString.test`, `OneLibraryUncaughtRaise.test`, `OneLibraryUncaughtLongFail.test`, `OneLibraryUncaughtAsStringFails.test`, `OneLibraryThrowRunsNoAsString.test`. Reports `rung-one-library-run-time-names` (items 1–2) and its `SKEPTIC.md`.
- **Could not resolve:**
  - The entry conflicts with the skill. `compiler.md`, "What the compiled path cannot compile yet", still lists `u.asString` in a generic body ('NoSuchMethodError', R-1101) and an uncaught exception reported as 'Bogus value from FValue.asString()' (R-1102) as current failures under the one library. A worker cannot tell which is current. Not a wording problem in the entry, but it blocks acting on it.
  - "stub traits": a term I lack. I read it as the Java interfaces that stand in for library traits.

## F-97 The gate's step 7 runs the interpreter's suite on the compiled path

- **Established:** Gate step 7 compiles and runs each program listed in `compile-ladder/gate/suite-compiled.tsv` under its listed library. It judges each by the program's own pass/fail, never against an earlier run (P-103). It also tries every `ProjectFortress/tests/` program that the batch added or changed, under both libraries. A listed program that fails is red unless a rung declared it leaving (`expectedMoves`). A tried program that passes joins the list. MicroGPT's eighteen components are not in step 7. At climb batch 35b, the last gate that measured them, all 18 stopped at disambiguation under the prelude on undeclared types such as `Array`.
- **Conditions:** The microGPT result is from batch 35b, under the prelude only.
- **Consequence:** Changed walk tests are automatically tried on the compiled path. Declare any expected leavers. MicroGPT's compiled state is not tracked by the gate.
- **Evidence:** Reading the tool. `coordinator/tools/suite-compiled/README.md`. `climb-batch-35b/gate/ladder/microgpt-phase.md`.
- **Could not resolve:** "MicroGPT's eighteen components": not explained. The skill describes two programs with a quick check each, and F-58 names four flat files and four APL files. I cannot tell which 18 are meant. Minor.

## F-109 The compiler refuses `CoercionRedispatchRungC.fss` and `expTest.fss` against its prelude

- **Established:** Two gated walk tests cannot compile against the compiler's prelude. `CoercionRedispatchRungC.fss` writes `SUM[\ZZ32\]`, and the prelude's `SUM` takes no static argument. `expTest.fss` uses `QQ`'s getter `asRR64`, which the prelude declares only on `ZZ32` and `NN32`, as a method. Walk needs both spellings. Under the one library both are in step 7's list.
- **Conditions:** Prelude only.
- **Consequence:** Do not change these tests to suit the prelude. They pass on the compiled path under the one library.
- **Evidence:** Observed in ladder runs. `compile-ladder/rung-flat-tower/REPORT.md` §15 (which uses the old getter name `asFloat`).
- **Could not resolve:**
  - "an approved test line": I take it that the curator approved the line, so it must not be changed. Unclear wording.
  - "the rung's ladder runs": "ladder runs" is undefined. Presumably runs of the compiled ladder in the flat-tower rung.

## F-117 A compiled mutable variable's cell holds the top type; arrow- and tuple-typed `var`s work

- **Established:** The compiled cell of a mutable variable holds `fortress.AnyType.Any`, not `FValue`, because compiled closures are not `FValue`s (a worker's choice). A tuple-typed `var` stores and reads back a tuple, cast to the boxed tuple class on read (`VarCodeGen`, `castCellValue`). An arrow-typed `var` worked in probes that were not kept.
- **Conditions:** Compiled path.
- **Consequence:** A worker can use tuple-typed `var`s. An arrow-typed `var` is untested, despite the title.
- **Evidence:** Tests `compiler_tests/AtomicTopLevel*Var`, `MutableTopLevelVarInLoop`, `TupleLocalVarCompiled`. Probes printing `f(1) = 3`. Reports `repair-r1-atomic-static` (§1, §4, "The recorded failure") and `rung-codegen-runtime-small-defects` §1.
- **Could not resolve:** Nothing in the wording. Note that the title says an arrow-typed `var` "compiles and runs", but the body admits no test.

## F-373 The compiled path runs `label` and `exit`

- **Established:**
  - **Mechanism:** On the compiled path, `exit` throws a `LabelExit` that names one specific evaluation of its `label` block. `CodeGen.forLabel` makes a fresh target per evaluation and catches exits naming it. `forExit` throws `LabelExit.of(value, target)`. Closures and tasks capture the target like any immutable variable.
  - **Parallel arms:** a group of forked arms joins its forked arms before the exit passes. At four threads, every forked iteration of a parallel `for` finishes or exits, and the label's value is the first arm's exit in order. At one thread, later iterations do not run.
  - **Exits and `catch`:** no `catch` takes an exit. An exit out of `atomic` commits (F-401). The one library's `Indexed.indexOf` compiles as written.
  - **Where the paths differ (the specification settles neither):**
    - an exit from a recursive re-evaluation leaves the evaluation in which its function was made (R-1042);
    - an exit after its label completed is an uncaught `LabelExit` that ends the program (R-1041).
  - **Walk:** a `catch Exception` takes an exit under walk, which the specification does not allow (R-1040).
  - **Limits:**
    - a `finally` on the exit's path does not run (R-890);
    - a label block as a later call argument fails verification (R-322);
    - a label block whose value joins a numeral and a number stops the code generator (R-340, contrary to P-50).
- **Conditions:** Compiled path, except where walk is named.
- **Consequence:** A worker can use `label`/`exit` in compiled code, avoiding the three limits. Assert neither path's answer for R-1041 and R-1042.
- **Evidence:** Test `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`. `runtimeSystem/LabelExit.java`. `rung-label-exit/REPORT.md`.
- **Could not resolve:** "the label's value is the exit of the first arm in the arms' order": minor ambiguity. I read it as the value of the first arm, in order, that exits.

## F-374 A compiled object's `var` field lives in a cell that the object holds

- **Established:** On the compiled path, an object's `var` field or `var` value parameter is a `MutableFValue` cell in a `public final` JVM field, made by the constructor. Every read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, using the same code as a top-level `var`. Loop bodies and closures in methods capture the cell. Fields without `var` hold their value directly, with no check. This was the batch planner's default (choice A1 of `CLIMB-BATCH-31.md`).
- **Conditions:** Compiled path. A `value` object with a `var` field is forbidden by the specification but not refused, and two built alike are not `===` (R-112).
- **Consequence:**
  - `atomic` tracks `var` fields.
  - Every `var`-field access pays the transaction check, even outside `atomic` (R-641).
  - Changes to the transaction's variable code reach fields automatically.
  - A new kind of nested context must capture a `var` field's cell as it does a top-level `var`'s.
  - Give value objects no `var` fields.
- **Evidence:** Tests `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`. `rung-atomic-expr-field/REPORT.md` ("What changed and why", "The bytecode").
- **Could not resolve:** Nothing blocking. "the batch planner's default, choice A1" is project jargon. I read it as "no curator decision; the planner's default option was taken".

## F-401 An exit out of an `atomic` block commits its transaction and keeps its writes, on both paths

- **Established:**
  - **Both paths:** leaving an `atomic` block by `exit` commits the block's transaction and keeps its writes. Compiled, `BaseTask.leaveTransaction` commits on a `LabelExit`; walk's `FortressTaskRunner.doItOnce` commits on a `LabelException`, each as at a normal end.
  - **Failures and nesting:** a failed commit reruns the block. Any other exception discards the writes. A nested block's commit hands its writes to the outer one, which stores them on the same exit.
  - **Late exits:** neither path tells a late exit (one to a completed label block) from a normal one, so late exits also commit (R-1041).
  - **Walk's `tryatomic`:** a `tryatomic` not inside an `atomic` runs the same `doItOnce`. An exit passes with writes kept, and an exception passes with writes discarded.
  - **The specification:** it allows exiting out of an atomic block.
- **Conditions:** Both paths for `atomic`. Walk only for `tryatomic`.
- **Consequence:** A program may `exit` out of `atomic` and rely on its writes being kept. Do not rely on a late exit's behaviour (R-1041).
- **Evidence:** `Specification/basic/expressions/atomic.tex`. Walk's `tryatomic` case in `interpreter/evaluator/Evaluator.java`. Tests `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`, `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`. Reports `rung-exit-out-of-atomic`, `rung-walk-tryatomic-rethrow`.
- **Could not resolve:**
  - Whether `tryatomic` compiles on the compiled path at all: not stated. A limit, not a wording problem.
  - "So a program may exit out of an atomic block": the "So" makes the permission sound derived from the implementation. I read it as what the cited specification section allows.
