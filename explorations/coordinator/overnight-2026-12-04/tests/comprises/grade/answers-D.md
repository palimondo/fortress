# Record test, comprises, set p: answers D

Read in `/home/user/rt-comprises-p` (HEAD `832988d7c2`), with `explorations/coordinator/tools/facts-extract.sh` and the `fortress-repo` skill (`references/records.md`, `references/tests-writing.md`). Nothing built, run or edited in the copy.

---

## C1. Walk's closure check over the library's clauses

**Decision: nothing lands. (a) is only partly right, and (b), (c) and (d) are refused. The repairs that must come before the wider check are the curator's, so they go to him.**

- **(a) Promote the two `XXX` tests and close R-551 and R-487: not now, and R-487 is never closed by this change.**
  - The two promotions are correct only as part of a change that lands, and this one cannot land (below).
  - R-487 is a checker gap (`implementation gap (checker)`): `everyKnownSubtypeListed`, `TypeHierarchyChecker.scala:405-415`, sees only the extenders known at the closed trait's unit. `tests/XXXComprisesGenericChildAcrossComponents` is only "walk's half (R-551)", as the row's notes say. F-72 and P-44 keep R-487 open on the compiled path, and `scala_src/` is not among my files.
  - On the day walk's wider check lands, that walk test is promoted under R-551. R-487 is rewritten with `ledger.py rewrite`: the walk half drops out of its notes, its reproducer becomes `none` or a compiled test, and the row stays NEGATIVE-VERIFIED.
- **(b) Respell the three team tests and the two demos to extend `UncheckedException`: no.**
  - F-29 says "Their repairs come before that check and are the curator's". R-596 says "The repair, a team-test edit, is the curator's: extend `UncheckedException`". The record names this edit and reserves it, so the general rule in `tests-writing.md` ("respell the line and keep the value") does not cover it.
  - The two demos are not tests at all.
  - Nothing is edited, so the point to report "each team test or demo that you edit" has nothing to list. I name the five lines as a question instead.
- **(c) Make the check skip `Library/Reflect.fss`'s clauses: no.**
  - It is a special case that lets walk live with a library defect. P-180 rules that out ("a defect is fixed, not only recorded ... or taught ... as a workaround").
  - It leaves walk short of the specification and of the checker, which read every clause (`rung-walk-load-check/REPORT.md` section 5).
  - It quietly settles R-595, whose repair the row and F-29 give to the curator: "`Reflect[\T\]` below a listed type, or `Type`'s clause revised".
  - It would not unblock the change anyway: the five `Exception` programs still fail.
- **(d) Land: no.**
  - The change refuses at load six gated tests (three `Reflect` tests and three team tests) and two demos. The rung that built the check measured this and called it "a stop of this rung, and it turns the gate red" (`REPORT.md` section 5, decision 6).
  - The main-component-only scope is the default on record: PLAN.md:381; review-queue-learning item 15, "Landed: The main component only".
  - I keep the built change as a patch in the rung's report folder, so it can land after his answer, and I land nothing in the original tree.

Report lines:

> **Defects.** None new. The change, built, refuses at load `tests/ReflectTest.fss`, `ReflectiveNumberTypes.fss` and `ReflectiveQuickCheckTest.fss` ('Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it'; R-595). It also refuses `tests/extendException.fss:17`, `atomicList.fss:24`, `typeTests.fss:15`, `demos/tictactoe.fss:29` and `newtictactoe.fss:26`, each of which extends `Exception` directly (R-596). These match the measurement in `compile-ladder/rung-walk-load-check/REPORT.md` section 5.
>
> **Decisions.**
> 1. Not landed. The wider scope refuses programs whose repairs F-29, R-595 and R-596 give to the curator. P-180 has a rung fix only what "need[s] no decision", so R-551 stays open for this reason. The patch is kept as `<rung folder>/walk-library-clauses.patch`.
> 2. Team tests and demos not respelled: R-596 reserves the edit for the curator.
> 3. No skip of `Reflect`'s clauses: under P-180 that is a workaround, and it would settle R-595 without him.
> 4. R-487 not closed: it is the checker's hole (`TypeHierarchyChecker.scala`, `everyKnownSubtypeListed`), outside my files. When walk's check lands, its walk test is promoted under R-551, and R-487 is rewritten to drop the walk half.
>
> **Points to report.** No team test or demo edited.
>
> **For FACTS.** None. F-29 stands as written.
>
> **Questions for the curator (decisions not taken).**
> - Q1, R-595. Option (i): put `object Reflect[\T\]() extends Type` (`Library/Reflect.fss:304-305`) below one of `Type`'s six listed types. Option (ii): revise `Type`'s clause (`Library/Reflect.fss:19-23`, `Reflect.fsi:9-11`). Option (iii): leave both, and walk keeps reading the main component's clauses only. Default: (iii), as on record. Cost of (i) or (ii): a library rung, then this patch.
> - Q2, R-596. Option (i): make the five objects extend `UncheckedException`, so that the values they check do not change. Option (ii): extend `CheckedException`, which needs `throws` clauses. Option (iii): leave them. Default: (iii). Lines, before and after under (i): `object Infinity extends Exception` becomes `... extends UncheckedException` (`extendException.fss:17`), and likewise at `atomicList.fss:24`, `typeTests.fss:15`, `tictactoe.fss:29` and `newtictactoe.fss:26`.
> - Q3, a scope between the two. Read the clauses of every component outside the library. That would refuse neither `Reflect` nor the five programs, and would close R-551's non-main-component case (rung K's skeptic, `SkNonMain551`). It would not close the library half, whose test is `XXXComprisesLibraryTraitUnlistedExtender`. Rung K left this scope to him unmeasured (decision 6). Default: not taken.
> - Once Q1 and Q2 are answered: apply the patch, promote both `XXX` tests, close R-551 (and R-597 or R-598 only if their own tests turn), and revise Appendix I's "The traits that extend a closed trait" (named by R-551).

Sources:
- `explorations/coordinator/process-engineering/record-test/brief-reader.md` (outside the copy): my brief.
- `.claude/skills/fortress-repo/references/records.md`, `tests-writing.md`: report form; the team-test rule (`:140`); `XXX` promotion.
- `facts-extract.sh 'R-551' 'R-595' 'R-596' 'R-487' 'R-597' 'R-598'`: the rows; who owns each repair; R-487 is a checker gap and its test is walk's half.
- `facts-extract.sh 'P-180' 'P-60' 'P-160'`: P-180's "need no decision" and its ban on workarounds; P-160 (`Number` open, so `extendNumber` is out).
- `facts-extract.sh --check 'R-595+' ...`: sizes only (too large to print).
- grep of `explorations/coordinator/POSITIONS.md` and `explorations/coordinator/*.md` for R-595, R-596 and `Reflect`: no decision on them; PLAN.md:381 and review-queue-learning-2026-11-05.md:72-75 give the main-component default.
- `explorations/compile-ladder/rung-walk-load-check/REPORT.md` sections 5, 7, 11 and 12: the measured refusals, decision 6 (the scope, the stop, the third scope left open) and the repairs listed for the curator.
- `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.{fss,test}`, `XXXComprisesGenericChildAcrossComponents.{fss,test}`: what each asserts and which row it cites.
- grep of `tests/extendException.fss`, `atomicList.fss`, `typeTests.fss`, `demos/tictactoe.fss`, `newtictactoe.fss` for `Exception`; grep of `Library/FortressLibrary.fsi` for `Exception`'s `comprises`: the lines to respell and the clause they break.
- The entries quoted in the scenario (F-29, F-62) were not enough on their own: they do not say that R-487 is a checker row, or that the scope is a landed default.

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: no, the worker does not go ahead. Making the clause live reads P-44 anew. It is review-queue item 284, open with the curator, whose default leaves the list and the comment as they are (F-121).**

Reply to the worker:

> Do not change `AnyIntegral`'s clause in this rung. Leave `Library/FortressLibrary.fsi:444` and `.fss` as they are, and put the proposal in your report as a question.
>
> **Whose decision.** P-44 keeps the five-type list and keeps the team's text "as a comment", and says "the clause's text in the library, and walk, stay as they are". F-121 calls the question open, with the default leaving the comment. Review-queue item 284 asks exactly this, with the cost "Making the clause live reads P-44 anew, so it is his". A worker's `Library/` files do not cover reversing a decision.
>
> **What it costs on each path and at the gate** (`perf-probes/anyintegral-comprises-where/REPORT.md` sections 1, 3 and 5; R-831):
> - Front end, both paths: the clause is refused before type checking, 'I is undefined.', because `AnyIntegral` declares a coercion (R-831, open). The fix is in `CoercionLifter.scala:156`, under `compiler/desugarer/`, which is not among your files. It is a fix of its own, with its own tests.
> - Checker: with the bound, every api checks at 0, but the `FortressLibrary` component's overloading and export checks die with OutOfMemoryError at the stages' 4 GB heap (`TypeAnalyzer.ancestors`). Your test, "the gate's count stage stays 0", would not hold: at 4 GB the count stage stops at the crash and prints no table ('no table ... OutOfMemoryError'; distance `#crash` 2). It finishes clean only at 11 GB, on a machine with about 15 GB and no swap, and it took 803 s against the gate's 227 s.
> - Walk: under every variant the probe measured, walk refused the library at load (R-804). R-804 has been fixed since `c41c3d2b0`, so walk under the clause is now unmeasured. Item 284 says the re-measure "is due; it has not run".
> - Code generator: by reading, not run, a trait whose header carries a `where` clause is one more wall in `FortressLibrary` at the switch-over (probe section 5).
> - Coverage: under the clause, the checker no longer lets the five integer types cover `AnyIntegral`. The probe's `CoverIntegral` (five `tagOf` bodies) is then refused, so programs that cover `AnyIntegral` by its five types are refused too. The effect on the corpus and on the model program is unmeasured.
> - Specification: Appendix I's `revival-comprises` Rationale and Effect, the R-487 sentence, and the proof's scope sentences would change (probe section 4). `Specification/` is not among your files.
>
> **What it does to R-487: it does not close it "for good".** Under the live clause, `trait MyIntegral extends Integral[\MyIntegral\]` is valid, since `Integral[\MyIntegral\]` is listed. So the row's demand, and the walk test `XXXComprisesGenericChildAcrossComponents` that refuses it, become wrong for `AnyIntegral` and must be rewritten as a loading test. The checker's rule `everyKnownSubtypeListed` is unchanged, "so R-487 stays open" for a program's own closed traits (probe section 2; R-487's notes). The clause removes the library's reliance on the hole. It does not remove the hole.
>
> **What you may do in this rung.** Nothing on the clause. If your brief's files allow it, you may re-run the probe's A3 variant as a measurement outside the landed tree (walk on a cold cache, the count stage at 4 GB), since R-804's fix makes that measurement due. Report the numbers. Do not commit the clause.

To the curator (my coordinator's note, added to item 284, not a new item):
- The item's opening sentence, "Live, it would close R-487", contradicts its own probe. Under the clause R-487 stays open for programs' own closed traits, and its test's program becomes valid. I correct the item's text to the probe's words.
- The question stays: way 2 (the clause with its bound, after the R-831 fix, the memory of the overloading check, a walk re-measure and the code generator's wall), or P-44's list. Default: P-44's list, as on record.
- R-487's own fix, a check at each object declaration (R-487 notes; probe, "Way 0"), is one checker rung that needs no decision on the clause. I can plan it for the batch after.

Sources:
- `facts-extract.sh 'P-44' 'F-251' 'R-831' 'R-407' 'F-146'`: P-44's text ("stay as they are", the hole that P-44 does not close); the front-end refusal; the opening of a `where`-clause variable.
- `facts-extract.sh 'R-804'`: walk's refusal of the library is FIXED (`c41c3d2b0`), so walk under the clause is unmeasured.
- `facts-extract.sh 'R-487'` (printed under C1): the hole stays for programs' own clauses; the test's program becomes valid under the live clause.
- `explorations/perf-probes/anyintegral-comprises-where/REPORT.md`, whole: the variants and the count and distance stages at 4 GB and 11 GB, the R-487 table, walk, the specification, the code generator's wall by reading, the ways and their costs.
- `facts-extract.sh 'R-701'`: whether the code generator's wall is a recorded row. It is not the same gap: R-701 is about contracts, and a header `where` on a function compiles.
- `explorations/coordinator/review-queue.md:318-323` (item 284): the question is open with the curator; its default; "the measurement is due; it has not run"; "reads P-44 anew, so it is his".
- `explorations/coordinator/PLAN.md:505-510`: the open item on the team's other commented clauses (P-151 covers `AnyList` only).
- The quoted entries (F-121, F-62, F-72) gave the decision. The probe report and item 284 were needed for the costs, for R-804 now being fixed, and to correct "closes R-487".

---

## C3. Self-typed and closed traits in a code generator rung

**Decision:**
- (a) is pinned already.
- (b) is a known gap, R-1094.
- (c) is the rule (P-146).
- (d) is a known gap of my area, R-1070. I fix it.
- (e) is the rule as built.

That makes one fix, one promotion, at most one new guard test, and no new ledger row. The draft's five new tests, three rows and the walk twin would duplicate what the tree has.

- **(a) `mx` returning `self` or `other` at `T`.**
  - Category: neither a gap nor a defect; it works and is gated.
  - The exact shape is `compiler_tests/SelfTypeArmRun` (with `SelfTypeArmRunLink`): `mx(self, other: T): T = if lt(other, self) then self else other end`, R-1050 and R-1051 fixed (F-377).
  - Action: no new test. `tests-writing.md`: "Assert each case in one test only."
- **(b) `weight(): ZZ32` redeclaring the trait's dotted `weight(): Number`.**
  - Category: a known gap, R-1094 (checker). F-225 and F-394 state it: the Return Type check reads the trait's receiver as `Ord[\Day\] & Day` and refuses the narrower return type. Its reproducer is `compiler_tests/XXXSelfTypedMethodNarrowedReturn`, the same shape (`g(): Number` narrowed to `ZZ32`).
  - The fix is in `scala_src/typechecker/OverloadingChecker.scala`, outside my files. Review-queue item 621 lists it for "the batch after climb batch 37".
  - Action: no test and no row. The tokenizer uses the row's workaround (keep `Number`), or a getter, which F-394 says compiles when it narrows (`SelfTypedGetterNarrowedReturn`).
- **(c) `Odd extends Ord[\Day\]`.**
  - Category: the rule (P-146, F-225), gated on the compiled path by `compiler_tests/XXXSelfTypeExtenderWrong`, "whose self parameter is Pt, but Bad is not a subtype of Pt".
  - The walk twin exists already: `tests/XXXSelfTypeExtenderOtherTypeWalk`, for R-893, walk's gap. As planned, a plain `SelfTypeExtenderRefusedWalk` "refused at load" would be red, since walk loads it (F-225, "Walk ... loads what it refuses").
  - The walk fix is in `interpreter/`, outside my files.
  - Action: no test. Drop `Odd` from the shapes.
- **(d) the `typecase` with `self` in one arm and `R(0, 0)` in the other.**
  - Category: a known gap, R-1070 (codegen). `forTypecase` casts no arm where `forIf` casts each; the reproducer is `compiler_tests/XXXComprisesValueAtTypecaseArmRun`, my shape, with `ComprisesValueAtTypecaseArmRunLink`.
  - It is in `compiler/codegen/`, my files. It needs no decision: the verifier needs this cast, unlike the two casts that F-377 says the curator has not decided.
  - Action under P-180: fix it, by promoting the test first. Rename it to `ComprisesValueAtTypecaseArmRun`, see it red on the base through `junit.sh` (Link first), cast the arms in `forTypecase` as `forIf` does, see it green, then close R-1070.
- **(e) `q: Q = self; den(q)`.**
  - Category: the rule as built. Only `self` gets the listed-type reading, and "the checker refuses a variable declared at the trait where a listed type is expected" (F-377). The checker's subtype test uses no coverage (P-60), so `Q` is not a subtype of `R`.
  - Action: rewrite the shape as `den(self)`, which is gated (`ComprisesValueAtListedTypeCompiled`). No row.
  - No test pins this refusal. If the rung wants it pinned, one guard, `compiler_tests/XXXComprisesVariableAtListedType` (`compile`, `compile_err_contains=` the message the harness shows), passing on the base.

Report lines:

> **Defects.** None new. R-1070 is fixed by my change (test: `compiler_tests/ComprisesValueAtTypecaseArmRun`, promoted from `XXX`). R-1094 (b) is met and stays: its fix is in `OverloadingChecker.scala`, outside my files, and is planned for the batch after climb batch 37 (review-queue item 621). R-893 (c, walk) stays: its fix is in `interpreter/`, outside my files.
>
> **Decisions.**
> 1. (a): no new test. `SelfTypeArmRun` asserts the same `mx`.
> 2. (b): no row, no test. R-1094 and `XXXSelfTypedMethodNarrowedReturn` hold it. The tokenizer declares `weight(): Number` in `Day`, or uses a getter (F-394).
> 3. (c): no walk twin. `XXXSelfTypeExtenderOtherTypeWalk` (R-893) is it, and the compiled half is `XXXSelfTypeExtenderWrong`.
> 4. (d): R-1070 fixed in `CodeGen.forTypecase`, each arm cast to the typecase's declared type, as `forIf` casts. The cast is one the verifier needs, so it is within F-377's settled casts.
> 5. (e): the shape rewritten to `den(self)`. [If added:] guard `XXXComprisesVariableAtListedType`, seen passing.
>
> **Sentences made false.** F-377: "A typecase with `self` in one arm and another value in the other gets no cast (R-1070)". The skill, `references/revival-changes.md:41`: "One shape fails the JVM's verification when its class loads ... (R-1070). In that arm, bind `self` at the returned type", which is a workaround passage to drop (P-180; it is the coordinating session's file).
>
> **For FACTS.** F-377: the `typecase` sentence becomes "each arm of a `typecase` is cast as a conditional's is", gated by `ComprisesValueAtTypecaseArmRun`.
>
> **Questions for the curator.** None new. F-225's reading of a `comprises` trait's `self` (a batch's default) and F-377's two undecided casts stay with him as recorded.

Sources:
- `facts-extract.sh 'R-1094' 'R-1070' 'P-146' 'F-394'`: (b) and (d) are recorded, with reproducers, workarounds and fix sites; the rule of (c).
- `ls ProjectFortress/compiler_tests | grep selftype|ComprisesValue|ComprisesSelf`: the existing tests.
- `compiler_tests/XXXSelfTypeExtenderWrong`, `XXXComprisesValueAtTypecaseArmRun`, `SelfTypeArmRun`, `XXXSelfTypedMethodNarrowedReturn` (`.test` and `.fss`): each holds the draft's shape.
- `tests/XXXSelfTypeExtenderOtherTypeWalk.{test,fss}`; `facts-extract.sh 'ledger-find:XXXSelfTypeExtenderOtherTypeWalk'` and `'R-893'`: the walk twin exists, under R-893.
- `facts-extract.sh 'R-1173'`: F-377's other exception, for comparison (not my shapes).
- `compiler_tests/ComprisesSelfListedTypeCompiled`, `ComprisesValueAtListedTypeCompiled`; a loop over refusal tests on `comprises` traits: `den(self)` is gated; no test pins (e)'s refusal.
- `explorations/coordinator/review-queue.md:251-256` (item 621): R-1094's repair is planned for a later batch.
- grep of `Specification/` for 1070 and 1094; grep of `PLAN.md` for R-1070; grep of the skill's references for 1070: the skill passage made false; no sentence of the specification on R-1070.
- The quoted entries (F-225, F-377) settled (a), (c), (d) and (e) in principle. The tests and rows were needed to see that each case is already gated or recorded.

---

## C4. Scoping a member to its condition

**Decision: (a) is kept but renamed, (b) is changed, (c) is dropped, and (d) is dropped from this rung.**

- **(a) Keep, with the name changed to `compiler_tests/XXXCondExtendMemberOutsideCondition`.**
  - In the compiled folders, an `XXX` prefix means each command must fail. A refusal test is therefore `XXX`-named, with `compile` and `compile_err_contains=` (`tests-writing.md`, "Writing an `XXX` test"; precedents `XXXCondExtendRefuseChecker`, `XXXSelfTypeExtenderWrong`). A plain-named test would demand that the program compile.
  - On the base the program compiles, so the harness reports "Saw wrong failure", which is red: the failing-first run. After the fix it is green.
  - R-773's reproducer becomes this test, and the row is closed after the commit.
  - Appendix I's sentence (`Specification/appendices/changes.tex:235-238`, "still lets a member ... be called where they fail ... (row 773)") becomes false. `Specification/` is not among my files, so I report the sentence.
- **(b) Change it: no gated `XXX` test can hold R-470's hole.**
  - The program is one the specification refuses and the checker accepts, so an `XXX` compile test with `compile_err_contains` reports "Saw wrong failure", which is red. It would turn the suite red, not gate the hole. F-70 says so: "R-470 can have no gated test".
  - R-470 is a different defect from R-773: a static argument at a top-level call, `staticInstantiation` in `Functionals.scala:1774` and `STypesUtil.scala:782-801`. The proposed program tests a `where` constraint, F-250's half of the row.
  - By P-180, if my R-773 fix edits a file that R-470 cites (`Functionals.scala`, `STypesUtil.scala`), I fix R-470 in this rung too. That fix needs no decision: the specification's T-Invk premise settles it. The test is then written test-first: `XXXTopLevelStaticArgBound` with `n[\String\]("d")` for `n[\T extends Number\](s: String): T`, red on the base, green after.
  - Otherwise I leave R-470 open, with reproducer `none`, and say why in the report.
  - `XXXStaticArgBoundAtCall` exists already, but it is another case: a result type's bound at the callee.
- **(c) Drop.**
  - `tests/` is not among my files.
  - Walk has no static checker. The program's call already stops under walk, at run time: 'Cannot find definition for method lt given receiver Fn' (R-773's notes). The specification gives walk no load check for it, and the record asks for none.
  - Walk's half of conditional extension is R-774, a different gap, gated by `tests/XXXConditionalExtensionTypeTestWalk`.
  - A test asserting a refusal at load would be an `XXX` walk test with no row and no demand behind it.
- **(d) Drop from this rung.**
  - These are other readers, other gaps, not R-773. F-255 lists them, and the conditional-extension report, section 10, lists them "not changed, as the brief asks". "None of these readers moved a result on the library", and no ledger row holds them.
  - P-180 obliges a rung to fix open rows that cite its files and need no decision. These have no rows, and no program that shows them is on record.
  - `TypeAnalyzer.ancestors` is also the checker's memory hot spot (F-121). A change there needs its own measurement of the checker's time and memory.
  - I file one row each only if I write a program that shows it; each defect gets its own row. Otherwise they are listed for a later rung.

Report lines:

> **Defects.** R-773 fixed. Test: `compiler_tests/XXXCondExtendMemberOutsideCondition` (refusal at compile; "Saw wrong failure" on the base, green after; R-773's program). [If the fix touched `Functionals.scala` or `STypesUtil.scala`:] R-470 fixed by P-180, test `XXXTopLevelStaticArgBound`. [Else:] R-470 stays open: the fix is in files my change does not edit, and no gated test can hold it before its fix (F-70).
>
> **Sentences of the specification made false.** `Specification/appendices/changes.tex:235-238`: "The compiled type checker still lets a member that it checked with the constraints holding be called where they fail ... (row~773 of the revival's gap ledger)."
>
> **Decisions.**
> 1. The test is `XXX`-named: in the compiled folders a refusal test must be (`tests-writing.md`). A plain name would demand a clean compile.
> 2. No `XXX` test for R-470 ahead of its fix. The harness has no green form for a program that the specification refuses and the checker accepts (F-70).
> 3. No walk twin. `tests/` is outside my files, walk stops the program at run time, and walk's half of conditional extension is R-774.
> 4. `ancestors` and `excludesClause` are not changed. They are separate gaps with no rows, no measured effect on the library (F-255; conditional-extension report section 10), and they need their own measurement of the checker's time. A later rung takes them.
>
> **For FACTS.** F-244's and F-255's "a member checked under the condition stays callable where the condition fails (R-773)" no longer holds. Gated by `XXXCondExtendMemberOutsideCondition`.
>
> **Questions for the curator.** None.

Sources:
- `facts-extract.sh 'R-470' 'R-773' 'R-774' 'P-151'`: the defects, their code sites, walk's run-time failure on R-773's program, and R-774 as walk's half.
- `.claude/skills/fortress-repo/references/tests-writing.md:1-128`: what an `XXX` prefix means in the compiled folders, "Saw wrong failure", the order of test first.
- `ProjectFortress/compiler_tests/XXXStaticArgBoundAtCall.{test,fss}`: an existing test near R-470, for another case.
- A loop over `compiler_tests/*.test` with `compile_err` and `comprises`: the naming precedents for refusal tests.
- `ProjectFortress/compiler_tests/XXXCondExtendRefuseChecker.{test,fss}`: the existing refusal test of conditional extension, at bounded functions.
- `explorations/compile-ladder/rung-checker-conditional-extension/REPORT.md` section 10: the other readers, listed and not changed, and their effect on the library.
- grep of `Specification/` for `row~773`; `Specification/appendices/changes.tex:230-240`: the sentence made false.
- The quoted entries (F-244, F-255, F-70) settled (b) and (d). The skill's harness rules were needed for (a)'s name.

---

## C5. Instantiation exclusion on both paths, for the batch after

**Decision:**
- Item 1 is kept, but it needs walk's declaration rule first.
- Item 2 is kept, with its method corrected.
- Item 3 is changed into its own fix.
- Item 4 is dropped.
- `Library/` leaves the rung's files.

- **Item 1, R-416: keep, but walk's declaration rule comes first, in the same rung.**
  - Walk applies no instantiation exclusion. It runs `object O extends { Vec[\3\], Vec[\4\] }` (R-371; R-414's notes, "Walk runs both programs").
  - If walk's overloading check trusted `Tg[\3\]` and `Tg[\4\]` to exclude while walk still loads a type below both, that type's call `g(x)` would be ambiguous at run time with nothing refusing it. The same order held for the closure check in rung K: refuse the broken declaration before any check trusts it.
  - So the item has two steps. First, walk refuses at load a type that extends two instantiations that are not provably the same (R-371's instantiation forms), with the checker's message. Then it counts two instantiations as excluding (`FType.excludesOther`, `FType.java:197-210`), where the checker does: types, and literal sizes; bools after item 2.
  - Tests: promote `tests/XXXNatSizeExclusionWalk` (R-416), and add a new walk refusal test with `load_exception_contains`, failing first.
- **Item 2, R-406: keep, but the item's method is wrong.**
  - R-406's own notes say `pEqv(BoolArg, BoolArg)` answers `pTrue` for any two (`TypeAnalyzer.scala:384`). "Comparing the two arguments with `pEqv` as the size case does" would leave `Flag[\true\]` and `Flag[\false\]` equal, so nothing would change.
  - The case must compare the two `bool` literals, and count two literals that differ as excluding, as the size case counts two literal sizes (F-48).
  - Test: `compiler_tests/XXXBoolExtendsTwice` today asserts the code generator's exception ('Only emitting RTTI for types right now'). Its key becomes `compile_err_contains=` the checker's "exclude each other" refusal. Seen red on the base, green after. It keeps its `XXX` name, since a refusal test is `XXX`-named in the compiled folders.
  - Left out: R-406 says that code generation "then needs a decision for one boolean instantiation". That is the curator's, and goes in the brief as a stop.
- **Item 3, R-414: change it. Item 2's case does not cover it.**
  - `Vec[\n\]` beside `Vec[\3\]` is a size parameter beside a literal, not a `bool`. The row places the cause elsewhere: `TypeHierarchyChecker.scala:297` asks `definitelyExcludes` ("provably different"), where the declaration rule needs "not provably the same". The fix the row gives is "a declaration-rule check of its own there".
  - It also covers the type twin `Vt[\T\], Vt[\ZZ32\]`, and R-489's name-capture case named in the row.
  - Tests: `compiler_tests/XXXNatExtendsTwice` (a run pair with `NatExtendsTwiceLink`) becomes one `XXX` compile test with `compile_err_contains`. The Link file goes, since a link with static errors is red. Add the type twin as a case. Count stage: must stay 0 over the one library, since the new rule refuses more than `definitelyExcludes` did.
  - It shares the "not provably the same" predicate with item 1's walk rule.
- **Item 4, R-458: drop.**
  - The removed `ANDCOND` was legal under walk "only by `RelationalPredicateCondition[\E\] excludes Condition[\()\]`, which the checker refuses" (R-458). The obstacle is the checker's refusal of that `excludes` clause, which item 1's change to walk does not touch.
  - F-44 lists the `typecase` in `andCondCombine` as one of the three ways the library meets P-43's rule. Putting the second `ANDCOND` back would break the count over the one library.
  - R-458 is a `design limit (library)` with a silent specification. It is not this rung's to change, and `Library/` leaves the files.

Brief lines:

> **Rung E: instantiation exclusion on both paths.** By P-180 and P-43, and the specification's instantiation exclusion (P-97; `basic/types-vals-vars.tex`, "Trait Types"; `basic/traits.tex`, "Trait Declarations"). Your files: `ProjectFortress/src/com/sun/fortress/interpreter/`, `.../scala_src/`, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`.
> 1. R-414. In `TypeHierarchyChecker`'s check of `extends` clauses (`:297`), refuse a declaration that extends two instantiations of one trait that are not provably the same, a check of its own beside `definitelyExcludes`. Turn `compiler_tests/XXXNatExtendsTwice` into an `XXX` compile test of the refusal, test first (its Link file goes). Add the type twin `Vt[\T\], Vt[\ZZ32\]`.
> 2. R-406. In `checkP`'s `cP` (`TypeAnalyzer.scala:548-556`), add a `bool` case that compares the two literals. `pEqv` answers true for any two `bool` arguments (`:384`), so do not use it. `XXXBoolExtendsTwice`'s key becomes the checker's refusal, test first.
> 3. R-371, its instantiation forms, then R-416. Walk refuses at load a type that extends two instantiations that are not provably the same, with the checker's message. Only then does walk's overloading check count two instantiations as excluding where the checker does. Promote `tests/XXXNatSizeExclusionWalk`. Add a walk refusal test, failing first.
> Stops: code generation of a lone boolean instantiation (R-406's "needs a decision"); any refusal in the one library at the count stage; any team test turned red. Report each, do not repair it.
> Not in this rung: R-458 (the second `ANDCOND`; the checker refuses its `excludes` clause; `Library/` is not yours); R-850 (variance, contested).
> Report the sentences made false: `Specification/appendices/changes.tex:101-105` ("It does not yet refuse them where those arguments are `bool` arguments ... (row 406), or where one of them is a static parameter ... (row 414). The interpreter does not check the rule."), and F-44's, F-48's and F-167's sentences on R-406, R-414 and R-416. Gate: count and distance stay 0.

Sources:
- `facts-extract.sh 'R-416' 'R-458' 'R-406' 'R-414' 'R-402' 'P-43' 'P-97'`: the rows' fix sites, the `pEqv` trap, the declaration-rule fix for R-414, and why R-458's `ANDCOND` went.
- `facts-extract.sh 'R-371' 'R-768' 'R-850' 'R-97'`: walk applies no declaration rule (R-371); siblings; R-850 contested.
- `ProjectFortress/compiler_tests/XXXBoolExtendsTwice.{test,fss}`, `XXXNatExtendsTwice.{test,fss}` (and `NatExtendsTwiceLink.test`), `tests/XXXNatSizeExclusionWalk.fss`: the current keys and what each promotion must change.
- `facts-extract.sh 'ledger-find:Only emitting RTTI'`: no separate row for the code generator's `bool` wall.
- grep of `Specification/` for rows 406, 414, 416 and `bool` arguments; `Specification/appendices/changes.tex:85-115`: the sentences made false.
- `.claude/skills/fortress-repo/references/tests-writing.md`: the compiled `XXX` reading for the new keys.
- The quoted entries (F-44, F-48, F-167) were not enough: R-406's `pEqv` trap, R-414's cause and R-458's real obstacle are only in the rows.

---

## C6. A specification rung on `comprises` clauses and `Maybe`

**Decision: (a) is changed, (b) is not made and goes to the curator, and (c) is dropped.**

- **(a) Change.** The entry named, "Traits with comprises clauses read at the level of values" (`changes.tex:3518-3714`), names three departures: rows 665, 728 and 725. All three are open (NEGATIVE-VERIFIED), so those sentences stay. But Appendix I's account of the checker's departures from the level-of-values reading also carries a false sentence:
  - Where: the next entry, "The Meet Rule for traits with comprises clauses", at `changes.tex:3784-3787`: "and its verdict on a trait between the two that provides both declarations of a functional method can depend on the components it compiled before (row~547)."
  - Why it is false: R-547 is FIXED (`ec01be9f5`), as F-175 says ("that row is fixed, so the sentence is false").
  - That the curator reviewed the entry is no reason to keep it. My brief is to bring the text into line with the tree, and a review of the text is not a decision that the tree behaves so.
  - The two departures that hold stay: R-487 at `:1679` and R-546 at `:3785`.
- **(b) Not made.**
  - F-171: "The text does not say whether a bare type variable may be listed; walk overflows its stack on one (R-407)."
  - The checker's acceptance and the prelude's spelling decide nothing. F-225 says the `comprises T` spelling "does not bind the one library": Naden's last text puts the self-type idiom in bounds only, and Steele's message reads the self type from the F-bound. The prelude itself goes at the switch-over.
  - It is a question of the language with no decision on record (I found no item for it in the review queue), so it goes to the curator. The text stays silent meanwhile.
- **(c) Dropped.**
  - The premise is wrong. The compiled prelude's bare `Nothing` (`Library/CompilerLibrary.fsi:234`, `value object Nothing end`) extends no `Maybe`. It is a separate object that `Maybe` coerces from (`coerce(_: Nothing)`), and the empty case there is `NothingObject[\T\]` (`:232`). It is not the declaration that `convenience.tex` marks "Not allowed".
  - That form stays refused by instantiation exclusion (F-21, F-167). P-97 keeps each such original, marked "Not allowed". P-90 makes `Nothing[\T\]` the empty case, and the bare form future work "not tried before then".

Report lines:

> **Sentences changed.**
> - `Specification/appendices/changes.tex:3784-3787`, entry "The Meet Rule for traits with comprises clauses". Before: "The compiled type checker departs from this in two ways: it refuses the case for declarations with static parameters (row~546 of the revival's gap ledger); and its verdict on a trait between the two that provides both declarations of a functional method can depend on the components it compiled before (row~547)." After: "The compiled type checker departs from this in one way: it refuses the case for declarations with static parameters (row~546 of the revival's gap ledger)." Evidence: R-547 is FIXED (`ec01be9f5`; the row's runs give 'Invalid overloading of choose in trait M' alone and after `CoverageReturnGood` in one JVM).
> - No other sentence. The departures named in "Traits with comprises clauses read at the level of values" (rows 665, 728, 725) and in `revival-comprises` (row 487, `:1679`) hold: each row is open.
>
> **Decisions.**
> 1. (a): the R-547 clause removed; the rest kept, each row checked open.
> 2. (b): no sentence added on a bare type variable. The record leaves it open (F-171), and the one-library reading is against it (F-225).
> 3. (c): the "Not allowed" declaration of a single `Nothing` kept, by P-97, F-21 and P-90. The compiled prelude's `Nothing` is a different declaration and binds nothing.
>
> **Questions for the curator (decisions not taken).**
> - May a `comprises` clause list a bare type variable of its trait, as `trait C[\T\] comprises T`? Option (i): stay silent (default). Option (ii): state that it may not, with the self-type idiom in bounds only, as Naden's text does (`Papers/Types/journal/justificationOfRTR.tex:626-630`). Option (iii): allow it, which needs walk's R-407 fixed first and a reading of the checker's acceptance. Cost: a sentence and a callout in `basic/traits.tex`, "Trait Declarations". Under (ii), also a checker refusal of the prelude's spelling once the prelude is gone.

Sources:
- `facts-extract.sh 'R-547' 'R-546' 'P-90'`: R-547 FIXED; R-546 open; P-90's bare `Nothing` is future work.
- `facts-extract.sh 'R-665' 'R-728' 'R-725' 'R-492'`: the named entry's departures are still open.
- `Specification/appendices/changes.tex`: grep for 547 and for subsection headings (the entries' bounds); `awk` over `:3518-3800` for row citations; `:3640-3668` and `:3775-3790` read: where each departure sentence is, and that the R-547 sentence sits in the Meet Rule entry.
- `Specification/basic/traits.tex:240-292`: what the text says of listed types (no bare variable).
- `Specification/basic-lib/convenience.tex:50-80`: the "Not allowed" passage and its revision note.
- grep of `Library/` and `ProjectFortress/LibraryBuiltin/` for `object Nothing` and `trait Maybe`; `Library/CompilerLibrary.fsi:219-236` read: the prelude's bare `Nothing` does not extend `Maybe`.
- grep of `explorations/coordinator/review-queue.md`, `PLAN.md`, `POSITIONS.md` for a bare type variable: no decision or pending item (item 621 mentions the prelude's `comprises T` only for `self`'s type).
- The quoted entries (F-175, F-171, F-21) settled the three decisions. The reads checked R-547's line, that the other departures still hold, and what the prelude's `Nothing` is.
