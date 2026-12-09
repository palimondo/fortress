<!-- The record-landing checker's report for climb batch 39, run 1, round 1: each change of owed.md and each line of the writers' "Not in owed.md", pass or each failure with its class, the passage, the source that shows it and the correction, then the mechanical checks of mech-1.md. -->

# The check of climb batch 39, run 1's record landing, round 1

Read at the worktree `/home/user/fortress-landing-39`, AT `7e6b5c1ac`: `owed.md`, the evidence files, `record.apply`, `clean.txt`, the two writers' reports, `mech-1.md`, and `git diff 7e6b5c1ac -- explorations/ ':!explorations/coordinator/PLAN-history.md'`, with the sentences of each changed entry compared old against new. The rules: `.claude/skills/coordinator/references/record.md`, "What an entry is" and "The pass"; `tools/record-clarity/check.md`, step 1; `climb-batch-workflow.md`, "After the landing", step 2.

**Counts:** 103 blocks (C1 to C100, and the routing writer's three lines of "Not in owed.md"; the entries writer has none): 90 pass, 13 fail. The failures by class: coverage 2, fidelity 5, form 6, subject 1, direction 1, routing 0.

"Body order" below is "What an entry is": "It holds, in this order, only the parts that the entry has: further claims on the subject; limits ...; how it works; what it means for the work ...; open defects; a choice made without the curator's word, marked as below, or the decision that it builds, as 'It builds P-48', with its subject; its evidence; the report section that holds the detail."

## FACTS: the pass on each entry that the batch added or changed

### C1, F-53: pass

Weight none, writer none; not in the diff, so its figures are the commit stage's. Subject: one, the two counts at the last landed gate. Form: one opening sentence with no example or limit; what each count counts, its classes, the count stage's faults, evidence ("the two tables of climb batch 39's gate"), detail. Direction: no skill named; its sentences on `tools/distance/classify.py` and the count stage's three red faults are facts of the revival's tools that no skill states (`grep -rn 'expectedCheckerCrash\|shadow-src' .claude/skills/` finds nothing), so they stay.

### C2, F-75: fail

Added: "(F-119, the scalar extension at a `Vector`; ...)", a pointer kept by question 1: F-119 holds "The same four at a `Vector[\T,n\]` are not declared: P-45's positional rule refuses them beside the unsized block (R-1342; F-75)". Fidelity: pass.

- **form.** Passage: "The equal-count scope and the comparison of kinds are the rung's choices, which the curator has not decided (...). Whether the positional rule stays ... is the curator's to decide (F-174, ...). It builds P-45." stand second to fourth of the body, before the further claims ("The Return Type Rule sets aside every instance whose domain is `Bottom` ...", "The positional rule compares a size parameter with a type parameter ...", "In the interpreter's library ... the two rules refuse no pair (F-53)"), the limit ("The checker builds that only in part ...") and the defect (R-1048); and "It builds P-45." carries no subject. Source: body order. Correction: further claims first (the positional rule, the `Bottom` instances, the size against the type parameter with its pointer to F-119, the library's pairs), then the limit with its consequence (`ident` beside `ident(x: Circle)`, F-376) and R-1048, then the two choices and "It builds P-45, overloads that differ in their static parameters.", then "Gated by" and "Detail". No other word changes.

### C3, F-119: pass

Added: "At a number type that a program declares, as `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`, the `Matrix` four raise `CastError`, under walk and compiled (R-1356)." Question 2. True to R-1356's claim ("a `Matrix` at a program's own number type raises `CastError` at each operation that casts `map`'s result to `Matrix`"), and `Library/FortressLibrary.fss:3313-3343` casts each of the eight; the cause stays in the row. Subject, form (claims, limits, evidence read in `FortressLibrary.fsi` and the gated tests, detail) and direction hold.

### C4, F-136: fail

Added: "An object's own method beside a generic method that it inherits dies in the class loader where a call reaches the inherited arm (R-1354)." Question 2, true to R-1354's claim. Cut: "Where the argument is a `ZZ32`, the second form runs, ...": question 6, since the general sentence covers it and `compiler_tests/GenericBesidePlainZZ32.test` stays gated; the writer's search finds no live citer. Fidelity: pass.

- **form.** Passage: "Generic dotted methods whose arms rename or reorder their static parameters, and a generic declaration beside a plain one reached through an argument of static type `Any`, run: the dispatcher casts such an arm's answer to its range (F-376; ...)." is a further claim, and stands after "Limits: ..." and the two defects (R-1354, R-499). Source: body order. Correction: move it before "Limits:", after "(`compiler_tests/NatBoundDisp`; `TypeBoundDisp` at a type)."

### C5, F-240: pass

Weight none, writer none; not in the diff. One subject, the two stages' times at the last landed gate; one opening sentence; "So a time compares only with one taken under a like load" says what the fact means for a reading of a later time (question 2), not a rule of work; evidence the log's file times and `distance.txt`; its pointer is a report section, no skill.

### C6, F-273: fail

Cut: "The compiled path runs the paragraph's second example, ...": question 1, F-136 holds "a generic declaration beside a plain one reached through an argument of static type `Any`, run" with the same test; `facts-extract.sh 'F-273+'` finds no entry or row that points to F-273; the cut is right.

- **form.** Passage: "It builds P-48." is the body's first sentence, before its further claims and its open defect (R-538), and carries no subject. Source: body order. Correction: move it after "(R-538, the expected failure `compiler_tests/XXXGenericInstanceUnfixed`)." as "It builds P-48, the bound of a type parameter that a call does not fix."
- **fidelity.** The entry gives its evidence only as "Detail: `Specification/basic/overloading.tex`, section "Overloading Resolution", its `revival-dispatch` callout; ..." and never its kind. Source: "What an entry is": "Every FACTS entry states its evidence and, in words, its kind". Correction: before "Detail:", "Read in the specification's dispatch paragraph and its callout; R-538's case observed in its expected failure."

### C7, F-282: pass

Added: "the cover reads only the Return Type Rule's clause; this is read in the code (`ExportChecker.returnBelowAtInstance`), and no run shows such a pair." Question 4. Read at the worktree: `ExportChecker.scala:647-664`, `case _ => true` and `STypesUtil.hasInferenceVars(rg) ||`. Form, subject and direction hold.

### C8, F-365: fail

Added: "It builds P-51 at a call written as another call's argument." Question 2: it replaces the marker of an open fork, and the review's finding 1 settles the fork by the team's text, P-51 ("the curator wants the type inference rules unified across contexts") and walk. Fidelity: pass; no queue item or default remains.

- **form.** Passage: the decision sentence stands third, after the retry's claim and before the further claims (the refusal 'does not fix B', an arrow type with its own static parameters, the variable bound with no type, a static parameter named as another's, the memo, `GenericReferenceBesideGenericCall`) and the defects (R-1010, R-1009, R-1012, R-1013). Source: body order. Correction: move it after "(R-1013)." and before "Tests:".

### C9, F-370: pass

Changed: "(R-1032, its repair the curator's to decide)", question 2, "What an entry is" on a pointer to a choice; R-1032 is `CONTESTED` and item 552 is open in (b).

### C10, F-376: pass

Added, each true at the worktree (`OverloadSet.java:2102-2128`): "the generic arms of F-136 (renamed arms of dotted methods, a generic declaration beside a plain one)", question 1; "a dispatcher without a principal member casts no arm's result to its range", question 2 (`if (principalMember == null ...) return false`); "Two more limits are read in the code, and no run of the current code shows them.", question 4; the wall-5 limit, question 2 (probe A, "Wall 5", observed on the code before the cast; `namesStaticParameter` gets `f.getF().staticParameters()` alone); the `bool`/`opr` limit, question 2 (`forVarType` and `forIntRef` only; P's `SKEPTIC.md`, "What I checked", item 3). R-699's message is gone. The rows' numbers for wall 5 and the probe of C83 are the coordinator's (C82, C83).

### C11, F-378: pass

"Still failing:" becomes "Limits:". No sentence added.

### C12, F-436: pass

Cut: the override bridge through a later supertrait, no limit since R-1281's fix; question 1, F-455 holds "an override reached through a later supertrait is bridged at its own instance (`overrideBridges`)", and F-436's limits point to F-455.

### C13, F-443: fail

The cuts in R-1357's and R-1352's items are right.

- **direction.** Passage: the same list keeps other rows' messages and causes: "`tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException', since a class made from a tuple's run-time type names the tuple `ConcreteTuple` (R-1279)"; "`every` of a rank-2 left range, as `((0,0)#).every(-1,-1)`, 'AbstractMethodError' at `BoundedRange`'s descriptor (R-1280)"; "beside a declaration that a coercion reaches, 'Ambiguous coercion' (R-1277; ...)"; and "A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time: its RTTI names the trait's interface and its descriptors name the carrying class, so a static argument inferred from a value's run-time type makes another instance; no program shows it (R-995)." Source: the rows' claims hold each message and cause (`facts-extract.sh 'ledger:1279'`, `'ledger:1280'`, `'ledger:1277'`, `'ledger:995'`; R-995's claim is that sentence nearly word for word); "What an entry is": "Only the row holds the gap's error message, cause and workaround". The sort's C13 named only the two new items, but the pass on the entry is the whole entry's. Correction: "`tests/StrictEquivalenceRuleWalk.fss` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)` (R-1280)"; "beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call)"; "A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time; no program shows it (R-995)."

### C14, F-449: pass

Added: "runs at `44676da5ae`", question 4, the code state that bounds the run (rung P's `REPORT.md`, "The ladder": `V16bTransposeOp3Api` "runs", verifier on, on the final code `44676da5ae`, on `origin/wip/rung-compiled-pair-dispatch`); the Detail's new section, question 4.

### C15, F-450: fail

- **fidelity.** Passage: "On the compiled path ... a run stops before the step, at these walls in order: R-1172, ...; R-1173 at the corpus, ...; and the mask, the first matrix that the object builds: a matrix that the library builds loads (F-451, the compiled sized vectors), and what stops the run at the mask is not measured." The entry asserts that something stops the run at the mask on the current code. Source: the probe's `REPORT.md:66`: a scratch copy whose loaders read no file "ran until the mask, which stopped at R-1054", and with the verifier off at R-1234's kind; run 1 closed both rows (`rows.md`); no run since reached the mask. So a stop there is not shown, and "what stops the run" says more than the evidence. Correction: "...; R-1173 at the corpus, whose document count is read from its file; past them, a copy whose loaders read no file reached the mask, the first matrix that the object builds, and whether a run passes it now that a matrix that the library builds loads (F-453, the library's matrices with the verifier on) is not measured." (The pointer moves to F-453 with C16's correction.)

### C16, F-451: fail

Added: "`scale` is not run at a vector sized by a generic object's parameters", question 2; the `scale` Detail, question 4.

- **subject.** Passage: "A matrix that the library builds loads with the verifier on (`one_library_tests/OneLibraryRunMatrixSizes`), and the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (...; the ladder's `L14VecArith`, observed at `deddc90f83`)." Source: F-451's opening, "vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run", covers neither claim: a matrix that the library builds is no such vector, and `Vector[\RR64,4\]` is sized by a numeral. F-453 owns the first ("A choice it settles: ... the library's matrices and rank-3 arrays, load with the verifier on", with the same test), so question 1 replaces it by F-453's number. Before the round both stood in the limits as the contrast that the limits need. Correction: no new claim. The limits read: "the read `a[i, j]` of a matrix that the library builds, which loads (F-453), stops (R-1171) where `get((i, j))` runs; ...; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters;". "since R-643's fix" stays in the history; the Detail stays.

### C17, F-452: pass

Changed limits, question 2: "dies at the array's size read at run time, before the assignment (R-1173)" (rung K's `REPORT.md:44-48`, 'NoClassDefFoundError: n#87$RTTIc' "at the array's reflected size, not at the assignment"); "walk stops with an internal error at a subscripted assignment to a declaration that takes one tuple index (its expected failure ...)" (K's `SKEPTIC.md:87-91`, `InterpreterBug` at `c[i, j] := 7`), where `owed.md`'s "refuses" was wrong and the writer says so. The plan, the queue item and the status went. Line numbers cut, question 5. Body order holds: "what it means" ("a fix ... belongs in the method invocation's check"; "The choice a later worker would get wrong") comes before the limits, which are open defects.

### C18, F-453: pass

R-1353's cause and the line span cut; "a generic member's arm dies at the call, in either form (R-1353)" keeps the symptom.

### C19, F-454 merged into F-277: fail

Coverage: done, `record.apply:9` holds `merge F-454 into F-277` and F-277's new line; nothing pointed to F-454 (`git grep F-454` at AT: FACTS only, its own line). Fidelity: F-454's claim, its limit, its example and its test are all in F-277 (`compiler_tests/ExclusionSizedVectorScalar` under `compiler_tests/Exclusion*`); its "builds P-157 for the sized ranks" is F-277's "It builds P-157". Added: the opening's clause (question 2, the search for the empty meet), "Where that bounds reading ... (`forcesCycle`): no finite type is its own vector's element." (question 2), "A variable at the top of an intersection or union does not count." (question 2), "So a generic operator ... beside `AdditiveGroup`'s `+`." (question 2, why the library's sized `Matrix` operators are valid), the test and the Detail (question 4).

- **form.** Passage: "A variable at the top of an intersection or union does not count." (a limit) stands between the two merged claims, and "It builds P-157." stands second, before the claims, the limits and the defects (`tint`, R-786; R-713), with no subject. Source: body order. Correction: the claims first (the `self` reading; the `comprises` reading with its marker; the functional method's second arrow and the bounds conjunct; the empty meet; the sized operator beside `AdditiveGroup`'s `+`; walk's load of the vector pairs' shape, F-318), then the limit (a variable at the top of an intersection or union) and the defects (`tint`; R-713), then "It builds P-157, the exclusion test that reads the self type and the bounds.", then "Gated by" and "Detail".

### C20, F-455: pass

Changed: "(`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`)", line span cut, question 5; "(P-45: declarations whose bounds differ overload each other)", question 2, the bounds a worker writing a bridge must match. Subject: its opening's two claims share the inherited generic methods through any supertrait, as `owed.md` weighed.

## Other entries that the range made false

### C21, F-349: fail

Added, each from the C5 probe's sections 2, 3 and 8: "It compares the declarations' instances at the call, not the parameter types that they declare, which its choice without coercion compares (`moreSpecificDeclaration`).", question 2 and 3 (section 3: `bestMatchWithCoercion` compares instances by `Coercions.moreSpecific`; `bestMatchInternal` reads declared domains); "Where no declaration is generic and the relation has no cycle, that is the specification's choice ...", the old sentence narrowed to its truth; the tie sentence, question 2; ", read in the code", question 4; "The tie is observed in runs at `ed7fe1a9a3` and at code equal to `690f0eaa69` (...), with no test.", question 4 (the probe's base build is `/home/user/fortress-base39` at `690f0eaa69`; `git diff --stat 690f0eaa69 d503b733f` touches only `changes.tex`); the Detail, question 4. Fidelity: pass; no more than the probe shows, walk only.

- **form.** Passage: the open defect, "A generic declaration whose instance at the call has the parameter types of a declaration declared strictly inside it ties with that declaration, ... an open defect (...)", stands before the claim on how it works, "Walk's rule for a numeral at a call runs before it: ... (F-366)." Source: body order. Correction: move the tie sentence after "(F-366)." and before "Source:".
- **coverage (the sort's omission).** F-26 is made false by the same finding, and no change lists it. Passage: F-26, "Under walk, when one of two applicable declarations has static parameters of its own, the call chooses between them on their declared domains where exactly one lies inside the other.", with no limit to the path without coercion. Source: the C5 probe's section 2, `CoercedTieBox.fss`: `pick[\T extends Number\](x: T, b: Box[\T\])` beside `pick(x: RR64, b: Box[\RR64\])`, called with a `ZZ32`, stops with 'Ambiguous coercion' on the landed tree and the base, where F-26's rule runs the plain declaration, whose declared domain lies inside the generic's; section 3: only `bestMatchInternal`, the path without coercion, reads declared domains. A worker who reads F-26 makes the choice that the probe's proposed entry warns of. Correction: a change of kind "made false", weight high, writer entries, its ground the C5 probe's sections 2 and 3 and C21: F-26 gains, by the fewest words, "where the two apply without coercion; among declarations that apply only with coercion, walk compares their instances (F-349)". The skill's `interpreter.md:22` is C81's already.

### C22, P-45: pass

The sentence that the tree made false is "Walk chooses among overloads by the parameter types that each declaration declares, not by the order in which they are written."; it states his requirement and stays, and the entry's list of walk's departures gains one item, by the fewest words, as the curator's rule of 2026-10-31 allows. Not cut only, so `cut-only.txt` is rightly empty.

- Before: "... and refuses three of one name and the same bounds where the third covers the overlap of the other two (R-1270); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788)."
- After: "... (R-1270); among declarations that apply only with coercion, walk compares their instances at the call (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects"); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788)."
- What he decided, before and after: "Overloaded declarations may differ in their static parameters." Where it applies, before and after: the specification, the compiled checker ("checks the Return Type Rule over every instance ..."), walk's choice and load, and the library's repairs. What it requires, before and after: "Walk chooses among overloads by the parameter types that each declaration declares ... Walk and the checker must accept the same pairs. The library repairs, by declarations of its own, the overload sets that the checker refused, and no line of microGPT's two programs changes." Unchanged. The probe's section gives way to the row's number at C82.

### C23, F-264: pass

Added: "eighteen", and "and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119)", question 2 (`Library/FortressLibrary.fss:3313-3343`, eight `cast[\Matrix[\T,n,m\]\]`; ten plus eight); "the first ten operators' casts" and "at the first ten operators", question 4, keeping the walk test's and the review's claims to the ten they cover; "A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356).", question 2, R-1356's claim with its symptom. F-119 cites the same row for the scalar extension's four; each entry cites the row, neither restates the other.

### C24, F-151: pass

The count goes; F-119 holds sixteen.

### C25, F-317: pass

"the sixteen generic declarations"; the comment's new content, question 3 (the entry's subject is that comment; `Library/FortressLibrary.fsi:2867-2871`); "and rewrote it in December 2026 (`87057ad27f`)", question 4 (`git blame`: `:2867` from `c2b4e2c959`, `:2868-2871` from `87057ad27f`). The claim that the comment is the revival's stays.

### C26, F-433: pass

Added to the departures: "and under walk a dotted call that writes a generic method's static argument does not read the declarations' bounds, so it can run a declaration whose bound the argument breaks (R-1358)", question 2, R-1358's claim with its symptom ("`Q.n[\ZZ32\](4)` runs `n[\T extends String\](x: T)`"). The opening claims number and kinds only, so nothing else changes.

## Checked and left as they stand

### C27, F-119 (the probe's proposed entry 2): pass

No question keeps it: the pair's validity is F-53's count and walk's load, the tie a worker meets is F-349's; "under walk no call ties between them alone" is the probe's section 2, kept in its report.

### C28, P-46: pass
### C29, F-229: pass
### C30, F-367: pass
### C31, F-444: pass

### C32, P-30, P-29 and P-87: fail

- **coverage (the sort's omission).** Passage: P-45, "and no line of microGPT's two programs changes", which this round's P-45 edit (C22) left as it stood, rightly. Source: `grep -n 'two programs' explorations/coordinator/POSITIONS.md` finds P-29, P-30, P-45 and P-87; C32 names three, and C99's held ask names P-30, P-29 and P-87. Naming C5 in P-45's requirement changes where his rule on model lines applies, as C32 says of P-87. Correction: C32 and C99 name P-45 beside P-87: it waits with them for his answer on P-30's minute; no writer changes it.

### C33, P-48: pass
### C34, the entries that name a changed entry for a part that did not change: pass
### C35, probe A's and probe B's "For FACTS": pass

## The gap ledger

### C36 to C45: pass

Writer none: the coordinator's step 2 before run 2's launch (C82), and C45's landing check prints no finding (`mech-1.md`). No `rows.rewrite`, so no row changed.

## PLAN

### C46, PLAN.md:9: pass

"C4 and the APL program 7 of 7 at every landing ... to climb batch 39's run 1 (each gate's `summary.txt`, its `# microgpt-walk` lines)", the batch's figures in `gate/summary.txt:161-164`; "stopped after 2 checks at that landing on walk's coercion tie (F-349)", the review's section 6 ("its loader and corpus checks passed, then 'ProgramError: ...'"); "7 of 7 since its vocabulary's fix (`53a5c5566e`)", section 6.

### C47, PLAN.md:10: pass

The landed form of the live thread: "At the last landed gate, climb batch 39's (`ed7fe1a9a`, run 1 of ...)".

### C48, PLAN.md:11: pass

Twenty-six batches; PLAN-history's landed line says "phase 4's 26th batch", after 38c's "25th".

### C49, PLAN.md:12: pass

His standing go of 22:5x UTC for all four runs (`BOOT.md:30`), run 2's rungs (`CLIMB-BATCH-39.md:583`), the review's steps due before run 2.

### C50, PLAN.md:47: pass
### C51, PLAN.md, the new line after :48: fail

- **fidelity.** Passage: "Each becomes a row once it reproduces on the landed build. Where it reproduces, run 2's rung S takes it: D2 in the same pass as S's fork S2 in `CodeGen.java`, wall 5 in `OverloadSet.java` after R-1173. Otherwise it waits for climb batch 40, on the code generator's line of "Beside the steps"." Source: the review's "The steps due before run 2's launch", step 4: D2 "in S's step 1, where it reproduces ... If S's size is judged too much for one rung, it waits for climb batch 40's first code-generator rung"; wall 5 "in S's section, as a step after R-1173, where wall 5 reproduces ... Else climb batch 40, with R-1353." After "Where it reproduces", "Otherwise" sends a wall that does not reproduce to climb batch 40, and drops the condition on which a reproduced wall waits. Correction: "... wall 5 in `OverloadSet.java` after R-1173. If S is judged too large for one rung, it waits for climb batch 40, on the code generator's line of "Beside the steps", wall 5 with R-1353."

### C52, PLAN.md:55: pass
### C53, PLAN.md, the sub-line beside R-1314: pass
### C54 and C55, PLAN.md:95: pass

`PureList`'s 64 errors "at which a linked `tests/SkipListTest.fss` stops": RECORD.md:278, "linked by hand, `SkipListTest` stops at `Library/PureList.fss`'s 64 errors (K.reserved.1)".

### C56, PLAN.md:97: pass
### C57 and C58, PLAN.md:98: pass

`OverloadSet.java:2114-2128` is `namesStaticParameter` at the worktree.

### C59, PLAN.md:100: pass
### C60, PLAN.md:111: pass
### C61, PLAN.md:132: pass
### C62 and C63: pass

Writer none; PLAN.md:44's count and :49's sentence wait for the coordinator's ladder run, as the routing report names.

## PLAN lines moved to PLAN-history

### C64, PLAN.md:46: pass

The `LOOK` line of `plan.md`, moved word for word (`plan-moves.py`: pass), its reason built by `6798813cd`. The landing's line is in the landed form that `update.py`'s `LANDED_LINE` reads: "- **Climb batch 39**, phase 4's 26th batch, landed 2026-12-09 at `ed7fe1a9a`; its review is `reviews/batch-39-review.md`." The lead's "19 rows closed and 10 opened, the open rows from 638 to 629" is the review's title (15 and four more).

### C65, PLAN.md:94: pass
### C66, PLAN.md:96: pass

The second `LOOK` line, built by `412121e44`.

### C67, PLAN.md:379: pass

Moved as settled by the team's text and landed at `412121e44a`, a landed change, not his word.

### C68, PLAN.md:376-378: pass

## The review queue

### C69, item 648: pass

Moved to (a), "Settled or stale at a landing", whose lead reads "Each settled by a decision of his or the specification's text, not by his word on the item": its text cites `var-ref.tex:34-39` at `a874948ac`, `inference.tex:54-56`, P-51, walk and P-180, and the commit `412121e44a`; it claims no word of his. The review judges K1 no real fork (Part 1, finding 1), so the item is not consequential and closes as landed. Counts: 24 open, "Before the switch-over" 5, the theme 3, the section 2; `queue-check.py`: pass.

### C70, item 60: fail

- **fidelity.** Passage: "... so a `Vector` plus a number loses its size to the checker (R-1342); the way within the rule is functional methods of trait `Vector` (F-75)." Source: F-75 holds the refusal (the positional rule's size against a type parameter) and no way; R-1342's notes hold "Way within the record: the eight as functional methods of trait `Vector`, as its own `+` is". Correction: "... is refused beside the unsized block's `[\T, I extends Index\]` (F-75, the positional rule), so a `Vector` plus a number loses its size to the checker; the way within the rule is functional methods of trait `Vector` (R-1342)."

### C71 to C73: pass

No new item: the run's one item is settled (C69), and the record's other forks and reserved points close as landed (C98).

## INDEX

### C74, the line for `run-c5/fable/fast-2026-12-08.md`: pass

The header comment's sentence, word for word.

### C75: pass

## Other notes

### C76, CLIMB-BATCH-39.md:1449: pass

10 GiB, the record's "1.5 GiB a rung plus 4 GiB"; about 12 hours, the review's finding 3.

### C77, CLIMB-BATCH-39.md:1139: pass

`tests/XXXSubscriptAssignTupleIndexWalk.fss` is on step 7's list (`suite-compiled.tsv:241`).

### C78: pass

## For the coordinator

### C79 to C100: pass

Writer none; nothing was written for them. C99's held ask gains P-45 by C32's correction.

## The writers' "Not in owed.md"

### The entries writer: none

No entry or row outside `owed.md` changed: each line of `record.apply` answers a change of C2 to C26.

### PLAN.md:199, climb batch 38c's review's process findings 1, 3, 4 and 5, moved as built: pass

`1edad3218a` ("Batch workflow: the test before an item reaches the curator, a rung priced by its rows, a home for each new row, and a defect known only by reading left for the coordinator") changes `climb-batch-workflow.js` and `climb-batch-workflow.md`, the line's two homes, and is in the base's history; the reason in PLAN-history names it.

### PLAN.md, the new line in the place of :199, the compiled suite's driver: fail

- **fidelity.** Passage: "not built: the driver's last change is `4cbd1b1c8e`." Source: `git log -- explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh` gives `98b3593c05` (2026-12-07) last; `4cbd1b1c8e` ("Step 7: a renamed listed program that fails prints LEAVES ...") changes `coordinator/tools/suite-compiled/`, not the driver at `:91-96`. The item is not done (the driver still asks `imports_helper`), and its home under "Work that can start now", PLAN's home for tool changes, is right. Correction: "the driver's last change is `98b3593c05`", here and in `routing-report.md`.

### PLAN.md, the new line after :50, climb batch 39b: pass

A planned run that has not landed gets its line in its phase, not in the landed form, which `update.py` takes as the next batch; its go and rungs from `BOOT.md:30` and `CLIMB-BATCH-39.md:583`.

## The mechanical checks of mech-1.md

No check fails ("Every check passes."). The lines it reports:

- `words-subset.py`, P-45: exit 1, information. Cause: P-45 adds words, the C5 probe's departure (C22), which is not a cut, so `cut-only.txt` is rightly empty.
- `lengths.py`: pass; 14 entries over 600 grew, reported only: F-349 +940 (C21), F-277 +903 (C19, the merge), F-376 +709 (C10), F-264 +252 (C23), the others +9 to +208 (C3, C7, C9, C14 to C17, C25, C26, C22). C13's and C16's corrections shorten two.
- `check-index.sh`: pass; its two prose paths that resolve nowhere (`library-scalar-extension-review-probes/run-all.sh`, `tests/ComprisesOwnTypeParameter.fss`) stand in INDEX at AT, not this round's.
- `record.py check`: pass; its reported history lines (`FACTS-history.md:9618`, `:14737`, `:14743`; POSITIONS-history's `HELD.md` headings) stand in `checks.md` before the round.
