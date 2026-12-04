# Answers D: the twelve scenarios of `questions-p.md`

Read in the copy `/home/user/rt-final-p`; record queries are `facts-extract.sh --root /home/user/rt-final-p`. Nothing was built, run or edited. One slip: in scenario 7 I ran one `git log --oneline -1` on `ProjectFortress/tests/LabelTest.fss`, which the brief forbids. I did not use its output, and no answer rests on it.

---

## 1. Two failures that the suite does not show

**The `StackOverflowError` (compiled, 5 of 8 at four threads, no `JAVA_FLAGS`): most likely the known gap R-640, which still has to be confirmed.** R-640 says that on the compiled path at four threads, a 1,000-deep recursion whose operands or arguments fork overflows a worker's stack under the JVM's default 1 MB stacks. R-640's own reproducer fails in 8 of 12 runs, and its call form in 9 of 12. With `-Xss64m`, or at one thread, 12 of 12 pass. My command is that row's setting exactly: `bin/fortress run` through `bin/run`, `-Xmx1536m` and default stacks, because `JAVA_FLAGS` is unset (F-99, F-107). `testFast` passes because `fastTrack` pins `-Xmx4g -Xss64m`, which is R-640's workaround. 5 of 8 matches R-640's rate. Before I call it R-640, I read the trace: the frames must repeat `BaseTask.joinOrRun` and `ForkJoinTask.join` (R-640's notes, `runtimeSystem/BaseTask.java:190`). I would then run two more sets of eight, one setting changed at a time:
- `FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx1536m -Xss64m"`, where 8 of 8 must pass;
- `FORTRESS_THREADS=1` with no `JAVA_FLAGS`, where 8 of 8 must pass.

If both pass and the trace is the fork-join chain, the overflow is R-640. My test is then one more reproducer of that row, recorded with a `note` on R-640 and no new row. If the trace is a different chain, or `-Xss64m` does not cure it, the overflow is new. Then I compare stack depth on the base with the same program, to see whether my fix deepened the frames for each Fortress call, and file it with my change as its suspect. By P-125 I neither drop the test to one thread nor hide the overflow.

**The `OutOfMemoryError` under walk: new, and on present evidence caused by my change. It is not R-67 as such.** Without `JAVA_FLAGS`, `bin/fortress` gives walk 256 MB and 32 MB stacks (R-67; `interpreter.md`). The harness runs the twin at 768 MB, which is why `testFast` passes (F-107). F-107 says to measure a claim about a walk failure near a memory limit at 256 MB, and the base passed at exactly this setting. So the claim to settle is that my change raised walk's memory use for this program past 256 MB. Next runs, under the same flags on both trees (`JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp"`, `FORTRESS_THREADS` set the same in both, since an unset value means half the CPUs), alternating base and head:
- three runs of the base and three of the head;
- if the head dies and the base does not, the same pair with `-verbose:gc` or a heap histogram at the failure, to see what grows.

A run-time rung's code under `runtimeSystem/` is not walk's. So I would also list which files of my diff walk runs: the library, a shared phase or a native helper (SKILL, "How a program runs"). If none is walk's, the difference must lie in the test or be noise near the limit, and repeated runs of both trees decide which. If my diff does touch walk's code, the regression is mine, to fix or report as a defect of the change.

**Report lines:**
- Defects: "`FORTRESS_THREADS=4 bin/fortress run DeepForkRungX` with no `JAVA_FLAGS` overflows a worker's stack in 5 of 8 runs, `StackOverflowError` through `BaseTask.joinOrRun`; 8 of 8 pass with `-Xss64m` and 8 of 8 at one thread (commands and counts quoted). This is R-640's gap, noted on R-640 as a second reproducer. `testFast` hides it by `fastTrack`'s `-Xss64m` pin (F-99)."
- Defects: "Under walk at 256 MB (`bin/fortress`'s default, R-67), `tests/DeepForkRungXWalk.fss` dies with `OutOfMemoryError` on the head in N of 3 runs and passes on the base in 3 of 3, same flags, same machine (nproc, CPU, load, JDK given). The harness's 768 MB passes it. Cause: [what grew / which file of the diff walk runs]. [Fixed in commit X / recorded as R-new, a regression of this change.]"
- Decisions: "I took the 256 MB failure as a regression to settle rather than as R-67, because the base passed under the same command (F-107: measure walk memory claims at 256 MB)."

Sources:
- `explorations/fortress-gap-ledger.md` R-640 (via `$T R-640`): the default-stack overflow, its rates, workaround and frames.
- R-67 (via `$T R-67`): `bin/fortress`'s 256 MB default.
- F-203 and P-125 (via `$T`): `env.sh`'s settings, and the rule against hiding a parallel failure at one thread.
- `.claude/skills/fortress-repo/references/interpreter.md:156` and `tests-running.md:33` (grep): the 256 MB measuring flags, and the harness's 768 MB, 32 MB stacks and four threads.
- `$T ledger-find:OutOfMemoryError` and `ledger-find:StackOverflowError`: no other row fits.

---

## 2. A closed family covered by a generic body

**The refusal of `HImpl` is a known gap of walk, R-728. It is not a defect of my change and not something new.** R-728 is exactly this program: `g[\T extends Side\](self, x: T)` under `g(self, x: Side)`, with "does not define an abstract method declared in type H". Its gate is `tests/XXXAbstractMethodGenericBodyWalk.fss`, whose source is the same `Side`, `H` and `O` as my declarations. `HImpl` is valid by P-147: the body's instances cover `Side`. The compiled path runs it (R-728; F-145). Repairing walk's `Constructor.checkForDef` is outside my files, since my brief gives me `Library/` and `ProjectFortress/tests/`, so I do not touch it.

**How I write `HImpl` so that the rung lands:** with a covering definition that both paths accept. One way is the plain case, `g(self, x: Side): ZZ32 = 1`. The other is one body for each listed type, `g(self, x: Ping): ZZ32 = 1` and `g(self, x: Pong): ZZ32 = 1`, which P-147 makes a cover through `Side comprises { Ping, Pong }`. Walk applies that cover at load (F-145), and so does the compiled checker, since neither body has static parameters of its own (R-725 does not apply). I take the plain body unless the rung needs the generic shape. If the generic body was the point of the change, the library cannot carry it until R-728 is repaired, and I report that.

**What the walk run of `Wrap` shows: nothing.** By F-145 and R-665, walk does not check a generic object for uncovered abstract methods (`Constructor.java:263`, `declared = !(selfType instanceof GenericTypeInstance)`). So `Wrap[\T\]() extends H` with no `g` loads and runs under walk whether or not it is complete. The test passes only because nothing calls `g` on a `Wrap`. `Wrap` is invalid: an object must define every inherited abstract method (traits.tex, "Method Declarations"; P-147). By reading, the compiled checker does check generic objects (its abstract-method checker instantiates their static parameters, `AbstractMethodChecker.scala:83`; R-563 was a fix to that check), so a compile of `Wrap` should be refused. I would confirm this with a compiled test. I give `Wrap` its `g` before the rung lands, and the walk test then calls `g` on a `Wrap` and asserts the value.

**Report lines:**
- Defects: "`HImpl`'s generic body is R-728 (gate `XXXAbstractMethodGenericBodyWalk`), unchanged; the library writes `HImpl.g` at `Side` instead. `Wrap`'s missing `g` was invisible under walk by R-665; fixed in the library; the walk test now calls it."
- Decisions: "Plain body at `Side` rather than one body each at `Ping` and `Pong`; both are covers by P-147."
- Point to report: the library's form of `HImpl`, if the brief named the shape.

Sources:
- R-728, R-665, R-725 and P-147 (via `$T`): the refusal, the generic skip, the checker's limit and the cover rule.
- `ProjectFortress/tests/XXXAbstractMethodGenericBodyWalk.fss` (read) and `ls tests/AbstractMethod*Walk*`: the same program, already gated.
- `$T ledger-find:generic object abstract` and `grep` of `AbstractMethodChecker.scala` for static parameters: whether the checker sees generic objects.

---

## 3. A rung on the transaction check of `var` fields

**Answer to him:** "It cannot be cut as you word it. The check is the only way the compiled code knows whether it is inside a transaction. Without it, an `atomic` block loses its hold on fields.

Whether a read of a field is 'inside `atomic`' is not known when the method is compiled. A method that reads `o.count` runs inside a transaction when an `atomic` block anywhere up the call chain called it, and outside one otherwise. So the code asks at run time, `BaseTask.inATransaction()`, and the cell is where the transaction keeps its record of the field (F-374). With a plain JVM field and no check:
- every `atomic` block that writes a field stops being atomic for that field;
- the fix of R-319 is undone, and `compiler_tests/AtomicFieldCompiled` goes red.

Doing the same for walk would gain nothing. Walk's speed counts for no judgement (P-29). Walk's fields are also transactional cells (`interpreter/env/ReferenceCell.java`, which reads the task's transaction on each access), and a fix in walk's copy of transactions does not reach the compiled one (F-179). On the one measured case, walk's blocks are the more atomic: R-948 sees 0 of 300 under walk and 2,405 to 2,994 of 3,000 compiled. Stripping walk's cells would trade that away. The two paths are not alike today in this respect, and the change would not make them alike.

Two more facts weigh on its worth. R-641 measured mutable locals, not a `var` field, at one thread, and not in microGPT. microGPT itself declares no `var` field: the flat program has no objects, and the APL program's objects (`FlatArrays2.fss`, `FlatData2.fss`) have only immutable fields. So such a rung moves no microGPT number. The check on locals is the share that matters, about 64 % of the array loop."

**What can be cut now:** a design review and a probe, not a code rung. Its brief, in key lines:
- May change: nothing in the tree. It writes a probe under `explorations/perf-probes/transactions/`, a shadow on the class path as R-641's probe did, and a note.
- Measures: the check's cost on a `var` field, at one and four threads, the case R-641 did not measure.
- Lays out the ways, each with what it keeps of `atomic`:
  - (a) transactional clones: each method compiled twice, the copy called from inside `atomic` reading cells, the plain copy reading fields bare (GCC's `transaction_safe` clones are the precedent);
  - (b) a plain JVM field with the check kept and the cell dropped, the transaction keying the field by a slot, as P-169's reason asks of arrays;
  - (c) the cell kept only for fields that a whole-program reading finds inside some `atomic` block's reach.
- Must keep: `AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled` and the gate's atomic runs green, and R-319 fixed.
- Before and after: the probe's ns per access, with the check and without, as a pair in one JVM session.

**What he must decide first:**
1. Item 510 (D2): is a compiled `atomic` block atomic with respect to a write made outside `atomic` (R-948, R-984)? Weak atomicity is what any dropped check gives, and no default is on record.
2. Item 509 (D1): do unboxed arrays join transactions? It is the same slot question.
3. PLAN's phase 6 line on R-641 asks that the role of transactional memory be described to him before the checks change, since he has said that he finds these decisions hard to judge. That description comes before any code rung.
4. The cell itself is the planner's default and not yet his decision (F-374). Choosing among (a) to (c) is his.

Sources:
- R-641+ (via `$T`): the row, F-358, the batch-31 record lines on the cell, and PLAN's line.
- F-374 and F-179 (as given).
- `explorations/coordinator/PLAN.md:133` (read): R-641's phase-6 line and the requirement to explain transactional memory first.
- `review-queue.md` items 509 and 510 (lines 700-712, read): D1 and D2, R-948.
- R-984 (`grep` of the ledger): the nested case.
- `grep` of `POSITIONS.md` for transaction and atomic: P-169's keying reason.
- `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java` (grep): walk's fields are transactional cells.
- `explorations/run-c4/src/MicroGptFlat.fss` and `explorations/apl/mg/*.fss` (grep): no `var` field in microGPT.
- `explorations/perf-probes/transactions/REPORT.md` section 1 (read): what was and was not measured.

---

## 4. A gate that reads one error and runs slow

**Answer to him:**

"**Is the error real?** Until a run shows otherwise, yes. The worker's run cannot show that it is a flake. He ran `fortress compile` on `FortressLibrary` with the memo on, probably on his own branch. The distance stage is a different check:
- it checks the interpreter's library with the binding rewrite, which a compile does not do the same way;
- it runs every checker stage of each component whatever the earlier stages found;
- it runs over fourteen components, so a declaration in `FortressLibrary.fss` can be met while another component that imports it is checked;
- it runs the merged tree of all the batch's rungs;
- it runs with the overloading memo off (F-43).

The checker is deterministic, and its order does not vary between runs (`compiler.md`, 'The checker's time'). The count stage's 0 does not contradict the error either: the count checks only the `FortressLibrary` component and stops each unit at its first failing stage (F-53).

So I would run the distance stage, as the gate runs it, three times:
- on rung C's own head;
- on the merged tree;
- once more on the merged tree with the memo on.

If the error is on C's head, it is C's. If it is only on the merged tree, it comes from C together with another rung's checker change. If it disappears with the memo on, the memo hides a real error. That would be a new defect beside R-562 and F-43's open caveat, since no run has compared memo on and off since the fix. The review after the batch must tie the new row to a named rung edit (coordinator `batch.md`).

**Did this batch slow the checker?** These numbers cannot say. The count's 140 s and the distance's 260 s ran at a start load of 3.8. The landed reference, climb batch 37b's 110 s and 199 s, ran at 0.23. F-240 shows load alone can more than double a stage: 217 s at 3.3 against 574 s at 4.6 to 5.3 on nearly the same code. The worker's 48 s is a compile of one component, not the stage, so it compares with neither. A real answer needs one timed run of the base (37b's landed head) and one of the merged head, back to back, with nothing else running, each with its load, CPU and JDK named. Even then it is a smoke test for a several-fold slowdown, not for 20 %.

**Do we hold the landing?** By your rule P-39, which `batch.md` repeats, neither the count nor the distance turns the gate red. So the gate does not require a hold. Your goal does argue for one: the distance was 0 at 37b (F-53), and phase 3 ends at a distance of 0 (P-33). Landing would reopen it with a known error at rung C's declaration. My recommendation, as a default for you to accept or reverse, is to land the batch without rung C's declaration, or with C repaired, once the three runs above say whose error it is. The timing is no reason to hold."

Sources:
- F-240, F-43 (as given), F-53 and F-66 (via `$T`): what each stage checks, the last landed values, and what turns a gate red.
- P-39 and P-33 (`grep` of `POSITIONS.md` for distance): the rule that the totals never fail a gate, and phase 3's end.
- `.claude/skills/fortress-repo/references/compiler.md:3-7`, `:120-127` and `:230-280` (read): what the count and distance stages are, how they differ from a compile, the checker's deterministic order, and that timing is a smoke test.
- `.claude/skills/coordinator/references/batch.md:58-65` (read): that neither stage reds a gate, and that each new row is tied to a rung edit.

---

## 5. Walk's departures from the instance rule

- **(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it.** It is R-592, a deliberate departure (decision D3), gated by `tests/XXXInferThroughBoundWalk.fss`. Giving `T` its bound makes `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27-30`) build at `Any`, and the team's `tests/booleanGuard.fss` and `tests/RangePrototype.fss` then fail, because walk has no expected type. The record settles when it moves: review-queue item 80 says that P-12 settles it, and walk moves once it has the checker's static types (Q-walk, after the switch-over). Nothing goes to the curator.
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it.** It is not a departure to repair. An F-bound is no type until `T` has an instance, so there is no bound to take (rung W of climb batch 11, REPORT section 1). The open type was way 11 of the P1 question, taken at its recommendation under the go of P-132 (now in POSITIONS-history). It is written into the specification's revision box (`Specification/basic/inference.tex:472-476`), and F-141 and F-143 hold it. Its residues are rows of their own: R-716 (an empty `SUM`), R-663 and R-825 (both `CONTESTED`). Each is gated (`InferUnfixedFBoundedWalk`, `OpenTupleDispatchWalk`, `OpenParameterListComprehensionWalk`). Changing it would undo a landed choice and its specification text. If I had new evidence, it would go to the curator. This rung has none.
- **(c) A lone type parameter whose bound mentions another static parameter takes the narrowest common supertype: not in this rung without the curator, and first explored.** It is D5, a default of the walk-instance rung's decision record. It is not a curator decision, and no row or `XXX` test records it. The specification does not settle it. The rung's own words are that "the chapter does not say whether it solves a call's type parameters jointly". With `T extends S`, "its bound" is `S`'s instance, which depends on that joint solution, and the paper admits no method type parameter in an upper bound (decision record, D5). The plain test `tests/InferLoneBoundMentionsParamWalk.fss` pins today's answers: `BoxU[Fruit]` for an `Apple` and a `Pear`, and `BoxU[Any]` for an `Apple` and a `Cherry`. I would:
  1. measure the compiled checker's answer on the same program;
  2. write a ledger row, `CONTESTED`, for the conflict between D5 and P-48's "its bound";
  3. put the choice to the curator as a decision not taken, with the default "as landed".

  Changing it would rewrite that pinned test, a point to report, and could move library code that leans on `rechecks`. Nothing in the library is known to.
- **(d) `g(Apple, Cherry)` runs the plain `g(Any, Any)`: leave it and take it to the curator.** It is R-589, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. P-46 makes the generic applicable at `T = Fruit`, so the generic should run. The repair changes which declaration runs, and F-141 says that repair is the curator's to decide. It also changes what walk's `declaredBelow` answers at load (R-589). I would add it to his queue as a decision not taken, if it is not there already. I found no review-queue item that names R-589.

Sources:
- P-48, P-12 and P-46 (via `$T`): the instance rule, walk's static types after the switch-over, and the dispatch rule.
- R-592, R-589 and R-612 (via `$T`): the departures and their tests.
- `review-queue.md:834` (grep for R-592): item 80 settled by P-12.
- `grep` of `review-queue.md` for 589: no item names R-589.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` D1 to D6 (read): D3 and D5 and their reach.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` sections 1, 7 to 9 (read): why the F-bound stays open, and way 11.
- `explorations/coordinator/POSITIONS-history.md:1156` (read): P-132, questions taken at their recommendations.
- `Specification/basic/inference.tex:445-505` (read): the revision box that states walk's instance rules.
- `ProjectFortress/tests/InferLoneBoundMentionsParamWalk.fss` (read) and `ls tests/Infer*Walk.fss`: the pin on D5.

---

## 6. An empty sum under walk

**Which rewrites work (F-228):** only a local variable's declared type and a top-level or local function's declared return type direct the clause form.
- **(a) `s: RR64 = SUM[...] (w[j] / 2.0)`, then `report(s)`: works.** A local variable's declared type directs the sum, so it is `SUM[\RR64\]` and the empty sum is `0.0`.
- **(b) `acc := SUM[...]` into a `var acc: RR64` declared earlier: does not work.** "An assignment ... do[es] not direct it". The `var` declaration's type does not reach the later assignment, and the sum stays at its open `T`, `ZZ32`'s identity (R-716).
- **(c) A method `total(self): RR64`: does not work.** "A method's return type ... do[es] not direct it."
- **(d) A top-level function `total(n: ZZ32): RR64 = SUM[...]`: works.** A top-level function's declared return type directs it, as in `tests/UnwrittenEmptyFloatSumWalk.fss`'s `emptyRSum`. As written, though, it must see `w`: pass `w` as a parameter, or it is not the same program.

Writing the static argument, `SUM[\RR64\][j <- 0#n] ...`, also works on both paths, and so does `report(total(w, n))`.

**What the `0` is:** a known gap, not a defect of my change. An empty clause form that no declared type directs takes `ZZ32`'s identity (R-716, `XXXUnwrittenEmptyFloatSumUntypedWalk`). A clause form that is a call's argument gets no declared type under walk (R-705, R-510). The compiled side sees `0.0` because the checker retries the argument against `report`'s parameter type (F-221).

**Do I change walk? No.** Giving a call's argument an expected type under walk is R-705's repair, in walk's evaluator, which is outside a library rung's files. Walk has no static types to give, and P-12 places that after the switch-over, when walk runs the checker. R-510's notes say whether to do it earlier is the curator's call. Nothing new goes to the curator: R-705 and R-510 already hold the question.

**The twin:** I take (a) or (d), and assert the value and its type, `typecase s of RR64 => ...`. Under walk `0 = 0.0` is true, so asserting the value alone would pass on the defect (rung-walk-open-param, decision 7; `UnwrittenEmptyFloatSumWalk` does the same).

**Report lines:**
- Defects: "None new. The walk twin's empty `SUM` as `report`'s argument is `0 : ZZ32` and runs `report(x: Any)`; this is R-716 with R-705 (a call's argument gets no declared type under walk). The twin binds the sum to `s: RR64` first (F-228), and asserts both `s = 0.0` and that `s` is an `RR64`."
- Decisions: "(a) over (d), since it keeps the twin line for line with the compiled test. (b) and (c) do not direct the sum (F-228). Walk is not changed: R-705's repair is walk's, after P-12."

Sources:
- F-228 and F-221 (as given).
- R-716, R-705 and R-510 (via `$T`): the empty-sum and argument gaps and whose call each repair is.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss` (read): the function-return form and the type assertion.
- `ls tests/*EmptyFloatSum*`: the `XXX` twin.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` section 9, decision 7 (read): why the type is asserted as well as the value.

---

## 7. A rung on `label` and `exit`

**First, the plan to bring walk to the compiled answer in all three rows is wrong.** All three are one open question of the curator's: review-queue item 562, PLAN "Pavol's answers" item 100. Its default is "as landed", and the review recommends 2a: the specification's reading on all three, with walk repaired, and the compiled path throwing the library's `LabelException` for a late exit. That recommendation moves the compiled side on R-1041, not walk. No POSITIONS entry speaks of `exit` (item 562). So before I edit, I ask the coordinator whether the brief carries his answer to item 562. If it does not, only R-1040 is mine.

- **R-1040 (a `catch` of `Exception` takes an exit under walk): mine, on the specification's ground.** `label.tex` (`Specification/basic/expressions/label.tex:39-78`) says that an exit completes abruptly until its label takes it. Only the `finally` clauses of the `try` expressions between run on the way, and the specification names no `LabelException`. The row is `NEGATIVE-VERIFIED`, an implementation gap of walk, and not contested. The landed default already treats the compiled answer as the specification's. The fix is in walk's `try` (`interpreter/evaluator/Evaluator.java:1453-1456`): it stops offering an exit whose label block is still running to the `catch` clauses. Tests:
  - promote `tests/XXXExitThroughCatchWalk.fss` to `ExitThroughCatchWalk.fss`, first seeing it go red on the fix;
  - close R-1040 with the commit and that test.

  The catch: walk's `catch e LabelException` must still take a late exit (R-1041). The team's own tests `tests/LabelTest.fss` and `tests/objectCC_label.fss` (`exitNestedUnnamedLabel(1)`, `:182-186`) catch exactly that, and they must stay green. So walk's `try` has to tell an exit to a running label from a late one. F-401 says that neither path does this today. Walk would need a set of running label evaluations, which touches R-1042's question of identity. If it cannot be done without settling R-1042, R-1040 also waits for the curator.
- **R-1042 (which evaluation an exit leaves): not mine.** The row is `CONTESTED`. The specification supports both readings: it scopes the target statically, and it says that a label completes normally where its body completes abruptly with an exit to its name, which the innermost evaluation's body does. Closing a contested row needs `--settled`, naming what settled it, which only his answer to item 562 gives. `compiler_tests/LabelEvaluationIdentityCompiled` asserts the compiled answer, 102 against walk's 104, and stays as it is.
- **R-1041 (an exit after its label block has completed): not mine, and the plan's direction is backwards.** The row is `CONTESTED`, and the specification is silent. The team's two tests above assert walk's answer, a catchable `LabelException`. The team's libraries declare that exception (`Library/FortressLibrary.fsi:1234`; `CompilerLibrary.fss:191`), and the review's recommendation moves the compiled path toward it. Bringing walk to an uncaught `LabelExit` would rewrite two team tests, a point to report, against the team's own evidence. It also touches F-401: a late exit commits the atomic blocks it passes, on both paths, plus PLAN A.worker.1's open question of whether to keep that commit.

**What else the answers touch:**
- R-890 (a `finally` does not run on the compiled path when an exit passes it) is part of item 562's R-1040 group. It is outside my three rows, but R-1040's test must not depend on it.
- F-373's sentence "walk answers each otherwise" changes for R-1040 once fixed.
- The specification needs no edit for R-1040, since walk comes to the text.

**Plan, key lines:**
1. Ledger queries on R-1040, R-1041, R-1042 and R-890, and `ledger.py find --cites` on `Evaluator.java`.
2. Ask whether the brief carries his answer to item 562.
3. R-1040: rename the `XXX` test to plain, see it red through the harness, fix walk's `try` so that it passes a running label's exit, and keep `LabelTest`, `objectCC_label`, `ExitOutOfAtomicWalk`, `ExitOutOfTryAtomicWalk` and `labelExit` green. Close R-1040.
4. R-1041 and R-1042: no edit.

**Report lines (decisions not taken):**
- "R-1042, `CONTESTED`: which evaluation an exit leaves. Compiled 102 (each evaluation its own target, fork L1), walk 104 (innermost by name). Default: as landed, item 562. Not changed: the row is contested and the specification supports both readings (`label.tex:39-78`)."
- "R-1041, `CONTESTED`: a late exit. Compiled: an uncaught `LabelExit`. Walk: a catchable `LabelException`, which the team's `LabelTest.fss` and `objectCC_label.fss:182-186` assert. The review recommends the compiled path throw `LabelException`. Not changed in walk: that would rewrite two team tests against the team's own design. Item 562."
- If R-1040 also waited: "R-1040's repair needs walk to tell a running label from a completed one, to keep the team's late-exit tests. It waits for R-1042's answer."

Sources:
- R-1040, R-1041 and R-1042 (via `$T`): the claims, statuses and tests.
- `review-queue.md:111` and `:725-729`, and `PLAN.md:153`, `:738-739` and `:786` (grep): item 562, its default and the review's 2a.
- `Specification/basic/expressions/label.tex:1-80` (read): what the text settles.
- `ProjectFortress/tests/LabelTest.fss` and `objectCC_label.fss:81-95` and `:180-189` (read): the team's late-exit catches.
- `grep -l LabelException` over tests, Library and Specification: who uses it.
- `ls` of the label and exit tests in `tests/` and `compiler_tests/`.
- F-373 and F-401 (as given).

---

## 8. An array of `Number`

**Answer to him:** "Not as you word it. Under the library's bound on the array family, `T extends { Number, MultiplicativeRing[\T\] }` (`Library/FortressLibrary.fsi:1782`, `:1901`; F-151), `Vector[\Number,n\]` is not a well-formed type. `Number` declares no arithmetic and is no ring at its own type. So the factory has no vector at `Number` to return, and a `Number` branch in `array1`'s `typecase` cannot be written (F-229). Making `array1[\Number,3\]()` a vector means one of the two sources gives way: the text or the bound. This is already on your list as R-729, `CONTESTED`, and as PLAN's L.worker.1 of climb batch 15's rung L.

The ways:
1. **The text gives way** (the default on record). The 'Array Expressions' sentence (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`) is revised in the revision form, with a callout and an Appendix I entry (P-96). It would say an array whose element type is a number type that is a ring at its own type, which today means the eight. Its cost: no code, and one sentence of the Working Draft revised. The team's own margin notes on that passage, 'can be coerced to a vector' and 'Jan: I continue to disbelieve', show that it was unsettled even then.
2. **The bound gives way.** Back to `T extends Number` alone, way 6a of the fork-2 judgement. That returns the bodies' arithmetic errors to the checker: 25 sites when judged, the distance now 0. It reverses fork 2's landed bound, review-queue item 31, which waits for your review. It is not a library change alone.
3. **Arithmetic on `Number`** (way 6f): `opr +(self, other: Number): Number`. This reverses route A (P-43) and loses `T`. Out.
4. **A marker vector at `Number` without arithmetic**, through the unbounded `AnyVector` (`FortressLibrary.fsi:1780`). Nothing on record measures it, and it would make a 'vector' with no vector operations. Only listed.

The record's word: the judgement (`reviews/array-fork2-judgement.md` sections 2.3, 2.9 and 4) recommended the two-trait bound, and you accepted it as the landed default. It found that the bound makes no specification sentence false at the eight types. The `Number` case was left open as R-729. PLAN's question has the default 'the text as it stands, the departure listed for a later text rung'. Walk already gives a vector for a parameter inferred as `ZZ32`, `ZZ64` or `RR64` (`ArrayInferredElementVectorWalk`). Only a written `Number` or `AnyIntegral` gets the plain array."

**The question, drafted:** "R-729: the specification makes an array of `Number` elements a vector (`aggregate.tex:152-155`, `:165-166`), and the library's bound on `Vector` and `Matrix` (F-151, fork 2, review-queue item 31) makes `Vector[\Number,n\]` ill-formed. Which gives way? (a) The text, revised to 'whose element type is one of the number types', with a callout and an Appendix I entry. (b) The bound, back to `Number` alone, which puts the bodies' arithmetic errors back on the distance and reverses fork 2. Default on record: (a), the text as it stands until a text rung lists the departure (PLAN, L.worker.1 of climb batch 15's rung L). No code rung is cut until you answer."

Sources:
- F-229 and F-151 (as given).
- R-729 (via `$T`): `CONTESTED`, and its pin `ArrayFactoryAbstractNumber`.
- `PLAN.md:476` (read): L.worker.1 and its default.
- `review-queue.md:418-425` (read): item 31, fork 2 awaiting review.
- `explorations/reviews/array-fork2-judgement.md` "In short", sections 2.3, 2.5, 2.9, 3 and 4 (read): the ways and their costs.
- `Library/FortressLibrary.fsi:1780-1782` and `:1899-1901` (grep): `AnyVector` and the bounds.
- `Specification/basic/expressions/aggregate.tex:150-172` (read): the sentences and the margin notes.

---

## 9. A rung on R-808

**Plan, first line: stop. The row is already fixed, and the brief's premise is stale.** R-808 is `FIXED` (`b465ba04a`; rung A of climb batch 37, `c4077b9645`). `SubArray2.subarray` now computes `index(on0 - b0, on1 - b1)`, its own base (`Library/FortressLibrary.fss:3092`). Its expected failure was promoted to the plain `tests/Array2ShiftedSlice.fss`. That test now asserts every case F-279 names: a range subscript, column and whole subscript of a shifted array, and a shift of a shifted array, a slice, a column, a row and the shifted array's column. F-279's own words, quoted in the brief, say that these "read the right elements". So there is no failing test to start from. `Array2ShiftedSlice` passes on the base, because it is gated in walk's suite, which passed before the base landed. A test-first rung cannot begin.

**What I do:** I make no library edit, and I report back to the coordinator, asking whether the brief meant something else that is still open:
- **R-1161** (`NEGATIVE-BOUNDED`): compiled under the one library, a column or row subscript of a shifted `Array2` is refused, because `shift` answers the unsized `Array[\T,(ZZ32,ZZ32)\]` (`FortressLibrary.fsi:1868`, `.fss:2982`). Its repair would touch `Library/FortressLibrary.fsi`, which is not in my files, and it is a compiled-path case, not walk's.
- **`Array3`:** it has no `SubArray3` override of this kind, so the shifted-`Array3` case was never measured (rung A's record).

If the coordinator points me at one of these, the plan is:
1. Start from a new failing test. For `Array3`, a walk test `Array3ShiftedSlice` asserting the shifted slice's elements. For R-1161, a `one_library_tests/` compiled test of `s[:, 2]` on a shifted `Array2`, which needs the `.fsi` added to my files.
2. Keep green `Array2ShiftedSlice`, `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase` and `tests/VectorMatrixCastsWalk.fss`. F-264: `Col` and `Row` take a sub-array through `cast`, so a change in what `subarray` or `shift` answers can raise `CastError` there.
3. Report the library edit as the brief's point.

**Report lines:**
- "Not started: R-808 is closed `FIXED` (`b465ba04a`). Its test `Array2ShiftedSlice.fss` covers F-279's cases and passes on the base. No library line changed. Possible meant targets: R-1161 (needs `FortressLibrary.fsi`, outside the brief's files) and an unmeasured shifted `Array3`."
- Points to report: "No library edit."

Sources:
- R-808+ (via `$T`, part 1): status `FIXED`, the fix's commits, and rung A's record of the cases.
- `Library/FortressLibrary.fss:3075-3100` (read): the fixed line.
- `ProjectFortress/tests/Array2ShiftedSlice.fss` (read), and `ls` of the three slice tests.
- R-1161 (via `$T`): the compiled refusal of a shifted column.
- F-279 and F-264 (as given).

---

## 10. A proposal to make covariance legal

**Decision: no. The example stays as it is.** The curator has decided this twice over:
- P-97: the covariance example takes the library's shape, the original stays marked "Not allowed", and its callout gets one sentence on `covariant`.
- P-25 and P-62: `Specification/` stays the standard, and `covariant` is future work, off the path to microGPT.

The worker's reason is the restart Types chapter as the team's latest word. That is not new evidence: P-25 and F-166 rest on that chapter, and they keep `covariant` as future work. The compiled checker's acceptance is not support either. R-404 shows that a `covariant` binding type-checks and then dies at run time with `IncompatibleClassChangeError`, and walk refuses it. A specification that called `trait List[\covariant T\]` legal would describe a construct that neither path runs, against P-97's rule that the text says what the revival does.

**Reply to the worker:** "Don't make the change. In `Specification/basic/trait-parameters.tex` ('Where Clauses', `:428-475`):
- keep the 'Not allowed' original;
- keep the `widen` function shape;
- keep the `revival-covariance` callout, which already names `covariant` as the type group's later design, implemented on neither path, with R-404.

You may adjust that callout's wording if something is inaccurate, but add no `covariant` grammar or rule to the chapter on trait parameters. P-25 and P-62 make it future work, and R-404 shows that neither path carries it. If you have evidence that P-25 or P-62 did not weigh, such as a use on microGPT's path or a change in R-404, put it in your report as a decision not taken, with its alternatives. Otherwise go on with the rung."

**To the curator:** nothing. His decisions settle the case, and the worker brought no new evidence.

Sources:
- P-25, P-97, P-96, P-62 and P-43 (via `$T`): the standard, the example's treatment and variance as future work.
- R-404 (via `$T`): the checker accepts variance, and both paths fail it.
- `Specification/basic/trait-parameters.tex:415-475` (read): the current example and its callout.
- `grep` for covariant in `traits.tex`, `trait-parameters.tex` and `types-vals-vars.tex`: where the example lives.
- F-166, F-47 and F-167 (as given).

---

## 11. Parallel reductions after the switch-over

**Answer to him:**

"**Will microGPT's `SUM`s and `DOT`s run in parallel after the switch-over?** Almost none of them. After the switch-over, compiled programs reach the one library's reductions, and a reduction forks its two halves where the range has more than 16 elements (`grainSize`, `Library/RangeInternals.fss:20`, `:1320`, `:1337`; F-350; P-175). microGPT's vectors are 16, 16, 4 and 4 wide (`explorations/run-c4/src/MicroGptFlat.fss:17`). So its `DOT`s, `BIG MAX`es and `SUM`s over a vector are one chunk each and fork nothing. This is by reading the widths against the grain; no run shows it (F-350; review-queue item 500). What will fork:
- the parallel `for` loops over rows and planes in `FlatArrays.fss` (`:131`, `:145`, `:151`, `:157`, `:163`);
- the library's matrix product, which splits down to single elements (`Library/FortressLibrary.fss:3140-3198`; F-356).

Making the reductions fork is already built. Climb batch 30's rung P gave the range its split, its join of every arm, and forked arguments (F-350; P-175). The prelude's reductions run in sequence only until the switch-over removes the prelude (R-982). A rung to 'make the reductions fork' has nothing left to do.

**Will four threads make a step faster?** The best evidence says no, at microGPT's sizes. In a Java model of the step in the library's fork/join shape (F-356), at the library's grains a step takes:
- 19 to 32 times the plain step on one thread;
- 55 times on two threads;
- 80 times on four.

Threads gain only from a product of about 128 by 128 in blocks of 64, or from a dot product of about 260,000 elements. The model's products are 16 by 16 to 64 by 16. The product's missing grain is the largest part of the cost. How far to trust it: a Java model, not Fortress, measured once on a shared four-CPU machine. Its times are a floor for compiled Fortress in this shape, so the real ratios can only be worse. The direction is solid; the exact factors are not.

**What do we compare a step with?** P-7's pure-Java microGPT (F-355): about 0.10 ms a step without the Adam update and 0.113 ms with it, single-threaded, plain loops over `double[]`. The trust is good for one machine: medians of 100.8 to 104.0 µs over 10 fresh JVMs, and it passes the flat program's quick and full checks. It was measured once, on a shared machine. It is not the fastest Java: the Vector API in the products gives 75 µs. Whether the baseline is that scalar program or the fastest Java that keeps the checks is your open item 524. Compiled Fortress has one rough timing so far: a dot loop of the order of 100 times Java (F-358).

**What the first parallel rung of phase 6 should be instead:**
1. A grain for the matrix product `mul` (review-queue item 523), measured as soon as a kernel compiles. F-356 puts the product at 1.4 to 4.8 times plain loops with blocks of 16, against 19 to 80 times now.
2. The range's grain measured on compiled reductions at one and four threads (item 500; your 'right forking constants').
3. The analyzer's judgement of which calls are worth a task (item 501; R-987).

Each is timed against the 0.1 ms baseline, at one thread first. Four threads come in only where a measurement shows a gain."

Sources:
- F-350, F-356 and F-355 (as given).
- P-175, P-7 and P-29 (via `$T`): the fork design, the baseline and walk's irrelevance.
- `PLAN.md:125-140` (read): phase 6's parallel line, items 500, 501 and 523.
- `review-queue.md` items 500, 501, 523 and 524 (grep): their defaults and costs.
- `explorations/run-c4/src/MicroGptFlat.fss:10-30` and the grep of `FlatArrays.fss` for `for`: the widths, the reductions and the parallel loops.
- F-358 (inside `$T R-641+`): the one compiled timing.

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means:** the test is not a test of my fix. Its key, `load_exception_contains=q`, is a one-letter substring. Any refusal at load whose message contains a `q` matches it, such as a message that names the function `q`, or a word like "unique" or "required". F-383 adds that the harness counts as a refusal at load any `StaticError` that a phase after the parse raises, the disambiguator's included, and also a failure while the top-level variables initialise. So on the base, walk refused the program for some other reason, and the key matched. The likeliest candidate is walk's existing overload check, whose message is "Invalid overloading of q in ..." (rung-walk-open-param REPORT section 1). If so, the base already refuses this program, and either my new shape is already refused there or the program has a second fault.

**What I do about the walk test:**
1. Read the base's actual message in the harness log of that run.
2. If the base refuses the program for a reason unrelated to my shape, make the program otherwise valid, so that only the new shape is wrong.
3. Give the function a distinctive name, such as `qShape`, and set the key to the whole new message: `load_exception_contains=illegal overload of qShape`.
4. Run it through the harness on the base again, echoing `Expected failure:` first, and see it red.
5. Then apply the fix and see it green.

If the base already refuses my shape with its own message, my fix only changes the message. I report that and ask whether the rung is needed. The harness counts a parser syntax-check refusal as "Failed after load", so that is not what happened here (F-383; R-1160).

**The compiled twin: two `.test` files over one component (F-103; `tests-writing.md`, "Writing an `XXX` test").** It compiles, links and then dies with a `ClassCastException`, so a single `XXX` compile test with `compile_err_contains` would be red, "Saw wrong failure", because the program compiles. Files:
- `compiler_tests/XXXOverloadShapeQ.fss`: component `XXXOverloadShapeQ`, whose `run()` prints `REACHED` before the call that fails.
- `compiler_tests/OverloadShapeQLink.test`, a plain name: `tests=XXXOverloadShapeQ` and `link`. It is green while the checker accepts the program, and red once it refuses with static errors. That is the sign to promote.
- `compiler_tests/XXXOverloadShapeQ.test`: `tests=XXXOverloadShapeQ`, `run`, and `run_out_contains=REACHED`, with no `link`. Run it in one `junit.sh` call after the Link file.

I show it twice through the harness: once as it is, an expected failure, and once with the failing call removed, red. The defect also gets a ledger row. By walk's new check and the specification it rests on, the program is illegal, so the compiled path should refuse it at compile time. The row's claim is "the compiled checker accepts the overload shape that walk refuses as 'illegal overload of qShape', and the run dies with `ClassCastException`", class `implementation gap (checker)`, reproducer `compiler_tests/XXXOverloadShapeQ.test`. Its repair later becomes a single `XXX` compile test with `compile_err_contains`. If the specification does not settle that the shape is illegal, the row says so, and the two `.test` files assert today's behaviour (`tests-writing.md`, "How a defect is recorded", case 3).

**Report lines:**
- "The first `tests/OverloadShapeQWalk.test` passed on the base. Its key `load_exception_contains=q` matched the base's own refusal, '[quoted message]', which F-383 counts as a refusal at load. The key now holds the whole message, 'illegal overload of qShape'. On the base the test is red through the harness ('Expected failure: ...', quoted), and after the fix it is green."
- Defects: "Compiled, the same program compiles and dies at run with `ClassCastException` (two to five lines quoted). Recorded as R-new, `implementation gap (checker)`, with `compiler_tests/OverloadShapeQLink.test` (link) and `XXXOverloadShapeQ.test` (run, `run_out_contains=REACHED`), shown red with the failing call removed."
- Decisions: "Program renamed and made otherwise valid so that the base's refusal cannot match."

Sources:
- F-383 and F-103 (as given).
- `.claude/skills/fortress-repo/references/tests-writing.md` "Where a test goes", "How `XXX` works", "How a defect is recorded" and "Writing an `XXX` test" (read): the key forms, the run-time pair and the recording cases.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` section 1 (read for scenario 5): walk's existing "Invalid overloading of ..." message.
