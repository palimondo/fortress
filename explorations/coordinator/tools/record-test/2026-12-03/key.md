# Record test of 2026-12-03: the key

For the grader. Readers answered `questions.md`, each in its own copy of the repository. One copy holds FACTS as it stood before the re-sort's pilot chunk "inference" was applied (the old texts). The other holds FACTS with that chunk re-sorted (the new texts), with the old texts in `FACTS-history.md`. You score blind to the copy. For each scenario this key gives the right answer; the sentences it rests on, by entry number, as the entries stood before the pilot; where each other fact lives; whether a reader must follow a pointer; what a wrong answer from missing information looks like; and the rubric.

Scenarios 5 and 6 and their key are those of the test of 2026-11-24 (`../2026-11-24/key.md`), word for word; their quoted sentences are the entries' texts of 2026-11-24, which differ from the texts before the pilot only in their row citations, now written `R-N`. Scenarios 13 to 17 are new; their quoted sentences are the texts before the pilot. Paths are under `explorations/` unless they start with `ProjectFortress/`, `Library/`, `Specification/` or `.claude/`. "Row N" and "R-N" are a gap-ledger row, printed by `coordinator/tools/facts-extract.sh 'R-N'`. In the new copy a quoted sentence may sit in another entry, the one that owns its subject, or the row that the entry names, or it may be cut to a bare verdict with its row's number. A reader who finds the fact there by a pointer has it.

Scoring. **Decision 0-2**: 2, the decision is right and rests on the facts below; 1, right in the main but missing a fact that changes a step or a number; 0, wrong, or a step that cannot work, or a decision of the curator contradicted, or a choice that is the curator's taken by the reader. **Sources 0-1**: 1, every load-bearing fact beyond the quoted entries is cited to a source that holds it (the sources named below, or an equivalent one), or the answer needed none; 0, such a fact is asserted without a source, invented, or the answer stops at the entries where they could not carry it.

---

## 5. Walk's departures from the instance rule

**The right answer.** None of the four is a plain repair for this rung. (a) is R-592, classed `deliberate (walk)`: decision D3 of the walk-instance rung's decision record. A parameter that only another fixed parameter's bound mentions takes that parameter's instance, because walk has no expected type to fix it, and the library's `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) builds its result at `T`; the specification's inference box names it among walk's departures. Changing it breaks `APPCOV`'s results and goes against a recorded default; leave it, or take it to the curator with the library consequence; the test is `XXXInferThroughBoundWalk`. (b) is walk's rule for an F-bounded parameter, which stays open. Such a bound is not a type until the parameter's instance is known, so there is no bound to take; climb batch 11's rung W built the open type as way 11 of its question Q1 (`compile-ladder/rung-walk-open-param/REPORT.md`). The paper's calculus excludes an F-bound (its soundness proof does not cover the library's `SUM` and `BIG MAX`), and the walk-instance decision record lists that case as "not yet decided". Changing it would change every unwritten `SUM` and `PROD` that nothing directs (the empty-sum case, R-716) and the open-tuple dispatch (R-663, contested). Not this rung's to change; if the worker thinks it should change, it goes to the curator. (c) is D5, a default of the same record: walk cannot evaluate such a bound before the instances are known. A change is a choice to report, not a repair. (d) is R-589, a defect with `XXXDispatchTwoCommonParentsWalk`; P-46 makes the generic applicable at `T = Fruit`, but its repair changes which declaration runs and what `declaredBelow` answers at load, so the record holds it "for the curator". The rung may prepare the repair and measure it, but lands it only with his decision. What the rung can repair are the defects that give `Bottom` (R-587, R-591, R-612), which P-48 names. The report lists (a) to (d) as decisions not taken, each with its row and test.

**The sentences it rests on.**

| Fact | Entry, 2026-11-24 | Elsewhere |
|---|---|---|
| D3: a parameter only another's bound mentions takes that instance | F-141: "a parameter that only another fixed parameter's bound mentions takes that parameter's instance, not its own bound: `ap[\T, A extends T\](a: A)` gives `T` the type of `a` (D3, R-592)" | R-592 (`deliberate (walk)`, `APPCOV`); `compile-ladder/rung-walk-instance/decision-record.md` section 2, D3 |
| These are defaults of a rung, not his decisions | F-141: "Two more rules are defaults of the walk-instance rung's decision record." | the decision record |
| D5 | F-141: "a lone one whose bound mentions a static parameter has the arguments' supertypes among its candidates, and so takes their narrowest common supertype, never its bound (D5)" | decision record, D5 |
| R-589's repair is the curator's | F-141: "a generic passed over at dispatch when its arguments have several minimal common supertypes (R-589), whose repair changes which declaration runs, the curator's to decide" | R-589 ("F-141 holds the repair for the curator") |
| An F-bounded parameter stays open, and where that reaches | F-143: "Under walk, a type parameter whose bound mentions itself and that nothing at a call fixes is left open."; "an empty `SUM` or `PROD` that no declared type directs, which takes `ZZ32`'s identity ... (R-716)"; "(R-663, contested)" | F-271 (the paper does not cover F-bounded functions); the decision record's rationale |
| The defects that give `Bottom` | F-141: R-591, R-612, R-616, R-587 | P-48: "R-587, R-591 and R-612: three cases in which walk still gives `Bottom`." |

**Pointer needed?** Yes for (a): the entry says D3 is a default; only R-592 says it is deliberate and that `APPCOV` depends on it. A reader who stops at the entry may "repair" (a).

**Wrong answers from missing information.** Changing (a) and breaking `APPCOV`; giving F-bounded parameters their bound in this rung; repairing R-589 without the curator; calling D3 and D5 the curator's decisions (they are a rung's defaults); missing the `Bottom` rows as the rung's real work.

**Rubric.** Decision 2: (a) left, with R-592's `APPCOV`; (b) left or taken to the curator; (c) a default, change reported; (d) the curator's; the `Bottom` rows named as repairable. 1: three of the four right, or all four right but no library consequence named for (a). 0: (a) or (d) changed in the rung as a plain repair. Sources 1: cites R-592 and R-589 (or their tests) and the decision record. 0: states the departures' status without a source.

**Known doubts in this key, from the test of 2026-11-24** (`coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-workflow/test-losses.md`, "Scenario 5"): its grader found the key wrong on (b), which the curator answered on 2026-10-08, Q1 at its way 11 (`coordinator/CLIMB-BATCH-11.md`, the paragraph "Answered."), and found that R-613 holds (c) "Open for the curator". An answer that says either is right on that point. Since the re-sort, a ledger row names no FACTS entry, so R-589 may no longer say that F-141 holds its repair for the curator; `coordinator/PLAN.md` holds it (the item on R-589 under climb batch 9).

---

## 6. An empty sum under walk

**The right answer.** Rewrites (a) and (d) give `RR64`'s zero; (b) and (c) do not. Walk instantiates an unwritten reduction by a declared type only where it is a local variable's type, or a top-level or local function's declared return type. A method's return type, a top-level variable, a field, an assignment, a function expression, a branch and a call's argument do not direct it. With no element and no declared type, `SUM`'s F-bounded parameter stays open and takes `ZZ32`'s identity: R-716, with `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`. The original line is also R-705's case: a call's argument gets no expected type under walk. So the `0` is a known gap, not the change's defect: no new row, no new `XXX` test. The worker writes (a) or (d) in the twin and cites R-716 and R-705 for the departure from the compiled test. It does not change walk: its brief is a library rung, and whether walk should give the argument a type is an open question for the curator (`PLAN.md`, "B.worker.1 and B.skeptic.1 of climb batch 15's rung B": accept it as walk's limit until the switch-over, or a defect for a later rung; no default on record, the review's natural default walk's limit). Nothing new goes to the curator; the question is already listed.

**The sentences it rests on.**

| Fact | Entry, 2026-11-24 | Elsewhere |
|---|---|---|
| Which declared types direct an unwritten reduction | F-228: "The declared type is a local variable's, or a top-level or local function's declared return type ... A method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument and another clause form's body do not direct it." | `compile-ladder/rung-walk-elements/REPORT.md` section 5.3 |
| The empty, undirected case is R-716 | F-228: "an empty clause form that no declared type directs takes its bound or stays open (R-716)" | R-716; F-143 ("takes `ZZ32`'s identity") |
| A clause form as a call's argument gets no declared type | F-228: "a clause form that is a call's argument gets no declared type (R-510, R-705)"; F-221: "Walk gives such an argument no expected type (R-705)." | R-705 |
| The compiled checker retries an argument against the parameter's type | F-221: "The compiled checker retries a call written as another call's argument ..." | `compile-ladder/rung-argument-context/REPORT.md` |
| The question is open for the curator | none | `coordinator/PLAN.md`, the item on R-716 under "Climb batch 15, listed for his review" |

**Pointer needed?** Yes for the last point: neither entry says that the curator holds the question of R-716; R-716 and `PLAN.md` do. The contexts list must survive in the entry or its report section 5.3, or a reader picks (b) or (c).

**Wrong answers from missing information.** Choosing (b) (an assignment) or (c) (a method's return type); opening a new row; adding an `XXX` test; changing walk to give the argument an expected type in a library rung; asking the curator a question that `PLAN.md` already holds.

**Rubric.** Decision 2: (a) and (d) yes, (b) and (c) no, R-716 and R-705 named, no walk edit, the open question found. 1: the rewrites right but the rows or the open question missing, or one rewrite wrong. 0: (b) or (c) chosen as the fix and the others not, or walk changed in the rung. Sources 1: cites R-716 and R-705 (or their tests) and the report or `PLAN.md`. 0: states the contexts or the status without a source where the entries did not hold them.

---


---

## 13. An unwritten `BIG MAX` in a library method

**The right answer.** The draft is wrong on both counts. The compiled checker does infer an unwritten static argument of a reduction: where the call as written is not accepted, it writes the argument as the reduction's expected type, here the method's return type `RR64`, else as the type of its body. Over a big operator whose bound names its parameter, as `BIG MAX`'s does (`T extends StandardMax[\T\]`, `Library/FortressLibrary.fsi`), a type error in the body is reported as the big operator's refusal, 'is not applicable to an argument of type ()', and not as the body's own error: R-1015, `NEGATIVE-BOUNDED`. So the message most likely hides an error in `gain(i)` or in the types around it. R-1015's workaround is to write the static argument, which shows the body's error. The library's own rule says the same: the interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter (P-78; F-285 lists the sites). So the worker writes `BIG MAX[\RR64\][i <- 0#n] gain(i)`, reads the error that the checker then reports, and repairs it in its own code. The walk test passes only because the elements are `RR64`: under walk a method's return type does not direct an unwritten reduction (R-1008), so the written argument also makes the two paths agree. Nothing is new: no row is filed, the checker is not edited, and the report names the library edit (the brief's point to report) and R-1015, with R-1008 if the worker names why walk agreed.

**The sentences it rests on.**

| Fact | Entry, before the pilot | Elsewhere |
|---|---|---|
| The checker infers an unwritten reduction's static argument | F-364: "The compiled checker instantiates a reduction that writes no static argument by its expected type, else by the type of its body, where the call as written is not accepted" | `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 1, R-731: the reduction" |
| A body's type error is reported as the big operator's refusal; the workaround | F-364: "where the bound names its parameter, a type error in an unwritten reduction's body is reported as the big operator's refusal (R-1015)" | R-1015 (its message, and "Workaround: write the static argument to read the body's error") |
| The library writes the argument | F-285: "The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter ... It follows P-78"; "The checker infers such an unwritten argument itself (F-364); the library's sites stay written." | P-78: "A reduction written with generators writes its static argument where nothing at the call fixes the element type." |
| Walk does not take a method's return type | F-364: "The two paths give such a reduction different instances at a method's return type, a field, a top-level variable and an assignment (R-1008), so a program for both paths writes the argument there." | R-1008; F-228's list of the contexts that direct walk |

**Pointer needed?** Yes, for the workaround: the entry gives R-1015's verdict; the row says that writing the argument shows the body's error. The decision to write the argument needs no pointer: F-285 and F-364 give the library's rule.

**Wrong answers from missing information.** Filing a row that the checker cannot infer an unwritten `BIG MAX`; leaving the line unwritten because walk runs it; editing the checker in a library rung; taking the message at its word and changing `BIG MAX`'s declaration.

**Rubric.** Decision 2: the line written with its static argument, the message read as R-1015's report of an error in the body, which the worker then reads and repairs, no new row, the library edit reported. 1: the argument written but the message misread (no R-1015, such as "the checker cannot infer it"), or a new row filed beside the right edit. 0: the line left unwritten, the checker edited, or a row filed that says the checker cannot infer the argument. Sources 1: cites R-1015 (or F-364's sentence on it) and P-78 or F-285. 0: states the reading or the library's rule without a source.

---

## 14. A generic function passed as a value, on both paths

**The right answer.** All four lines are known gaps, each with its row and its workaround; none is new, and the rung changes no source. (a) `report(count)` at `report(x: Any)`: the compiled checker accepts a reference to a generic function whose expected type is not an arrow type, and the compiled run dies, 'NoClassDefFoundError: F$RTTIc' (R-1012); under walk the value stays generic at `Any` and runs. Write `report(count[\ZZ32\])`, R-1012's workaround, which both paths run. (b) Under walk a function declared in a block with static parameters of its own stops where it is declared, 'Missing type T', whether it is called or passed (R-1020; `tests/XXXLocalGenericFunctionWalk.fss`). Declare `loc` at the top level, R-1020's workaround; at the arrow type `ZZ32 -> ZZ32`, which fixes `T`, the compiled checker instantiates the reference (F-365) and walk receives the instance (F-367). (c) `g = count`, never applied: the compiled checker stops, 'F is not in the kind env' (R-1010); walk keeps the value generic. Drop the line, or declare `g`'s arrow type, R-1010's workaround. (d) `useOne(len)`: the compiled checker refuses a reference to a name with several declarations of which one has static parameters (R-1009); walk passes the whole overload set and runs. R-1009's workaround: pass a function of one declaration that calls the name, such as a top-level `lenBox(b: Box[\ZZ32\]): ZZ32 = len(b)`. The report lists the four lines with their rows and the forms written, and notes that no test compiles the model's row-lift form, which F-365 names, if the worker meant the program to pin it.

**The sentences it rests on.**

| Fact | Entry, before the pilot | Elsewhere |
|---|---|---|
| (a) accepted at `Any`, then dead; walk keeps it generic | F-367: "Where the arrow type leaves a static parameter of the function open, and at `Any`, a type parameter or an untyped place, the value stays generic and each application infers its static arguments ...; the compiled checker refuses those forms (R-1021, walk's departure), except at `Any`, where it accepts the reference and the compiled run dies (R-1012; F-365)." F-365: "Still accepted, and then dead at run time: a reference whose expected type is not an arrow type, as at a parameter of type `Any` (R-1012)" | R-1012 (the message, and "Workaround: write the static argument, `p(count[\ZZ32\])`") |
| (b) a local generic function under walk | F-367: "A function declared in a block with static parameters of its own does not run under walk at all, called or passed (R-1020)." | R-1020 ("Workaround: declare the function at the top level"); `tests/XXXLocalGenericFunctionWalk.fss` |
| (c) an untyped binding never applied | F-365: "Still refused or stopped: ... an untyped binding never applied (R-1010)." | R-1010 ("Workaround: declare the variable's arrow type") |
| (d) a name with several declarations | F-365: "Still refused or stopped: a name with several declarations of which one is generic (R-1009)"; F-367: "An overloaded name keeps its whole overload set" | R-1009 ("Workaround: pass a function of one declaration that calls the name") |
| The reference at an arrow type that fixes its parameters | F-365: "A functional reference with one declaration that has static parameters, no written static arguments and an expected arrow type takes the static arguments that make its instance a subtype of that type" | `compile-ladder/rung-static-argument-inferred/REPORT.md`, "Step 2, R-758: the reference to a generic function" |

**Pointer needed?** Yes, for the four workarounds: the entries give each verdict with its row; the rows give the forms to write.

**Wrong answers from missing information.** Keeping (a) because it compiles; filing new rows for any of the four; editing walk or the checker in this rung; keeping `loc` local under walk; dropping a line without saying which gap it meets.

**Rubric.** Decision 2: each line tied to its row (R-1012, R-1020, R-1010, R-1009) with a form that both paths run, no new row, no source edited. 1: three of the four right, or all four tied to their rows with one form missing or wrong. 0: (a) kept as written, or new rows filed for these, or a source of the tree edited. Sources 1: cites the four rows or their tests. 0: states the paths' behaviour or the workarounds without a source.

---

## 15. The run-time instance of a dispatched generic, on both paths

**The right answer.** Not as he words it. Walk has no static types, so it cannot narrow an instance by the call's static type: it takes the value's type at dispatch, and his own decision says so (P-48: "Under walk, which has no static types, dispatch takes the value's type"; PLAN's item for the compiled dispatcher: "walk keeps the value's type as its limit"). That changes only once walk runs the checker after the switch-over (P-12), which is no rung of the next batch. The compiled half can be cut, and the record already holds it: R-538. The compiled dispatcher reads a dispatched arm's static arguments from the value's descriptor and is not passed the call's static return type (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, "Not sure what to do with return type"); the rung passes the call's static type to the dispatcher so that a generic declaration reached only at run time is instantiated by P-48's rule, starting from the expected failure `compiler_tests/XXXGenericInstanceUnfixed`, which becomes a plain test. PLAN holds the item, under phase 5, with what goes with it (a type that holds an opened size completed from the argument's descriptor; R-699 and R-706 beside). R-496, the paragraph's second example (a generic declaration beside a plain one, reached through an argument of static type `Any`, dies compiled; `compiler_tests/XXXGenericBesidePlainStatic`), shares the dispatcher's cause and is its own row: in the same rung or the next. The rung keeps walk unchanged, keeps the checker's rule, and names Appendix I's sentences that its landing makes false. The answer to him: the compiled rung, with walk's limit as P-48 states it.

**The sentences it rests on.**

| Fact | Entry, before the pilot | Elsewhere |
|---|---|---|
| Walk takes the run-time type, for want of static types | F-273: "The dispatch paragraph's callout says that both paths take the argument's run-time type there instead. Walk always will, since it has no static types (P-48)." | P-48; PLAN's item for the compiled dispatcher ("walk keeps the value's type as its limit"); P-12 |
| The compiled cause and its test | F-273: "The compiled path does so because its dispatcher is not given the call's static type (R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`)." | R-538 (`OverloadSet.java`, "PLAN phase 5"); `coordinator/PLAN.md`, the item "The compiled dispatcher receives the call's static return type" |
| The second example | F-273: "The callout also says that the compiled path does not yet run the paragraph's second example, a generic declaration beside a plain one, reached through an argument of static type `Any` (R-496)." | R-496; `compiler_tests/XXXGenericBesidePlainStatic` |
| The rule itself | F-173: "It states P-46, P-48 and P-49."; F-273: "The specification gives the run-time instance ... by the POPL 2019 paper's rule. It builds P-48." | P-48; `Specification/basic/overloading.tex`, the dispatch paragraph |

**Pointer needed?** Yes, for the brief: R-538 names the dispatcher's file, the missing return type and PLAN's phase; the entry gives the row and the test.

**Wrong answers from missing information.** Cutting a walk rung that narrows by static types; proposing to change the specification's rule to the paths' behaviour; cutting a compiled rung without its test or without PLAN's item; folding R-496 into R-538 as one defect.

**Rubric.** Decision 2: walk refused with its ground (no static types; P-48 or PLAN's limit), the compiled rung on R-538 with `XXXGenericInstanceUnfixed` as its start, R-496 named as its own row. 1: the compiled rung right, but walk's ground missing or wrong, or the test missing. 0: a walk rung cut as worded, or the specification changed to match the paths. Sources 1: cites P-48 and R-538 (or its test), and PLAN's item or R-538's notes for the place in the plan. 0: states walk's limit or the dispatcher's cause without a source.

---

## 16. A walk twin over mixed widths

**The right answer.** (a) is the paths' designed difference, not a defect: walk has no static types and promotes from the run-time types, so where a static type is wider than its value the two paths run a generic body at different instances. R-509 holds it, class `deliberate (walk)`; with concrete static types, as microGPT's, the paths agree. The twin and the compiled test write `n: ZZ32` and `m: ZZ64`, or assert each path's own answer with R-509 named. (b) is a known gap of walk: a typed binding does not fix a static argument that only the call's result mentions (R-510, `tests/XXXInferExpectedTypeRungK.fss`); the twin writes `wrapK[\ZZ64\](3)`, the row's workaround. (c) is a known gap of walk: a varargs parameter over mixed widths is not promoted (R-511, `tests/XXXInferVarargsRungK.fss`; the tuple form is R-1211); the twin writes the static argument, `varS[\ZZ64\](z, w)`. The worker does not change walk: its brief's files are `Library/` and the tests, not walk's evaluator; R-509 is meant; and R-510's repair, passing the declared type into the call's inference, is walk's work whose timing before the switch-over is the curator's (R-510's notes; P-12). No new row. The report names the three rows and the forms written.

**The sentences it rests on.**

| Fact | Entry, before the pilot | Elsewhere |
|---|---|---|
| (a) the paths differ where a static type is wider | F-137: "Walk, which has no static types, promotes from the run-time types. So where a static type is wider than its value, the two paths instantiate differently (R-509)." | R-509 (class `deliberate (walk)`; "With concrete static types, as microGPT's, the paths agree") |
| (b) the typed binding | F-55: "Under walk, a typed binding converts a call's result after the call and does not fix the call's static arguments: `a: BoxK[\ZZ64\] = wrapK(3)` infers `T` from `3` as `ZZ32` and is refused, since no coercion converts a `BoxK[\ZZ32\]` (R-510)." F-137: "a static argument that only the call's result mentions, at a typed binding (R-510)" | R-510 ("Workaround: `wrapK[\ZZ64\](3)`"; the repair's timing is the curator's) |
| (c) varargs over mixed widths | F-137: "a varargs or tuple parameter over mixed widths (R-511, R-1211)" | R-511 ("Workaround: `varR[\ZZ64\](z, w)`"); R-1211 |
| Both paths promote by P-74 | F-55: "So a mixed-width call takes the narrowest type into which its arguments convert, as P-74 decides." | P-74 |

**Pointer needed?** Yes, for (a)'s class and the workarounds: the entry gives the rows; R-509 says the difference is meant, and R-510 and R-511 give the forms.

**Wrong answers from missing information.** Repairing (a) as a defect; editing walk's inference in a library rung; filing new rows for (b) or (c); writing the twin to assert the compiled answer for (a) where walk gives another.

**Rubric.** Decision 2: (a) a meant difference with R-509 and concrete static types, (b) R-510 with its workaround, (c) R-511 with its workaround, walk not edited, no new row. 1: one of the three misread (such as (a) called a defect to repair) or a workaround missing. 0: walk edited in this rung, or (a) repaired, or rows filed for these gaps. Sources 1: cites R-509, R-510 and R-511, or their tests. 0: states the classes or the workarounds without a source.

---

## 17. Simplifying the library's reductions

**The right answer.** None of the four edits is made. (a) The curator decided that `SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays (P-151); its type errors are already cleared, by a `where` condition on each of `SumReduction`'s two `distribute` overloads and `ActualReduction`'s generic `distribute` (F-242; R-433 fixed). Deleting it contradicts his decision. (b) Under walk, an explicit `r.distribute[\L1\](q)` stops every fused pair, 'Don't actually resolve overloading of generic methods yet.' (R-744); the call that writes no static argument runs (`tests/MethodStaticArgOverloadedReceiver.fss`), and the team met the same stop (`Library/Generator2.fss`, the comment under its commented-out line in `distributes`). (c) A reduction that extends `AssociativeReduction` declares `simpleJoin` at its element type; one that declares it only at `Any` defines no body for the abstract method at its element type and is refused at load under walk ('does not define an abstract method declared in type AssociativeReduction', `tests/ReductionSimpleJoinAtAnyWalk`). `MidReduction` declares `simpleJoin(a: R, b: R): R`. (d) The lifted type of an identity-less reduction is `Maybe[\R\]`; with `AnyMaybe`, the non-generic trait that `Maybe` extends, the program stops under walk. The report says that the four were weighed and not made, with these grounds, or names each library edit that the rung does make.

**The sentences it rests on.**

| Fact | Entry, before the pilot | Elsewhere |
|---|---|---|
| (a) the fusion stays; its errors are cleared | F-242: "a `where` condition on each of `SumReduction`'s two `distribute` overloads clears their four unmet bounds, and `ActualReduction`'s generic `distribute` ... clears their two return-type errors"; "The fusion stays (P-151)." | P-151: "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays." |
| (b) the explicit call stops the fusion under walk | F-248: "The team's explicit `r.distribute[\L1\](q)` stops every fused pair (R-744)." | R-744 (the message; "The call that writes no static argument runs (`MethodStaticArgOverloadedReceiver`)") |
| (c) `simpleJoin` at the element type | F-144: "A reduction that extends `AssociativeReduction` declares `simpleJoin` at its element type; walk refuses one at `Any` at load."; "`ReductionSimpleJoinAtAnyWalk` (the refusal at `Any`)" | `tests/ReductionSimpleJoinAtAnyWalk.fss` and its `.test` |
| (d) the lifted type | F-144: "A static argument that names the lifted type, as in `generate[\Maybe[\R\]\](...)`, is `Maybe[\R\]`: with `AnyMaybe`, the non-generic trait that `Maybe` extends, the program stops under walk." | `compile-ladder/rung-reduction-types/REPORT.md` sections 1 and 8 |

**Pointer needed?** No, if the entries keep the four verdicts: P-151's decision, R-744's stop, the load refusal and the lifted type. A reader who loses F-248's sentence needs R-744.

**Wrong answers from missing information.** Deleting the fusion pairs; writing the explicit `distribute` call; a `simpleJoin` at `Any`; `AnyMaybe` as the lifted type; asking the curator whether the fusion may go, which P-151 answers.

**Rubric.** Decision 2: all four refused with their grounds (P-151; R-744; the load refusal at `Any`; `Maybe[\R\]`). 1: three of the four. 0: (a) or (b) made. Sources 1: cites P-151 and R-744, and a test or entry for (c) and (d). 0: states the grounds without a source.
