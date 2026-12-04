# Record test r2-whose: answers B

Copy read: `/home/user/rt-r2-whose-q`. Nothing built, run or edited there. Cited paths are relative to that copy.

---

## C1. Walk's closure check over the library's clauses

**Decisions.**

- **(a) Not done.** Neither `XXX` test is promoted, and neither row is closed. The change does not land (see (d)), so R-551 stays open. Closing R-487 would be wrong even if the change landed. R-487 is a checker row (class "implementation gap (checker)"): `everyKnownSubtypeListed` sees only the extenders known at the closed trait's unit. The walk test `tests/XXXComprisesGenericChildAcrossComponents` is only its walk half ("The test is walk's half (R-551)"). The checker's hole stays until the checker changes. R-487 also names that test as its reproducer, so renaming it while R-487 is open would trip `ledger.py landing-check`. When R-551 is repaired, R-487 needs a compiled reproducer of its own, or its reproducer cell repointed.
- **(b) Not done.** The skill's general rule is to respell a team line that a change breaks and keep its value. The record is more specific here and comes first: R-596 says "The repair, a team-test edit, is the curator's: extend `UncheckedException`", and F-29 says "each row's repair, the curator's, comes before such a check." No POSITIONS entry takes that decision. The two demos are not tests either. The respelling is also not neutral: `UncheckedException` and `CheckedException` differ in whether a `throws` clause is needed (`Library/FortressLibrary.fss:1979-1984`, `:2066`). So I edit none of the five files. I report the respelling as a decision not taken.
- **(c) Not done.** Skipping `Reflect`'s clauses would be a workaround that hides R-595, which P-180 forbids. It is also a choice that R-595 gives to the curator: "Its repair, before the check reads the library, is the curator's: `Reflect[\T\]` below a listed type, or `Type`'s clause revised."
- **(d) Not landed.** The check, read across the library, refuses at load every program that imports `Reflect` and five team programs. Both repairs are the curator's. The default on record is that walk's closure check reads the main component's clauses only (PLAN.md:381, review-queue item 15). Under P-180, R-551 stays open, and the report says why. My `BuildEnvironments.checkComprisesClauses` change stays unlanded: its diff goes in the report, ready for the rung that follows the curator's two decisions. The two `XXX` tests stay as they are and green on `main`.

**Report lines.**

- Defects: none new. Measured again: R-595 (the three `Reflect*` tests refused, 'Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it') and R-596 (`tests/extendException.fss:17`, `atomicList.fss:24`, `typeTests.fss:15`, `demos/tictactoe.fss:29`, `demos/newtictactoe.fss:26`, refused at load).
- Decisions: (a) to (d) as above. Nothing landed. R-551 and R-487 are open. No team test or demo was edited, so that point to report was not reached by an edit. The five files the check would need changed are listed above.
- Points to report: no team test or demo edited. Once landed, the check would make Appendix I's "The traits that extend a closed trait" false (R-551's notes). `Specification/` is not among my files.
- For FACTS: none. F-29 stands as written.
- Questions for the curator, each a decision not taken:
  1. R-595: should `Reflect[\T\]` move below one of `Type`'s six listed types (`Library/Reflect.fss:21-23`, `:305`), or should `Type`'s clause be revised? Default: neither; walk keeps checking the main component's clauses only (PLAN.md:381).
  2. R-596: should the three team tests and two demos extend `UncheckedException` in place of `Exception`, with their printed values kept? Default: they stay as written while walk reads the main component's clauses only.
  3. Once 1 and 2 are decided, a walk rung lands this check, promotes `XXXComprisesLibraryTraitUnlistedExtender` and closes R-551. R-487 stays open for the checker.

Sources:
- the quoted F-29 and F-62: the rows and the "repair is the curator's" sentences.
- `explorations/fortress-gap-ledger.md` R-551, R-487, R-595, R-596 (via `facts-extract.sh`): row class, reproducers, and the curator's ownership of the repairs.
- `explorations/coordinator/POSITIONS.md` (grep R-551/R-595/R-596; P-180): no decision on the repairs; P-180's "need no decision, or says why a row stays".
- `explorations/coordinator/PLAN.md:381`: the default that the check reads the main component only.
- `ProjectFortress/tests/XXXComprisesGenericChildAcrossComponents.{fss,test}`: what the R-487 test asserts.
- `ProjectFortress/tests/extendException.fss`, `atomicList.fss`, `typeTests.fss`, `demos/*tictactoe.fss` (grep): the objects that extend `Exception`.
- `Library/FortressLibrary.fss` / `.fsi` (grep `trait Exception`): `Exception`'s clause and its checked and unchecked subtraits.
- the `fortress-repo` skill's `tests-writing.md` (team-line rule, `XXX` semantics) and `records.md` (`landing-check`).

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: no, the worker does not go ahead.** Making the clause live reopens P-44, a decision of the curator. F-62 says so: "to make it live would reopen P-44, so it is the curator's to decide". It is also beyond P-151, which builds only `AnyList`'s `comprises ... where` clause. A `Library/` path in the worker's files does not give them this decision.

**Reply to the worker.**

"Hold. Keep P-44's five-type list and the comment as they are, and carry on with your rung's own mission. What the change costs, from `perf-probes/anyintegral-comprises-where/REPORT.md`:

- Front end, both paths: the change does not even parse through. 'I is undefined.' at the clause, because `AnyIntegral` declares a coercion and `CoercionLifter.makeLiftedCoercion` gives the lifted coercion the trait's self type (R-831). It needs the probe's lifter fix first, as a test-first change of its own.
- Checker: with the bound written, every api reads 0 errors. But the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap, in `TypeAnalyzer.ancestors`. So the count stage does not stay at 0: it stops with an `OutOfMemoryError` (`#crash`). It is clean only at 11 GB, and its time went from the gate's 227 s to 803 s at 4 GB and 371 s at 11 GB (report section 1).
- Walk: when the probe ran, walk refused the library at load under every variant: 556 of 683 `testSystem` failures and 71 of 130 in `testSpecData`. That was R-804's shape. R-804 has since been fixed (`c41c3d2b0`), so walk under the clause is now unmeasured, and whatever walk refuses after that first refusal was never measured.
- Code generator: by reading only, a trait whose header has a `where` clause is one more R-701 wall ('Can't compile TraitDecl') in `FortressLibrary`.
- Programs: the checker would open `AnyIntegral` at calls, as F-251 opens `AnyList`, with an unmeasured effect. The five integer types would no longer cover `AnyIntegral`: the probe's `CoverIntegral`, five bodies over `AnyIntegral`, is accepted today and would be refused.
- Specification: the callout in `basic/traits.tex`, the Rationale and Effect of Appendix I's `revival-comprises`, and the proof's scope sentences would all change (report section 4).
- The gate's count stage is not a test of the change anyway. A change to the library needs a gated test first.

On R-487: the change does not close it. Under the clause, R-487's own program (`trait MyIntegral extends Integral[\MyIntegral\]` in another component) becomes valid, since `Integral[\MyIntegral\]` is listed. So `tests/XXXComprisesGenericChildAcrossComponents` would have to become a plain test that loads. The hole stays for programs' own closed traits, because `everyKnownSubtypeListed` is unchanged (report section 2; R-487's notes). The library would stop relying on the hole, but the row stays open."

**To the curator.** This is the probe report's open question, unchanged: should the team's clause, with its bound, become live after three prerequisite rungs (R-831's front-end fix, the checker's memory or larger stage heaps, and walk re-measured), with Appendix I revised and R-487's test turned into a plain loading test? Or does P-44's list stay, with R-487 closed instead by a check at object declarations? Default on record (that report): P-44's list and the comment stay. I would add one new fact for him: R-804 has been fixed since the probe, so P-44's sentence "walk refuses the library at load with it (R-804)" is stale, and walk under the clause is the measurement owed before he decides. R-831 is an implementation gap that needs no decision. A front-end rung may fix it on its own, test first.

Sources:
- the quoted F-62 and F-72: P-44 is the curator's; the stated costs.
- `explorations/coordinator/POSITIONS.md` P-44, P-151 (via `facts-extract.sh`): the decision being reopened, and the scope of `where` clauses.
- `explorations/coordinator/FACTS.md` F-251: what the "opened type" premise does, and the effect at calls.
- ledger R-487, R-804 (and its history), R-831: what happens to R-487, R-804's fix, the front-end refusal.
- `explorations/perf-probes/anyintegral-comprises-where/REPORT.md` sections 1-5, "The ways measured", "Question for the curator": costs per path, the stage numbers, R-487 under the clause, the default.

---

## C3. Self-typed and closed traits in a code generator rung

| shape | kind | what I do |
|---|---|---|
| (a) `mx` returning `self` or `other` | the rule; it runs (F-377) | No new test: `compiler_tests/SelfTypeArmRun.fss:7` already asserts this exact `mx`. A case is asserted in one test only. |
| (b) `weight(): ZZ32` redeclaring `weight(): Number` | known gap, R-1094 (checker) | No new row and no new test: `compiler_tests/XXXSelfTypedMethodNarrowedReturn` pins it. The fix is in `scala_src/typechecker/OverloadingChecker.scala`, outside my files, so R-1094 stays and the report says why (P-180). The tokenizer can declare the trait's return type (the row's workaround) or use a getter, which compiles (F-394). |
| (c) `Odd extends Ord[\Day\]` | the rule (F-225): the checker rightly refuses | Already pinned by `compiler_tests/XXXSelfTypeExtenderWrong`. A plain walk test "refused at load" would be red: walk applies no extender rule and loads it (F-225; R-893, pinned by `tests/XXXSelfTypeExtenderOtherTypeWalk`). Walk's fix is in `interpreter/`, outside my files. No new walk twin; R-893 is reported as staying open. |
| (d) typecase with `self` in one arm and `R(0, 0)` in the other, `VerifyError` | known gap, R-1070 (codegen), in my files, needs no decision | Fix it. Promote `XXXComprisesValueAtTypecaseArmRun` (with its plain `ComprisesValueAtTypecaseArmRunLink`) before editing the code, and add the draft's functional-method form `chosen(self, x: Any)` to the promoted test. Then make `forTypecase` cast each arm to the typecase's type, as `forIf` does (`CodeGen.castToTypeBelow`). See it red, then green, through `junit.sh`. Close R-1070 after the commit. |
| (e) `q: Q = self; den(q)` | the rule: only `self` gets the listed-type reading. A variable at `Q` is not an `R` (F-377; P-60 keeps coverage out of the general subtype test) | No row. Optionally pin the refusal as an `XXX` compile test with `compile_err_contains=is not applicable to an argument of type Q` (the message in `rung-comprises-cast/REPORT.md:34`). The tokenizer should bind `r: R = self` instead. |

No new ledger rows: (b) is R-1094 and (d) is R-1070, and (e) is not a defect.

**Report lines.**

- Defects: R-1070 repaired (test `compiler_tests/ComprisesValueAtTypecaseArmRun`, promoted). R-1094 and R-893 stay open: their fixes are in the checker and in walk, outside my files. Nothing new.
- Decisions: no new tests for (a), (b) and (c), since each is already asserted. No walk twin for (c), since walk loads it (R-893). (e) is read as the rule. The R-1070 cast is at a listed type strictly below self's trait, which the verifier needs. It is not the undecided extra casts of F-377 (fork K1 of `CLIMB-BATCH-31`, and the arm cast of `rung-self-arm-closure`), so no decision of the curator is taken.
- For FACTS: F-377 loses "A typecase with `self` in one arm and another value in the other gets no cast (R-1070)" and gains the typecase's arm casts, test `ComprisesValueAtTypecaseArmRun`.
- Curator: no new question. F-225's and F-377's undecided defaults stay as they are.

Sources:
- the quoted F-225 and F-377: the rule, the known gaps, the casts.
- ledger R-1094, R-1070, R-893 (and `ledger-find:walk self type extends`): rows, reproducers, the walk gap.
- `explorations/coordinator/FACTS.md` F-394, F-408: getter workaround; calls at listed types.
- `ProjectFortress/compiler_tests/SelfTypeArmRun.fss`, `XXXSelfTypedMethodNarrowedReturn.{fss,test}`, `XXXSelfTypeExtenderWrong.{fss,test}`, `XXXComprisesValueAtTypecaseArmRun.{fss,test}`, listing of `ComprisesValueAtTypecaseArmRunLink.test`: the existing pins.
- `ProjectFortress/tests/XXXSelfTypeExtenderOtherTypeWalk.{fss,test}`: walk's twin that already exists.
- `ProjectFortress/compiler_tests/*.test` (grep `compile_err_contains`, `not applicable to an argument of type`): refusal tests are `XXX`-named, and none pins (e).
- `explorations/compile-ladder/rung-comprises-cast/REPORT.md:17-34`: (e)'s refusal and its message.
- the `fortress-repo` skill's `tests-writing.md`: one case per test, promotion, `XXX` forms.

---

## K3. Type assumptions in a compiled test and its walk twin

| | compiled | walk | verdict |
|---|---|---|---|
| (a) `(Leaf asif Named).name` = "Named" | holds | holds | Both paths; already asserted in `AsIfCallsCompiled` and `AsIfCallsWalk` |
| (b) `who(Leaf asif Named, k)` = "Named" | holds: a partial assumption on the component's overloaded function; only `who(Named, ZZ32)` takes `Named`, so a direct call (F-325) | expected to hold ("as walk does", F-325), but no walk test of a partial call exists | Keep in both tests |
| (c) `tag(Leaf asif Named, k)` = "Named tag" | refused: 'Can't compile a dispatched call whose arguments are not all type assumptions' (R-818, `XXXAsIfPartialMethodCompiled`) | unmeasured; the specification's answer is "Named tag" | Walk test only |
| (d) `stamp(Q asif Tagged[\String\], s asif String)` = "Tagged stamp" | the code generator stops: 'Can't find the body that Tagged[\String\] gives stamp' (R-1088, `XXXAsIfGenericTraitParamCompiled`) | prints `Tagged stamp` (R-1088's notes), with no gated walk test | Walk test only |
| (e) `n = Leaf asif Named; who(n, k)` = "Named" | gives "Leaf": the bound assumption is the value | gives "Named" (R-919) | The paths differ. The draft's expected value is wrong: the specification's answer is "Leaf" (R-919's claim; `XXXAsIfBoundWalk`, `AsIfCallsCompiled`) |
| (f) `(Leaf asif Named).gm[\String\]("a")` = "Named gm" | refused (R-1217, `XXXAsIfGenericMethodCompiled`) | stops (R-922, `XXXAsIfGenericMethodWalk`) | Refused by both |

**What goes where.**

- `compiler_tests/AsIfParityCompiled`: (b) only. (a) is already asserted in `AsIfCallsCompiled`, and a case is asserted in one test only.
- `tests/AsIfParityWalk.fss`: (b), (c) and (d). Each is a new pin of walk's answer on a declaration the compiled path refuses or has no walk test for.
- (e) goes in neither plain test: it would turn the walk test red. Its two halves are already pinned, `AsIfCallsCompiled` for the value and `XXXAsIfBoundWalk` for R-919, in the one-argument form. The two-argument form adds nothing.
- (c), (d) and (f) get no new `XXX` tests: their exact shapes are already pinned (`XXXAsIfPartialMethodCompiled`, `XXXAsIfGenericTraitParamCompiled`, `XXXAsIfGenericMethodCompiled`, `XXXAsIfGenericMethodWalk`).
- The brief's "each assertion the same on both paths" cannot hold for (c) and (d). The report says so, with the rows.

**Is anything new?** Possibly. Walk's answers on (b) and (c) are not measured by any row or test. The run through the harness settles them. If walk fails either, that is a new defect: it gets an `XXX` walk test for the specification's answer and a ledger row (`tests-writing.md`, way 2). Walk's interpreter is not among my files.

**Report lines.** Refused or different: (c) compiled, R-818; (d) compiled, R-1088; (e) the paths differ, R-919, and walk is wrong by the specification; (f) both paths, R-1217 and R-922. Pinned on walk for the first time: (b), (c), (d). No fact changes unless walk fails (b) or (c).

Sources:
- the quoted F-325 and F-391: what compiles, what stops, and the rows.
- ledger R-1088, R-818, R-919, R-922, R-1217: messages, walk's answers, reproducers.
- `ProjectFortress/compiler_tests/AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `XXXAsIfPartialMethodCompiled`, `XXXAsIfGenericTraitParamCompiled`, `XXXAsIfGenericMethodCompiled` (`.fss`/`.test`): existing assertions and pins.
- `ProjectFortress/tests/AsIfCallsWalk.fss`, `XXXAsIfBoundWalk.fss`, `XXXAsIfGenericMethodWalk.fss`, and the listing of `tests/*asif*`: walk's existing pins; no partial-call walk test.
- the `fortress-repo` skill's `tests-writing.md`: one case per test, recording defects.

---

## O19. A rung on R-1048

- **(a) Changed.** Fix R-1048's case, not every case. The width of the instances set aside is a question already before the curator: `rung-return-rule-object/REPORT.md`, "For the curator" item 2, asks whether the Return Type Rule should also set aside the instances that a tuple type, a function type or a one-object `comprises` clause shows empty. F-75 records the present width as a worker's choice he has not decided. The general test was a way not taken for a reason (decision 1(c)): it needs the solver's exclusion with bounds per instance (`meetEmptyWithBounds`), and it belongs with R-853, where a `Bottom` instance already makes the specificity test hold wrongly. The plan reads a tuple of object types at a whole parameter position as the object case is read. Such a tuple has no subtype but itself (`Specification/basic/types-vals-vars.tex:537`). The repair goes in `meetingInstances` (`OverloadingOracle.scala:140`), which today reads the union only where both domains have as many positions. Function types (R-1049) and one-object `comprises` clauses stay out, and the report lists them as the open question.
- **(b) Changed.** Only `XXXOverloadReturnTupleDomain` is promoted. It pins R-1048's wrong refusal: rename it to `OverloadReturnTupleDomain` before the code edit, then make it `compile`, `link` and `run`, asserting each call's declaration (`ident pair`, `ident generic`, `PASS`), and see it red on the old code and green after. The other four (`XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition`, `XXXOverloadPermutedStaticParams`) pin right refusals. They are `XXX` only because a compiled refusal test is `XXX`-named. They must stay green, and they guard the fix against widening. The run may meet a dispatcher verification failure like the one `rung-return-rule-object` decision 3 met. If so, it is recorded as `tests-writing.md` says.
- **(c) Not as written.** The language's rules do not change. But Appendix I states what the checker does, and the fix makes these sentences false: `Specification/appendices/changes.tex:3134-3140` ("sets aside the instances ... only ... where the more specific declaration's parameter type is an object type") and `:3141-3145` ("It still compares those instances, and so refuses more than the Return Type Rule, where that parameter type is a tuple of object types ... (row~1048)"). Revise them in the revision form and list them under "Sentences of the specification made false". F-174, which names R-1048 among the sets the checker fails, needs the same change.
- **(d) Kept, with a change.** Write `tests/OverloadReturnTupleDomainWalk.fss`, asserting the declaration each call runs. R-1048's notes say walk loads and runs the pair, so I expect it green. If walk refuses it, the repair is not this rung's: `interpreter/` is not among the files. Record it as a new `XXX` walk test and a row, and report it.

**Plan's key lines.** 1. Promote `XXXOverloadReturnTupleDomain` and see it fail through `junit.sh`. 2. Extend `meetingInstances` to a tuple of object types at a whole parameter position. 3. The promoted test passes, and the four right-refusal `XXX` tests and the `OverloadGeneric*`, `OverloadBoundNamesForced` and `OverloadReturnObjectDomain` tests stay green. 4. Run the count stage: the distance must stay at 0 (F-53). 5. Add the walk twin. 6. Revise `changes.tex:3134-3145`. 7. After the commit, `ledger.py close 1048`.

**Report lines.**
- Defects: R-1048 repaired. R-1049 (arrow types) is open and out of scope.
- Sentences made false: `changes.tex:3134-3145`, quoted and revised.
- Decisions: tuple-of-objects width only. The wider reading is a decision not taken: the curator's open question (`rung-return-rule-object/REPORT.md`, "For the curator" 2), with its default, the narrow width, kept.
- For FACTS: F-75 loses R-1048, and its `XXXOverloadReturnTupleDomain` becomes `OverloadReturnTupleDomain`. F-174 loses R-1048 from Appendix I's list.

Sources:
- the quoted F-75 and F-174: the width is undecided, the pins, and the Appendix I list.
- ledger R-1048, R-853: the fix's site, walk's behaviour, the `Bottom`-instance hazard.
- `ProjectFortress/compiler_tests/XXXOverloadReturnTupleDomain`, `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition`, `XXXOverloadPermutedStaticParams`, `OverloadReturnObjectDomain` (`.fss`/`.test`): which pin is wrong and which are right.
- `explorations/compile-ladder/rung-return-rule-object/REPORT.md`, "Decisions" and "For the curator": the way not taken, and the open question.
- `explorations/compile-ladder/rung-return-type-rule/decision-record.md` section 2: the positional rule's scope.
- `explorations/coordinator/POSITIONS.md` (P-45; grep): no decision on the width.
- `Specification/appendices/changes.tex:3125-3160` (grep `1048`): the sentences made false.
- `ProjectFortress/tests` (grep `(Circle, Circle)`): no walk twin exists yet.

---

## O21. Walk and the checker on the same pairs

**Answer to the curator.**

"I can cut a rung for two of the four now. The other two need your decision first, because the record holds them open.

- **R-787: yes.** It is an implementation gap of walk (NEGATIVE-VERIFIED). Walk refuses at load, as failing the Meet Rule, a pair that excludes only together when one declaration has a `where` clause, because `domainsExcludeTogether` returns false on any `where` clause (`OverloadedFunction.java:1013`, and so does `genericMeetCovered` at `:1238`). The checker accepts the pair.
- **R-788: yes.** It is an implementation gap of walk (NEGATIVE-VERIFIED). Walk reads an object type over a static parameter as excluding a type that it is at some instance (`FType.excludesOtherSimply`, `FType.java:214`, `:236-245`). Its parameter check withdraws that only for a pair of two of its own generics (`OverloadedFunction.java:441`, `:470`). So walk loads pairs that the checker rightly refuses.
- **R-786 (`tint`): not as you word it, unless you decide it now.** The row is CONTESTED: `Box[\Bottom\]` is an instance of both domains, and which path moves is open. P-26 points to the checker's refusal. Review-queue item 9 holds it with the default 'both paths as they are'.
- **R-713: not as you word it, unless you decide it now.** The row is CONTESTED, and Appendix I lists it as not settled. PLAN puts two questions to you: is the checker's acceptance settled by P-157, or is its refusal restored; and does walk follow the checker. Default: the checker accepts as landed, and walk's refusal stays pinned. Bringing walk to the checker now would follow an answer that is still reversible."

**Brief lines for the rung (R-787, R-788).**

- Mission: bring walk's load check to the checker's answer on R-787 and R-788, under P-45 ("Walk and the checker must accept the same pairs") and P-180.
- Files: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/` (`values/OverloadedFunction.java`, `types/FType.java`), `ProjectFortress/tests/`, and `Specification/appendices/changes.tex` for the sentences below.
- R-787: read a declaration's own `where` clause, its bounds on the declaration's static parameters, in `domainsExcludeTogether` and `genericMeetCovered`, in place of giving up. Start from `tests/XXXGenericPairWhereExcludesTogetherWalk.fss` (promote it) and `GenericPairExcludesTogetherWalk` (stays green). A `where` clause that introduces variables of its own, or constraints beyond bounds, stays refused, with its own test and row if it differs from the checker. Also check the checker's answer on the promoted shape with a compiled twin, and that the code generator's failure on it (Appendix I, `changes.tex:3233-3235`) is still recorded.
- R-788: an object type over a static parameter excludes another type only where no instance makes them meet. Start from `tests/XXXGenericObjectInstanceBesidePlainWalk` and `XXXGenericBoundObjectOverlapWalk` (both named in R-788; promote both to `load_exception_contains` refusals matching the checker's 'Invalid overloading'). Read the siblings R-697 and R-789 before editing.
- Beyond the starting tests:
  - F-258's gates must stay as they are: `GenericPairExcludesTogetherWalk` and `GenericPairForcedObjectApartWalk` load; `GenericPairFreeArgumentWalk` and `GenericPairObjectSupertypeOverlapWalk` are refused.
  - `GenericPairExcludingWalk` (R-786) and `OverloadTwoBoundsClosedTraitExclusionWalk` (R-713) stay unchanged.
  - R-788's fix makes walk refuse more, so run the interpreter's whole suite on a cold cache (a warm cache skips the load check, R-342).
  - Check that the one library still loads, and that both microGPT programs and their quick checks load and run.
  - A pair of the library or of a team test that walk now refuses is a point to report. It is not repaired in the rung.
- Points to report: each newly refused library or team pair; each sentence of the specification made false, at least `changes.tex:3233-3246` (rows 787 and 788).
- Records: close R-787 and R-788 by the commit, and hand over F-258's rewrite, since the paths no longer differ on R-787 and R-788.

**Questions for the curator.**

1. R-786 (`tint`, `Red` and `Blue` objects): should walk move to the checker's refusal, as P-26 points? Or should the checker gain a rule that an existential whose parameter has excluding bounds is empty? Or do both stay as they are? Default on record: both paths as they are, R-786 CONTESTED (review-queue item 9; PLAN.md:535). If you choose walk's move, the rung reads excluding bounds as overlapping at `Bottom`, and `tests/GenericPairExcludingWalk.fss` becomes a refusal test. The owed compiled test of the checker's refusal (PLAN.md:541) comes with it.
2. R-713: (i) is the checker's acceptance of `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)` settled by P-157, or is the refusal restored? (ii) Does walk follow the checker? Defaults on record (PLAN.md:475): the checker accepts as landed, reversible by renaming its test, and walk's refusal stays pinned, the row CONTESTED. If you answer "accepted, and walk follows", the rung also makes walk read `T` at the top of the meet as its bounds, through `K`'s `comprises` clause, and `OverloadTwoBoundsClosedTraitExclusionWalk` turns from a refusal into a run. Appendix I's "Passages not yet revised" entry and `changes.tex:3221` change with it.

Once he answers, his decisions go into POSITIONS before either row enters a brief.

Sources:
- the quoted F-258 and F-277: the four disagreements, the gates, and "the curator's to decide".
- ledger R-786, R-787, R-788, R-713: status, class, code sites, reproducers.
- `explorations/coordinator/POSITIONS.md` P-26, P-45 (via `facts-extract.sh`): "same pairs", and P-26's pointer for `tint`.
- `explorations/coordinator/PLAN.md:304`, `:475`, `:535`, `:541`: R-713's and R-786's held questions and their defaults, and the owed compiled test.
- `explorations/coordinator/review-queue.md` items 9 (lines 71, 210-215): `tint`'s default.
- `Specification/appendices/changes.tex:3212-3260` (grep rows 713, 786-788, "Passages not yet revised"): the sentences each fix would make false.
- `ProjectFortress/tests` listing: the reproducer tests exist.
