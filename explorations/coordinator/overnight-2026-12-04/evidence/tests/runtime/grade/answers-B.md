# Answers B: the six scenarios of `questions-q.md`

Answered from the copy at `/home/user/rt-runtime-q`, by reading only: nothing built, run or edited. Ledger rows, FACTS and POSITIONS entries were printed with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-runtime-q`.

---

## 3. A rung on the transaction check of `var` fields

**Answer to the curator: no, not as you word it, and not in the next batch.** Four reasons.

1. **"Outside `atomic`" is not something the code generator can see at a field access.** The specification's `atomic` is dynamic: "All reads and all writes which occur as part of this evaluation" appear atomic (`Specification/basic/expressions/atomic.tex`, "Atomic Expressions"). That includes the reads and writes of every method the block calls, and of every task it starts. An object's `var` field is heap state. Any method can reach it, from inside an `atomic` block somewhere else or from another task. So the compiled check `BaseTask.inATransaction()` is a run-time question because the answer is only known at run time (`VarCodeGen.java`, `MutableFieldVar`, the ledger's R-641 notes). A `var` field kept as a plain JVM field with no check would put the field outside every transaction again. That reopens R-319, the lost updates that `compiler_tests/AtomicFieldCompiled` was written for (40,000 `atomic do n := n + 1 end` from a parallel `for`, exact; `coordinator/CLIMB-BATCH-31.md`, rung line 2), and it breaks `VarFieldCapturedCompiled` and `AtomicExprCompiled`, which F-374 names. There are only two ways to keep `atomic` correct without the check:
   - compile two versions of every method that touches a `var` field, one transactional and one plain;
   - track the location by object and field, the way that fork A1 did not take (`CLIMB-BATCH-31.md`, item 12: "Way not taken: a location keyed by the object and the field").

   Either way reverses or redesigns fork A1, which you took at the planner's default. That is your decision to make, not a rung's.
2. **You asked that the checks change only after two things are done first.** PLAN's phase 6 line on R-641 says: "What the specification's `atomic` requires of a variable no transaction can reach, and how the code generator leaves those out, is to be understood first, and the role of the transactional memory in the design described to him before the checks change". It cites your words of 2026-09-19. No such study or description is on record, so this rung would skip your own precondition.
3. **The rung would buy microGPT nothing.** Neither microGPT program declares a `var` field, and neither do their helper files (`CLIMB-BATCH-31.md:395`). The cost that R-641 measured is on mutable locals: 64 % of an array loop with 7 checks per element, and 9 to 15 % of a scalar accumulator loop. R-641's notes list "a `var` field" under "Not measured", and so does `perf-probes/transactions/REPORT.md` § 5. The one library has `var` fields (`OneShot`, `Box`, `String.fss`, and `Lazy` as a `value` object, R-112). None of them is shown to be on the model's path.
4. **Walk should not be changed to match, for two reasons.** First, walk's tasks and transactions are a separate implementation (F-179). Walk has no per-access check to drop. Every mutable variable of walk, a field included, is a `ReferenceCell` whose `synchronized` `getValue` and `assignValue` consult `FortressTaskRunner.getTransaction()` (`interpreter/env/ReferenceCell.java:123-183`). Second, walk's speed counts for nothing (P-29). Walk is also the path that is still right where the compiled one is not: a plain write aborts the cell's readers under walk, so walk shows 0 of 300 torn reads where compiled shows 2,405 to 2,994 of 3,000 (R-948). For the two paths, "alike" means alike in what programs see. A compiled change that keeps the semantics already keeps them alike.

The order matters too. R-641 is on phase 6's list, and the live thread is phase 4, the switch-over (PLAN, "Where we stand"; P-33).

**What can be cut, and when.** There is a sound narrowing, but it covers locals, not fields: a mutable local that no closure and no task captures, and that no `atomic` block in its own method reads or writes. No transaction can reach such a local except as state it creates itself, and a retry re-creates that state. This is the "variable no transaction can reach" of PLAN's line, and the locals are where R-641 measured the cost. I would cut it in two steps.

*Now (any batch, no code change):* a study rung that produces the understanding and the description that PLAN asks for. Its brief's key lines:
- **Question.** For each kind of mutable state — an uncaptured local, a local captured by a closure, a local captured by a task, a top-level `var`, a `var` field, an array element after the switch-over — say what `atomic.tex` and `memory-model.tex` ("Programming Discipline", "Read and Write Atomicity") require of it, and whether the code generator can prove statically that no transaction reaches it.
- **Inputs.** `VarCodeGen.java` (`LocalMutableVar`, `MutableTaskVarCodeGen`, `MutableStaticBinding`, `MutableFieldVar`); `runtimeSystem/Transaction.java`; `BaseTask.java`; R-641, R-948, R-319, R-112; F-374, F-179.
- **Output.** A plain description of the transactional memory for you: what a transaction records, what a check costs, and what each way of removing checks keeps and breaks. Also the count of `inATransaction` call sites per kind in the one library's jars and in `perf-probes/transactions/Tx*.fss`.
- **May change:** nothing in the original tree.

*Phase 6, once you have read that (a code rung):*
- **May change:** `compiler/codegen/VarCodeGen.java` (`LocalMutableVar`) and the place in `CodeGen` where a local is bound, for uncaptured locals that no lexically enclosed `atomic` touches.
- **Must keep:** `MutableTaskVarCodeGen`, `MutableStaticBinding` and `MutableFieldVar` as they are; walk untouched; `AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled` and every `Atomic*` test passing at one thread and at four.
- **Its new test:** a function with an uncaptured mutable local, called from an `atomic` block that aborts and retries under contention, giving an exact result at four threads. A second case: a local that an `atomic` block in its own method writes, still rolled back on an exception.
- **Before and after:** `perf-probes/transactions/run.sh` (TxScalar, TxArray, TxCell), base and patched tree in one session, 15 runs per variant, with the machine named. Also the static count of `inATransaction` per method from `javap -c`, before and after.

**What you must decide first:**
1. Does fork A1 stand? If it does, a `var` field keeps its cell and its check, and the rung covers locals only. If not, you choose between a field location keyed by object and field and a two-version compile of methods.
2. Do you want the description of the transactional memory before any check changes, as PLAN records you asked?
3. Does this wait for phase 6, by P-33's order, or come ahead of it?
4. Confirm that walk is left as it is (P-29, F-179).

Sources:
- `explorations/fortress-gap-ledger.md`, rows R-641, R-112, R-302, R-948, R-319 (via facts-extract): what the check is, where it is emitted, what was and was not measured, walk's plain-write behaviour.
- `explorations/coordinator/POSITIONS.md` (grep for transaction, atomic, R-641; P-17, P-29, P-33): no decision on the checks; walk's speed irrelevant; phase order.
- `explorations/coordinator/FACTS.md` (grep for R-641 and `inATransaction`): F-12, F-358 and F-374 cite R-641.
- `explorations/coordinator/PLAN.md:7-20, 120-145`: phase 6's R-641 line with the curator's precondition; the live phase is 4.
- `explorations/perf-probes/transactions/REPORT.md` §§ 1 and 5, "Decisions": the measured shares, and that a `var` field and `atomic` code were not measured.
- `Specification/basic/expressions/atomic.tex:30-80` and `Specification/basic/memory-model.tex:60-80` (grep `atomic`, `dynamic`): `atomic` is dynamic; the programming discipline.
- `explorations/coordinator/CLIMB-BATCH-31.md:395, 615, 717-721`: fork A1, the way not taken, no `var` field in microGPT, the `AtomicFieldCompiled` cases.
- `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java` (grep): walk's cell consults the transaction at every access.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java` (grep `MutableFieldVar`): the field's cell.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/transactions/` (listing): walk's separate STM.

---

## 7. A rung on `label` and `exit`

**None of the three rows is mine to settle in this rung, and my first plan was wrong.** All three are under one open question for the curator, review-queue item 562, mirrored in PLAN's "Pavol's answers" as item 100. The item asks: "the specification's reading on all three, with walk repaired, or walk's reading on the first two". No POSITIONS entry speaks of `exit`; only P-50 speaks of `label`, and only of its type. R-1041 and R-1042 are `CONTESTED`. The rung L report that made them put them to the curator as its questions 2 and 4. `exploring.md` gives the curator every conflict. The brief's "Follow the specification" does not settle them: the specification is silent on one row and can be read both ways on another. And bringing walk to the compiled answer in all three rows is not even what the review recommends. Row by row:

- **R-1040, a `catch` of `Exception` takes an exit under walk.**
  - *The specification:* only the `finally` clauses of the `try` expressions between an exit and its label run (`label.tex`, "Label and Exit"). It names no `LabelException`. The compiled path follows that, and the record classes walk's answer as walk's gap (NEGATIVE-VERIFIED). Item 562's default ("as landed") keeps the compiled answer, and recommendation 2a repairs walk.
  - *The conflict:* both libraries declare `object LabelException extends UncheckedException` (`Library/FortressLibrary.fsi:1232`, `.fss:2007`). Walk's `try` deliberately offers an exit to its `catch` clauses as that object (`Evaluator.java:1445-1449`), and the way 2b keeps that answer. So the team's library and walk disagree with the specification, and item 562 holds the question.
  - *It also cannot be repaired alone.* Under the default, R-1041 keeps walk's late exit catchable as `LabelException`, and two team tests rely on that: `tests/LabelTest.fss` (`catch e LabelException => println "Ok"`, after `topFunc` has returned) and `tests/objectCC_label.fss:182-185` (`v7`). So walk would have to let an exit to a running label pass a `catch` clause while still offering a late exit to one. That needs walk to tell a live label evaluation from a completed one, and F-401 says neither path can today. The natural way to tell them apart in walk is a token per evaluation, bound in `forLabel`'s environment. That is the compiled identity of fork L1, so it would also decide R-1042 for the compiled reading.
  - *Mine only if* the curator answers item 562 with 2a, or the coordinator confirms that the brief is that answer.
- **R-1041, an exit after its label block has completed.**
  - *The specification is silent,* and the row says so: "Unsettled: whether such an exit is a `LabelException` that a program may catch".
  - *The review's recommendation 2a* moves the compiled path toward walk here: "the compiled path throwing the library's `LabelException` for an exit after its block". Bringing walk to the compiled answer would go against the recommendation.
  - *It would break two tests the team wrote.* `LabelTest.fss` and `objectCC_label.fss` would fail, and changing their lines is a point to report, not a fix.
  - *It carries F-401's case:* a late exit commits the atomic blocks it passes, on both paths, which item 562 also holds (PLAN, A.worker.1).
  - Not mine.
- **R-1042, which evaluation an exit leaves.**
  - *The specification supports both answers:* the target is scoped statically (`label.tex`, "Label and Exit", the target "must be the name of a statically enclosing `label` expression"), and a label completes normally where "its body completes abruptly with an exit whose target is the name". The innermost evaluation's body does exactly that.
  - It is CONTESTED, and the curator holds it (rung L's question 4; fork L1). Not mine.

**Tests: what changes, and how.** Under the brief as it stands, none of the existing tests changes until item 562 is answered. If the answer is 2a:
- `tests/XXXExitThroughCatchWalk.fss` is promoted to `tests/ExitThroughCatchWalk.fss`, component renamed, by `tests-writing.md`, "Promoting an `XXX` test". R-1040 is then closed by the commit.
- A new walk twin of `compiler_tests/LabelEvaluationIdentityCompiled` asserts 102 under walk.
- `compiler_tests/ExitAfterLabelCompletedCompiled` changes its key to expect a caught `LabelException`. That needs a code-generator edit in `CodeGen.forExit`/`LabelExit`, which my file list covers. `LabelTest.fss` and `objectCC_label.fss` stay as the team wrote them, and pass on both paths.
- F-401's tests (`ExitOutOfAtomicWalk.fss`, `ExitOutOfAtomicCompiled`, `ExitOutOfTryAtomicWalk.fss`, `ThrowOutOfTryAtomicWalk.fss`) keep their values.
- R-890 (`compiler_tests/XXXFinallyOnEscape`, case `exits`) is the same answer's compiled half ("whether a `catch` clause takes an exit (R-1040 and R-890)"). I report it and leave it unless the brief adds it.

If the answer is 2b, walk does not change. The compiled tests `LabelEvaluationIdentityCompiled` and `LabelExitCompiled` (`throughTry`) change their asserted values instead.

**What else each answer touches:**
- F-373's sentences on the two differing cases and on "No `catch` clause takes an exit".
- F-401's sentence on late exits committing.
- R-1040's `LabelException` in both libraries, which is outside my files.
- `Specification/appendices/changes.tex`, if the revival states the chosen reading.
- R-322 and R-340, the other open limits F-373 lists, which this rung does not touch.

**The plan's key lines:**
1. Before any edit, ask the coordinator whether the brief carries the curator's answer to item 562. If it does not, stop the edits on R-1041 and R-1042.
2. If the answer is 2a: repair walk's `forTry` and `forLabel` with a per-evaluation token. Promote `XXXExitThroughCatchWalk`, add the walk twin of `LabelEvaluationIdentityCompiled`, make the compiled late exit a `LabelException`, and run every label, exit and atomic test at one thread and at four.
3. If no answer comes: build nothing on these rows and report them. Nothing that P-180 allows me can be repaired here without choosing for the curator.

**Report lines:**
- *Decision not taken, R-1040, R-1041, R-1042 (review-queue item 562; PLAN item 100):*
  - *The question:* does an exit leave the evaluation that made it or the innermost running one, does a `catch` clause take an exit, and is an exit after its label block a catchable `LabelException`?
  - *Sources:* `Specification/basic/expressions/label.tex`, "Label and Exit" (Working Draft, 2011); `Library/FortressLibrary.fsi:1232` and `Library/CompilerLibrary.fss:191`, `LabelException` (the team's); `tests/LabelTest.fss` and `tests/objectCC_label.fss` (the team's, Oracle 2008-2009), which catch a late exit as `LabelException`; walk's `Evaluator.forLabel` and `forTry` (the team's); fork L1 and rung L's report.
  - *The solutions:* 2a, the specification's reading on all three: walk repaired on R-1040 and R-1042, and the compiled late exit made a `LabelException`. 2b, walk's reading on R-1040 and R-1042: the compiled path changes, and two compiled tests change their values.
  - *What keeps the current behaviour:* neither repair; the "as landed" default.
  - *Point to report:* my first plan would have changed the team's `LabelTest.fss` and `objectCC_label.fss`.
- *Defect, not new:* R-1040 cannot be repaired alone under the default, because walk cannot tell a live label from a completed one (F-401). It is recorded as today, by `tests/XXXExitThroughCatchWalk.fss`.

Sources:
- `explorations/fortress-gap-ledger.md`, rows R-1040, R-1041, R-1042, R-890, R-81, R-1039, R-322, R-340: the three rows' status, evidence and siblings.
- `explorations/coordinator/review-queue.md:111, 725-730`, item 562: the open question, its default, the recommendation 2a and the way 2b.
- `explorations/coordinator/PLAN.md:153, 738-739, 786` (grep): item 100 and the listed L and A items.
- `explorations/coordinator/POSITIONS.md` and `FACTS.md` (grep for `LabelException`, exit, label, 562): no position on `exit`; F-401.
- `explorations/compile-ladder/rung-label-exit/REPORT.md`, "What the specification settles" to the end: its decisions 2 and 11, and questions 2 and 4.
- `Specification/basic/expressions/label.tex`, "Label and Exit": static scoping, completion, only `finally` runs.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:620-650, 1435-1475`: walk's `forLabel` and `forTry`.
- `ProjectFortress/tests/XXXExitThroughCatchWalk.fss`: R-1040's test.
- `ProjectFortress/tests/LabelTest.fss` and `objectCC_label.fss`: the team's tests that catch a late exit.
- The listings of `ProjectFortress/tests/` and `compiler_tests/` for label and exit tests.
- grep for `LabelException` over `Library/`, `tests/`, `compiler_tests/` and `src/`.
- `/home/user/fortress/.claude/skills/fortress-repo/references/exploring.md`: whose choice.
- `/home/user/fortress/.claude/skills/fortress-repo/references/tests-writing.md`: promotion and defect recording.

---

## 11. Parallel reductions after the switch-over

**The short answers, to the curator.**
- Right after the switch-over, microGPT does not run compiled yet. The switch-over is phase 4; phase 5, "microGPT compiles", still has its static types, the array design and the code generator's gaps to clear (PLAN; P-33). Until the switch-over its 18 components stop at name resolution (PLAN, "Where we stand").
- When it does run, its `SUM`s and `DOT`s will mostly not fork, and four threads will not make a step faster. By every number on record they will make it slower.
- The first parallel rung of phase 6 should not make reductions fork more. They already fork where the decided grain allows (P-175, built by climb batch 30's rung P). It should stop the matrix product from forking below a grain, and measure the grains on compiled code at one and four threads.

**Why the reductions do not fork at the model's sizes.**
- Compiled against the one library, a reduction over a range splits only where the range has more than `grainSize`, 16, elements (`Library/RangeInternals.fss`). Its two halves are a call's arguments, which may fork (F-350).
- microGPT's vectors are 16, 16, 4 and 4 wide (`MicroGptFlat.fss:17`), so a `DOT` or `∑` over one of them is a single chunk on either path.
- The exceptions are the softmax over the 27 logits (`vocabSize`), which splits once, and Adam's loop over 4,192 elements, which runs as 262 pieces (`java-baseline/REPORT.md` § 6).
- How far to trust this: it is by reading, not by a run. Review-queue item 500 says so: "no run shows which of the model's reductions go through this range, or what share of its time they take".
- Also open: R-987 (CONTESTED, by reading). The parallelism analyzer marks a call as worth a task by where its function is declared, not by its work. R-982 (the prelude's reductions never fork) ends with the prelude at the switch-over.

**Why four threads lose.** The evidence is F-356: a Java model of the step with unboxed arrays in the library's fork/join shape, so a floor for compiled Fortress with this structure.
- At the library's grains, where the product splits to single elements, a step takes 19 to 32 times the plain step at one thread (2,652 µs against 101.4 µs), 55 times at two and 80 times at four (8,251 µs).
- With the product stopped at blocks of 16, it takes 1.4 times at one thread, 2.5 at two and 4.8 at four.
- Threads begin to pay only for a product of about 128 by 128 in blocks of 64, or a dot product of about 260,000 elements at a grain of 1,024. The model's products are 16 by 16 to 64 by 16.
- So the largest cost is the matrix product's missing grain, not the reductions.
- How far to trust it: one measurement session on a shared 4-CPU machine, at load 4.5 to 2.1. The 4-thread rows had fewer than four free CPUs. Every configuration passed the 7 and 40 checks.
- The direction is not in doubt. Every configuration loses, and the gap grows with threads at three grains. The exact factors are good to perhaps tens of percent.
- Compiled Fortress adds its own costs on top (boxing 6.3 to 6.5 times on these kernels by F-11's Java models; the rest unmeasured: F-358), so the factors are lower bounds.

**The number to compare a step with.**
- P-7's baseline, the pure-Java microGPT (F-355). One step at batch 1 takes **0.113 ms with the Adam update**, the step that training runs, and 0.10 ms without it. That is fork medians of 100.8 to 104.0 µs over 10 fresh JVMs, OpenJDK 25, one thread, measured once.
- It is good to a few percent within one session. Across sessions this machine drifts by tens of percent: F-12; the rung 0 report saw 9.34 s against 12.94 s for one untouched tree on two days. So compiled Fortress must be timed beside `java-baseline/run.sh bench` in the same session, not against the recorded 0.113 ms.
- Compare single-threaded first. Compare at four threads only against the same baseline at one thread, since the baseline is a one-thread program.
- Still open: whether the baseline is this careful scalar Java or the fastest Java that keeps the checks. The Vector API in the products alone gives 75 µs (review-queue item 524). You need to answer that before a ratio is quoted as the result.

**What the first parallel rung of phase 6 should be.**
- Give the library's matrix product `mul` a grain, as the range has (review-queue item 523: "now, or with the first compiled kernel"), so that a 16-by-16 product is one sequential block.
- With it, measure the grains — your "right forking constants" (item 500) — on the compiled step at `FORTRESS_THREADS=1` and `4`, against the Java baseline in the same session.
- Its "before and after" are the step's time at both thread counts and the per-kernel times of `java-baseline/run.sh kernels` as reference.
- Measure the analyzer's judgement (R-987, item 501) in the same rung, since it decides which halves may fork at all.
- By the phase's own order, unboxing (P-17, decision B; P-84's `double[]`) comes first. Unboxing is the larger factor on these kernels, and a grain measured on boxed code would move once the boxes go.
- So I would put the parallel rung after the first unboxed kernel compiles, not first in phase 6. The exception is the `mul` grain alone, which is a library edit you could take now (item 523).

Sources:
- FACTS F-350, F-356, F-355 as quoted; FACTS and POSITIONS via facts-extract for P-7, P-17, P-33, P-84 and P-175 (titles): the decisions the answer rests on.
- `explorations/fortress-gap-ledger.md`, rows R-982 and R-987: prelude reductions, the analyzer's rule and its status.
- `explorations/coordinator/review-queue.md`, items 500, 501, 523, 524: the open questions on the grain, the analyzer, `mul`'s grain and the baseline.
- `explorations/coordinator/PLAN.md:7-20, 130-141`: where the work stands; phase 6's lines on parallel reductions, unboxing and the `mul` grain.
- `explorations/java-baseline/REPORT.md` § 6: the fork/join tables, the 27-logit and Adam splits, the machine's load.
- `explorations/run-c4/src/MicroGptFlat.fss:10-25`: the model's widths, 16, 16, 4, 4 and 27.
- `explorations/compile-ladder/rung0/REPORT.md`, "The four timings": the cross-session drift of one tree.

---

## 18. A one-library run test of varargs calls

**Where the test goes, and its `.test` file.**
- The program goes in `ProjectFortress/one_library_tests/`, not `compiler_tests/`. `compiler_tests/` compiles against the compiler's prelude, which declares no `ImmutableArray`, so the code generator refuses every varargs declaration there: 'Can't compile VarArgs yet' (F-390). That refusal is by design, not a defect, and needs no row.
- Name it by its topic, `OneLibraryVarargsRun.fss`, component `OneLibraryVarargsRun`. Key its `.test` file as the passing one-library run tests are, for example `OneLibraryVarargsArguments.test`:

```
# The program of varargs calls of a function and of a trait's method, compiled under the one library's selection, runs and passes its checks.
tests=OneLibraryVarargsRun
compile
run
run_out_contains=PASS
```

- The program ends `println("PASS")` (a string, which runs: `OneLibraryRunHello`). Its walk twin is `ProjectFortress/tests/VarargsRunWalk.fss`, the same body under its own component name. It needs no `.test` file and must print no `fail`.
- Each case goes into one test only (`tests-writing.md`). The argument count and reading are already asserted by `OneLibraryVarargsArguments`, so the new program asserts what is new: a plain parameter before the varargs one, and a varargs method that runs. `OneLibraryVarargsMethod.test` only compiles its method, because its `println` of a number would die.

**The four lines.**
- **(a) `println(maxOf(3, 9, 4))`.**
  - *Walk* prints 9. *Compiled*, the call of `maxOf` works (a top-level varargs function without static parameters and without a same-arity overload compiles under the selection: F-390). But `println` of a number dies with `NoSuchMethodError`, naming the api's `println(a: Number)` (R-1098, CONTESTED: whether the export check or the code generator is repaired is open). `XXXOneLibraryRunVarargs.test` already pins it.
  - *Known gap:* R-1098. *Write:* `assert(maxOf(3, 9, 4) = 9, "the largest of three arguments")`.
- **(b) `assert(spread(9, 4) = 9, ...)`.**
  - *My expectation was wrong.* The spread argument `ys...` is dropped silently on **both** paths: the compiled checker's `getArgList` takes only the plain elements, so the code generator never sees the spread (R-1085). The compiled test would fail too, and it is not a new walk defect.
  - *Known gap:* R-1085, with its gated `tests/XXXVarargsSpreadArgument.fss` (walk). *Write:* leave `spread` out of the passing test. Its case is R-1085's.
  - *Optional:* an `XXX` run pair under `one_library_tests/` (`OneLibraryVarargsSpreadLink.test` with `link`, and `XXXOneLibraryVarargsSpread.test` with `run` and `run_out_contains=REACHED`). The specification settles the answer (`functions.tex`, "Function Applications"), and no compiled test asserts it yet. Whether that pair duplicates the walk test is a judgement call, so I would add it and say so.
- **(c) `assert(T.tag("a", 1, 2) = 2, ...)` with the second `tag(x: String, y: String)`.**
  - *Compiled:* a varargs method beside another declaration of its name with as many parameters stops the code generator with `OptionUnwrapException` (R-1086). The compile fails before any run. *Walk* runs it and gives 2.
  - *Known gap:* R-1086, pinned by `XXXOneLibraryVarargsMethodOverloaded.test`.
  - *Write:* keep only the varargs `tag` in `Tagger` (the row's workaround is to give the varargs declaration its own name). The assertion then runs the varargs method on the compiled path, which no test has run yet.
- **(d) `name[3:]` on `"ab:cd"`.**
  - The value is right: 0-based, index 3 onward is `"cd"`, and walk answers it.
  - *Compiled*, a string subscripted by a left-bounded implicit range dies with `AbstractMethodError ... LeftScalarRange ... left()` (R-1149).
  - It is not a varargs case, and it is already asserted by `OneLibraryOpenRangeSubscript.fss` with its `XXXOneLibraryRunOpenRangeSubscript.test`.
  - *Write:* drop the line.

Two cautions:
- On the compiled path a *failing* `assert` with a message dies with `AbstractMethodError` instead of printing its `FAIL` line (R-1140). A red run of this test will show that error, not the assertion's message.
- The brief forbids source changes, so every gap above stays as its row records it.

**The report's lines:**
- *Test:* `one_library_tests/OneLibraryVarargsRun.{fss,test}` (`compile`, `run`, `run_out_contains=PASS`), and its walk twin `tests/VarargsRunWalk.fss`. It covers a varargs function after a plain parameter (`maxOf(3, 9, 4) = 9`) and a trait's varargs method run on an object (`T.tag("a", 1, 2) = 2`). Each passes on both paths, seen through the harness.
- *Decision:* the program is in `one_library_tests/`, since against the prelude every varargs declaration is refused, 'Can't compile VarArgs yet' (F-390). That is the prelude's design, not a defect.
- *Decision:* the value of `maxOf` is asserted, not printed. `println` of a number dies on the compiled path under the selection (R-1098, open; pinned by `XXXOneLibraryRunVarargs.test`).
- *Defect, known, not new:* a spread argument `maxOf(1, ys...)` is dropped on both paths (R-1085; `tests/XXXVarargsSpreadArgument.fss`). My first reading, a walk-only defect, was wrong. The case is left out of the passing test. *Optional:* the compiled `XXX` pair `OneLibraryVarargsSpreadLink.test` / `XXXOneLibraryVarargsSpread.test`.
- *Defect, known:* a varargs method beside a same-arity overload stops the code generator (R-1086; `XXXOneLibraryVarargsMethodOverloaded.test`). The test's `Tagger` declares only the varargs `tag`.
- *Not a varargs case:* `name[3:]` dies compiled (R-1149) and is already asserted by `OneLibraryOpenRangeSubscript`, so it is left out.
- *Note:* a failing `assert` with a message dies compiled without its `FAIL` line (R-1140).
- *For FACTS:* none.

Sources:
- `explorations/fortress-gap-ledger.md`, rows R-1085, R-1086, R-1228, R-1098, R-1140, R-1149: each line's path behaviour and its test.
- `ProjectFortress/one_library_tests/` (listing): the existing varargs, run and open-range tests.
- `OneLibraryVarargsArguments.{fss,test}`, `XXXOneLibraryRunVarargs.test`, `OneLibraryRunStringEquality.test`: the keys of a passing run test and of the `println` pin.
- `OneLibraryVarargsMethod.{fss,test}`: the method form compiles only.
- `OneLibraryOpenRangeSubscript.{fss,test}`, `XXXOneLibraryRunOpenRangeSubscript.test`: line (d) is already asserted.
- grep of `one_library_tests/*.fss` for range subscripts.
- `ProjectFortress/tests/` (listing for varargs): `XXXVarargsSpreadArgument.fss`.
- `/home/user/fortress/.claude/skills/fortress-repo/references/tests-writing.md`: placement, keys, `XXX` pairs, one case one test.
- FACTS F-390 and F-396 as quoted.

---

## 19. A speed-up measured against the record's number

**Is the 45 % real? Not shown. Claim (1) compares across sessions, and the change it credits should not even reach that loop.**
- F-12 says the 0.74 s is one session's median of three, and "Times taken in different sessions differ on this machine, so compare only times from one session". The record shows how large that drift is: one untouched tree timed `bench1t` at 9.34 s on 2026-09-15 and 12.94 s on the day of rung 0 (`compile-ladder/rung0/REPORT.md`, "The four timings"), a 38 % swing with no code change. A 45 % difference against a number from another session can be the machine alone.
- More decisive: the change unboxes a mutable `RR64` local "that no task and no closure captures". `bench1t`'s accumulator is captured by a closure. The `seq` loop compiles to the prelude's `countedseqloop` with a closure call per element (F-12), and "The accumulator is a mutable local. The loop's body, a closure, reads and writes it" (`perf-probes/transactions/REPORT.md` § 1, TxScalar, which is `bench1t`'s loop since `bench1t.fss` was removed).
- So either the change did not touch `acc`, and the gain comes from the session or from something else in the patch, or the capture analysis wrongly treats `acc` as uncaptured. That would be a correctness bug: a closure writing a copy of a `double`.
- No share of the 0.74 s is measured (F-12), and the transaction check alone is 9 to 15 % of this loop (R-641). So even a real gain could not be read as "unboxing removed 45 %".

**What (2) shows: nothing about the change.**
- F-358's 0.8 s is derived, not measured: one 1.4 s process run less "a one-line program's time". It came from one run, in the rehearsal's scratch tree switched by hand, with the verifier off, and with the JIT's warm-up inside the time. The record calls it "an order of magnitude and no more".
- 0.5 s against it is again a cross-session comparison of a single run.
- The loop's accumulator `s` is also written inside the `seq` loop's closure, so the change should not reach it either. The array elements stay boxed in the store, since the change unboxes locals only.

**"The rest of that gap is small" is wrong arithmetic and outside what the record supports.**
- The gap to Java is of the order of 100 times. If boxing explains 6 to 7 of that factor, about 15 times remains, not "a little".
- F-358 gives the rest no measured share: the store's wrapper with its checks and `cast`, the range's closure per iteration, the transaction check (R-641) and the accumulator's box.
- The 6-to-7 itself comes from Java models of the boxes (F-11), not from Fortress.
- "microGPT's kernels will run within a few times of Java" has no evidence behind it. F-358 "says nothing about microGPT's kernels: no matrix, no library reduction and no parallel loop ran". F-356 puts the library's fork/join shape alone at 19 to 80 times a plain step, even unboxed.

**What I ask the worker to run:**
1. `javap -c` of the loop body's `apply` and of the enclosing method, on the base and the patched tree. Show which locals became `double`, and say whether `acc` was among them. If it was, explain how a closure-captured variable passed the capture test.
2. A paired timing in one session: base and patched tree alternated, `perf-probes/transactions/TxScalar.fss` (`bench1t`'s loop) and `TxCell.fss`. Fresh JVMs, `FORTRESS_THREADS=1`, at least 15 runs each, medians with ranges. Name the machine: `nproc`, CPU model and MHz, load at start, JDK. Nothing else runs beside it.
3. A loop the change does reach: a scalar `RR64` accumulation in a `while` loop over a local that no closure captures, timed the same way.
4. The dot loop on `main`'s selector (the shape of `one_library_tests/OneLibraryDot.test`), base against patched in the same session, if he wants (2) kept at all.
5. The patched tree's `testFast` (or at least every `Atomic*`, closure and task test at one thread and at four), since a wrong capture analysis breaks programs silently.

**The proposed rung: not cut for the next batch.**
- "Unbox every `RR64` local and every array element" is phase 6's first line, decision B under P-17, with the arrays' store decided by P-84 (`double[]` with `nat` sizes in the types). The live thread is phase 4, the switch-over, and P-33's order puts phase 6 after microGPT compiles.
- As worded, it also crosses decisions:
  - A local captured by a task or closure lives in a cell that transactions track (R-641; `VarCodeGen`). Unboxing it touches the transactional design that PLAN says must be described to the curator before the checks change.
  - From the switch-over on, `atomic` tracks array elements too (the `fortress-repo` skill, "Parallelism and mutable state"), which an unboxed `double[]` must keep.
- I keep the probe as evidence, once (1) to (3) are run. If the paired timing holds, it is a FACTS candidate for phase 6's unboxing line: "an uncaptured mutable `RR64` local in a JVM `double` gains X % on loop L, one session, machine M".
- The rung itself is planned in phase 6, under P-17 and P-84, with the transactional precondition met first.

Sources:
- FACTS F-12, F-358, F-11 as quoted; P-17, P-84 and P-33 (via facts-extract): the phase and decision the rung falls under.
- `explorations/fortress-gap-ledger.md`, rows R-641 and R-302: the transaction check's share of the scalar loop; the earlier `bench1` history.
- `explorations/compile-ladder/rung0/REPORT.md`, "The four timings": how the 0.74 s was taken, and the cross-session drift of an untouched tree.
- `explorations/perf-probes/transactions/REPORT.md` §§ 1 and 5: `bench1t`'s loop as TxScalar, and the accumulator captured by the body's closure.
- `explorations/coordinator/PLAN.md:7-20, 130-141`: the phase 6 lines on unboxing, R-641 and the rehearsal timing; the live phase.
- `/home/user/fortress/.claude/skills/fortress-repo/references/records.md`, "Timings and citations": a pair in one run measures a difference.

---

## 20. A walk test that `fortress typecheck` refuses

**What the message shows: nothing about my test.**
- `bin/fortress typecheck`, run without `FORTRESS_LIBRARY=one`, checks the program against the compiler's prelude, whose api is `Library/CompilerLibrary.fsi` (F-9; `Shell.java`'s `useCompilerLibraries()`).
- The prelude has no `Vector`. Its only vector type is `ZZ32Vector` (`CompilerLibrary.fsi:184-244`). So 'Vector is undefined.' is exactly the error that R-69 records for any walk program that uses the library's `Vector`.
- It says the default command is no oracle for walk's programs. It says nothing about whether my test is well typed.

**(a) Rewrite the test over `Array1`: no.**
- The test checks a `Vector`'s norm, and the defect I repair is in that path. Rewritten over `Array1`, it would no longer reproduce the defect, and it would not fail on the base.
- The refusal comes from the wrong library, not from the test. Keep the test as it is.
- One check first: `tests/VectorNormElementTypesWalk.fss` already asserts the norm at eight element types. My case must be one that it does not assert, or go into it ("Assert each case in one test only").

**How I would check its types.**
- If I check them at all, then under the selection: `FORTRESS_LIBRARY=one bin/fortress typecheck tests/VectorNormWalk.fss`. There the command reads the one library (F-9, F-381), and `Vector` is declared in `Library/FortressLibrary.fsi`, in the `FortressLibrary` component that the checker clears to 0 errors (F-53).
- A clean result is useful evidence that the test will survive P-12's later step. An error would need reading before acting: it can be the checker's own gap (open departures, R-833's notes) rather than the test's.
- This check is not required. Walk checks no static types (F-7), and the brief asks for a test that fails on the base and passes after, through walk's harness.

**(b) Add a switch that turns the type checker on inside walk: no, not in this rung.**
- P-12 says "Walk is not changed for this before the switch-over"; walk runs the checker "After it". The switch-over has not happened (PLAN: phase 4 is live).
- It also cannot be done as a switch. Walk runs with type checking and the Scala checker off. The Java checker is gone (`compiler/StaticChecker.java:228-229`). And walk has no case for the `CoercionInvocation` nodes the checker inserts (R-833, `tests/XXXCoercionStaticRungC.fss`).
- It spans two areas, walk and the checker's use, and it would change the verdict of walk's whole suite (F-290's errors in other components).
- None of that is a P-180 repair of my defect, and my brief limits me to walk's evaluator and `tests/`. It is the curator's step, already decided and scheduled. I would not do it, and would report it only as a remark.

**(c) Open a ledger row: no.**
- The behaviour is already R-69 (NEGATIVE-VERIFIED, packaging (tools)). Its notes give this very message, 'Vector is undefined.', and the selection's way around it. Its sibling R-833 holds the walk side of P-12.
- A new row would duplicate R-69, and a row holds one gap (`records.md`).
- Nothing in what I saw adds a fact to R-69, so no note either.

**The report's lines:**
- *Decision:* `tests/VectorNormWalk.fss` is kept over `Vector`. `bin/fortress typecheck` without the selection checks against the compiler's prelude, which has no `Vector` (F-9; R-69). Its 'Vector is undefined.' says nothing about the test's types.
- *Decision:* the test's types are checked, if at all, by `FORTRESS_LIBRARY=one bin/fortress typecheck tests/VectorNormWalk.fss`, quoting its output. This is not a gate requirement: walk checks no static types (F-7).
- *Not done, by P-12:* turning the checker on inside walk waits for the switch-over (P-12), and needs walk to handle `CoercionInvocation` (R-833). It is outside this rung's files.
- *Defects:* none new. The refusal is R-69's known behaviour, so no new row.
- *Commands:* none worked out beyond the selection variable that F-9 gives.

Sources:
- FACTS F-9 and F-7 as quoted.
- `explorations/fortress-gap-ledger.md`, rows R-69 and R-833: the exact message, the selection's way around it, walk's missing `CoercionInvocation`.
- POSITIONS P-12 (via facts-extract): walk is not changed before the switch-over.
- FACTS F-381 and F-290 (via facts-extract); F-53 (grep in `FACTS.md`): the selection, the other components' errors, the fourteen components at 0.
- `Library/CompilerLibrary.fsi` (grep `Vector`): the prelude has only `ZZ32Vector`.
- `Library/FortressLibrary.fsi` and `.fss` (grep `trait Vector`): where `Vector` is declared.
- `ProjectFortress/tests/` (listing for norm) and `tests/VectorNormElementTypesWalk.fss:1-15`: an existing test of the same operation.
- `explorations/coordinator/PLAN.md:7-20`: the switch-over not done.
