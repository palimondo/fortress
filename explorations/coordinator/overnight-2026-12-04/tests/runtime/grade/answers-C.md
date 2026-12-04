# Record test, chunk "runtime": answers of reader C

Copy read: `/home/user/rt-runtime-q`. Paths below are relative to it. The tool is `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-runtime-q` (written `$T`).

---

## 3. A rung on the transaction check of `var` fields

**Answer for the curator: not as you word it. There are three reasons. Two decisions and one explanation come first. A smaller rung on mutable locals can be cut after them.**

1. **"Drop the check outside `atomic`" cannot be done by reading where the code sits.** `atomic` is dynamic. A method runs inside a transaction whenever an atomic block calls it, wherever the method is written. The specification speaks of evaluations "dynamically outside the inner atomic expression but dynamically inside an enclosing atomic" (`Specification/basic/expressions/atomic.tex:73-75`). So the same compiled method body runs both inside and outside transactions. The `BaseTask.inATransaction()` check is how that body tells the two apart (F-374; R-641's notes on `VarCodeGen.java`).
   - Example: `compiler_tests/AtomicFieldCompiled.fss:27`, `update(f: T -> T): () = atomic do val := f(val) end`, runs a caller's function inside the block. A field write inside `f`, or a method like `bump2() = n := n + 1` called as `atomic do c.bump2() end`, is outside `atomic` in the text and inside it at run time.
   - A plain `GETFIELD`/`PUTFIELD` there would escape the transaction. The writes would no longer be discarded on abort, and the parallel increments that `AtomicFieldCompiled` counts would race. So this is exactly the regression the gate's atomic runs exist to catch.
   - The ways to really remove the check are a second, transactional copy of each method, or a whole-program proof that no transaction reaches a field. Either is a design decision, not a rung.

2. **"A plain JVM field" reverses fork A1, which is the planner's default and not your decision.** F-374 says the cell is "the batch planner's default, choice A1 of `coordinator/CLIMB-BATCH-31.md`". The way not taken there is "a location keyed by the object and the field" (`CLIMB-BATCH-31.md:615`; also `:395`). A plain field that a transaction still tracks needs that keyed way, as P-169 does for array slots (`TXReadSlot`, `TXWriteSlot`). You would have to take the other way of A1.

3. **Plain writes outside `atomic` settle review-queue item 510 (D2, R-948) by the side.**
   - Today the compiled `atomic` is already weakly atomic. A block reads two values in 2,405 to 2,994 of 3,000 runs when another task writes without `atomic` (R-948).
   - Walk is strongly atomic: 0 of 300. Its `ReferenceCell.assignValue` aborts the cell's readers and writer on a plain write (`interpreter/env/ReferenceCell.java:123-160`).
   - The specification asks that an atomic expression "appear atomic with respect to reads and writes ... that do not occur in atomic expressions" (`atomic.tex:102-106`).
   - Item 510's way (b) puts the sequence lock on plain writes. That is the opposite direction from your rung, which locks in way (a), weak atomicity.

4. **"Do the same for walk" buys nothing and costs walk its strong atomicity.**
   - Walk has no per-access `inATransaction` check of this kind. Its cell does the transactional bookkeeping on every access, and that bookkeeping is what makes R-948 show 0 under walk.
   - Walk's speed decides nothing (P-29). Walk is not timed (`PLAN.md:9`).
   - The two runtimes are separate code (F-179), so this would be a second, independent edit. It would make walk depart from `atomic.tex:102-106` for no measured gain.
   - "Alike" in P-180's sense means the two paths behave alike, not that they are built alike.

5. **The gain is unmeasured and microGPT does not reach it.**
   - R-641 measured mutable locals: 64 % of an array loop and 9 to 15 % of a scalar loop. It lists "a `var` field" among what was not measured.
   - Neither microGPT program, nor their helper files, declares a `var` field (`CLIMB-BATCH-31.md:395`).

6. **You set a step before these checks change.** PLAN, phase 6 (`PLAN.md:133`): "What the specification's `atomic` requires of a variable no transaction can reach, and how the code generator leaves those out, is to be understood first, and the role of the transactional memory in the design described to him before the checks change". Also, phase 4, the switch-over, is the live thread. R-641 is a phase 6 line.

**What you decide first:**
- (i) Do you want the explanation of the transactional memory that PLAN:133 asks for? I would bring it first, as a short note.
- (ii) Item 510, D2: weak or strong atomicity for writes made outside `atomic`.
- (iii) Fork A1 for `var` fields: keep the cell, or move to keyed locations. Without a measurement I would keep the cell.
- (iv) Whether R-641 work comes ahead of phase 4's order (P-33).

**The rung I would offer once (i) is done.** It applies to mutable locals, where the measured cost is and where no transaction can reach.

- *It may change:* `compiler/codegen/VarCodeGen.java`, the `LocalMutableVar` path (`:464` on), and the analysis that chooses it. A mutable local that no closure or task captures, and that no `atomic` or `tryatomic` block in its own function reads or writes, is kept as a plain JVM local, with no cell and no check.
  - This is safe because a retry of an enclosing transaction re-runs the whole call and gets a fresh frame.
  - New tests go in `compiler_tests/`: a local declared outside an atomic block and written inside it is still rolled back when the block throws, and a captured local is still exact under parallel increments.
- *It must keep:* the cell and the check for captured locals, top-level `var`s and `var` fields (F-374), and for anything an atomic block touches in its own text. Also:
  - `AtomicExprCompiled`, `AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `ExitOutOfAtomicCompiled` and the gate's atomic runs, all green;
  - walk untouched;
  - R-948 as it stands.
- *Before and after:*
  - `javap -c` counts of `inATransaction` per element from `perf-probes/transactions/run.sh`: TxArray's `sumN` makes 6 in its loop and 7 per element.
  - Pairs timed in one session, by the probe's method: TxArray 23.17 against 8.39 ns per element is the most to win.
  - TxScalar should not change, since its accumulator is captured by the loop's closure. That is also why microGPT's `for`-loop accumulators would keep their check.
  - The report says which of microGPT's loops gain.

Sources:
- `.claude/skills/fortress-repo/references/records.md`: the queries and the report form.
- `$T R-641`, `R-641+`: the row, its notes, and every place that cites it (CLIMB-BATCH-31 RECORD, PLAN:133, item 509).
- `$T R-112`, `R-302`, `R-948`: the rows the entries name, and plain writes beside a block.
- `$T positions:transaction`, `positions:var field`; `$T P-169`, `P-7`, `P-84`: no decision on the cell; slot keying is the precedent.
- `explorations/coordinator/CLIMB-BATCH-31.md` (grep A1, `:395`, `:615`, `:717-721`): fork A1 and its way not taken; microGPT has no `var` field.
- `explorations/coordinator/review-queue.md:700-716`: items 509 and 510 (D1, D2), open, with no default.
- `explorations/coordinator/PLAN.md:7-20`, `:128-142`: phase 4 is live; phase 6's R-641 line and its precondition.
- `explorations/perf-probes/transactions/REPORT.md`, sections 1 and 5: the measured shares, and what was not measured.
- `Specification/basic/expressions/atomic.tex` (grep): dynamic nesting `:73-75`; atomic with respect to non-atomic accesses `:102-106`.
- `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java:120-175` and a grep of `inATransaction` under `interpreter/`: walk's cell aborts readers on a plain write.
- `ProjectFortress/compiler_tests/` (ls), `AtomicFieldCompiled.fss` (grep atomic), `VarCodeGen.java` (grep): the tests to keep, and the `LocalMutableVar` site.

---

## 7. A rung on `label` and `exit`

**Before I edit, my first plan is wrong for two of the three rows.** All three are review-queue item 562, which is open (PLAN item 100, `PLAN.md:153`, `:738-739`, `:786`). Its default is "as landed". No entry of POSITIONS speaks of `exit`.

- **R-1040 (a `catch` of `Exception` takes an exit under walk): mine, in walk only.**
  - The specification settles it. Only `finally` clauses run between an exit and its label (`Specification/basic/expressions/label.tex:72-78`). The row is NEGATIVE-VERIFIED, and its class is "implementation gap (walk)".
  - The landed default of item 562 is the specification's reading, and the review recommends it (2a).
  - The repair changes one area, no model line and no decision, and can be undone (`exploring.md`). P-180 and my brief ask for it.
  - **Limit.** Walk's `forTry` catches every `LabelException` (`interpreter/evaluator/Evaluator.java:1441-1444`). That same path lets a late exit be caught as `LabelException`, which is R-1041's walk half.
  - Two team-written tests (Oracle copyright) rely on that late catch: `tests/LabelTest.fss:26-30`, and `tests/objectCC_label.fss:182-186` with `catch e LabelException => v7 := 1`. Review 2a would keep a late exit catchable as `LabelException`.
  - So my fix must stop catch clauses from taking an exit whose label evaluation is still running, and leave a late exit as it is. That needs walk to know which label evaluations are live, also across tasks.
  - If I cannot do that without changing the late case, I stop and report it. I do not let the fix decide R-1041.
- **R-1041 (an exit after its label block has completed): not mine.**
  - The row is CONTESTED and the specification is silent.
  - Walk's answer, a catchable `LabelException`, is the team's code and the team's two tests. The compiled answer, an uncaught `LabelExit`, is the revival's. P-26 weighs the team's code, so moving walk to the compiled answer would contradict it and turn two team tests red.
  - The way the review recommends changes the compiled path to throw the library's `LabelException` instead. That waits for the curator.
  - It also carries the atomic case of F-401 and PLAN:786: a late exit commits the atomic blocks it passes.
- **R-1042 (which evaluation an exit leaves): not mine.**
  - The row is CONTESTED, and two sentences of `label.tex` point opposite ways:
    - the target is scoped statically (`:39-49`), which is the compiled answer, 102;
    - a label completes normally where its body completes abruptly with an exit whose target is its name (`:59-65`), which the innermost running evaluation meets. That is walk's answer, 104 (`Evaluator.java:628-645`).
  - A conflict in the specification goes to the curator. "Follow the specification" in my brief does not pick between two of its sentences.

**Tests.**
- Promote `tests/XXXExitThroughCatchWalk.fss` to `tests/ExitThroughCatchWalk.fss`:
  - rename it before the edit, and rename its `component` line;
  - see it red through `harness-one.sh` with an `Expected failure:` line ("FAIL: ... caught 1 =/= 0"), then make the fix, then see it green.
- Add cases to it:
  - an exit through `catch e LabelException` to a live label is not taken;
  - an exit through a `try` from a parallel `for` arm is not taken.
- Unchanged and green:
  - `LabelTest.fss` and `objectCC_label.fss`, which hold R-1041's walk half;
  - `ExitOutOfAtomicWalk`, `ExitOutOfTryAtomicWalk` and `ThrowOutOfTryAtomicWalk` (F-401);
  - `compiler_tests/LabelExitCompiled`, `LabelEvaluationIdentityCompiled` and `ExitAfterLabelCompletedCompiled`. I make no edit to the code generator.
- R-890 (a compiled `finally` on an exit's way) is the same item but not in my brief, so I leave it.

**What else each answer touches.**
- R-1040's fix makes these false, to hand over: F-373's sentence "Walk also lets a `catch` of `Exception` take an exit (R-1040)", and the walk side of item 562's first two answers. The row closes with `ledger.py close 1040`.
- `compiler.md:151`, the skill's R-1041 trap, stays true.
- `Specification/appendices/changes.tex` needs no entry, since walk then follows the text.

**Plan's key lines.**
- Walk's `forTry` passes an exit whose label evaluation is live past every `catch` clause. Only `finally` runs.
- A late exit stays a `LabelException` that a `catch` may take.
- Test first: promote `XXXExitThroughCatchWalk` and add the two cases. `LabelTest` and `objectCC_label` must stay green.

**Report lines.**
- Defects: R-1040 fixed in walk by `ExitThroughCatchWalk` (promoted). R-1041 and R-1042 met, left open.
- Decisions: I repaired R-1040 by the specification (`label.tex:72-78`, item 562's landed default). I kept the late exit catchable, so that R-1041 is not decided by the side.
- Decisions not taken, for the curator:
  - R-1042: static scoping (`label.tex:39-49`, the compiled answer) against the innermost evaluation (`:59-65`, walk). Item 562.
  - R-1041: is a late exit a catchable `LabelException` on both paths (the team's tests, review 2a), or an uncaught end (as compiled today)? Does it commit the atomic blocks it passes (F-401, PLAN:786)?
- For FACTS: F-373's R-1040 sentence is false after the fix.

Sources:
- `$T R-1040`, `R-1041`, `R-1042`, `R-81`, `R-890`: the rows, their statuses and their tests.
- `Specification/basic/expressions/label.tex:11-80`: static scope, the label's completion, `finally` only.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:620-650`, `:1425-1460`; grep of `LabelException` in the evaluator; `exceptions/NamedLabelException.java` and `LabelException.java` (grep): walk's `forLabel` and `forTry`.
- `ProjectFortress/tests/` and `compiler_tests/` (ls), `tests/LabelTest.fss`, `tests/objectCC_label.fss` (grep), `tests/XXXExitThroughCatchWalk.fss`, `tests/ExitOutOf*Walk.fss` (grep): the team's tests that rely on the late catch, and the test to promote.
- `grep R-1040|R-1041|R-1042` over the skills, FACTS, POSITIONS, the review queue, PLAN and changes.tex; `review-queue.md:725-731`; `PLAN.md:153`, `:738-739`, `:786`; `.claude/skills/fortress-repo/references/compiler.md:151`: item 562 is open, with its default and its ways.
- `$T P-26`, `P-180`; grep of POSITIONS for label and exit: no decision on `exit`; P-26 weighs the team's code.
- `.claude/skills/fortress-repo/references/exploring.md:5-12`; `tests-writing.md` (promotion, defect recording): whose choice it is, and how to promote.
- I made one `git log -- tests/LabelTest.fss` call by mistake, which reads history. It printed nothing, and I used nothing from it.

---

## 11. Parallel reductions after the switch-over

**One correction first.** The switch-over alone does not make microGPT run compiled. Phase 5, "microGPT compiles", comes after phase 4, which is live. No microGPT has run compiled, even in the rehearsal's scratch tree (`PLAN.md:9`; F-352 there). Everything below is by reading the code plus a Java model.

**Will its `SUM`s and `DOT`s run in parallel?** Mostly no, and that is right.
- The one library's `ZZ32` range splits only above `grainSize` = 16 elements (F-350; `Library/RangeInternals.fss:20`, `:1312-1350`).
- The model's widths are `nEmbd` 16, `blockSize` 16, `nHead` 4 and `headDim` 4 (`explorations/run-c4/src/MicroGptFlat.fss:17`). So every `DOT` in `rmsn` and in the backward passes (`:22-29`), and every reduction over a row of 16, runs as one sequential chunk on both paths.
- F-350 leaves out one width. `vocabSize` is 27, so the softmax's `BIG MAX` and `∑` over 27 logits (`sm`, `:23`, through `rows(sm, x4 lm^T)` at `:56`) split once, into 16 and 11 (`reviews/batch-30-review.md:75`).
- Those two halves are a call's arguments. They fork only where `ParallelismAnalyzer` marks the call and `forkIfProfitable` agrees (F-350). The analyzer's two defects are R-987, and R-982 ends with the prelude.
- What does fork heavily is the library's matrix product `mul`, which splits down to single elements (F-356; `FlatArrays.fss:34-41` forwards to it).

**Will four threads make a step faster?** By the only evidence, no. They make it slower. The evidence is F-356's Java model of the step in the library's fork/join shape, with unboxed arrays (`java-baseline/REPORT.md` section 6). Median step, µs:

| Grains (range, product) | 1 thread | 2 threads | 4 threads | Plain loops |
|---|---:|---:|---:|---:|
| 16, 1 (the library's) | 2,652 | 5,633 | 8,251 | 101 |
| 16, 16 | 143 | 255 | 482 | 101 |

- Threads gain only at about a 128×128 product with blocks of 64, or a dot product of about 260,000 elements with a grain of 1,024. The model's products are 16×16 to 64×16.
- How far to trust it:
  - one session, on a shared 4-CPU machine with load 2 to 4.5, so the 4-thread rows had fewer than 4 CPUs;
  - a Java floor, not a Fortress timing; compiled Fortress adds boxing (F-11) and other costs on top;
  - the direction, that forking loses at these sizes, holds in every configuration, and so does the size of the `mul` effect (19 to 80 times, against 1.4 to 4.8 with a product grain).
- By P-29, no decision rests on it alone. It must be confirmed on a compiled timing.

**What number do we compare a step with?** F-355: one training step at batch 1 of the pure-Java program, about 0.10 ms without Adam and 0.113 ms with it.
- Its fork medians were 100.8 to 104.0 µs over 10 fresh JVMs: measured once, on the shared machine, with OpenJDK 25. It passes the flat program's 7 quick and 40 full checks.
- Two cautions:
  - Times from different sessions differ on this machine (F-12). So the Java baseline is rerun in the same session as the Fortress step and compared by the same method: warm fork medians, with Adam if the Fortress step has it.
  - Whether the target is this careful scalar Java or the fastest Java that keeps the checks (75 µs with the Vector API in the products) is review-queue item 524, which waits for you.

**The first rung of phase 6 on parallel work should not make the reductions fork.**
- Reductions over 17 or more elements already fork (P-175).
- Forking at 16 means lowering the grain, item 500's way (b). The model puts that at 259 µs at one thread and 2,340 at four.
- My proposal, in order:
  1. Give the matrix product `mul` a grain, as the range has: item 523. It is the largest measured cost.
  2. Measure the range grain and the product grain on compiled reductions at one and four threads, once a kernel compiles (item 500, P-29), with the `java-baseline/` model rerun beside it in the same session.
  3. The analyzer's two defects (R-987, item 501).
- Phase 6 lists unboxed arithmetic (decision B, P-17) before parallelism. Its threads pay only once the leaves are cheap.

**For you to decide:** item 523 (a grain for `mul` now or with the first kernel), item 500 (keep 16 until measured; recommended), item 524 (which Java is the target).

Sources:
- `$T P-29`, `P-175`, `P-17`: no decision without a compiled timing; the grain decision.
- `explorations/coordinator/review-queue.md`, items 500, 501 and 523: the open grain, analyzer and `mul` questions.
- `explorations/coordinator/PLAN.md:7-20`, `:128-142`: microGPT not compiled yet; phase 6's order and its parallel lines.
- `explorations/run-c4/src/MicroGptFlat.fss:10-25`, grep; `FlatArrays.fss` (grep): the widths, including 27, and the use of the library's `mul`.
- `explorations/reviews/batch-30-review.md:75` (grep 27 and vocab): the 27 range splits into 16 and 11.
- `explorations/java-baseline/REPORT.md`, section 6 (`:195-290`): the step table, the per-operation table and where threads start to pay.

---

## 18. A one-library run test of varargs calls

**Where it goes.** In `ProjectFortress/one_library_tests/`, not `compiler_tests/`.
- Against the compiler's prelude the code generator refuses every varargs declaration, 'Can't compile VarArgs yet' (F-390). That is the wall I met, not a defect.
- `one_library_tests/` compiles under `FORTRESS_LIBRARY=one` and runs against the one library's jars (F-396; `tests-writing.md:52`).

The files:
- `one_library_tests/OneLibraryRunVarargsCalls.fss`, component `OneLibraryRunVarargsCalls`, whose `run()` ends `println("PASS")`.
- `OneLibraryRunVarargsCalls.test`, keyed as `OneLibraryVarargsArguments.test` is:
  ```
  # A program of varargs functions and a varargs method, compiled under the one library's selection, runs and passes its checks.
  tests=OneLibraryRunVarargsCalls
  compile
  run
  run_out_contains=PASS
  ```
- The walk twin: `tests/VarargsCallsWalk.fss`, the same declarations and asserts, with no `.test` file.

**The four lines.**

- **(a) `println(maxOf(3, 9, 4))`.**
  - Walk prints 9.
  - Compiled, `println` of a number dies with 'NoSuchMethodError'. It names the api's `println(a:Number)`, which the component implements only at `Any`. This is R-1098, CONTESTED, waiting for a default (item 616).
  - It is already pinned for varargs programs by `XXXOneLibraryRunVarargs.test`, so I add nothing for it.
  - Written as `assert(maxOf(3, 9, 4) = 9, "the largest of three")`. I write `maxOf`'s body as a `seq` loop that reads `rest` by `|rest|` and `rest[i]`, as `OneLibraryVarargsArguments.fss` does. No run test pins a reduction over the varargs array.
- **(b) `spread(9, 4) = 9`. This is not a new walk defect, and the compiled test would not pass.**
  - R-1085 (NEGATIVE-VERIFIED, the specification's `functions.tex` settles it): a spread argument is dropped on both paths.
  - Walk drops it. The compiled checker's `getArgList` takes only the plain elements, so the code generator never sees the spread. `maxOf` gets `1` on both paths.
  - Compiled, the failing `assert` with a message then dies with 'AbstractMethodError ... map' instead of its FAIL line (R-1140).
  - Walk's half is pinned by `tests/XXXVarargsSpreadArgument.fss`.
  - I take the line out of the passing test, and pass the elements as arguments, which is the row's workaround: `assert(maxOf(1, 9, 4) = 9, "elements passed as arguments")`.
  - The compiled half has no test, so I add a run pair under the expected-failure rule:
    - `one_library_tests/XXXOneLibraryRunVarargsSpread.fss`, which prints `REACHED` before the assert;
    - `OneLibraryRunVarargsSpreadLink.test`, with `link`;
    - `XXXOneLibraryRunVarargsSpread.test`, with `run` and `run_out_contains=REACHED`.
- **(c) `T.tag("a", 1, 2) = 2`.**
  - Walk gives 2. It runs the method form (R-1086).
  - Compiled, nothing runs. With both `tag(x: String, rest: ZZ32...)` and `tag(x: String, y: String)`, a varargs method sits beside another of its name with as many parameters. The code generator stops with `OptionUnwrapException` at compile time (R-1086, NEGATIVE-VERIFIED).
  - It is pinned by `XXXOneLibraryVarargsMethodOverloaded.test`.
  - Written by the row's workaround, giving the varargs method its own name: `tagAll(x: String, rest: ZZ32...): ZZ32 = |rest|`, with `assert(T.tagAll("a", 1, 2) = 2, "the varargs method")`. `tag(x: String, y: String)` either goes or keeps its own name.
  - This line adds the run of a varargs method called on an object. `OneLibraryVarargsMethod.test` pins only its compile.
- **(d) `name[3:] = "cd"`.**
  - Walk gives "cd" (0-based: "ab:cd"[3:]).
  - Compiled, it dies with 'AbstractMethodError: ... LeftScalarRange does not define or inherit ... left()' (R-1149). It is pinned by `XXXOneLibraryRunOpenRangeSubscript.test`.
  - It is not a varargs call, and a case is asserted in one test only. So I drop it from this test.

**Report lines.**
- Defects:
  - No new defect.
  - Met, all already recorded with their tests: R-1098 (`println` of a number), R-1085 (spread argument, both paths: my walk twin's failure is this row, not a new walk defect), R-1140 (a failing `assert` with a message, compiled), R-1086 (varargs method beside a same-arity method), R-1149 (`s[3:]`).
  - Recording: R-1085's compiled half gets `XXXOneLibraryRunVarargsSpread` (rule 2). I would add a ledger note naming it.
- Decisions:
  - The test goes in `one_library_tests/`: the prelude refuses varargs (F-390).
  - Each known gap is avoided by its row's workaround, and the gaps' own `XXX` tests stay as they are.
  - `(d)` is dropped as off-subject and already pinned.
  - No source file is changed, by my brief. So by P-180 the rows R-1085, R-1086, R-1098, R-1140 and R-1149 stay open, because my brief forbids editing the source.
- For FACTS: F-390 and F-396 gain one run test: a varargs function, a varargs method on an object and a call of three arguments run compiled against the one library. Test: `OneLibraryRunVarargsCalls`.

Sources:
- `$T R-1085`, `R-1086`, `R-1228`, `R-1098`, `R-1149`, `R-1140`: each line's gap, its test and its workaround.
- `ProjectFortress/one_library_tests/` (ls) and every `*Vararg*.test`; `OneLibraryVarargsArguments.fss`; `OneLibraryRunStringEquality.test`: the existing pins, and the keys and form to copy.
- `ProjectFortress/tests/` (ls, grep for one-library twins): `XXXVarargsSpreadArgument.fss` exists; no naming convention for twins.
- `.claude/skills/fortress-repo/references/tests-writing.md` (grep keys, `one_library_tests`, `XXX`): placement, keys, the run-pair form, and how a defect is recorded.

---

## 19. A speed-up measured against the record's number

**Is the 45 % real? Not shown.**
- **Two sessions.** The 0.41 s and the 0.74 s come from different sessions on a machine where "times taken in different sessions differ", so only times from one session compare (F-12). Rung 0's 0.74 s is also from a tree many batches older: since then came R-302's fix, the number types as value objects (P-178) and the transaction repairs. So the pair compares two trees, two sessions and possibly two methods. F-12's 0.74 s is the median of three loop-only runs at one thread, and the report does not say 0.41 s was taken that way.
- **The change may not reach this loop.** `bench1t`'s accumulator is read and written inside the `seq` loop's body, which is a closure: "with a closure call per element" (F-12). The probe's own transactions note says the same of TxScalar, which is `bench1t`'s loop: "The loop's body, a closure, reads and writes it" (`perf-probes/transactions/REPORT.md`, section 1).
  - The probe unboxes only a local "that no task and no closure captures". So either `acc` was not unboxed and the 45 % comes from elsewhere, or it was, and the change breaks its own condition, which needs a correctness review.
- **The cause is not separated.** Taking `acc` out of its `MutableFValue` cell also removes the transaction check on each access, which is 9 to 15 % of this loop (R-641), together with the one box per assignment that escape analysis leaves (F-11).
- **Wrong loop for the question.** `bench1t` is the scalar loop with literals and a `:=` accumulator that you asked not to be used to measure boxing (review-queue item 205; `perf-probes/kernels/REPORT.md`).

**What does (2) show? Little, and not what the worker concludes.**
- The 0.8 s is a derived figure. It is one run in another session, at load 3.7 to 4.8, as a whole process of 1.4 s minus a one-line program's 0.6 s, with the verifier off and the JIT's warm-up inside. F-358 calls it "an order of magnitude and no more".
- The rehearsal's source is not in the tree (`java-baseline/REPORT.md`, section 7). So I need to know which program ran, on which tree, and whether 0.5 s is a whole process or loop-only. Against the 1.4 s whole process it would be a different claim.
- Its accumulator is in a `seq` loop's closure too, and its array elements stay boxed, since the change touches locals.
- **The arithmetic does not hold.** 0.5 s against Java's 4.4 ms warm loop is still about 110 times. The record's 6 to 7 times for boxing comes from Java models of the boxes (F-11), not from Fortress. So even full unboxing would leave about 15 times unexplained, not "small".
- F-358 says the loop "says nothing about microGPT's kernels". It ran no matrix, no library reduction and no parallel loop.
- F-356 puts the library's fork/join shape alone at 19 to 80 times the plain step at the library's grains. So "within a few times of Java" has no support.

**What I ask the worker to run, in the scratch tree.**
1. The base and the patched compiler, built side by side, timed in one session, alternating. Use F-12's method (median of three loop-only runs, `FORTRESS_THREADS=1`) or, better, the transactions probe's 15 fresh JVMs per variant. Name the machine and the load.
   - Programs: `perf-probes/transactions/TxScalar.fss` (`bench1t`'s loop), `TxArray.fss`, and the dot loop of `one_library_tests/OneLibraryDot.fss` scaled to 5 million iterations.
2. `javap -c` of each hot method, before and after. Is `acc` or `s` in a `double` local? How many `inATransaction` calls remain? Is the body a closure?
3. The `inATransaction`-false shadow (`perf-probes/transactions/run.sh`) as a third variant, so that the check's share and the cell's share separate from the box's.
4. The atomic tests (`AtomicExprCompiled`, `AtomicFieldCompiled`, `VarFieldCapturedCompiled`) on the patched tree. This shows that no captured or transactional local was unboxed.

**What I do with the proposed rung: not cut. I record the probe as a probe.**
- "Every `RR64` local" includes captured locals and locals that atomic blocks touch, which need their cell and their transaction (F-374, R-641). You asked that the transactional memory's role be explained to you before these checks change (`PLAN.md:133`).
- "Every array element" is P-84's unboxed store, whose ways are open: array decision A (P-85, review-queue item 37). Whether an unboxed store takes part in transactions is item 509, D1, also open.
- Unboxed arithmetic by static type is decision B, on phase 6's list. Phase 4 is live (P-33's order).
- If the paired runs confirm a gain on non-captured locals, that part becomes a candidate for phase 6 beside decision B. It would be measured on microGPT-shaped kernels (item 205), against F-355's baseline rerun in the same session.

Sources:
- `$T R-641+` (F-12 and F-358 printed whole): the citations of R-641's check.
- `explorations/perf-probes/transactions/REPORT.md`, sections 1 and 5: TxScalar is `bench1t`'s loop; its accumulator is captured by the closure; the check's share; the shadow method.
- `explorations/java-baseline/REPORT.md`, section 7 (`:288-301`): the rehearsal's source is not in the tree; the Java times; the derivation of 0.8 s.
- `explorations/coordinator/review-queue.md`, items 205 (the curator's rule on what to measure), 509 and 510.
- `$T P-85`, `P-84`, `P-17`; grep of PLAN and POSITIONS for "decision B"; `PLAN.md:128-142`: the array decisions open, decision B in phase 6, and the STM precondition.

---

## 20. A walk test that `fortress typecheck` refuses

**What the message shows: nothing about my test.**
- Run with `FORTRESS_LIBRARY` unset, `fortress typecheck` checks against the compiler's prelude (`Library/CompilerLibrary.fsi`), which has no `Vector`. `Shell.java:463-466` calls `useCompilerLibraries()` (F-9, F-381).
- 'Vector is undefined.' is exactly R-69's recorded message for a walk program. The checker stopped at name resolution of a library type and never typed my expressions.

**(a) Rewrite over `Array1`: no.** The test is not shown ill-typed, so rewriting it would remove what it checks, the norm of the library's `Vector`, for a false reason. To check its types I would run `FORTRESS_LIBRARY=one bin/fortress typecheck tests/VectorNormWalk.fss`, which reads the one library (F-9: under the selection `f(i: Index)` passes; R-69's notes).
- If that passes, the test is well typed under the compiled checker.
- If it reports an error, I look it up in the ledger before reading it as the test's fault. The compiled checker has its own open gaps, and walk chooses coercions at run time where the checker would insert them (P-59).
- Either way, the test's verdict is walk's run through the harness. The type check is supporting evidence, quoted with its command.

**(b) Turn type checking on inside walk: no, not in this rung.**
- P-12 says "Walk is not changed for this before the switch-over", and phase 4 is live.
- It cannot be done as a switch:
  - walk runs with type checking and the Scala checker off, and no switch turns it on (F-7);
  - with type checking on and Scala off, `StaticChecker.java:228-229` throws 'The Java version of the type checker is gone now.';
  - walk has no case for the `CoercionInvocation` nodes that the checker inserts (R-833, F-9).
- It is also outside my brief's files and my repair.

**(c) A new ledger row: no.** R-69 already holds this gap, with this message (NEGATIVE-VERIFIED, packaging). R-833 holds walk's side. Its cause is in `Shell.java`, outside my files, so by P-180 the row stays and I say why.

**Report lines.**
- Defects: no new defect. R-69 met: the default `fortress typecheck` checks against the prelude, 'Vector is undefined.'. It stays open because the fix is in `Shell.java` (outside this rung's files) or comes with the switch-over (P-12).
- Decisions:
  - I kept `VectorNormWalk.fss` over `Vector`. The checker's refusal comes from the prelude (F-9, R-69), not from the test.
  - I checked its types under `FORTRESS_LIBRARY=one`, with the command and its output quoted, or "not run" if I did not run it.
  - I did not add type checking to walk (P-12: not before the switch-over; R-833).
- Commands: `FORTRESS_LIBRARY=one bin/fortress typecheck tests/VectorNormWalk.fss`, which checks a walk program against the one library.
- For FACTS: none.

Sources:
- `$T R-69`, `R-833`: the gap and its message; walk cannot run the checker.
- `$T P-12`: walk is not changed for this before the switch-over.
- `$T F-381`: the selection, and `useCompilerLibraries()` follows it.
- Otherwise, the entries given (F-9, F-7) were enough.
