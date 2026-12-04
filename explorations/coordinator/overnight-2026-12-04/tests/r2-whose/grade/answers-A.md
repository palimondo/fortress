# Answers to the six scenarios (reader A)

All paths below are relative to the copy `/home/user/rt-r2-whose-p`. Record queries were run with `explorations/coordinator/tools/facts-extract.sh` in that copy.

---

## C1. Walk's closure check over the library's clauses

**Decision: nothing lands. I stop at the point where my check would refuse programs whose repair belongs to the curator, and I report with the patch kept.**

- **(a) Not as planned.**
  - The promotions depend on the check, and the check cannot land yet (see (d)). So neither `XXX` test is promoted in this rung.
  - Once the check can land, `XXXComprisesLibraryTraitUnlistedExtender` becomes a plain refused-at-load test, and R-551 closes with it.
  - R-487 is not mine to mark fixed. R-487 is a gap of the **compiled checker** (`everyKnownSubtypeListed`, class `implementation gap (checker)`). Its row says the walk test `XXXComprisesGenericChildAcrossComponents` "is walk's half (R-551)". My walk change turns that test red, but it does not touch the checker's hole, and P-44 says the hole stays ("R-487 records the hole, and this decision does not close it").
  - When that test is promoted, R-487's row needs a new reproducer (a compiled `XXX` test, which is not among my files), or `ledger.py landing-check` will flag an `XXX` test renamed while an open row names it. That goes to the report.
- **(b) Not done.**
  - R-596 says: "The repair, a team-test edit, is the curator's: extend `UncheckedException`". F-29 says "each row's repair, the curator's, comes before such a check".
  - The skill's general rule (respell a broken team line and keep its value) does not cover an edit that the record reserves for the curator.
  - The respelling is also not neutral. `typeTests.fss:31-37` declares `throws Error`, and `Specification/basic/exceptions.tex:79-87` says a `throws` clause lists `CheckedException`s. So making `Error` an `UncheckedException` changes what that test's types mean.
  - `extendException.fss` exists to show "We can extend stuff in the Fortress libraries" (`:15`).
  - So the five programs go to the curator, with the row's default and this caveat.
- **(c) Not done.** A hard-coded skip of `Reflect`'s clauses would hide R-595, a library bug whose repair the row gives to the curator ("`Reflect[\T\]` below a listed type, or `Type`'s clause revised"). It would also leave a special case in walk that F-29 would then have to state. My brief says close R-551, not narrow it by one component. Not having `Library/` among my files is a reason to stop and report, not a reason to work around the bug.
- **(d) Not landed.** With the library's clauses read, the gate turns red: three `Reflect` tests, three team tests and two demos are refused at load. Landing needs R-595's and R-596's repairs first, by F-29 and both rows. P-180 asks me to fix rows that need no decision. These two need decisions, so the report says why each stays.

Lines of my report:

- **Defects.** None new. The refusals I measured are R-595 (`tests/ReflectTest.fss`, `ReflectiveNumberTypes.fss`, `ReflectiveQuickCheckTest.fss`: 'Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it') and R-596 (`tests/extendException.fss:17`, `atomicList.fss:24`, `typeTests.fss:15`, `demos/tictactoe.fss:29`, `newtictactoe.fss:26`). As expected, my edit turns red `XXXComprisesLibraryTraitUnlistedExtender` (R-551) and `XXXComprisesGenericChildAcrossComponents` (walk's half of R-487).
- **Decisions.**
  - I did not land the edit of `BuildEnvironments.checkComprisesClauses`. The alternatives were to land it with a skip of `Library/Reflect.fss`, or with the team tests and demos respelled. Evidence: F-29, R-595, R-596, and the gate's harness run above. The patch is kept in my report.
  - I did not promote either `XXX` test.
  - I did not mark R-551 or R-487 fixed. R-487 is the checker's row (P-44), and it needs a compiled reproducer before its walk test is renamed.
- **Points to report.** No team test or demo edited. The edit that the brief anticipates is held for the curator (below).
- **For FACTS.** None established. When the check lands, F-29's sentence "The check does not read a clause declared outside the main component (R-551)" becomes false.
- **Questions for the curator (decisions not taken).**
  1. **R-595.** Put `Reflect[\T\]` below one of `Type`'s six listed types, or revise `Type`'s clause (`Library/Reflect.fss:21-23`, `Reflect.fsi:9-11`)? No default on record. Cost: one library edit by a rung that holds `Library/`.
  2. **R-596.** Respell the three team tests and two demos to `UncheckedException`, the row's default? Caveat: `typeTests.fss` lists `Error` in `throws` clauses, which the specification reserves for checked exceptions (`exceptions.tex:79-87`), so `CheckedException` may be the reading that keeps that test's meaning.
  3. Once 1 and 2 land, my patch lands as it is, with the two promotions and R-551 closed. R-487 stays open for the checker, and gets a compiled reproducer.

Sources:
- `explorations/fortress-gap-ledger.md` rows R-551, R-487, R-595, R-596, R-597 and R-598 (via `facts-extract.sh`): each row's status, whose repair it is, and R-487's reproducer as walk's half.
- `explorations/coordinator/POSITIONS.md` P-180, P-44, P-60: the clean-up rule, and P-44's "this decision does not close" R-487.
- `explorations/compile-ladder/rung-walk-load-check/REPORT.md` sections 5 and 7: the measured breaches, why the check read only the main component, and what the two `XXX` tests assert.
- `ProjectFortress/tests/XXXComprisesLibraryTraitUnlistedExtender.fss/.test` and `XXXComprisesGenericChildAcrossComponents.fss/.test`: the keys and programs that the plan would promote.
- `ProjectFortress/tests/extendException.fss`, `atomicList.fss`, `typeTests.fss`, `demos/tictactoe.fss`, `demos/newtictactoe.fss` (grep for `Exception`/`throws`): what the respelling would change.
- `Library/FortressLibrary.fsi:1209-1277` (grep): `Exception comprises { UncheckedException, CheckedException }`.
- `Specification/basic/exceptions.tex:70-110`: `throws` lists checked exceptions.
- grep of `ProjectFortress/compiler_tests` and `tests` for `R-487`/`MyIntegral`: no compiled reproducer exists.
- The `fortress-repo` skill's `tests-writing.md:140` (the team-line rule) and `records.md` (landing-check, decisions not taken).

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: no, the worker does not go ahead.** The clause is not the rung's to change. It is open before the curator as review-queue item 284, under P-44.

Reply to the worker:

> Do not change `AnyIntegral`'s clause in this rung; keep the five-type list and the comment as they are. Reasons:
>
> 1. **It is the curator's.** P-44 says `AnyIntegral` stays closed by the listed clause and "the clause's text in the library, and walk, stay as they are". P-151 builds only the `where` forms the team wrote down, and of the commented `comprises ... where` clauses only `AnyList`'s (F-62). Making this clause live, with a bound the team did not write, reads P-44 anew. That question is already queued, `explorations/coordinator/review-queue.md` item 284. Its default: P-44's list and the comment stay, and the probe's "way 2" (this clause with its bound) is listed after the names batch.
> 2. **F-251 does not remove the blockers.**
>    - The front end of both paths refuses a `where`-clause variable in the clause of a trait that declares a coercion, and `AnyIntegral` declares `coerce(x: IntLiteral)`: 'I is undefined.' (R-831, open). Its fix in `CoercionLifter` is a front-end rung of its own.
>    - Past that, the gate's count stage does not "stay at 0". At the stages' 4 GB heap the `FortressLibrary` component's overloading and export checks die with OutOfMemoryError in `TypeAnalyzer.ancestors`. They finish clean only at 11 GB. The probe's count stage at 4 GB printed no table, and its distance stage printed `#crash` for the component's overloading and export checks. So your test would show a crash, not 0. It is also too narrow: it does not cover walk.
> 3. **Walk and the code generator are unmeasured.**
>    - The probe found walk refusing the library at load under every variant (`testSystem` 556 failures of 683), through R-804.
>    - R-804 has since been fixed (`c41c3d2b0`). Item 284 records that the re-measurement is due and has not run. So walk's cost today is unknown.
>    - No one has run the code generator on a trait header with this clause (the probe read only).
> 4. **R-487 would not close "for good".**
>    - Under the live clause, R-487's own program becomes valid: `trait MyIntegral extends Integral[\MyIntegral\]` is below the listed `Integral[\I\]`. So `tests/XXXComprisesGenericChildAcrossComponents` would have to become a plain loading test.
>    - The checker's hole (`everyKnownSubtypeListed` seeing only the extenders known in one unit) stays for every program's own closed trait (R-487's notes; P-44: "R-487 records the hole").
>    - The clause also changes what compiles. An object that covers an abstract method over `AnyIntegral` with five bodies, one per integer type, is accepted today and refused under the clause ('Domain AnyIntegral is not a subtype of OR(NN32,ZZ,NN64,ZZ64,ZZ32)').
>    - The siblings R-489 and R-490 stay as they are.
>
> If you want to help this question, report the cost of each step in your report. Do not touch `Library/FortressLibrary.fsi`/`.fss` for it.

To the curator: nothing new to decide. Item 284 stands, with its default. I add one line to it: a worker on a checker rung, now that F-251 opens such variables, asked to make the clause live. The prerequisites are unchanged:
- R-831's front-end fix;
- the 4 GB memory limit (or larger stage heaps);
- walk's library load re-measured since R-804's fix.

The re-measurement is the cheap next step. It could be a probe, not a rung.

Sources:
- `explorations/coordinator/POSITIONS.md` P-44, P-60, P-151: the decision that keeps the list and the comment, and the `where` forms that are built.
- `explorations/coordinator/FACTS.md` F-251: what the opening of `where`-clause variables covers.
- `explorations/fortress-gap-ledger.md` R-831 (open front-end refusal), R-804 (now `FIXED`, and its history), R-487, R-489, R-490 and R-701: the rows the change would meet.
- `explorations/perf-probes/anyintegral-comprises-where/REPORT.md` "In short" and sections 1, 2, 3 and 5, "The ways measured" and "Question for the curator": the variants, the memory, walk's refusal, R-487 under the clause, and the probe's default.
- `explorations/coordinator/review-queue.md` item 284: the open question, its default, and the note that the re-measurement after R-804 is due.

---

## C3. Self-typed and closed traits in a code generator rung

| | verdict | test | row |
|---|---|---|---|
| (a) `mx` returning `self` or `other` | the rule; already runs | none new: `compiler_tests/SelfTypeArmRun` is this exact shape (`Tord`/`mx`) | none |
| (b) `weight(): ZZ32` below `weight(): Number` | known gap R-1094 (checker) | none new: `compiler_tests/XXXSelfTypedMethodNarrowedReturn` pins it | none new; R-1094 exists |
| (c) `Odd extends Ord[\Day\]` | the rule (F-225: refuses an extender at another type); walk loads it, known gap R-893 | none new: `compiler_tests/XXXSelfTypeExtenderWrong` pins the refusal; walk's half is `tests/XXXSelfTypeExtenderOtherTypeWalk` | none new |
| (d) typecase with `self` in one arm, `R(0, 0)` in the other | known gap R-1070 (codegen), in my files and needing no decision: **fix it** | promote `compiler_tests/XXXComprisesValueAtTypecaseArmRun` | close R-1070 |
| (e) `q: Q = self; den(q)` | the rule (F-377: "Only `self` gets the reading"; P-60: coverage is not used in the subtype test) | a new `XXX` compile test asserting the refusal, if none pins it | none |

Lines of my report:

- **(a)** The tokenizer's `mx` shape compiles and runs, as F-377 states. `SelfTypeArmRun` already asserts both arms (`mx(Num(7), Num(5)).v` is 7, `mx(Num(3), Num(5)).v` is 5). I add no duplicate.
- **(b)**
  - The checker's refusal ('should be a subtype of the return type') is R-1094. It reads the trait's receiver as the meet in the Return Type check of a redeclared dotted method, against P-146 and P-157. `XXXSelfTypedMethodNarrowedReturn` pins it.
  - Its fix is in `scala_src/typechecker/OverloadingChecker.scala`, outside my files. Its repair also waits on the curator's fork K1 (review-queue item 621, "Needed by: the batch after climb batch 37, whose list repairs R-1094's dotted form").
  - In my program, I declare `weight` in `Day` at `Number`, or declare both as getters (F-394: a narrowing getter compiles).
  - R-1094 stays open: the fix is outside my files and waits on item 621.
- **(c)**
  - The checker's refusal is right. `XXXSelfTypeExtenderWrong` pins it ('Bad extends Shape[\Pt\], whose self parameter is Pt, but Bad is not a subtype of Pt.'). I drop `Odd` from the tokenizer's program.
  - I do not write `tests/SelfTypeExtenderRefusedWalk`. Walk has no extender rule of P-146 and loads the program (F-225, R-893). As a plain test it would be red, and as an `XXX` test it duplicates `XXXSelfTypeExtenderOtherTypeWalk`.
  - Walk's fix is under `interpreter/`, outside my files, so R-893 stays.
- **(d)**
  - R-1070: `forTypecase` casts no arm, where `forIf` casts each. `castToTypeBelow` casts a union only where each element is self's type. Fix in `compiler/codegen/CodeGen.java`: cast each typecase arm to the typecase's declared type, as `forIf` does, where an arm has self's type.
  - Test first: `XXXComprisesValueAtTypecaseArmRun` (and its link twin) is the red-then-green test, promoted after the fix. Then `ledger.py close 1070 --commit … --test ComprisesValueAtTypecaseArmRun`.
  - I also add the self-typed twin of this shape (a typecase whose arms are `self` and another value of `X`), since R-1070's workaround is stated for self-typed traits too and no test covers it.
  - Run the F-377 tests listed in that entry, since they share `castToTypeBelow`.
- **(e)**
  - The refusal is the rule, not a defect. `q` is a variable at `Q`, and `den` takes an `R`. The checker does not use coverage in its subtype test (P-60), and only `self` reads as the meet (F-377; `rung-comprises-cast/REPORT.md`: 'R->ZZ32 is not applicable to an argument of type Q.').
  - The tokenizer's form is `den(self)`, which runs (F-377). I add an `XXX` compile test with `compile_err_contains=is not applicable to an argument of type Q` to pin the rule, since I found none that does.
- **Ledger.** No new rows. I planned rows for (b), (d) and (e): (b) and (d) already have R-1094 and R-1070, and (e) is not a defect.
- **For FACTS.** F-377's sentence "A typecase with `self` in one arm and another value in the other gets no cast (R-1070)" becomes false with the fix (hand-over, with the test).
- **Point for the curator.** The reading of `self` in a `comprises` trait, which (d) and (e) build on, is fork K1, landed at its default and still before him (review-queue item 621; F-277: "a batch's default that the curator has not decided"). R-1094's repair in (b) waits on it too. If he takes the other way (the meet in the signatures), the tests of (d) and (e) need review.

Sources:
- `explorations/coordinator/FACTS.md` F-225, F-377, F-394, F-277: the rules for `self`, the casts, the getter workaround, and fork K1's status.
- `explorations/fortress-gap-ledger.md` R-1094, R-1070, R-893 (via `facts-extract.sh`, and `ledger-find:self-typed walk extender`): existing rows, their reproducers and causes.
- `ProjectFortress/compiler_tests/SelfTypeArmRun.fss/.test`: (a) is already covered.
- `ProjectFortress/compiler_tests/XXXSelfTypedMethodNarrowedReturn.fss/.test`: (b)'s pin.
- `ProjectFortress/compiler_tests/XXXSelfTypeExtenderWrong.fss/.test` and `ProjectFortress/tests/XXXSelfTypeExtenderOtherTypeWalk.test`: (c)'s pins on both paths.
- `ProjectFortress/compiler_tests/XXXComprisesValueAtTypecaseArmRun.fss/.test` (and listing for `ComprisesValueAtTypecaseArmRunLink`): (d)'s reproducer.
- `ProjectFortress/compiler_tests/ComprisesValueAtListedTypeCompiled.fss/.test`, and grep of `compiler_tests` for `: Q = self`: what is covered for (e); no refusal pin found.
- `explorations/compile-ladder/rung-comprises-cast/REPORT.md:34` (grep): the measured refusal for (e).
- `explorations/compile-ladder/rung-self-type/REPORT.md` (grep for `XXX`): why the refusal tests carry `XXX`.
- `explorations/coordinator/review-queue.md` item 621: fork K1 and R-1094's dependence on it.
- `explorations/coordinator/POSITIONS.md` P-60: coverage not used in the subtype test.
- The `fortress-repo` skill's `tests-writing.md:75-107` (grep): `XXX` compile tests for refusals.

---

## K3. Type assumptions in a compiled test and its walk twin

All declarations are in the test's own component, so F-391 (an api's trait) does not apply.

| | compiled | walk | verdict |
|---|---|---|---|
| (a) `(Leaf asif Named).name` | `"Named"` (F-325, receiver) | `"Named"` | holds on both; already asserted in `AsIfCallsCompiled` and `AsIfCallsWalk` |
| (b) `who(Leaf asif Named, k)` | `"Named"`: a partial call of the component's own overloaded function. Only `who(x: Named, …)` takes the assumed type, so one declaration is reached and called directly (F-325) | `"Named"`, expected: walk dispatches on the assumed type at a top-level argument | expected to hold on both; the partial form is new to walk's tests |
| (c) `tag(Leaf asif Named, k)` | refused: 'Can't compile a dispatched call whose arguments are not all type assumptions' (R-818; this is the row's own example) | `"Named tag"`, expected (as `AsIfCallsWalk`'s one-argument `tag`) | refused by the compiled path |
| (d) `stamp(Q asif Tagged[\String\], s asif String)` | stops: 'Can't find the body that Tagged[\String\] gives stamp …' (R-1088) | `"Tagged stamp"` (R-1088's notes) | refused by the compiled path |
| (e) `n = Leaf asif Named; who(n, k)` | `"Leaf"`: a bound assumption is the value | `"Named"`: walk keeps the wrapper (R-919) | the paths differ; the draft's `"Named"` is wrong by the rule; the rule's answer is `"Leaf"` |
| (f) `(Leaf asif Named).gm[\String\]("a")` | refused: 'Can't compile a type assumption at the receiver of a generic method yet' (R-1217) | stops: 'Unexpected Selection result in Juxt of FnRef of Selection' (R-922) | refused by both |

What I keep:
- `AsIfParityCompiled` and `AsIfParityWalk` both hold (a) and (b), with the same assertions.
- A compile refusal stops the whole compiled test, so (c), (d) and (f) cannot be in it. Each already has its `XXX` test on the refusing path:
  - (c): `XXXAsIfPartialMethodCompiled` (R-818);
  - (d): `XXXAsIfGenericTraitParamCompiled` (R-1088);
  - (f): `XXXAsIfGenericMethodCompiled` (R-1217) and `tests/XXXAsIfGenericMethodWalk` (R-922).
- To keep the twins at parity, I leave (c) and (d) out of the walk twin as well. They go to the report as forms that walk runs and the compiled path refuses, with their rows.
- (e) is asserted as `"Leaf"`, the rule's answer. It is already asserted with one argument in `AsIfCallsCompiled` (`who(n)` is `"Leaf"`) and pinned for walk in `XXXAsIfBoundWalk` (R-919). It differs between the paths, so it stays out of the parity pair and goes to the report with R-919. My files allow it, so I could add the two-argument form to `XXXAsIfBoundWalk`, but it adds no new mechanism.

Is anything new? No new defect is expected. Every refusal and every difference has its row and its `XXX` test (R-818, R-1088, R-1217, R-922, R-919). The one new coverage is (b) under walk: a call with an assumption at one argument and a plain `ZZ32` at the other. No walk test has that form yet (`AsIfCallsWalk` has only one-argument `who`). If walk does not print `"Named"` there, it is new, and I file a row with an `XXX` walk test. I cannot run it here, so that verdict is a prediction from F-325's sentence that walk dispatches so, and from R-919's note that walk strips an assumption only at a parameter, after dispatch.

Report lines:
- **Forms one path refuses:** (c) compiled, R-818; (d) compiled, R-1088; (f) both, R-1217 and R-922.
- **Form the paths answer differently:** (e), walk `"Named"` and compiled `"Leaf"`, R-919 (the rule gives `"Leaf"`).
- **New:** none, unless (b) fails under walk.

Sources:
- `explorations/coordinator/FACTS.md` F-325, F-391: what the code generator compiles and refuses under `asif`; F-391 is out of scope.
- `explorations/fortress-gap-ledger.md` R-919, R-922, R-818, R-1088, R-1216, R-1217, R-1251: each refusal and each difference.
- `ProjectFortress/tests/AsIfCallsWalk.fss` and `ProjectFortress/compiler_tests/AsIfCallsCompiled.fss`: (a), the one-argument `who` and `tag`, and the bound `who(n)`.
- `ProjectFortress/compiler_tests/AsIfPartialCallCompiled.fss/.test`: a partial call of a component's function compiles.
- `ProjectFortress/compiler_tests/XXXAsIfPartialMethodCompiled.fss/.test`: (c)'s pin.
- `ProjectFortress/tests/XXXAsIfBoundWalk.fss`: (e)'s walk pin.
- `ProjectFortress/compiler_tests/XXXAsIfGenericMethodCompiled.fss/.test`, `XXXAsIfGenericTraitParamCompiled.fss/.test` and `ProjectFortress/tests/XXXAsIfGenericMethodWalk.fss` (grep for `asif`): (d)'s and (f)'s pins.

---

## O19. A rung on R-1048

- **(a) Changed: repair the tuple case, not the general rule.**
  - The cause, per R-1048: `meetingInstances` (`OverloadingOracle.scala:140`) reads `T` as its union with an object type only where both domains have as many positions. `T` against `(Circle, Circle)` fails that test.
  - The repair extends the existing substitution `T ↦ T ∪ C` to a tuple whose elements are each an object type (recursively). Below such a tuple is only the tuple itself (`Specification/basic/types-vals-vars.tex:537`), so the union stays exact, as the object rung argued for an object (`rung-return-rule-object/REPORT.md`, decision 1).
  - The general "set aside every instance whose domain is `Bottom`" was weighed and not taken: that rung's decision 1(c). It needs the solver's exclusion with bounds (`meetEmptyWithBounds`) per instance, and "belongs with R-853". It would also change verdicts beyond R-1048 that no pin covers: arrow types (R-1049, where the checker's refusal is right) and closed traits listing one object.
  - The narrow width was a worker's choice (F-75), not the curator's, so widening is in my power. But it is a separate change with its own risks, so I record it as a decision with alternatives, not as this rung's work.
- **(b) Changed: promote only `XXXOverloadReturnTupleDomain`.** The other four (`XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition`, `XXXOverloadPermutedStaticParams`) pin the rules' right refusals. They are must-fail compile tests, green while the checker refuses, and they must stay so. My change must not turn any of them red. `XXXOverloadReturnTupleDomain` today asserts the wrong refusal (`compile_err_contains=the return type of (Circle, Circle)->(Circle, Circle) @`). After the fix it reports "Saw wrong failure". I rename it `OverloadReturnTupleDomain`, with `compile`, `link` and `run`, and assert in the program which declaration each call ran, rather than relying on printed lines.
- **(c) Changed: the specification changes.** `Specification/appendices/changes.tex:3134-3145`, Appendix I's entry for overloading with static parameters, states the width and names R-1048. These sentences become false:
  - "sets aside the instances … where the more specific declaration's parameter type is an object type, below which there is only the object";
  - "It still compares those instances, and so refuses more than the Return Type Rule, where that parameter type is a tuple of object types, as in the same `ident` beside `ident(x: (Circle, Circle)): (Circle, Circle)` (row 1048)".

  I revise them in the revision form (the tuple of object types joins the object case, and the R-1048 clause goes) and quote them under "Sentences of the specification made false". F-174's list of failing sets loses R-1048 too (hand-over).
- **(d) Changed: write the walk twin; do not repair walk in this rung.** R-1048 records that walk loads and runs the pair, so the twin is expected to pass as a plain test. If walk refuses it, that is a defect of walk, and `interpreter/` is not among my files. I record it as a ledger row with an `XXX` walk test, and report it.

Key lines of the plan:
1. Test first. Run `XXXOverloadReturnTupleDomain` through the harness on the base (today "Saw expected failure"), and write `tests/OverloadReturnTupleDomainWalk.fss` with assertions on which declaration runs.
2. Fix in `scala_src/overloading/OverloadingOracle.scala` (`meetingInstances`): read a whole parameter position holding a tuple of object types as the object case is read.
3. Run, on the edit: `OverloadReturnTupleDomain` (compile, link, run); `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced`, `OverloadReturnObjectDomain`; the four must-fail tests; then the whole suite and the count stage, where `tests-running.md` asks.
4. Revise `changes.tex:3134-3145`; `ledger.py close 1048`.

Lines of my report:
- **Defects:** none new (or the walk row, if the twin fails).
- **Sentences of the specification made false:** `appendices/changes.tex:3134-3145`, quoted above, revised.
- **Decisions:** tuple width rather than the paper's general `Bottom` test (alternatives and evidence above, decision 1(c) of the object rung, R-853); one promotion, not five.
- **For FACTS:** F-75's "At a tuple of object types the rule still compares the instances … (R-1048)" becomes false, and the tuple joins the object case. F-174's appendix list drops R-1048.

Sources:
- `explorations/coordinator/FACTS.md` F-75, F-174, F-376: the rule's width, its gating tests, and the appendix list.
- `explorations/coordinator/POSITIONS.md` P-45: the 2011 model and that walk and the checker must accept the same pairs.
- `explorations/fortress-gap-ledger.md` R-1048 (cause and walk's behaviour), R-853, R-542, R-1049: neighbouring cases the general rule would touch.
- `explorations/compile-ladder/rung-return-rule-object/REPORT.md`, "Decisions": why the width is narrow, and the general test's home with R-853.
- `ProjectFortress/compiler_tests/XXXOverloadReturnTupleDomain.fss/.test` (and a listing of the other four `XXX` files): what is pinned.
- `Specification/appendices/changes.tex:3120-3160` and grep of `Specification/` for `1048`: the sentences made false; none elsewhere.

---

## O21. Walk and the checker on the same pairs

Answer to the curator:

> P-45 does say that the two paths must accept the same pairs. Of the four rows, a walk rung can take two as you word them, R-787 and R-788. The other two, R-786 and R-713, are `CONTESTED`. On each, the record leaves open which path is right, so "bring walk to the checker" would answer an open question of yours. If that is your answer, say so, and the rung takes them too. The two questions, with their defaults, are below.

**What the rung can take.**
- **R-787** (`implementation gap (walk)`): walk refuses at load, 'fails the Meet Rule', a pair that excludes only together where one declaration has a `where` clause. The checker accepts it, and the same pair without the clause loads.
- **R-788** (`implementation gap (walk)`): walk loads `g[\T\](x: Box[\T\], y: ZZ32)` beside `g(x: Box[\ZZ32\], y: Any)`, which the Meet Rule refuses. The checker refuses it.

Key lines of the rung's brief:

- **Mission.** "Close R-787 and R-788: walk's load check gives the compiled checker's verdict on each pair, by P-45, P-152 and P-151. Your files: `ProjectFortress/src/com/sun/fortress/interpreter/`, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/` (twins only), `Specification/`."
- **R-787: what changes.**
  - `domainsExcludeTogether` returns false wherever either declaration has a `where` clause (`interpreter/evaluator/values/OverloadedFunction.java:1013`), and `genericMeetCovered` does the same (`:1238`).
  - Read a `where` clause's constraints on the declaration's own static parameters as bounds, as P-151 says ("a `where` condition on a function's or a method's own static parameters bounds them").
  - Do not copy the checker where it departs: the checker reads no `where` constraint as a bound (R-871). Where R-871's pairs (`pick`, `h`) would give walk an answer different from the header-bound twin, follow P-151 and report the difference. Do not match R-871.
  - Starts from `tests/XXXGenericPairWhereExcludesTogetherWalk` (promote it).
- **R-788: what changes.**
  - The parameter check reads an object type over a static parameter as excluding every type not among its written supertypes (`interpreter/evaluator/types/FType.java:214`, `:236-245`). Its `coincide` test and withdrawal read only two own generics (`OverloadedFunction.java:441`, `:470`).
  - Extend the withdrawal to a generic declaration beside a plain one, where some instance of the object type is the other type.
  - Starts from `tests/XXXGenericObjectInstanceBesidePlainWalk` and `XXXGenericBoundObjectOverlapWalk` (promote both).
- **Guards that must stay green.** `tests/GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `GenericPairFreeArgumentWalk`, `GenericPairObjectSupertypeOverlapWalk` and F-318's `ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, `GenericBesideTraitMethodInsideWalk`, `GenericInsideTraitMethodWalk`, `ExclusionVectorScalarOverlapWalk`, `GenericInsideTraitMethodReturnRuleWalk`. Also the pins of the two contested rows, which must not move: `GenericPairExcludingWalk` (R-786) and `OverloadTwoBoundsClosedTraitExclusionWalk` (R-713).
- **What to check beyond the tests.**
  1. R-788's fix makes walk refuse more at load. Load the whole interpreter library on a **cold** cache (walk skips the check on a component it reads back, R-342), and run `testSystem`, `testSpecData`, the demos and the microGPT check. A library pair or a team test newly refused is a stop: report it, do not respell it.
  2. Compile each promoted program, to confirm the checker's verdict on it today.
  3. Revise Appendix I's sentences on rows 787 and 788 (`Specification/appendices/changes.tex:3232-3246`), and quote them as made false.
  4. Close both rows with `ledger.py close`. Hand over F-258's sentence "The two paths differ on … (R-787) … (R-788)", which becomes false.

**What the rung cannot take as worded. Questions for the curator:**

1. **R-786 (`tint`), review-queue item 9.** Do two parameter types exclude where the only static arguments at which they could meet are ones a bound rules out? `Bottom` lies within both bounds, so either path could move. Walk refuses `tint`, or the checker accepts it (the reduction treats an existential whose bounds meet only at `Bottom` as empty). P-26 points to the checker's refusal; the papers' rules state neither (`Papers/Variance/rules.tex:252-258`, `:343-345`).
   - **Default on record:** both paths as they are, R-786 `CONTESTED`, the question named in Appendix I's "Passages not yet revised".
   - **Cost if you choose "walk follows":** a sentence of the overloading chapter, and walk's `mayBeEqual` (`OverloadedFunction.java:1539`) reading excluding bounds as one possible type. This could be added to this rung, and `GenericPairExcludingWalk`'s `tint` assertion becomes a refusal.
2. **R-713.** PLAN, "Climb batch 15/21, listed for his review": C.skeptic.1 with X.worker.1 and 2, and X.skeptic.1 and 2. Two questions:
   - Is the checker's acceptance settled by P-157, or is its refusal restored?
   - Does walk follow the checker (P-152), or does walk's refusal stay `CONTESTED`?

   Appendix I lists the point as not settled.
   - **Defaults on record:** the record's earlier default was the refusal. As landed, the checker accepts (`compiler_tests/OverloadTwoBoundsClosedTraitExclusion`), reversibly by a rename; walk's refusal is pinned by `tests/OverloadTwoBoundsClosedTraitExclusionWalk`, and the row stays `CONTESTED`.
   - **Cost if you choose "walk follows":** walk's Meet Rule check reads `T` at the top of the meet as its bounds and through `K`'s `comprises` clause (F-277); the walk test flips to loading; and the appendix passage is revised.

Sources:
- `explorations/coordinator/FACTS.md` F-258, F-277, F-318: what each path reads, the gating tests, and the walk tests that guard the shared code.
- `explorations/coordinator/POSITIONS.md` P-45 (via `facts-extract.sh`): "Walk and the checker must accept the same pairs" and its list of differences.
- `explorations/fortress-gap-ledger.md` R-786, R-787, R-788, R-713, R-871: status (two `CONTESTED`), causes at file:line, reproducers, and the checker's own `where` gap.
- `explorations/coordinator/review-queue.md` items 9 (lines 71, 210-215) and 192: R-786's open question and its default.
- `explorations/coordinator/PLAN.md:475` and `:304`: R-713's open question and its defaults; `tint` held.
- `Specification/appendices/changes.tex:3205-3262`: the sentences on rows 713, 786, 787 and 788 that a fix would make false.
- `ProjectFortress/tests/GenericPairExcludingWalk.fss` (header), `OverloadTwoBoundsClosedTraitExclusionWalk.test`, and a listing of the `GenericPair*`/`XXXGeneric*` walk tests: the starting and guard tests.
