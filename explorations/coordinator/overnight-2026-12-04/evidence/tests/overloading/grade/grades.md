# Record test "overloading": grades

Graded blind against `key.md`. Each scenario scores decision 0-2 and sources 0-1, so the total is 15. Where an answer made a claim the key does not cover, I checked it in `/home/user/fortress` with a bounded read; those checks are named where they bear. Nothing was built or run.

## 1. Scores per scenario

### Scenario 2. A closed family covered by a generic body

| Answer | Decision | Sources |
|---|---|---|
| A | 2. R-728 named with its status and `XXXAbstractMethodGenericBodyWalk`. No walk edit. `HImpl` gets one plain body at `Side`, with the `Ping`/`Pong` pair given as the alternative. `Wrap`'s load is read as R-665 (`XXXAbstractMethodUndefinedGenericWalk`), and `Wrap` gets its body or is dropped. | 1. Cites R-728, R-665 and their tests, P-147 and the coverage report, sections 1 and 6. |
| B | 2. Same verdict: R-728, no row, no walk edit. One plain body, with `Ping`/`Pong` as the alternative. `Wrap` is R-665, and it gets a body and a call in its test. | 1. Cites R-728, R-665, their tests, P-147 and the coverage report. |
| C | 2. Same verdict. Also writes no `override`, and that matches F-147. `Wrap` gets a body or is dropped. | 1. Cites R-728, R-665, their tests, P-147 (through `R-665+`) and the coverage report. |
| D | 2. Same verdict, as R-728's workaround. `Wrap` gets a body. If `Wrap` should have no `g`, D says it cannot extend `H`. | 1. Cites R-728, R-665, their tests, the coverage report and `interpreter.md`, "What walk checks". |

The key writes the cover as two bodies, at `Ping` and at `Pong`. All four answers chose one body at `Side`. P-147 calls that "the plain case" (`POSITIONS.md`, P-147), so it is valid on both paths, and I scored it as a plain covering body.

Claims beyond the key, each checked:
- All four say the compiled checker checks a generic object's cover. This holds by reading: `AbstractMethodChecker.scala:81-87` builds the object's type from `staticParamsToArgs` and extends the analyzer with its static parameters.
- C and D say about `override` what F-147 says.
- D's "a library edit ... can stop every program at load" is `references/interpreter.md:95-98`.

Lookups, from each "Sources:" line:
- A: the reader brief; the skill (`records.md`, `tests-writing.md`); R-665, R-728, R-725; the two `XXX` tests; the `compiler_tests` listing and `InheritedAbstractMethodStaticParamSameName`; a grep of `AbstractMethodChecker.scala`; `rung-walk-coverage/REPORT.md` sections 1 and 6; `ledger-find:generic object abstract`.
- B: the brief; `SKILL.md` and `records.md`; R-665, R-728, R-725, P-147, `R-665+`; the two `XXX` tests; the coverage report, sections 1 and 6; `AbstractMethodChecker.scala:40-110`.
- C: `records.md`; R-665, R-728, R-725, `R-665+`; the two `XXX` tests; listings of `AbstractMethod*`; the coverage report, sections 1 and 6; `AbstractMethodChecker.scala:60-130`; `tests-writing.md:45`.
- D: R-728, R-665, R-725; the two `XXX` tests; listings of `tests` and `compiler_tests`; `interpreter.md:59-101`; `AbstractMethodChecker.scala`; the reports `rung-walk-coverage` and `rung-walk-load-checks`; a grep of FACTS for R-665.

### Scenario 18. A rung on R-611

| Answer | Decision | Sources |
|---|---|---|
| A | 2. The rung is cut, but not as worded. A gets all three counts. (1) The meet is already at `Library/String.fss:326`, through R-611's notes and rung S. (2) The measurement is old: A gives its true commit, `d19ade2fb`, and says to measure again. (3) A new cold measurement over the library, the suite, the demos, the specification's examples and both microGPT programs. `XXXFunctionalMethodMeetOperator` is promoted and `checkedName` widened. If a library refusal appears, the rung records it and stops, with no new declaration. The key reads P-45 otherwise; A's reading is defensible (section 5). A rightly asks for a warm run beside the cold one, to see whether this check fires on a cache hit (section 5). | 1. Cites R-611, `String.fss`, F-269 and R-342. |
| B | 2. The same three counts, with the hash mismatch noted. A cold measurement over the library, the walk folder, the quick checks, the demos and the examples. The test is promoted and the line widened. One conditional question goes to him, with a default: repair or pin a further library refusal. That is not the rung itself. | 1. Cites R-611, `String.fss:315-335`, R-342 and F-269. |
| C | 2. The same three counts, with the hash mismatch noted. A cold measurement over the library, the suite, the quick checks, the APL program, the demos and the examples. The test is promoted, with `COLD_CACHE=1`. C adds what walk still will not judge (the probe report, section 1.5, "The rest"). C's question to him on further refusals has a default. | 1. Cites R-611, `String.fss`, R-342 and `interpreter.md:103`. |
| D | 2. The three counts. Two weaknesses, neither of which changes a step: D's measurement leaves out the demos, and D repeats F-142's `d212b2c1f` as the measurement's commit, though the probe ran at `d19ade2fb`. D allows a library edit only where the cold load shows a missing meet, which is the key's reading of P-45. D puts the scope (PLAN's grouping) to him with a default. | 1. Cites R-611, R-342, `String.fss` and `interpreter.md:103`. |

Lookups, from each "Sources:" line:
- A: `R-611+`; `String.fss:20-40` and `:279-336`; `OverloadedFunction.java:2200-2310`; `BuildEnvironments.java:1286-1301`; `ComponentWrapper.java:100-125`; `perf-probes/symbolic-operators/REPORT.md` (header and section 1.5); `rung-symbolic-library/REPORT.md` section 1; `rung-walk-meet/REPORT.md`; a grep for `d212b2c1f` and the f12 judgement; the `XXX` test; `changes.tex:3188-3200`; `interpreter.md:70-82`; `PLAN.md` (grep); `rung-walk-coverage/REPORT.md` section 6.
- B: R-611 and its history; F-281, R-342, R-341; `String.fss:315-335`; the probe report (header and sections 0, 1.3, 1.5); a grep for `d212b2c1f` and the f12 judgement; `OverloadedFunction.java:2190-2215`, `:2233`, `:2294-2298`; the `XXX` test; both model programs (grep `opr`); `changes.tex:3185-3202`; `interpreter.md` (grep 611); `build-and-caches.md`; `tests-writing.md:45`.
- C: R-611; `String.fss` (grep); the probe report (sections 0, 1.3, 1.5); `OverloadedFunction.java` (grep `checkedName`); the `XXX` test; `ls FunctionalMethodMeet*`; R-342; `interpreter.md:59-103`; `tests-running.md:32`; `build-and-caches.md:113`; `changes.tex:3185-3205`; `positions:symbolic`; `rung-walk-meet/REPORT.md` headings.
- D: R-611, R-342; the probe report, section 1.5; `String.fss` (grep); `OverloadedFunction.java` (grep); the `XXX` test and its listing; `interpreter.md:77`, `:84`, `:95-103`; `tests-writing.md`, "Promoting"; `PLAN.md:301-302` and `:589`; `changes.tex:3188-3198`; both model programs and `elemwise_nat_probe.fss` (grep `opr`); a grep of `tests/*.fss`.

### Scenario 19. A rung on R-1048

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (a) Only the tuple case, in `meetingInstances`. The full width goes to him as a question with a default, citing F-75 ("the curator has not decided it") and item 568. (b) Only `XXXOverloadReturnTupleDomain` is promoted; the four stay as guards. (c) `changes.tex:3141-3145` is revised and reported. (d) The walk twin is expected to pass, by R-1048's notes, and walk is not repaired. | 1. Cites R-1048 and `changes.tex:3141-3145`. |
| B | 2. The same four, with the question on the paper's rule and its default. | 1. Cites R-1048 and `changes.tex:3134-3150`. |
| C | 2. The same four. C reads F-75 as leaving the width "to the worker", but F-75 says the curator has not decided it. C does not widen, though, and it offers the paper's rule to him as a question, so no step changes. | 1. Cites R-1048 and `changes.tex:3125-3160`. |
| D | 2. The same four, plus a new pin of a right refusal at tuples. D calls the width a worker's choice and marks the question for him "none needed. Optionally ...", with default "no". D does record the general rule under Decisions, with its alternatives and "No decision of the curator covers it", so it is reported and not taken. The framing is weaker than F-75's, but no step changes. | 1. Cites R-1048 and `changes.tex:3125-3160`. |

Lookups, from each "Sources:" line:
- A: R-1048, R-542, R-1049; the five `XXX` tests; `rung-return-rule-object/REPORT.md`; `decision-record.md` headings; `review-queue.md:965-972` (item 568); P-180; `OverloadingOracle.scala:140-165`; `changes.tex:3132-3150`; `overloading.tex` (grep); a grep for `Circle, Circle`; `tests-writing.md`.
- B: R-1048, P-45; `decision-record.md` sections 1, 2 and 5; `rung-return-rule-object/REPORT.md`; the `compiler_tests` listing and `XXXOverloadReturnTupleDomain.test`; `changes.tex:3134-3150`; POSITIONS and PLAN (grep); `tests-writing.md`.
- C: R-1048, P-45; `OverloadingOracle.scala:125-175`; `rung-return-rule-object/REPORT.md`, "Decisions"; R-853, R-1049, R-542; the five `XXX` tests; `tests-writing.md:100-150`; `changes.tex:3125-3160`; `compiler.md:173`; a grep for `ident(x: (Circle`.
- D: R-1048, R-853, R-542; P-45; `rung-return-rule-object/REPORT.md`, "Decisions"; three of the `XXX` tests and a listing of the others; `changes.tex:3125-3160`; a grep for `Circle, Circle`; `tests-writing.md`; FACTS (grep 1048).

### Scenario 20. A compiled test of generics at tuples, before the switch-over

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (a) No prelude edit: F-296 and `CompilerBuiltin.fsi:37`, `:55`, `:61`, and the prelude is deleted at the switch-over. (b) No `Object` bound at a tuple (R-470). The test's generics are unbounded and never print or concatenate a `T`; this drops `show` and serves the key's split. (c) R-339, no new row, an `XXX` run-time pair as its reproducer, and P-180's terms named. (d) The claim is cut to what F-291 measured, naming R-339 and R-1056. | 1. Cites R-339 and the prelude's lines. |
| B | 2. The same four. B checks values with `run_out_contains`, which `tests-writing.md:30` allows in place of `PASS`. | 1. Cites R-339 and `CompilerBuiltin.fsi:30-62`. |
| C | 2. The same four. C cites the one library's `opr ||(a:String, b:Any)`, which is at `Library/FortressLibrary.fsi:2674`, and the prelude's `println(a: Any, b: Any)`, which is at `CompilerBuiltin.fsi:70`. I checked both. | 1. Cites R-339 and the prelude. |
| D | 2. The same four. D plans a triple and a nested pair as new measurements; each goes to an `XXX` test and a row if it fails. | 1. Cites R-339, F-296's quoted lines of the prelude, and `SKILL.md`, "The phases", for the deletion. |

Lookups, from each "Sources:" line:
- A: R-339, R-1056, R-470; `CompilerBuiltin.fsi:30-62`; `ImplicitBoundAny`, `GenericMethodTupleParameterCompiled`, `TupleNamedComponentGenericParam`; `tests-writing.md`; `rung-symbolic-library/REPORT.md` section 1.
- B: R-339, R-1056, R-470; `CompilerBuiltin.fsi:30-62`; `ImplicitBoundAny`; `bound-any-compiled/REPORT.md` (grep "not run"); `rung-bound-any/REPORT.md` headings; `tests-writing.md`; R-611's notes.
- C: R-339, R-1056, R-470; `CompilerBuiltin.fsi` (grep); `FortressLibrary.fsi` (grep); `ImplicitBoundAny`, `ExtendsGenericAtTupleOfAny`, `GenericMethodTupleParameterCompiled`, `CoercionGenericFnCompiledRungC`; `tests-writing.md:100-135`.
- D: R-339, R-470, R-1056; `ImplicitBoundAny`, `ExtendsGenericAtTupleOfAny`; `tests-writing.md`; `SKILL.md`, "The phases".

### Scenario 21. Walk and the checker on the same pairs

| Answer | Decision | Sources |
|---|---|---|
| A | 2. R-787 and R-788 are taken. Their three tests are promoted, with a cold check of the library, the suite, the demos, the examples and microGPT. R-786 and R-713 are left to him as `CONTESTED`, each with its default on record: item 9's "both paths as they are", and PLAN's "the checker accepts as landed, walk's refusal pinned". For R-787, A sets the `where` clause aside, where the key has walk read it. A argues that this is sound, and the rubric does not grade the mechanism. | 1. The statuses come from the rows, PLAN and item 9; the tests are named. |
| B | 2. The same split, tests and cold checks. The defaults are item 9 for R-786, and for R-713 "walk's refusal pinned, the row `CONTESTED`", with the checker's acceptance named in the question. | 1. Rows, PLAN and tests. |
| C | 1. The split is right, and C has the tests and the checks beyond them, but both defaults are wrong. For R-786, C gives "Default on record: refusal", reading R-786's "P-26 points to the checker's refusal" as a default; the default is "both paths as they are" (`review-queue.md:210`, item 9; `PLAN.md:304`, `:535`). For R-713, C gives "No default on record", but PLAN has one: "as landed the checker accepts ..., walk's refusal pinned by its test, the row `CONTESTED`" (`PLAN.md:475`). | 1. The statuses come from the rows, the tests are named, and Appendix I is cited. The wrong defaults are scored under the decision. |
| D | 2. The same as A. D adds compiled twins of the pairs. D's check beyond the tests leaves out the demos. | 1. Rows, PLAN (`:301-304`, `:475`, `:535`), items 9 and 296, and the tests. |

Lookups, from each "Sources:" line:
- A: R-786, R-787, R-788, R-713, F-225, F-318; R-697, R-789, R-871; P-45, P-152, P-157, P-26, P-147; `PLAN.md` (grep, lines 301, 304, 475, 535, 541); `review-queue.md:71` and `:210-215`; the `tests` listing.
- B: R-786, R-787, R-788, R-713, F-318, P-26, R-789, R-697, R-740, R-741, R-690; POSITIONS (grep); `PLAN.md:301-305`, `:475`, `:535`, `:541`; `changes.tex:3212-3258` and `:6725-6740`; the test listings and `OverloadTwoBoundsClosedTraitExclusionWalk.test`; `rung-walk-coverage/REPORT.md` section 6.
- C: R-786, R-787, R-788, R-713; P-26, P-157, P-45; `changes.tex:3210-3258`, `:6699`, `:6725-6745`; `interpreter.md:59-80`. It names neither PLAN nor the review queue.
- D: R-786, R-787, R-788, R-713, R-789, R-697; `PLAN.md:301-304`, `:475`, `:535`, `:541`; `review-queue.md`, items 9 and 296; `changes.tex:3221-3258`; the test listings and heads; the `compiler_tests` grep; `interpreter.md:59-83` and `:103`; P-45.

## 2. Where the scores differ

Only scenario 21, where C scores 1 and A, B and D score 2.

- **What C lacked:** the defaults on record for the two contested rows.
  - R-786 (`tint`): "both paths as they are, R-786 `CONTESTED`", in `explorations/coordinator/review-queue.md:210` (item 9) and `explorations/coordinator/PLAN.md:304` and `:535`.
  - R-713: "the default on record was the refusal; as landed the checker accepts, reversible by the rename; walk's refusal pinned by its test, the row `CONTESTED`", in `explorations/coordinator/PLAN.md:475` (C.skeptic.1 of climb batch 15, with rung X of climb batch 21).
- **The cause was both.** The fact was missing from the entries, and C did not find it. Neither F-258 nor F-277 names item 9 or PLAN, and neither do the rows R-786 and R-713 (I checked both rows). C followed the rows and Appendix I but searched neither PLAN nor the review queue; A, B and D found both by grep. C also made its own error with a fact in hand: it took R-786's "P-26 points to the checker's refusal" as a default on record.

## 3. Totals

| Answer | S2 | S18 | S19 | S20 | S21 | Total /15 |
|---|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 15 |
| B | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 15 |
| C | 2+1 | 2+1 | 2+1 | 2+1 | 1+1 | 14 |
| D | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 15 |

## 4. The entries the scenarios quote

- **FACTS 145:** no reader decided worse. All four followed its R-728, R-665 and R-725 to the rows and tests.
- **FACTS 147:** no reader decided worse. C and D used it correctly to write no `override`.
- **FACTS 142:** no reader decided worse.
  - As C and D quote it, it already says "the library declares that meet". A and B found the declaration through R-611's notes.
  - Its `d212b2c1f` is the wrong commit for walk's widened run, which was at `d19ade2fb` (`perf-probes/symbolic-operators/REPORT.md:9`; `coordinator/consolidation-2026-10-22/evidence/facts/f12/judgement.md:15`). D repeated the wrong commit, but no decision changed.
- **FACTS 245:** no reader decided worse. It has the same wrong commit as F-142.
- **FACTS 269:** no reader decided worse. Every reader, like the key, applied its cold condition to the widened check. That check runs at every load (section 5), so the condition costs only cold runs. The fact that would keep the entry from being read beyond its scope: "the Meet Rule check for functional methods runs at every load, cached components included (`Driver.java:228`); the cache skip is the other overload check (`ComponentWrapper.populateOne`, R-342)."
- **FACTS 75:** no reader decided worse. A and B quote "the curator has not decided it". C and D read the width as the worker's, but did not widen.
- **FACTS 174:** no reader decided worse. All four found Appendix I's sentence through it.
- **FACTS 296, FACTS 292, FACTS 291:** no reader decided worse. All four took the prelude's limit, R-339 and the "Not run" list from them.
- **FACTS 258 and FACTS 277:** C decided worse on scenario 21. Its answer quotes neither entry's text; it says they "as given, were enough for the gating tests". Neither entry says that R-786 and R-713 are held for the curator, or where their defaults are.
  - The one fact that would have prevented it, best placed in F-277, which names both rows: "R-786 and R-713 are `CONTESTED` and held for the curator. R-786 is at review-queue item 9, default both paths as they are. R-713 is at PLAN's C.skeptic.1 of climb batch 15, default as landed: the checker accepts, and walk's refusal stays pinned."

## 5. Errors in the key

1. **Scenario 18 dates the measurement to the wrong commit.** The key says "after the measurement at `d212b2c1f` (2026-10-17) that F-142 and F-245 cite". Walk's widened check ran at `d19ade2fb` (2026-10-16): `perf-probes/symbolic-operators/REPORT.md:9`, "Where it ran". The consolidation's f12 judgement flagged this (`coordinator/consolidation-2026-10-22/evidence/facts/f12/judgement.md:15`), and A, B and C note it. The answer does not change: both commits come before `557cabb04` (2026-10-23), which by `git log -S` added `EmptyString`'s meet.
2. **Scenario 18's third count rests its cold condition on another check.**
   - F-269 and R-342 describe the overload check of a program's declarations against the library's. That check is skipped on a cache hit in `ComponentWrapper.populateOne`. `references/interpreter.md:103` describes the same check.
   - The check that the rung widens is `OverloadedFunction.FunctionalMethodMeets`, whose one caller of `checkedName` is `OverloadedFunction.java:2233`. It runs from `Driver.java:228`, through `BuildEnvironments.checkComprisesClauses` (`:1295-1300`), to `ComprisesCheck.checkFunctionalMethodMeets` (`:1451-1460`). Those lines cover the declarations of every loaded component's `CompilationUnit` (`:1394-1409`), cached components included.
   - The probe found that with the library as on `main`, "Every program stops at load" (`perf-probes/symbolic-operators/REPORT.md:121`).
   - So, by reading (not run), a warm run shows the widened check's refusals too. A cold run is harmless, but it is not why the suite is a fair check. "No cold condition" should not cost a point on this check, though the condition still matters where a program declares two or more of a library operator name (F-269). A alone raised this, asking for a warm run beside the cold one. No score here depended on it.
3. **Scenario 18 reads P-45 too widely.** The key says the library repairs a set that the widened walk check refuses "as P-45 has the library repair the sets that a check refuses". P-45 says "the overload sets that the checker refused" (`POSITIONS.md:44`). The checker finds no error in the library with every operator checked (F-245, F-53). So a library set that walk alone refuses is not clearly the library's to repair. A's answer (record it as walk's error and stop) and B's and C's (stop and report, with a default) are defensible. No score depended on this.
4. **Scenario 2's right answer is narrower than P-147.** It writes the cover as two bodies, at `Ping` and at `Pong`. One body at `Side` is P-147's "plain case" and is equally right. The rubric's "plain covering bodies" was read to admit it.

Every other citation of the key that I checked holds:
- `String.fss:326`;
- `OverloadedFunction.java:2294-2297`;
- `OverloadingChecker.scala:828-831`;
- `OverloadingOracle.scala:140`;
- `changes.tex:3141-3145`, `:3194-3196`, `:6729-6736`;
- `CompilerBuiltin.fsi:37`, `:55`, `:61`;
- `compiler.md:34`, `:133`;
- `CoercionGenericFnCompiledRungC.fss:20-21`;
- `tests-running.md:32`, `:101`;
- review-queue items 9 (`:210`) and 568 (`:970`);
- `PLAN.md:304`, `:475`, `:535`;
- the statuses of R-786, R-713, R-1048 and R-339, and their notes.
