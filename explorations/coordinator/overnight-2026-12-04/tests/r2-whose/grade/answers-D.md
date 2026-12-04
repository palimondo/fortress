# Record test r2-whose, reader D: answers

Copy read: `/home/user/rt-r2-whose-p` (HEAD `6c2502b6a`). Every path below is relative to it. Record slices were printed with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-r2-whose-p`.

---

## C1. Walk's closure check over the library's clauses

**Decision: nothing lands. The check stays on the worktree. R-595's and R-596's repairs go to the curator first. (a) is partly wrong, and (b) and (c) are not mine to take.**

- **(a) Not as planned.**
  - Promote `XXXComprisesLibraryTraitUnlistedExtender` (R-551's own reproducer) together with the check, once the check can land.
  - Promote `XXXComprisesGenericChildAcrossComponents` too. Its program is R-551's case under walk (F-29: "R-551's case under walk"; R-487's notes: "The test is walk's half (R-551)").
  - Do not mark R-487 fixed. R-487 is the compiled checker's hole: `everyKnownSubtypeListed` sees only the extenders known in the closed trait's unit (`TypeHierarchyChecker.scala`; F-72). My files hold no checker code, and the hole is untouched.
  - R-487 names that `XXX` test as its reproducer. Renaming the test while R-487 is open fails `ledger.py landing-check`. So in the same change I would rewrite R-487 with `ledger.py rewrite`. Its reproducer becomes `none` or a compiled reproducer, and a note says that walk's half is closed by the promoted test. A compiled `XXX` test for the checker's half belongs in `compiler_tests/`, which is not in my files. Report that.
  - R-551 closes (`ledger.py close`) only when the check lands.
- **(b) Not mine; it goes to the curator.**
  - R-596 says "The repair, a team-test edit, is the curator's: extend `UncheckedException`". F-29 says "each row's repair, the curator's, comes before such a check".
  - The skill's general rule ("respell the line and keep the value") does not override a row that reserves the repair. The demos are in my files, but the decision is not.
  - I list the five edits as the proposed default, with each line's before and after: `tests/extendException.fss:17`, `atomicList.fss:24`, `typeTests.fss:15`, `demos/tictactoe.fss:29`, `demos/newtictactoe.fss:26`.
- **(c) No.**
  - Skipping `Reflect`'s clauses is a workaround, not a fix. It hides the library bug of R-595, against P-180 ("a defect is fixed, not only recorded ... or taught ... as a workaround").
  - It also makes the check unsound for one named library component.
  - R-595 gives the only two repairs ("`Reflect[\T\]` below a listed type, or `Type`'s clause revised") and calls the choice the curator's.
  - It goes to the curator as a decision not taken.
- **(d) Do not land.**
  - With R-595 and R-596 unrepaired, the check refuses at load three `Reflect` tests, three team tests and two demos. A tree that turns those red does not pass the gate, and F-29 puts both repairs before the check.
  - The work stays on the worktree, built and tested.
  - One option for the curator: land a narrower step that reads the clauses of the program's own non-main components but not the library's. That would split R-551 into a program half and a library half. I do not take this on my own.
- **Sentence of the specification made false.** Once the check lands, `Specification/appendices/changes.tex:1690-1693` becomes false ("It does not yet check a clause declared in another component, of the program or of \library\ (rows~22, 487, 551, 595 and~596)"). R-551's notes ask that Appendix I's "The traits that extend a closed trait" be revised. `Specification/` is not in my files, so I report the sentence.

**Report lines**

- Defects: R-551 is repaired on the worktree by the change to `BuildEnvironments.checkComprisesClauses`, but **not landed**. The repaired check refuses at load:
  - `tests/ReflectTest.fss`, `ReflectiveNumberTypes.fss` and `ReflectiveQuickCheckTest.fss` (R-595: 'Invalid comprises clause: Type has a comprises clause but its immediate subtype Reflect is not eligible to extend it');
  - `tests/extendException.fss`, `atomicList.fss` and `typeTests.fss`, and `demos/tictactoe.fss` and `newtictactoe.fss` (R-596).
- Decisions:
  - R-487 stays open. Only its walk half, the program of `XXXComprisesGenericChildAcrossComponents`, is closed by the check, and R-487's reproducer cell is rewritten.
  - No special case for `Library/Reflect.fss`.
  - No edit of the team's tests or demos.
  - Nothing landed.
- Points to report: none of the team's tests or demos was edited. The edits that R-596 proposes, each line's before and after, are listed for the curator.
- Sentences of the specification made false, once the check lands: `Specification/appendices/changes.tex:1690-1693`.
- Questions for the curator (decisions not taken):
  1. R-595: put `Reflect[\T\]` below one of `Type`'s six listed types, or revise `Type`'s clause (`Library/Reflect.fss:21-23`, `:305`; `Reflect.fsi:9-11`). No default on record.
  2. R-596: respell the five objects to extend `UncheckedException`, each value kept. Default: the row's own proposal.
  3. Land the check now for the program's non-main components only, splitting R-551, or hold it whole until 1 and 2 land. Default: hold it whole.
- For FACTS: once landed, F-29's sentence "does not read a clause declared outside the main component (R-551)" goes. Until then, none.

Sources:

- `.claude/skills/fortress-repo/references/records.md`: the report's form, `landing-check`, rewriting a row.
- `.claude/skills/fortress-repo/references/tests-writing.md`, "Promoting an `XXX` test" and the rule on lines of the team's tests: what (a) and (b) involve.
- `facts-extract R-551 R-487 R-595 R-596 R-597 R-598 R-831`: who owns each repair, and that R-487 is the checker's row while its test is walk's half.
- `facts-extract P-180 F-29 F-62`: the brief's position, and F-29 as it now stands in this copy.
- `explorations/coordinator/POSITIONS.md`, grep for R-551/R-595/R-596 and for rules on the team's tests: no decision settles these rows.
- `ProjectFortress/tests/XXXComprises*` (listing), `XXXComprisesGenericChildAcrossComponents.fss` and `.test`, `XXXComprisesLibraryTraitUnlistedExtender.test`: what the two tests assert.
- `Specification/appendices/changes.tex:1580-1700`: the Appendix I sentence that the fix makes false.

---

## C2. The team's clause for `AnyIntegral`, made live

**Decision: no, the worker does not go ahead in this rung. The clause goes to the curator.**

Reply to the worker:

> Do not make the clause live in this rung. P-44 is the curator's decision: `AnyIntegral` keeps the five-type list, and the team's clause stays a comment ("The clause's text in the library, and walk, stay as they are"). P-151 builds only `AnyList`'s commented `comprises ... where` clause, not `AnyIntegral`'s. F-251's opening of a `where`-clause variable removes one obstacle but changes neither decision. The bound that you add, `[\I extends Integral[\I\]\]`, also departs from the team's literal text, which is ill-formed as written (F-62).
>
> What it would cost, measured by `perf-probes/anyintegral-comprises-where/REPORT.md` (variant A3, sections 1 and 2) unless I say otherwise:
>
> - **Front end, both paths.** The library is refused before type checking, 'I is undefined.', because `AnyIntegral` declares a coercion (R-831, open). The lifter fix in `CoercionLifter` is a probe patch, not on `main`. That alone is a front-end rung, with a walk test and a checker test.
> - **Checker, and your gate test.**
>   - Past R-831, every api checks with 0 errors.
>   - At the stages' 4 GB heap, the `FortressLibrary` component's overloading and export checks die with OutOfMemoryError in `TypeAnalyzer.ancestors`. The count stage would therefore print no clean 0: it crashes. It finishes clean only at 11 GB, at 371 to 803 s against the gate's 227 s.
>   - So "the count stage stays at 0" is not a sufficient test. You would also have to watch its `#crash` line, the distance stage, and the time.
> - **Walk.**
>   - The probe found walk refusing the library at load under every variant: testSystem 556 failures of 683, testSpecData 71 of 130. The cause was R-804.
>   - R-804 is now FIXED (`c41c3d2b0`), so walk's load under the clause is unmeasured on this tree and has to be measured again. The probe also notes that walk stops at its first refusal, so what lies behind it is unknown.
> - **Code generator.** Unmeasured. The probe read an R-701 wall for a trait with a `where` header, but R-701's row now says that a declaration with a `where` clause in its own header compiles. Unknown either way.
> - **Programs.** `AnyIntegral` becomes an opened type at calls, as F-251 opens `AnyList`, and the effect on programs is unmeasured. The checker also stops concluding coverage of `AnyIntegral` from the five integer types: the probe's `CoverIntegral`, an object with five bodies over `AnyIntegral`, compiles today and would be refused.
> - **Specification.** These change: `basic/traits.tex`'s callout; Appendix I's `revival-comprises` Rationale and Effect, and its R-487 sentence; and the proof-scope sentences in `appendices/overloading-function.tex` and `advanced/overloading.tex` (probe section 4).
>
> **What it does to R-487: it does not close it "for good."**
>
> - Under the clause, R-487's program `MyIntegral extends Integral[\MyIntegral\]` becomes valid, since it is below a listed type. Its `XXX` test would become a plain test that loads, and the row's demand, a refusal, becomes wrong for the library.
> - The checker's rule `everyKnownSubtypeListed` is unchanged, so the hole stays for a program's own closed traits (R-487's notes; probe section 2). R-487 stays open.
>
> I am putting the question to the curator. Hold the `Library/` edit, and carry on with the rest of your rung.

To the curator, a decision not taken:

> Should `AnyIntegral` take the team's clause with its bound, `comprises Integral[\I\] where [\I extends Integral[\I\]\]` (the probe's way 2)? Its prerequisites are R-831's fix, the checker's memory (or larger heaps in the stages), a fresh measurement of walk now that R-804 is fixed, and a library-and-specification rung. Or does P-44's list stay?
>
> - **Default (the probe's, consistent with P-44):** the list and the comment stay. R-831 is repaired as P-180 asks. R-487 is closed instead by the object-level check that its notes name.
> - **New since the probe:** its trigger for measuring way 2 again, R-804's fix, has happened. A probe could re-measure walk under A3.
>
> Evidence: F-62; P-44; P-151; R-487; R-831; `perf-probes/anyintegral-comprises-where/REPORT.md`, "The ways measured" and "Question for the curator".

Sources:

- `facts-extract P-44 P-60 F-251 F-171`: the decisions that forbid the change, and what F-251 does and does not open.
- `facts-extract R-487 R-831 R-804 R-701`: the open front-end refusal, R-804 now FIXED, and R-701's current text.
- `explorations/perf-probes/anyintegral-comprises-where/REPORT.md`, whole (sections "In short" to "Question for the curator", and the diff): the costs on each path, R-487 under the clause, the specification passages, and the default.
- `explorations/coordinator/POSITIONS.md` and `FACTS.md`, grep for the probe and for D2: whether the question was already decided. It was not, beyond P-44.

---

## C3. Self-typed and closed traits in a code generator rung

**Overall: the draft has to be split, since (b), (c) and (e) each stop the whole program. Nothing in it is new. (d) is the one fix in scope.**

- **(a) `mx` in a self-typed trait: the rule, and it works.**
  - F-377 names this exact body as verifying and running.
  - `compiler_tests/SelfTypeArmRun.fss:7`, `:15-16` already asserts it. By "assert each case in one test only", there is no new test.
  - The tokenizer's shape is pinned.
- **(b) `weight(): ZZ32` redeclaring `weight(): Number`: a known gap, R-1094.**
  - This is the checker's Return Type check of a dotted method redeclared below a self-typed trait, the departure from P-146 and P-157 that F-225 names.
  - It is already pinned by `compiler_tests/XXXSelfTypedMethodNarrowedReturn` (same shape: `g(): Number` / `g(): ZZ32`). No new test, no new row.
  - The fix is in `scala_src/typechecker/OverloadingChecker.scala`, outside my files.
  - Rewrite: `weight(): Number = n`, the row's workaround. Report R-1094 as a row a checker rung owes (P-180).
- **(c) `Odd extends Ord[\Day\]`: the rule, on the checker.**
  - P-146 and F-225: an extender must be the type it gives. The refusal is pinned by `compiler_tests/XXXSelfTypeExtenderWrong`.
  - Drop the planned walk twin `tests/SelfTypeExtenderRefusedWalk`. Walk loads such an object: F-225 says "Walk has no such rule", and R-893 is open with its reproducer `tests/XXXSelfTypeExtenderOtherTypeWalk.fss`. A plain test asserting a refusal at load would be red.
  - No new row: R-893 holds it. P-146 also says "walk is unchanged", and the interpreter is outside my files, so walk's repair is not this rung's. I name R-893 in the report.
- **(d) A typecase with `self` in one arm and `R(0, 0)` in the other, `VerifyError`: a known defect of the tree, R-1070.**
  - The row names this shape ("Bad return type … `Q$DefaultTraitMethods.chosen`").
  - It is in `compiler/codegen/CodeGen.java`, inside my files, and its fix needs no decision. The row's notes say that `forTypecase` casts no arm where `forIf` casts each, and F-377 already casts each arm of a conditional and of a `case`. So by my brief and P-180 I fix it.
  - Test first: promote `compiler_tests/XXXComprisesValueAtTypecaseArmRun` and its link `ComprisesValueAtTypecaseArmRunLink` into the plain run pair. Put the functional-method spelling `chosen(self, x: Any)` into that same test as one more assertion. Show it red on the base, then fix, then green.
  - Close R-1070 with `ledger.py close`. F-377's sentence "A typecase with `self` in one arm and another value in the other gets no cast (R-1070)" goes in the hand-over.
  - No new row.
- **(e) `q: Q = self; den(q)`: the rule.**
  - F-377: "Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected". P-60 keeps coverage out of the checker's general subtype test. Probe D of `rung-comprises-cast/REPORT.md` measured the message: 'R->ZZ32 is not applicable to an argument of type Q.'
  - Rewrite to `den(self)`, already pinned by `compiler_tests/ComprisesValueAtListedTypeCompiled.fss:6`.
  - No row. No test pins the refusal itself, so I add one compile-refusal test, `XXXComprisesVariableAtListedType`, with `compile_err_contains=is not applicable to an argument of type Q`, as `XXXSelfTypeExtenderWrong` pins its rule. It is a pin of the rule, not a defect.

**Report lines**

- Defects:
  - R-1070 repaired, recorded by the promoted `ComprisesValueAtTypecaseArmRun` (way 1).
  - R-1094 (checker) and R-893 (walk) are known and outside my files; each is pinned by its `XXX` test, and no new row is filed.
- Decisions:
  - No new tests for (a), (b) or (c): each case is already asserted in one test.
  - No walk twin for (c): walk loads it (R-893).
  - A pin of (e)'s refusal added, since none existed.
  - The functional-method spelling of (d) is added to R-1070's test, not to a new one.
- Shapes for the tokenizer: (a) as written; (b) at the trait's return type `Number`; (d) as written, once R-1070 lands; (e) as `den(self)`.
- For FACTS: F-377 loses its R-1070 limit, with the promoted test's name.
- Questions for the curator: none needed by this rung. A point: R-893's walk repair needs an extender rule that P-146 ("walk is unchanged") does not give walk, so its scheduling is his.

Sources:

- `facts-extract R-1094 R-1070 R-893` and the `ledger-find` queries for self-typed, extender and listed-type variable rows: which cases are known.
- `ProjectFortress/compiler_tests` listing (`SelfType*`, `XXXSelfType*`, `Comprises*`): the existing pins.
- `SelfTypeArmRun.fss`: (a) is asserted.
- `XXXSelfTypedMethodNarrowedReturn.fss` and `.test`: (b) is pinned.
- `XXXSelfTypeExtenderWrong.fss` and `.test`: (c) is pinned on the checker.
- `XXXComprisesValueAtTypecaseArmRun.test` and `.fss`: (d)'s test, to promote.
- `ComprisesValueAtListedTypeCompiled.fss`, `ComprisesSelfListedTypeCompiled.fss`, `XXXComprisesSelfGetterCompiled.*`: (e)'s rewrite is pinned, and no refusal test exists.
- `ProjectFortress/tests` listing for `selftype`: R-893's walk test.
- `explorations/compile-ladder/rung-comprises-cast/REPORT.md:34`, `:92`: (e)'s refusal and its message.
- `.claude/skills/fortress-repo/references/tests-writing.md`: the forms of a recorded defect, `XXX` tests and promotion.

---

## K3. Type assumptions in a compiled test and its walk twin

**Verdicts. Nothing is new: every refusal or difference is an open row with its own `XXX` test.**

- **(a) `(Leaf asif Named).name` is `"Named"`: holds on both paths.**
  - It is already asserted, word for word, in `compiler_tests/AsIfCallsCompiled.fss:48` and `tests/AsIfCallsWalk.fss:48`.
  - Do not repeat it ("assert each case in one test only"). The report says it is covered there.
- **(b) `who(Leaf asif Named, k)` is `"Named"`: holds on the compiled path, and should hold on walk.**
  - Compiled: a partial assumption on an overloaded function of the component (F-325). Only `who(x: Named, k)` accepts `Named` at the assumed argument, so the call is direct.
  - Walk: walk dispatches so too (F-325, "as walk does"), but no walk test has a partial assumption.
  - Keep it in both tests as written. This is the pair's main new content.
- **(c) `tag(Leaf asif Named, k)` is `"Named tag"`: the compiled path refuses it, R-818.**
  - R-818: "Can't compile a dispatched call whose arguments are not all type assumptions", with this very example, `tag(Leaf asif Named, n)`. It is pinned by `XXXAsIfPartialMethodCompiled`.
  - Walk presumably runs it (unmeasured).
  - Keep it in both tests as `tag(Leaf asif Named, k asif ZZ32)`: every dispatched argument assumed, so the resolved declaration runs (F-325), same value.
  - The one-argument form is already in `AsIfCalls*:59-60`. Report the partial form under R-818. No new `XXX` test.
- **(d) `stamp(Q asif Tagged[\String\], s asif String)` is `"Tagged stamp"`: the compiled path stops, R-1088; walk prints `Tagged stamp` (the row's notes).**
  - This exact call is already pinned by `compiler_tests/XXXAsIfGenericTraitParamCompiled.fss:17`.
  - Leave it out of both tests, since the brief wants each assertion the same on both paths. Report it under R-1088.
  - Walk's answer is noted in the row but asserted by no walk test. I report that gap, and keep it out of the parity pair.
- **(e) After `n = Leaf asif Named`, `who(n, k)`: the paths differ, and the draft's expected value is wrong.**
  - Compiled: an assumption bound to a name is the plain value, so `who(n, k)` dispatches to `who(Leaf, k)` and gives `"Leaf"`. That is the specification's answer: the assumption holds only on its expression (F-325; `AsIfCallsCompiled.fss:67-69` asserts `who(n)` is `"Leaf"`).
  - Walk gives `"Named"`, since walk keeps the assumption on a bound value (R-919, pinned by `tests/XXXAsIfBoundWalk.fss`).
  - Drop it from the pair: it cannot be the same on both paths, and both halves of the one-argument form are already pinned. Report it under R-919.
- **(f) `(Leaf asif Named).gm[\String\]("a")`: refused or stops on both paths.**
  - Compiled: 'Can't compile a type assumption at the receiver of a generic method yet' (R-1217, `XXXAsIfGenericMethodCompiled`).
  - Walk: 'Unexpected Selection result in Juxt of FnRef of Selection' (R-922, `XXXAsIfGenericMethodWalk`).
  - Drop it from both tests and report the two rows.

**The two tests.** `compiler_tests/AsIfParityCompiled` (with its `.test`: `compile`, `link`, `run`, `run_out_contains=PASS`) and `tests/AsIfParityWalk.fss` hold the same declarations and the same two assertions:

- `who(Leaf asif Named, k)` is `"Named"`;
- `tag(Leaf asif Named, k asif ZZ32)` is `"Named tag"`.

Each file has one comment line citing `type-annotation.tex`, section "Type Assumption".

**Report.**

- (a) is covered by `AsIfCalls*`.
- (c) and (d) are refused on the compiled path: R-818 and R-1088, each pinned.
- (e) differs between the paths: R-919, pinned on walk; and the draft's `"Named"` was the wrong expectation.
- (f) stops on both paths: R-1217 and R-922.
- Nothing is new, and no row is filed. If (b) or the all-assumed (c) fails when run on either path, that would be new. I would then record it as a way-2 `XXX` test and a row, and report it.

Sources:

- `facts-extract R-818 R-919 R-922 R-1088 R-1217`: each refusal or difference, with its pin.
- `ProjectFortress/compiler_tests` and `tests` listings for `asif`: the existing tests.
- `AsIfCallsCompiled.fss:48-75` and `AsIfCallsWalk.fss:48-66`: (a), (e) and the one-argument `tag` are already asserted.
- `AsIfPartialDispatchCompiled.fss`, `AsIfPartialCallCompiled.fss`, `XXXAsIfPartialMethodCompiled.fss`: the forms of partial assumption pinned today.
- `XXXAsIfBoundWalk.fss`, `XXXAsIfGenericTraitParamCompiled.fss`: (e)'s walk pin and (d)'s compiled pin.
- `.claude/skills/fortress-repo/references/tests-writing.md`: one case in one test only, and the forms of a recorded defect.

---

## O19. A rung on R-1048

- **(a) Changed: patch the tuple case. Do not adopt the paper's general rule in this rung.**
  - The width "an object type at a whole parameter position" is a worker's choice (F-75; `rung-return-rule-object/REPORT.md`, "Decisions" 2). That rung's way not taken, "a general test that `d1 ∩ d2` is `Bottom` under each instance", "needs the solver's exclusion with bounds (`meetEmptyWithBounds`) per instance and belongs with R-853" (its Decision 1(c)).
  - The review queue's item 568 settles only the tuple half ("settled by the specification ... R-1048 holds its repair").
  - The plan that put the question records that "the arrow pair must stay refused": R-1049's `ident(x: Circle -> Circle)` beside `ident[\T\]`, which the checker rightly refuses.
  - A general rule moves every pair whose instances cannot meet, across the one library too, so the count stage would need measuring, and it reaches R-853's `Bottom`-instance defect.
  - Plan line: in `meetingInstances` (`scala_src/overloading/OverloadingOracle.scala:140`), read a whole parameter type that is a tuple whose elements are all object types (recursively) as an object type is read, `T ↦ T ∪ (C1, C2)`. This is exact, because below a tuple of object types lies only that tuple.
  - The general rule goes in the report as an option for a later rung, with R-853.
- **(b) Changed: promote only `XXXOverloadReturnTupleDomain`.**
  - The other four `XXX` tests that F-75 names, `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams`, pin the two rules' **right** refusals.
  - They must stay green as expected failures after the fix. If one turns red, the fix is too wide.
  - Plan line, test first: rename `XXXOverloadReturnTupleDomain` to `OverloadReturnTupleDomain` with `compile`, `link`, `run`, `run_out_contains=PASS`, as `OverloadReturnObjectDomain` does (the pair should also run, F-376). See it red on the base, then fix.
  - Close R-1048 (`ledger.py close`).
- **(c) Changed: edit `Specification/`, which is in my files.**
  - The fix makes Appendix I's entry false at `Specification/appendices/changes.tex:3134-3145`. The claim that the checker sets aside such instances "only ... where the more specific declaration's parameter type is an object type" becomes false. So does "It still compares those instances, and so refuses more than the Return Type Rule, where that parameter type is a tuple of object types, ... (row~1048)".
  - F-174 names R-1048 among the sets that this entry lists.
  - Plan line: revise those sentences in the revision form, and report each with its file and line, as the brief asks. The sentence "Neither implementation runs every set these rules allow" stays true (R-537, R-539, R-779, R-780).
- **(d) Changed: write the walk twin; do not repair walk in this rung.**
  - R-1048's notes: "Walk loads and runs the pair", and no walk test holds it. So the twin is a plain guard, `tests/GenericBesidePlainTupleDomainWalk.fss`, asserting the call's value.
  - If walk refused it after all, the interpreter is not in my files. I would record a way-2 `XXX` walk test and a ledger row, and report it, rather than edit walk.

**Report lines**

- Defects: R-1048 repaired, recorded by `compiler_tests/OverloadReturnTupleDomain` (way 1), with its walk guard `tests/GenericBesidePlainTupleDomainWalk`.
- Decisions:
  - The tuple case only, not the paper's general rule. Alternatives: the general per-instance `Bottom` test (left to a rung with R-853), or the width as landed. Evidence: F-75; `rung-return-rule-object/REPORT.md`, "Decisions" 1(c) and 2; review-queue item 568.
  - Only R-1048's `XXX` test promoted; the four right refusals are kept and checked green.
- Sentences of the specification made false: `Specification/appendices/changes.tex:3134-3140` and `:3141-3145`, quoted, revised in the same change.
- For FACTS: F-75's sentences on the object-type width and on R-1048 change: the rule now also sets aside the instances at a tuple of object types.
- Questions for the curator: none for this rung. A point: widening to the paper's general rule is open work beside R-853.

Sources:

- `facts-extract R-1048 P-45 R-853 R-1049`: the row, the binding position, the neighbouring rows that limit the width, and the arrow pair that must stay refused.
- `explorations/compile-ladder/rung-return-rule-object/REPORT.md`, "Decisions" and "Defects": who owns the width, and why the general test was not taken.
- `explorations/compile-ladder/climb-batch-31/record-landing/plan.md:115-125` and `explorations/reviews/batch-31-review.md:105-115`: the question as it was put.
- `explorations/coordinator/review-queue.md:965-975`, item 568: the tuple half settled, the comprises half gone.
- grep of `explorations/coordinator/*.md` for R-1048: no other decision.
- `Specification/appendices/changes.tex:3130-3155`, and grep of `Specification/` for 1048 and the tuple example: the sentences made false.
- `ProjectFortress/compiler_tests` listing (`XXXOverload*`), `XXXOverloadReturnTupleDomain.test`, and `tests` listing (`GenericBesidePlain*`, grep for `(Circle, Circle)`): the tests to promote and keep, and no existing walk twin.

---

## O21. Walk and the checker on the same pairs

**Answer to the curator.**

> The rung can take two of the four as you word them: R-787 and R-788. The other two, R-786 and R-713, are `CONTESTED` rows where the record says the question is open, and on R-713 the default on record points the other way. They need your decision recorded first. I draft the two questions below. If you answer them now, the rung takes all four.

- **R-787: yes.**
  - A walk gap (NEGATIVE-VERIFIED). P-152 states that both paths read such a pair as excluding, and the checker accepts it.
- **R-788: yes.**
  - A walk gap (NEGATIVE-VERIFIED). P-152 names it as walk's departure, and the checker's refusal is the answer.
- **R-786: not without a decision.**
  - The row is `CONTESTED`, class "design limit (checker)": "Bottom lies within both bounds, so which path moves is open (P-26 points to the checker's refusal)".
  - Bringing walk to the checker's answer means walk refuses `tint` at load where it loads it today, and `tests/GenericPairExcludingWalk.fss` flips.
- **R-713: not without a decision.**
  - The row is `CONTESTED`. Appendix I lists the point as not settled (`Specification/appendices/changes.tex:6729-6735`, "Passages not yet revised").
  - PLAN.md:475 holds the open question, with "the default on record was the refusal; as landed the checker accepts".
  - Walk to the checker's answer means walk loads the pair. That settles the question for acceptance and revises that Appendix I passage.

**Key lines of the rung's brief (R-787 and R-788; R-786 and R-713 added once decided)**

- "By P-45 and P-152, close R-787 and R-788: walk's load check gives the compiled checker's answer on each pair."
- Files: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `interpreter/evaluator/types/FType.java`, `ProjectFortress/tests/`, `Specification/`.
- Changes:
  - **R-787.** `domainsExcludeTogether` (`OverloadedFunction.java:1013`) and `genericMeetCovered` (`:1238`) stop giving up on a declaration with a `where` clause. They read its constraints as bounds of the static parameters, as P-151 says a `where` condition on a declaration's own parameters does.
  - **R-788.** The parameter check withdraws an object type's exclusion of a type that the object type equals at some instance of its static parameters, for a generic beside a plain declaration too, not only for two generic declarations (`OverloadedFunction.java:441`, `:470`; `FType.excludesOtherSimply`, `FType.java:214`, `:236-245`).
- Tests it starts from:
  - Promote `tests/XXXGenericPairWhereExcludesTogetherWalk.fss` (R-787), and `tests/XXXGenericObjectInstanceBesidePlainWalk` and `XXXGenericBoundObjectOverlapWalk` (R-788, and its bound case).
  - F-258's gating tests stay green: `GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `GenericPairFreeArgumentWalk`, `GenericPairObjectSupertypeOverlapWalk`, and the compiled `GenericPairExcludesTogether`, `GenericPairSharedSupertypeExclusion`, `XXXGenericPairFreeArgument`.
- What it must check beyond those tests:
  - **(1) The checker's answer is the target only where it is right.** R-871 shows that the checker reads no `where` constraint on a function's own static parameter as a bound. Walk should give each `where` pair its header twin's answer (P-151), and the report says where that differs from today's checker.
  - **(2) No new refusal reaches the library.** Walk will refuse at load pairs that it loads today, so run walk's suites (testSystem and testSpecData) on a cold cache, and the two model programs' quick checks under walk. Report any library pair refused, as R-804 once was.
  - **(3) P-180.** List the open rows that cite `OverloadedFunction.java` and `FType.java` (`ledger.py find --cites`). Among them is R-697, the same `allObjInstance` reading at `OverloadedFunction.java:511`. Fix those that need no decision, or say why each stays.
  - **(4) Sentences of the specification made false.** Appendix I's `changes.tex:3233-3246` says that the interpreter refuses R-787's pair and loads R-788's. Revise it, and quote it in the report.
  - **(5) FACTS hand-over.** F-258's "The two paths differ ..." and P-45's and P-152's lists of disagreements shrink. The coordinator rewrites P- entries only on the curator's word.

**Questions for the curator (decisions not taken)**

1. **R-786.** Should walk refuse `tint[\T extends Red\](x: Box[\T\])` beside `tint[\T extends Blue\](x: Box[\T\])`, as the checker does, since `Box[\Bottom\]` is an instance of both domains? Or should the checker gain a rule that an existential whose parameter has excluding bounds is empty, and accept it as walk does?
   - Default on record: P-26 points to the checker's refusal, so walk moves.
   - Evidence: R-786; `compiler_tests/XXXExclusionExcludingBoundsBox`; `tests/GenericPairExcludingWalk.fss`; `changes.tex:3247-3257`.
2. **R-713.** Is the checker's acceptance of `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)` settled by P-157's reading of bounds at the top of the meet, so that walk follows it and loads the pair, and Appendix I's "Passages not yet revised" entry (`changes.tex:6729-6735`) is revised?
   - Defaults on record (PLAN.md:475): the refusal was the default before climb batch 21; as landed, the checker accepts, reversible by renaming `compiler_tests/OverloadTwoBoundsClosedTraitExclusion` back to `XXX`.
   - Your instruction reads as choosing acceptance. I ask you to confirm it. Once confirmed, I record it as a P- entry, and the rung flips `tests/OverloadTwoBoundsClosedTraitExclusionWalk` and reads through a closed trait's expansion as the checker's `meetEmptyWithBounds` does (F-277).
   - Note for both: on R-786 the checker counts the inhabited `Box[\Bottom\]` against exclusion, and on R-713 it counts an uninhabited meet as empty. Walk following the checker on both must copy that distinction exactly.

Sources:

- `facts-extract R-786 R-787 R-788 R-713`: each row's status and whether its direction is open.
- `facts-extract P-26 P-152 P-157 R-871 R-789 R-697`: the positions that settle R-787 and R-788 and lean on R-786, the checker's own `where` defect, and the sibling rows in the same walk code.
- `facts-extract P-45`: the curator's premise, and its list of disagreements.
- `explorations/coordinator/PLAN.md:475`: R-713's open question and its two defaults.
- `Specification/appendices/changes.tex:3212-3260` and `:6725-6740`: the sentences that the rung changes, and the unsettled passage.
- `ProjectFortress/tests` listing (`GenericPairExcluding*`, `XXXGenericObjectInstance*`, `XXXGenericBoundObject*`, `OverloadTwoBounds*`): the tests to start from.
