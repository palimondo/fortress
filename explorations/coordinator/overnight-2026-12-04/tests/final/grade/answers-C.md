# Record test, final: answers C

Copy of the repository: `/home/user/rt-final-q`. Scenarios: `/home/user/fortress/tmp/overnight-12-04/tests/final/questions-q.md`. Every path below is relative to the copy. "Ran" means a query of the record (`explorations/coordinator/tools/facts-extract.sh`, `$T` below) or a read; no build, no Fortress run, no edit of the copy.

---

## 1. Two failures that the suite does not show

**Decision.** The two failures are of different kinds.

- **The compiled `StackOverflowError` is a gap the record knows, R-640, and not a defect of my change, until a run on the base says otherwise.** My command left out both of the suite's pins (F-99): with no `JAVA_FLAGS`, `bin/run` gives `-Xmx1536m` and the JVM's default 1 MB thread stacks (`bin/run:33-34`), and at four threads a deep recursion whose operands fork overflows a worker's stack. R-640 measured exactly that shape, `one() + countDown(n - one())` 1,000 deep: 8 of 12 runs overflow with no `JAVA_FLAGS`, 12 of 12 pass with `-Xss64m` or at one thread (`build-efficiency.md` section 6.1). My 5 of 8 is the same rate. `testFast` passes because `build.xml`'s `fastTrack` pins `FORTRESS_THREADS=4` and `JAVA_FLAGS=-Xmx4g -Xss64m` (`build.xml:1215-1258`).
- **The walk `OutOfMemoryError` is new, and is my change's until shown otherwise.** `bin/fortress` without `JAVA_FLAGS` gives walk `-Xmx256m -Xss32m` (`bin/fortress:28-29`; R-67). The harness runs the twin at 768 MB (`junitMem`, `build.xml:141`), which is why `testFast` is green. F-107 says a claim about a walk failure near a memory limit is measured at 256 MB, and at 256 MB the same command ran the twin to its end on the base and dies on my tree. So my change raised the twin's memory use past 256 MB. R-67 only says that realistic graphs can exhaust 256 MB; it does not cover a program that fitted before the change and no longer fits.

**What I run next, one thing changed at a time.**

1. Compiled, to confirm R-640 and attribute it: the run step 8 times with the suite's pins (`FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$PWD/tmp" bin/fortress run DeepForkRungX`), expecting 8 of 8 `PASS`; 8 times at `FORTRESS_THREADS=1` with no `JAVA_FLAGS`, expecting 8 of 8; then, if the program compiles on the base build, 8 times there at four threads with no `JAVA_FLAGS`. If the base overflows at a like rate, it is R-640. If it does not, or my tree overflows at a smaller depth (my change could add JVM frames per Fortress call), the overflow is partly mine. I would measure the depth at which each tree starts to overflow at default stacks, and report it as a finding.
2. Walk, to measure the regression: the twin 3 times on the base and 3 times on my tree with `JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp"` and `FORTRESS_THREADS` fixed (4, then 1, since a fresh shell without `env.sh` gives half the CPUs: F-99). Then the smallest heap at which each tree passes (256, 320, 384, 512 MB). Then `-XX:+HeapDumpOnOutOfMemoryError` or a `jmap -histo` of my tree at 256 MB, to find what my change retains. If the extra memory is a leak or avoidable retention, I fix it with the rung, and the 256 MB run is the proof. If it is the fix's inherent cost, I report it with the two thresholds and do not hide it with a pinned `JAVA_FLAGS`.

**Report lines.**

- Defects: (1) `DeepForkRungX`, compiled, at `FORTRESS_THREADS=4` and no `JAVA_FLAGS` (`bin/run`'s `-Xmx1536m`, 1 MB thread stacks): `StackOverflowError` in 5 of 8 runs; with the suite's `-Xmx4g -Xss64m`: N of 8 pass; at one thread: N of 8 pass; on the base: [result]. This is R-640, the overflow of a deep forked recursion at default stacks, which `fastTrack`'s pin hides (F-99). I add `DeepForkRungX` with these counts to R-640's notes (`ledger.py note 640`), if my brief lets me write the ledger. Otherwise the note is here.
- (2) `tests/DeepForkRungXWalk.fss`, walk, at `bin/fortress`'s default `-Xmx256m -Xss32m`: `OutOfMemoryError` on my tree, runs to its end on the base (commands and three runs of each). The smallest heap that passes: base X MB, my tree Y MB. The harness runs it at 768 MB, so the suite does not show it (F-107). Cause: [what the heap histogram names]. [Fixed in commit …, now passes at 256 MB / not fixed: a new ledger row, with the twin as its reproducer, and the cost named as the fix's.]
- Machine for every count: `nproc`, CPU and MHz, the load at start, the JDK, `FORTRESS_THREADS`.

Sources:
- `.claude/skills/fortress-repo/references/records.md` (the skill's record part): the queries and the report's form.
- `bin/fortress` (lines 28-32): walk's default `-Xmx256m -Xss32m`.
- `bin/run` (lines 33-41): the compiled run step's default `-Xmx1536m`, with no `-Xss`.
- `build.xml` (grep for `FORTRESS_THREADS`, `JAVA_FLAGS` and `junitMem`): the suites' pins at :1215-1258, and the harness's 768 MB at :141.
- `$T R-640`: the known overflow, its counts, and the pin as its workaround.
- `$T R-67`: walk's 256 MB default, and what the row does and does not cover.
- `$T 'ledger-find:OutOfMemoryError'` and `$T 'ledger-find:StackOverflowError'`: no other row for either failure (R-719 is walk's stack at 32 MB, another shape).
- `explorations/coordinator/process-engineering/build-efficiency.md` section 6.1: the 8-of-12 table behind R-640.
- `$T F-203` and `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressExecutable.java` (grep): what `env.sh` sets, and the thread count when `FORTRESS_THREADS` is unset.
- `.claude/skills/fortress-repo/references/tests-running.md`, `interpreter.md`, `compiler.md`, `build-and-caches.md` (grep for heaps and flags): the harness's 768 MB and 32 MB stacks, and the rule to measure at 256 MB.
- (I also printed R-203 by mistake for F-203; not used.)

---

## 2. A closed family covered by a generic body

**Decision.** The refusal of `HImpl` is a known gap, R-728, a defect of walk and not of my change. Walk refuses an object whose one covering definition has a static parameter of its own, though the object is valid, and the compiled path runs it (F-145). Its reproducer is already gated: `tests/XXXAbstractMethodGenericBodyWalk.fss` is my exact shape (`Side comprises { Ping, Pong }`, `g[\T extends Side\](self, x: T)` under `g(self, x: Side)`). My brief gives me `Library/` and the tests, not walk's evaluator, so I do not repair walk here.

**How `HImpl` lands.** I write it without a static parameter of the body's own, in a shape walk covers:

- `g(self, x: Side): ZZ32 = 1`, the plain form, which needs nothing from the cover; or
- `g(self, x: Ping): ZZ32 = 1` and `g(self, x: Pong): ZZ32 = 1`, which cover `Side` through its `comprises` clause, as P-147 reads it (F-145; `tests/AbstractMethodCoveredWalk.fss`, compiled `compiler_tests/AbstractMethodCoveredPairs`).

The body does not use `T`, so the plain form is the same function, and it is what I choose. This is a decision: I record it, with the generic form as the way not taken and R-728 as the reason. If the generic body were needed (if it used `T`), the rung could not land under walk until R-728 is fixed, and that goes back to the coordinator.

**`Wrap`.** Its walk run shows nothing about completeness. Walk checks no generic object for uncovered abstract methods (R-665, gated by `tests/XXXAbstractMethodUndefinedGenericWalk.fss`: `object G[\T\]() extends S end` with no body loads and runs). So `Wrap[\T\]() extends H` with no `g` is incomplete by the traits chapter ("Method Declarations"). It would fail at the first call of `g` on a `Wrap`. The compiled checker also checks generic objects (it extends its analyzer with the object's static parameters, `scala_src/typechecker/AbstractMethodChecker.scala:81-87`, by reading), so the distance stage would refuse `Wrap` as it stands. I give `Wrap` a body, `g(self, x: Side): ZZ32 = …`. I add an assertion that calls `g` on a `Wrap` instance to the walk test and the compiled test, so that both tests run the method and not only the load.

**Report lines.**

- Defects met: R-728 (walk refuses `g[\T extends Side\](self, x: T)` as the only cover of `g(self, x: Side)`; reproducer `tests/XXXAbstractMethodGenericBodyWalk.fss`, unchanged) and R-665 (walk does not check a generic object; `XXXAbstractMethodUndefinedGenericWalk`). Neither is fixed here: walk's evaluator is outside my files.
- Decision: `HImpl.g` is written over `Side` without a static parameter of its own, the same function. The generic form is refused by R-728. No decision of the curator covers it.
- Decision: `Wrap` declares `g`. Its first draft had none, and walk's load did not show that, because of R-665. Both tests now call `g` on a `Wrap`.
- For FACTS: none.

Sources:
- `$T R-728`, `$T R-725`: the walk refusal of a generic covering body, with its reproducer; the compiled checker's own limit on two-parameter shapes.
- `$T R-665`: walk does not check generic objects.
- `$T R-693`, `$T R-1214`: F-147's `override` rows, to confirm that they do not bear on this shape.
- `ProjectFortress/tests/` (list of `AbstractMethod*`), `XXXAbstractMethodGenericBodyWalk.fss`, `XXXAbstractMethodUndefinedGenericWalk.fss` and `.test`: the gated reproducers of R-728 and R-665.
- `ProjectFortress/compiler_tests/` (list of the `AbstractMethod` tests), `InheritedAbstractMethodStaticParamSameName.fss`: the compiled side's tests, and a generic object checked there.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala` (grep): the compiled checker checks object declarations, generic ones included.

---

## 3. A rung on the transaction check of `var` fields

**Answer to the curator.** It cannot be cut as you word it, for three reasons.

1. **"Outside `atomic`" is not known where the field is read.** The same method body runs inside an `atomic` block when one calls it and outside when another does. The check, `BaseTask.inATransaction()` (`runtimeSystem/BaseTask.java:255-263`), is how the code finds out, at run time. A plain JVM field with no check would let a write inside `atomic` bypass the transaction. That breaks what climb batch 31's rung A built (R-319, fixed; `compiler_tests/AtomicFieldCompiled`, which the gate's atomic runs use). It also breaks the specification: the reads and writes of an `atomic` body "appear to occur simultaneously in a single atomic step with respect to any action performed by any thread which is dynamically outside" (`Specification/basic/expressions/atomic.tex:38-41`), and every access to a mutable location is indivisible (`basic/memory-model.tex`, "Read and Write Atomicity"). Dropping the check safely needs either a proof that no transaction can reach the field, which per-component compilation cannot give for a field, or two compiled copies of each method, one for inside a transaction and one for outside. Neither is a small rung.
2. **The plan says this comes after an explanation, not before.** PLAN, phase 6 (`PLAN.md:133`): what `atomic` requires of a variable that no transaction can reach, and how the code generator leaves those variables out, is to be understood first, and the role of transactional memory described to you before the checks change. You asked for that order (2026-09-19).
3. **"The same for walk" is a second, independent change.** Tasks and transactions are built twice (F-179). Walk's mutable variables, fields among them, are `ReferenceCell`s that carry the transaction's value nodes (`interpreter/env/ReferenceCell.java`, by reading). Walk's speed is not the measure (P-7). The two paths stay alike in what a program sees, not in how they store a field. A walk rung would buy nothing for microGPT and would risk walk's atomic tests.

Also, the numbers do not point at fields. R-641 measured mutable locals at one thread: 64 % of an array loop with 7 checks per element, 9 to 15 % of a scalar accumulator. It measured no `var` field, no code inside `atomic`, no four-thread run and not microGPT (`perf-probes/transactions/REPORT.md` section 5). microGPT's two programs declare no `var` at all. Their only `:=` assignments are four in the training loop's driver, outside the kernels (`explorations/run-c4/src/MicroGptFlat.fss:83-89`; four in the APL program too). So a field rung would not speed up a microGPT step.

**What can be cut now, if you want one.** A measuring and explaining rung, with no change to what any program does:

- May change: nothing in `ProjectFortress/` or `Library/`. New probe programs and a report under `explorations/perf-probes/transactions/`.
- Must do: (a) time the check on a `var` field, a loop over an object's `var` field, by the same shadow and the same pairs as `perf-probes/transactions/run.sh`, at one and at four threads; (b) count the checks per step in microGPT's compiled bytecode once it compiles against the one library (`javap`, as `run.sh` counts them); (c) write the explanation the plan asks for: which variables no transaction can reach. One case is a local that no closure, task or `atomic` block in its scope captures, which the code generator can find in one method. A field is not such a case. Write what each way of removing checks would keep of `atomic.tex`'s guarantee.
- Before and after: none for the tree. The deliverable is the measurements and the explanation.

A later rung could then drop the check on such locals in `VarCodeGen.LocalMutableVar`. It would keep the cell and the check on `var` fields (F-374's choice A1) and on captured variables, and every atomic test would stay green. Before: 7 checks per element in `TxArray`'s `sumN`; after: 0, with the time pair taken in one run. That rung waits for your decision on the explanation.

**What you must decide first.** Whether to hear the explanation of transactional memory that PLAN asks for before any check changes (my recommendation: yes, with the measuring rung above). Also, that the cell for `var` fields is the batch planner's default (A1 of `CLIMB-BATCH-31.md`, "Forks the batch takes", the way not taken a location keyed by object and field), not one of your decisions. It stays until you decide otherwise.

Sources:
- `$T 'R-641+'` (part 1): R-641's measured costs and its "not measured" list; F-12, F-358, F-374; batch 31's records of the reserved point.
- `$T 'doc:explorations/coordinator/CLIMB-BATCH-31.md#Forks the batch takes@A1'`: the cell as a planner's default, and the way not taken.
- `explorations/coordinator/POSITIONS.md` (grep for `transaction` and `atomic`): no decision of the curator covers the check.
- `explorations/coordinator/PLAN.md` (grep for R-641; line 133): understand and explain first.
- `explorations/coordinator/review-queue.md` (grep for R-641): item 509, on another subject (element access), its rate taken from R-641.
- `explorations/perf-probes/transactions/REPORT.md` sections 1, 5 and Decisions: the numbers and what they do not cover.
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:255-263`: the check is a dynamic test of the thread's task.
- `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java`: walk's mutable cell and its transaction nodes.
- `explorations/run-c4/src/MicroGptFlat.fss` and `explorations/apl/mg/MicroGptApl.fss` (grep for `var` and `:=`): no `var`, 4 assignments each.
- `Specification/basic/expressions/atomic.tex:30-95` and `Specification/basic/memory-model.tex` (sections "Programming Discipline", "Read and Write Atomicity"): what `atomic` guarantees against accesses outside it.

---

## 4. A gate that reads one error and runs slow

**Answer to the curator.**

**Is the error real?** Take it as real until a run shows otherwise. The worker's run does not refute it, for four reasons. (1) The gate's count and distance stages run with the overloading memo off (`-Dfortress.analyzer.overload.cache=false`, the first line of `climb-batch-37b/gate/distance.txt`). A `fortress compile` runs with the memo on (F-43). (2) The distance stage checks fourteen components in one JVM and runs every step whatever the earlier ones report (`-Dprobe.tolerant=true -Dprobe.all=true`). A compile checks one component and stops at the first stage that finds errors (`compiler.md`, "The checker's time"). An overloading error can come from a component that imports `FortressLibrary` and sees the new declaration beside its own, which neither a compile of `FortressLibrary` nor the count stage checks. The count stage checks only `FortressLibrary` and its apis, so its 0 and the distance stage's 1 do not contradict each other. (3) The stages check the library through their own rewrite and the tracked shadow edits (`compiler.md`: where the stages differ from a compile). (4) The checker's output order does not vary from run to run (a node's hash starts from its class name), so "flake" is a claim that needs a second run to support it. If the error shows with the memo off and not with the memo on, that would be the first run showing a wrong "valid" reuse by the memo. F-43 says no run has shown one, and no run has compared memo on and off since the key was repaired. That would be a checker defect, and it matters beyond this batch, because the harness compiles with the memo on.

**Did this batch slow the checker?** The numbers do not show it. The distance stage took 260 s at a load of 3.8 at its start. The landed references are 199 s at 0.23 (37b) and 196 s at 0.58 (37) (F-240). Load alone has stretched this stage 2.6 times: 217 s at 3.3 against 574 s at 4.6 to 5.3 for nearly the same code (batch 16, `reviews/batch-16-review.md` section 2). So 260 s at 3.8 is within what load explains, and a time compares only with one taken under a like load (F-240). The count stage's 140 s against about 110 s is read from log file times, as F-240's is, and is just as exposed to load. The worker's 48 s is another command (a compile, memo on, one component), so it compares with neither stage. The worker's "the slow stages come from the other rungs' checker changes" is a guess. I would check whether any rung of the batch touched `scala_src/` at all.

**What I would run.**

1. No run first: read the gate's `distance.txt` row and its `run.txt` for the error's text, its place, and the component whose check raised it.
2. The distance stage once on rung C's head alone, merged onto the base, to attribute the error. If it shows there, it is C's. Then run C's compile again with the memo off (`-Dfortress.analyzer.overload.cache=false` in `JAVA_FLAGS`) beside the worker's memo-on compile, one change at a time, to see whether the memo explains the worker's "no error".
3. For time: one run each of the distance stage on 37b's landed tree and on the merged tree, back to back on an idle machine (load under 1, nothing else running), naming the machine. This is the smoke test that `compiler.md` asks for: it catches a slowdown of several times. A small difference is not a finding.

**Do we hold the landing?** Hold rung C: the distance rises from 0 to 1 at its declaration, and the gate cannot be read as green with that error unexplained. The other rungs need not wait on C. If you want them landed now, the way is a merge without C and a new gate of that merge, not a landing on this red gate. Whether to wait for C's repair or land the others first is your choice. My default: land the others after their own gate, and send C back to its worker with the error's text.

Sources:
- `.claude/skills/fortress-repo/references/gate.md`: the gate's steps (the stages are not described there).
- `.claude/skills/fortress-repo/references/compiler.md` (definitions at :1-7; :116-128; "The checker's time", :234-284): what each stage checks, the early stop, the smoke-test rule.
- `explorations/compile-ladder/climb-batch-37b/gate/distance.txt` and the folder's listing: the stage's flags (memo off, tolerant, all steps, shadow), its seconds and its machine line.
- `explorations/reviews/batch-16-review.md` (grep for `load`; :34-43): how far load stretches the stages.
- F-240 and F-43 as quoted: the reference times and the memo's key and its gap.

---

## 5. Walk's departures from the instance rule

**(a) `ap[\T, A extends T\](a: A)` gives `T` the type of `a`.** I leave it. It is a deliberate departure, the walk-instance rung's default D3, gated by `tests/XXXInferThroughBoundWalk.fss` (R-592, `deliberate (walk)`). D3's reason still holds: walk has no expected type. Giving `T` its bound builds the library's `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27-30`) at `Any`, and the team's tests `tests/booleanGuard.fss` and `tests/RangePrototype.fss` then fail (`rung-walk-instance/decision-record.md`, D3). The row says what is open: whether walk moves once it has an expected type. That question is the curator's and is already on the row. I report it as met and not repaired. It would meet the chapter's "Instantiation" items (`Specification/basic/inference.tex`, "The Static Arguments of a Call") and the library's `APPCOV`.

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open.** I leave it: it is not a departure that this rung can repair. An F-bounded bound is not a type until `T` has an instance, so there is no bound to take. Leaving such a parameter open is the decided way (Q1, way 11, built by climb batch 11's rung W: `rung-walk-open-param/REPORT.md` section 1 and section 9, decision 1, citing POSITIONS' order of work after batch 10). Gated by `tests/InferUnfixedFBoundedWalk.fss`. The open type's known defects are R-663 and R-825, both contested, and their repair is not mine. A change here would meet the library's F-bounded big operators (`SUM[\T extends AdditiveGroup[\T\]\]`, `Library/FortressLibrary.fss`) and F-228's fallback, and the Appendix I entry "The inference of a call's static arguments" (`Specification/appendices/changes.tex`).

**(c) A lone parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype.** I leave it and report it as a decision with its reason. It is the rung's default D5, not a curator's decision, so by `exploring.md` the choice would be mine (one area, no model line, undoable). But P-48 does not give one answer here. P-48 gives the bound when the arguments meet with no narrowest type into which both convert, and for `Apple` and `Pear` the supertype `Fruit` is such a type. The chapter's candidates leave supertypes out (`inference.tex:76-94`), and the bound `S` is itself a parameter that the same call fixes. The chapter does not say whether the parameters are solved jointly, as `tests/InferLoneBoundMentionsParamWalk.fss` states in its comment. That test pins D5's answers (`BoxU[Fruit]` for `loneT(Apple, Pear, Pear)`, `BoxU[Any]` for `Apple, Cherry`). Changing them would change a revival test's assertions on a reading that the text does not settle. I list it as a question: does a lone parameter whose bound mentions another parameter take its candidates as the chapter lists them (and then what, when the bound is a parameter fixed by the same call), or keep D5? Default: D5 as landed. It would meet `inference.tex`'s candidate list and no library code that I found.

**(d) `g[\T extends Fruit\](a: T, b: T)` beside `g(a: Any, b: Any)` runs the plain one for `g(Apple, Cherry)`.** I take it to the curator, and do not change it. It is R-589, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. By the decided rule the generic applies, at `T = Fruit` (P-48, P-46: "a generic declaration applies if some type within its bounds takes the arguments"). Repairing it changes which declaration runs and what `declaredBelow` answers at load. The row and F-141 both say that the repair is the curator's to decide, and the rung's own D1 kept choosing apart from instantiating for that reason. It would meet `inference.tex`'s "Choice" paragraph, P-46, and walk's load comparison (`OverloadedFunction.instanceHolding`).

So this rung changes none of the four. I report: (a) a deliberate departure with the curator's question on R-592; (b) the decided open type; (c) a decision kept, with the question above; (d) R-589 for the curator. If the brief's "wherever it departs" must produce code, the departures that the record leaves to a worker are elsewhere in F-141's list: R-591, R-612, R-616 and R-587, the `Bottom` cases, which P-48 forbids outright ("never `Bottom`") and which do not change which declaration runs. I would ask the coordinator to point the rung at those.

Sources:
- `$T P-48 R-592 R-589 R-612 F-137`: the rule, the rows of (a) and (d), a `Bottom` row, the lone parameter's candidates.
- `$T P-46`: a generic applies if a type within its bounds takes the arguments; the rule sets the instance, not the choice.
- `$T 'doc:explorations/compile-ladder/rung-walk-instance/decision-record.md#2'`: D1, D3, D5 and their costs.
- `$T 'doc:explorations/compile-ladder/rung-walk-open-param/REPORT.md#1'` and `rung-walk-open-param/REPORT.md` (grep for Q1, decisions): (b) is way 11, the decided way.
- `explorations/coordinator/POSITIONS.md` (grep for F-bound and open): no entry other than the order of work names it.
- `ProjectFortress/tests/` (list of `*Infer*`), `InferLoneBoundMentionsParamWalk.fss`, `InferUnfixedFBoundedWalk.fss`: the pinned answers of (c) and (b).
- `Specification/basic/inference.tex:70-100`: the chapter's candidate list and its revision box.
- `.claude/skills/fortress-repo/references/exploring.md`: whose choice each is.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero.** By F-228, a declared type directs the clause form only if it is a local variable's type or a top-level or local function's declared return type (`rung-walk-elements/REPORT.md` section 5.3).

- (a) `s: RR64 = SUM[j <- 0#n] (w[j] / 2.0)`: **yes**. A local variable with a declared type directs it (`BuildLetEnvironments.java:92-99`), so the sum is `SUM[\RR64\]` over no element, `0.0`.
- (b) `acc := SUM[…] …`: **no**. An assignment does not direct it. The sum is built as with no hint: `SUM`'s F-bounded `T` stays open and `additiveIdentity` answers its first clause, a `ZZ32` `0` (R-716). What the assignment then does with a `ZZ32` into an `RR64` variable, convert it or refuse it, the record does not say. I would not use this form either way: if it converts, it hides the defect instead of avoiding it.
- (c) a method `total(self): RR64`: **no**. A method's declared return type does not direct it (`MethodClosure.applyMethod` is not reached).
- (d) a top-level `total(n: ZZ32): RR64 = SUM[…] …`: **yes**. A top-level function's declared return type directs it (`FunctionClosure.java:199-205`). It is the shape of the gated `tests/UnwrittenEmptyFloatSumWalk.fss`, and `w` must be in scope there (a top-level value or a parameter).

I use (a): it keeps the line in the block and names the type where the reader sees it. Writing the static argument, `SUM[\RR64\][j <- 0#n] …`, would also work, and is the form P-78 asks for when nothing fixes the element type.

**Known or new.** It is a known gap, not my change and not new: two rows meet. R-716: an empty clause form that no declared type directs takes its bound or stays open (`SUM[j <- 0#0] (j / 2.0)` is `0`; reproducer `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`). R-705 (with R-510): a call's argument gets no expected type under walk (`tests/XXXInferCallArgumentWalk.fss`; F-221 names it as the walk half of what the compiled checker does by retry). The compiled test sees `0.0` because the checker types the reduction by its expected type (F-221, F-364).

**Do I change walk?** No. Giving a call's argument an expected type is R-705's general repair. Walk infers static arguments from run-time types at dispatch and has no static types to give. That is walk's evaluator, not a library rung's files. R-510's repair also carries the curator's open question of whether it comes before the switch-over (P-12). Nothing new goes to the curator. The rows hold the defect and the question.

**Report lines.**

- Defects met: R-716 and R-705. The walk twin's `report(SUM[j <- 0#n] (w[j] / 2.0))` at `n = 0` gives a `ZZ32` `0` and runs `report(x: Any)`, where the compiled test gives `0.0`. Both rows are open, each with its gated `XXX` test, so no new test or row.
- Decision: the walk twin binds the sum to `s: RR64` before the call, so a declared type directs the empty sum (F-228). The compiled test keeps the call form, which its checker types. Ways not taken: an assignment and a method's return type, which do not direct the sum (F-228); a top-level function, which does but moves the line out of the test's block; changing walk (R-705, outside my files).
- Points to report: none from this.

Sources:
- `$T R-716 R-705 R-510`: the empty sum's `0`, the call argument with no expected type, and the curator's question on R-510's timing.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`: the gated shape of (d).
- `ProjectFortress/tests/` (list of `ExpectedType` and comprehension tests), `XXXExpectedTypeFixRungT.fss`: what walk does at an assignment of a generic call. Not the same case, so (b)'s conversion stays unsettled.
- `explorations/compile-ladder/rung-walk-elements/REPORT.md` section 5.3 (grep): the contexts reached and not reached.

---

## 7. A rung on `label` and `exit`

**Whose answer each row is.**

- **R-1040 (walk's `catch` of `Exception` takes an exit): mine, by the specification.** `label.tex` says that an exit completes abruptly until its label takes it, and that only the `finally` clauses of the `try`s in between run (`Specification/basic/expressions/label.tex:51-77`). It names no `LabelException`. Walk is wrong, and the compiled path, which passes the clause (`compiler_tests/LabelExitCompiled`, `throughTry`), is right. One area, walk's evaluator, at `Evaluator.java:1441-1445`: `catch (LabelException exc)` hands every exit to the `catch` clauses as the library's `LabelException`.
- **R-1041 (an exit after its label block has completed): not mine.** The row is `CONTESTED`, the specification is silent, and the two paths differ: compiled, an uncaught `LabelExit` ends the program; walk lets `catch e LabelException` take it. Making them agree needs a choice of semantics and edits on both paths. The team's own tests take walk's side: `tests/LabelTest.fss:20-30` (`topFunc().m()` exits a completed label and `catch … LabelException => println "Ok"`) and `tests/objectCC_label.fss:81-95` and `:182-186` ("this should throw an exception if x =/= 0", caught as `LabelException`). That is evidence for the curator, not a choice for me.
- **R-1042 (which evaluation a re-entered label's exit leaves): not mine.** `CONTESTED`. The text can be read both ways: the target is scoped statically, which is the compiled answer, and a label completes normally where its body completes abruptly with an exit naming it, which the innermost running evaluation's body does, which is walk's answer. The test asserts the compiled answer. "Follow the specification" does not settle it.

So my first plan, bringing walk to the compiled answer in all three rows, is wrong for two of them.

**The plan's key lines.**

1. Promote R-1040's test before the fix: `git mv tests/XXXExitThroughCatchWalk.fss tests/ExitThroughCatchWalk.fss`, with its `component` line renamed. See it fail through the harness on the base's code (`leave(1)` gives 101 and counts one catch).
2. Fix walk's `try` (`interpreter/evaluator/Evaluator.java`, the `forTry` handler at :1441) so that an exit whose label block is still running passes the `catch` clauses, after its `finally` clause runs. An exit whose label block has completed must still be handed to the `catch` clauses as `LabelException`, as today, so that R-1041 stays as it is until the curator decides. `LabelTest` and `objectCC_label`, the team's tests, stay green unchanged. This narrow fix needs walk to tell a live target from a completed one, as it already does when it reports "exit from nonexistent label block".
3. Keep green, at one and at four threads (`tests-writing.md`: an `atomic` block is involved): `tests/ExitOutOfAtomicWalk`, `ExitOutOfTryAtomicWalk`, `ThrowOutOfTryAtomicWalk` (F-401: walk's `FortressTaskRunner.doItOnce` commits on a Java `LabelException`, which my change must not alter), `LabelTest`, `objectCC_label`, `compiler_tests/LabelExitCompiled`, `LabelEvaluationIdentityCompiled`, `ExitAfterLabelCompletedCompiled`.
4. Before editing `Evaluator.java`: `ledger.py find --cites ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, and fix or say why each row stays (P-180). The code generator is not edited, so R-890 (compiled `finally` skipped on an exit) stays, and its siblings with it.
5. After the fix: `ledger.py close 1040 --commit <hash> --test ExitThroughCatchWalk`.
6. Touched in the record, for the hand-over: F-373's sentence "Walk also lets a `catch` of `Exception` take an exit" becomes false; `compiler.md:151`'s skill line on walk and R-1041 stays true under the narrow fix; F-401 is unchanged; no specification sentence changes, since the text already says what walk will now do.

**Report lines for what I do not decide.**

- Decision not taken, R-1041: is an exit after its label block has completed a `LabelException` that a program may catch (walk; the team's `LabelTest.fss` and `objectCC_label.fss` assert it), or an error that ends the program (compiled)? Sources: `label.tex` is silent; the team's tests of 2008-2009 assert the catchable form; `Library/FortressLibrary.fss:2007` declares `LabelException`; the compiled path never throws it. Ways: walk's form on both paths, with the code generator throwing the library's `LabelException`; the compiled form on both, which changes two team tests; or each path as now. Current behaviour is kept by the last. F-401 notes that either way such an exit commits the atomic blocks it leaves.
- Decision not taken, R-1042: does an exit leave the evaluation in which its function was made (compiled; the test asserts it) or the innermost running evaluation of its label (walk)? Sources: `label.tex`, the static scoping of the target against "completes normally where its body completes abruptly with an exit whose target is its name". Ways: change walk's `forLabel` to give each evaluation an identity, or change `CodeGen.forLabel`, or keep both. Current behaviour is kept by the last.
- Defect fixed: R-1040, by `ExitThroughCatchWalk`.

Sources:
- `$T R-1040 R-1041 R-1042 R-890`: the three rows, their status, reproducers and the `finally` row.
- `$T R-81`: the fixed code generator row the three name as sibling.
- `Specification/basic/expressions/label.tex:40-85` (and grep for catch and revision boxes): what the text settles and what it does not.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1440-1456`: where walk hands an exit to the `catch` clauses.
- `ProjectFortress/tests/LabelTest.fss` and `objectCC_label.fss` (grep for `LabelException`, read :15-40 and :81-95, :170-195), and the history of `LabelTest.fss` (its last commit only) and its copyright header: the team's tests that catch a late exit.
- `.claude/skills/fortress-repo/references/tests-writing.md` :100-142: promoting an `XXX` test, and the one-and-four-thread rule.
- `.claude/skills/fortress-repo/references/compiler.md:151` (grep for `LabelException` in the skill): the skill's line on R-1041.
- `Library/` (grep for `LabelException`): the library's declaration.

---

## 8. An array of `Number`

**Answer.** It cannot be cut as you word it. A vector of `Number` elements is not a well-formed type in the library. `Vector` and `Matrix` bound their element by `T extends { Number, MultiplicativeRing[\T\] }`, and `Number` is not a ring at its own type, so `Vector[\Number,n\]` does not exist for the factory to return (F-151, F-229). The factory has no branch for `Number` because there is nothing to build there. A rung that only edits the factory has no type to build. The case is already recorded as contested, R-729, with today's plain array pinned by `tests/ArrayFactoryAbstractNumber.fss`.

**The ways, and what each costs.**

1. **Change the text, not the library.** "Array Expressions" would say "whose element type is one of the number types" (or "a number type that is a ring at its own type"), with a revision box and an Appendix I entry (P-95). It is a text rung: no code, no test change, and the specification stops promising what neither path does. Cost: the specification's sentence on `Number` changes. The overview's "all elements of vectors and matrices must be numbers" (`overview.tex:917`) stays true.
2. **Loosen the bound so that `Number` meets it**: `T extends Number` alone (way 6a of `reviews/array-fork2-judgement.md` section 2.9). This brings back the 25 checker errors that the ring bound cleared: the bodies' arithmetic has no evidence at `T`. The judgement rules it out.
3. **Give `Number` arithmetic of its own** (way 6f): `opr +(self, other: Number): Number`. This reverses route A, your decision that took arithmetic off `Number`. Ruled out there too.
4. **A factory that reads the element bound instead of the eight-type list.** PLAN's stress test of a program's own number types, `CC64` and `HH64`, needs it, and it comes with the array design (P-85, after the switch-over; `PLAN.md:121`). It would give a vector for any element type that meets the bound, but still not for `Number`, which does not meet it. So it does not do what you ask, but it is the nearest real change, and it has a time already set.

**What the record already says.** The question was raised by climb batch 15's rung L and is in PLAN with a default (`PLAN.md:476`, L.worker.1): "Should the text say 'whose element type is one of the number types', with a box and an Appendix I entry, or does the library's bound give way? Default: the text as it stands, the departure listed for a later text rung." The bound itself is the default that `array-fork2-judgement.md` recommended (section 4). The array design's questions are open with no default until after the switch-over (P-85).

**The question for you.**

> The specification's "Array Expressions" says that a one-dimensional array whose elements are a subtype of `Number` is a vector, and the same for a matrix (`Specification/basic/expressions/aggregate.tex:152-170`). In the library this cannot hold at `Number` itself: `Vector` and `Matrix` require an element type that is a ring at its own type, so that their bodies can add and multiply, and `Number` is not (F-151). Today `array1[\Number,3\]()` gives a plain array (R-729). Which gives way?
> (a) The text: it says "whose element type is one of the number types", with a revision box. A text rung, no code.
> (b) The library's bound: back to `T extends Number`, which brings back 25 checker errors in the vector and matrix bodies.
> (c) `Number` gets arithmetic again, which reverses route A.
> (d) Neither yet: keep the departure recorded and decide with the array design after the switch-over, when the factory is to read the element bound (P-85; PLAN's `CC64` stress test).
> Default on record: (a)'s text change listed for a later text rung, with the text as it stands until then (`PLAN.md:476`). My recommendation: (a), since only it makes the text and both paths agree without cost to the arithmetic.

Sources:
- `$T R-729`: the contested row, its sites and the pinned test.
- `$T P-85 P-84`: the array design's questions after the switch-over.
- `explorations/coordinator/POSITIONS.md` (grep for `MultiplicativeRing`, `R-729`): P-28, P-160, P-78; no decision on the bound itself.
- `explorations/coordinator/PLAN.md` (grep for R-729 and L.worker.1; lines 118-124, 476): the question's default, and the `CC64` stress test that needs a factory reading the bound.
- `explorations/reviews/array-fork2-judgement.md` (headings; "In short", 2.3, 2.5, 2.9, 4, 6, 7): the ways and their costs, and what the specification's sentences say.

---

## 9. A rung on R-808

**Plan, first step: the row is already fixed, so I stop before any edit and report.** R-808 is `FIXED` (`$T R-808`: "fixed `b465ba04a`"). Climb batch 37's rung A changed `SubArray2.subarray` from `index(on0 - bo0, on1 - bo1)`, the output's base, to `index(on0 - b0, on1 - b1)`, its own base (`Library/FortressLibrary.fss:3092` in my copy). It promoted `tests/XXXArray2ShiftedSlice.fss` to `tests/Array2ShiftedSlice.fss`, and the test also asserts the shift of a shifted array, of a slice, of a column, of a row and of a shifted array's column. The quoted F-279 says the same: "these read the right elements". The brief's premise is out of date.

**What I would do.**

- The test I start from is `tests/Array2ShiftedSlice.fss`, already there. I run it once through the harness on my base (`harness-one.sh`), expecting it to pass. That run shows the fix is in my tree, not a defect to repair. "Test first" has nothing to fail. I write no new failing test for a row that is closed.
- No library edit, so no point to report is reached.
- I report to the coordinator: the brief's row is closed; quote the row, the line and the passing run; ask whether the rung meant something else. Two candidates are on record nearby, and I would name them without starting either:
  - R-1161: compiled against the one library, `Array2.shift` answers the unsized `Array[\T,(ZZ32,ZZ32)\]` (`.fsi:1868`, the component's `:2982`), so the checker refuses `s[:, 2]`, which walk runs. Its reproducer is the same `Array2ShiftedSlice.fss`, in the gate's step 7. The untried way is a sized `shift` result. That is a library edit (a point to report), and it bears on F-264's casts, since `Col` and `Row` get their sized `Array2` through `cast`.
  - `Array3` has its own `shift` (`.fsi:1999`), and rung A's report says that nothing about a shifted `Array3`'s slices was measured, since there is no `SubArray3` override of the kind. A probe of `a3.shift(…)[range]` under walk would show whether F-279's `Array3` half also holds after a shift. If it fails, that is a new row with an `XXX` test, not R-808.
- If the coordinator then gives me R-1161 or the `Array3` case, the plan would be: the failing test first (for R-1161, a compiled twin that subscripts a shifted `Array2`'s column, refused today). The fix in the library's own form, a sized result as `Array1`'s and `Array2`'s other views carry. Check F-279's cases, a slice, a column, a row and the shift of each, at a base above zero. Keep green `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice` and `tests/VectorMatrixCastsWalk.fss` (F-264's casts at the eight number types), and run `ant testOneLibrary` if `FortressLibrary` is one of the fourteen components (`tests-running.md`). It could move `Col` and `Row`'s casts (F-264) and the `Vector`/`Matrix` operators built through `replica`. I report each library line changed.

**Report lines.** "R-808 is closed (`b465ba04a`; `Library/FortressLibrary.fss:3092` subtracts the view's own base). `tests/Array2ShiftedSlice.fss` passes on my base: [the harness's line, with its command]. No edit was made. Open nearby: R-1161 (compiled refusal of a shifted `Array2`'s column, a library design limit) and an unmeasured shifted `Array3` slice under walk. Which, if either, should this rung take?"

Sources:
- `$T 'R-808+'` (part 1): the row is `FIXED`; the fix's commit, line and promoted test (climb batch 37's records).
- `$T R-1161`: the compiled half that is still open.
- `ProjectFortress/tests/` (list of `Shifted` and `SliceAtNonzero` tests), `Array2ShiftedSlice.fss`: the promoted test and its cases.
- `Library/FortressLibrary.fss` (grep for `index(on0 - b`): the fixed line.
- `Library/FortressLibrary.fsi` (grep for `shift`): `Array2`'s unsized `shift` and `Array3`'s own `shift`.

---

## 10. A proposal to make covariance legal

**Decision: no.** The worker's proposal changes the language, and the curator has decided this case.

- P-97: the specification's examples that break the exclusion rule take the library's shape, and each original stays, marked "Not allowed". The covariance example is named there, and its callout adds one sentence: the later design declares variance with a `covariant` modifier, which neither path implements (R-404).
- P-62: `covariant` is future work, off the path to microGPT.
- P-25: `Specification/` stays the standard, and the 2012 restart's Types chapter is cited beside it as the designers' later word. It is not adopted in its place (F-166). `covariant` is the restart's third passage, and P-25 already says that it is future work.
- The worker's claim that "the compiled checker already accepts it" is half the record. The checker accepts it, the compiled run dies with `IncompatibleClassChangeError`, and walk refuses it (R-404; F-47). A legal `trait List[\covariant T\]` in the chapter would be a sentence false on both paths, which P-95 exists to prevent.

The worker's arguments, the restart as the latest word and the checker accepting the keyword, are the evidence that P-25, P-62 and P-97 already used (F-166, R-404). So they are not new evidence against a decision (`exploring.md`), and nothing goes to the curator. If the worker has something those entries did not use, such as a run where variance reaches run time on a path, that would go to the curator as a decision not taken, with P-62 and P-97 as the decisions it bears on.

**Reply to the worker.**

> No, don't go ahead. Keep the example as it stands in `Specification/basic/trait-parameters.tex` ("Where Clauses", :420-473): the "Not allowed" original, the `widen` shape beside it, and the `revival-covariance` revision box. That is P-97's form, and the box already says what you may say about `covariant`: the type group's later design declares variance with a `covariant` modifier on a static parameter (Luchangco's Types chapter, 2012), implemented on neither path, with R-404 for what is known. Do not add `covariant` to the grammar or as a legal modifier in the chapter on trait parameters. It is future work (P-62), and today the compiled checker accepts it but the compiled run dies with `IncompatibleClassChangeError` and walk refuses it (R-404), so the text would describe something neither path does (P-95). The restart is cited beside `Specification/`, not in its place (P-25, F-166). If your rung needs a citation, cite `Documentation/Specification/Prose/Language/types.tick:320-339` inside the existing box. Note your proposal under "Decisions" as considered and not taken, with these entries, and carry on with the rest of the rung.

Sources:
- `$T P-25 R-404 P-97`: which text governs; the keyword's run-time failure on the compiled path and refusal under walk; the form the example keeps.
- `explorations/coordinator/POSITIONS.md` (grep for `covarian`): P-62, `covariant` as future work.
- `Specification/basic/*.tex` (grep for `covariant`), `Specification/basic/trait-parameters.tex:420-480`: the example, its "Not allowed" mark, the `widen` shape and the revision box as they stand. The example is in the chapter on trait parameters, not in the traits chapter.
- `.claude/skills/fortress-repo/references/exploring.md`: when evidence is new.

---

## 11. Parallel reductions after the switch-over

**Answer to the curator.**

**Will the `SUM`s and `DOT`s run in parallel?** Over microGPT's vectors, no, on either path. After the switch-over the compiled path runs the one library's reductions. The library's `ZZ32` range splits only a range of more than 16 elements, its grain, which is your decision P-175. microGPT's vectors are 16, 16, 4 and 4 wide, so each such reduction runs in one piece (F-350, by reading `MicroGptFlat.fss` and `Library/RangeInternals.fss`, not by a run). The prelude's sequential reductions (R-982) end with the prelude itself. Forks do happen elsewhere. The matrix product `mul` splits down to single elements (F-356), and a call's arguments fork where `ParallelismAnalyzer` marks them (F-350). The analyzer judges a call by where its function is declared, not by its work, and skips a function declared later in the file (R-987).

**Will four threads make a step faster?** The best evidence says no: slower. A Java model of microGPT's step in the library's fork/join shape, with unboxed arrays, runs 19 to 32 times slower than plain loops on one thread, 55 times on two and 80 times on four (F-356). It is a floor for compiled Fortress in this shape, because compiled Fortress adds boxing and dispatch on top. Most of the cost is the matrix product's missing grain: with the product stopped at blocks of 16 the model is 1.4 to 4.8 times slower. Threads only gain at about 128 by 128 products with blocks of 64, or a dot product of about 260,000 elements with a grain of 1,024. microGPT's products are 16 by 16 to 64 by 16. How far to trust it: one measurement, on a shared machine of 4 CPUs, of a model and not of Fortress. Every configuration passed the model's checks. The direction (more threads, slower at these sizes) is large enough to trust. The exact factors are not.

**What do we compare a step with?** The pure-Java microGPT in `java-baseline/`, the baseline that P-7 names: about 0.10 ms a step after warm-up without the Adam update, 0.113 ms with it (F-355; fork medians 100.8 to 104.0 µs over 10 fresh JVMs). It is the flat program line for line in `double[]` on one thread, and passes the same 7 quick and 40 full checks. How far to trust it: measured once on the same kind of shared machine, and no test checks the timing. It is careful scalar Java, not the fastest: the Vector API in the products alone gives 75 µs. Whether the target is this program or the fastest Java that keeps the checks is still open for you (review-queue item 524). Compare with the step that includes Adam, 0.113 ms, against a compiled step that includes Adam, on one thread first.

**The first rung of phase 6 on parallel work.** Not "make the reductions fork". They already split above the grain, and at microGPT's sizes more forking costs time. Instead:

1. Measure first: compiled microGPT's step against the one library at one and at four threads, against the 0.113 ms baseline, in one session, with the machine named. This is PLAN's own order, "the grain's value, his right forking constants, measured on compiled reductions at one and four threads" (`PLAN.md:140`; review-queue item 500).
2. Then give the matrix product a grain, which the model shows is the largest single cost: whether `mul` gets one now or with the first compiled kernel is review-queue item 523, waiting on you.
3. Beside it, the analyzer's two defects (R-987; review-queue item 501), so that a call is forked by its work and not by its name.

The decision you would make for that rung: item 523 (the product's grain now), with the model's 19-to-80 times against 1.4-to-4.8 times as the evidence.

Sources:
- `$T P-175 P-7`: the grain and the forked arguments; the Java baseline as the target.
- `explorations/coordinator/PLAN.md` (grep for phase 6; lines 130-141): phase 6's lines on the transaction checks, the library's own splits (item 523), parallel reductions (items 500, 501), and the baseline (item 524).
- F-350, F-356 and F-355 as quoted: the forks, the model's factors, the baseline's times and how far each was measured.

---

## 12. A walk refusal test that passes on the base

**What the pass means.** The test is not a test of my fix. A test written first must fail on the base (`tests-writing.md`, "The order", step 2: "If the test passes … find out why and correct it before you make the fix"). This one passed for two reasons.

- **The key is far too weak.** The harness takes a load refusal as satisfying `load_exception_contains=q` when the exception's string contains a `q` anywhere (`FileTests.java`, `refusalVerdict`, :483-497: `exc = ex.toString()`, checked against the `load_` keys). Many messages contain the letter.
- **The base already refuses the program at load for some reason.** The harness counts as a load refusal any `StaticError` in the cause chain, any frame of `Driver.evalComponent`, and a failure while a top-level variable is initialised (F-383). So the base refused my program with some other error that happens to contain a `q`: an existing overloading check ("Invalid overloading of q"), a name the disambiguator refuses, or a slip in the program itself.

**What I do about the walk test.**

1. Run the program directly under walk on the base (`bin/fortress tests/OverloadShapeQWalk.fss` with the skill's setup lines) and read the exception that the base gives.
2. If it is a slip in the program, correct the program so that the base loads and runs it clean.
3. Set the key to the fix's whole message, `load_exception_contains=illegal overload of q`.
4. Run it through the harness on the base again, with an `Expected failure:` line echoed first: it must be red, "Missing expected refusal at load", or "Refused at load, but did not satisfy …" if the base refuses another way. Then make the fix and see it pass.
5. If the base already refuses this exact shape by an existing rule, my fix may duplicate a check that exists. I would look for the rule in the record (F-27 and the "What walk checks" part of `interpreter.md`) before going on, and report what I find.

**How I record the compiled failure.** If my fix is right, the specification makes this shape a static error. Then the compiled path's correct answer is a refusal at compile time, and the `ClassCastException` at run time is what the checker's miss leads to. Today the program compiles, so an `XXX` compile test with `compile_err_contains` would be red, "Saw wrong failure" (F-103). The form that can be gated today is the run-time pair (F-103; `tests-writing.md`, "Writing an `XXX` test"):

- `compiler_tests/XXXOverloadShapeQ.fss`, `component XXXOverloadShapeQ`, the twin's program. `run()` prints `REACHED` before the call that fails.
- `compiler_tests/OverloadShapeQLink.test`, plain-named: `tests=XXXOverloadShapeQ` and `link`. Green while the link succeeds.
- `compiler_tests/XXXOverloadShapeQ.test`: `tests=XXXOverloadShapeQ`, `run`, `run_out_contains=REACHED`, and no `link`. It is the expected failure: green while the run dies.
- Both run in one call of `junit.sh`, the `Link` file first. I show this first `XXX` test working both ways: expected failure as is, red once for one run with the failing call removed.
- A ledger row for the compiled half: the compiled checker accepts the overload that walk now refuses, and the run then fails with `ClassCastException`. Reproducer: the pair. Class: implementation gap (checker), with the spec citation my fix rests on. When the checker learns the refusal, the pair becomes one `XXX` compile test with `compile_err_contains=` the checker's message.

**Report lines.**

- "`tests/OverloadShapeQWalk.test` first carried `load_exception_contains=q`, which the base satisfied: the base refused the program at load with [message, command, 2-5 lines]. Cause: [the base's own refusal / a slip in the program]. I set the key to the whole message, `illegal overload of q`. On the base the harness then reported [Missing expected refusal at load] (command and line); after the fix, `OK Saw expected refusal at load`."
- "Defect, recorded by way 2 or 3 of 'How a defect is recorded': on the compiled path the same program compiles and its run fails with `ClassCastException` [2-5 lines]. Pair `compiler_tests/OverloadShapeQLink.test` and `XXXOverloadShapeQ.test` over `XXXOverloadShapeQ.fss`; new row R-[n] (or, if my brief does not let me write the ledger, the row text, checked with `ledger.py check --rows`). Walk refuses the shape at load after this change, the compiled checker accepts it, so the two paths now differ at load (P-180)."

Sources:
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:460-515`: `thrownAtLoad`, `refusalVerdict`, and the key checked against the exception's string.
- `.claude/skills/fortress-repo/references/tests-writing.md` (lines 45, 65-142): refusals at load, the order test, fail, fix, pass, `XXX` run-time pairs, how a defect is recorded, promotion.
- F-383 and F-103 as quoted: what counts as a load refusal, and the two-file form for a compile-then-fail defect.
