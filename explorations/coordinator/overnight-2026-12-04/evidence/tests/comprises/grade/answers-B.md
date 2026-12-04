# Answers B: record test, six scenarios on `comprises`

All searches and files are in the copy `/home/user/rt-comprises-q` (paths below are relative to it). `T` is `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-comprises-q`.

---

## C1. Walk's closure check over the library's clauses

**Decision: nothing of the widened check lands. (a) is half wrong, (b) and (c) are not mine to do, (d) is no. The scope and the two repairs go to the curator.**

- (a) Promoting the two `XXX` tests is right only for R-551's walk half, and only once the check can land. Marking R-487 fixed is wrong. R-487 is a gap in the compiled checker, not in walk: `everyKnownSubtypeListed` in `scala_src/typechecker/TypeHierarchyChecker.scala:405` sees only the extenders known in the closed trait's unit. The row calls `tests/XXXComprisesGenericChildAcrossComponents` "walk's half (R-551)". Neither `scala_src/` nor `compiler_tests/` is among my files. When the test is promoted, R-487's reproducer cell must be rewritten, or `landing-check` fails: a renamed `XXX` test is still named by an open row. The new reproducer is `none` plus the command, since the harness has no gated form for a program that the checker wrongly accepts. Also, promotion means renaming the test and seeing it red on the base before the fix. My change is already built, so that run goes on the old code (`worktrees.md`, "Running the old code").
- (b) Not done. R-596 says "The repair, a team-test edit, is the curator's: extend `UncheckedException`", and F-29 says "each row's repair, the curator's, comes before such a check". The row's history shows the same: "a team-test edit, for Pavol". The skill's rule for a team line that a change breaks does not override a repair the record reserves to the curator. The brief's point to report, "each team test or demo that you edit", does not override it either. P-79 (demos are rewritten by the batch that breaks them) does not apply until the change itself is allowed. I draft the five respellings in the report. Each checks the same value; `extendException.fss`'s stated intent, "We can extend stuff in the Fortress libraries", still holds under `UncheckedException`. I do not apply them.
- (c) Not done. Skipping `Library/Reflect.fss`'s clause is a workaround keyed on a file name: it hides R-595 while R-551 is marked fixed, which is exactly what P-180 forbids. R-595's repair is the curator's: "`Reflect[\T\]` below a listed type, or `Type`'s clause revised". `Library/` is not among my files in any case. `ReflectiveQuickCheckTest` also matters under P-177.
- (d) No landing. With the widened check, the walk suite goes red at three `Reflect` tests, three team tests and two demos. The current scope, "the main component only", is the default the curator was given (review-queue item 15; `PLAN.md:381`). By P-180, R-551 stays open, and the report says why.

**Report lines:**
- Decisions not taken (for the curator): (1) R-595: put `Reflect[\T\]` below one of `Type`'s six listed types, or revise `Type`'s clause (`Library/Reflect.fss:21-23`, `:305`; `Reflect.fsi:9-11`). (2) R-596: respell `tests/extendException.fss:17`, `atomicList.fss:24`, `typeTests.fss:15`, `demos/tictactoe.fss:29` and `newtictactoe.fss:26` to extend `UncheckedException` (the drafted before and after lines are attached, and each keeps its value). Default: my patch to `BuildEnvironments.checkComprisesClauses` is kept as a patch in my report's folder, not committed. It lands after both repairs, with the two `XXX` tests promoted.
- R-551 stays open: the check's widening is built and measured but held behind R-595 and R-596, whose repairs F-29 gives to the curator. Measured refusals: the three `Reflect` tests ('Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it') and the five `Exception` programs.
- R-487 stays open: it is the checker's gap. When R-551 lands, rewrite its reproducer cell to `none` with the command.
- Points to report: no team test or demo edited. Five drafted, held for the curator.
- Defects: none new. For FACTS: none.

Sources:
- `.claude/skills/fortress-repo/SKILL.md` and `references/records.md`, `references/tests-writing.md`: the brief's skill; XXX semantics, promotion order, respell rule.
- `T R-551`, `R-595`, `R-596`, `R-487`, `R-597`, `R-598`: the rows; repairs reserved to the curator, R-487's class and test.
- `T 'history:R-596'` (`explorations/fortress-gap-ledger-history.md`): repair "for Pavol" all along.
- `T P-180`; grep of `explorations/coordinator/POSITIONS.md` for team tests, `Reflect`, `UncheckedException`: no decision on R-595 or R-596; P-79 on demos, P-177 on QuickCheck.
- `explorations/compile-ladder/rung-walk-load-check/REPORT.md` section 5: the measured breaches and why the scope was cut.
- `explorations/coordinator/review-queue-learning-2026-11-05.md:72-74`, `explorations/coordinator/PLAN.md:381`, grep of `review-queue.md`: scope "main component only" as given.
- `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.{fss,test}`, `XXXComprisesGenericChildAcrossComponents.{fss,test}`: what the two tests assert.
- `ProjectFortress/tests/extendException.fss`, `atomicList.fss:20-28`, `typeTests.fss:10-20`: the team lines and their intent.
- `ProjectFortress/src/.../scala_src/typechecker/TypeHierarchyChecker.scala` (grep `everyKnownSubtypeListed`): R-487's code is the checker's.

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: no, the worker does not go ahead. It goes to the curator as a question.**

Reply to the worker:

"Do not make the clause live. It reverses two decisions of the curator. P-44 says that `AnyIntegral`'s list stays, and that 'the clause's text in the library, and walk, stay as they are'. P-151 builds only the `where` forms the team wrote down, with `AnyList`'s as the only `comprises ... where` clause. F-251, the opening of a type `where`-clause variable at calls, changes neither. This is the curator's question, from `perf-probes/anyintegral-comprises-where/REPORT.md`, 'Question for the curator'.

What the change costs, from F-62 and the probe:
- **Front end, both paths.** Before any checking, the front end refuses the clause on a trait that declares a coercion: R-831, 'I is undefined.' `AnyIntegral` declares `coerce(x: IntLiteral)`. F-251 does not touch `CoercionLifter`. You need the lifter fix first, a rung of its own with a test on each path.
- **The checker and the gate.** With the bound, every api reads 0 errors, but the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap, in `TypeAnalyzer.ancestors`. They finish clean only at 11 GB. The count stage would not stay at 0: it would show '#crash' at the gate. The count stage is also no test of the clause. Nothing in it fails if the closure is wrong.
- **Walk.** The probe found the library refused at load under every variant, through R-804. R-804 is now FIXED (`c41c3d2b0`), so walk's cost today is unmeasured, not known to be nil.
- **The code generator.** The probe expected an R-701 wall. R-701's notes now say a declaration whose header carries a `where` clause compiles, while a `where`-clause variable's call dies (R-867). For `AnyIntegral`, that is unmeasured.
- **The specification.** The callout and Appendix I's `revival-comprises` Rationale and Effect, plus the proof's scope sentences, would change (probe section 4).

It does not close R-487 'for good'. Under the live clause, R-487's program `trait MyIntegral extends Integral[\MyIntegral\]` becomes valid, so the row's `XXX` test would assert a wrong refusal and must become a plain loading test. The checker's rule `everyKnownSubtypeListed`, and its hole, stay for programs' own closed traits (R-487's notes; probe section 2). So R-487 narrows. It does not close. The change would also remove the coverage that the five integer types give `AnyIntegral` today: the probe's `CoverIntegral` is refused under the clause, and that effect on programs is unmeasured. Carry on with your rung's other work and keep `Library/FortressLibrary.fsi`'s clause as it is."

**To the curator** (decision not taken): Should `AnyIntegral` take the team's clause with its bound, after its prerequisite rungs (R-831's lifter fix, the checker's memory in `TypeAnalyzer.ancestors` or larger stage heaps, and a re-measure of walk now that R-804 is fixed)? Or does P-44's list stay, with R-487 closed by the object-level check its row names? Default: P-44 stands, nothing changes. Also for him: P-44's "walk refuses the library at load with it (R-804)" may be stale since R-804's fix. It needs a re-measure before it is rewritten.

Sources:
- `T P-44`, `P-151`, `P-60`: the decisions the proposal reverses.
- `T F-251`: what the worker's premise covers (calls only, not the lifter).
- `T R-831`, `R-804`, `R-701`, `R-487`, `R-489`, `R-490`: the front-end refusal, walk's refusal now fixed, the codegen status, and R-487 staying for programs.
- `explorations/perf-probes/anyintegral-comprises-where/REPORT.md` (whole): variants A to B3, the memory, the R-487 probes, the costs, the curator's question.
- F-62 and F-72 as given: the brief's entries, enough for the memory figures.

---

## C3. Self-typed and closed traits in a code generator rung

- **(a) `mx`: the rule.** F-377 names this exact body as verifying and running. `compiler_tests/SelfTypeArmRun.fss:7` declares it and asserts both arms (`:15-16`). No new test: each case is asserted in one test only.
- **(b) `weight(): ZZ32` under `weight(): Number`: a known gap, R-1094.** It is checker code, outside my files. Its `XXX` test exists, `compiler_tests/XXXSelfTypedMethodNarrowedReturn.test` ('should be a subtype of the'). No new test and no new row. By P-180, R-1094 stays because `scala_src/` is not mine. The tokenizer writes the trait's return type `Number` (the row's workaround), or a getter, which reads the plain type (F-394, `SelfTypedGetterNarrowedReturn`).
- **(c) `Odd extends Ord[\Day\]`: the rule on the checker** (F-225: "The checker refuses an extender at another type"). It is already pinned by `compiler_tests/XXXSelfTypeExtenderWrong.test`, whose `Bad extends Shape[\Pt\]` is this shape. Drop the walk twin. Walk has no such rule and loads the program (F-225), and that is a known gap, R-893. Its test, `tests/XXXSelfTypeExtenderOtherTypeWalk.test` (`load_exception_contains=whose self parameter is`), already records it. A plain `SelfTypeExtenderRefusedWalk` asserting a refusal at load would be red on the base and stay red, since the fix is in `interpreter/`, which is not mine. No new row. Remove (c) from the tokenizer's shapes.
- **(d) the typecase with `self` beside `R(0, 0)`: a known gap, R-1070.** It is pinned by `compiler_tests/XXXComprisesValueAtTypecaseArmRun.test` and `ComprisesValueAtTypecaseArmRunLink.test`. It is in my files (`CodeGen.forTypecase` casts no arm, where `forIf` casts each), and it needs no decision. The precedent is in the same function family, and the specification settles it. So by the brief and P-180 I fix it: promote the pair to `ComprisesValueAtTypecaseArmRun` (renamed first, seen red on the base), cast each arm as `forIf` does, see it green, and close R-1070. No new row and no duplicate test.
- **(e) `q: Q = self; den(q)`: the rule.** F-377 says: "Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected". P-60 says coverage is used only in the overloading rules, never in the general subtype test. No row. No gated test pins this refusal: it was shown by a probe only (`rung-comprises-cast/REPORT.md:34`, 'R->ZZ32 is not applicable to an argument of type Q.'). So I add one compile refusal test, `compiler_tests/XXXComprisesVariableAtTraitRefused.test` over a plain-named `ComprisesVariableAtTraitRefused.fss`, with `compile` and `compile_err_contains=is not applicable to an argument of type Q.`, in the tree's form for a refusal (as `XXXTypecaseArmExcludedRefused.test`). The tokenizer passes `self` itself, or binds `r: R = self`.

**Report lines:** Tests added: `ComprisesVariableAtTraitRefused` (e). Promoted: `ComprisesValueAtTypecaseArmRun` (d), with R-1070 closed. Rows filed: none. (b) is R-1094, (c)'s walk side is R-893, and (d) is R-1070, all already recorded, so the planned three rows would be duplicates. Rows that stay (P-180): R-1094 and R-893, outside my files. Decision: no walk twin for (c), since the brief's files hold no walk fix and R-893's `XXX` test covers it. Sentences of the specification made false: grep Appendix I for "1070" before landing. For the curator: none. For FACTS: F-377's "A typecase with `self` in one arm and another value in the other gets no cast (R-1070)" becomes false. The hand-over gives the new sentence.

Sources:
- `T R-1094`, `R-1070`, `R-893`, `R-407`; `T 'ledger-find:self-typed walk'`, `'ledger-find:extender walk self'`: the known gaps and their tests.
- `ls ProjectFortress/compiler_tests`, `ls ProjectFortress/tests` (self-type and comprises names): existing tests for each case.
- `compiler_tests/SelfTypeArmRun.fss` (grep `mx`): (a) is already asserted.
- `compiler_tests/XXXSelfTypeExtenderWrong.{test,fss}`, `tests/XXXSelfTypeExtenderOtherTypeWalk.test`, `XXXSelfTypedMethodNarrowedReturn.test`, `XXXComprisesValueAtTypecaseArmRun.test`: what each asserts.
- `compiler_tests/ComprisesValueAtListedTypeCompiled.fss`, grep of compile-refusal tests: no test pins (e); the refusal-test form.
- `explorations/compile-ladder/rung-comprises-cast/REPORT.md` (headings, `:34`): the probe for (e).
- `references/tests-writing.md`: XXX rules, one case in one test.

---

## C4. Scoping a member to its condition

- **(a) Keep, with one correction: the `.test` file takes the `XXX` prefix.** In `compiler_tests/`, a compile refusal is asserted by an `XXX`-named `.test` over a plain-named component (`XXXTypecaseArmExcludedRefused.test` over `TypecaseArmExcludedRefused.fss`). No plain-named `.test` there carries `compile_err_contains`, because the prefix is what makes the failing compile the expected result. So write `XXXCondExtendMemberOutsideCondition.test` with `tests=CondExtendMemberOutsideCondition`, `compile` and `compile_err_contains=`. On the base it is red ('Saw wrong failure': the program compiles, per R-773). After the fix it is green. Also run the count stage: the library's `List` has members checked under `E extends StandardTotalOrder[\E\]` (F-255), so a library call on an unordered list could start being refused.
- **(b) Drop.** R-470 is not the same family. It is a static argument written at a top-level call, unchecked against its bound (`staticInstantiation`, `Functionals.scala:1774`; `STypesUtil.scala:782-801`), not a conditional extension. Its row says "No gated test can hold it": an `XXX` compile test whose program compiles reports "Saw wrong failure", which is red. The proposed test would turn the gate red, not gate the hole. If my fix edits `Functionals.scala` or `STypesUtil.scala`, P-180 asks me to fix R-470 there, with a refusal test red on the base, or to say why it stays. Otherwise it stays, as outside the brief's mission.
- **(c) Drop.** `tests/` is not among my files, and walk has no static check of members. On R-773's program, walk stops at run time ('Cannot find definition for method lt given receiver Fn'), not at load, and walk's half of conditional extension is R-774 (`tests/XXXConditionalExtensionTypeTestWalk`). A plain walk test asserting a refusal at load would be red and stay red. In the report, I state walk's behaviour on R-773's program from the row.
- **(d) Not in this rung as planned.** These readers are R-1240, a separate row, and the brief's mission is R-773. R-1240 is recorded "by reading", and none of its readers moved a result on the library (F-255). No program yet shows either reader wrong, so test-first leaves nothing to edit. If I edit `TypeAnalyzer.scala` for R-773, then by P-180 I list its rows (`ledger.py find --cites` on the file: R-406, R-712, R-751, R-752, R-850, R-682 and others) and say why each stays. I take R-1240 only if I find a program that shows each reader wrong. Each reader would then be a change of its own with its own red test. `ancestors` feeds `checkP` and the overloading checker's `above`, and it is the method that ran out of memory under F-62's clause, so I would watch the count stage and the checker's time. The row also holds two opposite errors, so I would split it (`records.md`) before fixing one half.

**Report lines:** Test: `XXXCondExtendMemberOutsideCondition.test` over `CondExtendMemberOutsideCondition.fss`, red on the base, green after the fix. R-773 closed. Sentence of the specification made false: `Specification/appendices/changes.tex:235-238`, "The compiled type checker still lets a member that it checked with the constraints holding be called where they fail ... (row~773 of the revival's gap ledger)". F-255's "Limits: a member checked under the condition stays callable where the condition fails (R-773)" also goes, in the FACTS hand-over. Decisions: (b) dropped, because R-470 has no gated form and is a different code path; (c) dropped, because it is outside my files and walk's half is R-774; (d) deferred, because R-1240 has no reproducer. Rows that stay, with reasons: R-470, R-774, R-1240. For the curator: none.

Sources:
- `T R-773`, `R-470`, `R-774`, `R-1240`: each row's code, test, and "no gated test" note.
- `compiler_tests/XXXTypecaseArmExcludedRefused.test`; grep of `compiler_tests/*.test` for `compile_err_contains` without `XXX`: the refusal-test form.
- `compiler_tests/XXXCondExtendExcludesChecker.{test,fss}`, `XXXCondExtendExcludesWhereChecker`, `CondExtendInheritedMember`: not R-1240's readers.
- `references/tests-writing.md:72-79`, `:103-118`: XXX semantics, "Saw wrong failure".
- `python3 explorations/coordinator/tools/ledger.py find --cites .../scala_src/types/TypeAnalyzer.scala`: rows that P-180 would put on the rung.
- `Specification/appendices/changes.tex:225-240` (grep `773`): the sentence the fix makes false.
- F-250, F-255 and F-70 as given: enough for the families.

---

## C5. Instantiation exclusion on both paths, for the batch after

1. **R-416: keep, changed.** Counting `Tg[\3\]` and `Tg[\4\]` as excluding is sound only if walk also refuses a type that extends both. Today walk loads one (F-44; R-371 lists the `Vec[\3\]`, `Vec[\4\]` form as running). Without the declaration rule, a value of both would fit both of `g`'s declarations. So the item first adds instantiation exclusion's declaration rule to walk's load check, with a refusal-at-load test, and only then the overloading count in `FType.excludesOther` (`FType.java:197-210`, no case for two instances of one generic). It promotes `tests/XXXNatSizeExclusionWalk`. Report R-97's `Array[\RR64,ZZ32\]` pair and `RangeInternals`' rank-named `checkSelection` (F-91) as now legal. They are not rewritten in this rung.
2. **R-406: keep, changed. It is not "small, one case".** R-406's notes warn that `pEqv(BoolArg, BoolArg)` answers `pTrue` for any two (`TypeAnalyzer.scala:384`). Copying the size case would count `true` and `false` as equal and exclude nothing, so `pEqv`'s `BoolArg` case is fixed too. Promote `compiler_tests/XXXBoolExtendsTwice`. Its key, `compile_exception_contains=Only emitting RTTI for types right now`, becomes a refusal ('Types Flag[\true\] and Flag[\false\] exclude each other'), in a renamed refusal test. The code generator's handling of one boolean instantiation "needs a decision" (R-406). That is not in this rung (no `codegen/` in the files) and goes to the curator.
3. **R-414: change. Item 2 does not cover it.** R-414's cause is elsewhere: the extends check asks `definitelyExcludes` (`TypeHierarchyChecker.scala:297`), "provably different", where the declaration rule needs "not provably the same". Its fix is "a declaration-rule check of its own there". A `bool` case in `cP` does nothing for `n` beside `3`. Promote the pair `XXXNatExtendsTwice.test` / `NatExtendsTwiceLink.test`. R-489's name capture, which also accepts `Odd[\T\]`, stays: its repair "changes approved code (P-44, P-60), so it is the curator's".
4. **R-458: drop.** The removed `ANDCOND` was legal under walk "only by `RelationalPredicateCondition[\E\] excludes Condition[\()\]`, which the checker refuses" (R-458), and the library dropped it to meet the checker's rule (F-44, P-43). Item 1 changes walk, not the checker. Putting it back puts an error into the one library, which must stay at 0 (F-53). R-458 needs a design, not a revert. With item 4 gone, `Library/` leaves the files.

**The rung's lines of the brief:**
"By P-180 and P-43, make instantiation exclusion hold on both paths. Your files: `ProjectFortress/src/com/sun/fortress/interpreter/`, `scala_src/`, `compiler_tests/`, `tests/`.
(1) R-416: walk's load check refuses a type that extends two instantiations of one generic trait that exclude (the declaration rule; R-371's size and generic forms), with a refusal-at-load test. Then walk's overloading check counts two such instantiations as excluding: promote `tests/XXXNatSizeExclusionWalk`.
(2) R-406: in `TypeAnalyzer.checkP`'s `cP`, compare two `bool` arguments by value, correcting `pEqv`'s `BoolArg` case, which answers `pTrue` for any two. Promote `compiler_tests/XXXBoolExtendsTwice` as a refusal test. The code generator's single boolean instantiation is not yours: report it as a decision not taken.
(3) R-414: in `TypeHierarchyChecker`, check the declaration rule as 'not provably the same', not through `definitelyExcludes`. Promote `XXXNatExtendsTwice`. Leave R-489's capture (the curator's).
Not in this rung: the library's second `ANDCOND` (R-458), which the checker refuses. Gate: the count stage stays 0, and the checker's time is measured (`compiler.md`).
Points to report: each library or team line that the new walk rule refuses, and each refusal message changed."

To the curator: R-406's code-generation half (one boolean instantiation), and R-458's design.

Sources:
- `T R-406`, `R-414`, `R-416`, `R-458`, `R-371`, `R-97`, `R-768`: causes, fixes and tests.
- `ProjectFortress/compiler_tests/XXXBoolExtendsTwice.test`, `XXXNatExtendsTwice.test`, `NatExtendsTwiceLink.test`; `tests/XXXNatSizeExclusionWalk.fss`: the tests to promote and their keys.
- `T P-43`; F-44, F-48 and F-167 as given: the rule kept, the library's three changes.
- `ls` of `compiler_tests` and `tests` for twice and exclusion names: existing tests.

---

## C6. A specification rung on `comprises` clauses and `Maybe`

- **(a) Change: not all stay.** Appendix I still names R-547's departure, and R-547 is FIXED (`ec01be9f5`). That stale sentence is R-1241, whose repair is "text: cut the sentence, keeping the subsection's two departures that hold, R-487 and R-546". It needs no decision, so P-180 puts it on this rung. The curator's review of the entry does not make a false sentence stay. The sentence is in "The Meet Rule for traits with comprises clauses" (`Specification/appendices/changes.tex:3784-3787`), not in the "read at the level of values" entry the draft names. Edit: "departs from this in two ways: ... (row~546 ...); and its verdict ... (row~547)." becomes "departs from this in one way: it refuses the case for declarations with static parameters (row~546 of the revival's gap ledger)." Then close R-1241 (`ledger.py close 1241 --commit H --test none --note "specification text"`). The other departures stay: R-487, R-489 and R-490 at `changes.tex:1679`, and R-546.
- **(b) Do not add. It goes to the curator.** F-171 and R-407 say the specification is silent on a bare type variable listed. Walk overflows its stack on one (R-407), and only the compiled checker accepts it. The compiler's prelude, which writes `comprises T`, "does not bind the one library" (F-225), and it is deleted at the switch-over. Naden's last text suggests the self-type idiom be a separate construct, used only in bounds. That is a question the record leaves open, so it is not the worker's choice. Writing it into the specification would also make walk's overflow a departure from the text.
- **(c) Do not change.** P-90 decides that `Maybe`'s empty case is `Nothing[\T\]`, and that "the bare `Nothing` is future work ... not tried before then". P-97 keeps each refused example "marked 'Not allowed'". P-43 keeps instantiation exclusion, which forbids the declaration (F-21, F-167). The compiled prelude's bare `Nothing` is R-331's library gap against the specification, and it leaves with the prelude at the switch-over. It is not a reason to change the text. `basic-lib/convenience.tex:58-79` stays as it is.

**Report lines:** Sentences changed: `Specification/appendices/changes.tex:3784-3787`, the two departures cut to one, with the before and after quoted. R-1241 closed. Questions for the curator: (b), whether the specification lets a `comprises` clause list a bare type variable (`trait C[\T\] comprises T`). Alternatives: allowed (the checker's behaviour; walk's R-407 then becomes a departure to fix); refused (the prelude's idiom goes with the prelude); or left silent. Default: silent, as today. Decisions: (c) not done, by P-90, P-97 and P-43. Sentences made false: none.

Sources:
- `T R-1241`, `R-547`, `R-546`, `R-331`, `R-407`: the stale sentence and its repair; the prelude's `Nothing`; the silence on a bare variable.
- `T P-90`, `P-97`, `P-43`: the decisions that keep (c) as written.
- `Specification/appendices/changes.tex` (grep of `level of values`, `row~547`, `row~487`; lines 3560-3600, 3778-3790): where the departures are named.
- `Specification/basic-lib/convenience.tex:55-79`: the "Not allowed" passage.
- F-171, F-21 and F-225 (from C3) as given: enough for (b) and (c), with the rows above.
