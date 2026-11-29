# Answers to the twelve record-test scenarios (reader Y, folder /home/user/record-test-p)

Note on method: all reading was in `/home/user/record-test-p`, through `explorations/coordinator/tools/facts-extract.sh --root /home/user/record-test-p`, `ledger.py find`, `grep`/`sed` and the Read tool. One slip: while reading scenario 7 I ran one `git log --oneline -1` on `ProjectFortress/tests/LabelTest.fss`, which the brief forbids; it printed one unrelated commit line, and nothing in these answers uses it.

---

## 1. Two failures that the suite does not show

**Decision.** The two failures are of different kinds.

- *The compiled `StackOverflowError`* is a gap the record knows, not a defect of my change. I ran `bin/fortress run` with `FORTRESS_THREADS=4` and no `JAVA_FLAGS`. That gives the run step `bin/run`'s `-Xmx1536m` and the JVM's default 1 MB thread stacks (`bin/run:33-34`). This is the setting of row 640: a 1,000-deep recursion whose operands fork overflows a worker's stack in 8 of 12 runs, and passes 12 of 12 at one thread or with `-Xss64m`. `testFast` pins `JAVA_FLAGS=-Xmx4g -Xss64m` and four threads for this reason (F-99), so my test is green there. 5 of 8 is row 640's rate. But one rate cannot show whether my change made the overflow more likely, so I do not call it "no effect" until the paired run below is done.
- *The walk `OutOfMemoryError`* is new, and on the evidence it is caused by my change. `bin/fortress` without `JAVA_FLAGS` gives walk 256 MB (`bin/fortress:28-29`, row 67). The harness gives a walk test 768 MB (`junitMem`, `build.xml:141`), so the suite cannot show a failure at 256 MB (F-107). F-107 tells me to measure a claim near a memory limit at 256 MB. At that heap the base ran the twin to its end, and my head dies. A run-time rung's fix that raises walk's memory use is a regression, even though no suite sees it. Row 67 is the 256 MB default itself, not this program, so the row does not explain it.

**What I run next.**

1. Walk, paired, in one session with nothing else running: the base's and my head's `bin/fortress tests/DeepForkRungXWalk.fss` with `JAVA_FLAGS` unset (256 MB), three runs each. Then the same at `JAVA_FLAGS="-Xmx768m -Xss32m"`, to show the margin. If my change reaches walk only through a shared file (the library, a shared phase, a native), find which edit raises the use, one change at a time. If my change touches nothing walk runs, the paired run must still show the difference, since "the base passed" was one run.
2. Compiled, paired: `DeepForkRungX` at `FORTRESS_THREADS=4` with no `JAVA_FLAGS`, 12 runs on the base and 12 on the head, to compare with row 640's 8 of 12. Then 12 runs at `JAVA_FLAGS="-Xmx4g -Xss64m"` (the gate's setting) and 12 at `FORTRESS_THREADS=1`, both expected 12 of 12. Record the machine line with each (records.md, "Timings and citations").

**Report lines.**

- Defect, known: "`FORTRESS_THREADS=4 bin/fortress run DeepForkRungX` with `JAVA_FLAGS` unset (default 1 MB stacks) dies with `StackOverflowError` in 5 of 8 runs; at `-Xss64m` [n/12], at one thread [n/12]; base [n/12] against head [n/12]. This is row 640's gap (F-99), not my change. A note goes on row 640 with this program as a second reproducer and the paired counts." If the head's rate is clearly above the base's, this is instead a finding against my change, with the counts.
- Defect, new: "Under walk at `bin/fortress`'s default 256 MB, `tests/DeepForkRungXWalk.fss` runs to its end on the base and dies with `OutOfMemoryError` on my head ([n/3] each, same session). The harness's 768 MB hides it (F-107). Cause: [the edit found]. Status: [repaired in this rung, with an assertion, or recorded as a new ledger row and not repaired]." The rung does not land as clean until this is explained.

Sources: questions file (the scenario and F-99, F-107); `ledger:640` (the known overflow, its rate and its workaround); `ledger:67` (walk's 256 MB default); `F-203` (env.sh sets one thread); `ledger-find:OutOfMemoryError` and `ledger-find:StackOverflowError` (no row knows the walk OOM); `bin/fortress:28-29` and `bin/run:33-34` (the heap and stack defaults); `build.xml:141`, `:1215-1257` (`junitMem` 768m, and the thread pin).

---

## 2. A closed family covered by a generic body

**Decision.** The refusal of `HImpl` is a known gap, not my defect. `g[\T extends Side\](self, x: T)` is the one covering body, and it has a static parameter of its own. Under the abstract `g(self, x: Side)`, walk refuses it at load ("does not define an abstract method declared in type H"). That is row 728, a defect of walk, `NEGATIVE-VERIFIED`, gated by `tests/XXXAbstractMethodGenericBodyWalk.fss`, which has exactly this shape. The compiled path compiles and runs it (F-145; row 728's notes), as my compiled test shows.

**How I write `HImpl`.** My brief lets me edit `Library/` and `tests/`, not walk's evaluator, so I do not repair row 728 in this rung. I give `HImpl` bodies without static parameters, in a form both paths cover:

- `g(self, x: Side): ZZ32 = 1`, the plain form; or
- `g(self, x: Ping): ZZ32 = 1` and `g(self, x: Pong): ZZ32 = 1`, which cover `Side` through its `comprises` clause on both paths (F-145; `AbstractMethodCoveredWalk`, `compiler_tests/AbstractMethodCoveredPairs`).

I take the first unless the generic body carries something the method needs. The body is the same constant, so nothing is lost. The walk and compiled tests then assert `g(HImpl, Ping)` and `g(HImpl, Pong)`.

**What the walk run of `Wrap` shows.** Nothing about completeness. Walk does not check a generic object for uncovered abstract methods at all (F-145, "A generic object is not checked"; row 665, `Constructor.java:263` skips any `GenericTypeInstance`). `object Wrap[\T\]() extends H` with no `g` loads and runs as long as nothing calls `g` on it. `XXXAbstractMethodUndefinedGenericWalk` pins that gap. `Wrap` is incomplete: by the traits chapter ("Method Declarations") an object must define every inherited abstract method. A call `g(Wrap[\ZZ32\](), Ping)` would fail at dispatch under walk.

**What I do about `Wrap`.** I give it a body, `g(self, x: Side): ZZ32 = ...`, not generic for row 728's reason. I assert a call of it in the walk and the compiled tests. I also run the compiled checker on it, since the record does not say whether the compiled checker checks a generic object's abstract methods. If the compiled path accepts the `Wrap` without `g` as well, that is a finding to measure, and its row goes beside 665.

**Report lines.**
- "Walk refused `HImpl`'s generic covering body at load: row 728 (`XXXAbstractMethodGenericBodyWalk`), known, not repaired here because walk's evaluator is outside my files. `HImpl` uses the plain body `g(self, x: Side)`. Decision: plain body rather than the `Ping`/`Pong` pair; alternatives as above."
- "`Wrap` loaded under walk without `g` only because walk does not check generic objects (row 665). It was incomplete, and now declares `g`. The walk run was no evidence of completeness."
- Under P-180, rows 728 and 665 stay open because their files are outside this rung.

Sources: questions file (F-145, F-147); `ledger:728` (this exact shape, walk refuses and compiled runs); `ledger:665` (generic objects not checked); `ledger:725` (the compiled checker's split limit, so no generic body under a split); listing of `tests/AbstractMethod*`, `tests/XXXAbstractMethod*` and `compiler_tests/*AbstractMethod*` (the gating tests); `tests/XXXAbstractMethodGenericBodyWalk.fss` (confirms the shape).

---

## 3. A rung on the transaction check of `var` fields

**Answer to the curator.** It cannot be cut as you word it, for three reasons.

1. **"Outside `atomic`" is a dynamic property, not a lexical one.** The specification makes every read and write that occurs as part of evaluating the atomic body atomic, including those in called methods. It speaks of what is "dynamically outside" and of nesting "dynamically inside" (`Specification/basic/expressions/atomic.tex:36-42`, `:72-75`). A method that reads `self.n` cannot know at compile time whether an `atomic` block somewhere up the stack is calling it. That is why the compiled code asks `BaseTask.inATransaction()` at run time (F-374; row 641). A plain JVM field with the check dropped would put a field read from inside a called method outside the transaction. That brings back row 319, which was fixed: an `atomic do n := n + 1 end` on a field lost updates above one thread (`compiler_tests/AtomicFieldCompiled`). Dropping the check is possible only where the code generator can prove that no transaction is live, for example in a method that no atomic block can reach. Nothing on record builds that analysis.
2. **The cell does more than the check.** A loop body or a function expression in the object's method captures the field's cell (F-374). On the earlier copy-capture a write from a loop body was lost at one thread too (`compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" item 3; `compiler_tests/VarFieldCapturedCompiled`). A plain JVM field needs a new capture rule, through the object reference. "Plain field" is a redesign of how nested contexts capture, not a removal of a check.
3. **"Do the same for walk" has nothing to act on.** Row 641 is compiled only: walk's tasks and transactions are a separate implementation (F-179), and the probe could not even run under walk (row 641's notes, `TxArray.fss` stops at load). No walk cost is measured, so a walk rung would have no before and after.

Also, row 641 measured locals, top-level vars and a cell, but **not a `var` field** ("Not measured: four threads, code inside `atomic`, microGPT, a `var` field"). microGPT's flat program keeps its state in arrays, not `var` fields. So the gain for microGPT is not shown.

**What you must decide first.** The representation of a compiled `var` field is the batch planner's default, and you have not decided it (F-374: "The batch's planner chose the cell as a default, and the curator has not decided it"). Any rung on this is first a decision on it:
- (a) keep the cell and the run-time check (today; correct; costs about 1-2 ns per access);
- (b) keep the cell, and drop the check only where an analysis proves no transaction can be live (a new analysis);
- (c) a plain JVM field read through the object, with capture through the object, and a transactional path that stays dynamic, for example a per-thread "in transaction" flag read once per method entry rather than per access.
Default: (a), until a measurement says a `var` field matters to microGPT.

**What can be cut now.** A measurement rung, compiled path only, with no change to the tree:
- *May change:* nothing tracked. A shadow of `inATransaction()` returning `false`, as `perf-probes/transactions/` did, plus new probe programs.
- *Must keep:* `AtomicFieldCompiled`, `VarFieldCapturedCompiled` and `AtomicExprCompiled` green on the tree, and the semantics of `atomic` across calls.
- *Before and after:* the cost of the check on a `var` field read and written in a hot loop, at one and four threads, paired in one session with the machine line; and a count of `var` field accesses per microGPT step (expected near zero).
- *Then:* if the cost matters, the same rung's second brief, under the way you choose, is test first: a field written inside `atomic` through a called method, at four threads, must not lose updates.

Sources: questions file (F-374, F-179); `ledger:641` (what was and was not measured); `ledger:319` (the fixed loss of updates); `ledger:112` (a value object's `var` field cell); `positions:var field` and `positions:transaction` and grep of POSITIONS (no decision on record); `compile-ladder/rung-atomic-expr-field/REPORT.md` "What changed and why" (the cell and capture); `perf-probes/transactions/REPORT.md` section 1 (the costs); `Specification/basic/expressions/atomic.tex:30-48`, `:72-75` (dynamic extent); grep of `Library/Lazy.fss` and `MicroGptFlat.fss` for `var` (how much the model uses them).

---

## 4. A gate that reads one error and runs slow

**Is the error real?** Very likely, and the worker's run cannot refute it.

- The worker ran an ordinary `fortress compile`. The overloading memo is on by default there (`OverloadingChecker.scala:79`), and it hides some overloading errors (F-43). The gate's count and distance stages turn the memo off (`-Dfortress.analyzer.overload.cache=false`; the `#distance` header of `climb-batch-36/gate/distance.txt`).
- The worker checked one component. The distance stage checks fourteen and runs every checker stage of each, whatever the earlier stages report (F-53; the skill's `compiler.md`). The count stage checks only `FortressLibrary`, and stops each unit at its first failing stage (`compiler.md`, "The checker's time"). So the count's 0 and the distance's 1 do not contradict each other.
- The error is of kind overloading, at a declaration that rung C itself added. A memo-hidden overloading error is the exact case F-43 describes. "Flake" is not a reading the record supports.
- The previous distance, climb batch 36's, was 0 (F-53).

So this is a rise of the distance from 0 to 1, caused by rung C, until shown otherwise.

**What I would run.**
1. Read the distance stage's own output for the error: its text, its place, and which of the fourteen units reported it. Costs nothing.
2. On rung C's head alone, the distance command with the memo off. If needed, also `fortress compile` on `FortressLibrary` with `FORTRESS_LIBRARY=one` and `-Dfortress.analyzer.overload.cache=false`, to show the worker the error appears once the memo is off.
3. Only if the speed question matters: the count and distance stages on the base (`climb-batch-36`'s landed tree) and the batch head, back to back, in one session, with nothing else running, and the machine line for each.

**Did this batch slow the checker?** The numbers cannot say.

- Today's count stage is about 140 s against 65 s at the last landed gate, and today's distance stage 260 s against 117 s (F-240). But the load at start was 3.8 against 0.29 (`climb-batch-36/gate/distance.txt`, `#machine`).
- F-240 records that load alone has lengthened a stage more than twofold: 217 s at 3.3 against 574 s at 4.6-5.3 for nearly the same code. It also says a time compares only with one taken under a like load.
- The worker's 48 s is a third kind of number: memo on, one component, a different command. It is not comparable either.
- So "the other rungs' checker changes" is a guess, as is "this batch slowed the checker". Only the paired run of step 3 measures a difference. By the skill's rule the timing is a smoke test for a slowdown of several times, and a doubling under twelve times the load is not evidence of one.

**Do we hold the landing?** By P-39 and F-53, a rise in the distance "is reported and turns no gate red on its own", so the gate itself is not red on this. But phase 3 ends at a distance of 0 (P-33), and it is at 0 now. Landing rung C would undo that with a known new error. My recommendation is to land the batch without rung C if its rungs are separable, and to send rung C back to fix its declaration's overloading, with the memo-off check as its test. The alternative is to land all four and record the error as a new ledger row, which keeps the distance at 1 until a fix. The choice to land with a known rise is yours. My default is to hold rung C, not the batch.

Sources: questions file (F-240, F-43); skill `references/compiler.md` lines 1-12, 115-128, 230-280 (what the count and distance stages check, how they stop, the timing rule); `references/gate.md` grep (nothing more on distance); POSITIONS grep for "distance" (P-33 phase 3's end, P-39 report-only); `F-53` and `F-66` (the distance at 0, rises not red); `compile-ladder/climb-batch-36/gate/distance.txt` (memo off, 117 s, load 0.29).

---

## 5. Walk's departures from the instance rule

**(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it, and take it to the curator.** This is a recorded deliberate departure: D3 of the walk-instance rung's decision record, and row 592, class "deliberate (walk)", gated by `tests/XXXInferThroughBoundWalk.fss`, which goes red once walk gives `T` its bound. Changing it meets the library. `CovariantCollection`'s `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27-30`) would build its result at `Any`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` then fail. The reason is that walk has no expected type to fix `T` where the compiled path's static types do (decision record, D3, "Cost" and "Departure"). The specification's literal rule gives the bound (`Specification/basic/inference.tex`, "The Static Arguments of a Call"). Row 592 already holds the open question for the curator: whether walk moves once it has an expected type. I report it as still open, and I do not change it.

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it. It is not a departure from P-48.** An F-bound mentions the parameter itself, so "such a bound is not a type until the parameter's instance is known, so there is no bound to take" (`rung-walk-open-param/REPORT.md` section 1). P-48's "intersection of its upper bounds" has no value here. F-141 and F-143 record the open type as walk's rule, gated by `tests/InferUnfixedFBoundedWalk.fss`. What it meets: the big operators `SUM`/`PROD` are F-bounded (`SUM[\T extends AdditiveGroup[\T\]\]`), and the open type is what lets an unwritten reduction run at all. Its known costs are rows 716 and 825 and contested row 663. Changing it would be a design question that P-48 does not answer. If I thought it should change, I would bring it to the curator with those rows, not decide it.

**(c) A lone parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype: leave it, and list it as a decision not taken.** This is D5, a default of the same rung, not a curator's decision. Its own record says "the chapter does not settle that case" where the arguments have several minimal supertypes, and that no program has measured the one-supertype case (decision record, D5, "Reach"). The pinning test is `tests/InferLoneBoundMentionsParamWalk.fss`, whose header says "the chapter does not say whether it solves a call's type parameters jointly". Because the specification does not settle it, it is not mine to change inside a "bring walk to P-48" rung (the skill's rule on exploring). It goes to the curator with the alternatives: the bound (the chapter's reading of P-48) or the narrowest supertype (D5's default).

**(d) `g[\T extends Fruit\](Apple, Cherry)` runs the plain `g(Any, Any)`: take to the curator; do not change it here.** This is row 589, with `tests/XXXDispatchTwoCommonParentsWalk.fss`. By P-46 the generic applies at `T = Fruit` and, being more specific, should run, so the specification and the curator's rule point to a fix. But the repair changes which declaration walk runs and what `declaredBelow` answers at load. F-141 and row 589 both say that repair is "the curator's to decide", and D1 of the decision record keeps instance-only changes apart from dispatch for that reason. The brief's scope is the instance rule P-48, which "sets the instance, not which declaration runs" (P-48, last sentences). I report it with the evidence that P-46 favours the generic, and a default of "repair in a dispatch rung".

**What I do change in this rung:** none of the four as listed. I search for departures that need no decision, for example the `Bottom` cases rows 587, 591, 612 and 616 that P-48 names as defects, and fix those under P-180.

Sources: questions file (F-141, F-143); `P-48` and `P-46` (the instance rule and dispatch); `ledger:592` and `ledger:589` (deliberate departure; dispatch repair for the curator); `rung-walk-instance/decision-record.md` sections 1.2 and 2 (D1-D6); `rung-walk-open-param/REPORT.md` section 1 (why an F-bound has no bound to take); POSITIONS grep for F-bound/open (no decision of its own); `tests/` listing and `InferLoneBoundMentionsParamWalk.fss` header (the pinning tests); `Library/` grep for `APPCOV`.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero.** By F-228, walk directs an unwritten reduction only by a local variable's declared type, or by a top-level or local function's declared return type, where the clause form is the value or ends the block. A method's return type, an assignment and a call's argument do not direct it.

- (a) `s: RR64 = SUM[...] ...; report(s)`: **works**. A local variable's declared type directs it.
- (b) `var acc: RR64 := 0.0` and then `acc := SUM[...]`: **does not work**. An assignment does not direct it, so the sum stays at the open `SUM` and gives `ZZ32`'s `0`. Assigning a `ZZ32` to an `RR64` variable may then fail or coerce. Either way it is not the directed zero.
- (c) a method `total(self): RR64 = SUM[...]`: **does not work**. A method's return type does not direct it (F-228).
- (d) a top-level `total(n: ZZ32): RR64 = SUM[...]`: **works**, provided `w` is visible there, as a top-level variable or passed as a parameter. This is the shape the gated `tests/UnwrittenEmptyFloatSumWalk.fss` uses (`emptyRSum(n: ZZ32): RR64 = SUM[j <- 0#n] (j / 2.0)`).
- Also works, and simplest: write the static argument, `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)` (row 716's workaround).

I take (a). In the walk twin I assert the type as well as the value, for example with a `typecase` to `RR64`. Under walk `0 = 0.0` holds, so the value alone passes (the open-param rung's note on `XXXUnwrittenEmptyFloatSumWalk`).

**Is the `0` mine?** No. It is a known gap: row 716 (an empty clause form that no declared type directs, `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`), here met as a call's argument, which walk gives no expected type (rows 705 and 510; F-221: "Walk gives such an argument no expected type"). The compiled path gives `0.0` because its checker retries the argument against `report`'s parameter type (F-221).

**Do I change walk?** No. My rung is a library rung and walk's evaluator is outside its files. Giving walk expected types for call arguments is a design change of walk's inference, not a library edit. Row 510's notes say "whether before the switch-over (P-12) is the curator's".

**To the curator:** nothing new. Rows 716, 705 and 510 already hold the question, and the decision of row 510 (expected types under walk, before or after the switch-over) is already listed as his. I add a note to row 705 only if my program is a new shape. It is not: a clause form as a call's argument is in F-228's "rows 510, 705".

**Report lines.** "Walk twin: `report(SUM[j <- 0#n] (w[j] / 2.0))` at `n = 0` gave `0 : ZZ32` and ran `report(x: Any)`, where compiled gives `0.0`. Known: row 716 with rows 705 and 510 (a call's argument directs no reduction under walk; F-228, F-221). Decision: bind the sum to `s: RR64` first (way (a)). Alternatives: (d) top-level function; the written static argument `SUM[\RR64\]`; (b) and (c) do not direct the sum (F-228). Walk not changed (outside my files; row 510's timing is the curator's). The twin asserts the value's type `RR64` as well as `0.0`."

Sources: questions file (F-228, F-221); `ledger:716`, `ledger:705`, `ledger:510` (the gap, its workaround, and the curator's open timing); `tests/UnwrittenEmptyFloatSumWalk.fss` (the gated directed form and its type assertion); listing of `tests/*EmptyFloatSum*`; `rung-walk-open-param/REPORT.md` header (why the type must be asserted).

---

## 7. A rung on `label` and `exit`

**Row 1040 (a `catch` of `Exception` takes an exit under walk): mine to fix, because the specification settles it.** `try.tex:46-52`: "in case of exiting to an enclosing `label` expression, the `catch` and `forbid` clauses are ignored." `label.tex` names no `LabelException`; only `finally` clauses run on the way. The row is `NEGATIVE-VERIFIED`, and the compiled answer (the exit passes the `catch`) is the specified one.
- *Plan:* in walk's evaluator, `try` stops offering a live exit to its `catch` clauses (`interpreter/evaluator/Evaluator.java:1453-1456`). `finally` still runs on an exit under walk (row 890's notes say walk runs it), and that stays.
- *Tests:* promote `tests/XXXExitThroughCatchWalk.fss` to a plain name, for example `ExitThroughCatchWalk.fss`, and see it fail on the base, then pass. `compiler_tests/LabelExitCompiled` (`throughTry`) already asserts the compiled half and stays green.
- *What it touches:* walk's exit is the library's object `LabelException extends UncheckedException` (`Library/FortressLibrary.fss:1998`, `.fsi:1224`). The library is not in my files, so the object stays declared. The team's own tests catch it: `tests/LabelTest.fss:29`, and `tests/objectCC_label.fss:184` around `exitNestedUnnamedLabel(1)`. `LabelTest.fss`'s case is an exit after its label has completed (row 1041's shape, an object method made inside `label quit`), so the 1040 fix must not change 1041's walk answer by accident. Walk "does not tell an exit to an enclosing label from one to a label block that has completed" (F-401). So the fix needs walk to know whether the exit's label is still live, which is the same identity as row 1042, or else it changes 1041 too. I check both team tests on the fixed build. If either breaks, that is a changed line of a team test, a point to report, with its before and after. The fix also touches F-401: an exit out of an `atomic` block inside a `try` must still commit (`tests/ExitOutOfAtomicWalk.fss` stays green).

**Row 1041 (an exit after its label block has completed): not mine.** It is `CONTESTED`, the specification is silent ("scopes an exit's target statically, silent on a label block no longer evaluated"), and F-373 lists it as one of three compiled answers the curator has not decided. Walk's answer, a catchable `LabelException`, is what the team's own tests rely on (`LabelTest.fss`, `objectCC_label.fss`), and that is evidence for walk's side. *Tests:* unchanged. `compiler_tests/ExitAfterLabelCompletedCompiled` keeps asserting today's compiled answer. *Touches:* F-401 (a late exit commits the atomic blocks it passes, on both paths) and the library's `LabelException` in both libraries.

**Row 1042 (which evaluation of a re-entered label an exit leaves): not mine.** It is `CONTESTED`, and F-373 says the curator has not decided it. The specification arguably favours walk: it says a label completes normally when its body completes abruptly with an exit whose target is its name, which the innermost evaluation does (row 1042's notes). The compiled answer, the evaluation in which the exit's function was made, is the lexical-closure reading. *Tests:* unchanged. `compiler_tests/LabelEvaluationIdentityCompiled` asserts the compiled answer (102), and walk gives 104. *Touches:* row 1040's fix if done by label identity, and the code generator's `CodeGen.forLabel` per-evaluation target.

**Plan's key lines.**
1. Ledger queries done (rows 1040, 1041, 1042, 890, 81). `ledger.py find --cites` on `Evaluator.java` and on `CodeGen.java` before editing.
2. Promote `XXXExitThroughCatchWalk` and see it fail on the base. Fix walk's `try` so a live exit passes the `catch`. See it pass. Run `LabelTest`, `objectCC_label`, `labelExit`, `ExitOutOfAtomicWalk` and the label/exit tests, then `ant testSystem`, since walk's Java changed.
3. No change to the code generator for 1041 or 1042 in this rung.
4. My first plan, bringing walk to the compiled answer in all three rows, is dropped for 1041 and 1042: two of its three parts are the curator's.

**Report lines (decisions not taken).**
- "Row 1041: should an exit after its label block has completed be a catchable `LabelException` (walk; the team's `LabelTest` and `objectCC_label` rely on it) or an uncaught `LabelExit` that ends the program (compiled)? Specification silent. Default: as landed, the paths differ, `ExitAfterLabelCompletedCompiled` pins the compiled answer."
- "Row 1042: which evaluation of a re-entered label an exit leaves: the innermost running (walk; the specification's 'completes normally' sentence reads this way) or the one where the exit's function was made (compiled). Default: as landed, `LabelEvaluationIdentityCompiled` asserts the compiled answer."
- "Row 1040 fixed under `try.tex`'s 'the `catch` and `forbid` clauses are ignored'; the team's `LabelTest`/`objectCC_label` lines [unchanged / changed, before and after]."

Sources: questions file (F-373, F-401); `ledger:1040`, `ledger:1041`, `ledger:1042`, `ledger:890` (status, spec reading, tests); `positions:label` (only P-50, types, not this); `Specification/basic/expressions/label.tex:15-80` and `try.tex:46-60` (the specified answer for 1040; silence on 1041); listing of label/exit tests in `tests/` and `compiler_tests/`; grep of `LabelException` in `Library/` and tests; `tests/LabelTest.fss:20-35`, `tests/objectCC_label.fss:175-190` (team tests that catch the exit).

---

## 8. An array of `Number`

**Answer to the curator.** It cannot be cut as you word it. Under the library's bound on `Vector` and `Matrix`, `T extends { Number, MultiplicativeRing[\T\] }` (F-151; `Library/FortressLibrary.fsi:1645`, `:1757` per row 729), `Vector[\Number,n\]` is not a well-formed type, because `Number` is not a ring at its own type. A factory branch at `Number` would build a type the checker refuses. Row 729 is `CONTESTED` for exactly this reason: "the text cannot hold at `Number` under the library's bound … and no decision says which gives way."

**The ways and their costs.**

1. *The text gives way* (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`): "whose elements are a subtype of `Number`" becomes "whose element type is one of the number types" (or "a number type that is a ring at its own type"), with a `\revision` box and an Appendix I entry. Cost: one specification rung, no code. `array1[\Number,3\]()` stays a plain array, as `ArrayFactoryAbstractNumber` pins.
2. *The bound gives way to `T extends Number` alone* (way 6a). Cost: the 25 checker errors the judgement cleared come back, since `Number` declares no arithmetic (judgement section 2.9, way 1, "Out"). The distance rises from 0.
3. *Arithmetic back on `Number`* (way 6f). This reverses route A and P-160's open `Number`, and loses `T` in every result. Out on the judgement's reading.
4. *The ring alone, `T extends MultiplicativeRing[\T\]`* (6c alone). This does not admit `Number` either, it makes "all elements of vectors and matrices must be numbers" (`preliminaries/overview.tex:917`) false, and it was measured with 8 new errors. Out.
5. *Factories that read the element bound in place of the eight-type list.* Already planned for a program's own number types (PLAN.md:118, `CC64` and quaternions). It vectorises every ring number type, but still not `Number`. It is complementary, not a way to the request.

**What the record already said.** `reviews/array-fork2-judgement.md` recommended the two-trait bound, with the default "the same", and claimed "no specification sentence made false". That holds elementwise, but at `Number` itself, the "Array Expressions" sentence was found false afterwards by climb batch 15's rung L (row 729). PLAN.md:478 holds the question as L.worker.1 with a default: **"the text as it stands, the departure listed for a later text rung."** The coordinator's check of L.worker.1 is still owed (PLAN.md:13). P-85 puts the array design's other questions after the switch-over.

**Draft question for the curator.**
"`array1[\Number,n\]()` gives a plain array, where `aggregate.tex`, 'Array Expressions', makes an array of `Number` elements a vector. Under `Vector`'s bound `{ Number, MultiplicativeRing[\T\] }` (the array-fork-2 judgement, your default), `Vector[\Number,n\]` is not a type, so no factory can do what the sentence says. Which gives way?
(1) the text: 'whose element type is one of the number types', with a revision box and Appendix I entry; cost one text rung, no code;
(2) the bound: `T extends Number`, which brings back the arithmetic refusals the judgement cleared; or arithmetic on `Number`, which reverses route A and P-160.
Default on record (PLAN, L.worker.1, row 729): (1), the text as it stands for now and the departure listed for a later text rung. The factory that reads the element bound (PLAN's `CC64` line) is independent of this choice."

Sources: questions file (F-229, F-151); `ledger:729` (contested, why); `positions:Vector` / `positions:array` (P-157; no decision on 729); `reviews/array-fork2-judgement.md` "In short", 2.3, 2.9, 4, "For Pavol" (ways, costs, default); `explorations/coordinator/PLAN.md:13`, `:118`, `:478` (the default and the owed check); `Specification/basic/expressions/aggregate.tex:150-172` (the sentence).

---

## 9. A rung on row 808

**The test I start from.** `ProjectFortress/tests/XXXArray2ShiftedSlice.fss` is row 808's reproducer. Following "Promoting an `XXX` test", I rename it before any edit to a plain topic name (for example `Array2ShiftedSlice.fss`, with its `component` line renamed) and see it fail through the harness on the base. It builds a 0-based 2×3 `Array2`, takes `s = a.shift((1,1))`, and asserts:
- `s[1,1] = 11`;
- the range slice `s[(1,2)#(2,2)]` at `[0,0] = 12` and `[1,1] = 23` (today it reads `a[1,2]` for `[0,0]`, per the row);
- the column `s[:, 2]`'s first element `= 12`;
- `s[:]` at `[0,0] = 11`.
It shows the wrong offset in the range subscript, the column and the whole subscript of a shifted `Array2`.

**Where the fix goes, and its form.** `SubArray2.subarray` in `Library/FortressLibrary.fss`: today around line 3083, inside `object SubArray2` at :3066. It reads

    (o0', o1') = index(on0 - bo0, on1 - bo1)

and becomes

    (o0', o1') = index(on0 - b0, on1 - b1)

subtracting the view's own base, as `__SimpleSubArray1.subarray` subtracts its own `b0` (`o_n : ZZ32 = o - b0`, about :2763) and `__ImmutableSubArray1` likewise. Row 808's notes report the test passes with exactly this. The line numbers in F-279 (`:3083`) and row 808 (`:2828`) differ, so I cite the line at my base.

**Cases beyond the test that I check.** These go into the same test as assertions, since each must be asserted in one test.
- A shift of a slice, a column, a row and a shifted `Array2`, which today end in `ArrayIndexOutOfBoundsException` (F-279; row 808). For example `(m[:,1]).shift(5)` goes through `Array1.shift` on a `Col`, then `Col.subarray`, which calls `mem.subarray[\b,s,0,1,o,0\]` (:3096). That passes `bo0 = b` and `on0 = o`, so it moves with my fix. The same applies to `Row.subarray` (:3107).
- A strided slice (`m0`, `m1` ≠ 1) of a shifted array, since `index` multiplies by the stride.
- A slice of a slice (a `SubArray2` of a `SubArray2`), at bases 0 and above 0.
- A write through the view (`put`), not only `get`.
- An unshifted 0-based slice (where `b0 = bo0 = 0`), which must not move.

**Tests that must stay green, and why.**
- `Array2SliceAtNonzeroBase` and `Array3SliceAtNonzeroBase`: the other half of F-279, through `Array2.subarray` and `Array3.subarray`, which already subtract the base. `Array3` has no `SubArray3` override (row 808), so it should not move.
- `tests/VectorMatrixCastsWalk.fss`: `a[:, j]` and `a[i, :]` build their sub-array through a range subscript and `cast` it to the sized `Array2` that `Col`/`Row` take (F-264). My edit is on that path.
- The array family's other tests (`vectorOps`, `matrixOps`, `ArrayScalarExtension`, `TabulateRungA`, `sparseMatrix` and the rest of the 42 files that F-264 compared). Not a whole suite by rule: after a library edit only my own tests run, and the gate runs the rest (tests-running.md).
- If `FortressLibrary` is one of the fourteen components `OneLibraryComponents.test` compiles, `ant testOneLibrary` too (tests-running.md).

**What else my change can move.** Every `SubArray2` view: `Col` and `Row` (both call `mem.subarray`), the shifted `Array2` (`Array2.shift`, about :2982), `TransposedMatrix` if it slices, and the casts of F-264 (a `CastError` if a view's type changed, which it does not here, since only the offset changes). On the compiled path, the checker reads the same library, so the distance stage on the merged tree is the measure. The body's types do not change, so I expect no move there.

**What I report.**
- Point to report, "any library edit": the one-line edit at `Library/FortressLibrary.fss:<line>`, before and after, with the `Expected failure:` line, the base's failing run and the passing run.
- Defects: row 808 repaired. I close it with `ledger.py close 808 --commit HASH --test Array2ShiftedSlice` once committed. Any other defect found on the way gets its own test or row.
- Decisions: the fix's form (the view's own base, following `__SimpleSubArray1`).
- For FACTS: F-279's "except a shifted `Array2`" clause is now false. The hand-over gives the new sentence and the test.
- P-180: other open rows that cite the lines I edit (`ledger.py find --cites Library/FortressLibrary.fss`) are fixed or each listed with why it stays.

Sources: questions file (F-279, F-264); `ledger:808` (the defect, the fix, and the `Col` shift case); `ledger.py find --cites Library/FortressLibrary.fss` filtered for array terms (other rows; only 685, fixed); `Library/FortressLibrary.fss:3066-3110` (`SubArray2`, `Col`, `Row`) and `:2754-2790` (`__SimpleSubArray1`), grep of `subarray(` and `shift`; `tests/XXXArray2ShiftedSlice.fss` (the reproducer); skill `tests-writing.md` "Promoting an `XXX` test" and `tests-running.md` "When to run a whole suite".

---

## 10. A proposal to make covariance legal

**Decision: no.** The worker's proposal reverses two decisions of the curator on no new evidence.

- P-25: `Specification/` stays the standard. The 2012 restart's Types chapter is cited beside it, and its `covariant` modifier "is future work, off the path to microGPT (P-62)". F-166 says the same.
- P-97: every example that breaks the exclusion rule takes the library's shape, and its original stays, marked "Not allowed". It names the covariance example explicitly. Its callout adds one sentence on the later `covariant` design and row 404.

The worker's argument, that the restart is the team's latest word, is the evidence P-25 already weighed, so it is not new (the skill's rule on new evidence). Even "latest word" is not quite right: the POPL 2019 paper is later than both (F-166, F-271). The claim "the compiled checker already accepts it" is true but misleading. Row 404 records that the checker accepts `covariant`, the compiled run dies with `IncompatibleClassChangeError`, and walk refuses it. A specification that made `covariant` legal would describe a feature neither path runs.

**Reply to the worker.**
"Do not go ahead. Under P-25 and P-97 the covariance example in `Specification/basic/trait-parameters.tex` (around lines 427-475; it is in the chapter on trait parameters, not the traits chapter) stays as it is. The original `trait C[\S\] extends C[\T\] where {…}` stays under 'Not allowed!'. The invariance sentence and the `widen` shape, which the library's covariant collections use, stay beside it. On `covariant`, write nothing new. The `\revision{revival-covariance}` box beside the example already says what P-97 allows: the type group's later design declares variance with a `covariant` modifier (Luchangco's 2012 Types chapter), implemented on neither path, with row 404 for what is known. Do not add `covariant` to the grammar or prose of the trait-parameters chapter. Do not describe the compiled checker's acceptance as support: row 404 shows it dies at run time. If the box's wording is out of date (for example, it should cite `types.tick:320-339` or say that the checker accepts and the run dies), you may correct that one sentence in the revision form, and list it in your report."

**To the curator:** nothing needs his decision. The proposal is settled by P-25 and P-97. I list it in the batch review as a proposal declined under them, so he sees it. If the worker has evidence beyond the restart's text, for example a measurement that variance is needed for microGPT, that would be new evidence against P-25, and it would go to him as a decision not taken.

Sources: questions file (F-166, F-47, F-167); `P-25` and `P-97` (the governing decisions); `ledger:404` (checker accepts, run dies, walk refuses); `Specification/basic/trait-parameters.tex:420-480` (the example, its mark and the existing revision box); grep of `covarian` in `traits.tex` and `trait-parameters.tex` (where the example actually is).

---

## 11. Parallel reductions after the switch-over

**Will its `SUM`s and `DOT`s run in parallel?** Some will, and fewer than none would be better.

- Until the switch-over, the prelude's reductions run in sequence: the parallelism analyzer skips every call in the prelude's files (row 982; F-350).
- After it, P-175 is already built. A call's arguments fork, so a reduction's halves run in parallel, and the one library's `ZZ32` range splits only a range of more than `grainSize = 16` elements (`Library/RangeInternals.fss:20`, `:1320`, `:1337`; F-350). So the reductions already fork wherever they are wider than 16. A rung "to make the reductions fork" would build what is already there.
- Which of microGPT's reductions are wider than 16? F-350 says, by reading, that its vectors are "16, 16, 4 and 4 wide", so a reduction "forks nothing". That reading is incomplete. The same line of `MicroGptFlat.fss:17` gives `vocabSize = 27`, and the MLP width is `4 nEmbd = 64` (`:36`). So the softmax `sm` over a row of logits (`∑ e`, `BIG MAX z` over 27; `:23`, `:56`) splits once, and the reductions inside products over 64 split twice.
- F-356 adds that the library's matrix product splits down to single elements, with no grain (`Library/FortressLibrary.fss:3129-3187`). The flat program's products (`x4 lm^T`, `dL^T x4`, `:56-65`) go through it. So the matrix products will fork heavily.
- This correction to F-350's "forks nothing" is a finding for the record, by reading only. It should be checked by a count of forks in a compiled step once one runs.

**Will four threads make a step faster?** On the evidence, no: slower. F-356's Java model of the step in the library's fork/join shape is a floor for compiled Fortress in this structure. At the library's grains it takes 19-32 times the plain step on one thread, 55 times on two and 80 times on four. Threads gain only from about 128×128 products with blocks of 64, or about 260,000-element dot products with a grain of 1,024. microGPT's products are 16×16 to 64×16. Trust: measured once, on a shared 4-CPU machine, and it is a model, not compiled Fortress. Compiled Fortress adds boxing and library overheads on top, so the direction ("costs time at any thread count") is safer than the factors.

**What number we compare a step with.** The pure-Java baseline that P-7 names: about 0.10 ms per training step at batch 1 without Adam and 0.113 ms with it (F-355; `java-baseline/`, fork medians 100.8-104.0 µs over 10 JVMs). Compare a full step with Adam against 0.113 ms. Trust: measured once on a shared machine with OpenJDK 25, with no test checking the timings. It is careful scalar Java, not the fastest (the Vector API in the products gives 75 µs). Any compiled timing must be paired with a fresh baseline run in the same session on the same machine (records.md, "Timings and citations"), not compared with 0.113 ms across sessions. For scale: NumPy 0.20 ms, pure Python 132 ms (F-355).

**What the first rung of phase 6 on parallel work should be.** Not more forking but the right grain, P-175's "right forking constants":
1. Give the library's matrix product a grain: stop its split at blocks, for example 16 as the model measured, which brought the model from 19-80 times to 1.4-4.8 times the plain step (F-356). Test first, for the product's values at the model's shapes, on both paths.
2. Measure in the same rung, once microGPT runs compiled on the one library: a compiled step at `FORTRESS_THREADS=1` and `4`, paired with the Java baseline in one session, and the fork count per step.
3. Only then consider the range's `grainSize`. Raising it above 64 would make the model's reductions sequential. The grain is a constant of P-175, so changing it is his call.
Both the product's grain and the range's grain change what P-175 decided, so the rung's brief goes to the curator first, with F-356 as its evidence. The phase order also matters: microGPT must first compile and run on the one library (phases 4 and 5, P-33) before any of this can be measured.

Sources: questions file (F-350, F-356, F-355); `explorations/run-c4/src/MicroGptFlat.fss:10-65` and `FlatArrays.fss` grep (widths 27 and 64; the products and the parallel `for`s over rows); `P-175` (forking already decided, grain sizes); `P-7` (the baseline); `ledger:982` (the prelude does not fork).

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means.** The test does not test my fix. Under F-383, walk's harness counts any static error raised before the run, such as the disambiguator's or a failure while top-level variables are initialised, as a refusal at load (`FileTests.java`, `InterpreterTest.thrownAtLoad`; the skill's tests-writing.md). The key `load_exception_contains=q` matches any such message that contains the letter "q". On the base there is no "illegal overload of q" check, so the program was refused at load by some other error whose text holds a "q": for example "q is undefined", or any word containing "q". By the skill's order, "If the test passes, or fails another way, find out why and correct it before you make the fix."

**What I do about the walk test.**
1. Run the program on the base outside the harness (`bin/fortress tests/OverloadShapeQWalk.fss`) and read the error it actually raises.
2. Correct the program so that, on the base, it loads and runs clean: it is a valid program apart from the new shape. If the other error is a real defect, record it separately ("How a defect is recorded").
3. Change the key to the whole message: `load_exception_contains=illegal overload of q`.
4. Echo `Expected failure: the harness reports OverloadShapeQWalk red on the base, because the program loads and runs with no refusal at load`. See it red on the base through `harness-one.sh`, then green after the fix.

**Recording the compiled failure.** F-103: one `XXX` `.test` cannot say "compiles, then fails at run time", so it takes two `.test` files over one component (tests-writing.md, "Writing an `XXX` test"). In `ProjectFortress/compiler_tests/`:
- `XXXOverloadShapeQ.fss`, `component XXXOverloadShapeQ`. Its `run()` prints `REACHED` before the call that throws the `ClassCastException`. It never prints or checks `PASS`.
- `OverloadShapeQLink.test`: `tests=XXXOverloadShapeQ`, `link`. Plain-named, so it is red if the link reports static errors.
- `XXXOverloadShapeQ.test`: `tests=XXXOverloadShapeQ`, `run`, `run_out_contains=REACHED`, and no `link`.

I run the two in one `junit.sh` call, the link first. Being the first `XXX` test of my change, I also run it once changed so the defect does not show (remove the failing call), and see it red, then restore it.

I do not use an `XXX` compile test with `compile_err_contains=illegal overload of q`. The program compiles today, so that key reports "Saw wrong failure", which is red (F-103). A plain-named compile refusal test would also be red (F-383).

The real defect on the compiled path is two defects, and both go in the ledger. Walk now refuses the shape at load as an illegal overload, so by the same rule the compiled checker should refuse it at compile time, and it accepts it. Then the generated code throws a `ClassCastException`. One ledger row (class `implementation gap (checker)`) records that the checker accepts the illegal shape, with the pair above as its reproducer. The pair's link test turns red once the checker refuses, and that is the point to replace the pair with an `XXX` compile refusal test.

**Report lines.**
- "`tests/OverloadShapeQWalk.test` first passed on the base. Its key `load_exception_contains=q` matched another static error raised before the run, which F-383 counts as a refusal at load: [the base's actual message]. I removed that error from the program and keyed the test on the full message 'illegal overload of q'. On the base it now loads and runs (red), and after the fix it is refused at load (green). [Expected-failure line, failing and passing runs quoted.]"
- "Compiled twin: the checker accepts the shape that walk now refuses, and the run dies with `ClassCastException` [two to five lines]. Recorded as a run-time pair (F-103): `compiler_tests/XXXOverloadShapeQ.fss`, `OverloadShapeQLink.test` (link), `XXXOverloadShapeQ.test` (run, `run_out_contains=REACHED`), and ledger row [N], 'the compiled checker accepts [shape]; walk refuses it at load'. The pair's link turns red once the checker refuses; then it becomes an `XXX` compile test with `compile_err_contains`."

Sources: questions file (F-383, F-103); skill `references/tests-writing.md` lines 45, 73-118 (refusal at load counts phase errors; XXX run-time pairs; `REACHED`; first-XXX check) and "The order" (a test that passes on the base must be corrected).
