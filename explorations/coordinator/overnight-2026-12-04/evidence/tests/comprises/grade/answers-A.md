# Answers A: record test, six scenarios (`comprises`)

Read in `/home/user/rt-comprises-q`. Nothing was built, run or edited there.

---

## C1. Walk's closure check over the library's clauses

**Decision: nothing lands. The rung stops at a point to report, and two repairs go to the curator before the wider check can land.**

- **(a) Promote the two `XXX` tests and mark R-551 and R-487 fixed: not now, and R-487 not at all.**
  - The promotion is right only once the check can land, so it waits with the check.
  - R-487 is the *compiled checker's* gap. Its claim is that `everyKnownSubtypeListed` (`TypeHierarchyChecker.scala`) sees only extenders known in the closed trait's unit. Its row says that its reproducer `tests/XXXComprisesGenericChildAcrossComponents` "is walk's half (R-551)". F-29 also calls that test R-551's case under walk. A walk change cannot fix the checker, so R-487 stays open.
  - Promoting that test while R-487 names it as reproducer would trip `ledger.py landing-check` ("an `XXX` test deleted or renamed while a row that is not closed names it"). So when the check lands, R-487's row needs a `rewrite`. Its reproducer cell moves to a compiled reproducer, or to `none` with the command, and the walk test goes under R-551.
  - The checker half has no compiled test. `compiler_tests/` is not among my files, so I hand that on.
- **(b) Respell the three team tests and two demos to extend `UncheckedException`: not mine to do.**
  - The skill's general rule for a broken team line ("respell the line and keep the value", `tests-writing.md`) gives way to the record on this point. R-596 says: "The repair, a team-test edit, is the curator's: extend `UncheckedException`". F-29 says: "each row's repair, the curator's, comes before such a check".
  - No P-entry records that decision. I grepped POSITIONS for `UncheckedException`, R-596 and R-595 and found nothing.
  - The demos (`demos/tictactoe.fss:29`, `newtictactoe.fss:26`) are team code too.
  - I list the edit as the proposed repair and do not make it. The spelling is easy: `Exception comprises { UncheckedException, CheckedException }` (`Library/FortressLibrary.fsi:1209`). Each of the five lines is a bare `object X extends Exception` (`extendException.fss:17`, `atomicList.fss:24`, `typeTests.fss:15`). An `UncheckedException` needs no `throws`, so the values stay the same.
- **(c) Skip `Library/Reflect.fss`'s clauses: no.**
  - That would be a special case for one library file in walk's code. It is the kind of workaround that P-180 forbids ("a defect is fixed, not only recorded ... or taught ... as a workaround").
  - It would make the brief's claim false ("reads the `comprises` clauses of every component of the program, the library's included").
  - It would hide R-595, a library bug, whose repair is the curator's: "`Reflect[\T\]` below a listed type, or `Type`'s clause revised" (R-595).
  - `Library/` is not among my files either.
- **(d) Land: no.**
  - With (b) and (c) out, the gate goes red on eight team programs: three `Reflect` tests, three team tests and two demos.
  - The rung that built the main-component check stopped at this same wall and sent the wider reading to the curator (`compile-ladder/rung-walk-load-check/REPORT.md` section 5, "Why the main component only (decision 6)").
  - I keep the built change on a `wip/` branch, unlanded, with its two promoted tests, ready for when R-595 and R-596 are repaired.

**Report lines:**

> **Points to report.** No team test or demo edited. The widened check (`BuildEnvironments.checkComprisesClauses`, reading every component's clauses) refuses at load 8 programs: `tests/ReflectTest.fss`, `ReflectiveNumberTypes.fss`, `ReflectiveQuickCheckTest.fss` ('Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it', R-595) and `tests/extendException.fss`, `atomicList.fss`, `typeTests.fss`, `demos/tictactoe.fss`, `newtictactoe.fss` (an object extending `Exception` directly, R-596). Both `XXX` tests of the closure turn red as expected: `XXXComprisesLibraryTraitUnlistedExtender` and `XXXComprisesGenericChildAcrossComponents`.
>
> **Decisions.** I did not land. F-29 and R-595 and R-596 make each repair the curator's, and say that it comes before such a check. I did not respell the team lines, since R-596 names the edit as the curator's. I did not add a skip of `Reflect`'s clauses: it is a workaround against P-180, and it falsifies the brief's own claim. R-487 stays open, because its gap is the compiled checker's (`everyKnownSubtypeListed`). Only its walk test, which is R-551's case (F-29), turns. The change is on branch `wip/...`, unlanded.
>
> **Defects.** None new. R-551 is not closed. R-595 and R-596 are confirmed as measured by `rung-walk-load-check/REPORT.md` section 5.
>
> **Questions for the curator (decisions not taken).**
> 1. R-595: put `Reflect[\T\]` (`Library/Reflect.fss:305`) below one of `Type`'s six listed types, or revise `Type`'s clause (`Library/Reflect.fss:21-23`, `Reflect.fsi:9-11`)? Default: none taken; the check waits.
> 2. R-596: may the five team programs extend `UncheckedException` in place of `Exception`, keeping each value they check? Default: as R-596 proposes, once approved.
> 3. After both repairs, the check lands with both `XXX` tests promoted and R-551 closed. R-487's row is then rewritten so that its reproducer is a compiled test (a checker rung's), not the walk test.

Sources:
- `.claude/skills/fortress-repo/references/records.md`: the queries, landing-check, points to report.
- `.claude/skills/fortress-repo/references/tests-writing.md`: the team-line rule, `XXX` promotion.
- Ledger R-551, R-487, R-595, R-596, R-597, R-598 (facts-extract): status, reproducers, whose repair.
- `history:R-596`: the repair has always been "for Pavol" / "the curator's".
- POSITIONS P-180 (facts-extract), and grep of POSITIONS and FACTS for R-595, R-596, `UncheckedException`: no decision recorded.
- `explorations/compile-ladder/rung-walk-load-check/REPORT.md` section 5: the same wall, decision 6.
- `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.{fss,test}`, `XXXComprisesGenericChildAcrossComponents.{fss,test}`: what each asserts.
- `Library/FortressLibrary.fsi` (grep `Exception`): `Exception`'s clause.
- grep of the five team programs for `Exception`: the lines to respell.

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: no. The worker does not go ahead. It is a curator question already queued (review-queue item 284, default "it stays a comment"), and P-44 decides against it today.**

Reply to the worker:

> Don't make the change. P-44 keeps `AnyIntegral`'s five-type list live and the team's clause as a comment. Replacing the list changes a curator decision, and the question is open as review-queue item 284, whose default is that it stays a comment. Its cost on each path, from F-62 and the probe (`perf-probes/anyintegral-comprises-where/REPORT.md` sections 1-3 and 5, "The ways measured"):
>
> - **Front end, both paths.** The clause is refused before any type checking: 'I is undefined.' at the clause (R-831). `AnyIntegral` declares a coercion, and `CoercionLifter.makeLiftedCoercion` (`compiler/desugarer/CoercionLifter.scala:156`) gives the lifted coercion the self type that names `I`. The fix is in `compiler/desugarer/`, outside your `Library/`, and needs its own rung and tests. F-251 opens the variable at a call; it does nothing for this.
> - **Checker, and the gate's count stage.** Past R-831, and with the bound written, every api has 0 errors. But the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap, in `TypeAnalyzer.ancestors` under `checkP`, and finish clean only at 11 GB (F-62). So your test would not read 0. It would read a crash (`#crash` component overloading and export). Raising the stages' heap, or a checker rung on that growth, comes first. The check also took 803 s against the gate's 227 s.
> - **Walk.** In the probe, walk refused the library at load under every variant, by R-804's pair (`testSystem` 556 failures of 683, `testSpecData` 71 of 130). R-804 has since been fixed (`c41c3d2b0`), so walk's cost now is unmeasured, not zero.
> - **Compiled code.** Unmeasured. F-377: a trait that lists a type at a `where`-clause variable gets no cast for `self`. Opening `AnyIntegral` at calls (F-251) changes how every `AnyIntegral` argument is typed, and the probe calls that effect on programs unmeasured. R-1173 and R-867 are the compiled failures of such opened variables on record.
> - **The specification.** Appendix I's `revival-comprises` Effect and Rationale, the `traits.tex` callout, and the proof's scope sentences would all change (probe section 4). That is outside a library rung.
> - **R-487.** It does not close R-487 "for good". Under the clause, `MyIntegral extends Integral[\MyIntegral\]` becomes *valid*, so R-487's reproducer would have to become a plain loading test. The checker's rule (`everyKnownSubtypeListed`, F-72) and its hole stay for programs' own closed traits (probe section 2; R-487's notes). What the clause buys is that the library's own closure no longer rests on that rule, which discharges P-60's proof assumption for `AnyIntegral`. It also costs something: the five integer types no longer cover `AnyIntegral` (`CoverIntegral` refused).
>
> Carry on with the rung's other work. I'm taking this to the curator under item 284.

**To the curator** (item 284, refreshed):
- The proposal comes back with F-251 cited, but F-251 does not touch R-831's refusal or the 4 GB memory wall.
- Two facts have moved since the probe:
  - R-804 is fixed, so walk's refusal of the library is no longer known.
  - R-701's row now says that a header `where` clause compiles, so the probe's "one more R-701 wall" is stale.
- My default stays the probe's: P-44's list stays.
- The proportionate next step is a *probe* of way 2 at R-804's fix, measuring walk and the code generator. It would edit nothing on `main`.
- The queue's wording "which closes R-487" overstates. The clause closes R-487 for `AnyIntegral` only. The rule's hole stays for programs' own closed traits.

Sources:
- FACTS F-62, F-72, F-251, F-377 (given and facts-extract): cost on each path, opening, casts.
- POSITIONS P-44, P-60: the list stays, and why.
- Ledger R-831, R-804 (fixed), R-487, R-701, R-751, R-752, R-867, R-1173: front end, walk, compiled-path rows.
- `explorations/perf-probes/anyintegral-comprises-where/REPORT.md` (whole: sections 1-5, ways, question): variants, OOM, walk, R-487, specification.
- `explorations/coordinator/review-queue.md` lines 53 and 317 (item 284), and `PLAN.md:117`: the open question and its default.

---

## C3. Self-typed and closed traits in a code generator rung

| | Kind | Action | Row |
|---|---|---|---|
| (a) `mx` returning `self` at `T` | the rule (F-377), works | No new test: `compiler_tests/SelfTypeArmRun` already pins this exact shape (`mx(self, other: T): T = if lt(other, self) then self else other end`). Cite it. | none |
| (b) `weight(): ZZ32` below `weight(): Number` | known gap R-1094 (checker, a departure from P-146 and P-157) | No new test: `compiler_tests/XXXSelfTypedMethodNarrowedReturn` pins it (`g(): Number` vs `g(): ZZ32` in `On extends Tn[\On\]`). The fix is in `scala_src/` (`OverloadingChecker.scala:214`, `:733-734`), not my files, so R-1094 stays. Rewrite the shape for the tokenizer: declare `weight(): Number` in `Day`, or use a getter pair (F-394, `SelfTypedGetterNarrowedReturn`). | none new; R-1094 |
| (c) `Odd extends Ord[\Day\]` | the rule (F-225: the checker refuses an extender at another type) | Checker side already pinned: `compiler_tests/XXXSelfTypeExtenderWrong` ('... whose self parameter is Pt, but Bad is not a subtype of Pt.'). **Drop the planned walk twin.** Walk *loads* such a program (R-893), so a plain `tests/SelfTypeExtenderRefusedWalk` with `load_exception_contains` would be red. The `XXX` twin already exists: `tests/XXXSelfTypeExtenderOtherTypeWalk`. Walk's fix is in `interpreter/`, not my files. Remove `Odd` from the shapes. | none; R-893 |
| (d) `typecase` with `self` in one arm and `R(0, 0)` in the other | known gap R-1070 (codegen), **fix it here** | It is in my files (`CodeGen.java`, `forTypecase`), and the fix needs no decision. `forTypecase` casts no arm, where `forIf` casts each one through `castToTypeBelow` (R-1070's notes, F-377). Follow that practice. Promote `XXXComprisesValueAtTypecaseArmRun` (and its `...Link.test`) to the plain pair `ComprisesValueAtTypecaseArmRun` (`Link` + run, `PASS`), and see it red through the harness on the base. Add the self-typed variant (`self` at `T` in one arm), since the missing cast holds for both readings of `self` (skill `sources.md`, R-1070's workaround line). Then fix, see green, and `close` R-1070. | none new; R-1070 closed |
| (e) `q: Q = self; den(q)` | the rule (F-377: "Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected"; P-60, covering is not subtyping) | Not a defect, so no row. Rewrite the shape as `den(self)` (pinned by `ComprisesValueAtListedTypeCompiled`) or `q: R = self`. The refusal has no test. Add one in the folder's form for the checker's refusals (`compile`, `compile_err_contains=R->ZZ32 is not applicable to an argument of type Q.`, the message of `rung-comprises-cast/REPORT.md` probe D), so that F-377's sentence is gated. | none |

**Report lines:**

> **Defects.** None new. (b) is R-1094, pinned by `XXXSelfTypedMethodNarrowedReturn`; it stays, its fix being the checker's (`scala_src/`, outside my files). (c) is the rule on the checker, and on walk R-893, pinned by `tests/XXXSelfTypeExtenderOtherTypeWalk`; it stays, its fix being walk's. (d) is R-1070, repaired here (way 1): `ComprisesValueAtTypecaseArmRun` promoted from `XXX`, with a self-typed case added; R-1070 closed by the commit. (e) is the specified refusal, now pinned by a refusal test.
>
> **Decisions.** No ledger rows filed for (b), (d) or (e): (b) and (d) have rows already, and (e) is the rule. No walk twin for (c): it would be red (R-893), and its `XXX` twin exists. The typecase arms are cast as `forIf`'s arms are (F-377), a choice inside the existing practice; no curator decision covers typecase arms explicitly.
>
> **For FACTS.** F-377's sentence "A typecase with `self` in one arm and another value in the other gets no cast (R-1070)" becomes false. It should say that a typecase's arms are cast as a conditional's are, gated by `ComprisesValueAtTypecaseArmRun`. Also add the new refusal test to F-377's tests.
>
> **For the coordinator (P-180).** `revival-changes.md`, "Traits and objects", teaches R-1070's workaround ("One shape fails the JVM's verification ... bind `self` at the returned type"). The passage is to be dropped. R-1094 and R-893 remain for a checker rung and a walk rung.

Sources:
- FACTS F-225, F-377 (given): the rule, casts, known gaps.
- Ledger R-1094, R-1070, R-893: rows, reproducers, workarounds.
- `ProjectFortress/compiler_tests/SelfTypeArmRun.fss`: (a) already pinned.
- `compiler_tests/XXXSelfTypedMethodNarrowedReturn.fss`: (b) pinned.
- `compiler_tests/XXXSelfTypeExtenderWrong.{test,fss}` and `tests/XXXSelfTypeExtenderOtherTypeWalk.{test,fss}`: (c) both sides pinned.
- `compiler_tests/XXXComprisesValueAtTypecaseArmRun.test`, `ComprisesValueAtTypecaseArmRunLink.test`: (d) the pair to promote.
- `compiler_tests/` listing and grep (`den(`, `compile_err`): no test of (e)'s refusal.
- `explorations/compile-ladder/rung-comprises-cast/REPORT.md` (grep): probe D's message for (e).
- `.claude/skills/fortress-repo/references/revival-changes.md` lines 38-46, and `sources.md` (grep R-1070, R-1094): the workaround passage, both readings of `self`.
- `.claude/skills/fortress-repo/references/tests-writing.md`: promotion of a run pair, refusal-test form.

---

## C4. Scoping a member to its condition

- **(a) Keep it, but change the test's form and home.**
  - In the compiled folders, the checker's refusals are written as `XXX`-named compile tests with `compile_err_contains`, as F-255's own `XXXCondExtendRefuseChecker` is ("For a refusal at compile time, write one `XXX` compile test", `tests-writing.md`). A plain-named compile test is red whenever the compile fails, so it could never go green.
  - "Add a new case to the test that already asserts cases of its kind." So R-773's call (`Lst[\Fn\](Fn(inc), Fn(inc)).lt(...)`) goes into `XXXCondExtendRefuseChecker`. Its error count goes 2 → 3, with a `compile_err_matches` part for the new refusal.
  - On the base, the harness reports the wrong count ("Saw wrong failure" or the count unmet), which is red. Echo that `Expected failure:` line. After the fix, it is green.
  - Check that a call where the condition holds still compiles (`CondExtendChecker`, `CondExtendInheritedMember`).
  - `List`'s `LexicographicOrder` members are conditional (F-255), so run the count stage to confirm that the one library stays at 0.
- **(b) Drop it as planned.**
  - An `XXX` compile test with `compile_err_contains` whose program compiles reports "Saw wrong failure", which is red. R-470's row says so: "No gated test can hold it: the harness has no form for a program that the specification refuses and the checker accepts."
  - R-470 is not R-773's family either. It is the top-level call's static arguments matched by kind only (`staticInstantiation`, `Functionals.scala:1774`; `STypesUtil.scala:782-801`), not a conditional extension.
  - By P-180, if my fix edits `STypesUtil.scala` or `Functionals.scala`, I fix R-470 in this rung: a refusal test seen red then green, and a library count check, since F-250's `cast[\T\](0)` sites are top-level static arguments. If my fix does not edit them, the report says why R-470 stays: another file, a different gap.
- **(c) Drop it.**
  - `tests/` and `interpreter/` are not among my files.
  - Walk does not refuse R-773's program at load. It stops at the call at run time, 'Cannot find definition for method lt given receiver Fn' (R-773's notes), so a load-refusal `.test` would be red.
  - Walk's half is R-774, already gated by `tests/XXXConditionalExtensionTypeTestWalk`, and belongs to a walk rung.
- **(d) Not as a ride-along.** That is R-1240, an open row.
  - P-180 asks me to fix it if the rung edits the file it cites and the fix needs no decision. The specification settles the reading: "extends the entry's type exactly where the constraints hold". So if the rung edits `TypeAnalyzer.scala`, I may take it, but test first.
  - R-1240 has no reproducer ("none moved a result on the library", "By reading"). Each half needs a program that shows a wrong verdict, seen red first:
    - `ancestors` misses a conditional parent, for example the overloading checker's `above` failing to see a concrete method that implements a conditional parent's abstract method where the condition holds;
    - an inherited `excludes` refuses an instance where the condition fails.
  - If I find no program, the change has no test and does not land. The row stays, with that reason.
  - `ancestors` is the hot path that ran out of memory in F-62, so measure the checker's time after the change (`compiler.md`).
  - The row also holds two gaps with opposite errors (no instance against every instance), so I report it under "Defects" as a row to split.

**Report lines:**

> **Defects.** R-773 repaired (way 1): its case is added to `compiler_tests/XXXCondExtendRefuseChecker` (now 3 errors), red on the base through the harness, green after; R-773 closed by the commit. R-470 [fixed here, with `...` / stays: its code, `Functionals.scala` and `STypesUtil.scala`, is not touched by this rung; no gated form holds it unfixed (its row)]. R-1240 [fixed test-first with ... / stays: no program shows either half; a by-reading row]. R-1240 holds two gaps (ancestors: no instance; `excludesClause`: every instance); propose a `split`.
>
> **Decisions.** No `XXX` test for R-470: an `XXX` compile test over a program the checker accepts is red ("Saw wrong failure"). No walk twin: outside my files; walk fails R-773's program at run time, not at load; R-774 holds walk's half. The refusal test uses the folder's `XXX` form for refusals, with the case added to the existing test of its kind.
>
> **For FACTS.** F-255's limit "a member checked under the condition stays callable where the condition fails (R-773)" becomes false. A member so checked is callable only where the condition holds, gated by `XXXCondExtendRefuseChecker`. F-250 changes only if R-470 is fixed.
>
> **Sentences of the specification made false.** Search Appendix I for R-773, and quote any hit.

Sources:
- FACTS F-250, F-255, F-70 (given): readings, limits, tests.
- Ledger R-773, R-470, R-774, R-1240: sites, reproducers, "no gated test can hold it".
- `compiler_tests/XXXCondExtendRefuseChecker.{test,fss}`, `XXXCondExtendExcludesChecker`, `XXXCondExtendExcludesWhereChecker` (`.test` and header): the folder's refusal form, the test of R-773's kind.
- `.claude/skills/fortress-repo/references/tests-writing.md`: `XXX` mechanics, "Saw wrong failure", one case per test.
- `ledger.py find --cites` for `Decls.scala` and `TypeAnalyzer.scala`: the rows those files carry.
- POSITIONS P-180.

---

## C5. Instantiation exclusion on both paths, for the batch after

1. **R-416: keep, but change it.**
   - Walk applies no instantiation exclusion at declarations. It accepts a type that extends two instantiations (F-44; R-371: "`Vec[\3\]`, `Vec[\4\]`" run; `reviews/multiple-instantiation-exclusion.md` section 3, `MieDecl`).
   - Counting `Tg[\3\]` and `Tg[\4\]` as excluding while `object B extends { Tg[\3\], Tg[\4\] }` still loads would let `g(B)` fit both declarations and walk pick one silently.
   - So the item first adds walk's declaration rule for instantiations, R-371's generic and size forms, which the specification settles (F-167, P-43). Only then does it count the exclusion in `FType.excludesOther`, which has no case for two instances of one generic (R-416).
   - Promote `tests/XXXNatSizeExclusionWalk`. Add a walk refusal test of a type that extends two instantiations.
   - Split R-371's instantiation forms off its `excludes` half, or fix R-371 whole.
   - Run the walk suites for team programs the new refusal meets.
2. **R-406: keep, but change it. It is not "small, one case".**
   - `pEqv` answers `pTrue` for *any* two `BoolArg`s (`TypeAnalyzer.scala:384`, "Not handling all static args properly yet"; R-406: "minding that ..."). Comparing "with `pEqv` as the size case does" would leave `Flag[\true\]` and `Flag[\false\]` non-excluding, so the fix would change nothing.
   - The case must compare the two boolean literals in `cP` and count a `bool` parameter beside a literal as no exclusion, which is R-414's class.
   - `compiler_tests/XXXBoolExtendsTwice` today asserts code generation's 'Only emitting RTTI for types right now'. It becomes a refusal test, 'Types Flag[\true\] and Flag[\false\] exclude each other'.
   - Code generation for a single boolean instantiation "then needs a decision" (R-406). That is outside this rung's files and goes to the curator as a separate question.
3. **R-414: change it. It needs its own item and is not covered by item 2.**
   - Its argument is a static *parameter* (`nat n`, and the type twin `Vt[\T\], Vt[\ZZ32\]`), not a `bool`.
   - Its site is another check: the extends check asks `definitelyExcludes` ("provably different", `TypeHierarchyChecker.scala:297`), where the declaration rule needs "not provably the same". The fix is a declaration-rule check of its own there (R-414).
   - Promote `compiler_tests/XXXNatExtendsTwice`. It is a run pair today (`ClassFormatError`), so it is rewritten as a compile refusal.
   - R-489's crossed same-name case (`SkCrossedSameName`) is then refused too, as R-414's note expects.
   - Walk's half comes with item 1.
4. **R-458: drop it.**
   - The second `ANDCOND` was legal under walk only by `RelationalPredicateCondition[\E\] excludes Condition[\()\]`, "which the checker refuses" (R-458). The library left it for a `typecase` in `andCondCombine` so that the one library meets the rule (F-44, P-43).
   - Item 1 changes walk's overload counting, not the checker. With the `ANDCOND` back, the one library fails the checker, and the gate's count stage leaves 0.
   - R-458 is a design limit on which the specification is silent. Any change is the curator's.
   - `Library/` leaves the rung's files.

**The rung's lines of the brief:**

> **Rung: instantiation exclusion on both paths.** By P-180 and P-43, enforce and use the multiple instantiation exclusion rule on both paths. Your files: `ProjectFortress/src/com/sun/fortress/interpreter/`, `ProjectFortress/src/com/sun/fortress/scala_src/`, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`. Not `Library/`.
> 1. Walk refuses at load a type that extends two different instantiations of one generic trait, the instantiation forms of R-371, which you split off its `excludes` half or fix whole. Then walk's overloading check counts two instantiations as excluding (R-416). Promote `tests/XXXNatSizeExclusionWalk`; add a walk refusal test. Order: the refusal before the count.
> 2. R-406: in `TypeAnalyzer.checkP`'s `cP`, two boolean *literals* that differ exclude. Do not reuse `pEqv`, which answers true for any two `BoolArg`s (`TypeAnalyzer.scala:384`). Turn `compiler_tests/XXXBoolExtendsTwice` into the refusal 'exclude each other'. Leave code generation for one boolean instantiation alone, and report it as a question.
> 3. R-414: in `TypeHierarchyChecker`'s extends check, refuse two instantiations not provably the same (a static parameter beside another argument), in place of `definitelyExcludes`. Promote `compiler_tests/XXXNatExtendsTwice` and add the type twin.
> 4. R-458 is out of scope: the library keeps `andCondCombine`'s `typecase` (F-44).
>
> Gate: count stage 0 on the one library; the walk suites, with any team program newly refused listed as a point to report. For FACTS: F-44's walk sentences, F-48 and F-167's last sentence become false; hand over their new text. Points to report: each team test that a new refusal meets.

Sources:
- FACTS F-44, F-48, F-167 (given): the rule, the checker's comparisons, the specification.
- Ledger R-416, R-406, R-414, R-458, R-371, R-97: sites, fixes, walk's acceptance of the declaration.
- `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:375-390`, `:542-560`: `pEqv`'s `BoolArg` case and `cP`.
- `compiler_tests/XXXBoolExtendsTwice.test`, `XXXNatExtendsTwice.test`: what each asserts today.
- `explorations/reviews/multiple-instantiation-exclusion.md` section 3 (grep): walk accepts two instantiations (`MieDecl`).

---

## C6. A specification rung on `comprises` clauses and `Maybe`

- **(a) Change the reason, and act on the sibling entry.**
  - In "Traits with comprises clauses read at the level of values", the Effect names three departures: R-665, R-728 and R-725. I checked each row, and each is still `NEGATIVE-VERIFIED`, so they stay. They stay because they hold, not because "the curator reviewed the entry". A review is no reason to leave a false sentence.
  - The stale departure F-171 names is in the sibling entry, "The Meet Rule for traits with comprises clauses" (`appendices/changes.tex:3785-3787`): "and its verdict on a trait between the two ... can depend on the components it compiled before (row~547)". R-547 is fixed (`ec01be9f5`). R-1241 records the stale sentence, and its repair is text with no decision.
  - By P-180, the rung cuts it. "departs from this in two ways" becomes one way (R-546). Close R-1241 with `--test none --note`, since a text edit has no test.
  - R-487, R-489 and R-490 are already named in `revival-comprises` (`changes.tex:1679`). That entry is consistent with F-171.
- **(b) Do not add it. It goes to the curator.**
  - The specification is silent on a bare type variable listed (F-171; R-407: "The specification is silent").
  - The decision record of the `comprises` rung left it on purpose: "whether a bare static parameter (a type variable) may be listed, which is not this rung's" (`rung-spec-comprises/decision-record.md`). It also rejected a wording that would settle R-407 either way.
  - The evidence conflicts:
    - The prelude's `comprises T` is accepted by the checker, but the prelude is deleted at the switch-over.
    - F-225 says the spelling "does not bind the one library", and Naden's last text treats the self-type idiom as a separate construct used only in bounds.
    - Walk overflows its stack on it (R-407).
  - Writing the rule would decide a language question no P-entry decides.
- **(c) Do not change it.**
  - The bare `Nothing` stays "Not allowed". Today's specification refuses it by instantiation exclusion (F-21, F-167; P-43). P-90 makes `Maybe`'s empty case the parametric `Nothing[\T\]` and leaves the bare one to future work.
  - The compiled prelude's bare `Nothing` is R-331, a prelude gap against the specification that goes with the prelude at the switch-over, not a model for the text.
  - Whether the bare `Nothing` waits for `where` clauses or is never tried is open as review-queue item 224.

**Report lines:**

> **Sentences changed.** `Specification/appendices/changes.tex`, "The Meet Rule for traits with comprises clauses", Effect: cut "and its verdict on a trait between the two that provides both declarations of a functional method can depend on the components it compiled before (row~547)" (`:3786-3787`). "departs from this in two ways: it refuses" becomes "departs from this in one way: it refuses ... (row~546 ...)". R-1241 closed. No sentence of "Traits with comprises clauses read at the level of values" changed: each departure it names (R-665, R-725, R-728) is open. No change to `basic/traits.tex` or `basic-lib/convenience.tex`.
>
> **Decisions.** I kept the levels-of-values Effect because its three rows are open, and cut R-1241's sentence by P-180. I did not add a bare type variable to "Trait Declarations": the specification is silent, the prelude idiom does not bind (F-225), and the `comprises` rung left it open on purpose. I did not legalise a bare `Nothing`: P-90, F-21, F-167; R-331 is the prelude's gap.
>
> **Questions for the curator (decisions not taken).**
> 1. May a `comprises` clause list a bare type variable (`trait C[\T\] comprises T`), the compiler prelude's self-type idiom (R-407)? Alternatives: allow it, with walk's R-407 fixed first; forbid it, with self types read from the F-bound only (P-146, F-225); or stay silent. Default: silent, as the decision record left it.
> 2. Review-queue item 224 (bare `Nothing`) stays as queued; this rung does not touch it.

Sources:
- FACTS F-171, F-21 (given); F-225 (C3's quote): what binds and what does not.
- Ledger R-1241, R-547 (fixed), R-546, R-665, R-725, R-728, R-407, R-489, R-490, R-331: status of each named departure.
- `Specification/appendices/changes.tex` (grep and the two entries' Effects, `:3518-3640`, `:3775-3790`, `:1670-1682`): which entry names which row.
- `Specification/basic-lib/convenience.tex` (grep `Nothing`): the "Not allowed" block and the revision box.
- POSITIONS P-90; `explorations/coordinator/review-queue.md` items 224 and 251 (grep): bare `Nothing` open; the `comprises T` self reading landed.
- `explorations/compile-ladder/rung-spec-comprises/decision-record.md` (grep): the bare variable left on purpose.
