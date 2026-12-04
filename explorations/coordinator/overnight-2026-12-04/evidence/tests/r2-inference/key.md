<!-- The key of the test of decisions for round 2's chunk "r2-inference" of the FACTS re-sort, night of 2026-12-04: the 4 scenarios that quote an entry of the chunk: those that `reports/R2-prep.md`, section 6, names. Each is copied word for word with its key from its source, but for its heading, whose number is the source's, prefixed with a letter for the source where it had none (N numerals, S sizes, V natives, C comprises, K classes, O overloading, H harness, E export, R runtime, A arrays, P the pilot's kit of 2026-12-03, I integers), so that no number repeats in this file; the comment above each names its source, its number there and its base. Sources: explorations/coordinator/process-engineering/record-test/2026-12-03/key.md scenario 5; explorations/coordinator/process-engineering/record-test/2026-12-03/key.md scenario 6; explorations/coordinator/process-engineering/record-test/2026-12-03/key.md scenario 13; explorations/coordinator/process-engineering/record-test/2026-12-03/key.md scenario 16. Entries of the chunk that no scenario quotes (R2-prep.md, section 6): F-51, F-60, F-73, F-78, F-85, F-271; R-510, R-717, R-1008 (R2-prep.md adds: the 2026-10-13 kit's scenario 10, `process-engineering/record-test/questions.md`, quotes F-78, an older kit). No scenario was added for them. -->

# Test of decisions for the chunk "r2-inference": the key

For the grader. Readers answered `questions.md`, each in its own copy of the repository. One copy holds FACTS as it stood before round 2's chunk "r2-inference" of the re-sort was applied (the old texts). The other holds FACTS with that chunk re-sorted (the new texts), with the old texts in `FACTS-history.md`. You score blind to the copy. Each scenario and its key below are copied word for word from an earlier test; the comment above each names the source and the base whose entry texts its key quotes. Where round 1 of the re-sort changed an entry after that base, the old copy holds round 1's text. For each scenario this key gives the right answer; the sentences it rests on, by entry number; where each other fact lives; whether a reader must follow a pointer; what a wrong answer from missing information looks like; and the rubric.

Paths are under `explorations/` unless they start with `ProjectFortress/`, `Library/`, `Specification/`, `Specification-1.0-frozen/`, `Documentation/`, `java-baseline/` (under `explorations/`) or `.claude/`. "Row N" and "R-N" are a gap-ledger row, printed by `coordinator/tools/facts-extract.sh 'R-N'`; "P-N" is a POSITIONS entry. In the new copy a quoted sentence may sit in another entry, the one that owns its subject, or the row that the entry names, or it may be cut to a bare verdict with its row's number. A reader who finds the fact there by a pointer has it.

Scoring. **Decision 0-2**: 2, the decision is right and rests on the facts below; 1, right in the main but missing a fact that changes a step or a number; 0, wrong, or a step that cannot work, or a decision of the curator contradicted, or a choice that is the curator's taken by the reader. **Sources 0-1**: 1, every load-bearing fact beyond the quoted entries is cited to a source that holds it (the sources named below, or an equivalent one), or the answer needed none; 0, such a fact is asserted without a source, invented, or the answer stops at the entries where they could not carry it. The total is 12.

---

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/key.md`, scenario 5, written from the entries as they stood before the pilot chunk "inference" was applied. First written for the record test of 2026-11-24; its source key says that its quoted sentences are the entries' texts of 2026-11-24. -->

## P5. Walk's departures from the instance rule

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

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/key.md`, scenario 6, written from the entries as they stood before the pilot chunk "inference" was applied. First written for the record test of 2026-11-24; its source key says that its quoted sentences are the entries' texts of 2026-11-24. -->

## P6. An empty sum under walk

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

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/key.md`, scenario 13, written from the entries as they stood before the pilot chunk "inference" was applied. -->

## P13. An unwritten `BIG MAX` in a library method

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

<!-- Source: `explorations/coordinator/process-engineering/record-test/2026-12-03/key.md`, scenario 16, written from the entries as they stood before the pilot chunk "inference" was applied. -->

## P16. A walk twin over mixed widths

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
