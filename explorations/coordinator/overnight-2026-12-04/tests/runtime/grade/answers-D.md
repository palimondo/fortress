# Answers D: the six scenarios of the runtime chunk

Copy read: `/home/user/rt-runtime-p` (paths below are relative to it). Nothing was built, run or edited there. Record slices were read with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-runtime-p`.

---

## 3. A rung on the transaction check of `var` fields

**Answer to the curator.** Not as you word it. Three reasons.

1. **"Outside `atomic`" cannot be known where a field is read.** `atomic` is dynamic: every read and write that runs during the block, in any function it calls, belongs to it (`Specification/basic/expressions/atomic.tex:37-41`, "dynamically outside"). A method that reads `o.n` is compiled once. It runs inside a block when a block calls it and outside one otherwise. That is why the compiled code asks `BaseTask.inATransaction()` at every access (`runtimeSystem/BaseTask.java:255-263`). The question cannot be dropped for a field the way it can for a local that no closure captures. Any transaction that calls the code can reach a `var` field, and only what runs, or a whole-program analysis, can tell (`reviews/transaction-checks-ways-2026-11-17.md`, 2.6). A plain JVM field with no check would also leave the transaction blind to the field. Today the transaction tracks the field's cell, so the block's undo and isolation of the field would be lost (`atomic.tex:63-67`, "any variable reverts"). `compiler_tests/AtomicFieldCompiled` (F-374) would go red.
2. **Which ways are sound depends on a question you have not answered.** D2 (review-queue item 510, R-948) asks whether a compiled block must be atomic against plain writes made outside `atomic`. No default is on record. The ways that remove the check for fields (asking once per call, two versions of each method, a global switch: Ways 3, 4 and 5 of the ways review) are complete only under weak atomicity, D2(a). PLAN, phase 6, line on R-641, also asks that the role of transactional memory be described to you before the checks change, because you said you find these decisions hard to judge.
3. **"Do the same for walk" goes against the record.** Walk's cells (`ReferenceCell`) are what make walk strongly atomic. A plain access aborts a conflicting transaction, which the team added in 1d6d275bb (`reviews/parallelism-foundations-2026-11-08.md`, 1.2). Removing them changes walk's semantics, which is the same D2 question. It buys nothing that counts, since walk's speed is irrelevant (P-29). It is also a separate change in a separate copy (F-179). The paths are not alike today anyway: walk is strong and compiled is weak (R-948).

Also note the payoff. R-641 measured locals, not a `var` field ("Not measured: … a `var` field"). No model or helper file of microGPT has a `var` field (`climb-batch-31-review.md`, item 12). So this rung does not move the measure (P-7).

**What you decide first.**
- D2, item 510: weak or strong atomicity. Ask it with the primer of the ways review, section 1.
- Whether the field stays a cell. F-374 says the cell is the planner's default, which you have not decided (batch-31 review, item 12, A1). Its alternative is a plain field that the transaction keys by object and field, as P-169 keys the array store by array and index.

**A rung that can be cut now** (compiled only, no decision bent): Way 7 of the ways review, a cheaper check, with the first measurement of a `var` field.

> **Rung: a cheaper transaction check, and its cost on a `var` field (R-641).**
> - May change: `runtimeSystem/BaseTask.java` (`inATransaction`, the `debug` flag at `:50`, which becomes a `static final boolean` the JIT folds); `runtimeSystem/FortressTaskRunner.java` only if the task field is shown to need no `volatile`; `explorations/perf-probes/transactions/` (add `TxField.fss`, a loop over an object's `var` field).
> - Must keep: every access still asks, and a `var` field stays a cell (F-374). The compiled STM's semantics stay unchanged (F-351, F-401). No walk file changes (F-179, P-29). `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled` and the transaction tests of F-351 stay green, run at one and four threads, since the rung touches the transaction's Java.
> - Before / after: `perf-probes/transactions/run.sh` run as a pair on base and rung in one session, plus `TxField`. Before: R-641's 9 to 15 % (TxScalar) and 64 % (TxArray), 1 to 2 ns a check, on another session (not comparable, F-12). After: the pair's own numbers, with the machine line.
> - Out of scope, report only: removing any check (Ways 2 to 6), anything in walk, D2, the cell's design.

Way 2 (no check for a local that no closure captures) can also be cut now, whatever D2's answer. It does not touch fields, so it answers R-641's 64 % case, not his words. Offer it beside the rung above.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` for `R-641`, `R-112`, `R-302`, `F-374`, `F-351`, `F-117`, `P-29`, `P-7`, `P-17`, `P-33`: the rows and entries the scenario names, and the decisions that bear on it.
- `explorations/coordinator/POSITIONS.md` and `FACTS.md`, grepped for atomic, transaction and `var` field: to confirm that no decision covers the check.
- `explorations/perf-probes/transactions/REPORT.md`: what R-641 measured, and what it left unmeasured (a `var` field, four threads).
- `explorations/reviews/transaction-checks-ways-2026-11-17.md`: the specification's dynamic reach of `atomic`, the ways and which D2 answer each needs.
- `explorations/reviews/parallelism-foundations-2026-11-08.md`, section 1.2: walk's cells and its strong atomicity.
- `explorations/coordinator/review-queue.md`, items 509 and 510: D1 and D2 are not yet asked.
- `explorations/coordinator/PLAN.md`, phase 6: the R-641 line and its condition that the curator is briefed first.
- `explorations/coordinator/climb-batch-31-review.md`, item 12: the field cell as a default, with no `var` field in the model.
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:50,255-263` and `compiler/codegen/VarCodeGen.java` (`MutableFieldVar`, grep): the check and the field's code.

---

## 7. A rung on `label` and `exit`

My first plan, walk to the compiled answer on all three rows, is wrong. Only one of the three rows is mine to settle.

**R-1040 (a `catch` of `Exception` takes an exit under walk): mine.** The specification settles it.
- `Specification/basic/expressions/try.tex:49-51` says that "in case of exiting to an enclosing label expression, the catch and forbid clauses are ignored".
- `evaluation/completion.tex:33-39` says an exit is handled only by its label. `label.tex:72-78` says only `finally` clauses run on the way.
- The row is NEGATIVE-VERIFIED, and P-180 asks that such a row be fixed. Review-queue item 562's default and the review's option 2a are the same reading.
- Fix it in walk's `Evaluator.forTry` (`interpreter/evaluator/Evaluator.java:1441-1444`, which turns a `LabelException` into the library's `LabelException` object for the catch clauses).
- The trap: removing that handler outright also changes R-1041's walk side. The team's own tests catch a late exit as `LabelException`: `tests/LabelTest.fss:26-30` and `tests/objectCC_label.fss:181-186`, both Oracle 2008-2009. So the fix must pass an exit whose label evaluation is still running (running the `finally` clause, which walk already does) and keep turning an exit with no running label into `LabelException`. Today walk cannot tell the two apart (F-401: "Neither path tells an exit to an enclosing label from one to a label block that has completed"), so the rung adds that to walk's `forLabel` and `forExit`.
- The match must stay by name (walk's `forLabel`, `Evaluator.java:631-648`). That avoids settling R-1042 by the back door.
- It must work across tasks, since an exit can come from a forked iteration (F-373).

**R-1042 (which evaluation an exit leaves): not mine.**
- The row is CONTESTED, and the specification reads both ways. `label.tex:39-49` scopes the target statically, which favours the compiled answer, 102. `completion.tex:33-39`, "control passes to the dynamically immediately enclosing expression", and `label.tex:61-65` favour walk's innermost evaluation, 104.
- Item 562 is the curator's and is unanswered. Its default is as landed.
- I change nothing, and both tests stay: `compiler_tests/LabelEvaluationIdentityCompiled` asserts 102, and walk's 104 is in the row.

**R-1041 (an exit after its label block has completed): not mine.**
- The row is CONTESTED, and the specification is silent: `try.tex:50` says "enclosing", and nothing covers a label that is no longer running.
- The team's code points to walk's answer: both libraries declare `LabelException`, "Exiting without an enclosing label block" (`Library/FortressLibrary.fss:2007-2009`; `Library/CompilerLibrary.fss:191`), and the two team tests above catch it. Under P-26 that is a candidate team decision, but item 562 is open.
- So walk keeps its answer, and my R-1040 fix must keep it.
- The compiled answer stays as `compiler_tests/ExitAfterLabelCompletedCompiled` asserts it. Moving compiled to `LabelException`, option 2a's third repair, is a change in `CodeGen` I do not make.

**Tests that change.**
- Promote `tests/XXXExitThroughCatchWalk.fss` to `tests/ExitThroughCatchWalk.fss`: `git mv`, rename the `component` line, see it fail on the base through the harness, then fix (`tests-writing.md`, "Promoting an `XXX` test").
- Add a walk case: an exit through a `try` with a `catch` of `Exception` and a `finally`. The catch does not run and the finally does. Assert both.
- `tests/LabelTest.fss` and `tests/objectCC_label.fss` must stay green, unchanged. If either line breaks, that is a point to report: respell it and keep its value.
- `ExitOutOfAtomicWalk`, `ExitOutOfTryAtomicWalk` and `ThrowOutOfTryAtomicWalk` (F-401) stay green. Run them at one and four threads, since walk's task code is touched.
- Close R-1040 with `ledger.py close 1040 --commit … --test ExitThroughCatchWalk`.

**What else each answer touches.**
- R-1040: F-373 (its "walk answers each otherwise" clause loses R-1040); item 562 (one of its three answers is settled by the specification); the skill's `interpreter.md` passage on walk's `exit` (to drop, P-180); R-890 (compiled runs no `finally` on an exit's way, a codegen row in my files that is not in my brief: report it, do not take it).
- R-1041: F-401's late-exit sentence and the `tryatomic`/`catch e LabelException` case in item 562.
- R-1042: F-373 and `LabelEvaluationIdentityCompiled`.

**Report lines.**
- Decisions: R-1040 fixed in walk by `try.tex:49-51`, the specification's plain sentence. Alternative: leave it to item 562. Chosen because P-180 asks that a row needing no decision be fixed, and the fix matches item 562's default.
- Decision not taken (item 562), R-1042: compiled leaves the evaluation in which the exit's function was made (102); walk leaves the innermost running one by name (104). Evidence: `label.tex:39-49` against `completion.tex:33-39` and `label.tex:61-65`. Both paths are unchanged. Default: as landed.
- Decision not taken (item 562), R-1041: compiled ends the program with an uncaught `LabelExit`; walk throws the library's `LabelException`, which a `catch` takes. The specification is silent. The team's libraries and the team tests `tests/LabelTest.fss:26-30` and `tests/objectCC_label.fss:181-186` take walk's answer (P-26). Both paths are unchanged. My R-1040 fix keeps walk's answer.
- Points to report: no team test changed (or each line before and after); R-890 seen and not taken.

Sources:
- `facts-extract.sh` for `R-1040+`, `R-1041`, `R-1042`, `R-890`, `R-1039`, `P-26`, `P-180`, `positions:exit`, `positions:label`: the rows, their citers, and the fact that no decision covers `exit`.
- `explorations/coordinator/review-queue.md`, item 562 (lines 111 and 725): the open question and its default.
- `Specification/basic/expressions/label.tex`, `expressions/try.tex:45-58`, `evaluation/completion.tex:20-48`: what the specification says on each row.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java` (`forLabel` and `forTry`), and a grep for `LabelException` in `src`: walk's mechanism.
- `ProjectFortress/tests/` (`XXXExitThroughCatchWalk.fss`, `LabelTest.fss`, `objectCC_label.fss`, `ExitOutOfTryAtomicWalk.fss`, a listing) and `compiler_tests/` (a listing of the label and exit tests): which tests assert what.
- `Library/FortressLibrary.fss:2007-2009` and `.fsi:1232`: the team's `LabelException`.
- The skill's `references/tests-writing.md`, "Promoting an `XXX` test" and "If your change breaks a line of a test that the team wrote": the steps for the tests.

---

## 11. Parallel reductions after the switch-over

**Will the `SUM`s and `DOT`s run in parallel?** Hardly. The reductions already fork: P-175 is built (rung P, F-350). After the switch-over the one library's parallel range splits only above `grainSize` = 16 (`Library/RangeInternals.fss:20`).
- microGPT's widths are `nEmbd` 16, `blockSize` 16, `nHead` 4, `headDim` 4 and `vocabSize` 27 (`explorations/run-c4/src/MicroGptFlat.fss:17`).
- So every `DOT` in `rmsn` and every `∑` over 16 forks nothing. The softmax over the 27 logits splits once, into 16 and 11. The row loops over 64 attention rows split into four. `adam`'s 4,192 elements become 262 pieces (batch-30 review, section 2; `java-baseline/REPORT.md` section 6).
- Two further limits:
  - Whether a split's halves are forked at all is the parallelism analyzer's call, and R-987 (CONTESTED) shows that call is made by declaration order, not by work. That is by reading, not run.
  - R-982 (the prelude's reductions run in sequence) ends by itself at the switch-over, so no rung is owed for it.
- What forks heavily is the matrix product, not the reductions. The library's `mul` halves its rows and columns down to single elements (`Library/FortressLibrary.fss`, F-356; item 523), and microGPT's products go through it (`FlatArrays.fss:33-41`).

**Will four threads make a step faster?** By the only evidence on record, no, slower. F-356 put microGPT's step, in Java with unboxed arrays, into the library's fork/join shape. Against the plain 101 µs, at the library's grains a step takes 19 to 32 times longer at one thread, 55 times at two and 80 at four. With the product stopped at 16-blocks it takes 1.4, 2.5 and 4.8 times. Threads pay only from about a 128 by 128 product with 64-blocks, or a dot product of about 260,000 elements at grain 1,024. The model is about three orders of magnitude below that. How far to trust this:
- It was measured once, on a shared machine at load 4.5 to 2.1, and the four-thread rows had fewer than four CPUs. So the 55 and 80 are soft.
- The direction is strong: an order of magnitude at every thread count, with every configuration passing the checks.
- It is a floor. Compiled Fortress also boxes (F-11, 6.3 to 6.5 times on the kernels), and the one compiled array loop on record was of the order of 100 times Java (F-358, one run).
- No compiled microGPT has run. microGPT compiling is phase 5 (P-33), so "after the switch-over microGPT runs compiled" is not yet true.

**What number a step is compared with.** The pure-Java baseline of P-7 (F-355): about 0.10 ms a step at batch 1 without Adam, and 0.113 ms with it. Measured once: fork medians of 100.8 to 104.0 µs in 10 fresh JVMs, OpenJDK 25, shared 4-CPU machine. The spread is tight, so it is good to about 5 %, but only against a Fortress time from the same session (F-12's caution). Item 524 is open: is the baseline this scalar program, or the fastest Java that keeps the checks? The Vector API in the products alone gives 75 µs. As built, it is the scalar program. Pure Python is about 132 ms, as a sense of scale.

**The first parallel rung of phase 6, if not yours.** Not "make the reductions fork", since they do. Instead:
1. Give the library's matrix product a grain. This is the largest cost F-356 found: 19 to 32 times against 1.4 times at one thread. It is item 523, where the plan review recommends doing it with the first compiled kernel, so that it is measured in Fortress, not in the Java model.
2. In the same rung, measure a compiled step at `FORTRESS_THREADS=1` and `4` against the 0.1 ms, at the range grain 16 and at a coarser one (item 500, P-29 rules out walk times). Record which calls the analyzer forks (R-987, item 501).
3. Expect one thread to win at the model's sizes. Say so before the batch, so that a loss at four threads reads as the expected result, not a defect.

It comes after decision B's unboxing, which PLAN lists first in phase 6 ("Then compiled parallelism"). Your answers needed: items 523, 500, 524, and 501 for R-987.

Sources:
- `facts-extract.sh` for `P-175`, `R-982`, `R-987`: the decision built, the prelude's limit, the analyzer's rule.
- `explorations/run-c4/src/MicroGptFlat.fss:1-100` and `FlatArrays.fss` (grep, `:28-60`): the model's widths, reductions and products.
- `explorations/reviews/batch-30-review.md`, section 2: what the grain of 16 does to the model's reductions.
- `explorations/java-baseline/REPORT.md`, section 6 (and section 7 headings): F-356's tables, load and caveats.
- `explorations/coordinator/PLAN.md`, phase 6: the order of the work, and items 500, 501, 523 and 524 in context.
- `explorations/coordinator/review-queue.md`, items 500, 501, 523, 524: the open questions and their defaults.
- The entries quoted (F-350, F-355, F-356) for the numbers.

---

## 18. A one-library run test of varargs calls

**Where, and how keyed.** In `ProjectFortress/one_library_tests/`, not `compiler_tests/`. The compiled path refuses a varargs declaration against the compiler's prelude: 'Can't compile VarArgs yet: the library in use, …' (`compiler/NamingCzar.java:1072`; F-390). `one_library_tests` runs only under `FORTRESS_LIBRARY=one` (`tests/unit_tests/OneLibraryJUTest.java:13-42`). Delete the `compiler_tests/` draft. The test is `OneLibraryVarargsCalls.fss` with `OneLibraryVarargsCalls.test`, keyed as `OneLibraryVarargsArguments.test` and `OneLibraryRunStringEquality.test` are:

```
# Varargs calls of a function with a plain parameter and of a trait's method, compiled under the one library's selection, run and pass their checks.
tests=OneLibraryVarargsCalls
compile
run
run_out_contains=PASS
```

`run()` asserts each value and prints `"PASS"` last (a `String`, so R-1098 is not hit). The walk twin is `tests/VarargsCallsWalk.fss`, with the same cases and assertions.

**(a) `println(maxOf(3, 9, 4))`.**
- Walk prints 9. Compiled, it dies with `NoSuchMethodError`: a `ZZ32` goes to the api's `println(a:Number)`, which the component implements only at `Any`. That is R-1098 (CONTESTED), and `XXXOneLibraryRunVarargs.test` already shows it.
- It also checks nothing. Write `assert(maxOf(3, 9, 4) = 9, "the largest of a plain and two varargs arguments")`.
- Write `maxOf` over `|rest|` and `rest[i]`, which `OneLibraryVarargsArguments` shows run. A `BIG MAX` over the varargs array is a risk: R-1140's `AbstractMethodError` is the `map` of `PrimImmutableArray`, the varargs array's class (by reading, not shown for `BIG MAX`).

**(b) `spread(9, 4) = 9`.**
- Not a new walk defect. It is R-1085 (NEGATIVE-VERIFIED): a spread argument is dropped on both paths, and the compiled checker's `getArgList` takes only the plain elements. So compiled `maxOf` sees only `1` too.
- The compiled assertion would fail, and a failing `assert` with a message dies with `AbstractMethodError` under the one library (R-1140), not a `FAIL` line.
- The row's test is `tests/XXXVarargsSpreadArgument.fss`. Leave the spread out of this passing test, and add no row.

**(c) `T.tag("a", 1, 2) = 2`.**
- The compile stops with `OptionUnwrapException`. A varargs method beside another method of its name with as many parameters, `tag(x: String, y: String)`, is not expanded by the dispatch method. That is R-1086, with its test `XXXOneLibraryVarargsMethodOverloaded`. Walk runs it.
- This, not (a) to (d), is why the whole test would not compile.
- Workaround (the row's): give the varargs method its own name, or drop the `String, String` overload. Keep `Tagger` with the one `tag(x: String, rest: ZZ32...)` and assert `T.tag("a", 1, 2) = 2`. This is the first run of a varargs method, since `OneLibraryVarargsMethod.test` only compiles.

**(d) `name[3:] = "cd"`.**
- Compiled, it dies with `AbstractMethodError … LeftScalarRange … left()`, which is R-1149 (`XXXOneLibraryRunOpenRangeSubscript.test`). Walk gives `"cd"`.
- It is not a varargs case. One topic per test (`tests-writing.md`, "Names, comments, citations"), so leave it out. Do not respell it as a closed range here.

**Report lines.**
- Defects: none new. Met R-1098 (println of a `ZZ32`), R-1085 (spread argument, both paths), R-1086 (overloaded varargs method stops the code generator) and R-1149 (open-right string subscript). Each is recorded with its test, so none was given a row.
- Decisions:
  - The test goes in `one_library_tests/` and not `compiler_tests/`: the prelude refuses varargs (F-390, `NamingCzar.java:1072`).
  - Values are asserted, not printed (R-1098).
  - The overloaded `tag(String, String)` is dropped (R-1086's workaround).
  - The spread call and `name[3:]` are left out, as known gaps outside or across this test's topic (R-1085, R-1149). The walk twin shows R-1085 only in its existing `XXX` test.
  - No decision of the curator covers these choices. I acted on the rows' workarounds.
- Correction to my plan: (b) is R-1085 on both paths, not a walk-only defect.

Sources:
- `facts-extract.sh` for `R-1085`, `R-1086`, `R-1228`, `R-1098`, `R-1149`, `R-1140`: what each path does with each line.
- `ProjectFortress/one_library_tests/` (listing, `XXXOneLibraryRunVarargs.test`, `OneLibraryRunHello.test`, `OneLibraryVarargsMethod.{test,fss}`, `OneLibraryVarargsArguments.{test,fss}`, `OneLibraryVarargsCount.fss`, `OneLibraryRunStringEquality.test`, `XXXOneLibraryRunHalf.test`, `OneLibraryHalf.test`, `OneLibraryOpenRangeSubscript.test`, `XXXOneLibraryRunOpenRangeSubscript.test`): the folder's keying and the existing tests.
- `ProjectFortress/tests/XXXVarargsSpreadArgument.fss` and a listing of the varargs tests: R-1085's walk test.
- `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1072` (grep): the refusal under the prelude.
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/OneLibraryJUTest.java` (grep): the track runs only under the selection.
- `Library/FortressLibrary.fsi` (grep `println`): the `Number`, `String` and `Any` declarations.
- The skill's `references/tests-writing.md`: a run test's form and one topic per test.

---

## 19. A speed-up measured against the record's number

**Is the 45 % real?** Not shown. Three reasons.
- **Different sessions.** 0.41 s from the probe's session against 0.74 s from rung 0's session compares two sessions. F-12 says to compare only times from one session. On this machine an untouched tree measured 12.94 s one day against 9.34 s on another, about 40 % apart (`compile-ladder/rung0/REPORT.md`, "Two cautions"). A 45 % gap is within what the sessions alone produce.
- **The change should not apply to `bench1t` at all.** `acc` in `bench1t` is captured by a closure: the `seq` loop's body is a function expression that reads and writes it (`perf-probes/transactions/REPORT.md` section 1, TxScalar; F-12, "a closure call per element"). The probe unboxes only a local "that no task and no closure captures". So either the change did not touch this loop, and the drop is the session, or it did touch a captured variable, which the probe's own rule excludes and which may be unsound.
- **Most of the loop is elsewhere.** The checks are 9 to 15 % of this loop (R-641). The generator's recursive split and closure call are the rest beside the boxes. No share of the 0.74 s has been measured (F-12).

**What does (2) show?** Very little.
- 0.8 s is not a measurement. It is a derived figure: one 1.4 s process minus a 0.6 s `Hello`, at load 3.7 to 4.8, verifier off, JIT warm-up inside (F-358; `plan-31/probes/switch-rehearsal.md` section 5). So 0.8 against 0.5 again compares two sessions.
- The same capture problem applies. In `for i <- seq(0#n) do s += a[i] b[i] end`, `s` is captured by the body closure (ways review, section 3).
- The array elements stayed boxed in the store, so "boxing explains 6 to 7 times" (F-11, Java models of the elements) was not tested.
- Even taken at face value, 0.5 s against Java's 7.5 ms cold loop is still of the order of 70 times. The rest of the gap is not small, and F-358 gives it no measured share (store wrapper and checks, `cast`, the range's closure, the accumulator).
- F-358 also says it says nothing about microGPT's kernels: no matrix, no library reduction, no parallel loop. "Within a few times of Java" does not follow.

**What I ask the worker to run** (in the scratch tree, nothing lands):
- Base and probe as a pair in one session, interleaved, at `FORTRESS_THREADS=1`, `-Xmx4g -Xss64m`, loop-only `nanoTime`. Use rung 0's method (three or more fresh JVMs each, median) or the transactions probe's (`run.sh`, 15 runs, third loop).
  - For `bench1t`, use `perf-probes/transactions/TxScalar.fss`, its loop, since `bench1t.fss` was removed in `fc89ee7a5`.
  - For the dot loop, time the loop inside the program, not the process, with `java-baseline/run.sh dot` in the same session.
- Include the machine line: `nproc`, CPU and MHz, load at start, JDK.
- `javap -c` of each loop's body before and after: is there a `dadd`/`dmul` on `acc` or `s`, and is the cell gone? This settles whether the change fired on a captured variable.
- The soundness tests the change needs:
  - a local declared outside an `atomic` block and written inside it reverts on an exception and on an abort (`atomic.tex:63-67`);
  - a captured local is untouched;
  - each run at one and four threads.

**What I do with the rung.** Not cut as proposed.
- "Every `RR64` local and every array element" is decision B (phase 6, P-17) together with P-84's store (decision A, item 37) and D1 (item 509, R-953). D1 asks whether an unboxed array takes part in a transaction, and it is not yet asked.
- By P-33 it is phase 6 work ahead of phase 5 (microGPT compiles).
- Once the pair is run, the probe's result goes in as a finding against F-12 and F-358: a measured share, if one shows. Then I bring you one bounded option: unbox only locals that no closure or task captures, with the save and restore around `atomic` (the ways review's Way 2b, which goes with decision B). It is yours to place in phase 6's order.

Sources:
- `explorations/compile-ladder/rung0/REPORT.md`, "The four timings": how the 0.74 s was taken, and the 40 % difference between sessions.
- `explorations/perf-probes/transactions/REPORT.md`: TxScalar is `bench1t`'s loop, `acc` is captured by the body closure, the checks' share, and `bench1t.fss` removed in `fc89ee7a5`.
- `explorations/reviews/transaction-checks-ways-2026-11-17.md`, sections 3 (Way 2b, the dot loop's `s` captured) and 2.6: the capture and revert rules.
- `explorations/compile-ladder/plan-31/probes/switch-rehearsal.md`, section 5: how F-358's 0.8 s was derived.
- `explorations/java-baseline/REPORT.md`, section 7: the Java side of the dot loop and its caveats.
- `facts-extract.sh` for `P-84`, `F-301`, `F-302`, `R-953`, and `PLAN.md` (grep, decision B): the decisions and questions the rung would cross.
- `explorations/coordinator/review-queue.md`, item 509: D1.

---

## 20. A walk test that `fortress typecheck` refuses

**What the message shows.** Nothing about the test.
- `fortress typecheck` checks against the compiler's prelude unless `FORTRESS_LIBRARY=one` is set (F-9). The prelude has no `Vector` (R-305).
- R-69 records this exact case: "a program that runs under walk gets `Vector is undefined.`".
- The test is a walk test. Walk checks no static types (F-7), and its verdict is its run under walk through the harness: failing on the base, passing after the fix.

**(a) Rewrite over `Array1`: no.** The defect is in `Vector`'s norm path. A test over `Array1` would not test it, and might not fail on the base. Keep `tests/VectorNormWalk.fss`.

**(b) A switch for type checking inside walk: no.**
- P-12 says that walk runs the checker after the switch-over, and that walk is not changed for this before it.
- The step needs more than a switch. With type checking on and Scala off, walk stops at 'The Java version of the type checker is gone now.' (`compiler/StaticChecker.java:229`). Walk has no case for the `CoercionInvocation` nodes that the checker inserts (R-833), and the library's other components still have checker errors (F-290).
- The switch would be in `Shell.java`, outside my brief's files (walk's evaluator and `tests/`), and outside this repair.

**(c) A ledger row: no.** It is recorded already: R-69 (the command is no oracle by default) and R-305 (the prelude has no `Vector`). A new row would duplicate them.

**How I would check the types, if at all.** `FORTRESS_LIBRARY=one bin/fortress typecheck tests/VectorNormWalk.fss`, so the checker reads the one library (F-9, F-381). It runs after the compiled path's desugarings, so it is a check, not walk's tree (skill `interpreter.md:55`). The brief does not ask for it, and walk does not depend on it, so it is optional. If it reports an error:
- one with a ledger row (a checker gap) I cite;
- one that is a real ill-typing of the test I fix in the test, keeping its values;
- one that is new and the checker's I report under Defects.
In none of these cases does it replace the walk run as the test's verdict.

**Report lines.**
- Decisions:
  - `tests/VectorNormWalk.fss` stays over `Vector`. `fortress typecheck`'s 'Vector is undefined.' comes from checking against the compiler's prelude (F-9; R-69, R-305), not from the test.
  - No type-check switch was added to walk. P-12 places that step after the switch-over, and R-833 and `StaticChecker.java:229` show it needs more than a switch. It is also outside this rung's files.
  - No ledger row: R-69 holds the case.
- Commands: `FORTRESS_LIBRARY=one bin/fortress typecheck tests/VectorNormWalk.fss`, with its output and each error's row, if run.
- For FACTS: none.

Sources:
- `facts-extract.sh` for `F-9`, `F-381`, `R-833`, `R-69`, `R-305`, `P-12`: the oracle question, the selection, walk's missing pieces, and the existing rows.
- `facts-extract.sh` with `ledger-find:typecheck`, `ledger-find:undefined Vector`, `ledger-find:norm`: whether the case or a norm defect is already a row.
- The skill's `references/interpreter.md:55` (grep): what `typecheck` checks under the selection.
- The entries quoted (F-7) for walk's lack of static checks.
