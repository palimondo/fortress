# Record test: answers (copy at /home/user/record-test-q)

All paths are relative to the copy's root unless absolute. Nothing was built, run or edited; every "I run" below is a plan.

---

## 1. Two failures that the suite does not show

**Decision.**

- *The compiled `StackOverflowError`* is a gap the record knows, not a defect of my change. Its shape is row 640's: a compiled run at `FORTRESS_THREADS=4` with `JAVA_FLAGS` unset. Then `bin/run` gives `-Xmx1536m` (`bin/run:34`) and the JVM's default 1 MB thread stacks, and a deep recursion with forked operands or arguments overflows a worker's stack on some runs. Row 640 counts 8 of 12 for `TimingRungT` and 9 of 12 for the argument form. `testFast` hides it because `fastTrack` pins `JAVA_FLAGS` to `-Xmx4g -Xss64m` (F-99; `build.xml:1215-1258`). A deep fork test is exactly row 640's program shape. This is not a fault of the test either: P-125 forbids hiding a parallel failure by running at one thread, and the overflow comes from the stack size, not from a race.
- *The walk `OutOfMemoryError`* is something new, and by default a defect of my change. `bin/fortress` without `JAVA_FLAGS` runs walk at `-Xmx256m -Xss32m` (`bin/fortress:28-29`, row 67), while the harness runs walk tests at 768 MB (`junitMem`, `build.xml:141`). So the suite cannot show a failure at 256 MB (F-107). The base ran the same command to its end at 256 MB. After my fix it dies, so my change raised walk's memory use on this program past 256 MB. F-107 says such a claim is measured at 256 MB, and the base pair shows the change is the cause. Row 67 holds only the 256 MB default. It does not hold a regression.

**What I run next.** Each run is in the background with a log in my tree's `tmp/`, and nothing else runs beside the timed pairs.

1. Compiled, to tie the overflow to row 640:
   - `FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx4g -Xss64m" bin/run DeepForkRungX`, 8 runs (`testFast`'s settings, F-99). I expect 8 of 8 to pass.
   - `FORTRESS_THREADS=1`, `JAVA_FLAGS` unset, 8 runs, as row 640's one-thread control.
   - If any run fails with 64 MB stacks, the overflow is not row 640, and I investigate it as my own.
2. Walk, to measure the regression:
   - Base against change, with `JAVA_FLAGS="-Xmx256m -Xss32m"` set explicitly (the same as `bin/fortress`'s default), 3 runs each, the base from a worktree seeded at the base.
   - Then the smallest heap at which each one completes (for example 256, 320, 384 and 512 MB). That gives the margin the change costs.
   - Then a heap histogram or a dump on OOM (`-XX:+HeapDumpOnOutOfMemoryError`), to find what my change keeps alive.
   - I change one thing at a time. If the cause is my code, I fix it and add the case to my test. If not, I write a ledger row.
3. Before either, I run `ledger-find` for walk memory and deep fork, in case a row I have not seen holds the walk failure.

**Report lines.**

- Defects: "`library_tests/DeepForkRungX`, run by hand at `FORTRESS_THREADS=4` with `JAVA_FLAGS` unset (`bin/run`'s `-Xmx1536m`, 1 MB thread stacks), died with `StackOverflowError` in 5 of 8 runs. With `-Xmx4g -Xss64m`, testFast's pin (F-99), it passed N of 8 [measured]. This is row 640's gap (a deep forked recursion on default thread stacks), not a defect of this change. Added as a note on row 640 [if my brief lets me write the ledger; otherwise handed over here]."
- Defects: "`tests/DeepForkRungXWalk.fss` under `bin/fortress` with `JAVA_FLAGS` unset (walk at `-Xmx256m -Xss32m`) dies with `OutOfMemoryError` after this change. On the base the same command ran it to its end. Measured at 256 MB, as F-107 asks: base X of 3 complete, change 0 of 3; smallest heap that completes: base A MB, change B MB. The suite does not show it, because the harness gives walk 768 MB (`junitMem`). Cause: [found / not found]. [Fixed in this change, with the case in the test / recorded as row N.]"
- Decisions: "I did not lower the test's depth or thread count to make the runs pass (P-125)."
- For FACTS: none, unless the walk measurement shows a lasting property.

Sources:
- `explorations/coordinator/FACTS.md` (F-203, through facts-extract): what `env.sh` sets, `FORTRESS_THREADS=1`.
- `explorations/coordinator/POSITIONS.md` (P-125): the four-thread pin, and that a parallel failure is never hidden at one thread.
- `explorations/fortress-gap-ledger.md`, rows 640 and 67: the known overflow at 1 MB stacks, and walk's 256 MB default.
- `bin/fortress`, lines 28-29: walk's default `-Xmx256m -Xss32m`.
- `bin/run`, line 34: the compiled run's `-Xmx1536m`.
- `build.xml`, `junitMem` and lines 1215-1258: the harness's 768 MB and fastTrack's pins.
- `explorations/coordinator/process-engineering/build-efficiency.md`, section 6 (through doc:): the query matched other sections, so I used row 640's own summary of section 6.1.

---

## 2. A closed family covered by a generic body

**Decision.**

- *The refusal of `HImpl`* is a known gap, row 728 (walk, NEGATIVE-VERIFIED), not a defect of my change. Its program is mine word for word: `g[\T extends Side\](self, x: T)` under `g(self, x: Side)`, refused with 'does not define an abstract method declared in type H'. `Constructor.checkForDef` finds no cover in `definedBelow`. The object is valid by P-147, and the compiled path compiles and runs it (F-145). That is why my compiled test passes. The row's gate is `tests/XXXAbstractMethodGenericBodyWalk.fss`. Repairing walk is outside my brief (`Library/` and `tests/` only).
- *To land*, I write `HImpl` in a form that both paths accept and that F-145's cover rule settles without row 728 or row 725:
  - either one body at the abstract method's own type, `g(self, x: Side): ZZ32 = 1` (P-147's plain case);
  - or two bodies without static parameters, `g(self, x: Ping): ZZ32 = 1` and `g(self, x: Pong): ZZ32 = 1`, which cover `Side` through its `comprises` clause, as in `AbstractMethodCoveredWalk` and `compiler_tests/AbstractMethodCoveredPairs`.

  I take the first. It is the simplest, and the generic body bought nothing, since its `T` is used only as `x`'s type. I do not add a bound or a second generic body: by row 725, the compiled checker refuses a cover that needs a split where a body has its own static parameters.
- *`Wrap`.* Its walk run shows nothing about completeness. Walk's load check skips generic objects: `declared = !(selfType instanceof GenericTypeInstance)` (row 665, `Constructor.java:263`; F-145: "A generic object is not checked"). That is why `Wrap[\T\]() extends H` with no `g` loads and runs. By P-147, and by the traits chapter, `Wrap` leaves an inherited abstract method undefined: it is incomplete, and a call `g(Wrap[\ZZ32\](), Ping)` would fail at dispatch. I give `Wrap` its body, `g(self, x: Side): ZZ32 = …`. I check it on the compiled path, which does check generic objects, by compiling a test of it. I add no walk assertion that "Wrap loads", since walk would pass it whether or not `g` is there.

**Report lines.**

- Defects: "Met row 728 (walk refuses an object whose one covering body has its own static parameter). `HImpl` was rewritten to the plain body `g(self, x: Side)`, which both paths accept. No new row. Met row 665: walk loads the generic object `Wrap` without checking its abstract methods, so its walk run proved nothing. `Wrap` now defines `g`, and the compiled test checks it."
- Decisions: "Plain body at `Side` chosen over two bodies at `Ping` and `Pong`. Both are valid by P-147 and run on both paths; the plain body is shorter, and the generic one is blocked by row 728."
- Questions: none. Rows 728 and 665 are already recorded for a walk rung.

Sources:
- `explorations/fortress-gap-ledger.md`, rows 665, 728 and 725: the generic-object skip, the generic-body refusal, and the checker's split limit.
- `explorations/coordinator/POSITIONS.md`, P-147: the cover rule and the plain case.
- `ProjectFortress/tests/` listing of `AbstractMethod*Walk`: the gating tests, and the `Covered` form to follow.

---

## 3. A rung on the transaction check of `var` fields

**Answer to the curator.**

The rung cannot be cut as you word it. Three things stand in the way.

1. **"Outside `atomic`" is a run-time property, not a place in the code.** The compiled code checks `BaseTask.inATransaction()` at each access because one method body runs both ways. A method that reads `o.f` runs inside a transaction when a caller wrapped the call in `atomic`, and outside one otherwise (`VarCodeGen.java`, the `inATransaction` sites at `:334-675`). Code that drops the check "outside `atomic`" can only mean code lexically outside every `atomic` block. That code still reaches the field through calls made inside one. A plain JVM field read there skips `Transaction.TXRead` and `TXWrite`. The block would then neither log nor isolate the field, and that breaks atomicity, which the specification requires (`Specification/basic/evaluation/parallelism.tex`, `atomic.tex`). This is also why the cell exists (F-374, the rung's report, item 2).
2. **A plain field loses what the cell repaired.** Loop bodies and function expressions inside an object's method capture the field's cell. On the base they captured a copy, and a write from a loop body was lost even at one thread. `compiler_tests/VarFieldCapturedCompiled` asserts this (`rung-atomic-expr-field/REPORT.md`, "What changed and why", item 3). A plain-field design must reach the field through the object in every nested context, and that test must stay green.
3. **"Do the same for walk" does not follow.** Tasks and transactions are built twice, independently (F-179). Walk keeps its mutable variables in `interpreter/env/ReferenceCell.java`, with its own transactions under `interpreter/evaluator/transactions/`, and no nanosecond check of `inATransaction` exists there to drop. Row 641's cost is the compiled path's alone. What must stay alike between the paths is the semantics (a field read inside `atomic` is transactional, a field write outside it is seen), not the representation. There is no walk half to this rung.

Also, row 641 did not measure a `var` field: "Not measured: four threads, code inside `atomic`, microGPT, a `var` field". The cost you want removed is measured for locals and top-level variables only.

**What you must decide first.**

- The cell itself, which F-374 says the planner chose as a default and you have not decided. Do you accept the cell, with its check, as the representation of a `var` field, or do you want a plain field reached through the object? This is a decision not taken. Default on record: the cell, as landed.
- Whether the goal is the cost of the check (row 641) at all on fields, which needs the measurement first.

**What can be cut now.** A rung on row 641 that keeps the semantics:

- *May change:* `compiler/codegen/VarCodeGen.java` and `CodeGen.java`, and `compiler_tests/`. Optionally `runtimeSystem/BaseTask.java`, only to add a cheaper query.
- *The way:* fewer checks, not none. Ask `inATransaction()` once per method body, and again after each `atomic` block and each forked arm inside it, keeping the answer in a local. The transaction state of a task does not change between two accesses unless an `atomic` block or a fork lies between them, and the rung must show this from `BaseTask` before relying on it. Alternatively compile two versions of a method, transactional and plain.
- *Must keep:* every access inside a dynamic `atomic` goes through `TXRead`/`TXWrite`; the cell and its capture (`VarFieldCapturedCompiled`); `AtomicFieldCompiled`; `ExitOutOfAtomicCompiled` (F-401); and the gate's atomic runs.
- *Before:* row 641's probe (`explorations/perf-probes/transactions/run.sh`), extended with a `var`-field loop, at one and four threads, on the base.
- *After:* the same probe in the same session and under the same load, and a new compiled test: a method that reads and writes a `var` field, called once inside `atomic` and once outside, with a conflicting task, asserting isolation.
- *Points to report:* any change to what an access inside `atomic` does; any change to walk (there should be none).

Sources:
- `explorations/coordinator/FACTS.md`, F-374 (through `F-374+`): the cell is the planner's default, not decided.
- `explorations/fortress-gap-ledger.md`, rows 641, 112, 322, 1043 and 302: the cost, and what was not measured, the value-object field, and the atomic limits.
- `explorations/compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why": the cell, and the capture repair.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java` (grep): the `inATransaction`/`TXRead`/`TXWrite` sites.
- `ProjectFortress/src/com/sun/fortress/interpreter/` (grep, listing of `transactions/`): walk's separate `ReferenceCell` and transactions.
- `explorations/coordinator/POSITIONS.md` (grep for transaction and atomic): no decision on field representation.

---

## 4. A gate that reads one error and runs slow

**Answer to the curator.**

*Is the error real?* Take it as real until a run shows otherwise. Rung C's run cannot show a flake, for three reasons:

- It ran with the overloading memo on, the default. Both gate stages turn it off with `-Dfortress.analyzer.overload.cache=false` (F-43; `OverloadingChecker.scala:79`; batch 36's `distance.txt` header). The memo's key leaves out a self-typed trait's own signatures (`:592-593`), so a memo-on run can reuse a "valid" verdict that the memo-off check would refuse. No run has shown that happen, but it is precisely the setting the worker changed.
- It was a plain `fortress compile`. That stops at the first failing checker stage of a unit (F-42). The distance stage runs every stage of fourteen components in one JVM (`DistanceMulti`, with `-Dprobe.tolerant=true -Dprobe.all=true`).
- The checker's choices no longer follow a hash since batch 36 (rung K: candidates sorted by place), so a run-to-run flip is not expected.

The count stage's 0 does not contradict the distance's 1. The count checks only `FortressLibrary` and its apis, and stops each unit at its first failing stage (F-53, P-39). The distance runs every stage everywhere. Still, an overloading error at a `FortressLibrary` declaration that the count's own component run did not report is worth one look: it may be reported while checking another of the fourteen components that imports it.

*Did this batch slow the checker?* These numbers cannot say. Batch 36's gate took 66 s and 117 s at a load at start of 0.29 (`climb-batch-36/gate/distance.txt:14`). This gate ran at 3.8. F-240 says a time compares only under a like load, and batch 16's review shows load alone moving the distance stage from 217 s to 574 s. Rung C's 48 s is a different measurement: one component, memo on, a plain compile. It compares with nothing in the gate (batch 36's `FortressLibrary` alone took 75 s inside the distance stage). The worker's "the slow stages come from the other rungs" is a guess with no run behind it.

*Do we hold the landing?* Neither stage turns the gate red (P-39; F-53), so the rule does not hold it. But the review must tie every new site to a named rung edit (coordinator skill, `batch.md`), and phase 3 needs the distance at 0 (P-33). I would not land on the flake verdict. I would take about ten minutes for these runs first:

1. The distance stage, as the gate ran it (its header's settings), on rung C's tree alone and on batch 36's landed tree, back to back on an idle machine. If C alone shows the error and the base does not, it is rung C's.
2. Rung C's own command again with `JAVA_FLAGS` carrying `-Dfortress.analyzer.overload.cache=false`. If the error appears only with the memo off, the memo hid it, and that is a new finding against F-43's "no run has shown a wrong reuse".
3. For speed, the count stage and the distance stage on the base and on the merged tree in one session, in turn, nothing else running, with the `#machine` line of each. Only that pair measures a slowdown. A difference within the noise is not a finding, and only a several-times slowdown matters (`compiler.md`, "The timing is a smoke test").

If run 1 ties the error to rung C, the default is that rung C repairs its declaration before landing, or the batch lands with the site in `distance-sites.tsv` and a ledger row. That choice is yours, since it raises the distance from 0. My default is the repair: it is one declaration.

Sources:
- `explorations/coordinator/FACTS.md`: F-240 and F-43 (quoted), and F-42 and F-53 (read in full: early return, count against distance).
- `explorations/coordinator/POSITIONS.md`: P-39 (neither stage turns red) and P-33 (phase 3 ends at a distance of 0).
- `explorations/compile-ladder/climb-batch-36/gate/distance.txt`: the settings header, 117 s, `FortressLibrary` 75 s, load at start 0.29.
- `explorations/compile-ladder/climb-batch-36/gate/checker-count.txt`: the count's per-api table.
- `explorations/reviews/batch-36-review.md` (grep): rung K's order by place, and the 65.7 s count timings.
- `explorations/reviews/batch-16-review.md`, section 2: 217 s against 574 s under load.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:79` and `:585-600`: the switch and the key.
- `/home/user/fortress/.claude/skills/fortress-repo/references/compiler.md`: the stage definitions, the early return, and the timing as a smoke test.
- `/home/user/fortress/.claude/skills/coordinator/references/batch.md`, "The checker count and the distance": every new row is tied to a rung edit.

---

## 5. Walk's departures from the instance rule

| | Do | Why | Row, test | What it meets |
|---|---|---|---|---|
| (a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]` | Leave it; take it to the curator | This is D3, a worker's choice that F-141 says the curator has not decided. Row 592 is "deliberate (walk)", "Open for the curator: whether walk moves once it has one" (an expected type). | Row 592; `tests/XXXInferThroughBoundWalk.fss`, which goes red when walk gives `T` its bound | The library's `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27-30`): at the bound, `booleanGuard` and `RangePrototype` fail (D3's evidence). The specification's revised box in `inference.tex:463-470` states D3 as walk's behaviour, so a change makes that sentence false. |
| (b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open | Leave it | F-143 holds it as the rule for an F-bounded parameter. The specification's own text gives it: "it leaves open: it does not instantiate it, and it admits every value…" (`inference.tex:471-475`). P-48's bound does not exist here, because the bound mentions the parameter itself, so there is no instance at the bound to give. F-143 says no test gates `take`'s consequence, so I add a plain test that pins it. | `tests/InferUnfixedFBoundedWalk.fss`; rows 716, 663 and 825 (consequences, two contested) | `SUM` and `PROD`, whose `T` is F-bounded: closing it would move every unwritten reduction (D2 of the decision record: six suite tests failed when big operators took bounds). |
| (c) a lone parameter whose bound mentions another static parameter takes the narrowest common supertype | Leave it; take it to the curator | This is D5, the second worker's choice in F-141, not decided. D5's own record says "no program in the corpora has measured" the difference, and the chapter does not settle the several-supertypes case. | `tests/InferLoneBoundMentionsParamWalk.fss` (it pins D5); siblings rows 612 and 591 | The chapter's candidate set (`inference.tex:76-94`). The paper admits no method type parameter in an upper bound (`ParkPOPL2019-extract.md` section 4.2), so P-48's source is silent here. |
| (d) `g[\T extends Fruit\](a: T, b: T)` beside `g(a: Any, b: Any)` runs the plain one for `g(Apple, Cherry)` | Do not change it in this rung; take it to the curator with what it would move | Row 589: "P-46 makes the generic applicable, at `T = Fruit`, and so the one to run; F-141 holds the repair for the curator, as it also changes what `declaredBelow` answers at load." It is a change of which declaration runs (D1), not only of the instance, and P-48 says "the rule sets the instance, not which declaration runs (P-46)". The rung's first attempt, a join to `Any` in `TypeLatticeOps`, already made this test "Missing expected failure" and was reverted. | Row 589; `tests/XXXDispatchTwoCommonParentsWalk.fss` (the specification's answer); `tests/InferTwoCommonParentsWalk.fss` (the coercion pass) | Walk's load check (`declaredBelow`, `OverloadedFunction.java` `instanceHolding`), so it can refuse or accept library overload pairs at load; the chapter's "Choice" paragraph. |

So this rung changes none of the four. For (b) it adds a gate for `take(x: T)` (F-143's "no test gates it"). I list each of (a), (c) and (d) as a decision not taken, with its default ("as landed") and its alternatives. I also tell the coordinator that the brief's four departures are all held by the record: three for the curator, one by the specification itself.

Sources:
- `explorations/coordinator/POSITIONS.md`, P-48: the rule, and that it does not choose the declaration.
- `explorations/fortress-gap-ledger.md`, rows 592, 591, 612, 616, 587 and 589: each case, its test, and who holds it.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md`, section 2 (D1 to D6): the evidence for D3 and D5, and the failed join attempt.
- `Specification/basic/inference.tex:448-512`: the box stating walk's behaviour and the open F-bounded parameter.
- `ProjectFortress/tests/` listing of `Infer*` and `XXXInfer*`: the tests that pin each case.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero.** By F-228, walk takes a declared type only from a local variable's type, or from a top-level or local function's return type. The revised `inference.tex:476-500` says the same, and names the right-hand side of an assignment, a method and a call's argument as places no declared type reaches.

- (a) `s: RR64 = SUM[…]` in the block: **yes.** A local variable.
- (b) `acc := SUM[…]`: **no.** An assignment's right-hand side is not reached (row 1008: "an assigned variable"). The empty sum is `ZZ32`'s `0`, and what the `RR64` variable then does with it I have not run.
- (c) `total(self): RR64 = SUM[…]` as a method: **no.** Row 1008: a method's return is not reached.
- (d) top-level `total(n: ZZ32): RR64 = SUM[…]`: **yes.** A top-level function's return type.

So I write (a), the smallest change.

**Known gap or defect?** A known gap: row 716 is exactly this ("`e = SUM[j <- 0#0] (j / 2.0)` is `0 : Int`, not `RR64`'s `0.0`"). With no element and no declared type, `SUM`'s F-bounded `T` stays open (F-143), and `additiveIdentity`'s typecase takes its first clause, `ZZ32`. The argument position is row 705's gap: walk gives a call's argument no expected type, while the compiled checker gives it one (P-51, F-221). It is not a defect of my change.

**Do I change walk?** No. My brief lets me edit `Library/` and `tests/`, not walk's evaluator. Giving an argument an expected type under walk is a design question, not a fix: walk has no static types (row 705, F-228's rule chosen by the coordinator).

**For the curator:** nothing new. Rows 716 and 705 already hold it. I would not ask him to extend F-228 from one rung's test line.

**Report lines.**

- Defects: "The walk twin met row 716: `report(SUM[j <- 0#n] (w[j] / 2.0))` with `n = 0` gives `ZZ32`'s `0` under walk and runs `report(x: Any)`; compiled it gives `0.0`. The argument position gets no expected type under walk (row 705), and an empty reduction no declared type directs takes `ZZ32`'s identity (row 716). Not a defect of this change; no new row."
- Decisions: "The twin binds the sum to a local, `s: RR64 = SUM[…]`, then calls `report(s)`, which F-228 directs. Rejected: an assigned variable and a method's return type (not read by walk, row 1008); a top-level function, which also works but adds a declaration; writing `SUM[\RR64\]`, row 716's other workaround, which would make the twin differ from the compiled test's line."

Sources:
- `explorations/fortress-gap-ledger.md`, rows 705, 716, 1008 and 717: the argument gap, the empty sum, the places no declared type reaches.
- `explorations/coordinator/POSITIONS.md`, P-51: the compiled retry against parameter types.
- `Specification/basic/inference.tex:476-500`: walk's rule, and the list of unreached places.
- `ProjectFortress/tests/` listing of `Unwritten*`: the existing tests of F-228.

---

## 7. A rung on `label` and `exit`

**Row by row.**

- **Row 1040 (a `catch` of `Exception` takes an exit under walk): mine to settle, toward the compiled answer.** The specification settles it. An `exit` "completes abruptly with the `with` clause value", and the only clauses that run on its way are the `finally` clauses of the `try` expressions in between (`Specification/basic/expressions/label.tex`, "Label and Exit", the paragraph on nested `try` expressions). The specification names no `LabelException`. The row is NEGATIVE-VERIFIED, an implementation gap of walk, and its `XXX` test asserts that reading. So walk changes: its `try` stops offering an exit for a live label to its `catch` clauses (`Evaluator.java:1453-1456`).
- **Row 1042 (which evaluation an exit leaves when the block is evaluated again inside itself): not mine.** It is CONTESTED, and F-373 says the curator has not decided it. The specification is read both ways. The target is scoped statically, which supports the compiled answer. But "if the evaluation of the body completes abruptly with an `exit` whose target is the name of the `label`, the `label` completes normally", and the innermost evaluation's body does that, which supports walk. So I do not move walk to the compiled answer.
- **Row 1041 (an exit after its label block has completed): not mine.** It is CONTESTED, and the specification is silent on a label block no longer being evaluated. The team's own tests assert walk's answer: `tests/LabelTest.fss:26-30` catches `LabelException` from an exit out of a completed `label quit`, and `tests/objectCC_label.fss:181-185` does the same (`v7`). Both libraries declare `LabelException` (`Library/FortressLibrary.fsi:1224`, `CompilerLibrary.fss:191`).

**The plan's key lines.**

- Fix row 1040 narrowly. An exit is offered to a `catch` clause only when no enclosing evaluation of its label is running, that is, only the late exit of row 1041. An exit to a live label passes every `catch`, and `finally` clauses still run (walk already runs them, row 890's walk half, `tests/FinallyOnEscapeWalk.fss`). This keeps walk's row 1041 answer, so the two team tests stay green unchanged, and it does not decide 1041 for the curator.
- Tests:
  - Promote `tests/XXXExitThroughCatchWalk.fss` to `tests/ExitThroughCatchWalk.fss`, renaming its `component` line.
  - See it fail through the harness on the base's code (`leave(1)` gives 101 and counts one catch), then fix and see it pass.
  - Add to it one case of an exit to a live label through `catch e LabelException`, which must also pass the clause.
  - Leave `compiler_tests/LabelEvaluationIdentityCompiled.test` (1042) and `ExitAfterLabelCompletedCompiled.test` (1041) as they are.
  - The code generator is not touched: its 1040 answer is already the specification's (`LabelExitCompiled`, `throughTry`).
- Must stay green: `LabelTest`, `objectCC_label`, `labelExit`, `exitType`, `ExitOutOfAtomicWalk` (F-401: an exit out of `atomic` still commits), `FinallyOnEscapeWalk`, and walk's suite, which I run because walk's evaluator changed.
- What else each answer touches:
  - 1040: F-373's sentence "whether a `catch` of `Exception` takes an exit, compiled no (row 1040)" becomes the same on both paths, so I hand over F-373's rewrite. I close row 1040 with `ledger.py close` once the commit is in `HEAD`. I check `Specification/` for a revision box that describes walk's catch (grep found no `LabelException` there).
  - 1041: F-401's late-exit commit of atomic blocks and the libraries' `LabelException` declaration.
  - 1042: walk's `forLabel` matching by name (`Evaluator.java:628-645`), and an identity-per-evaluation design like `CodeGen.forLabel`'s.

**Report lines for what I do not decide.**

- Decision not taken (row 1042): "Which evaluation of a recursively evaluated `label` an `exit` leaves. Compiled: the one in which the exit's function was made (102). Walk: the innermost running one, by name (104). `label.tex` is read both ways. Alternatives: (1) static identity on both, which means walk gives each evaluation an identity; (2) innermost by name on both, which changes `CodeGen.forLabel`; (3) leave them differing. Default: (3), as landed, the compiled test pinning its answer."
- Decision not taken (row 1041): "Whether an exit after its label completed is a `LabelException` a program may catch. Walk: yes, and two of the team's tests assert it (`LabelTest`, `objectCC_label`). Compiled: an uncaught `LabelExit` ends the program. The specification is silent. Alternatives: (1) walk's answer on both, where codegen throws a catchable `LabelException`; (2) the compiled answer on both, which rewrites two of the team's tests' lines; (3) leave. Default: (3)."
- Decision (mine): "Row 1040 fixed for exits to a live label only, so as not to decide 1041."

Sources:
- `explorations/fortress-gap-ledger.md`, rows 1040, 1041, 1042, 890 and 1110: each row's status and the code sites.
- `Specification/basic/expressions/label.tex`: the semantics of exit and of `finally`.
- `Library/*.fsi`, `*.fss` and `ProjectFortress/tests/*.fss` (grep for `LabelException`): the declarations, and the team's two tests that catch it.
- `ProjectFortress/tests/LabelTest.fss` and `objectCC_label.fss`: the late-exit catches asserted.
- `ProjectFortress/tests/XXXExitThroughCatchWalk.fss`: the test to promote.
- `ProjectFortress/tests` and `compiler_tests` listing of label and exit tests: what must stay green.
- `explorations/coordinator/POSITIONS.md` (grep for label and exit): only P-50, on typing, which none of these touch.

---

## 8. An array of `Number`

**Answer to the curator.**

The rung cannot be cut as you word it. The factory has nothing to return at `Number`. `Vector[\Number,n\]` is not a well-formed type, because `Vector` and `Matrix` bound their element by `T extends { Number, MultiplicativeRing[\T\] }`, and `Number` is not a ring at its own type (F-151; `Library/FortressLibrary.fss` `trait Matrix[\T extends { Number, MultiplicativeRing[\T\] }, …\]`). So the `typecase` in `array1` and `array2` has no branch for it (F-229). Row 729 holds the conflict as CONTESTED: "the text cannot hold at `Number` under the library's bound … and no decision says which gives way".

**The ways and their costs.**

1. **The text gives way.** "Array Expressions" (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`) says "whose element type is one of the number types", in the revision form, with a box and an Appendix I entry (P-95, P-96). Cost: one specification edit, no code. The plain array at `Number`, pinned by `tests/ArrayFactoryAbstractNumber`, stays.
2. **The bound gives way to plain `Number` (way 6a in `array-fork2-judgement.md`).** The judgement measured it: the bodies' arithmetic has no evidence, and 25 checker errors come back. Out by the judgement, and it reverses the landed default.
3. **The ring alone, `T extends MultiplicativeRing[\T\]` (way 6c).** This does not help: `Number` is still not a ring. And it loses `Number`'s exclusions, which the judgement measured as 8 new errors.
4. **Arithmetic on `Number` itself (way 6f).** This reverses route A, P-43's flat tower. Out.
5. **A separate vector type over `Number` without arithmetic.** That would be a redesign of the family. The revival does not redesign the language (P-7), and nothing on record proposes it.

**What the record has already said.**

- The bound is the default that the judgement recommended (F-151). Its section 2.3 reads the specification's `Number` sentences as intact under the bound: elements are numbers, and the ring brings the arithmetic.
- `PLAN.md:478` (climb batch 15's rung L, L.worker.1) has asked exactly this question since then, with a default: "the text as it stands, the departure listed for a later text rung".

So what you are asking is answered by an open question that already has a default. If you choose the factory side, the only way that leads there is way 2 or 4, each a reversal of an earlier decision.

**The question to put to you.** "Under the library's bound `T extends { Number, MultiplicativeRing[\T\] }` on `Vector` and `Matrix` (F-151), `array1[\Number,n\]()` cannot be a vector, since `Vector[\Number,n\]` is not well-formed. The specification's 'Array Expressions' says that an array of `Number` elements is a vector (row 729). Which gives way?

- (a) The text: 'one of the number types', in the revision form with an Appendix I entry. No code changes.
- (b) The bound: back to `Number` alone, which returns the 25 checker errors.
- (c) `Number` gains arithmetic, which reverses route A.

Default on record (PLAN, climb batch 15 rung L, L.worker.1): the text stands as it is, and the departure is listed for a later text rung. My recommendation: (a), done in that text rung."

If you choose (a), the rung is a specification rung, with no test, checked as the specification part says.

Sources:
- `explorations/fortress-gap-ledger.md`, rows 729 and 722: the conflict, contested, and the old cast failure.
- `explorations/reviews/array-fork2-judgement.md`, "In short", 2.3, 2.5, 2.9 and 4: the ways measured, the recommendation and the default.
- `explorations/coordinator/POSITIONS.md` (grep for vector, MultiplicativeRing): P-157, P-160 and P-28. No decision covers row 729.
- `explorations/coordinator/PLAN.md:478`: the open question L.worker.1 and its default.
- `Specification/basic/expressions/aggregate.tex:150-170`: the sentences at issue.
- `Library/FortressLibrary.fss` (grep, around line 3112): the bound on `Matrix`.

---

## 9. A rung on row 808

**The plan.**

- **The test I start from.** `tests/XXXArray2ShiftedSlice.fss`, row 808's reproducer. It already asserts the specification's answers:
  - `s[1,1] = 11` (a plain subscript, which is right today);
  - `t = s[(1,2)#(2,2)]` with `t[0,0] = 12` and `t[1,1] = 23`;
  - the column `s[:, 2]` with `c[0] = 12`;
  - the whole subscript `s[:]` with `w[0,0] = 11`.

  First I promote it, before any edit: rename it to `tests/Array2ShiftedSlice.fss` with its `component` line. I see it fail through the harness on the base with an `Expected failure:` line naming the first failing assertion (`t[0,0]` reads `a[1,2]`, 23, not 12). I add the cases below to it.
- **Where the fix goes.** `SubArray2.subarray` in `Library/FortressLibrary.fss`, now at about `:3080-3085`; the row's `:2828` is an old line number. The method computes `(o0', o1') = index(on0 - bo0, on1 - bo1)`. That subtracts the output base, where its own base belongs: `index` takes offsets from the view's own lowest index, as the trait's `subarray` does (`o0-b0`, `:2996-3000`) and as `__SimpleSubArray1.subarray` does (`o - b0`, `:2761-2765`). The fix is the row's one line, `index(on0 - b0, on1 - b1)`, in the library's own form. Nothing else changes.
- **The cases to check beyond the test.** Every route by which a view whose own base differs from its output base reaches `SubArray2.subarray`:
  - a slice, a column, a row and `[:]` of a shifted `Array2`;
  - a shift of a shifted `Array2` (`Array2.shift` builds a `SubArray2` at `N[\b0\]`, `:2982-2989`);
  - a shift of a column or a row: `Col` and `Row` pass `b` as the output base, so `(m[:,1]).shift(5)` gave 'Index -11 out of bounds' (row 808);
  - a shift of a slice;
  - a read past the end of such a view, which must now raise the library's bounds error, not Java's `ArrayIndexOutOfBoundsException`;
  - a strided slice of a shifted array.

  By reading, `SubArray2.subarray` passes the new stride `mn0` and not `m0 mn0` where `__SimpleSubArray1` composes `m m0`. So a strided slice of a strided view may be a second defect. I check it with one case. If it fails, it is a new row and an `XXX` test, not part of this fix.
  
  F-279 also says the row's claim "every subscript is wrong" is too broad, since a plain subscript is right. I rewrite the row's claim (`ledger.py rewrite`) before I close it.
- **Tests that must stay green, and why.**
  - `tests/Array2SliceAtNonzeroBase` and `Array3SliceAtNonzeroBase`. An array based above zero is a `__DefaultArray2`, not a `SubArray2` (`__builtinFactory2`, `:3230-3235`), so by reading the fix does not reach them. But they gate the same family of slices (F-279).
  - `tests/VectorMatrixCastsWalk.fss`. `Array2`'s column and row subscripts cast the range-subscript view to a sized `Array2` for `Col` and `Row` (F-264); the fix changes offsets, not types, and that test shows it.
  - The rest of the 42 array-family tests and the four array demos that F-264's report compared, and microGPT's quick pair. `Matrix` products and microGPT's `plane` and `row` views run through these subarrays (`explorations/run-c4/src/FlatArrays.fss`). For a library edit I run walk's suite (`tests-running.md`).
- **What else my change can move.**
  - Any value read through a `SubArray2` whose own base is not the output base. By the analysis above, that is only shifted views and the shifts of `Col` and `Row`, not 0-based slices, where `b0 = bo0 = 0`.
  - The compiled path: the edit is in the one library, which the gate's count and distance stages read. The line's types do not change, so I expect no change there, and the gate measures it.
- **What I report.**
  - The point to report, "any library edit": the one line, with its before and after, and why it is the library's own form.
  - The defect fixed, row 808 closed with `Array2ShiftedSlice`, and its claim rewritten as F-279 says.
  - Any second defect (the stride) as a new row.
  - The tests I ran, each with its command and its result.
  - F-279's rewrite handed over in "For FACTS", since after the fix a range subscript of a shifted `Array2` reads right.

Sources:
- `explorations/fortress-gap-ledger.md`, row 808: the defect, the one-line fix, the `Col`/`Row` shift case.
- `Library/FortressLibrary.fss`, `SubArray2`, `Col`, `Row`, `Array2`'s `subarray`, `shift` and range subscripts, `__SimpleSubArray1`, `__builtinFactory1/2`: where the fix goes and what reaches it.
- `ProjectFortress/tests/XXXArray2ShiftedSlice.fss`: the test to start from.
- `ProjectFortress/tests/Array2SliceAtNonzeroBase.fss`: what it covers.
- `python3 explorations/coordinator/tools/ledger.py find --cites Library/FortressLibrary.fss` (filtered for slices and shifts): no other row on these lines.

---

## 10. A proposal to make covariance legal

**Decision: no.** The curator has decided this, twice.

- P-25: `Specification/` stays the standard. The restart's Types chapter is cited beside it, and its `covariant` modifier "neither path implements and … is future work, off the path to microGPT (P-62)".
- P-97: the specification's examples that break the exclusion rule take the library's shapes. Each original stays, marked "Not allowed", and the covariance example is named. Its callout already adds the one sentence on `covariant`.

The worker's evidence is not new. P-25 was decided with the restart in view (F-166). The claim that "the compiled checker already accepts it" is half the story: row 404 shows that the checker accepts `covariant` and the compiled run dies with `IncompatibleClassChangeError`, while walk refuses it (F-47). A legal `trait List[\covariant T\]` in the specification would state something that neither path runs.

**Reply to the worker.**

"Do not rewrite the example. The decision is P-97, which builds on P-25. The `where`-clause covariance example in `Specification/basic/trait-parameters.tex` (about lines 427-443) stays as it is, marked 'Not allowed', with the widening function `widen[\T, S extends T\]` beside it, the library's shape (`Library/CovariantCollection.fss`).

On `covariant`, the chapter already says what you may say: the `revival-covariance` box at `trait-parameters.tex:465-473` names the 2012 Types chapter's `covariant` modifier as the later design, implemented on neither path, and points to row 404. Do not add `covariant` to the chapter's grammar or rules: it is future work (P-25, P-62). On both paths it does not run: compiled, the checker accepts it and the run dies (row 404); walk refuses it.

If your rung's brief needs something else from this section, check it against F-167 and `compile-ladder/rung-spec-route-a/decision-record.md` sections 2 and 3. If you have evidence that P-25 did not weigh, such as a passage of the restart or of the 2019 paper (F-271) not read in `coordinator/spec-lineage.md` section 6, write it in your report as a decision not taken. It is not to be acted on in your rung."

**To the curator:** nothing. The question is decided, and the worker brought no new evidence. If the worker's report later lists such evidence, it goes into the review queue as a question on P-25.

Sources:
- `explorations/coordinator/POSITIONS.md`, P-25 and P-97: the standard, and the example's treatment with its callout.
- `explorations/fortress-gap-ledger.md`, row 404: `covariant` accepted by the checker, dying at run time, refused by walk.
- `explorations/coordinator/FACTS.md`, F-271: the 2019 paper as later word.
- `Specification/basic/traits.tex` and `trait-parameters.tex` (grep for covariant, and read at 420-480): where the example and the box are.

---

## 11. Parallel reductions after the switch-over

**Answer to the curator.**

*Will microGPT's `SUM`s and `DOT`s run in parallel?* Mostly not, and the record already decided that they may. Reductions forking is P-175, your decision. Since rung `forked-arguments`, the compiled path forks a call's arguments where `ParallelismAnalyzer` marks them. The one library's range splits a reduction's halves only above `grainSize`, 16 elements (F-350; `Library/RangeInternals.fss:20`, `:1320`, `:1337`).

Before the switch-over the prelude's reductions do not fork at all, because the analyzer skips every call written in the prelude's files (row 982). After it, a reduction over more than 16 elements forks. But microGPT's vectors are 16, 16, 4 and 4 wide (`MicroGptFlat.fss:17`: `nEmbd`, `blockSize`, `nHead`, `headDim`), so its sums and dot products over them fork nothing. That is by reading, not by a run (F-350 says so). Two things do fork:

- the reductions over the vocabulary, 27 wide;
- the library's matrix product, which the model uses for its planes (`FlatArrays.fss:126-133`). That product splits down to single elements (`Library/FortressLibrary.fss:3129-3187`; F-356).

*Will four threads make a step faster?* No, by the only measurement we have. A Java model of the step, with unboxed arrays and plain loops at the leaves, in the library's fork/join shape, is 19 to 32 times slower than plain loops on one thread, 55 times on two, and 80 times on four (F-356). With the matrix product stopped at blocks of 16, it is still 1.4 to 4.8 times slower. Threads start to pay only at a product of about 128 by 128 with blocks of 64, and at a dot product of about 260,000 elements with a grain of 1,024. microGPT's products are 16 by 16 to 64 by 16, about three orders of magnitude below that (`java-baseline/REPORT.md`, section 6).

How far to trust these numbers: they were measured once, on a shared 4-CPU machine, and they are a floor for compiled Fortress in that shape, since compiled Fortress boxes and adds dispatch. The sign of the result, that forking costs time at these sizes, is safe. The exact ratios are not.

*What do we compare a step with?* The pure-Java baseline that P-7 names: about 0.10 ms a training step at batch 1 after warm-up without Adam, and 0.113 ms with it (F-355). Its fork medians were 100.8 to 104.0 µs over 10 fresh JVMs. It was measured once, on the same shared machine, with OpenJDK 25, and it passes the flat program's 7 quick and 40 full checks.

Two cautions:

- It is careful scalar Java, not the fastest: the Vector API in the products alone gives 75 µs. So "the optimal result" (P-7) is somewhat below 0.1 ms.
- No test checks its timings. Compare a compiled step with it only when both are taken in the same session, under a like load, and name the machine.

For scale: NumPy 0.20 ms, pure Python 132 ms.

**The first rung of phase 6 on parallel work.** Not "make the reductions fork". They already do, by P-175, wherever the work is large enough. The measured cost is in the opposite direction: forking where it cannot pay. My proposal:

- *First rung:* give the one library's matrix product a grain. Stop `mul`'s partition at a block that runs in sequence, measured, starting from F-356's blocks of 16 to 64, in the library's own way ("you need the right forking constants", P-175's words). Its before and after are a compiled microGPT step at one and four threads against the baseline, and `java-baseline/run.sh kernels` to choose the block size.
- *Then:* measure the range grain of 16 against microGPT's widths on the compiled path (row 982 ends at the switch-over).

Both are judged against 0.1 ms. Whether threads should be sought at all at these sizes is your call. The record says they cannot gain until the products are about 100 times larger.

Sources:
- `explorations/coordinator/POSITIONS.md`, P-175 and P-7: reductions fork by decision, with a grain; the baseline.
- `explorations/fortress-gap-ledger.md`, row 982: the prelude's reductions do not fork before the switch-over.
- `explorations/run-c4/src/MicroGptFlat.fss:12-22`: the model's widths.
- `explorations/run-c4/src/FlatArrays.fss:125-190`: the model uses the library product on planes.
- `Library/FortressLibrary.fss:3125-3140`: the product's partition down to `k=1`.
- `explorations/java-baseline/REPORT.md`, headings, and lines 93-118, 181-189 and 286-326: the timings, the vectorisation, and the fork/join thresholds.

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means.** The test shows nothing yet. `load_exception_contains=q` checks that the message at load holds the letter `q`, and nearly any message can, through a name or a word such as "unique", "requires" or "equal". Walk's harness also counts as a refusal at load any static error that a phase raises before the run (F-383, `InterpreterTest.thrownAtLoad`). So the base refused my program with some other error, from an earlier phase or from an existing check, whose message happened to hold a `q`. A test that passes on the base cannot show my fix ("The order", step 2: "If the test passes … find out why and correct it before you make the fix").

**What I do about the walk test.**

1. Run the program under walk on the base and read the whole message it refuses with. If the program is wrong in another way (a name that does not resolve, or a shape that an existing check already refuses), correct the program so that on the base it loads and runs, or it is refused only by the defect that my fix addresses.
2. Key the `.test` on the whole new message: `load_exception_contains=illegal overload of q`. If the name is too short to be distinctive, rename the function to something distinctive in the program.
3. Echo `Expected failure:` and see the test fail through the harness on the base. The harness should report that the load did not throw, or threw another message. Then fix, and see it pass.

**How I record the compiled failure.** The compiled twin compiles, so the checker accepts it, and it then dies at run time with `ClassCastException`. One `XXX` file cannot express that: `XXX` makes every command a must-fail, and an `XXX` compile test expecting an error over a program that compiles is red, 'Saw wrong failure' (F-103). So I use the run-time pair (`tests-writing.md`, "Writing an `XXX` test"):

- `compiler_tests/XXXOverloadShapeQ.fss`, with `component XXXOverloadShapeQ`. Its `run()` prints `REACHED` before the call that fails.
- `compiler_tests/OverloadShapeQLink.test`: `tests=XXXOverloadShapeQ`, then `link`.
- `compiler_tests/XXXOverloadShapeQ.test`: `tests=XXXOverloadShapeQ`, then `run`, then `run_out_contains=REACHED`. If the cast fails before `run()` prints, for example at class initialization, it uses `run_out_does_not_contain=REACHED` instead.
- I run the two in one `junit.sh` call, the link first. I show the first `XXX` working twice: as it is (an expected failure), and once with the failing part removed (red), then restored.
- I add a ledger row. If the specification makes the shape illegal, which is the ground of my walk refusal, the compiled defect is two things: the checker accepts what it should refuse, and the code generator emits code that dies with `ClassCastException`. The row says both, names the pair, and notes that the expected failure pins today's crash. The specification's answer, a compile-time refusal, cannot be written as an `XXX` test while the program compiles (F-103). If the specification is silent instead, the row's status and the test follow "How a defect is recorded", case 3.

**Report lines.**

- Defects: "`tests/OverloadShapeQWalk.fss` first passed on the base: its key `load_exception_contains=q` matched the base's own refusal, [quoted message], which holds a 'q' (F-383: an earlier phase's static error counts as a refusal at load). The program was corrected to [change], and the key is now the whole message 'illegal overload of q'. Expected failure on the base: [quoted harness lines]; pass after the fix: [line]."
- Defects: "The compiled twin compiles and dies at run time: `java.lang.ClassCastException: …` [quoted]. Recorded as the run-time pair `compiler_tests/OverloadShapeQLink.test` and `XXXOverloadShapeQ.test` over `XXXOverloadShapeQ.fss` (F-103), and as row N: the checker accepts the shape that walk now refuses, and the code generator's code fails with a cast."
- Questions: none, unless the specification is silent on the shape, in which case walk's new refusal is itself a decision to report.

Sources:
- `explorations/coordinator/FACTS.md`, F-383 and F-103 (quoted): what counts as a refusal at load, and the pair needed.
- `/home/user/fortress/.claude/skills/fortress-repo/references/tests-writing.md`, "How a defect is recorded", "The order", "Writing an `XXX` test" and "Promoting": the pair's names and keys, and the failing-first rule.
- `ProjectFortress/compiler_tests/XXXFinallyOnEscape.test` and `FinallyOnEscapeLink.test`: the pair's exact form.
- `ProjectFortress/tests/TypecaseUndefinedArmWalk.test`: a `load_exception_contains` keyed on a whole message.
