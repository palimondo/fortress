# Record test, chunk "runtime": answers A

Folder read: `/home/user/rt-runtime-p` (all paths below are relative to it). Tool: `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-runtime-p`. Nothing was built, run or edited.

---

## 3. A rung on the transaction check of `var` fields

**Answer to the curator.** Not as you worded it. Here is why, and what I can cut instead.

1. **"Outside `atomic`" is a question of what is running, not of where the code sits.** The specification makes every read and write inside an `atomic` block atomic, and that includes the methods the block calls ("all reads and all writes which occur as part of this evaluation … with respect to any action performed by any thread which is dynamically outside", `Specification/basic/expressions/atomic.tex:38-41`; the memory model's ordering is by dynamic program order too, `memory-model.tex:281`, `:381-389`). A method such as `reset(x) = do total := x end` has no `atomic` around it in its source. It can still run inside a transaction when `atomic do t.reset(7) end` calls it. The code generator cannot tell, at the field's access, whether any caller holds a transaction. That is why the check is a run-time call, `BaseTask.inATransaction()`, before each access (`compiler/codegen/VarCodeGen.java:330-375`, `MutableFieldVar` at `:208`). If we drop it wherever no `atomic` is written, a field write made from a callee inside an atomic block leaves the transaction. Today's tests do not catch this case: `compiler_tests/AtomicFieldCompiled.fss` writes its fields only inside written `atomic` blocks. So the rung would need a new test for it, and the rung itself would make that test fail.
2. **A plain JVM field cannot take part in a transaction at all.** The compiled transaction tracks a location in two ways only: a `MutableFValue` cell (`TXRead(MutableFValue)`, `TXWrite(MutableFValue, …)`, `runtimeSystem/Transaction.java:211`, `:286`), or a slot of an `Object[]` (`:216-217`, `:292`). Store the field as a plain JVM field and an `atomic` block no longer tracks it, even inside a written `atomic`. That reverses what F-374 built: R-319's fix, under the tests `AtomicFieldCompiled` and `VarFieldCapturedCompiled`. It also breaks the capture of the cell by loop bodies and function expressions (F-374). To make a plain field transactional, the transaction needs a new kind of location for an object's field. Nobody has designed one, or sized what it costs.
3. **The record orders this work: understanding first, then an explanation to you, then any change to the checks.** PLAN, phase 6 (`explorations/coordinator/PLAN.md:133`), says: "What the specification's `atomic` requires of a variable no transaction can reach, and how the code generator leaves those out, is to be understood first, and the role of the transactional memory in the design described to him before the checks change". It records that you have said you have no knowledge of software transactional memory. Two neighbouring questions are open on the queue and bear on the design: weak against strong atomicity with plain writes (review-queue item 510, D2: R-948, R-984), and unboxed array elements in transactions (item 509, D1: R-953).
4. **Walk has no check to drop, and walk's speed decides nothing.** Walk keeps its variables in `ReferenceCell`. Its `getValue` and `assignValue` (`interpreter/env/ReferenceCell.java:123-189`) look up the current transaction and act on both cases at once. Outside a transaction, a read aborts any active writer, and a write aborts the cell's readers and writers. That is why walk shows 0 of 300 torn reads where compiled code shows 2,405 to 2,994 of 3,000 (R-948). "The same for walk" would therefore take away walk's atomicity against plain writes. It would also buy nothing that P-29 lets us count, since walk's timings judge nothing. The two runtimes are separate code (F-179), so a walk change would be a rung of its own.
5. **R-641's cost on a `var` field has never been measured.** The row lists among its gaps "Not measured: four threads, code inside `atomic`, microGPT, a `var` field". The 64 % figure is for mutable *locals* in an array loop (`perf-probes/transactions/REPORT.md`, section 1).

**What can be cut now: a measurement and design probe that changes nothing in the tree.** Its brief, in key lines:
- *Question:* which mutable variables can no transaction reach, by the specification? The probable answer: a local variable that no closure, task or object captures, and that no written `atomic` block in its own method uses. Such a variable can drop the check, because only its own method's code can touch it. A `var` field can be reached from any method, so it is not in that set. Where the check must stay, can it be read once per method body and reused until the next written `atomic` boundary, rather than once per access? The probe must show this keeps the meaning of a callee running inside a caller's transaction.
- *May change:* a scratch tree only, with probe programs under `explorations/perf-probes/`. Nothing lands.
- *Must keep:* `AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled` and the gate's atomic programs green at one and four threads. Add a new probe case: a field written by a method that has no `atomic` of its own, called from inside an `atomic` block under contention, and the same case through a closure.
- *Before and after:* first the measurement R-641 lacks, a loop over `var`-field reads and writes timed by the transactions probe's method (`perf-probes/transactions/run.sh`: a shadow `inATransaction()`, paired fresh JVMs in one session, at one and four threads). Then the candidate scheme on the same pair.
- *Report:* the set of variables the specification exempts, with citations; the measured share; a plain-language account of the transactional memory written for you (PLAN:133).

**What you must decide first:** none of this now. Once the probe is in, you decide:
- whether to change the check at all, after the explanation of the transactional memory that PLAN:133 asks for;
- items 509 and 510, if the change touches plain writes or array elements;
- the field's representation, the cell or another location kind. F-374 says the cell was the planner's default and you have not decided it.

No rung for walk.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` with R-641, R-641+, R-112, R-322, R-948, R-953, F-374, F-179: the rows and entries, and who cites R-641.
- `explorations/perf-probes/transactions/REPORT.md`: what the check costs, what was not measured, and where the check is emitted.
- `explorations/coordinator/POSITIONS.md` (grep "transaction", "atomic"): no position covers the check. P-29 and P-125 noted.
- `explorations/coordinator/PLAN.md:133`: the phase-6 line, understanding and explanation before any change.
- `explorations/coordinator/review-queue.md:690-715`: items 504, 505, 509 and 510 (D1 and D2), open.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:200-375`: `MutableFieldVar` and `MutableStaticBinding`, the dynamic check.
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java` (grep TXRead/TXWrite): the transaction tracks only cells and `Object[]` slots.
- `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java`: walk has no check, and its plain accesses abort the other side.
- `ProjectFortress/compiler_tests/AtomicFieldCompiled.fss`: what the field test covers (written `atomic` only).
- `Specification/basic/expressions/atomic.tex:30-50` and `memory-model.tex` (grep "atomic", "dynamic"): atomicity covers the dynamic extent of the block.

---

## 7. A rung on `label` and `exit`

**My first plan was wrong.** Walk should not copy the compiled path's answer on all three rows. On R-1041 the compiled answer is not even the specification's reading. Here is each row.

**R-1040 (a `catch` of `Exception` takes an exit under walk). The repair is mine.**
- The specification settles it. An exit completes abruptly until its label takes it, and only the `finally` clauses of the `try` expressions in between run (`Specification/basic/expressions/label.tex:53-54`, `:59-65`, `:72-78`).
- The row is `NEGATIVE-VERIFIED`, of class "implementation gap (walk)", and the compiled path already answers this way.
- The repair stays inside walk's evaluator, changes no decision of the curator, and can be undone. So it meets the four conditions in `exploring.md`, and P-180 asks for it.
- The curator still has this question on his list (PLAN item 100, review-queue item 562; the default is "as landed", and the review recommends the specification's reading). I report that, and I give the alternative he could choose instead (2b).
- *Trap:* walk's `forTry` catches every `LabelException` (`interpreter/evaluator/Evaluator.java:1441-1445`). The team's own tests catch an exit as `LabelException` after its label block has completed: `tests/LabelTest.fss:29` and `tests/objectCC_label.fss:184`. These are R-1041's case, and they must stay green.
- So the repair must let a `try` pass only an exit whose label block is still running, and still offer a late exit to the `catch` clauses. Walk cannot tell those two apart today (F-401: "Neither path tells an exit to an enclosing label from one to a label block that has completed").
- If walk cannot tell them apart without giving each label evaluation its own identity, which is R-1042's question, I stop and report. I do not decide R-1042 by the back door.

**R-1042 (which evaluation an exit leaves). Not mine.**
- The row is `CONTESTED` ("Unsettled: which reading stands").
- F-373 says the curator has not decided the compiled answer (fork L1). No POSITIONS entry speaks of `exit` (item 562).
- Static scoping (`label.tex:39-49`) supports the compiled answer. But the row also reads `:59-65` as supporting walk's innermost-evaluation answer.
- I leave walk's `forLabel` (`Evaluator.java:630-645`) and the test `compiler_tests/LabelEvaluationIdentityCompiled.test` unchanged.

**R-1041 (an exit after its block has completed). Not mine, and the plan's direction is wrong.**
- The row is `CONTESTED`, and the specification is silent.
- The team's sources lean towards walk:
  - both libraries declare `LabelException`, "Exiting without an enclosing label block" (`Library/FortressLibrary.fss:2007`, `Library/CompilerLibrary.fss:191`);
  - the team's tests catch it (`LabelTest.fss`, `objectCC_label.fss:184`, whose comment reads "this should throw an exception").
- The review's recommendation 2a would have the *compiled* path throw a catchable `LabelException`.
- Making walk die with an uncaught exit would change two of the team's tests, which is a point to report, and it would take a side on a contested row. It also bears on F-401: a late exit commits the atomic blocks it passes, and that is item 562's batch-35 addendum.
- I leave walk as it is. I do not touch `compiler_tests/ExitAfterLabelCompletedCompiled.test`.

**Tests that change.**
- `tests/XXXExitThroughCatchWalk.fss` is promoted with `git mv` to `tests/ExitThroughCatchWalk.fss`, with its `component` line renamed. It must fail through the harness on the base first, then pass after the fix (tests-writing, "Promoting an `XXX` test").
- I add a case asserting that a late exit is still caught as `LabelException` under walk, in the test that already asserts that kind of case. The team's two tests carry it now, unchanged.
- No compiled test changes.
- Since walk's `try` and `label` are shared by tasks, the checks run at one and four threads.

**What else each answer touches.**
- R-890: a compiled `finally` that does not run on an exit. The specification is clear here, the fix is in the code generator, which is in my files, and item 562 groups it with R-1040. By P-180 I fix it only if I edit `CodeGen.forTry`. Otherwise I report why it stays.
- F-373, F-401: their walk sentences change if R-1040 lands; I hand over the new text.
- `revival-changes.md` and the skill's walk passages if they teach the workaround ("keep the exit out of a `try` that catches `Exception`", R-1040).

**Plan, key lines.**
1. Run `facts-extract` on `positions:label`, R-1040+, R-1041+, R-1042+, R-890 and item 562. Confirm no position has landed since.
2. Promote `XXXExitThroughCatchWalk.fss`. See it red.
3. In walk's `forTry`, let an exit to a running label pass the `catch` clauses, with `finally` still run. Late exits stay catchable.
4. Green: the promoted test, `LabelTest.fss`, `objectCC_label.fss`, `ExitOutOfAtomicWalk.fss`, `ExitOutOfTryAtomicWalk.fss`, `ThrowOutOfTryAtomicWalk.fss`, at one and four threads.
5. Close R-1040 with its commit and test.
6. Leave R-1041 and R-1042 open and unchanged.

**Report lines.**
- *Decisions:* R-1040 repaired under walk to the specification's reading (`label.tex:72-78`). The alternative was walk's reading, 2b of item 562, which the curator may still choose. The repair keeps a late exit catchable as `LabelException`, so the team's `LabelTest.fss` and `objectCC_label.fss` keep their values.
- *Decision not taken:* R-1042. The question: which evaluation does an exit leave when its label block is re-entered inside itself? Sources: the specification (2011), `label.tex:39-49` and `:59-65`; walk's `forLabel` (team code); the compiled `forLabel` (revival, fork L1). Solutions: the compiled reading (walk repaired, compiled tests unchanged) or walk's reading (the `forLabel` and `LabelExit` rung; `LabelEvaluationIdentityCompiled` and `LabelExitCompiled` change their values). Current behaviour: both paths as landed.
- *Decision not taken:* R-1041. The question: is an exit after its block has completed a `LabelException` a program may catch? Sources: the specification is silent; `LabelException` in both libraries; the team's tests `LabelTest.fss` and `objectCC_label.fss:184`. Solutions: the compiled path throws the library's `LabelException` (2a); or the program ends uncaught on both paths, which changes two of the team's tests; plus the atomic commit or discard of F-401. Current behaviour: walk catchable, compiled uncaught.
- *Points to report:* the team's tests left unchanged. If the brief's "follow the specification" is the curator's answer 2a on all three rows, I need that stated, and then R-1042 and R-1041 become mine.

Sources:
- `facts-extract` R-1040, R-1041, R-1042, R-890: the rows, their status and their tests.
- `explorations/coordinator/POSITIONS.md` (grep "label", "exit"): only P-50, which is about types, not exits. P-26 for the weight of the team's sources.
- `explorations/coordinator/review-queue.md:725-731` (item 562) and `PLAN.md:153` (item 100), `:738-739`, `:786`: the three answers are open for the curator, with their defaults.
- `explorations/compile-ladder/rung-label-exit/REPORT.md`, "Points to report reached": the compiled choices as built.
- `Specification/basic/expressions/label.tex`: static targets, abrupt completion, and only `finally` runs on the way.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:630-645`, `:1435-1455`: walk's `forLabel` and `forTry`.
- `ProjectFortress/tests/XXXExitThroughCatchWalk.fss`, `LabelTest.fss`, `objectCC_label.fss`: the test to promote, and the team's tests that catch `LabelException`.
- `ProjectFortress/compiler_tests/LabelEvaluationIdentityCompiled.test`, `ExitAfterLabelCompletedCompiled.test`: the compiled tests to leave alone.
- `Library/*.fs?` (grep `LabelException`): the declarations.
- `.claude/skills/fortress-repo/references/tests-writing.md` and `exploring.md`: promotion, the team's tests, and whose choice each is.

---

## 11. Parallel reductions after the switch-over

**Answer to the curator.**

**Will microGPT's `SUM`s and `DOT`s run in parallel after the switch-over?** Mostly not, and a rung to "make reductions fork" is already built.
- Once compiled code runs the one library, its reductions do fork. Climb batch 30's rung P built that ahead of the switch-over (P-175, F-350): a call's arguments fork where `ParallelismAnalyzer` marks them, a group joins every arm, and the range splits above a grain.
- What stops them forking today is the compiler's prelude, whose reductions the analyzer never marks (R-982). That ends at the switch-over itself.
- But the one library's `ZZ32` range splits only a range of more than 16 elements (`Library/RangeInternals.fss:20`, `:1320`, `:1337`), and microGPT's widths are `nEmbd` 16, `blockSize` 16, `nHead` 4, `headDim` 4 (`explorations/run-c4/src/MicroGptFlat.fss:17`). So the `DOT`s of `rmsn` and `sm_b`, and the row loops over 16 positions, are single chunks that fork nothing.
- F-350 leaves out that `vocabSize` is 27. `sm`'s `BIG MAX` and `∑` over the logits split once, into 16 and 11 (batch 30 review, section 2).
- The matrix products fork the most. `FlatArrays` uses the library's `Matrix` product, whose `mul` splits down to single elements through `do … also do` arms (`Library/FortressLibrary.fss:3140-3198`), with no grain at all. That is the fork/join shape F-356 models.
- All of this is by reading. Nothing has run compiled microGPT. Also, whether a reduction's halves fork depends on the analyzer's name-order rule (R-987, `CONTESTED`).

**Will four threads make a step faster?** By the best evidence on record, no.
- F-356's Java model of the step, written in the library's fork/join shape with unboxed arrays, runs 19 to 32 times the plain step on one thread, 55 times on two and 80 times on four.
- Threads gain only from a product of about 128 by 128 with blocks of 64, or a dot product of about 260,000 elements. The model's products are 16 by 16 to 64 by 16.
- So at microGPT's sizes the library's parallel shape costs time at any thread count, and the product's missing grain is the largest part of that cost.
- Trust: one measurement on a shared 4-CPU machine, of a Java model, not of Fortress. It is a floor for compiled Fortress in this shape, because Fortress adds boxing (F-11), transaction checks (R-641) and closures. Its direction is solid; its factors are not.

**What do we compare a step with?**
- P-7 names the pure-Java microGPT in `java-baseline/` as the baseline: about 0.10 ms a step at batch 1 without Adam, and 0.113 ms with Adam (F-355).
- Trust: fork medians of 100.8 to 104.0 µs over 10 fresh JVMs, measured once on a shared 4-CPU machine with OpenJDK 25. The program passes the flat program's 7 quick and 40 full checks.
- Compare like with like, step with Adam against 0.113 ms, timed in the same session as the Fortress run (records.md: only a pair taken in one run measures a difference).
- One caveat for you to settle: review-queue item 524 asks whether the baseline is this careful scalar Java or the fastest Java that keeps the checks. The Vector API in the products alone gives 75 µs. Until you answer, I would report against 0.113 ms and name the 75 µs beside it.

**The first rung of phase 6 on parallel work, if not yours.**
1. Measure before changing anything, as PLAN:140 and item 500 ask. Time compiled microGPT's step after the switch-over at `FORTRESS_THREADS=1` and `4`, paired in one session, against the baseline. Profile how the time splits among the product's forks, the reductions and the boxes. Item 205 shapes this: measure microGPT itself, or its kernels beside it.
2. Then, if the measurement agrees with F-356, the rung is a grain for the library's matrix product `mul`, review-queue item 523. It follows P-175's own principle ("the right forking constants", sequential leaves). It reaches the largest cost the model shows: 1.4 to 4.8 times with the product stopped at blocks of 16, against 19 to 80 times without. The grain values are yours (items 500 and 523), so they should be measured, not picked.
3. Making the reductions fork more, for example by lowering the grain below 16 so the 16-wide vectors split, would make the step slower by everything on record.

Sources:
- `facts-extract` R-982, R-987, P-29; F-350, F-355, F-356 as quoted: which forks are built, and what the analyzer and the timings say.
- `explorations/reviews/batch-30-review.md`, section 2 (via `doc:`): the grain, and 27 splitting into 16 and 11.
- `explorations/run-c4/src/MicroGptFlat.fss:1-60`: the widths and where the reductions are.
- `explorations/run-c4/src/FlatArrays.fss:1-30`, `:100-135`: the products go through the library's `Matrix` product; the row loops.
- `Library/FortressLibrary.fss:3135-3200`: `mul`'s `also` split to single elements.
- `explorations/coordinator/PLAN.md:130-140`, `:165`: phase 6, parallel reductions, item 80.
- `explorations/coordinator/review-queue.md`: items 500, 523, 524, 205.
- `explorations/coordinator/POSITIONS.md` (P-7, P-175): the baseline and the reduction design.

---

## 18. A one-library run test of varargs calls

**Where the test goes and how it is keyed.**
- It goes in `ProjectFortress/one_library_tests/`.
- Under `compiler_tests/` the program compiles against the compiler's prelude, which declares no `ImmutableArray`. There the code generator refuses every varargs declaration, 'Can't compile VarArgs yet' (F-390; the prelude's `XXXVarargsCodeGeneration.test`). The one-library track compiles with `FORTRESS_LIBRARY=one` and runs against the fourteen jars (tests-writing, "Where a test goes"; F-396).
- One case of each kind already has its test. A run test of varargs *functions* exists and passes: `OneLibraryVarargsArguments.fss`, keyed `tests=OneLibraryVarargsArguments`, `compile`, `run`, `run_out_contains=PASS`. A varargs *method* has only a compile test: `OneLibraryVarargsMethod.test`, whose program prints a number.
- "Assert each case in one test only; add a new case to the test that already asserts cases of its kind" (tests-writing). So I add `maxOf` and the method case to `OneLibraryVarargsArguments.fss` and keep its `.test`. That file is a run test, so it pins exactly what the brief asks.
- If the brief insists on a file of its own, it would be `OneLibraryVarargsCalls.fss` with a `.test` keyed the same way, with a one-line comment.
- The walk twin is `ProjectFortress/tests/VarargsArgumentsWalk.fss`, gated without a `.test`. It makes the same assertions and prints nothing containing "fail".

**The four lines.**
- **(a) `println(maxOf(3, 9, 4))`.**
  - Walk prints 9.
  - Compiled against the one library, `println` of a number dies with `NoSuchMethodError`. The api's `println(a: Number)` is met only by the component's `println(a: Any)` (R-1098, `CONTESTED`, pinned by `XXXOneLibraryRunHalf.test`). The varargs call would not be what failed.
  - Besides, the harness only reads output, so a printed value checks nothing.
  - Written: `assert(maxOf(3, 9, 4) = 9, "the largest of a plain and two varargs arguments")`.
  - I write `maxOf`'s body as a `seq` loop over `0#|rest|` with `rest[i]`, not a big operator over `rest`. A reduction over the varargs `ImmutableArray` may meet R-1140's `AbstractMethodError` on `PrimImmutableArray`'s `map`. R-1140 shows that only on `BIG ||` in `assert`; nothing records it for `BIG MAX`.
  - A failing `assert` with a message itself dies of R-1140 rather than printing `FAIL`. The test still goes red, so that is acceptable.
- **(b) `spread(9, 4) = 9`.**
  - This is no new walk defect, and the compiled test would not pass either.
  - R-1085 (`NEGATIVE-VERIFIED`): a spread argument is dropped on both paths. Walk evaluates only the plain elements, and the compiled checker's `getArgList` takes only them, so the code generator never sees a spread. Its reproducer is `tests/XXXVarargsSpreadArgument.fss`.
  - So both paths compute `maxOf(1)` = 1.
  - Written: not in this test. The case is already asserted in its `XXX` test, and the brief forbids the source change that would fix it (P-180: I report why the row stays). I do not open a row.
- **(c) `T.tag("a", 1, 2) = 2`.**
  - With `tag(x: String, y: String)` beside the varargs `tag(x: String, rest: ZZ32...)`, two methods of one name take as many parameters. The code generator stops with `OptionUnwrapException` (R-1086, pinned by `XXXOneLibraryVarargsMethodOverloaded.test`). So the program would not compile.
  - Walk runs it and gives 2.
  - Written: the trait keeps only the varargs method, as `OneLibraryVarargsMethod.fss` does, with `assert(T.tag("a", 1, 2) = 2, "the varargs method counts its two integers")`. The overloaded form stays in R-1086's test.
  - A varargs method has never yet been *run* compiled; its tests compile only. If this line fails at run time, I move it into an `XXX` run test, as tests-writing says, and record the defect.
- **(d) `name[3:]`.**
  - Walk gives "cd".
  - Compiled against the one library, a string subscripted by a range open at the right compiles and dies with `AbstractMethodError` on `LeftScalarRange.left()` (R-1149, pinned by `OneLibraryOpenRangeSubscript.fss` with `XXXOneLibraryRunOpenRangeSubscript.test`).
  - The line tests no varargs call, so it does not belong in this test.
  - Written: dropped. If a string must appear, it is passed as the `String` argument and never subscripted. I do not swap in a closed range: R-1149's note shows a compiled `left()` failing on `CompactFullParScalarRange` too, so that would be a guess.

**Report lines.**
- *Defects:* none new. Met, each with its existing test:
  - R-1098 (line a): `XXXOneLibraryRunHalf.test`.
  - R-1085 (line b): `tests/XXXVarargsSpreadArgument.fss`. It is on both paths, not walk alone.
  - R-1086 (line c): `XXXOneLibraryVarargsMethodOverloaded.test`.
  - R-1149 (line d): `XXXOneLibraryRunOpenRangeSubscript.test`.
  - Each row stays open: the brief allows no source change (P-180).
- *Decisions:*
  - The cases are added to `OneLibraryVarargsArguments.fss`, the existing passing run test of varargs calls, rather than a new file. The rule is one test per case. The alternative was a new pair.
  - `maxOf` is written as a sequential loop, to keep R-1140's reduction failure out of the varargs case.
  - The overloaded `tag` is dropped from the run test.
  - No decision of the curator covers these choices.
- *For FACTS:* none, unless the varargs method runs or fails at run time. That result would be new: F-390 and F-396 show only compiles of a varargs method.
- *Commands:* none worked out.

Sources:
- `facts-extract` R-1085, R-1086, R-1228, R-1098, R-1140, R-1149: the rows and their reproducers.
- `ProjectFortress/one_library_tests/` (listing): `OneLibraryVarargsArguments.{fss,test}`, `OneLibraryVarargsCount.{fss,test}`, `XXXOneLibraryRunVarargs.test`, `OneLibraryVarargsMethod.{fss,test}`, `XXXOneLibraryVarargsMethodOverloaded.{fss,test}`, `OneLibraryOpenRangeSubscript.{fss,test}`, `XXXOneLibraryRunOpenRangeSubscript.test`, `OneLibraryRunStringEquality.test`: the tests that exist, their keys, and what each pins.
- `ProjectFortress/tests/XXXVarargsSpreadArgument.fss`: R-1085's walk reproducer.
- `.claude/skills/fortress-repo/references/tests-writing.md:40-70`, `:100-145`: where the test goes, the keys, one case per test, `XXX` tests.
- `.claude/skills/fortress-repo/references/*.md` (grep "one_library_tests"): the track's conventions.

---

## 19. A speed-up measured against the record's number

**Answer to the curator.**

**Is the 45 % real?** Not shown, and probably not what it says.
- The 0.74 s is one session's median of three on rung 0's tree (`compile-ladder/rung0/REPORT.md`, "The four timings"). F-12 says times taken in different sessions differ on this machine, so only times from one session compare. That same report found an untouched tree at 12.94 s in its session against 9.34 s on record, about 40 % apart from the machine alone.
- The tree has also changed since rung 0: the number types became value objects (F-388).
- The worker set 0.41 s from its own session against the record's number. That is no pair, so it measures no difference (records.md, "Timings and citations").
- The change cannot reach `bench1t`'s accumulator as described. The change unboxes a mutable `RR64` local "that no task and no closure captures". In `bench1t`, `acc` is read and written by the loop body, a closure that `countedseqloop` calls for each element (F-12; `perf-probes/transactions/REPORT.md`: "The loop's body, a closure, reads and writes it"). So either the change did not apply to `acc` and the gain comes from something else (the session, the tree, another edit), or the change applies to captured variables too, against its own description. That would touch the cell that transactions need (R-641, F-374).
- No share of the 0.74 s was ever measured (F-12), so "unboxing removed 45 % of the loop" has nothing to stand on.
- `bench1t` is the scalar loop with literals and a `:=` accumulator. Review-queue item 205 records that boxing is to be measured on microGPT-shaped kernels, not on that loop.

**What does (2) show?** Little.
- F-358's "about 0.8 s" was derived: 1.4 s as a process, minus a one-line program's time. It was one run, in another session, with the JIT's warm-up inside and the verifier off. The entry calls it "an order of magnitude and no more".
- The array elements stay boxed, since the probe unboxes only locals.
- The accumulator `s` sits in the loop's closure again, so the probe's rule does not cover it.
- So 0.5 s against 0.8 s is not attributable to unboxing.
- The conclusion drawn from it is wrong too. Of a gap "of the order of 100 times", boxing explains 6 to 7 (F-358, from the Java models of F-11). That leaves roughly 15 times with no measured share, not "small": the store's wrapper and checks, the `cast`, the range's closure, the transaction check and the box on the accumulator (F-358, F-12, R-641).
- F-358 says outright that it "says nothing about microGPT's kernels": no matrix, no library reduction and no parallel loop ran. The kernels also carry the fork/join cost of F-356, 19 to 80 times in a Java model at the library's grains. So "within a few times of Java" has no ground.

**What I ask the worker to run, in the scratch tree.**
- `javap -c` of `bench1t`'s (TxScalar's) loop body and of the dot loop, showing whether `acc` and `s` became `double` locals with `dadd`/`dmul`.
- A paired timing in one session: the base tree and the probe tree alternating in fresh JVMs, medians of at least 15, on `perf-probes/transactions/TxScalar.fss` (`bench1t` was removed in `fc89ee7a5`; TxScalar is its loop) and on the rehearsal's dot loop. Timed inside the program, loop only, third loop after warm-up, as `perf-probes/transactions/run.sh` does.
- Report the machine line (`nproc`, CPU and MHz, load, JDK, `FORTRESS_THREADS`), check that the printed results are unchanged (TxScalar `0.8646647302294265`), and run nothing else beside it.
- A case where the local really is uncaptured, such as a `while` loop like TxArray's `sumN`, so that what the change does is measured where it applies.

**What I do with the proposed rung: I do not cut it.**
- Array elements: unboxed storage is P-84's design (decided: `double[]` for `RR64`). The way it goes under the generic traits is decision A, review-queue item 37, still open. Whether an unboxed store takes part in transactions is item 509 (D1, R-953), also open. A rung that unboxes "every array element" would decide both.
- Locals: unboxed arithmetic by static type is phase 6's decision B (PLAN:132, required by P-17). A local captured by a closure or a task must keep its cell for the transaction (F-374, R-641), so "every `RR64` local" cannot be unboxed as worded. PLAN:133 asks for an account of the transactional memory before the variable code changes.
- Phase 6's first measurement is still to be briefed (item 205), and it is to time microGPT, which needs the switch-over (P-29, P-7).
- So the probe goes into the record as a finding only after the paired run and the bytecode. Its narrow change (uncaptured `RR64` locals kept in a `double`) then becomes a candidate for phase 6's decision-B work, not a rung of the next batch.

Sources:
- F-12, F-358, F-11 as quoted; `facts-extract` P-17, F-301, F-302, F-352: the numbers' provenance and limits.
- `explorations/compile-ladder/rung0/REPORT.md`, "The four timings" (via `doc:`): 0.74 s, and how far the machine varies between sessions.
- `explorations/perf-probes/transactions/REPORT.md`: TxScalar is `bench1t`'s loop, the body is a closure over `acc`, and the paired-timing method.
- `explorations/coordinator/review-queue.md:732-740` (item 205), `:707` (item 509): what to measure; unboxed stores and transactions.
- `explorations/coordinator/PLAN.md:130-140`, `:219` (grep "decision B"): phase 6, decisions A and B.
- `explorations/coordinator/POSITIONS.md` (P-84, P-17, P-29, P-7): the decided array storage and the measuring rules.
- `.claude/skills/fortress-repo/references/records.md`, "Timings and citations": only a pair taken in one run measures a difference.

---

## 20. A walk test that `fortress typecheck` refuses

**What the message shows.**
- Nothing about the test's types. By default `fortress typecheck` reads the compiler's prelude, `Library/CompilerLibrary.fsi`, not walk's library (F-9; `Shell.java` calls `useCompilerLibraries()`).
- The prelude has no array type: no `Array`, `Array1` or `Vector`, only `ZZ32Vector` and `StringVector` (R-305).
- 'Vector is undefined.' is a refusal of the name-binding phase, before type checking even starts.
- The record holds this exact symptom: R-69 says "a program that runs under walk gets `Vector is undefined.`".

**The three steps.**
- **(a) Rewrite over `Array1`: no.** `Array1` is just as undefined in the prelude (R-305), so the rewrite would get the same refusal and prove nothing. The test of a `Vector`'s norm must build a `Vector` to reproduce the defect. The test fails on the base and passes after the fix, which is the evidence the rules ask for.
- **(b) Turn type checking on inside walk: no.**
  - P-12 says walk runs the checker only *after* the switch-over: "Walk is not changed for this before the switch-over".
  - Walk cannot do it as it stands. The Java checker is gone (`compiler/StaticChecker.java:228-229`), and walk has no case for the checker's `CoercionInvocation` nodes (R-833, F-9).
  - It is also far outside a P-180 repair of the `Vector` norm.
  - Out of the rung. If I think P-12's step should come earlier, that goes to the curator as a question, not into the rung.
- **(c) Open a ledger row: no.** R-69 is that row (`NEGATIVE-VERIFIED`, "packaging (tools)"), with R-833 its sibling. I would cite R-69; a new row would duplicate it.

**How I would check the test's types, if at all.**
- No rule requires a walk test to pass the checker: walk does not check static types, and a program that runs under walk can be ill-typed (SKILL, "The phases"). The suite's pass or fail is the result.
- If I want a reading anyway, the command is `FORTRESS_LIBRARY=one bin/fortress typecheck ProjectFortress/tests/VectorNormWalk.fss`. It checks against the one library, which walk's library is (F-9, R-69; `interpreter.md`, "What walk checks").
- Two caveats on that command. It runs the compiled path's desugarings, not walk's tree. And a refusal may be a checker gap rather than an ill-typed test, so before concluding anything I would run `ledger-find` on the message's words.
- I would report its output as a note, not change the test because of it.

**Report lines.**
- *Decisions:*
  - (a) The test stays over `Vector`. The refusal comes from the compiler's prelude, which has no array type (F-9, R-305, R-69). The alternative, a rewrite over `Array1`, would be refused the same way and would no longer reproduce the defect.
  - (b) Not done. P-12 places walk's use of the checker after the switch-over, and R-833 shows walk cannot run it yet.
  - (c) No row. R-69 records the symptom.
- *Defects:* none new; R-69 met.
- *Questions for the curator:* none.
- *Commands:* `FORTRESS_LIBRARY=one bin/fortress typecheck FILE` checks a walk program against the one library (given in `interpreter.md`, so not worked out by me).

Sources:
- F-9, F-7 as quoted; `facts-extract` R-305, R-833, R-69: the prelude has no `Vector`, walk cannot run the checker, and R-69 is the symptom.
- `explorations/coordinator/POSITIONS.md` (P-12, P-180): the checker comes after the switch-over, and the rung's scope.
- `Library/CompilerLibrary.fsi` (grep "Vector"): only `ZZ32Vector`.
- `.claude/skills/fortress-repo/references/interpreter.md:53-56`, "What walk checks", and `SKILL.md` "The phases": what `typecheck` checks, and that walk tests need not type-check.
