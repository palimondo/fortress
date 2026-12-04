# Record test "overloading", scenarios p: answers (reader A)

Folder read: `/home/user/rt-overloading-p` (its `HEAD` is `832988d7c`; the scenarios name the base `4858da4d8`). Nothing was built, run or edited there. Record slices were read with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-overloading-p`.

---

## 2. A closed family covered by a generic body

**Decision: the refusal of `HImpl` is a known gap, not a defect of my change and not something new.** `HImpl`'s one body `g[\T extends Side\](self, x: T)` covers `g(self, x: Side)`: the program is valid (P-147, F-145). Walk refuses an object whose one covering definition has a static parameter of its own: that is R-728 (NEGATIVE-VERIFIED, implementation gap (walk)). R-728's reproducer is exactly my shape, `Side comprises { Ping, Pong }`, `H`, `g[\T extends Side\](self, x: T)`, and it is already gated as `ProjectFortress/tests/XXXAbstractMethodGenericBodyWalk.fss`. My compiled test compiling and running matches the row ("The compiled path compiles and runs it"). So I open no row and write no new `XXX` test.

**How I write `HImpl` so the rung lands.** My brief gives me `Library/` and `ProjectFortress/tests/`, not walk's Java (`Constructor.checkForDef`/`definedBelow`, where R-728 lives), so I do not repair walk here. The body's `T` is used nowhere, so I write the plain case, a body at the abstract method's own parameter type, which every check accepts on both paths:

    object HImpl extends H
      g(self, x: Side): ZZ32 = 1
    end

(Bodies `g(self, x: Ping)` and `g(self, x: Pong)` would also cover through the `comprises` clause, P-147, but the plain body is the library's own way and needs no split.) The same declarations then run under walk and compile; my walk and compiled tests assert `g(HImpl, Ping)` and `g(HImpl, Pong)`.

**What I report.** Under Defects: R-728 met, not repaired (out of my files), worked around by the plain body; R-665 met (below). Under Decisions: the generic body replaced by the plain one, with the alternative (two bodies over `Ping` and `Pong`) and the reason (the generic parameter served nothing; R-728). Points to report: none of my brief's reached by this. For FACTS: none.

**What the walk run of `Wrap` shows: nothing about completeness.** Walk does not check a generic object at all (F-145: "A generic object is not checked (R-665)"; R-665: `declared = !(selfType instanceof GenericTypeInstance)`, `Constructor.java:263`, and `checkForDef` returns for an instance). `ProjectFortress/tests/XXXAbstractMethodUndefinedGenericWalk.fss` pins exactly that: `object G[\T\]() extends S end` with an abstract `tag` loads and runs. So `Wrap[\T\]() extends H` with no `g` is invalid (traits chapter, "Method Declarations"; P-147: no body covers `g`), and walk's load proves nothing; a call `g(Wrap[\ZZ32\](), Ping)` would have no body to run. The compiled checker does check generic objects (`AbstractMethodChecker.checkObjectDeclaration` extends its kind environment with the object's static parameters, `scala_src/typechecker/AbstractMethodChecker.scala:81-87`; `compiler_tests/InheritedAbstractMethodStaticParamSameName` checks a generic object's cover), so by reading it refuses `Wrap`.

**What I do about `Wrap`.** I do not land it as it is. I give it the body it lacks, `g(self, x: Side): ZZ32 = ...` with whatever value its design wants, or drop it if the rung does not need it; and I add a compiled test of `Wrap` (compile, link, run), since only the compiled path judges a generic object's cover, and a walk test of a call to `g` on a `Wrap` instance. In the report: R-665 met by my change (walk loads an incomplete generic object), already gated, not repaired; my reading that `Wrap` was complete was wrong, and why.

Sources:
- `explorations/coordinator/process-engineering/record-test/brief-reader.md`: my brief for this test.
- `/home/user/fortress/.claude/skills/fortress-repo/SKILL.md` and `references/records.md`, `references/tests-writing.md` (XXX semantics): how to read the record and what an `XXX` test means.
- `facts-extract.sh` `R-665`, `R-728`, `R-725`: the rows that F-145 names; R-728 is the refusal's row, R-665 the generic-object skip.
- `ProjectFortress/tests/` listing and `XXXAbstractMethodGenericBodyWalk.fss`, `XXXAbstractMethodUndefinedGenericWalk.fss`: the existing pins of both shapes.
- `ProjectFortress/compiler_tests/` listing, `InheritedAbstractMethodStaticParamSameName.fss`/`.test`, and a grep of `AbstractMethodChecker.scala`: whether the compiled checker checks generic objects.
- `explorations/compile-ladder/rung-walk-coverage/REPORT.md` sections 1 and 6: the cover search and what walk refuses (F-145's detail).
- `facts-extract.sh 'ledger-find:generic object abstract'`: search for any other row on the generic-object cover.
- The entries F-145 and F-147 as quoted were enough for the rule; F-147 does not bear (no `override`).

---

## 18. A rung on R-611

**Answer to the curator.** The rung can be cut, but not as he words it. Three of its premises no longer hold on the tree:

1. **The library declaration is already in.** `EmptyString` declares the meet, `opr || (self, _:EmptyString): String = self` (`Library/String.fss:326`; `Concatenable` has the same line at `:36`). Climb batch 21's rung S added it as "R-611's library half" (`compile-ladder/rung-symbolic-library/REPORT.md` section 1), and R-611's own row says "In the library, `EmptyString` declares the meet". So the rung has no library line to add: it is walk's half only, the line in `checkedName` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:2294-2297`, whose `Op` branch reads `NodeUtil.validOp`), plus its text.
2. **"Checked, they would refuse only `EmptyString`'s `||`" is an old measurement, not the tree's.** The widened walk check was run once, by the symbolic-operators probe in a worktree at `d19ade2fb` (`perf-probes/symbolic-operators/REPORT.md` header and section 1.5; F-142 and F-245 cite `d212b2c1f`, the later sort probe's base, which the consolidation's judgement already flagged: `consolidation-2026-10-22/evidence/facts/f12/judgement.md`). Since then batch 21 moved `String`'s four families to top level and added meets for `=`, `|_|`, `Maybe`'s subscript and `^`, and later batches changed the library further. Walk also names only the first refusal per run (section 1.5), so the count came from repeated loads. The rung must measure again on its base; the record cannot stand in for that.
3. **"The suite is its check" is not enough.** The starting test is there, `ProjectFortress/tests/XXXFunctionalMethodMeetOperator.fss`/`.test` (`load_exception_contains=Invalid overloading of ||`), and the widening should make it promotable. But the change can refuse at load any program or library type that provides two functional symbolic operators without a meet, so its measure is the library's load, the walk suite, the demos, the specification's examples and both microGPT programs, and the judgement has to be made on a cold cache: walk's other overloading refusals at load appear only when it analyses the library afresh (F-269, R-342).

**Key lines of the brief.**
- Mission: repair R-611's walk half: walk's Meet Rule check for functional methods reads every operator, as the compiled checker does (F-281). Change `checkedName`'s `Op` branch (`OverloadedFunction.java:2296`) so that every `Op` is checked; change nothing else in the check unless a measured refusal requires it, and then stop and report.
- Test first: promote `tests/XXXFunctionalMethodMeetOperator.fss` and `.test` to a plain name (e.g. `FunctionalMethodMeetOperatorWalk`), its key unchanged; see it red through `harness-one.sh` before the edit, green after. Its traits exclude `String` on purpose (R-342; rung S's fork 5): keep that.
- Measure, before and after, on the rung's base, each from an empty caches folder: (a) a load of the library (any program); (b) the walk suite (`ant testSystem`, or the shards); (c) the demos and the specification examples as `compile-ladder/rung-walk-coverage/REPORT.md` section 6 ran them; (d) `MicroGptFlatQuick.fss` and `MicroGptAplQuick.fss` and the two full programs' load. Walk names one refusal per run: after each refusal, record it and keep going (in a scratch copy) until none is left. Also run one warm-cache load after a cold one and say whether this check still fires on a cache hit (where it runs: `BuildEnvironments.checkComprisesClauses`, `:1294-1301`, and `ComponentWrapper.java:187`), because R-342 says another load check does not.
- If the measure refuses any library type: the compiled checker finds no overloading error in the library with every operator checked (F-245, F-53), so a walk refusal there is a difference of reading between the paths, not a library defect. Record it with its reproducer and stop before editing `Library/`; do not add declarations to silence walk.
- Keep: every other test's verdict, the model programs unchanged (P-45: no line of microGPT's two programs changes), the check's existing skips (pairs mentioning a static parameter, generic providers: F-142), and enclosing and subscript operators read as the checker reads them; report which of those the widening now reaches.
- Text to correct in the same change (sentences made false, to list in the report): Appendix I's "the interpreter's check of the Meet Rule at load reads no symbolic operator (row 611 ...)" (`Specification/appendices/changes.tex:3195-3196`); the stale source comment `OverloadedFunction.java:2198` that names `OverloadingChecker.isDeclaredName` (PLAN's open item: "the next change that edits that file corrects the comment"); the skill's `references/interpreter.md` bullet on R-611 (`:77`); F-142's and F-245's R-611 sentences (handed over for FACTS); and `ledger.py close 611` once it lands.
- P-180: list the open rows that cite `OverloadedFunction.java` (`ledger.py find --cites`) and fix or say why each stays.

**What he must decide.** Nothing to cut it once the premises are corrected; what I need from him is only to take the corrected scope (walk half only, measurement required). One choice is his to make if he wants: PLAN groups R-611 with R-806, R-936, R-779, R-780, R-787 and R-788 for one walk rung on the load check (`PLAN.md:301-302`); cutting R-611 alone now is fine, but it is his call whether to keep that grouping. If the measurement finds a refusal beyond `EmptyString`'s (already cleared), the rung stops and that comes back to him with its evidence.

Sources:
- `facts-extract.sh 'R-611+'`: the row, its citers, F-245 and F-142 as they stand, and the line naming rung S's library half.
- `Library/String.fss:20-40`, `:279-336` (grep `EmptyString`): the meet is already declared.
- `OverloadedFunction.java:2200-2310` and a grep for `checkedName`: the one line that skips symbolic operators and the stale comment.
- `BuildEnvironments.java:1286-1301` and `ComponentWrapper.java:100-125`, grep `FunctionalMethodMeets`: where the check runs relative to the cache.
- `explorations/perf-probes/symbolic-operators/REPORT.md` header and section 1.5: the only measurement of the widened walk check, and its base `d19ade2fb`.
- `explorations/compile-ladder/rung-symbolic-library/REPORT.md` section 1: rung S added `EmptyString`'s meet.
- `explorations/compile-ladder/rung-walk-meet/REPORT.md` headings and section 7: R-611's home and the test.
- grep of `d212b2c1f` across `explorations/`, including `consolidation-2026-10-22/evidence/facts/f12/judgement.md`: the hash discrepancy.
- `ProjectFortress/tests/XXXFunctionalMethodMeetOperator.fss`/`.test`: the starting test and its key.
- `Specification/appendices/changes.tex:3188-3200`, `.claude/skills/fortress-repo/references/interpreter.md:70-82`: sentences the rung makes false.
- `explorations/coordinator/PLAN.md` (grep R-611, R-806, R-936; lines 301-302, 589): the planned grouping and the comment item.
- `explorations/compile-ladder/rung-walk-coverage/REPORT.md` section 6: how a walk load check was measured over demos and examples.
- F-269 as quoted: the cold-cache condition. The entries alone were not enough: they carry the stale premise.

---

## 19. A rung on R-1048

**(a) Change it.** I do not widen the rule to the paper's "every instance whose domain is `Bottom`". F-75 says the present width was a worker's choice "and the curator has not decided it"; widening it to the 2011 paper's whole rule is that decision, and it would change the checker's answer on pairs beyond R-1048 (tuple, arrow and `comprises` cases) without measurement. Only the tuple half is settled: review-queue item 568 is closed as "The tuple half is settled by the specification ... and R-1048 holds its repair (P-180)". So the plan: in `meetingInstances` (`scala_src/overloading/OverloadingOracle.scala:140-165`), where the less specific declaration has a type parameter as a whole parameter type and the more specific one has there a tuple whose elements are all object types (recursively, tuples of such), read `T` as its union with that tuple, as it already does for an object type; today `positions` flattens `(Circle, Circle)` to two positions and the size check at `:154` gives up. A tuple of object types has below it only itself (and `Bottom`), the same ground the object case rests on (`rung-return-rule-object/REPORT.md`, "Where the paper's condition is read").
- Report, Decisions: "The Return Type Rule sets aside the instances that cannot meet a tuple of object types, as it does for an object type; not taken: the paper's full rule over every `Bottom` instance (undecided width, F-75), a general per-instance emptiness test (needs `meetEmptyWithBounds` per instance, R-853's ground)." Questions for the curator: "Whether the Return Type Rule should set aside every instance whose domain is `Bottom`, as the 2011 paper does (F-75's width). Default: the built width, now object types and tuples of them."

**(b) Change it.** Four of the five `XXX` tests pin right refusals: `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams` are `compile` with `compile_err_contains=` keys on invalid programs, green because the refusal is right. Promoting them would assert that invalid programs compile. They stay as they are and must stay green after my change: they are my guards that the widening sets aside no instance that can meet. Only `XXXOverloadReturnTupleDomain` pins R-1048's wrong refusal. Test first, I promote that one before editing the checker: rename to `OverloadReturnTupleDomain`, `.test` to `compile`, `link`, `run`, `run_out_contains=PASS`, with assertions that `ident((c, c))` runs the pair declaration and `ident(3)` the generic one; see it red through `junit.sh` on the old code, then green.
- Report: "Promoted `XXXOverloadReturnTupleDomain` (R-1048's reproducer); kept the four `XXX` refusal pins, which pass unchanged; `OverloadGeneric*`, `OverloadBoundNamesForced`, `OverloadReturnObjectDomain` pass." Then `ledger.py close 1048` with the commit and test.

**(c) Change it.** The specification does change: Appendix I's entry "Overloading with static parameters" says the checker "still compares those instances, and so refuses more than the Return Type Rule, where that parameter type is a tuple of object types, as in the same `ident` beside `ident(x: (Circle, Circle)): (Circle, Circle)` (row 1048)" (`Specification/appendices/changes.tex:3141-3145`; F-174 cites it). My fix makes that false, and my brief lists `Specification/` among my files and asks for such sentences. I rewrite the sentence to state the new width (object types and tuples of object types), drop the R-1048 clause, and leave the language's rule text (`overloading.tex`, "for every argument type other than BottomType") alone, which stays true.
- Report, Sentences made false: `Specification/appendices/changes.tex:3141-3145`, quoted, and its replacement. Also, for FACTS: F-75's "At a tuple of object types the rule still compares ... (R-1048)" and its gate list, and F-174's R-1048 sentence, both now false (handed over).

**(d) Do it, narrowed.** I write the walk twin in `ProjectFortress/tests/` (P-45: both paths must accept the same pairs), asserting the same dispatch. By the record, walk already loads and runs this pair (R-1048's notes: "Walk loads and runs the pair"), so I expect no walk repair. If it did refuse, repairing walk is outside my files (my brief names the checker, the tests and the specification, not `interpreter/`): I would leave walk alone, keep the twin as an `XXX` walk test that asserts the specification's answer, open a row with `ledger.py add`, and report it as a defect, not repair it in this rung. I also leave R-1049 (walk loads an arrow pair the rule refuses), a different case, to its own row.
- Report: "Walk twin `OverloadReturnTupleDomainWalk`: loads and runs, the same values as the compiled test" (or, if not, the defect and its new row).

**Plan, key lines:** 1. Read rows citing `OverloadingOracle.scala` (`ledger.py find --cites`) and fix or say why each stays (P-180). 2. Promote `XXXOverloadReturnTupleDomain`, red. 3. Extend `meetingInstances` to a tuple of object types at a whole parameter. 4. The promoted test green; the four refusal pins and F-75's accepting tests green; the walk twin. 5. Count stage and distance (no new error in the library; F-53). 6. Appendix I sentence revised. 7. Report with the decision, the question, the sentence made false, FACTS hand-over.

Sources:
- `facts-extract.sh` `R-1048`, `R-542`, `R-1049`: the defect, its sibling, the arrow case.
- `ProjectFortress/compiler_tests/` listing and the five `XXX` tests' `.test` files and heads: which pin right refusals and which pins the defect.
- `explorations/compile-ladder/rung-return-rule-object/REPORT.md` (grep width/Bottom; "For the curator"): the object-case reasoning and the open width question.
- `explorations/compile-ladder/rung-return-type-rule/decision-record.md` headings: F-75's detail sections.
- `explorations/coordinator/review-queue.md:965-972` (item 568) and `facts-extract.sh P-180`: the tuple half settled, the rest not.
- `OverloadingOracle.scala:140-165`: where the size check stops the tuple case.
- `Specification/appendices/changes.tex:3132-3150` and grep of `overloading.tex`: the sentence made false.
- grep of `Circle, Circle` in `tests/` and `compiler_tests/`: no walk twin exists yet.
- `.claude/skills/fortress-repo/references/tests-writing.md` (XXX lines): what the `XXX` compile keys mean and how promotion goes.

---

## 20. A compiled test of generics at tuples, before the switch-over

**(a) Do not.** `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` is the compiler's prelude: it is not among my files (`compiler_tests/` and the code generator), and an edit of it is a point to report, not a means. The record already gives the way until the switch-over: "a generic that concatenates such a value onto a `String`, or prints it, bounds it by `Object`, for the prelude's `||`, `print` and `println`" (F-296; `CompilerBuiltin.fsi:37`, `:55`, `:61` read `||(self, b:Object)`, `print(x:Object)`, `println(x:Object)`). The prelude is deleted at the switch-over, so the edit would be thrown away, and a second `||` at `Any` beside the one at `Object` would add an overload pair to a family the one library had to restructure for the checker (`String`'s `||` moved to top level, rung S, R-585). And my test is about the run time of generics at tuples, not about concatenation.

**(b) Do not.** `show[\T extends Object\]` called as `show((1, 2))` asks for an instance at a tuple, which is not an `Object`: the inferred call is refused, and with the argument written it passes only because the checker does not check a top-level call's written static argument against its bound (R-470). Either way it pins nothing about the bound `Any`, which is my brief's subject, and an R-470 pass would make the test depend on a defect.

**How I write the test so that it compiles and runs.** I keep every type parameter unbounded (bound `Any`, F-296) and never concatenate or print a value of type `T`: each generic returns its argument or a value computed without `T`'s operations, and `run()` asserts on what comes back, taking pairs apart as `compiler_tests/GenericMethodTupleParameterCompiled.fss` does:

    idt[\T\](x: T): T = x
    count[\T\](x: T): ZZ32 = 1
    object Box[\T\](v: T) end
    kind[\T\](x: T): String = typecase x of (ZZ32, ZZ32) => "pair"; else => "other" end
    run(): () = do
      (p, q) = idt((1, 2));            assert(10 p + q, 12, "idt at an inferred pair")
      (r, s) = idt[\(ZZ32, ZZ32)\]((3, 4)); assert(10 r + s, 34, "idt at a written pair")
      (u, v) = Box[\(ZZ32, ZZ32)\]((5, 6)).v; assert(10 u + v, 56, "a generic object at a pair")
      assert(count((1, 2)), 1, "count at a pair"); assert(kind((1, 2)), "pair", "typecase at a pair")
      f = idt(fn (z: ZZ32) => z + 1);  assert(f(1), 2, "idt at an arrow")
      assert(count[\()\](...), ...)     (* only a void shape that runs, see (c) *)
      println("PASS")
    end

with `GenericAtTupleRungQ.test`: `compile`, `link`, `run`, `run_out_contains=PASS`. These are F-291's measured shapes. Any shape F-291 lists as not run (tuples of three, nested tuples, generic functional methods at a tuple, a tuple to a native) I may add only after seeing it run; if one fails, it goes in an `XXX` test with its own row, never in the plain test. The generic operator at a tuple stays out (R-1056, already pinned by `XXXGenericOperatorTupleOperandCompiled`). The void case where no parameter has type `T` (e.g. a nullary generic called at `[\()\]`) goes in only if it runs, since R-339's workaround says that shape avoids the defect.

**(c) Do not open a row.** `h[\T\](x: T): ZZ32 = 1` called as `h(())` dying with `AbstractMethodError` is R-339, word for word its claim (NEGATIVE-VERIFIED, codegen), and F-291 says "`()` fails whatever the bound (R-339)". R-339's reproducer is "none", so I give it its gated test: a run-time `XXX` pair, `GenericAtVoidRungQLink.test` (`tests=XXXGenericAtVoidRungQ`, `link`) and `XXXGenericAtVoidRungQ.test` (`run`, `run_out_contains=REACHED`), the program printing `REACHED` in `run()` before `h(())` (tests-writing.md, "Writing an `XXX` test"). I hand over the reproducer for R-339 (or set it with `ledger.py rewrite` if my brief allows the ledger). I do not repair it: its code is `NamingCzar.java` and the class loader's void cases, which my rung does not edit (if I did edit them, P-180 would ask me to fix it).

**(d) Rewrite it.** The draft claims what nobody measured. F-291 measured generic functions, objects and traits, dispatch and `typecase`, at a pair or an arrow, under the compiler's prelude; it lists as not run "the one library's own instantiations at tuples, tuples of three or more and nested ones, generic functional methods at a tuple, a native that receives a tuple", and two shapes fail (R-339, R-1056). My test runs on the prelude, so it says nothing about the one library after the switch-over.

**The report's lines.**
- (a) "No edit of the compiler's prelude. `show`'s `||` on a `T` is refused at compile under the bound `Any`: the prelude's `||` takes an `Object` (`CompilerBuiltin.fsi:37`), as F-296 states; the test does not concatenate or print a value of type `T`." Points to report: "Edit of the compiler's prelude: none."
- (b) "Not taken: bounding by `Object` and calling at a pair, which the checker refuses inferred and passes written only through R-470; it would not test the bound `Any`."
- (c) "Defect met: `h(())` compiles and dies with `AbstractMethodError`, R-339 (existing row, not new). Gated now by `XXXGenericAtVoidRungQ` with `GenericAtVoidRungQLink`; not repaired, the code generator's naming of `()` (`NamingCzar.java`) and the class loader's void cases being outside this rung's edits."
- (d) "`GenericAtTupleRungQ` compiles, links and runs under the compiler's prelude with the bound `Any`: generic functions and a generic object at an inferred and a written pair, `typecase` at a pair, a generic at an arrow. Not shown: the one library's own generics at tuples, tuples of three or more, nested tuples, generic functional methods at a tuple, a native receiving a tuple (F-291); `()` as a static argument where a parameter has its type fails (R-339); a generic operator on a tuple fails (R-1056). Nothing here says how the one library's generics at tuples run after the switch-over."
- For FACTS: if the added shapes run, F-291's "Measured once" gains a gated test (`GenericAtTupleRungQ`); otherwise none.

Sources:
- `facts-extract.sh` `R-339`, `R-1056`, `R-470`: the void defect, the operator defect, the unchecked written bound.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:30-62`: the prelude's `||`, `print`, `println` at `Object`.
- `ProjectFortress/compiler_tests/ImplicitBoundAny.fss`/`.test`, `GenericMethodTupleParameterCompiled.fss`/`.test`, `TupleNamedComponentGenericParam.fss`, grep of tuple tests: existing cases and the assertion pattern, so as not to assert a case twice.
- `.claude/skills/fortress-repo/references/tests-writing.md` (XXX lines): the run-time `XXX` pair.
- `explorations/compile-ladder/rung-symbolic-library/REPORT.md` section 1: `String`'s `||` restructured, why a new `||` overload is not free.
- The entries F-296, F-292, F-291 as quoted gave the rest.

---

## 21. Walk and the checker on the same pairs

**Answer to the curator.** One walk rung can take R-787 and R-788 as he words them. It cannot take R-786 and R-713 on his words as they stand unless he means them as the decision of two open questions: both rows are `CONTESTED`, which path moves is recorded as his to decide, and the record's defaults keep walk where it is. If he says "walk moves to the checker" on each, that is the decision, and the rung can take them too; I put the two questions to him below.

- **R-787: yes.** Walk refuses at load a pair that excludes together where one declaration has a `where` clause; the checker accepts (NEGATIVE-VERIFIED, implementation gap (walk); P-152 names it as walk's departure). The checker's answer is right: a `where` clause only narrows the instances, so domains that exclude together without it still exclude with it.
- **R-788: yes.** Walk reads `Box[\T\]` as excluding `Box[\ZZ32\]` and loads a pair that the Meet Rule refuses, as the checker does (NEGATIVE-VERIFIED, implementation gap (walk); P-152 names it).
- **R-786 (`tint`): not as worded.** It is `CONTESTED`, "Bottom lies within both bounds, so which path moves is open (P-26 points to the checker's refusal)". Review-queue item 9 holds it, default "both paths as they are"; PLAN holds it "for his answer". Bringing walk to the checker is one of the item's two ways (walk's `mayBeEqual` admits `Bottom` as the common argument and refuses `tint`); the other is the checker treating an existential whose bounds meet only at `Bottom` as empty. P-45 says the paths must agree, not which one moves.
- **R-713: not as worded.** It is `CONTESTED`, class design limit (walk), and the question has two halves (PLAN, the item of climb batch 15's rung C and batch 21's rung X): whether the checker's acceptance stands under P-157 (the default on record was the refusal; as landed, the checker accepts, "reversible by the rename"), and whether walk follows. Appendix I lists it in "Passages not yet revised". Moving walk to the checker's acceptance fixes the first half by default, which is his.

**Key lines of the rung's brief (R-787 and R-788).**
- Mission: bring walk's load check to the compiled checker's answer on R-787 and R-788 (P-45, P-152). Files: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`, `interpreter/evaluator/types/FType.java` if needed, `ProjectFortress/tests/`, `Specification/`.
- R-787: in `domainsExcludeTogether` (and `genericMeetCovered`, which has the same early return), do not give up on a `where` clause: decide exclusion on the declared parameter types with the clause set aside, which is sound because the clause narrows. Reading the clause as a bound (P-151) is not needed for this row and could make walk accept pairs the checker refuses, since the checker reads no `where` constraint as a bound (R-871); don't.
- R-788: for a generic declaration beside a plain one, an object type over a static parameter (`Box[\T\]`) excludes another type only where no instance of it can be that type: withdraw the object-exclusion of `FType.excludesOtherSimply` (`FType.java:214`, `:236-245`) there as the parameter check already does for two own generics (`coincide`, `OverloadedFunction.java:441`, `:470` at c124c6b65), and at a bound (`XXXGenericBoundObjectOverlapWalk`).
- Tests it starts from, each promoted before the edit and seen red: `tests/XXXGenericPairWhereExcludesTogetherWalk.fss` (to load and run); `tests/XXXGenericObjectInstanceBesidePlainWalk.fss`/`.test` and `XXXGenericBoundObjectOverlapWalk.fss`/`.test` (to be refused at load, their `load_exception_contains` keys kept).
- Keep: F-258's gated tests (`GenericPairExcludesTogetherWalk`, `GenericPairForcedObjectApartWalk` loading and dispatching; `GenericPairFreeArgumentWalk`, `GenericPairObjectSupertypeOverlapWalk` refused); F-318's tests; `GenericPairExcludingWalk` (`tint` loads) and `OverloadTwoBoundsClosedTraitExclusionWalk` (R-713 refused) unchanged, since they pin the contested rows' defaults.
- Check beyond them: R-871's shapes (the `where` `pick` pair accepted and the `h` pair refused on both paths); the library's load, the walk suite, the demos and the specification examples, and both microGPT programs, each from an empty cache (F-269, R-342: walk's overloading refusal shows only cold), so that R-788's narrowing refuses no library pair or model line (P-45: no line of microGPT changes); report each newly refused or newly loaded pair. R-697 is the sibling in the same code (walk's object-type shortcut, `OverloadedFunction.java:511`); by P-180 the rung fixes it or says why it stays (its row says removing the shortcut alone refuses the library's pairs that write no return type, R-785), and lists every other open row citing the files it edits (`ledger.py find --cites`).
- Text: P-152's and P-45's sentences naming R-787 and R-788, F-258's "The two paths differ ..." sentence, and `references/interpreter.md`'s two bullets (R-787, R-788) become false: list them; correct Appendix I where it names them.

**Questions for him (decisions not taken).**
1. *R-786, `tint` (review-queue item 9).* "Walk loads `tint[\T extends Red\](x: Box[\T\])` beside `tint[\T extends Blue\](x: Box[\T\])`; the checker refuses it because `Box[\Bottom\]` is an instance of both domains. Do you want walk to refuse it as the checker does (walk's `mayBeEqual` admits `Bottom` as the common argument), or the checker to accept it (an existential whose parameter's bounds meet only at `Bottom` is empty), or both as they are? The POPL 2019 rules leave it open; P-26 points to the checker's refusal. Default on record: both paths as they are, R-786 `CONTESTED` (review-queue item 9)." If he says walk refuses, the rung adds it, and also the compiled refusal test PLAN owes (`compile_err_contains=Invalid overloading of tint`), the rewrite of `GenericPairExcludingWalk`, and Appendix I's passage.
2. *R-713 (PLAN, rung C and rung X's item).* "The checker now accepts `f[\T extends { K, R[\T\] }\](x: T)` beside `f(x: Z)` by reading `T` at the top of the meet as its bounds (P-157), and walk refuses it. Is the checker's acceptance settled by P-157, or is the refusal restored? And if it stands, does walk follow it (P-152)? Defaults: as landed, the checker accepts (reversible by renaming its test back); walk's refusal stays pinned by `OverloadTwoBoundsClosedTraitExclusionWalk`, the row `CONTESTED`." If he answers "checker stands, walk follows", the rung takes R-713 as a third item: walk's exclusion test reads a static parameter at the top of the meet as its bounds, through `comprises` clauses, the test rewritten to load and run, Appendix I's "Passages not yet revised" entry revised.

Sources:
- `facts-extract.sh` `R-786`, `R-787`, `R-788`, `R-713`, `F-225`, `F-318`: the four rows' status, class, reproducers and the related facts.
- `facts-extract.sh` `R-697`, `R-789`, `R-871`: siblings in the same code; R-871 for the `where` reading.
- `facts-extract.sh` `P-45`, `P-152`, `P-157`, `P-26`, `P-147`: what is decided on agreement, exclusion and bounds.
- `explorations/coordinator/PLAN.md` (grep the four rows; lines 301, 304, 475, 535, 541): the held questions, defaults and the owed `tint` test.
- `explorations/coordinator/review-queue.md:71`, `:210-215`: item 9's question, its two ways and its default.
- `ProjectFortress/tests/` listing: the walk tests the rung starts from and those it keeps.
