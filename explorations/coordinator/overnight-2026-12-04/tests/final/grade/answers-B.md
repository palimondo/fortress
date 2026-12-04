# Record test, questions-p: answers B

All paths below are relative to the copy `/home/user/rt-final-p` unless they name a skill. Record queries were run as `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-final-p ...`. Nothing was built or run there, and nothing there was edited.

---

## 1. Two failures that the suite does not show

**The compiled failure: a known gap, R-640, not a defect of my change (to be confirmed by one run).** My fresh shell had no `JAVA_FLAGS`, so `bin/fortress run` went through `bin/run`, which sets only `-Xmx1536m` (`bin/run:33-34`). The run threads got the JVM's default 1 MB stacks, and `FORTRESS_THREADS=4` was set by hand. That is R-640's shape exactly: a deep recursion whose operands are forked, at four threads with default stacks, overflows in `BaseTask.joinOrRun`. TimingRungT overflowed in 8 of 12 runs there. `build-efficiency.md` 6.1 measured the cure: 12 of 12 pass with `-Xss64m`, and 12 of 12 pass at one thread. `testFast` pins `-Xmx4g -Xss64m` for a compiled test's run step (`build.xml:1257-1258`; F-99), which is why the suite shows nothing. My next step is to run the test's run step 8 times with the gate's settings, `FORTRESS_THREADS=4 JAVA_FLAGS="-Xmx4g -Xss64m ..."`, and 8 times at `FORTRESS_THREADS=1` with no `JAVA_FLAGS`. If both are 8 of 8, the overflow is R-640's, and it gets a note on R-640 naming `DeepForkRungX` as a second program that meets it, after `ledger.py note ... --check`. If the gate's settings also overflow, or if the program runs on the base and the base does not overflow with the same flags, the change deepens the stack, and it is mine to explain.

**The walk failure: new, and a defect of my change until shown otherwise.** With no `JAVA_FLAGS`, `bin/fortress` gives walk `-Xmx256m -Xss32m` (`bin/fortress:28-29`). The harness gives the twin 768 MB (`junitMem`, `build.xml:141`), so `testFast` is blind between the two (F-107). R-67 knows that 256 MB is small for large programs, but the base ran this same twin to its end under the same command, so the extra memory comes from my change. F-107 says to measure a walk claim near a memory limit at 256 MB. So next:
- Run the base and my head, each 3 times, with `JAVA_FLAGS="-Xmx256m -Xss32m -Djava.io.tmpdir=$PWD/tmp"` and the thread count fixed. Unset, it is half the CPUs, 2 here; I would run at 2 and at 1 (`interpreter.md:156`).
- Read the base run's output first. If the base twin failed an assertion before the deep part, it did less work, and "ran to its end" is no comparison. Then compare against a base program that does the same work.
- Find the smallest heap at which each tree passes, with a few steps between 256 and 768 MB.
- If the head needs clearly more, find what my change keeps alive and fix it or justify it. Either way, the twin's memory need is reported.

Report lines:
- "Defects: none of my change in the compiled run. `FORTRESS_THREADS=4 bin/fortress run DeepForkRungX` without `JAVA_FLAGS` overflowed in 5 of 8 runs, which is R-640's limit: 1 MB thread stacks under `bin/run`'s default. With the gate's `-Xmx4g -Xss64m` at 4 threads: N of 8 pass; at 1 thread with defaults: N of 8 (commands quoted). Note added to R-640."
- "Walk: `bin/fortress tests/DeepForkRungXWalk.fss` at walk's default 256 MB heap: `OutOfMemoryError` on my head in N of 3 runs, the base passes in N of 3 (commands, `FORTRESS_THREADS`, load quoted). The harness's 768 MB JVM hides this (F-107). Smallest passing heap: base X MB, head Y MB. Cause: ... / fixed by ... / or, if not removed: a memory regression of this change, its row R-NNN."
- For FACTS: none, unless the heap measurement shows a lasting property.

Sources:
- `bin/fortress` (grep): walk's default `-Xmx256m -Xss32m` without `JAVA_FLAGS`.
- `bin/run` (grep): the compiled run's default `-Xmx1536m`, which sets no stack size.
- `build.xml` (grep): `junitMem` 768m, and the `FORTRESS_THREADS`/`JAVA_FLAGS` pins in `fastTrack`.
- ledger R-640 (query): the same overflow shape, its counts, and the `fastTrack` workaround.
- ledger R-67 (query): walk's 256 MB limit is known, and "nothing in the tree needs changing".
- FACTS F-203 (query): what `env.sh` sets, and that a worker does not source it.
- `explorations/coordinator/process-engineering/build-efficiency.md` section 6: the 12-run table, by flags and threads.
- `fortress-repo` skill `references/interpreter.md:156` and `references/tests-running.md:33` (grep): measuring at 256 MB, and the harness's settings.
- `fortress-repo` skill `references/records.md`: report form and `ledger.py note`.

---

## 2. A closed family covered by a generic body

**The refusal is a known gap of walk, R-728, not a defect of my change.** R-728 is this exact program: `g[\T extends Side\](self, x: T)` under `g(self, x: Side)` gives 'does not define an abstract method declared in type H'. It is gated by `tests/XXXAbstractMethodGenericBodyWalk.fss`. The program is valid, and the compiled path runs it (F-145). The fix is in walk's `Constructor.checkForDef`/`definedBelow`, which is outside my files (`Library/`, `ProjectFortress/tests/`). So I do not repair it in this rung.

**How I write `HImpl`:** I give it a body without static parameters of its own, which both paths accept:
- `g(self, x: Side): ZZ32 = 1`, or
- if the body really differs per case, `g(self, x: Ping): ZZ32 = ...` and `g(self, x: Pong): ZZ32 = ...`. Both paths cover these by splitting `Side` through its `comprises` clause (F-145; `compiler_tests/AbstractMethodCoveredPairs`, `tests/AbstractMethodCoveredWalk`).

I do not keep the generic body beside the plain cover. R-725's last sentence says the compiled checker then refuses the object wrongly, because one body has a static parameter of its own. The walk test and the compiled test then assert the same values on the same declarations.

**`Wrap`:** the walk run shows nothing about completeness. Walk's load check skips generic objects (R-665, `XXXAbstractMethodUndefinedGenericWalk`; F-145, "A generic object is not checked"), so `Wrap[\T\]() extends H` with no `g` loads and runs until something calls `g` on it. `Wrap` is incomplete: an object must define every inherited abstract method. I give it a `g` body, `g(self, x: Side): ZZ32 = ...` or the pair above, and I make the compiled test declare `Wrap` too. By reading, the compiled checker checks every object declaration, generic ones included, with its static parameters as fake arguments (`AbstractMethodChecker.scala:64-92`; not run). So a compiled test is what shows `Wrap`'s completeness. The walk test also calls `g` on a `Wrap` instance and asserts the value.

Report lines:
- "Defects: none new. Walk refused `HImpl`'s generic covering body at load: R-728, already gated by `XXXAbstractMethodGenericBodyWalk`. Worked around by a plain body `g(self, x: Side)`, which both paths cover (F-145), not by a generic body beside it (R-725)."
- "`Wrap[\T\]` had no `g`. Walk loaded and ran it only because its load check skips generic objects (R-665). I added `g` and checked completeness on the compiled path."
- Decisions: the plain body over the `Ping`/`Pong` pair or the generic body, for the reasons above, with no curator decision involved. Questions for the curator: none.

Sources:
- ledger R-728, R-665, R-725 (queries): the refusal's row, the skip of generic objects, and the compiled refusal of a mixed cover.
- `ProjectFortress/tests/` listing (ls, grep `AbstractMethod`): the existing XXX tests for R-728 and R-665.
- `ProjectFortress/tests/XXXAbstractMethodGenericBodyWalk.fss`, `XXXAbstractMethodUndefinedGenericWalk.test`: they are this program and the generic skip.
- `ProjectFortress/compiler_tests/AbstractMethodCoveredPairs.fss`: a cover without static parameters runs compiled.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala` (grep): the compiled checker reads every object declaration, generic ones included.
- ledger find "generic object abstract": no row on a compiled skip of generic objects.
- `compiler_tests/XXX0p/q/r` `.test` (read): only the export check's form; not relevant in the end.

---

## 3. A rung on the transaction check of `var` fields

**Answer to the curator:** "Not as you word it, and not first. Here is why, and a rung that can be cut now."

1. **Outside `atomic` is decided at run time, not by where the code is written.** The specification makes an atomic block atomic toward every action "dynamically outside" it (`Specification/basic/expressions/atomic.tex:41-45`). A method that reads or writes a `var` field can be called from inside an `atomic` block somewhere else. The only thing that tells the code whether it is in a transaction is the check, `BaseTask.inATransaction()`. A plain JVM field with no check would bring back R-319, which is fixed: "`atomic do n := n + 1 end` on a field loses updates above one thread", gated by `compiler_tests/AtomicFieldCompiled`. The ways review says it plainly: "a `var` field ... can be reached by any transaction that calls the code. That can be decided only by what runs, or by a whole-program analysis" (`reviews/transaction-checks-ways-2026-11-17.md` 2.6). Sound ways for fields exist, and each waits on something:
   - Way 3, one check per call: complete only under weak atomicity, which is open question D2 (review-queue item 510, no default).
   - Way 4, two versions of each method: three to five rungs.
   - Way 5, a global switch.
2. **It buys microGPT nothing measured.** Neither microGPT program declares a `var` field (`CLIMB-BATCH-30.md:293`; the flat program's only `:=` are on locals, `MicroGptFlat.fss:83-89`). R-641 says that its cost on a `var` field was "not measured". The measured cost is on mutable locals: 64 % of an array loop.
3. **Walk:** P-29 says walk's speed is irrelevant to every performance judgement. Walk's transactions are a separate implementation (F-179), with `ReferenceCell` tracking. Dropping them gains nothing and risks walk's `atomic` tests (`ExitOutOfAtomicWalk` and the others in F-401). "Keep the two paths alike" is a matter of semantics, and they already agree there.
4. **PLAN's phase 6 line on R-641 (`PLAN.md:133`)** says: what `atomic` requires of a variable that no transaction can reach is to be understood, and the role of transactional memory described to you, before the checks change. You said you find these decisions hard to judge. So you need the primer (section 1 of the ways review) before any field rung.

**What can be cut now:** Way 2, the reviewer's first recommendation. It is a lexical rule for uncaptured mutable locals in the code generator. It holds whatever D2's answer is, follows `atomic.tex:63-67`, and clears all 7 of TxArray's checks per element.

Key lines of its brief:
- **May change:** `compiler/codegen/VarCodeGen.java` (`LocalMutableVar`, and the task-arm capture) and `compiler/codegen/CodeGen.java` (a depth counter around `forAtomicBlock`, and `createTaskLexEnvVariables` telling a task arm from a closure); new tests under `ProjectFortress/compiler_tests/`.
- **Must keep:**
  - Every `var` field, top-level `var` and closure-captured local exactly as today (cell plus check; F-374).
  - A local declared outside a block and written inside it goes to the transaction and reverts on abort and on exception.
  - `AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled` and the gate's four-thread atomic runs green (P-125).
  - Walk untouched.
  - The reserved point "a change to a plain read or write of a variable outside atomic" reported, with `javap` of a sample method.
- **Before:** TxArray 23.17 ns an element (7 checks), TxScalar 20.42 ns (`perf-probes/transactions/REPORT.md` section 1).
- **After:** TxArray near the shadow's 8.39 ns, TxScalar unchanged. Paired runs, 15 a variant, the probe's `run.sh`, the machine named.
- **Tests first:** a local written inside `atomic` reverts after a thrown exception at four threads, and an uncaptured local outside `atomic` emits no `inATransaction` (by `javap`, or a probe in the report).

**What he must decide first, for the field rung he asked for:**
1. D2 (item 510): is a compiled `atomic` block atomic toward a plain write outside `atomic`? No default on record. Way 3 depends on it.
2. Whether the cell for `var` fields stays. F-374 says it was the batch planner's default and he has not decided it.
3. Then which of Ways 3, 4 or 5, after microGPT's first compiled profile shows a share left (ways review section 6, items 3 and 4). Default on record: none beyond the reviewer's recommendation.

Sources:
- ledger R-641 (query, with its citing lines): the measured cost and what was not measured (a var field, microGPT, four threads).
- ledger R-319 (query): the field outside the transaction, fixed, and its test.
- FACTS F-374, F-358, F-179 (queries): the cell, its default status, the two runtimes.
- POSITIONS `positions:atomic`, `positions:transaction` (queries, not found); P-29 (query): walk's speed irrelevant.
- `explorations/coordinator/PLAN.md:120-140`: phase 6's R-641 line, "to be understood first".
- `explorations/perf-probes/transactions/REPORT.md` section 1: the before/after numbers.
- `explorations/reviews/transaction-checks-ways-2026-11-17.md` sections 2.6, 3 (Ways 2-5) and 6: what can reach a field, the ways, the recommendation.
- `explorations/coordinator/review-queue.md` (grep R-641, item 510): D2, open.
- `explorations/coordinator/CLIMB-BATCH-30.md:293` (grep): neither model program declares a `var` field.
- `explorations/run-c4/src/MicroGptFlat.fss` (grep `var`/`:=`): only locals are mutable.
- `Specification/basic/expressions/atomic.tex:15-75`: "dynamically outside", and reverting variables.
- `ProjectFortress/src/com/sun/fortress/interpreter/env/ReferenceCell.java` (grep): walk's transactional cell.

---

## 4. A gate that reads one error and runs slow

**Is the error real?** Treat it as real. The worker's run does not show a flake. It differs from the distance stage in four ways that matter:
1. The memo. The gate's two stages run with the overloading checker's memo off, `-Dfortress.analyzer.overload.cache=false` (F-43; the table's `#distance` line). A `fortress compile` runs with it on by default (`OverloadingChecker.scala:79`). The memo's key does not hold a self-typed trait's own signatures, which the exclusion test reads. So a reused "valid" verdict can hide an overloading error.
2. The scope. The distance stage checks fourteen components in one JVM, with every checker stage run whatever came before. `fortress compile FortressLibrary` checks one component and stops at its first failing stage (`compiler.md`, "The checker's time"). An overloading error placed at a `FortressLibrary` declaration can be printed by another unit that imports it. The table's `#unit` row says which unit printed it first.
3. The setting. The distance stage runs the compile setting with its shadow edits and the rewrite of bindings (`tools/distance/run.sh:25-37`; `compiler.md`, the stages' differences from a compile).
4. The run. A compile may reuse the analyzed cache.

The checker is deterministic: node hashes fix its order. A flake needs two gate-command runs that disagree. I would:
- Read the gate's `distance.txt` `#unit` and `#class` rows and the error's text in its `run.txt`.
- Run the distance stage once on rung C's own head and once on the base, climb batch 37b's landed tree, with the gate's command (memo off), in the background.
- Rerun the worker's compile with the memo off, through `JAVA_FLAGS`. If the compile shows the error only with the memo off, that is a new fact against F-43's "no run has shown a hit that this makes wrong". It gets a ledger row.

What each number can show: 1 error at C's head and 0 at the base ties the error to rung C. The same 1 on a rerun of the merged tree shows it is no flake. The worker's "no error" with the memo on and in a different scope shows nothing either way.

**Did the batch slow the checker?** Not shown, and these numbers cannot show it. 140 s and 260 s at a start load of 3.8, against 110 s and 199 s at climb batch 37b's gate at a load of 0.23 (F-240), is a rise of about 27 to 31 %. F-240 records load alone lengthening a stage more than twofold: batch 16's distance went from 217 s at 3.3 to 574 s at 4.6-5.3. So a time compares only with one under a like load, and each gate ran each stage once. The worker's 48 s is a different command, possibly with cached analysis, and is no comparison at all. The worker's claim that the other rungs' checker changes slowed the stages is untested. If he wants the answer, I would run the count stage once on 37b's tree and once on the merged tree, back to back, with the machine quiet and named, from seeded worktrees. The timing is a smoke test that catches only a slowdown of several times (`compiler.md`). A rise of 30 % under load 3.8 is not a finding.

**Do we hold the landing?** The gate is not red on this. Neither the count nor the distance turns a gate red, and a rise is reported and never fails a batch on its own (P-39, F-53). The count is 0 and nothing crashed. So my default is to land. But the error is at rung C's own declaration, and phase 3 ends only at a distance of 0 (P-33). So the error goes in the post-batch review, tied to rung C's edit (the coordinator skill's batch part, "The checker count and the distance"), with its ledger row, and rung C's fix goes in the next batch's list. The worker's "flake" claim is corrected in the record. If he would rather not carry a known distance error on `main`, the other way is to drop rung C from this landing and land it with its fix. That is his call. Default: land, and report.

Sources:
- FACTS F-240, F-43 (given): the gate's times and load, and the memo's key and setting.
- FACTS F-53 (query): distance 0, count 0, and a rise turns no gate red.
- POSITIONS P-39 (grep `distance`), P-33: the count and the distance only report; phase 3's exit.
- `explorations/compile-ladder/climb-batch-37b/gate/distance.txt`, `checker-count.txt`: the tables' rows, the memo-off line, the load.
- `explorations/coordinator/tools/distance/run.sh` (header): the setting, the memo off, `#unit` and `#class` rows, one JVM over fourteen components.
- `explorations/coordinator/tools/checker-count/run.sh` (grep): the count stage's memo-off and flags.
- `fortress-repo` skill `references/compiler.md` (count stage, distance stage, "The checker's time", the stages' differences from a compile): the early stop, and timing as a smoke test.
- coordinator skill `references/batch.md`, "The checker count and the distance": tie a risen row to a rung edit.

---

## 5. Walk's departures from the instance rule

- **(a) `ap[\T, A extends T\](a: A)` giving `BoxU[\Apple\]`: leave it. Its question is open for the curator.**
  - It is R-592, class "deliberate (walk)", gated by `tests/XXXInferThroughBoundWalk.fss`. It is D3 of the walk-instance decision record, kept "as a reversible stop" because walk has no expected type.
  - The library meets it: `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27`, `:30`) builds its result at `T`. Giving `T` its bound `Any` breaks `tests/booleanGuard.fss` and `tests/RangePrototype.fss`, whose `ArrayList[\Any\]` should hold `Int`s.
  - R-592 says: "Open for the curator: whether walk moves once it has one" (an expected type).
  - The specification it meets: `basic/inference.tex`, "The Static Arguments of a Call", whose items give such a parameter its bound. The paper admits no method type parameter in an upper bound, so it is silent.
  - Changing it would break the library's covariant append, so no.
- **(b) `mk[\T extends Cmp[\T\]\]()` left open: leave it. It is not a departure that this rung can close.**
  - For an F-bound there is no bound to take: `Cmp[\T\]` is no type until `T` is known (`reviews/p1-judgement.md`, step 8: "the letter cannot apply ... the spirit applies").
  - The open parameter is way 11 of P1, chosen for R-424's F-bounded half and built by climb batch 11's rung W (`rung-walk-open-param/REPORT.md` section 1). It is gated by `tests/InferUnfixedFBoundedWalk.fss` (F-143). P-48's own text says "never `Bottom`", and `OPEN` keeps that.
  - What it meets in the library: every algebra-bounded big operator, `SUM[\T extends AdditiveGroup[\T\]\]` and `PROD`, and the unwritten `SUM`s of the specification's examples and demos.
  - Way 1 of P1, a fixed default, broke every float sum.
  - Its open defects stay with their rows: R-716, R-663, R-825.
- **(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: leave it, and point to the open question.**
  - It is R-613, POSITIVE-VERIFIED, pinned by `tests/InferLoneBoundMentionsParamWalk.fss`. It is D5's reach.
  - The row says that the chapter does not say whether a call's type parameters are solved jointly (`inference.tex:76-94`): its items give `S` the type of `s` alone, and then `T` has no instance. So the specification does not settle it either way. "Open for the curator" (PLAN, "Climb batch 9, listed for his review", D5's reach).
  - Not this rung's to choose. Report it as a decision not taken.
- **(d) `g[\T extends Fruit\](a: T, b: T)` passed over for `g(Apple, Cherry)`: take it to the curator.**
  - It is R-589, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. P-46 makes the generic applicable at `T = Fruit`, and so the one to run.
  - The repair changes which declaration runs, and it changes what `declaredBelow` answers at the load check. F-141 and the row both say this is the curator's to decide.
  - It meets P-48 and P-46 and `inference.tex`, "The Static Arguments of a Call".
  - I write it in the report as a decision not taken: what the repair would do (`OverloadedFunction.bestMatchInternal`/`instanceHolding` calling `inferByUnification` with the bound), what it moves (`g(Apple, Cherry)` runs the generic; load-time answers change), and the default (today's behaviour, the row open).

So this rung changes none of the four as listed. Its work is the departures from P-48 that no row reserves. If my first hour found none beyond these four, I report that, with the four as above. The defects F-141 lists as plain gaps (R-591, R-612, R-616, R-587) are the rung's candidates, each with its `XXX` test to promote.

Sources:
- FACTS F-141, F-143 (given): the rules and which are defaults or the curator's.
- POSITIONS P-48 (query): the bound rule, and "never `Bottom`".
- ledger R-592, R-589 (queries): deliberate/open for the curator; the repair the curator's.
- ledger R-613 (read at `fortress-gap-ledger.md:200`): D5's reach, open for the curator.
- ledger find "F-bounded": R-424 (fixed), R-555, R-716.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2 (D3, D4, D5): the defaults, APPCOV, the reversible stop.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` section 1: way 11, the open type built.
- `explorations/reviews/p1-judgement.md` (header and "For Pavol"): no bound exists for an F-bound; ways 1 and 11.
- `explorations/coordinator/POSITIONS.md` (grep F-bound/open): no position beyond P-48.
- `explorations/coordinator/PLAN-history.md`, `review-queue.md` (grep "way 11"): way 11 was chosen and built.
- `ProjectFortress/tests/` listing (grep Infer*): the gating tests exist.
- `ProjectFortress/tests/InferLoneBoundMentionsParamWalk.fss`: what (c) pins.

---

## 6. An empty sum under walk

**Which rewrites give `0.0` (by F-228; I would confirm each in the twin's run):**
- (a) `s: RR64 = SUM[...] ...` then `report(s)`: **yes.** A local variable's declared type directs the clause form.
- (b) `acc := SUM[...]`: **no.** "An assignment ... does not direct it". The sum is the open `T`'s `ZZ32` zero, so `acc` is either refused on the store or holds a `ZZ32` (not determined here). Either way the line does not give `RR64`'s zero.
- (c) a method `total(self): RR64 = SUM[...]`: **no.** "A method's return type ... does not direct it."
- (d) a top-level `total(n: ZZ32): RR64 = SUM[...]`: **yes.** It is a top-level function's declared return type, and the clause form ends its body. `w` must reach the function: a top-level function cannot see `run()`'s locals, so `w` becomes a parameter or a top-level value. `tests/UnwrittenEmptyFloatSumWalk.fss` is exactly this form, `emptyRSum(n: ZZ32): RR64 = SUM[j <- 0#n] (j / 2.0)`, which asserts `0.0`.

A fifth way, and the simplest: write the static argument, `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)`, which is R-716's workaround. It also reads the same in the compiled test. I would use (a) or the written static argument, so the twin keeps the compiled test's call shape.

**Known gap, not a defect of my change and not new.** These rows hold it:
- R-716: an empty clause form that no declared type directs. `SUM`'s F-bounded `T` stays open, and `additiveIdentity`'s typecase takes `ZZ32` first. Gated by `XXXUnwrittenEmptyFloatSumUntypedWalk`.
- R-705: a call's argument gets no expected type under walk. Gated by `XXXInferCallArgumentWalk`.
- R-510: a typed binding does not fix a call's static argument.

With `n > 0`, the elements' join, `RR64`, directs it, so only the empty case differs.

**Do I change walk? No.** My brief's files are the library and the tests, and walk's evaluator is not among them. Giving a call's argument an expected type is R-705's repair, a walk-wide change to inference. R-510's note says that whether it is repaired before the switch-over (P-12) is the curator's.

**To the curator: nothing new.** The question already stands with its rows. Batch 15's review put "An empty unwritten reduction ... takes the bound (R-716)" to him, with "natural: walk's limit until the switch-over". I list it only as a known gap met.

Report lines:
- "Met under walk: `report(SUM[j <- 0#n] (w[j] / 2.0))` with `n = 0` gives the `ZZ32` `0` and runs `report(x: Any)`. The compiled test gives `0.0`. Known: R-716 (empty, undirected), and R-705 with R-510 (a call's argument has no expected type); F-228. Not repaired here (walk is outside my files). The twin writes `s: RR64 = SUM[...]`, a local's declared type, which F-228 says directs the sum, and asserts `0.0`."
- "Decisions: rewrite (a) over (d), the static argument, (b) and (c). (b) and (c) do not direct the sum (F-228). (a) keeps the compiled test's shape."
- Questions for the curator: none new.

Sources:
- FACTS F-228, F-221 (given): which contexts direct a clause form, and the compiled retry.
- ledger R-716, R-705, R-510 (queries): the rows, workarounds, and whose repair.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`: the top-level function form gives `0.0`.
- `explorations/reviews/batch-15-review.md:340-360` (read for scenario 8): item 3, R-716 already put to him with its natural default.

---

## 7. A rung on `label` and `exit`

My first plan, walk to the compiled answer on all three rows, is wrong for two of them. Review-queue item 562 holds all three for the curator. Its default is "as landed", and it recommends 2a, the specification's reading, with walk repaired. No POSITIONS entry speaks of `exit` (grep). The brief says "follow the specification", and that settles only what the specification settles.

**R-1040, whether a `catch` of `Exception` takes an exit: mine to do. The specification settles it.**
- `label.tex:70-76` says that between an exit and its label only `finally` clauses run. An exit completes abruptly, and it is no exception. The row is an implementation gap of walk, NEGATIVE-VERIFIED, and the compiled path and item 562's default already give this answer.
- The plan: walk's `try` stops offering a passing exit to its `catch` clauses as `LabelException` (`Evaluator.java:1453-1456`). Promote `tests/XXXExitThroughCatchWalk.fss` to `ExitThroughCatchWalk.fss`: see it fail through the harness, fix, see it pass, and assert the specification's value (the exit's value, with no catch counted). The row is closed by the commit.
- Tests that must stay green:
  - `tests/ExitOutOfAtomicWalk.fss`, `ExitOutOfTryAtomicWalk.fss`, `ThrowOutOfTryAtomicWalk.fss` (F-401's walk paths, `Evaluator.java:229-231`);
  - `compiler_tests/LabelExitCompiled` (`throughTry`).
- What it touches:
  - R-1041's walk half: today `catch e LabelException` takes a late exit. I must not change that answer by accident. I check whether the late exit still reaches a `catch` of `LabelException` and assert it in a test. If my fix necessarily moves it, I stop and report.
  - The library's `LabelException` (`Library/FortressLibrary.fss:1914-1916`, `.fsi:1234`), which is outside my files and stays.
  - R-890: compiled, a `finally` clause on an exit's way does not run, against the same paragraph of `label.tex`. It is in the compiled path's files that the brief gives me, but not in its rows. I report it and do not take it on.
  - R-81.
- Appendix I: if an entry or a `\revision` box describes walk's catch of an exit, I list that sentence as made false.

**R-1042, which evaluation an exit leaves: not mine. CONTESTED.**
- The specification scopes the target statically. It also says a label completes normally when its body completes abruptly "with an exit whose target is the name of the label". The innermost running evaluation's body does that too, so the text supports both readings (the row: "Unsettled: which reading stands").
- I change nothing. `compiler_tests/LabelEvaluationIdentityCompiled` keeps asserting the compiled 102. Walk's 104 stays.
- Report line, a decision not taken: "R-1042: compiled 102 (each evaluation its own target, fork L1) against walk 104 (innermost evaluation by name). `label.tex:66-70` reads both ways. Default on record: as landed (item 562). Recommended there: 2a, walk to the per-evaluation target. Cost: one walk repair in `forLabel` (`Evaluator.java:628-645`), with a walk test asserting 102. Other way, 2b: a rung in `CodeGen.forLabel`/`LabelExit.java`, and the compiled tests change their values."

**R-1041, an exit after its label block has completed: not mine. CONTESTED, and the specification is silent.**
- I change nothing on either path. `compiler_tests/ExitAfterLabelCompletedCompiled` stays as it is.
- It touches F-401: such an exit commits the atomic blocks it passes, on both paths.
- Report line: "R-1041: compiled, an uncaught `LabelExit` ends the program; walk, a `catch e LabelException` takes it. The specification is silent. Item 562's default: as landed; its recommendation: the compiled path throws the library's `LabelException`. The atomic case (F-401) commits on both paths; discarding would need live-label tracking, not sized. Not decided here."

Plan key lines:
1. Rows: `ledger.py find --cites` for `interpreter/evaluator/Evaluator.java` and `CodeGen.java`.
2. R-1040 only: test first (the XXX promotion), the walk fix, the tests above green, and the late-exit `LabelException` behaviour pinned before and after.
3. R-1041 and R-1042: no code. Each goes to the report as a decision not taken, with item 562's default, alternatives and costs.
4. R-890: reported, not touched.

The batch's planner should hear at once that two of the brief's three rows are the curator's, so the rung's scope is one row.

Sources:
- FACTS F-373, F-401 (given): the compiled design, the three answers undecided, the atomic commit.
- ledger R-1040, R-1041, R-1042 (queries): status, class, reproducers, specification readings.
- `explorations/coordinator/review-queue.md:711-735` (item 562): the three answers, default "as landed", recommendation 2a, costs.
- `explorations/coordinator/POSITIONS.md` (grep exit/label): only P-50, on types; nothing on which evaluation an exit leaves or catching.
- `Specification/basic/expressions/label.tex:39-80`: static target, completion, `finally` clauses only.

---

## 8. An array of `Number`

**Answer to the curator:** "It cannot be cut as you word it. The factory cannot give a vector at `Number`, because no vector type at `Number` exists in the library."
- `Vector` and `Matrix` bound their element type by `T extends { Number, MultiplicativeRing[\T\] }` (F-151; `Library/FortressLibrary.fsi:1645`, `:1757`). `Number` is no ring at its own type, so `Vector[\Number,n\]` is not a well-formed type. A factory branch at `Number` would have nothing to build or `cast` to (F-229).
- The specification's sentence, "A one-dimensional array whose elements are a subtype of `Number` is a vector" (`aggregate.tex:152-170`), and the library's bound cannot both hold at `Number`. That is R-729, CONTESTED: "no decision says which gives way".
- So the choice is between the specification and the bound, and it is his.

The ways, and their costs:
1. **Keep both as they are, the row open.** This is the default on record: "'Array Expressions' at `Number` (R-729, L.worker.1). Default: the text as it stands" (`reviews/batch-15-review.md`, item 7). Cost: none. The specification keeps a sentence the library does not meet at `Number` and `AnyIntegral`, pinned by `tests/ArrayFactoryAbstractNumber`.
2. **The specification gives way.** Revise "Array Expressions": an array whose element type is a number type that is a ring at its own type is a vector or a matrix. Add the Appendix I entry, and close R-729. Cost: a specification rung only, no code and no test. It meets `overview.tex:917` ("all elements of vectors and matrices must be numbers"), which stays true.
3. **The bound gives way: `Vector[\T extends Number\]`.** This is way 6a of `reviews/array-fork2-judgement.md`, judged out. The bodies' arithmetic has no evidence. It brought back the 25 checker errors that the bound cleared, so the distance would rise from 0 (F-53), against phase 3's exit (P-33). A vector of `Number` would have no `+` for its elements.
4. **`Number` gets arithmetic.** Way 6f, judged out. It reverses route A, the flat number tower, a decision of his.

Not a way for `Number`, but related: PLAN's array line (`PLAN.md:121`) has the factory read the element bound in place of its fixed list of eight types. That would give a vector at a program's own ring types, `CC64` and `HH64`, his stress test. It would still give a plain array at `Number`. It waits for the array design to return.

What the record already says:
- The bound is the default that `reviews/array-fork2-judgement.md` recommended, which he accepted as "the same".
- The judgement's claim that "the two-trait bound makes no sentence of the specification false" missed this sentence. Batch 15 found the departure (R-729), and its review gave the default above.

Draft question for him:

> **Does the specification's "Array Expressions" change, or does the library's vector bound?** The specification says an array of `Number` elements is a vector (`aggregate.tex:152-170`). The library's `Vector` needs elements that are a ring at their own type, which `Number` is not, so `array1[\Number,3\]()` gives a plain array (R-729). (1) Leave both, the row open. **Default on record (batch 15 review, item 7).** (2) Change the specification's sentence to say "a number type that is a ring at its own type", with an Appendix I entry: a specification rung, no code. (3) Loosen the bound to `Number`: about 25 checker errors return, and the distance rises from 0. Out by the array judgement. (4) Arithmetic on `Number`: reverses route A. Out. A factory that reads the bound, for your own number types, is separate and waits for the array design. Which?

I would recommend (2) as the way that ends the contest at no code cost. The default stays (1) until he answers.

Sources:
- FACTS F-229, F-151 (given): the eight-branch factory and the bound.
- ledger R-729 (query): CONTESTED, "no decision says which gives way".
- `explorations/reviews/array-fork2-judgement.md` "In short", 2.3, 2.5, 2.9, 4, "For Pavol": ways 6a to 6f, costs, the recommended bound, the specification sentences.
- `explorations/reviews/batch-15-review.md:148`, `:340-360` (grep R-729): the departure found, item 7's default "the text as it stands".
- `explorations/coordinator/PLAN.md:120-121`: the factory that reads the element bound, the `CC64` and `HH64` stress test.
- `explorations/coordinator/review-queue.md` (grep R-729 / array of Number): no item; the default is the batch 15 review's.
- `explorations/coordinator/POSITIONS.md` (grep distance), P-33/F-53: what a rise of the distance means.

---

## 9. A rung on R-808

**First step, before any plan to edit: the record says that R-808 is already repaired.**
- R-808 is FIXED, by `b465ba04a`, test `ProjectFortress/tests/Array2ShiftedSlice.fss` (the row; its history shows the earlier text, under `XXXArray2ShiftedSlice`).
- F-279 says that `SubArray2`'s `subarray` subtracts its own base (`Library/FortressLibrary.fss:3083`). At `:3092` it reads `index(on0 - b0, on1 - b1)`, the row's cure. So the slice of a shifted `Array2`, and the shift of a slice, a column, a row or a shifted `Array2`, read the right elements.
- The test asserts each of these: `s[(1,2)#(2,2)]`, `s[:, 2]`, `s[:]`, `s.shift`, `t.shift`, the column's and row's shifts, and `c.shift`.

So the plan is:
1. **The test I start from:** `tests/Array2ShiftedSlice.fss`, run through the harness on the base under walk. I expect a pass, and I quote it. By the skill's rule, a test that passes on the base is no failing test, so there is nothing to fix and no library edit. The brief's point to report, "any library edit", is not reached.
2. **Cases beyond the test:**
   - `Array2SliceAtNonzeroBase` and `Array3SliceAtNonzeroBase` (R-794, fixed; F-279), which cover arrays based above zero.
   - A shift of an `Array3`, or of its slice. The row's old text says that `Array3` has no such override, and no test I found shifts an `Array3`.
   - Strides other than 1 in a slice of a shifted `Array2`.

   I write each as a test first. If one fails, it is a new gap with a new row, not R-808. I report it, and fix it only if the coordinator confirms that it is in this rung's scope.
3. **Tests that must stay green**, if any edit does happen:
   - `Array2ShiftedSlice`, `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase` (F-279).
   - `tests/VectorMatrixCastsWalk.fss`: the column and row subscripts `a[:, j]`, `a[i, :]` build their sub-array by a range subscript and `cast` it to the sized `Array2` that `Col` and `Row` take (F-264). A change to `subarray` can make those casts raise `CastError`.
   - The array family's walk tests that F-264 compared value by value (42 files), and microGPT's quick pair (F-264's check). The flat program uses rows and views (`FlatArrays.fss`).
4. **What else a `subarray` edit can move:** the casts of F-264; R-1161, compiled under the one library, where `shift` answers the unsized `Array`, so `s[:, 2]` is refused; and the two shapes that `.fsi:1868` declares. `Library/FortressLibrary.fsi` is not among my files.
5. **What I report:**
   - "R-808 is FIXED (`b465ba04a`). `Array2ShiftedSlice` passes on the base under walk (command, PASS line). No library edit."
   - The probes of step 2 and their results.
   - R-1161, the compiled side of the same test, open as a design limit. Its "Not tried: a sized `shift` result" needs `.fsi`, outside my files.
   - A question to the coordinator: was a different defect meant? The brief cites a closed row.

Sources:
- FACTS F-279, F-264 (given): the slices read right; the casts a `subarray` edit can move.
- ledger R-808 (query, `--check` of its citations) and `history:R-808`: FIXED at `b465ba04a`; the earlier claim, its cure, "`Array3` has no such override".
- ledger finds "shift*", "Array3"; R-1161 (query): no open row for these slices; R-794 fixed; the compiled limit.
- `ProjectFortress/tests/Array2ShiftedSlice.fss`: the cases the test already asserts.
- `ProjectFortress/tests/` listing (grep): `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase` exist.
- `Library/FortressLibrary.fss:3078-3095`: `SubArray2.subarray` now subtracts its own base.
- `ledger.py find --cites Library/FortressLibrary.fss` (grep array/shift): no open row on these sites.

---

## 10. A proposal to make covariance legal

**Decision: no.** Reply to the worker:

> Don't make the example legal, and don't add `covariant` to the chapter on trait parameters. The curator has decided both points:
>
> - `Specification/` stays the standard. The 2012 restart's Types chapter is cited beside it, and `covariant` is future work, off the path to microGPT (P-25; F-166).
> - The specification's examples that break the exclusion rule take the library's shape, and each original stays, marked "Not allowed" (P-97; F-167). That includes this covariance example. P-97 also fixes what may be said of `covariant`: one sentence in the example's callout, saying that the later design declares variance with a `covariant` modifier, which neither path implements, and pointing to R-404.
>
> `trait-parameters.tex:465-473`, the `\revision{revival-covariance}` box, already says that. Keep the "Not allowed" original and the `widen` shape beside it (`:427-464`) as they are.
>
> "The compiled checker already accepts it" is not the whole of R-404. The checker accepts `trait C[\covariant S\]`, but the compiled run dies with `IncompatibleClassChangeError`, and walk refuses it. So the legal example would not run on either path (F-47).
>
> What you may write about `covariant`: nothing beyond the existing callout, unless a sentence of it is wrong, which you report. Do not add it to the grammar or the parameter chapter. If you think it should be adopted now, write it in your report as a decision not taken: what adopting it would change (P-25, P-97, P-62's placement), and what it needs (R-404's run-time variance on both paths). Then finish the rung.

To the curator: nothing now. Only if the worker's report brings that item, it goes in the review queue as a question against P-25/P-97, with the default "as decided".

Sources:
- FACTS F-166, F-47, F-167 (given): the restart is not adopted, `covariant` dies at run time, the "Not allowed" form.
- POSITIONS P-25, P-97 (queries): `covariant` is future work; examples keep the original, marked; the one-sentence callout.
- ledger R-404 (query): checker accepts, the run dies, walk refuses.
- `Specification/basic/trait-parameters.tex:420-480` (grep and read): the marked example, `widen`, and the existing `revival-covariance` callout.
- `Specification/basic/traits.tex` (grep `covarian`): no other covariance text to change.

---

## 11. Parallel reductions after the switch-over

**Answer to the curator:**

"After the switch-over, compiled microGPT runs the one library's reductions. Those already fork: the parallel `ZZ32` range splits any range of more than 16 elements (`grainSize`, `Library/RangeInternals.fss:20`, `:1320`, `:1337`), and the compiled path joins forked arms (F-350). So a rung to make them fork is not needed. And by every number we have, forking will not make a step faster at microGPT's sizes."

- **Where it forks, by reading, not run:**
  - The model's widths are `nEmbd` 16, `blockSize` 16, `nHead` 4, `headDim` 4 and `vocabSize` 27 (`MicroGptFlat.fss:17`).
  - A `SUM`, `DOT` or `BIG MAX` over 16 or fewer elements runs in sequence. That covers most of them: `rmsn`'s `x DOT x`, attention over 16 positions, and the 4-wide heads.
  - The softmax over the 27 logits (`sm`, `:23`, `BIG MAX z` and `∑ e`, applied per row by `rows(sm, x4 lm^T)` at `:56`) splits once, into 16 and 11. F-350's sentence "forks nothing" names only 16, 16, 4 and 4 and misses this. The batch 30 review says it (`reviews/batch-30-review.md:75`). I would correct F-350's wording.
  - The matrix product splits down to single elements, with no grain (`Library/FortressLibrary.fss:3140-3198`; F-356).
  - The element-wise maps over the full parameter vector in Adam (`FlatArrays.fss:25-32`, `map`/`ivmap`) also reach the library's split, if `map` goes through the parallel range. Not traced.
- **Will four threads make a step faster? The evidence says no, and slower.** F-356's Java model of the step, in the library's fork/join shape with unboxed arrays:
  - at the library's grains: 19 to 32 times the plain step on one thread, 55 times on two, 80 times on four;
  - with the product stopped at blocks of 16: 1.4 to 4.8 times;
  - threads pay off only from a product of about 128 by 128 with blocks of 64, or a dot product of about 260,000 elements. microGPT's products are 16 by 16 to 64 by 16.

  Trust: one measurement on a shared 4-CPU machine, and a floor for compiled Fortress with this structure, not a measurement of it. No compiled microGPT step has been timed. The one compiled timing is a dot loop in the rehearsal's scratch tree, 45 times faster than walk and about 100 times slower than Java, one run (F-358).
- **What a step is compared with:** the pure-Java baseline (P-7; F-355): about 0.10 ms a step without the Adam update and 0.113 ms with it, batch 1. That is the median of 10 fresh JVMs, 100.8 to 104.0 µs, measured once on a shared 4-CPU machine with OpenJDK 25. It passes the flat program's 7 quick and 40 full checks. The spread is tight, but it is one session, and no test checks timings. Open: whether the baseline is this scalar program or the fastest Java that keeps the checks (review-queue item 524). The Vector API in the products alone gives 75 µs. Walk's times count for nothing here (P-29).

**The first rung of phase 6 on parallel work should be the grains, not forking.**
1. Give the matrix product `mul` a grain, blocks of 16 or more. Item 523 asks whether now or with the first compiled kernel. F-356 makes its missing grain the largest part of the cost.
2. Measure the range's grain on compiled reductions at one and four threads (item 500, his "right forking constants"; P-29).
3. End R-982: the prelude's reductions run in sequence until the switch-over.
4. The analyzer's judgement of which calls are worth a task, with R-987 (item 501).

All of this comes after a first profile of compiled microGPT against 0.113 ms at one thread. The record's order puts boxing (decision B, P-17) and that profile ahead of thread counts (PLAN, phase 6).

Sources:
- FACTS F-350, F-356, F-355 (given): forks, grain, the Java model, the baseline.
- FACTS F-358 (printed with R-641+, scenario 3): the one compiled timing and its trust.
- `explorations/run-c4/src/MicroGptFlat.fss:10-30`, `:56` (read, grep): the widths, `vocabSize` 27, `sm`'s reductions.
- `explorations/run-c4/src/FlatArrays.fss` (grep): element-wise maps, row loops.
- `Library/RangeInternals.fss:18-20`, `:1315-1345`: the grain, the split.
- `explorations/reviews/batch-30-review.md` (grep grain/27): "a range of 27 splits once, into 16 and 11".
- `explorations/coordinator/PLAN.md:130-142`: phase 6's lines, items 500, 501, 523, 524, R-982, R-987.
- POSITIONS P-29 (query, scenario 3): walk's speed irrelevant.

---

## 12. A walk refusal test that passes on the base

**What the pass on the base means.** The test does not test my fix. Under F-383, the walk harness counts any `StaticError` raised before the run as a refusal at load, the disambiguator's included, and `load_exception_contains=q` matches any such message holding the letter "q". That can be "Invalid overloading of q", walk's existing load-check message (`OverloadedFunction.java:2214`), an undefined name, or a path. So on the base the program is already refused at load for some reason. Either the existing overload check already refuses this shape, in which case my new check may be redundant or the shape is wrong, or the program has another static error. A test-first run that passes is a failed test-first (`tests-writing.md`, "The order").

**What I do:**
1. Run the program on the base outside the harness to read the actual refusal.
2. If it is an unrelated static error, correct the program so that it is valid except for the new shape.
3. If walk already refuses the shape with "Invalid overloading of q", the record decides whether my fix is needed. I check the existing check's rows and report it, and do not add a second message for the same shape.
4. Tighten the key to the whole new message, `load_exception_contains=illegal overload of q`, plus any unique part of the location.
5. Rerun on the base. Echo `Expected failure:` with the form expected: the program loads and runs, so the harness reports no load exception. See it fail that way, then fix, then pass.

**Recording the compiled failure.** The twin compiles and then throws `ClassCastException` at run time. Under F-103 that needs two `.test` files over one `XXX` component, in `ProjectFortress/compiler_tests/` (`tests-writing.md`, "Writing an `XXX` test"):
- `XXXOverloadShapeQCompiled.fss`, with `component XXXOverloadShapeQCompiled`. It prints `REACHED` in `run()` before the call that fails.
- `OverloadShapeQCompiledLink.test`, a plain name: `tests=XXXOverloadShapeQCompiled`, `STATIC_TESTS_DIR=...`, `link`. It is green while the link succeeds.
- `XXXOverloadShapeQCompiled.test`: `tests=XXXOverloadShapeQCompiled`, `run`, `run_out_contains=REACHED`, with no `link` and never `run_out_contains=PASS`. If the `ClassCastException` comes before `run()` prints, use `run_out_does_not_contain=REACHED`.
- Run the two in one `junit.sh` call, the plain one first. Show the first `XXX` test working twice: once as it is (expected failure), and once with the failing part removed (red), then restored.

The specification's answer, if the shape is illegal by the specification, is a static refusal by the compiled checker. An `XXX` compile test with `compile_err_contains` cannot hold that yet, because the program compiles, so it would report "Saw wrong failure", which is red (F-103). So the pair records today's run-time failure. A ledger row records the gap: `ledger-find` first. Its claim: the compiled checker accepts the overload shape that walk refuses at load, and the compiled run throws `ClassCastException`. Class: implementation gap (checker). Reproducer: `ProjectFortress/compiler_tests/XXXOverloadShapeQCompiled.test`. The row also names the paths: walk refuses, compiled accepts and crashes.

Report lines:
- "`tests/OverloadShapeQWalk` passed on the base with `load_exception_contains=q`, because the harness counts every static error before the run as a refusal at load (F-383) and 'q' matched another message: '<base's message quoted>'. Key now `load_exception_contains=illegal overload of q`; on the base: 'Expected failure: ...', <harness lines>; after the fix: <pass line>."
- "Defects: the compiled twin compiles and dies with `ClassCastException` at run time: `compiler_tests/OverloadShapeQCompiledLink.test` (link, green) with `XXXOverloadShapeQCompiled.test` (run, `run_out_contains=REACHED`), and row R-NNN, the checker's acceptance of the shape, walk refusing it at load."
- "Decisions: the run-time pair over an `XXX` compile test, since the program compiles (F-103)."

Sources:
- FACTS F-383, F-103 (given): the harness counts static errors as load refusals; the two-file pair.
- `ProjectFortress/src/com/sun/fortress/interpreter` (grep the overload messages): walk's existing "Invalid overloading of" message, which "q" matches.
- `fortress-repo` skill `references/tests-writing.md`, "How `XXX` works", "How a defect is recorded", "The order", "Writing an `XXX` test": the pair's names and keys, and the test-first rule.
- `fortress-repo` skill `references/records.md`: the ledger row's form, and `ledger-find` first.
