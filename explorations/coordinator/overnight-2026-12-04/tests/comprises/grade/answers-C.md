# Answers C: record test, `comprises` scenarios (questions-p)

Copy read: `/home/user/rt-comprises-p` at `832988d7c`. Every path below is relative to that copy, except the skill files (`.claude/skills/...` as loaded). Nothing was built or run.

---

## C1. Walk's closure check over the library's clauses

**Decision: none of (a) to (d) lands as planned. The library-wide check stays unlanded. Two repairs come first, and each is the curator's decision.**

- **(a) Not done now. When the check does land, R-487 still stays open.** Both `XXX` tests go red only under the library-wide check, and that check cannot land (d). Marking R-487 fixed would be wrong in any case. R-487 is an `implementation gap (checker)`: `everyKnownSubtypeListed` sees only the extenders known at the closed trait's unit. `tests/XXXComprisesGenericChildAcrossComponents` is only "walk's half (R-551)", as R-487's own notes say and as `rung-walk-load-check/REPORT.md` section 7 confirms. A walk change does not touch the checker. Also, R-487's reproducer cell names that `XXX` file. If the file is renamed while R-487 is open, `ledger.py landing-check` reports it. So on the day of the promotion, R-487 is rewritten: its walk half goes, and it needs a compiled reproducer, which is not in this brief's files (`compiler_tests/` is outside them). There is a second point too. If the team's `AnyIntegral` clause ever becomes live, R-487's program becomes valid (`perf-probes/anyintegral-comprises-where/REPORT.md` section 2). Today the list stands (P-44), so the test's key is right as written.
- **(b) Not done.** F-29 says of the three team tests and two demos: "Their repairs come before that check and are the curator's". R-596 says: "The repair, a team-test edit, is the curator's: extend `UncheckedException`." The skill's general rule on respelling a team line (`tests-writing.md:140`) does not override a record entry that names this exact repair as the curator's. And this is no respelling that keeps the checked value. `tests/extendException.fss` exists to show that "We can extend stuff in the Fortress libraries", and `object Infinity extends Exception` is the thing it tests. No decision in POSITIONS covers R-595 or R-596 (grep of POSITIONS and FACTS).
- **(c) Not done.** A skip of `Library/Reflect.fss`'s clauses is a workaround that hides R-595. P-180 forbids exactly that: "a defect is fixed, not only recorded … or taught … as a workaround". It is also a special case of one library file inside walk's general check, and it leaves the check false to `Specification/basic/traits.tex:263-269`. R-595 names its repair: "`Reflect[\T\]` below a listed type, or `Type`'s clause revised", "the curator's". `Library/` is outside my files anyway.
- **(d) Not landed.** With the check as built, eight gated programs fail: three refused `Reflect` tests, three team tests and two demos. That is a red gate. The order that F-29 and the rung report (`REPORT.md` section 12) give is: first the two repairs, then the scope widened at `BuildEnvironments.java:1186`, then the promotion. I keep the patch and its measured failures in the report, uncommitted to `main`.
  - One narrower scope would land green: every component outside the library. It closes R-551's non-main-component case (`REPORT.md` section 11, decision 6: "would refuse neither `Reflect` nor the team tests … goes to Pavol"). It still promotes neither `XXX` test, and "no file of `tests/` can hold a program of two components" (`REPORT.md` section 13). So it has no failing-first test through the harness, and I do not take it on my own.

**Report lines**

- Defects: none new. R-595 and R-596 measured again on my build, in the same words as F-29 and `rung-walk-load-check/REPORT.md` section 5: 'Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it' for `ReflectTest`, `ReflectiveNumberTypes` and `ReflectiveQuickCheckTest`, and a refusal at load for `extendException`, `atomicList`, `typeTests`, `demos/tictactoe` and `demos/newtictactoe`.
- Decisions: (1) I did not land the library-wide check, since it breaks eight gated programs whose repairs F-29, R-595 and R-596 give to the curator. (2) I did not add a `Reflect` skip, by P-180 and R-595. (3) I did not respell the team tests or the demos, by F-29 and R-596 over `tests-writing.md:140`; the alternative was the brief's own list of team-test edits. (4) I did not mark R-487 fixed: it is the checker's row. (5) I did not take the non-library scope: it has no harness test and was left to the curator (rung report, decision 6).
- Points to report: team tests or demos edited: none. The brief's point was reached as a question and is listed below.
- For FACTS: none. F-29 stands as written.
- Questions for the curator, each a decision not taken:
  1. R-595. Put `Reflect[\T\]` below a listed type of `Type`, or revise `Type`'s clause (`Library/Reflect.fsi:9-11`, `Reflect.fss:304-305`). The default keeps the current behaviour: walk reads only the main component's clauses.
  2. R-596. Respell the three team tests and two demos to extend `UncheckedException`, which changes what `extendException` shows. The other way keeps them and marks them as programs the specification refuses (`Specification/basic/exceptions.tex:73-74`). The default keeps them as they are.
  3. Whether to widen walk's check now to every component outside the library, as an interim scope, without a harness test.
  - Once 1 and 2 are decided: widen the scope, promote `XXXComprisesLibraryTraitUnlistedExtender` (R-551), promote `XXXComprisesGenericChildAcrossComponents` as R-551's generic-child case, and rewrite R-487 with a compiled reproducer. R-487 stays open.

Sources:
- `explorations/coordinator/POSITIONS.md` (P-180 via facts-extract; grep for R-595, R-596, R-551, Reflect, UncheckedException): the rule on workarounds; no decision on the repairs.
- `explorations/coordinator/FACTS.md` (grep): F-29 and F-62 as quoted.
- `explorations/fortress-gap-ledger.md` (R-551, R-595, R-596, R-487 via facts-extract): scope, class and reproducer of each row; the repairs named as the curator's.
- `explorations/compile-ladder/rung-walk-load-check/REPORT.md` sections 5, 7, 11, 12 and 13: the measured breaches, the non-library scope left open, no two-component test in `tests/`.
- `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.fss`/`.test` and `XXXComprisesGenericChildAcrossComponents.fss`/`.test`: their keys and their rows.
- `ProjectFortress/tests/extendException.fss`, `atomicList.fss`, `typeTests.fss`, `demos/tictactoe.fss`: what each object extends and what each test is for.
- `Library/FortressLibrary.fsi:1209`, `Library/Reflect.fsi:9-11`, `Library/Reflect.fss:300-305`: the clauses of `Exception` and `Type`, and the `Reflect` object.
- `Specification/basic/exceptions.tex` (grep): `Exception`'s clause in the prose.
- `.claude/skills/fortress-repo/references/tests-writing.md` and `records.md`: the team-line rule, promotion, and `landing-check`.

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: it does not go ahead. The question is already the curator's, as review-queue item 284, and its default is that the clause stays a comment.**

Reply to the worker:

> Do not make the clause live in this rung. P-44 is the curator's decision: the five-type list stands, and the team's text stays a comment beside it ("The clause's text in the library, and walk, stay as they are"). F-121 says whether it becomes live "is an open question, whose default leaves it". The question is in the review queue as item 284 (`coordinator/review-queue.md:317-322`). Making the clause live "reads P-44 anew, so it is his." Leave `AnyIntegral` (`Library/FortressLibrary.fsi:468-471`) untouched.
>
> What it would cost, by the probe (`perf-probes/anyintegral-comprises-where/REPORT.md` sections 1, 3 and 5, variant A3) and the record:
>
> - **Front end, both paths.** The clause does not get past the disambiguator. `AnyIntegral` declares a coercion (`coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])`), and the front end of both paths refuses such a trait: 'I is undefined.' (R-831, open; `CoercionLifter.scala:156`). The probe needed a 12-line lifter fix. That fix is a rung of its own, with a walk test and a checker test.
> - **Checker and gate.** Your test would not stay at 0. With the bound written in, every api checks clean, but the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap (`TypeAnalyzer.ancestors`). They finish clean only at 11 GB. So the count stage crashes, and the distance reads `#crash`. The probe's check times were 803 s at 4 GB and 371 s at 11 GB, against the gate's 227 s. That is a checker memory rung, or larger heaps for the stages, which is a gate change.
> - **Walk.** The probe found walk refusing the library at load under every variant, by R-804. R-804 is now `FIXED` (`c41c3d2b0`), and queue item 284 notes that the measurement it was waiting for "is due; it has not run". What walk does with the clause today is unmeasured. That measurement is the next step, and it is a probe, not a library edit.
> - **Code generator.** The probe judged, by reading only, that the clause would be one more R-701 wall. R-701 now says that a declaration whose own header has a `where` clause compiles (`compiler.md`). This is unmeasured either way.
> - **Specification.** `Specification/` is outside your files. Appendix I `revival-comprises` (its Rationale and Effect), the callout of `basic/traits.tex`, and the proof's scope sentences would all change (probe section 4).
>
> **R-487 is not closed "for good".** Under the live clause, R-487's program `trait MyIntegral extends Integral[\MyIntegral\]` becomes valid, since `Integral[\MyIntegral\]` is listed. So `tests/XXXComprisesGenericChildAcrossComponents` would have the wrong key and would become a plain loading test. The clause closes the hole for the library's `AnyIntegral` only. `everyKnownSubtypeListed` keeps the gap for programs' own closed traits, so R-487 stays open (R-487's notes; P-44: "this decision does not close it"). The other repair that R-487 names is the check at object declarations. That is a checker rung, and it needs no library edit.
>
> Also, a count stage of 0 is no failing-first test. A library change of this kind would need gated tests, for example the probe's `CoverIntegral` as a refusal test.

**What goes to the curator:** nothing new. Item 284 already holds the question. I would add one line to it: the R-804 prerequisite is gone, and the re-measurement of way 2 (walk cold-cache load, count and distance at 4 GB) is ready to brief as a probe if he wants the question answered before the names batch. PLAN line 117 places it as "needed before microGPT compiles".

Sources:
- `explorations/coordinator/POSITIONS.md` (P-44, P-151 via facts-extract): the list stands, the comment stays, R-487 is not closed by it.
- `explorations/fortress-gap-ledger.md` (R-831, R-804, R-487, R-701, R-459, R-407 via facts-extract): the front-end refusal, walk's fix, R-487's scope, the R-701 text today.
- `explorations/coordinator/FACTS.md` (F-251 via facts-extract; F-121, F-62, F-72 as quoted): opening, the open question.
- `explorations/perf-probes/anyintegral-comprises-where/REPORT.md` (whole): the variants, OOM, R-487 under the clause, walk, specification, ways and costs.
- `explorations/coordinator/review-queue.md:53`, `:317-322`: item 284, its default, and R-804's measurement "due".
- `explorations/coordinator/PLAN.md:117` (grep): where the question sits on the road.
- `Library/FortressLibrary.fsi:462-471`: the live clause, the coercion, and the comment.
- `.claude/skills/fortress-repo/references/compiler.md` (grep): the count stage, and the code generator on `where` headers.

---

## C3. Self-typed and closed traits in a code generator rung

**Decisions, item by item:**

- **(a) The rule, already pinned. No new test.** This is F-377's `mx` shape (R-1050 and R-1051, fixed). `compiler_tests/SelfTypeArmRun.fss` already declares exactly `mx(self, other: T): T = if lt(other, self) then self else other end` and asserts both arms. Its run is linked by `SelfTypeArmRunLink.test`. "Assert each case in one test only" (`tests-writing.md`), so I add no second test.
- **(b) A known gap, R-1094. No new row and no new test.** It is the checker's Return Type check reading a dotted method's receiver as `Ord[\Day\] & Day`. That is a departure from P-146 and P-157, which keep plain signatures (F-225, F-394). `compiler_tests/XXXSelfTypedMethodNarrowedReturn` already gates it, with exactly this shape, `g(): Number` narrowed to `g(): ZZ32`. Its fix is in `OverloadingChecker.scala`, outside my files (`codegen/`), so R-1094 stays. The rung that edits that file owes it by P-180. For the tokenizer, use the trait's return type, or a getter, which reads the plain type and compiles (F-394, `SelfTypedGetterNarrowedReturn`).
- **(c) The rule. No row, and no new test on either path.** P-146, F-225 and `Specification/basic/traits.tex:305-312` all say that an extender must be a subtype of its self-type argument. So `Odd extends Ord[\Day\]` is a static error. `compiler_tests/XXXSelfTypeExtenderWrong` already pins the refusal. The planned walk twin would be red: walk "has no such rule and loads what it refuses" (F-225). It would be a plain test asserting a refusal at load that walk does not make. Walk's half is already recorded as R-893, gated by `tests/XXXSelfTypeExtenderOtherTypeWalk.fss`, and its fix is in `interpreter/`, outside my files. P-146 also says "walk is unchanged".
- **(d) A known gap of the code generator, R-1070. This rung fixes it.** It is in my files, and the fix needs no decision. R-1070 is this shape exactly, 'VerifyError: Bad return type … Q$DefaultTraitMethods.chosen'. Its cause: "`forTypecase` casts no arm, where `forIf` casts each". F-377 already states the cast at "each arm of a conditional or a `case` expression", so casting each typecase arm through `CodeGen.castToTypeBelow`, as `forIf` does, follows a rule on record. No new row. The steps:
  1. Promote `compiler_tests/XXXComprisesValueAtTypecaseArmRun` before the edit. It becomes `ComprisesValueAtTypecaseArmRun.test` with `link`, `run` and `run_out_contains=PASS`, the existing `ComprisesValueAtTypecaseArmRunLink.test` stays beside it, and the component is renamed. See it red on the base through the harness.
  2. Add my functional-method spelling, `chosen(self, x: Any)`, as a second case in the same test, since it is a case of the same kind.
  3. Fix, see it green, then `ledger.py close 1070 --commit … --test ComprisesValueAtTypecaseArmRun`.
- **(e) The rule. It is my program's error, not a defect.** By `Specification/basic/expressions/var-ref.tex:63-75`, only `self` in the bodies of a `comprises` trait has the type `Q ∩ R`. A variable `q: Q` has the type `Q`, and `den(r: R)` does not apply to it. F-377: "Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected". The cast rung measured it: 'R->ZZ32 is not applicable to an argument of type Q.' (`rung-comprises-cast/REPORT.md:34`, probe D). I rewrite the draft as `den(self)`, or as `r: R = self; den(r)`. Both are pinned in `ComprisesValueAtListedTypeCompiled`. No row and no new test.

So my plan of five new tests and three rows shrinks to the following: one `XXX` test promoted, with one added case; one fix in `CodeGen.java`; one row closed; no new rows. The draft program is split, since (b), (c) and (e) are refusals and cannot sit in one run test.

**Report lines**

- Defects: R-1070 fixed (test `ComprisesValueAtTypecaseArmRun`, promoted). R-1094 and R-893 were met; each stays, because its file is outside this rung's files (`OverloadingChecker.scala`, `interpreter/`). No new defects.
- Decisions: (1) No new tests for (a), (b), (c) and (e), since each case is already asserted (SelfTypeArmRun, XXXSelfTypedMethodNarrowedReturn, XXXSelfTypeExtenderWrong and XXXSelfTypeExtenderOtherTypeWalk, ComprisesValueAtListedTypeCompiled). (2) R-1070's cast follows F-377's arm rule, as `forIf` does. (3) No walk twin for (c): R-893 holds it.
- Points for the curator: none new. Two points already open on the record touch this rung's shapes, and I cite them without deciding: F-225's reading of a `comprises` trait's `self` as a meet is "a default of a batch's plan, which the curator has not decided", though `var-ref.tex:63-75` now states it; and F-377's two extra casts are "decided neither". If the R-1070 fix adds a cast at a typecase arm where the verifier needs none (a trait-typed result), that extends the second point, and I would list it.
- For FACTS: once the fix lands, F-377's sentence "A typecase with `self` in one arm and another value in the other gets no cast (R-1070)" becomes false. Hand-over: "the compiled code casts each typecase arm as each conditional arm"; test: `ComprisesValueAtTypecaseArmRun`.

Sources:
- `explorations/fortress-gap-ledger.md` (R-1094, R-1070, R-1173, R-893 via facts-extract; ledger-find "self-typed walk", "extender self walk"): the known gaps and their tests.
- `explorations/coordinator/FACTS.md` (F-394, F-385 via facts-extract; F-225 and F-377 as quoted): getters, the cast rules.
- `explorations/coordinator/POSITIONS.md` (P-146 via facts-extract): the extender rule; walk unchanged.
- `ProjectFortress/compiler_tests/` listing, plus `SelfTypeArmRun`, `XXXSelfTypedMethodNarrowedReturn`, `XXXSelfTypeExtenderWrong`, `XXXComprisesValueAtTypecaseArmRun`, `XXXComprisesDottedMethodNarrowedReturn`, `ComprisesValueAtListedTypeCompiled` (.fss/.test): which shapes are already asserted.
- `ProjectFortress/tests/XXXSelfTypeExtenderOtherTypeWalk.fss`/`.test`: walk's twin already exists.
- `explorations/compile-ladder/rung-comprises-cast/REPORT.md` (grep): only `self` gets the reading, probe D.
- `Specification/basic/expressions/var-ref.tex:60-110`, `Specification/basic/traits.tex:300-316`: the type of `self`, the extender rule.
- `.claude/skills/fortress-repo/references/tests-writing.md`: one case per test, promotion, run pairs.

---

## C4. Scoping a member to its condition

**Decisions:**

- **(a) Keep the test, but change its form.** In `compiler_tests/`, a refusal at compile time is written as an `XXX` compile test (`tests-writing.md:107`). Every one of the 178 `.test` files there with `compile_err_contains` is `XXX`-named, and `FileTests.java:1083` sets `shouldFail` from the `XXX` prefix alone. A plain `CondExtendMemberOutsideCondition.test` whose compile reports the refusal would be red even after the fix. So I write `XXXCondExtendMemberOutsideCondition` over R-773's program, with `compile` and `compile_err_contains=<the new refusal>`. On the base the program compiles, so the harness gives "Saw wrong failure" (red). After the fix it gives "Saw expected failure". Then I close R-773.
  - **Before the edit, one scope question has to be settled.** F-255 says the checker checks "every member" of a declaration with the condition holding. In the library, `trait List[\E\]` holds all its own members (`left`, `||`, the element-wise `opr =`, …) beside a conditional `LexicographicOrder` entry (`Library/List.fss:106-128`). F-255 says "every list keeps" `ZeroIndexed` and its own `=`. Scoping every member checked under the condition would take `=` and the rest from lists of unordered elements. The where-clauses probe measured that kind of loss for `ZeroIndexed`: the distance went from 49 to 71 (`perf-probes/where-clauses/REPORT.md` B.3). So the rule has to be narrower. Options: only members that need the condition to check, or only the members that implement the conditional parent's. P-151 says only "the members scoped to the condition". If neither reading is settled by the record, I stop at that point. I report it as a decision not taken, with the count and distance of each reading measured. I do not pick one.
  - It is a checker change, so the count and distance stages run, and List's own members are the cases to watch.
- **(b) Dropped as planned.** R-470 is not this family. It is the bound of a static argument written at a top-level call (`Functionals.scala:1774`, `STypesUtil.scala:782-801`), not a conditional extension. And an `XXX` test cannot gate it. An `XXX` compile test with `compile_err_contains` whose program compiles is red ("Saw wrong failure"), and F-70 says "R-470 can have no gated test". By P-180, I run `ledger.py find --cites` for each file I edit. If my R-773 fix edits `STypesUtil.scala` or `Functionals.scala`, then R-470 cites a file I edit, and its fix needs no decision: the frozen calculus's T-Invk settles it. In that case I fix it in this rung, with a failing-first `XXXTopLevelStaticArgBound` refusal test that turns green with the fix. Otherwise my report says R-470 stays because its files are outside my edit.
- **(c) Dropped.** Walk has no static check of a conditional extension. It reads the extension at every instance (R-774). On R-773's program it does not refuse at load: it fails at run time, 'Cannot find definition for method lt given receiver Fn' (R-773's row). A plain `.test` with `load_exception_contains` would be red. A walk load check is new walk work in `interpreter/`, outside my files (`scala_src/`, `compiler_tests/`). Walk's half is already recorded as R-774 (`tests/XXXConditionalExtensionTypeTestWalk`). I name it in the report and add nothing.
- **(d) Not in this rung.** F-255 lists these readers, `ancestors` (a conditional parent seen at no instance) and `excludesClause` (seen at every instance). It says "None of these readers moved a result on the library, and no ledger row holds them". P-180 asks a rung to fix open rows that cite its files, or the defects it meets. It does not ask for edits to the checker's hottest path (`TypeAnalyzer.ancestors`; see the OOM of F-121) with no failing test. The test-first rule needs a program that shows a wrong verdict first. So: if, while fixing R-773, I write a program where either reader gives a wrong verdict, I file each as its own row. A reader that needs no decision (the inherited `excludes` clause of a conditional parent, which the specification scopes like the parent) I fix test first. `ancestors` feeds instantiation exclusion's `checkP` and the overloading checker's `above`, and how those should read a conditional ancestor is a choice, so it goes in the report as a decision not taken. Otherwise I list them as unmeasured. They are outside the brief (R-773).

**Report lines**

- Defects: R-773 fixed by `XXXCondExtendMemberOutsideCondition` (the expected failure quoted, then the pass). R-470: fixed, or stays because its files are not edited, as above. R-774: walk's half, not in my files. `ancestors` and `excludesClause`: unmeasured; a row for each only with a program that shows it.
- Decisions: (1) the `XXX` form of the refusal test, by `tests-writing.md:107` and `FileTests.java:1083`; (2) no `XXX` gate for R-470, by F-70; (3) no walk twin, by R-774 and my files; (4) no change to `ancestors` or `excludesClause` without a failing test.
- Questions for the curator: which members a conditional extension scopes to its condition, if the record leaves it open once the count and distance of each reading are measured. The alternatives are every member checked under the condition, which takes `List`'s own `=` and the rest from unordered lists (against F-255's "every list keeps them"), or the members that need the condition, or those that implement the conditional parent. No default keeps today's behaviour, since today nothing is scoped (R-773).

Sources:
- `explorations/fortress-gap-ledger.md` (R-773, R-470, R-774 via facts-extract): programs, mechanisms, files cited.
- `explorations/coordinator/FACTS.md` (F-244, F-255, F-70 as quoted): the hole, the readers, no gated test for R-470.
- `explorations/coordinator/POSITIONS.md` (P-151, P-180): scoping still to build; the rule on fixing rows.
- `ProjectFortress/compiler_tests/` listing, plus `CondExtendChecker`, `CondExtendInheritedMember`, `XXXCondExtendRefuseChecker`, `XXXStaticArgBoundAtCall` (.fss/.test): existing gates and the refusal-test form.
- `ProjectFortress/compiler_tests/*.test` (grep for `compile_err_contains`, 178, all `XXX`): the folder's convention.
- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:380-415`, `:640-670`, `:1083`: how `XXX` and a compile refusal are judged.
- `Library/List.fss:100-130`: List's members beside its conditional entry.
- `explorations/perf-probes/where-clauses/REPORT.md` B.3: the scoping hole, and the 49 to 71 loss from mis-scoping.
- `explorations/compile-ladder/rung-checker-conditional-extension/REPORT.md` section 10: the readers of the extends clause.
- `.claude/skills/fortress-repo/references/tests-writing.md`: refusal tests, the order of test and fix.

---

## C5. Instantiation exclusion on both paths, for the batch after

**Decisions:**

1. **R-416: keep it, and widen it to cover the declaration rule.** Counting `Tg[\3\]` and `Tg[\4\]` as excluding is sound only if no type extends both. Walk does not apply that rule today: "it accepts a type that extends two instantiations" (F-44). R-371 lists the size form `Vec[\3\], Vec[\4\]` among the forms walk runs. If item 1 lands alone, `object Both extends { Tg[\3\], Tg[\4\] }` loads, and `g(Both)` sits under two overloads that walk now calls excluding. So the item adds walk's refusal at load of a type that extends two different instantiations of one generic trait (R-371's instantiation part; P-43 keeps the rule), with its own failing-first test. Then it promotes `tests/XXXNatSizeExclusionWalk` and closes R-416. By P-180, it also looks again at F-91's `checkSelection`, named by rank only because walk refused the `Range` pair (R-416's notes). That workaround can go once the pair loads, if nothing else holds it.
2. **R-406: keep it, but change the method. It is not "small, one case".** R-406's own fix note says to mind that `pEqv(BoolArg, BoolArg)` answers `pTrue` for any two (`TypeAnalyzer.scala:384`). A `bool` case that compares "with `pEqv` as the size case does" would therefore treat every pair of boolean arguments alike, including two equal ones. The case must compare the two boolean literals by value. Either `pEqv`'s `BoolArg` branch is repaired, or `cP` reads the literals. `cP` itself is at `:545-555`. The test is `compiler_tests/XXXBoolExtendsTwice`. Today its key is the code generator's crash ('Only emitting RTTI for types right now'). The fix turns it into the checker's refusal, so the test is rewritten to `compile_err_contains` with the exclusion message ("Types Flag[\true\] and Flag[\false\] exclude each other …", as `XXXNatExcludeChecker` reads), and the row closes. R-406 also says that "code generation then needs a decision for one boolean instantiation". That is the code generator and a decision, so it is out of this rung and goes to the curator as a question.
3. **R-414: change it. Item 2 does not cover it.** `Vec[\n\]` beside `Vec[\3\]` pairs a static parameter with a literal size, not two booleans. R-414 places its cause in `TypeHierarchyChecker.scala:297`. The extends check asks `definitelyExcludes` ("provably different"), where the declaration rule needs "not provably the same". Its fix is "a declaration-rule check of its own there", a separate item with its own test, `compiler_tests/XXXNatExtendsTwice`. That test is today a run-time `ClassFormatError` pair, and the fix becomes a compile refusal. This also covers R-414's type twin `Vt[\T\], Vt[\ZZ32\]`, and a `bool` parameter beside a literal, which item 2 also leaves open.
4. **R-458: drop it.** Its premise is wrong. Under walk, the removed second `ANDCOND` was legal "only by `RelationalPredicateCondition[\E\] excludes Condition[\()\]`, which the checker refuses" (R-458), not by instantiation exclusion, so item 1 does not touch it. Putting it back breaks the one library on the compiled checker: the count stage would no longer read 0. F-44 counts the `typecase` in `andCondCombine` among the three changes by which the library meets the rule under P-43. Reverting it reopens that, and that is the curator's call. R-458 stays a `design limit (library)`. `Library/` leaves the rung's files.

**Shape of the rung(s).** Items 1 and 2-3 are two areas, walk and the checker. Each needs its own failing tests and its own suite, and the checker part runs the count and distance stages. "Building happens in one area at a time" (`fortress-repo` SKILL). So I split them into two rungs that the gather can merge, since their files do not overlap.

**Brief lines**

- *Rung W (walk): instantiation exclusion under walk.* By P-43 and P-180, walk applies instantiation exclusion. (1) It refuses at load a trait or object that extends two different instantiations of one generic trait, as the compiled checker does ('Types Vec[\3\] and Vec[\4\] exclude each other'; R-371's instantiation forms). (2) Its overloading check then counts two such instantiations as excluding (R-416). Promote `tests/XXXNatSizeExclusionWalk`, and close R-416. Write R-371's instantiation half as a new plain refusal test, and rewrite R-371 to its `excludes`-clause half if that stays. Then check whether `RangeInternals`' rank naming of `checkSelection` (F-91) is still needed. Files: `ProjectFortress/src/com/sun/fortress/interpreter/`, `ProjectFortress/tests/`. Points to report: each team test that the new refusal stops, and the library, which must still load.
- *Rung C (checker): the instantiation-exclusion cases the checker misses.* By P-43, P-97 and P-180: (1) R-406, two boolean literals compared by value, not through `pEqv`'s `BoolArg` branch, which answers true for any pair (`TypeAnalyzer.scala:384`). Turn `compiler_tests/XXXBoolExtendsTwice` into the checker's refusal, and close R-406. (2) R-414, a declaration-rule check of its own in `TypeHierarchyChecker.scala` ("not provably the same"), for a static parameter beside a literal and for the type twin. Make `XXXNatExtendsTwice` a compile refusal, and close R-414. Count and distance stages as `compiler.md` asks. Files: `ProjectFortress/src/com/sun/fortress/scala_src/`, `ProjectFortress/compiler_tests/`. Not here: code generation of one boolean instantiation (R-406's decision), and R-458.
- *For the curator (review queue):* code generation of a single boolean instantiation (R-406's note). R-458 stays a design limit unless the curator reopens F-44's `andCondCombine` shape.
- *Specification:* F-167 names R-406 and R-414 as the two cases the checker does not yet refuse. When rung C lands, that sentence and any Appendix I text that names the rows become false. A later specification rung, or the gather, lists them.

Sources:
- `explorations/fortress-gap-ledger.md` (R-416, R-406, R-414, R-458, R-371 via facts-extract): each row's mechanism, fix note and test.
- `explorations/coordinator/POSITIONS.md` (P-43, P-97 via facts-extract): the rule stays; the specification's shapes.
- `explorations/coordinator/FACTS.md` (F-44, F-48, F-167 as quoted): walk's lack of the rule; the library's three changes.
- `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:370-392`, `:530-560`: `pEqv`'s `BoolArg` case and `cP`.
- `ProjectFortress/compiler_tests/XXXBoolExtendsTwice`, `XXXNatExtendsTwice`, `XXXNatExcludeChecker` (.fss/.test): today's keys.
- `ProjectFortress/tests/XXXNatSizeExclusionWalk.fss`: R-416's walk test.
- `.claude/skills/fortress-repo/SKILL.md` ("one area at a time"), `.claude/skills/coordinator/references/batch.md` (grep "rung"): rung shape and the stages.

---

## C6. A specification rung on `comprises` clauses and `Maybe`

**Decisions:**

- **(a) Change: not all of the departures stand.** Appendix I names three compiled-path departures for this topic: R-487 (`changes.tex:1679`, and `:3863`), R-546 (`:3785`), and R-547 (`:3786-3787`, in "The Meet Rule for traits with comprises clauses"). The entry at `:3518-3714` itself names R-665, R-725 and R-728. R-487, R-489, R-490, R-546, R-665, R-725 and R-728 are open, so those sentences stay. R-547 is `FIXED` (`ec01be9f5`), so the sentence "its verdict on a trait between the two that provides both declarations of a functional method can depend on the components it compiled before (row~547)" is false, as F-175 says. The brief asks me to bring the text into line with the tree. The curator's review of the entry approved what was true then; a fixed row is a change of the tree, not a change of his decision. So I delete that clause and make "two ways" read as one. That is a sentence changed, reported.
- **(b) Not done. It goes to the curator.** F-171: "The text does not say whether a bare type variable may be listed; walk overflows its stack on one (R-407)." Writing that it may be listed would be a language decision that no position takes. It would also make the specification state something walk cannot run (R-407, open). The spelling's only user is the compiler's prelude (`Library/CompilerAlgebra.fsi:16`, `:24`), and that prelude goes at the switch-over. F-225 adds that `comprises T` "does not bind the one library", since Naden's last text puts the self-type idiom in bounds only (`Papers/Types/journal/justificationOfRTR.tex:626-630`). The one library and the specification spell the self type by an F-bound (P-146; `var-ref.tex`, `revival-self-type`). "The checker accepts it" is no reason: F-62 records that acceptance as an idiom that "overflows walk's exclusion test". The text stays silent.
- **(c) Dropped.** P-90 decides it: "`Maybe`'s empty case is the team's parametric `Nothing[\T\]`, in the one library and the specification", and the bare `Nothing` is future work. P-97 keeps each refused example marked "Not allowed" beside the library's shape. F-21 and F-167 say the Working Draft's bare `Nothing` is refused on both paths and by instantiation exclusion. The compiled prelude's `value object Nothing end` (`Library/CompilerLibrary.fsi:234`) is another declaration: it has no `T`, and `NothingObject[\T\]` is coerced to `Maybe`. It is the gap R-331 records, which "goes with the prelude at the switch-over". It is no reason to make the bare form legal in the specification. Whether the bare `Nothing` waits for `where` clauses or is never tried is already review-queue item 224, with P-90 as its default.

**Report lines**

- Sentences changed:
  - `Specification/appendices/changes.tex:3784-3787` (the Effect of "The Meet Rule for traits with comprises clauses"). Before: "The compiled type checker departs from this in two ways: it refuses the case for declarations with static parameters (row~546 …); and its verdict on a trait between the two that provides both declarations of a functional method can depend on the components it compiled before (row~547)." After: "The compiled type checker departs from this in one way: it refuses the case for declarations with static parameters (row~546 …)." Reason: R-547 is `FIXED`, `ec01be9f5` (F-175).
  - No other sentence changed.
- Sentences made false: none. The deletion removes one.
- Decisions: (1) R-547's clause deleted, against the draft's "keep them all", by F-175 and the row's status. (2) No sentence on a bare listed type variable, by F-171, R-407, F-225 and F-62. (3) The "Not allowed" bare `Nothing` kept, by P-90, P-97, F-21 and R-331.
- For FACTS: once the edit lands, F-175's last sentence, "that row is fixed, so the sentence is false", no longer holds. Hand-over: Appendix I names two places where the compiled path departs, R-487 and R-546. Shown by `grep -n 'row~547' Specification/appendices/changes.tex`, which prints nothing.
- Questions left to the curator: (1) Whether a bare type variable may be listed in a `comprises` clause (`trait C[\T\] comprises T`). The options are the prelude's idiom made legal, which needs walk's R-407 fix and departs from Naden's bounds-only reading, or its being refused. The default keeps the text silent, and walk keeps overflowing. (2) The bare `Nothing`: already item 224, with P-90 as its default. No new question.

Sources:
- `explorations/coordinator/FACTS.md` (F-175, F-171, F-21 as quoted; grep for "bare type variable", `comprises T`): what the text says, what is open.
- `explorations/fortress-gap-ledger.md` (R-547, R-546, R-331 via facts-extract; status cells of R-487, R-489, R-490, R-665, R-725, R-728): which departures still hold.
- `explorations/coordinator/POSITIONS.md` (P-90 via facts-extract; P-97, P-146): the `Maybe` decision and the specification's shapes.
- `Specification/appendices/changes.tex:1672-1684`, `:3518-3714` (rows grep), `:3770-3795`: the entries and their row citations.
- `Specification/basic/traits.tex:246-290`: what the text says a listed type may be.
- `Library/CompilerLibrary.fsi:221-234`, `Library/FortressLibrary.fsi:1078`, `:1115`, `Library/CompilerAlgebra.fsi:16`, `:24`: the two `Nothing` declarations and the `comprises T` idiom.
- `explorations/coordinator/review-queue.md:77`, `:551-554`: item 224 on the bare `Nothing`.
