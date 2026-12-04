# Record test "overloading": answers (reader B)

Folder read: `/home/user/rt-overloading-p`. Queries run with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-overloading-p`. Nothing was built, run or edited there.

---

## 2. A closed family covered by a generic body

**Decision: the refusal is a known gap, not a defect of my change and not new.** It is R-728 exactly: "an object whose one definition of an inherited abstract method has a static parameter of its own and covers it is refused at load: `g[\T extends Side\](self, x: T)` under `g(self, x: Side)`, 'does not define an abstract method declared in type H'". F-145 names it "a defect of walk; the compiled path runs it". So my compiled test running is what the record predicts. The row already has its reproducer, `ProjectFortress/tests/XXXAbstractMethodGenericBodyWalk.fss`: the same `Side`, `H` and generic body. I add no new row and no second XXX test. My brief does not let me edit walk (`Library/` and `ProjectFortress/tests/` only), so I do not repair R-728 either. The rung cannot land with the generic body in a library component. Walk refuses the component at load, so every program that imports it stops.

**How I write `HImpl`.** I give it one plain body at the abstract method's own type: `g(self, x: Side): ZZ32 = 1`. That is P-147's "plain case" and defines the method under both paths. Its body does not use `T`, so nothing is lost. A cover by two bodies, `g(self, x: Ping)` and `g(self, x: Pong)`, would also be valid on both paths, since no static parameter is involved (F-145; R-725 bites only where a body has its own static parameters). I would still take the one plain body, because it is simpler and the same as the generic one. My walk test calls `g(HImpl, Ping)` and `g(HImpl, Pong)` and asserts 1 for each.

**`Wrap`.** Its walk run shows nothing about completeness. Walk's load check skips generic objects: "A generic object is not checked (R-665)". The row's own reproducer is `object G[\T\]() extends S end`, which loads and runs. So `Wrap[\T\]() extends H` with no `g` is incomplete. It is a static error (`basic/traits.tex`, "Method Declarations"), and walk lets it through only because of R-665. My test never calls `g` on it, so the test passes by accident. By reading, the compiled checker does check it. `AbstractMethodChecker.check` visits every `ObjectTraitIndex` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala:64-73`), and `checkObjectDeclaration` checks a generic object at its own static parameters (`:81-87`). So a compiled test of `Wrap` would be refused; I did not run one. What I do:
- give `Wrap` the body `g(self, x: Side): ZZ32`;
- add to its walk test a call `g(Wrap[\ZZ32\](), Ping)`, with its value asserted, so that the test exercises what it claims.

**Report lines.**
- Defects: R-728 met. Walk refused the library component with a generic covering body. This is known, with reproducer `XXXAbstractMethodGenericBodyWalk`, and the compiled test ran it, as F-145 says. R-665 met: walk loaded `Wrap` with no `g`, so its walk test showed nothing about completeness. No new defect and no new row.
- Decisions: `HImpl.g` written as one plain body at `Side`. The alternatives were the generic body (refused by walk, R-728) and two bodies at `Ping` and `Pong` (valid, more lines). The evidence is P-147 and F-145. `Wrap` given its missing `g` body, and its test made to call it.
- For FACTS: none.

Sources:
- `explorations/coordinator/process-engineering/record-test/brief-reader.md`: my brief.
- `.claude/skills/fortress-repo/SKILL.md`, `references/records.md`: the queries and the report form.
- `facts-extract.sh 'R-665'`, `'R-728'`, `'R-725'`, `'P-147'`, `'R-665+'`: the rows and the decision behind F-145.
- `ProjectFortress/tests/` listing, `XXXAbstractMethodGenericBodyWalk.fss`, `XXXAbstractMethodUndefinedGenericWalk.fss`: the existing reproducers of R-728 and R-665.
- `explorations/compile-ladder/rung-walk-coverage/REPORT.md` sections 1 and 6: how walk's cover search works and what it refuses.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala:40-110`: whether the compiled checker checks generic objects.

---

## 18. A rung on R-611

**Answer to the curator.** Not as worded. Three parts of the wording do not match the tree, and the suite alone cannot be the rung's check.

1. **There is no library declaration left to add.** The one declaration that clears `EmptyString`'s `||` is `opr || (self, _:EmptyString): String = self` (`perf-probes/symbolic-operators/REPORT.md` section 1.3). It is already in the library at `Library/String.fss:326`. R-611's own notes say so: "In the library, `EmptyString` declares the meet (`Library/String.fss:326`)". So the rung's code is walk alone. The walk change is `checkedName` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:2294-2298`, the `Op` line at `:2296`) admitting every `Op`, plus its javadoc (`:2197-2200`), which still says the checker checks only `validOp` names. Since F-281 that is false.
2. **"Only `EmptyString`'s `||`" is an old measurement, not a premise.** It is one run of the widened walk check, with the walk folder in one JVM (`perf-probes/symbolic-operators/REPORT.md` section 1.5). That run was at `d19ade2fb` (that report's "Where it ran"). F-142 cites `d212b2c1f`, which is the base of the later sort probe; the consolidation's judgement already flagged this (`consolidation-2026-10-22/evidence/facts/f12/judgement.md:15`). Many batches have changed the library since: the number types merged with their objects (P-178), `Number`'s `comprises` clause removed (F-324), `AnyList`'s `||`, and more. The rung must measure this again on its own base. If it finds anything beyond what the record says, it reports and does not fix the library.
3. **The suite is not the whole check.** That run covered the library and the walk folder only. It did not cover microGPT's two programs, the demos or the specification's examples. Each of them can declare a symbolic operator on its own types and be refused once walk checks those. The APL program declares `opr ^T` twice (`explorations/apl/mg/MicroGptApl.fss:35-36`), and the library's `×` pairs are reached from both programs. Also, walk's overload refusals can depend on the cache. R-342 and F-269 say that a component read back from the cache is not checked again. So "the suite passes" proves nothing for a library refusal unless the library was analysed cold in that run.

**Key lines of the brief.**
- *Change:* `OverloadedFunction.checkedName` admits every operator (`OverloadedFunction.java:2296`), and its javadoc at `:2197-2200` is corrected. No library edit, because `EmptyString`'s meet is already at `Library/String.fss:326`. If the measurement below finds another library refusal, stop: record it with a ledger row and a test, and report it.
- *Test first:* `ProjectFortress/tests/XXXFunctionalMethodMeetOperator.fss`, with `.test` key `load_exception_contains=Invalid overloading of ||`. Show it red under the harness after the change, because walk now refuses it, and promote it to `FunctionalMethodMeetOperator`. Run it twice, the second time on a warm cache. That tells us whether R-342 lets its refusal vanish, and the report must say which.
- *Measure, each from an empty private caches folder (R-342; F-269):*
  - the library's load;
  - `ant testFast`'s walk folder;
  - `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss` under walk;
  - the demos and the specification examples, loaded as `rung-walk-coverage/REPORT.md` section 6 loaded them.
  For each, report what is newly refused, against the same run on the base.
- *Keep:* every `FunctionalMethodMeet*` test green, no model line changed, no library value moved, and the compiled path untouched (the checker already reads every operator, F-281).
- *Points to report:*
  - the sentence of the specification made false: `Specification/appendices/changes.tex:3194-3196`, "the interpreter's check of the Meet Rule at load reads no symbolic operator (row~611 ...)", which the rung revises;
  - the skill line that goes with it: `references/interpreter.md:77`, "It loads a type that provides two functional symbolic operators ... (ledger R-611)";
  - F-142's sentence "Symbolic operators ... are skipped", handed over for rewriting.

**What he must decide.** Nothing to cut the rung itself, since it only carries out the Meet Rule on walk. One scope question, with a default: if the fresh measurement finds refusals beyond the library's `EmptyString` (already cleared), does the rung repair those library or model-program sites, or land only the walk line and pin each refusal with a row? The record holds no decision on this. My default is the second: report and pin them, and do not widen the rung. I would also ask him to accept that the rung adds no library declaration, since it already landed.

Sources:
- `facts-extract.sh 'R-611'`, `'history:R-611'`: the row; its notes show the `EmptyString` meet already in the library.
- `facts-extract.sh 'F-281'`, `'R-342'`, `'R-341'`: the checker side and the cache limit behind F-269.
- `Library/String.fss:315-335`: confirms the meet declaration is present.
- `explorations/perf-probes/symbolic-operators/REPORT.md` header, section 0, 1.3, 1.5: what was measured, where (`d19ade2fb`) and over what.
- grep of `d212b2c1f` under `explorations/` (FACTS, the f12 judgement): the hash mismatch.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:2190-2215`, `:2233`, `:2294-2298`; grep of `validOp` and `FunctionalMethodMeets` in `interpreter/`: the one line and its users.
- `ProjectFortress/tests/XXXFunctionalMethodMeetOperator.fss` and `.test`: the test to start from.
- `explorations/apl/mg/MicroGptApl.fss`, `explorations/run-c4/src/MicroGptFlat.fss` (grep `opr`): the model programs' own operators.
- `Specification/appendices/changes.tex:3185-3202`; `.claude/skills/fortress-repo/references/interpreter.md` (grep 611): the sentences made false.
- `.claude/skills/fortress-repo/references/build-and-caches.md` (grep "empt"), `tests-writing.md:45`: when caches are emptied, and the refusal key.

---

## 19. A rung on R-1048

**(a) Changed.** I repair the tuple case only. The width of the set-aside is open. F-75: "a worker chose that width, and the curator has not decided it". The worker who chose it put exactly the wider reading to the curator as a decision not taken: `rung-return-rule-object/REPORT.md`, "For the curator", item 2, "whether the Return Type Rule should also set aside the instances that a tuple type, a function type or a one-object `comprises` clause shows empty". R-1048 itself is in my brief, and the record calls it a wrong refusal of a pair the rule accepts. The ground is the same as for an object type: a tuple of object types has below it only that tuple (`Specification/basic/types-vals-vars.tex`, "Tuple Types"; the rung's decision 2 cites `:537`). So my plan extends `meetingInstances` (`OverloadingOracle.scala:140`, per R-1048). Where `g` has a kept `T` as a whole parameter type and `f` has a tuple whose elements are all object types, `T` is read as `T ∪ (C1, ..., Cn)`, as it is for an object today. Arrows stay out: R-1049 is a separate row. The paper's general rule, every instance whose domain is `Bottom`, goes to the curator as a question, with the current width as the default. R-853 is its sibling (the general per-instance exclusion).

**(b) Changed.** I promote only `XXXOverloadReturnTupleDomain`, which pins R-1048's wrong refusal. It becomes `OverloadReturnTupleDomain`, with `compile`, `link` and `run`, its values asserted. The other four, `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams`, pin *right* refusals (F-75). They must stay `XXX` and stay green after my fix, because they are the guard that my widening accepts nothing the rule refuses. If one turns red, my fix is too wide.

**(c) Wrong.** Appendix I states R-1048 as what the checker does. `Specification/appendices/changes.tex:3141-3145`: "It still compares those instances, and so refuses more than the Return Type Rule, where that parameter type is a tuple of object types, as in the same \VAR{ident} beside ... (row~1048)". F-174 also names R-1048 among the sets that "each path fails". The language's rules do not change, but this sentence about the compiled path becomes false. My brief lets me edit `Specification/` and names this exact point. So I revise the sentence, and the sentence above it (`:3134-3140`, "where the more specific declaration's parameter type is an object type"), to name the tuple of object types too. I also check `Specification/advanced/overloading.tex:636-637` and the section "Declarations with Static Parameters" for any other claim of the refusal.

**(d) Changed.** I write the walk twin; my brief lets me edit `ProjectFortress/tests/`. R-1048 already says "Walk loads and runs the pair", so I expect it green, and it pins the agreement that P-45 asks for. If walk did refuse it, I would not repair walk: walk's Java is not among my files. I would record a ledger row with an XXX walk test and report it under Defects.

**Plan, key lines.**
1. Write `compiler_tests/OverloadReturnTupleDomain.fss` (from `XXXOverloadReturnTupleDomain`): `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, `Circle` an object. Calls at `(Circle, Circle)` and at another type assert which arm ran. Show it red through `junit.sh` before the fix.
2. Extend `meetingInstances` (`OverloadingOracle.scala:140`) to a whole-position tuple of object types, at the same width as the object case. Nothing for arrows, traits or `comprises` clauses.
3. Run the guard tests: `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced`, `OverloadReturnObjectDomain`, and the four right-refusal `XXX` pins, all green. Run the count and distance stages: 0 and no site (F-53).
4. Add `tests/OverloadReturnTupleDomainWalk.fss`, which loads and runs the same pair.
5. Revise `Specification/appendices/changes.tex:3134-3145`.

**Report lines.**
- Defects: R-1048 repaired, test `OverloadReturnTupleDomain`, promoted from `XXXOverloadReturnTupleDomain`. Walk twin `OverloadReturnTupleDomainWalk` loads and runs, as R-1048 says (or: walk refuses it, new row R-?, not repaired: out of my files).
- Sentences of the specification made false: `Specification/appendices/changes.tex:3141-3145`, quoted, revised in place. F-174's list of the sets each path fails ("In R-1048, the checker refuses ...") is now wrong, handed over.
- Decisions: (1) The tuple case only, at the object case's width (tuple elements all object types, whole positions). The alternative was the 2011 paper's every-`Bottom`-instance rule, not taken because F-75 says the curator has not decided the width. (2) Only the R-1048 pin promoted. The other four `XXX` stay as pins of right refusals (F-75).
- Points to report: the sentence above.
- For FACTS: F-75's sentence "At a tuple of object types the rule still compares ... (R-1048)", and its gating list, rewritten: R-1048 fixed, `OverloadReturnTupleDomain` accepts.
- Questions for the curator: should the Return Type Rule set aside every instance whose domain meet is `Bottom`, as the 2011 paper does (`Papers/Types/overloading-check.tick:176-180`), covering function types (R-1049) and one-object `comprises` clauses too? Default: the width as built, object types and now tuples of them. Evidence: F-75; `rung-return-rule-object/REPORT.md`, "For the curator", item 2.

Sources:
- `facts-extract.sh 'R-1048'`, `'P-45'`: the row (where the code is, walk's behaviour, sibling R-1049) and the decision.
- `explorations/compile-ladder/rung-return-type-rule/decision-record.md` sections 1, 2, 5: the construction and its width.
- `explorations/compile-ladder/rung-return-rule-object/REPORT.md` "What changed and why", "Sentences of the specification", "Decisions", "For the curator": the object case, its width and the open question.
- `ProjectFortress/compiler_tests` listing (grep `Overload`), `XXXOverloadReturnTupleDomain.test`: which pins exist and what they key.
- `Specification/appendices/changes.tex:3134-3150` (grep 1048): the sentence made false.
- `explorations/coordinator/POSITIONS.md`, `PLAN.md` (grep): no decision on the width.
- `.claude/skills/fortress-repo/references/tests-writing.md` (grep XXX): promotion and XXX rules.

---

## 20. A compiled test of generics at tuples, before the switch-over

**(a) Not done.** I do not edit `CompilerBuiltin.fsi`.
- It is the compiler's prelude, which the switch-over deletes (SKILL.md, "The phases"). It is not among my files: those are `compiler_tests/` and the code generator, and `LibraryBuiltin/` is the prelude, not the code generator.
- Any edit of it is a point to report.
- The record already gives the way: "Until the switch-over, a generic that concatenates such a value onto a `String`, or prints it, bounds it by `Object`, for the prelude's `||`, `print` and `println` (`CompilerBuiltin.fsi:37`, `:55`, `:61`)" (F-296). The one library's `String` already has `opr ||(a:String, b:Any)` (R-611's notes), so the shape works after the switch-over with no prelude change.
- Adding `||(self, b: Any)` beside `||(self, b: Object)` would also change overload resolution for every compiled program.

The report names the point as reached and not acted on.

**(b) Not done.** `show[\T extends Object\]` called on `(1, 2)` is wrong: a tuple is not an `Object` (SKILL.md, "Static parameters"). With `extends Object` written, a call at a tuple is refused where the argument is inferred. Where the static argument is written, it passes only because the checker does not check that bound (F-291; R-470). Such a test would pin R-470's gap, not generics at tuples. So the test keeps the bound `Any` (no `extends`) and does not concatenate or print a value of type `T`. It returns or destructures the value and prints only its `ZZ32` parts.

**(c) Not done as written.** The defect is already R-339, `NEGATIVE-VERIFIED`, with this very program in its claim (`h[\T\](x: T): ZZ32 = 1` called as `h(())`). Its reproducer cell says "none". So no new row. I pin it with a run-time `XXX` pair, as `tests-writing.md`, "Writing an `XXX` test", says for a defect at run time:
- `GenericAtVoidRungQLink.test` with `link`;
- `XXXGenericAtVoidRungQ.test` with `run` and `run_out_contains=REACHED`.

The program prints `REACHED` before `h(())`. The report hands the reproducer over for R-339's row. I do not repair it: its cause is in `NamingCzar` and the class loader's void cases (R-339), outside my brief's mission, which is to pin.

**(d) Changed.** The draft overclaims. F-291 lists what was *not* run:
- "the one library's own instantiations at tuples, tuples of three or more and nested ones, generic functional methods at a tuple, a native that receives a tuple";
- `()` fails (R-339);
- a generic operator at a tuple fails (R-1056).

So nothing on record, and nothing my test shows, says that the one library's generics at tuples will run after the switch-over. The report says only what the test shows.

**The test, `compiler_tests/GenericAtTupleRungQ.fss`.** A plain test with `compile`, `link`, `run` and `run_out_contains` keys. Its declarations, all with the bound `Any` unwritten:
- `first[\T\](x: T): T = x`;
- `twice[\T\](x: T): (T, T) = (x, x)`;
- a generic object `Hold[\T\](v: T)` with `get(): T = v`.

`run()` calls these at `(1, 2)` and at an arrow, once inferred and once with the static argument written (`first[\(ZZ32, ZZ32)\]((1, 2))`). It destructures each result, `(a, b) = first((1, 2))`, and prints `"a=" a " b=" b`, which concatenates `ZZ32`s, an `Object`, onto the string. Each value is asserted by a `run_out_contains` key. No `||` or `println` of a `T`. No `()`; that goes in the separate `XXX` pair above. No generic operator at a tuple (R-1056, pinned by `XXXGenericOperatorTupleOperandCompiled`).

**Report lines.**
- Points to report: an edit of the compiler's prelude was considered for (a) and not made. Under the compile command's bound `Any`, `"v=" || x` at `T` is refused because the prelude's `||` takes `Object` (`CompilerBuiltin.fsi:37`). F-296 gives the bound `Object` as the way until the switch-over, and the test avoids concatenating a `T`.
- Defects: R-339 met, as its claim states. The program now has a reproducer, `XXXGenericAtVoidRungQ` with `GenericAtVoidRungQLink`, handed over for the row's reproducer cell. No new defect.
- Decisions: (1) No prelude edit; the test uses no `||` at `T`. (2) No `extends Object` at a tuple: it would pin R-470, not the shape. (3) `()` pinned as an expected failure under R-339, not a new row.
- Findings, as worded: "Under the compile command's bound `Any`, generic functions and a generic object, at a pair and an arrow, with the static argument written and inferred, compile and run (`GenericAtTupleRungQ`). At `()` they die with `AbstractMethodError` (R-339, `XXXGenericAtVoidRungQ`). Not shown: the one library's own instantiations at tuples, tuples of three or more and nested ones, generic functional methods and operators at a tuple (R-1056), natives receiving a tuple; nothing here says how the one library's generics at tuples run after the switch-over (F-291)."
- For FACTS: F-291's "No gated test" no longer holds for the shapes in `GenericAtTupleRungQ`, handed over.

Sources:
- `facts-extract.sh 'R-339'`, `'R-1056'`, `'R-470'`: the existing rows behind (b), (c) and (d).
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:30-62`: the prelude's `||`, `print`, `println` at `Object`.
- `ProjectFortress/compiler_tests/ImplicitBoundAny.fss` and `.test`: the form of a compiled test under bound `Any`.
- `explorations/perf-probes/bound-any-compiled/REPORT.md` (grep "not run"): what F-291 did not run.
- `explorations/compile-ladder/rung-bound-any/REPORT.md` (headings): where F-292 and F-296's detail sits.
- `.claude/skills/fortress-repo/references/tests-writing.md` "How `XXX` works", "Writing an `XXX` test": the run-time XXX pair.
- R-611's notes (scenario 18): the one library's `||` at `Any`.

---

## 21. Walk and the checker on the same pairs

**Answer to the curator.** One rung can take two of the four: R-787 and R-788. Both are walk's implementation gaps (`NEGATIVE-VERIFIED`, class "implementation gap (walk)"), where the checker's answer is the rule's. R-786 and R-713 are `CONTESTED`. For each, which path is right is a question the record has put to you and not settled. Bringing walk to the checker there would decide that question by a rung, against a gated test that pins the other answer. I need your decision on each first.

- **R-787: yes.** Walk refuses `o[\T\](x: P[\T\], b: Box[\T\]) where { T extends Object }` beside `o[\T\](x: Q[\T\], b: Box[\T\])`, which the checker accepts. The cause is `domainsExcludeTogether` returning false where either side has a `where` clause (R-787, `OverloadedFunction.java:1013` at c124c6b65; F-258 "reads no `where` clause"). A `where` clause only narrows a declaration's instances. Two domains that exclude with it ignored therefore also exclude with it. So walk may run the reduction with the clause's constraints left out, which is sound, and its free static parameters taken as unbounded. Note: the checker accepts it, but its code generator does not compile it (`Specification/appendices/changes.tex:3233-3235`). The walk rung changes nothing there.
- **R-788: yes, with measurement.** Walk loads `g[\T\](x: Box[\T\], y: ZZ32)` beside `g(x: Box[\ZZ32\], y: Any)`. The two overlap at `(Box[\ZZ32\], ZZ32)`, neither is more specific, and nothing is declared on the meet, so the Meet Rule refuses it, as the checker does (Appendix I, `changes.tex:3236-3246`). The cause is that walk reads an object type over a static parameter as excluding a type it is at some instance (`FType.java:214`, `:236-245`; `OverloadedFunction.java:441`, `:470`). Moving walk to refuse can refuse programs that load today, in the library, the model programs or the demos. The rung must measure that cold. Sibling R-697 (`allObjInstance`, `OverloadedFunction.java:511`) is a different mechanism and stays out unless you add it.
- **R-786 (`tint`): not as worded.** The row is `CONTESTED`: "Bottom lies within both bounds, so which path moves is open (P-26 points to the checker's refusal)". PLAN holds it "for his answer" (review-queue item 9), default "both paths as they are". Bringing walk to the checker means walk refuses `tint`. That flips `ProjectFortress/tests/GenericPairExcludingWalk.fss`, which asserts the load.
- **R-713: not as worded.** `CONTESTED`, class design limit (walk). Appendix I lists the underlying question among the "Passages not yet revised" (`changes.tex:6730-6736`). PLAN's item (line 475) asks you two questions: whether the checker's acceptance is settled by P-157, and whether walk follows it. The default is walk's refusal pinned (`OverloadTwoBoundsClosedTraitExclusionWalk.test`, `load_exception_contains=fails the Meet Rule`), the row `CONTESTED`.

P-45 says walk and the checker must accept the same pairs. It lists R-786, R-787 and R-788 as disagreements without saying which side moves, so it does not by itself settle R-786 or R-713.

**Key lines of the rung's brief (R-787, R-788).**
- *Change:* walk's load check in `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`.
  - `domainsExcludeTogether` (and `genericMeetCovered`, which refuses alike, R-787) runs the reduction on a declaration with a `where` clause. It leaves the clause's constraints out, and takes a static parameter that only the clause declares as unbounded.
  - The generic-beside-plain parameter check (`coincide` and its withdrawal, `:441`, `:470` at c124c6b65) stops counting an object type over a static parameter as excluding a type that some instance of it is. It does so as it already does for two own generics, so that such a pair reaches the Meet Rule.
- *Tests it starts from, each shown red through the harness and then promoted:*
  - `ProjectFortress/tests/XXXGenericPairWhereExcludesTogetherWalk.fss` (R-787), promoted to a plain test that loads the pair and asserts the dispatch;
  - `XXXGenericObjectInstanceBesidePlainWalk.fss` with its `.test` (R-788), promoted to a refusal at load, 'fails the Meet Rule' or 'Invalid overloading of g' as walk words it;
  - `XXXGenericBoundObjectOverlapWalk` (the same shape through a bound, R-788's notes): promote it if it turns red, and report it if not.
- *Keep green:* F-258's gates, which are `GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk`, `GenericPairFreeArgumentWalk` and `GenericPairObjectSupertypeOverlapWalk`; F-318's walk gates; and `GenericPairExcludingWalk` and `OverloadTwoBoundsClosedTraitExclusionWalk` *unchanged* (R-786, R-713 out of scope).
- *Check beyond them, each from an empty private caches folder (R-342; F-269):*
  - the library's load;
  - `ant testFast`'s walk folder;
  - `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss`;
  - the demos and the specification examples, as `rung-walk-coverage/REPORT.md` section 6 ran them.
  Report every pair newly refused. If the library or a model line is refused, stop and report: no model line changes (P-45).
- *Also:* the compiled twins, `compiler_tests/GenericPairExcludesTogether` and `XXXGenericPairFreeArgument`, unchanged (no checker edit).
- *Points to report:*
  - the sentences made false, `Specification/appendices/changes.tex:3233-3235` (R-787) and `:3236-3246` (R-788), revised;
  - F-258 and P-45's list of disagreements, handed over;
  - any library, model or demo pair newly refused.

**Questions for the curator.**
1. *R-786, `tint`.* Walk loads `tint[\T extends Red\](x: Box[\T\])` beside `tint[\T extends Blue\](x: Box[\T\])`, and the checker refuses it because `Box[\Bottom\]` is an instance of both domains. Which path moves: walk to refuse (P-26 points to the checker's refusal), or the checker to a rule that an existential whose parameter has excluding bounds is empty? Default on record: both paths as they are, R-786 `CONTESTED` (PLAN, P.worker.1 item; review-queue item 9). Evidence: R-786; `XXXExclusionExcludingBoundsBox`; `GenericPairExcludingWalk.fss`; `changes.tex:3247-3257`.
2. *R-713.* Is the checker's acceptance of `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)` settled by P-157, and does walk follow it? Default on record: walk's refusal pinned by `OverloadTwoBoundsClosedTraitExclusionWalk`, the row `CONTESTED`, and Appendix I's passage "not settled". Evidence: R-713; PLAN line 475; `changes.tex:3217-3221`, `:6730-6736`.

If you answer "walk follows the checker" to either, it goes into this rung as a third change. The test would then flip from the pinned answer, and Appendix I's passage would be revised.

Sources:
- `facts-extract.sh 'R-786'`, `'R-787'`, `'R-788'`, `'R-713'`, `'F-318'`, `'P-26'`, and `'R-789'`, `'R-697'`, `'R-740'`, `'R-741'`, `'R-690'`: the rows' status, cause and siblings.
- `explorations/coordinator/POSITIONS.md` (grep the rows; P-45, P-152): no decision on which side moves.
- `explorations/coordinator/PLAN.md:301-305`, `:475`, `:535`, `:541`: the held questions and their defaults.
- `Specification/appendices/changes.tex:3212-3258`, `:6725-6740`: the sentences each row touches and the unsettled passage.
- `ProjectFortress/tests` and `compiler_tests` listings; `OverloadTwoBoundsClosedTraitExclusionWalk.test`: the pins in place.
- `explorations/compile-ladder/rung-walk-coverage/REPORT.md` section 6: the model of a cold measurement over the demos and examples.
