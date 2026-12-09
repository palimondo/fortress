<!-- The entries writer's report for climb batch 39, run 1 (landing ed7fe1a9a): each change of owed.md whose writer is "entries", C2 to C26, with its old and new words, its meaning and the questions that keep each added sentence. -->

# The entries writer's report, climb batch 39, run 1

The whole new line of each entry is in `record.apply`, and `clean.txt` holds the same 25 lines alone (24 from owed.md, and F-26 from the fix round). The old line of each entry is the current line of `FACTS.md` or `POSITIONS.md`, which `record.py` copies to the history. Below, each change gives the words that changed, old and new. Every other sentence of the entry is as it stands.

No change makes a row's status change. No entry is removed. One entry is merged (F-454 into F-277).

`skills-lint.py` and `record.py` did not run in this session: a Python command needs an approval that this headless session cannot get. `checks.sh` runs both.

## C2, F-75

- Old: "is not compared; it is why the library's scalar extension keeps a `Vector`'s size nowhere (R-1342; `compile-ladder/rung-library-scalar-float/REPORT.md`, section 4)."
- New: "is not compared (F-119, the scalar extension at a `Vector`; `compile-ladder/rung-library-scalar-float/REPORT.md`, section 4)."
- Meaning: unchanged. F-119 holds the consequence, with R-1342 (question 1).

## C3, F-119

- Added after "(R-1342; F-75).": "At a number type that a program declares, as `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`, the `Matrix` four raise `CastError`, under walk and compiled (R-1356)."
- Meaning: a limit added from its ground, R-1356 and rung L's skeptic's finding 2. The cause stays in the row only.
- Kept by question 2: a worker who uses the scalar extension at a program's own number type acts on it.

## C4, F-136

- Cut: "Where the argument is a `ZZ32`, the second form runs, since the run time and static code name the type alike, by its payload class (F-388; `compiler_tests/GenericBesidePlainZZ32.test`)."
- Added after "(by reading; R-499).": "An object's own method beside a generic method that it inherits dies in the class loader where a call reaches the inherited arm (R-1354)."
- Meaning: the cut sentence was the exception to a death that rung P's cast removed; the general sentence before it now covers the `ZZ32` case. The test stays gated. The search before the cut (`git grep` of "by its payload class (F-388") finds only FACTS.md and a postmortem's evidence file, which records history. A worker who dispatches a generic declaration beside a plain one reads the general sentence and acts the same.
- The added sentence is kept by question 2: it names a death that a worker can meet, and no entry cited R-1354.

## C6, F-273

- Cut: "The compiled path runs the paragraph's second example, a generic declaration beside a plain one, reached through an argument of static type `Any` (`compiler_tests/GenericBesidePlainStatic`)."
- Meaning: unchanged for F-273's subject, the instance that the specification gives. The cut fact is F-136's, with the same test (question 1). The callout no longer names the example (`overloading.tex:333-348`). No entry, PLAN line, queue item or skill cites F-273 (`git grep F-273`). A worker who needs the compiled dispatcher reads F-136, so the worker acts the same.
- Owed gave a pointer or a cut. I took the cut: F-273's other sentences are on the instance, not on what runs, so a pointer would carry a second subject.

## C7, F-282

- Old: "only the Return Type Rule's clause is read, and no run shows such a pair."
- New: "the cover reads only the Return Type Rule's clause; this is read in the code (`ExportChecker.returnBelowAtInstance`), and no run shows such a pair."
- Meaning: unchanged. The added words give the evidence's kind (question 4).

## C8, F-365

- Old: "(`retypedApplication`, fork K1 of `coordinator/CLIMB-BATCH-39.md` at its default, review-queue item 648)."
- New: "(`retypedApplication`). It builds P-51 at a call written as another call's argument."
- Meaning: the marker of an open question goes. The review's finding 1 found it no real fork: the team's text, `inference.tex`, P-51 and walk settle it. The new sentence names the decision that the retry builds (the form's "It builds P-N").

## C9, F-370

- Old: "(R-1032, whose repair is unsettled)". New: "(R-1032, its repair the curator's to decide)".
- Meaning: unchanged. The words say whose decision the repair is (R-1032 is `CONTESTED`, review-queue item 552).

## C10, F-376

- Old: "and `CovariantCollection`'s `APPCOV`, R-495's renamed arms and R-496's `grab` run. Limits: a dispatcher without a principal member is unchanged; R-699's arm, whose parameter no argument fixes, dies at the call ('NoClassDefFoundError: P$RTTIc'); R-538's instance stays the value's."
- New: "and `CovariantCollection`'s `APPCOV` and the generic arms of F-136 (renamed arms of dotted methods, a generic declaration beside a plain one) run. Limits: a dispatcher without a principal member casts no arm's result to its range; the arm of R-699, whose parameter no argument fixes, dies at the call; R-538's instance stays the value's. Two more limits are read in the code, and no run of the current code shows them. An arm whose return type names its trait's static parameters, not its own, is cast to that return type and dies, as `MappedGenerator`'s `seq(self): SimpleMappedSeqGenerator[\E,F\]` at a `seq` of an array of strings died on the code before this cast (`compile-ladder/plan-40/probes/rehearsal/REPORT.md`, "Wall 5: R-1278's cast, at a trait's static parameters"). `namesStaticParameter` reads type and size references only, so an arm's own `bool` or `opr` parameter in its return type is not read (`compile-ladder/rung-compiled-pair-dispatch/SKEPTIC.md`, "What I checked")."
- Meaning: two limits added, read in the code (`armResultIsCastToRange` returns false where no principal member exists, and passes `f.getF().staticParameters()` alone to `namesStaticParameter`, `OverloadSet.java:2102-2128` at the worktree). The other changes are wording: R-699's message is the row's, and two closed rows as handles became a pointer to F-136.
- Kept by question 2: a worker on C5's loader `seq(names)` or on a dispatcher with `bool` or `opr` parameters acts on each limit. The two citations are kept by question 4. Wall 5 has no row yet. The coordinator puts the row's number here once it is filed (owed.md C82).

## C11, F-378

- Old: "Still failing: an object's". New: "Limits: an object's".
- Meaning: unchanged.

## C12, F-436

- Cut: "; the bridge to an override that the object inherits through a supertrait other than its first names the override at its own instance in the type".
- Meaning: unchanged. Since R-1281's fix this is no limit, and F-455 holds the fact ("an override reached through a later supertrait is bridged at its own instance"), which the same limits name (question 1). The search (`git grep` of "names the override at its own instance") finds only rung G's report and the review, which record the fix. A worker who writes a bridge reads F-455 from F-436's limits and acts the same.

## C13, F-443

- Old: "at `indices`, 'AbstractMethodError', since the payload object `FlatString`'s class lacks its traits' classes' bridges (R-1357); a list comprehension, 'CastError' at `upward`'s cast, since `CVSingleton` makes its elements at `Any` compiled (R-1352);"
- New: "at `indices` (R-1357); a list comprehension, at its unwrapping (R-1352);"
- Fix round: the other items lose their rows' messages and causes too: "`tests/StrictEquivalenceRuleWalk.fss` (R-1279); and `every` of a rank-2 left range, as `((0,0)#).every(-1,-1)` (R-1280)"; "beside a declaration that a coercion reaches (R-1277; F-366, a numeral at a call)"; "has two names at run time; no program shows it (R-995)". "At its unwrapping" became "after its elements are collected" (R-1352's notes), which the cold reader could not resolve.
- Meaning: unchanged. The messages and causes are the rows'. The sentence on the rehearsal's walls stays, as owed.md asks, since P-33 cites F-443 for it.

## C14, F-449

- Old: "(with it on too, since R-1054's repair: the ladder's `V16bTransposeOp3Api` runs)". New: "(with it on too: the ladder's `V16bTransposeOp3Api` runs at `44676da5ae`)".
- Added to the Detail: "the run with the verifier on, `compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "The ladder"."
- Meaning: unchanged. The repair's history goes to the history. The run is bounded by its commit, rung P's final code, instead of "on rung P's branch", which is a handle of the batch. The Detail is kept by question 4.

## C15, F-450

- Old: "and, at the first matrix that the object builds, the mask, whatever stands behind R-1054's repaired load wall, not measured (F-451, the compiled sized vectors)."
- New, after the fix round: "a run stops before the step: first at R-1172, which refuses the loaders' component for its import of `File`, and behind it at R-1173, at the corpus, whose document count is read from its file. Past them, a copy whose loaders read no file reached the mask, the first matrix that the object builds; whether a run passes the mask, now that a matrix that the library builds loads (F-453, the library's matrices with the verifier on), is not measured."
- Meaning: corrected from the probe's report, section 3. The first round's words said that something stops the run at the mask, which no run since R-1054's fix shows. The walls are now given one behind another, which the cold reader read two ways.

## C16, F-451

- Old: "Limits: a matrix that the library builds loads, and its read `a[i, j]` stops (R-1171) where `get((i, j))` runs; ... the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, since R-643's fix), the probe's vector sized by a generic object's parameters not run again;"
- New: "A matrix that the library builds loads with the verifier on (`one_library_tests/OneLibraryRunMatrixSizes`), and the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, observed at `deddc90f83`). Limits: the read `a[i, j]` of a matrix that the library builds stops (R-1171) where `get((i, j))` runs; ... `scale` is not run at a vector sized by a generic object's parameters;"
- Added to the Detail: "`scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new"."
- Meaning: unchanged. After the fix round, both stay in the limits as the contrast that they need: the matrix's load as a pointer to F-453, which owns it, and `scale` with its own evidence (`L14VecArith` at rung G's final code). "Since R-643's fix" goes to the history. The fix round's limits read: "the read `a[i, j]` of a matrix that the library builds, which loads (F-453), dies at run time (R-1171) where `get((i, j))` runs; an unsized array moved into a sized vector by a copy, `cast` or `typecase` dies at run time (R-1173); the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2809`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters;". "Dies at run time" replaces "stops", which the cold reader read two ways (K's report: R-1173 dies at run time; F-453: R-1171 at a descriptor that no class answers).

## C17, F-452

- Old limits: "the compiled run of the unsized array's write waits for R-1173; walk's half is review-queue item 579's, rung V's of `coordinator/CLIMB-BATCH-39.md`, its expected failure `tests/XXXSubscriptAssignTupleIndexWalk.fss`."
- New limits: "the compiled run of the unsized array's write dies at the array's size read at run time, before the assignment (R-1173); walk stops with an internal error at a subscripted assignment to a declaration that takes one tuple index (its expected failure `tests/XXXSubscriptAssignTupleIndexWalk.fss`)."
- Line numbers cut, file and member names kept: `AssignmentAndSubscriptDesugarer.scala:118-121`, `Shell.java:380`, `:393`, `Operators.scala:502-528`, `Functionals.scala:1902-1921` (question 5; rung K's report section 1 holds them).
- Meaning: unchanged. Both limits are from their ground. Rung K's report section 1 gives the hand run ('NoClassDefFoundError: n#87$RTTIc', "at the array's reflected size, not at the assignment"). Rung K's skeptic, finding 3, gives walk's `InterpreterBug` at `c[i, j] := 7`. Owed.md's text said "walk refuses the form". Walk does not refuse it: it stops with an internal error, so the entry says that.
- Kept by question 2: a worker on the unsized array's write, or on walk's half, acts on each.

## C18, F-453

- Old: "(`OverloadSet.java:1451-1500`, `pushTupleElements`)" and "a generic member's arm casts its closure to the arrow of one parameter and dies at the call, in either form (R-1353)."
- New: "(`OverloadSet.pushTupleElements`)" and "a generic member's arm dies at the call, in either form (R-1353)."
- Meaning: unchanged. The cause is the row's, and the line numbers go to the report.

## C19, F-454 merged into F-277

- F-277's opening, old: "The compiled checker's overloading exclusion test reads the self type of an F-bounded trait and the declared bounds of the static parameters." New: the same, then ", and reads as empty a meet that makes a type parameter equal to a trait type that holds it."
- Added after "a third way to be valid in `OverloadingOracle.excludes`).": F-454's claim, its limit and its example, in three sentences ("Where that bounds reading (`emptyWithBounds`) meets a disjunct ... `forcesCycle` ... A variable at the top of an intersection or union does not count. So a generic operator ... beside `AdditiveGroup`'s `+`.").
- The tests gain `one_library_tests/SizedScalarExtensionChecked`. `compiler_tests/ExclusionSizedVectorScalar` is already in `compiler_tests/Exclusion*`. The Detail gains rung L's report, section 3. `TypeSchemaAnalyzer.scala:529-556` goes to the report.
- Meaning: unchanged. One subject, the bounds reading of the exclusion test, now in one entry. The merged claim is kept by question 2: it is why the library's sized `Matrix` operators are valid beside `AdditiveGroup`'s. No entry pointed to F-454. Only the batch record and the review name it, as history.

## C20, F-455

- Old: "(`laterSupertraitBridges`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1331-1379`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance, since declarations whose bounds differ overload each other (P-45), so"
- New: "(`laterSupertraitBridges`, `compiler/codegen/CodeGen.java`), to the lowest declaration below with the same parameter types and, for a generic one, the same bounds on its static parameters at the type's instance (P-45: declarations whose bounds differ overload each other), so"
- Meaning: unchanged. The line numbers go to the report. The bounds' reason stays as a pointer with its words, since a worker who writes a bridge must match bounds.

## C21, F-349

- Old: "That is the specification's choice, the declaration than which no other is more specific (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution"), wherever the relation has no cycle."
- New: "It compares the declarations' instances at the call, not the parameter types that they declare, which its choice without coercion compares (`moreSpecificDeclaration`). Where no declaration is generic and the relation has no cycle, that is the specification's choice, the declaration than which no other is more specific (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution")."
- Added before "Walk's rule for a numeral at a call runs before it:": "A generic declaration whose instance at the call has the parameter types of a declaration declared strictly inside it ties with that declaration, 'Ambiguous coercion', where the specification (`conversions-coercions.tex:540-543`) and P-46 run the inner one: as the library's sized `MAX` beside a program's own `MAX[\nat r, nat c\](x: RR64, a: Matrix[\RR64,r,c\])` at `0 MAX m`, an open defect (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects", its draft row)."
- Evidence, old: "Source: ... before 'Ambiguous coercion'." New: the same, then ", read in the code", and "The tie is observed in runs at `ed7fe1a9a3` and at code equal to `690f0eaa69` (`compile-ladder/plan-39/probes/c5-max/CoercedTieBox.fss`), with no test." The Detail gains the C5 probe's section 3.
- Meaning: corrected from its ground, the C5 probe's sections 2, 3 and 8 and the review's finding 2. The old sentence claimed the specification's choice wherever the relation has no cycle. That is false where a declaration is generic.
- Kept: the comparison of instances by question 2 (it decides what runs); the contrast with the path without coercion by question 3 (without it, a reader takes F-366's and P-46's declared-type rule for walk's whole choice); the tie by question 2 (the choice a worker gets wrong: a program's own sized operator beside a generic library one); the evidence by question 4. "'Ambiguous coercion'" is the symptom; no row holds it yet. The coordinator puts the row's number in place of the probe's section (owed.md C82).

## C22, P-45

- Old: "... where the third covers the overlap of the other two (R-1270); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788)."
- New: "... where the third covers the overlap of the other two (R-1270); among declarations that apply only with coercion, walk compares their instances at the call (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects"); and walk and the checker disagree on three kinds of pair (R-786, R-787, R-788)."
- Fix round: the item reads "walk compares their instances at the call, not their declared parameter types". The cold reader could not tell which comparison is the departure; the four added words name it against the requirement "Walk chooses among overloads by the parameter types that each declaration declares".
- Not cut only: it adds words. By the curator's rule of 2026-10-31, a sentence that the tree made false changes by the fewest words. "Walk chooses among overloads by the parameter types that each declaration declares" is false on walk's coercion path. The entry's list of where walk departs gains that departure, and the sentence itself stays.
- The decision, before and after: overloaded declarations may differ in their static parameters, by the 2011 paper's three rules, with the positional rule kept. Unchanged.
- Its reach, before and after: the specification, the compiled checker, walk's choice and load, and the library's repairs of the sets that the checker refused. Unchanged.
- Its requirement, before and after: walk and the checker accept the same pairs; walk chooses by declared parameter types; the library repairs, and no line of microGPT's programs changes. Unchanged. The list of departures from it gains one item.
- The pointer names the probe's section until the row is filed (owed.md C82).

## C23, F-264

- Opening, old: "ten `Vector` and `Matrix` operators". New: "eighteen `Vector` and `Matrix` operators".
- List, added: ", and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119)".
- Old: "Under walk each cast holds at the eight number types (`tests/VectorMatrixCastsWalk.fss`)." New: "Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`)."
- Old: "raises `CastError` at the ten operators; ..." New: "raises `CastError` at the first ten operators; ...". Added: "A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356)."
- Meaning: the count and the list follow the library (`Library/FortressLibrary.fss:3313-3343`, read at the worktree). The walk test and the rung's review cover the ten operators only, so their sentences now say "the first ten": a claim must not reach the eight without evidence. The added sentence is kept by question 2.

## C24, F-151

- Old: "The scalar extension, the eight operators between an array and a scalar, has bounds of its own,". New: "The scalar extension has bounds of its own,".
- Meaning: unchanged. F-119 holds the count of sixteen.

## C25, F-317

- Old: "The block is the eight generic declarations ... (F-119). Its comment says that a static checker loses a sized argument's rank and size in the block's result. The revival wrote it in September 2026 (`c2b4e2c95`, `581356f32`)."
- New: "The block is the sixteen generic declarations ... (F-119). Its comment says that the eight on a `Matrix` keep the matrix's rank and size for a static checker, and that a `Vector` and a number still answer the unsized `Array`. The revival wrote it in September 2026 (`c2b4e2c95`, `581356f32`) and rewrote it in December 2026 (`87057ad27f`)."
- Meaning: brought in line with the tree (`Library/FortressLibrary.fsi:2867-2871`; `git blame` shows line 2867 from `c2b4e2c95` and lines 2868-2870 from `87057ad27f`). The claim that the comment is the revival's stays. The comment's content is kept by question 3: the entry's subject is that comment.

## C26, F-433

- Added after "(R-1290)": "; and under walk a dotted call that writes a generic method's static argument does not read the declarations' bounds, so it can run a declaration whose bound the argument breaks (R-1358)".
- Meaning: a departure added with its symptom. The opening claims nothing of bounds, so nothing is corrected. Kept by question 2: no entry cited R-1358.

## The fix round

Each failure of `check.md` in my homes, and what I did. The new lines are in `record.apply` and `clean.txt`.

- C2, F-75 (form): reordered to claims, limits, the worker's choices, "It builds P-45, overloads that differ in their static parameters.", tests, detail. "The rung's choices" became "a worker's choices", the form of "What an entry is". "The checker builds that only in part" became "Limits: the checker sets aside such instances only in part", which the cold reader read two ways. Meaning: unchanged.
- C4, F-136 (form): the sentence on generic dotted methods and the generic declaration beside a plain one moved before "Limits:". Meaning: unchanged.
- C6, F-273 (form, fidelity): "It builds P-48, on a type parameter that a call does not fix." moved after R-538. The evidence's kind is added: "Read in the specification's dispatch paragraph and its callout; R-538's case observed in its expected failure." "Walk always will, since it has no static types (P-48)" became "..., a departure that P-48 states", since the cold reader could not tell whether walk's case is a defect; P-48 states it ("Under walk, which has no static types, dispatch takes the value's type"). Meaning: unchanged.
- C8, F-365 (form): "It builds P-51 at a call written as another call's argument." moved after R-1013. "Where no candidate counts so" became "where that retry keeps no candidate". The refusal of R-1009 gains its row's exception, "unless one without static parameters fits the receiving arrow type", which the cold reader found in conflict with `compiler.md`; the row's claim holds it. Meaning: the R-1009 sentence is corrected to its row.
- C13, F-443 (direction): as above under C13.
- C15, F-450 (fidelity): as above under C15.
- C16, F-451 (subject): as above under C16.
- C19, F-277 (form): reordered to claims (the `self` reading, `comprises`, the functional method's arrow and the bounds conjunct, the empty meet, the sized operator, walk's load, F-318), then "Limits: a variable at the top of an intersection or union does not count for the empty meet.", then the defects (`tint`, R-713), then "It builds P-157, the exclusion test that reads the self type and the bounds.". "A variable of the same class" became "of the same class of the unifier", as the code's comment says (`TypeSchemaAnalyzer.scala:533-534`). Meaning: unchanged.
- C21, F-349 (form): the tie sentence moved after F-366's rule, before "Source:". It now reads "a declaration whose declared parameter types lie strictly inside its own", and "It is an open defect, written as a draft row in ...", since the cold reader read "inside" two ways and could not tell whether a row exists. Meaning: unchanged from the first round.
- C21's coverage finding, F-26: written. See "Not in owed.md".

The cold reader's other points in the entries that I wrote, and what I did:

- F-282: the two return-type conditions of a cover force equal types; the entry now says so ("so that the two return types are equal"), as `ExportChecker.returnBelow` with the Return Type Rule reads. Its other points are left: the cover between two declarations of one set is what the code's comment and `uncoveredIn` say, and "header", `hidden` and `settable` are language terms (see "Terms").
- F-376: "where it cast it to the arm's return type" became "not to the arm's return type, which is ..."; "R-538's instance stays the value's" became "at R-538's call the instance stays the one that the value's run-time type gives". Left: the sentence on `OverloadReturnObjectDomain`'s `keep`; it states its kind ("read and not observed in a run"), and no source says whether the test's run passes through the cast.
- F-119: "with `StandardMin[\T\]` for `MIN`" became "and also by `StandardMin[\T\]` for `MIN`", as the library's bounds read (`FortressLibrary.fsi:2884-2890`). Left: `MINMAX` is the fixture's own operator name.
- P-45: as above under C22. Left: "microGPT's two programs" is C32's, held for the curator; the positional rule as settled is what he decided (F-75 holds its open scope).
- Left, each a term that the skill lacks (see "Terms"): "template dispatcher", "principal member", "finder", "bridge", "ladder", "wall", "rung", "witness", "RTTI", "F-bound", "decision D".
- Left in F-450, F-451 and F-365, older text that this landing did not change: "the corpus keys", "a whole-vector update", "the checker stops (R-1010)" (the row gives the message 'F is not in the kind env').
- Left in F-277, older text: "at the top of the two domains' meet", "a third way to be valid", "the reduction", "the vector pairs' shape". The detail is in the cited report, sections 1, 2 and 4; no source that I read gives a plainer wording that keeps the meaning.

## Not in owed.md

- F-26 (made false, by the checker's coverage finding on C21, the sort's omission). F-26's rule, declared domains where exactly one lies inside the other, does not hold among declarations that apply only with coercion: the C5 probe's `CoercedTieBox.fss` ties there (sections 2 and 3). Added before "It builds P-45": "Limits: this holds where the two apply without coercion; among declarations that apply only with coercion, walk compares their instances (F-349, walk's choice with coercion)." Kept by question 2: a worker who reads F-26 alone would expect the inner declaration to run at a converted call. Meaning: a limit added from its ground.

## For the skill writer

- `.claude/skills/fortress-repo/references/interpreter.md:22`: "To choose among overloads, walk compares their declared domains where one lies strictly inside the other. Otherwise it compares the instances that the call makes." On walk's coercion path it compares instances only, and a generic declaration ties with a narrower one: F-349.
- `.claude/skills/fortress-repo/references/compiler.md:145`: "an object's method overloaded at a pair and at another type fails the JVM's verification (ledger R-1054). Give the two methods two names;" Such a method loads with the verifier on, and the workaround is not needed: F-453.
- `.claude/skills/fortress-repo/references/compiler.md:144`: "These three tuple forms fail:" Two remain (R-1055, R-1056): F-378 and F-453.
- `.claude/skills/fortress-repo/references/compiler.md`, "The checker's gaps", on `tint` (R-786), and `.claude/skills/fortress-repo/references/interpreter.md`, on R-713's pair: "No decision says which is right. Assert neither path's answer in a test." The cold reader found this in conflict with F-277, which says the `tint` pair is valid and walk's refusal of R-713's pair is a defect (P-45; P-48). F-277's text there is older than this landing and unchanged.
- The skill's passages on walk's choice by declared domains: F-26 now limits that choice to declarations that apply without coercion (with `interpreter.md:22`, above).

## Terms

- "payload object": F-443, F-436 and F-455 use it, a number object or `FlatString` whose class is a hand-written payload class.
- "principal member" of a dispatcher: F-376 and F-453 use it.
- "finder" of a generic method: F-436 and F-455 use it.
- "the scalar extension": F-75, F-119, F-151, F-264 and F-317 use it, the library's block of operators between an array and one number.
- "template dispatcher": F-136 and F-376.
- "bridge" (narrowing, override, tuple-joining): F-378, F-436 and F-455.
- "the ladder" and its "walls": F-449, F-450 and F-451.
- "witness" of a size: F-450 and F-451.
- "RTTI": F-443.
- "F-bounded trait": F-277.
- `hidden`, `settable` and an api member's "header": F-282.
- "decision D", the sized vocabulary: F-450.

## Decisions not taken

- C6, F-273: a pointer to F-136 in place of the cut. Not taken: F-273's subject is the instance that the specification gives, and the callout no longer names the example. The alternative keeps the words "(F-136, the compiled dispatcher at a generic declaration beside a plain one)".
- C21, F-349: a new opening that names the comparison of instances. Not taken: the opening stays true, and the body carries the correction, as the clause on findings asks. The alternative: "Walk chooses among declarations applicable with coercion by comparing their instances at the call, read through other applicable declarations where none wins directly."
- C22, P-45: a pointer to F-349 in place of the probe's section. Not taken: owed.md (C82) has the coordinator replace the probe's section by the row's number. The alternative points to the fact that P-45 rests on, which needs no later change.

## Questions for the curator

None.
