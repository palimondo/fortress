<!-- The record-landing workflow's evidence of PLAN.md at 7241b7a7a: its headings, the lines that the batch added (dc5a8bd2c..342b01da6) or that came after the landing, the other lines that name a changed entry or row, and the lines that look stale, written by evidence.py. -->

# PLAN.md

Print a section with `facts-extract.sh 'doc:explorations/coordinator/PLAN.md#HEADING'`, from the worktree.

## Its headings, with their lines

- 7: Where we stand (7 lines)
- 14: The principle for the batches (6 lines)
- 20: The phases (2 lines)
  - 22: Phase 1. Batch 5: what is decided and shares nothing (4 lines)
  - 26: Phase 2. Batch 6: the tower flips, the specification with it (4 lines)
  - 30: Phase 2b. The repair batch from the conformance reviews (4 lines)
  - 34: Phase 3. The checker at a true zero (6 lines)
  - 40: Phase 4. The switch-over (67 lines)
  - 107: Phase 5. microGPT compiles (19 lines)
  - 126: Phase 6. microGPT fast (13 lines)
- 139: Pavol's answers, in the order they are needed (72 lines)
- 211: Work that can start now, with no decision (21 lines)
- 232: Off the path, parked (18 lines)
  - 250: Phase 3's candidates at its end (22 lines)
  - 272: Climb batch 6.5b, listed for his review (6 lines)
  - 278: Climb batch 7b, listed for his review (8 lines)
  - 286: Climb batch 8, listed for his review (8 lines)
  - 294: Climb batch 14, listed for his review (7 lines)
  - 301: Climb batch 15, listed for his review (9 lines)
  - 310: Climb batch 16, listed for his review (6 lines)
  - 316: Climb batch 17, listed for his review (11 lines)
  - 327: Climb batch 18, listed for his review (6 lines)
  - 333: Climb batch 19, listed for his review (10 lines)
  - 343: Climb batch 21b, listed for his review (8 lines)
  - 351: Climb batch 22, listed for his review (9 lines)
  - 360: Climb batch 22c, listed for his review (7 lines)
  - 367: Climb batch 24, listed for his review (7 lines)
  - 374: Climb batch 26, listed for his review (8 lines)
  - 382: Climb batch 27, listed for his review (7 lines)
  - 389: Climb batch 28, listed for his review (6 lines)
  - 395: Climb batch 29, listed for his review (16 lines)
  - 411: Climb batch 29b, listed for his review (6 lines)
  - 417: Climb batch 30, listed for his review (10 lines)
  - 427: Climb batch 32, listed for his review (10 lines)
  - 437: Climb batch 31, listed for his review (10 lines)
  - 447: Climb batch 31b, listed for his review (7 lines)
  - 454: Climb batch 33, listed for his review (8 lines)
  - 462: Climb batch 33b, listed for his review (7 lines)
  - 469: Climb batch 34, listed for his review (6 lines)
  - 475: Climb batch 35, listed for his review (6 lines)
  - 481: Climb batch 35b, listed for his review (5 lines)
  - 486: Climb batch 36, listed for his review (5 lines)
  - 491: Climb batch 38, listed for his review (6 lines)
  - 497: Climb batch 38b, listed for his review (7 lines)
  - 504: Not classified, to check (13 lines)
- 517: The rule for every edit under the sealed tree (kept from 2026-09-17) (17 lines)
- 534: Testing techniques written 2026-09-17 (never put to Pavol for a yes, `postmortem-2026-09-29/archaeology.md` § 6; his position is P-103, "The suite's verdict is the check.") (12 lines)
- 546: Stop conditions for autonomous work (widened 2026-09-17 on Pavol's word; kept) (6 lines)

## The lines that the batch added, dc5a8bd2c..342b01da6

- PLAN.md:1, under "":

<!-- The working plan: the phases, the questions for the curator in the order they are needed, and the parked items, among them the open items of each landed batch's list "listed for his review". Its first section, "Where we stand", is read at every boot. First written 2026-09-17 by the coordinating session, as the actionable form of map/README.md §5; rewritten 2026-09-26 from the plan Pavol approved that day (P-33), built from the inventory coordinator/open-items-2026-09-26.md. Consolidated on 2026-10-15 at his request, on the map process-engineering/plan-map.md: each closed item (answered, built or stale) moved word for word to PLAN-history.md, under the heading it stood under, and each open item whose text stands in another home (a review-queue.md entry, a ledger row, a FACTS or POSITIONS entry) cut to one line with what is asked, its default and a pointer to that home. The commit before the consolidation is aa3747948: a line citation PLAN.md:N made before it reads from that commit (git show aa3747948:explorations/coordinator/PLAN.md). Phases 3 to 6 were consolidated again on 2026-10-30, after phase 3's close, by the same method: phase 3's closed lines moved, and phases 4 to 6 rewritten to the record, each line that changed moved word for word to PLAN-history.md, under "Moved at the consolidation of 2026-10-30, after phase 3's close"; a line citation PLAN.md:N of phases 3 to 6 made before it reads from 96c642df9 (git show 96c642df9:explorations/coordinator/PLAN.md). PLAN was consolidated a third time on 2026-11-03, by the same method, on the inventory process-engineering/plan-consolidation-2026-11-03/inventory.md: each line that changed moved word for word to PLAN-history.md, under "Moved at the consolidation of 2026-11-03"; a line citation PLAN.md:N made before it reads from d6d742ed5 (git show d6d742ed5:explorations/coordinator/PLAN.md). PLAN was consolidated a fourth time on 2026-12-07, at his word of that day, by the same method, and its phases 4 and 5 restated in the order of P-33, microGPT's slice first: each line that left or changed moved word for word to PLAN-history.md, under "Moved at the consolidation of 2026-12-07", line by line in process-engineering/plan-consolidation-2026-12-07/REPORT.md; a line citation PLAN.md:N made before it reads from 974731e12 (git show 974731e12:explorations/coordinator/PLAN.md). From then on the record-landing workflow keeps it so at every landing: the landed batch's lines, and every line that the landing built, answered or made stale, move word for word to PLAN-history.md under the landing's heading, and its check fails a line that plan-moves.py finds finished (tools/record-landing/routing.md, "How each home changes"). No landed batch keeps a line here: its line in the landed form, which the revival page's script reads, is in PLAN-history.md. Sizes are in batches and rungs, never days. -->

- PLAN.md:9, under "Where we stand":

- **Runs.** microGPT runs under walk: its quick walk check gave both programs 7 of 7 at every landing from climb batch 11 to climb batch 38 (each gate's `summary.txt`, its `# microgpt-walk` line); walk is not timed (`coordinator/PLAN-history.md`, "The timed pairs of the walk check dropped, 2026-10-23"). The 52 team demos reach their end on the merged tree of each run since climb batch 31, but `Generator2Demo` stops with `IntegerOverflow` on some of its random data, on the base too (F-283; R-986). On the compiled path, microGPT's 18 components stop at name resolution until the switch-over (F-97). Under `FORTRESS_LIBRARY=one` the compile command reads the one library: the code generator refuses no declaration of its fourteen components, every gate compiles them to jars (F-34), and the gated programs of `one_library_tests/` run against those jars, among them a loop over two `Array1` of 1,000 `RR64`, untimed (`OneLibraryDot`; F-396, F-358). No matrix, none of the library's own array algebra and no microGPT has run so: of the 53 microGPT-shaped programs of the compiled ladder, 8 ran compiled as written, and none of the 32 operations of the model's vocabulary (`compile-ladder/plan-38/probes/ladder.md`, on `f9aca7fa2d`). Phase 4's step 2 takes its walls.

- PLAN.md:10, under "Where we stand":

- **The live thread.** Phase 4, the switch-over: one library, the interpreter's, becomes the library the compiler checks (P-37), and the rest of it takes microGPT's slice first (P-33). At the last landed gate, climb batch 38's (`31a63ffb3`, run 1 of `coordinator/CLIMB-BATCH-38.md`), the distance is 0 and the checker count 0 over the fourteen components, with no crash row (F-53; `compile-ladder/climb-batch-38/gate/`). What the two paths still do differently is in the post-batch reviews, the last in `reviews/batch-38-review.md`, "For the curator", "What the two paths still do differently after this run"; each batch's record and review are `compile-ladder/climb-batch-*/RECORD.md` and `reviews/batch-*-review.md`.

- PLAN.md:11, under "Where we stand":

- **Landed.** Phases 1 to 3 whole, phase 3 closed by climb batch 22c (`b81d86b75`); of phase 4, the natives and twenty-three batches, from climb batch 23 (`df71bc585`, 2026-10-30) to climb batch 38's run 1 (`31a63ffb3`, 2026-12-07). Their lines are in `PLAN-history.md`, each under its landing and under "Moved at the consolidation of 2026-12-07"; their items for him are in `coordinator/review-queue.md` and in their lists under "Off the path, parked".

- PLAN.md:12, under "Where we stand":

- **Next.** Climb batch 38's runs 2 and 3 (phase 4, step 1), then climb batch 39 on the walls under the one library on microGPT's path (step 2), by his word of 18:1x UTC on 2026-12-07. The list for the batch after, where a batch's gather puts the steps that it routes, is phase 4's list "Beside the steps"; climb batch 39's target is step 2. What is in flight, and the steps due before each launch, is `coordinator/BOOT.md`.

- PLAN.md:42, under "The phases > Phase 4. The switch-over":

The phase carries out P-37: one library, the interpreter's, becomes the library that the compiler checks, and the compiler's prelude is deleted. Its first part, the natives, is built, but for the bindings that step 4 names (F-32). The rest takes microGPT's slice first, his decision of 12:34 UTC on 2026-11-17 on review-queue item 512 (P-33), way A2 of `reviews/plan-review-2026-11-10.md`, section 7.2: the compile command selects the one library beside the prelude, one build serving both (F-381); each wall that microGPT meets under the one library is one rung with its own test on `main`, under the gate, beside the code generator's walls; and the move of the compiled tests and the prelude's deletion come last, "beside or after the model". Its gates keep the distance stage, report-only, until the switch-over lands (P-39). The slice's first milestone is a matrix and the library's own `DOT` compiled on the one library, in a landed tree, under the gate (the plan review, section 7.2), and timed against Java (section 7.3); it is not reached (F-358, F-396). The steps are in the order of the work: step 3 is phase 5, microGPT compiles, and step 4 comes beside or after it. The landed batches' lines are in `PLAN-history.md`.

- PLAN.md:44, under "The phases > Phase 4. The switch-over":

**Step 1. In flight: climb batch 38's runs 2 and 3.** They take the list that climb batches 36 to 37b left for the batch after, with the ties that P-181 makes static errors and P-182's export rule (`coordinator/CLIMB-BATCH-38.md`, "The three runs"); run 1 landed at `31a63ffb3`.

- PLAN.md:46, under "The phases > Phase 4. The switch-over":

- **Climb batch 38b**, run 2 of `coordinator/CLIMB-BATCH-38.md`, rungs O, T, V and M on run 1's landed tree, on his go of 17:3x UTC on 2026-12-07 ("Go for all runs of batch 38, while the weekly token quota lasts"): the checker's overriding and export checks, its typing of expressions, walk's overrides and imports, and the code generator's object methods, fields and frames; launched at 17:34 UTC that day (`coordinator/BOOT.md`).

- PLAN.md:47, under "The phases > Phase 4. The switch-over":

- **Climb batch 38c**, run 3 of `coordinator/CLIMB-BATCH-38.md`, rungs D, C and E on run 2's landed tree, on the same go, after run 2's landing steps: a compiled call's dispatch over every visible declaration, with R-1098, `println` of a number, by P-182; the checker's conditional parents; walk's evaluator and `where` clauses, and the specification's export rule.

- PLAN.md:49, under "The phases > Phase 4. The switch-over":

**Step 2. Climb batch 39: the walls under the one library on microGPT's path, to the first milestone.** His word of 18:1x UTC on 2026-12-07: the batch after climb batch 38's three runs "must focus on progressing through the walls on one library on the path to MicroGPT". It starts from the compiled ladder, 53 microGPT-shaped programs from one printed line to one forward step of the model's kernels, each run under walk and then compiled under the one library (`compile-ladder/plan-38/probes/ladder.md`, run on `f9aca7fa2d`, with `ladder.sh` beside it to run it again). Its walls, in the order the ladder met them (`ladder.md`, section 3):

- PLAN.md:51, under "The phases > Phase 4. The switch-over":

- The ladder run again on climb batch 38c's landed tree, before the batch is planned: climb batch 38 closed R-1137 and R-1149 (walls 5 and 11's kind), and run 3 takes R-1098 (wall 1).

- PLAN.md:52, under "The phases > Phase 4. The switch-over":

- R-1054's form in the library's own `Array2` and `Array3`, the model's first wall: every matrix and rank-3 array fails the JVM's verification as its class loads (wall 2), with 22 of the vocabulary's 32 operations and 19 model lines behind it; and R-1171 behind it, a pair subscript and `offset` missing on an object below `Matrix` (wall 3).

- PLAN.md:53, under "The phases > Phase 4. The switch-over":

- R-1169, a nullary big operator as another call's argument, the library's `SUM g` and `BIG MAX g` (wall 4).

- PLAN.md:54, under "The phases > Phase 4. The switch-over":

- R-643, a `Vector`'s `+` and `-` (wall 6).

- PLAN.md:55, under "The phases > Phase 4. The switch-over":

- R-1170, an array's generic `map` or `ivmap` called through `Array[\E,I\]`, where each of the vocabulary's seven elementwise operators dies (wall 8); it is also the cause of R-1140, a failing `assert` with a message.

- PLAN.md:56, under "The phases > Phase 4. The switch-over":

- The model's loaders: R-1172, `File` against `FileSupport` under the checker (wall 10), and a string subscripted by a `#` range at `CompactFullParScalarRange`, R-1149's kind (wall 11), unless the ladder's new run finds it closed.

- PLAN.md:57, under "The phases > Phase 4. The switch-over":

- The other walls of a compiled run under the one library that F-396 names: R-1278, a dispatch method's generic arm cast at the arm's own return type; R-1279; R-1280, a rank-2 range's `every`; R-1161, a shifted matrix's column and row, whose fix chooses `shift`'s declared type; and R-995, a carried type's second name at run time, which no program shows yet.

- PLAN.md:58, under "The phases > Phase 4. The switch-over":

- The milestone's own tests: a matrix program and the library's `DOT` over vectors as gated run tests on the one library (none yet: `one_library_tests/OneLibraryDot` is a program's own loop), timed against the Java baseline (`java-baseline/`, F-355), with the profile of the dot loop that the plan review proposes (sections 7.3 and 7.4).

- PLAN.md:60, under "The phases > Phase 4. The switch-over":

**Step 3. microGPT compiles on the one library: phase 5, below.** The ladder's walls of the model's own text come there: R-1173, a size made at run time by `reflect` (wall 7), the model's own types under the checker (wall 9; F-58) and R-537's kind (wall 12).

- PLAN.md:62, under "The phases > Phase 4. The switch-over":

**Step 4. Last, beside or after the model: the names, the move of the compiled tests and the prelude's deletion.**

- PLAN.md:65, under "The phases > Phase 4. The switch-over":

- N5, the natives' last part, in the names: the first set of run-time classes and the prelude's names, which stand beside the second set while the prelude stays, go; and the world test of fork 5's stand-in reading is dropped once both paths read the one library (F-396; P-164, P-169, P-178). R-368, the wrapper generator's refusal of a helper class with a public method whose type has no Fortress counterpart, goes with the names work, which gives the helpers' types their Fortress names; climb batch 37's rung G fixed its private half (F-106), and whether an unmapped public method is skipped or refused is not settled (`coordinator/CLIMB-BATCH-38.md`, "What the batch leaves out").

- PLAN.md:66, under "The phases > Phase 4. The switch-over":

- `Reflect`'s 28 bindings stay on walk's glue, for walk only, off microGPT's path (P-58's exception; F-32); `QuickCheck` goes to the compiled path after the switch-over, with its static choice of generators (P-177).

- PLAN.md:67, under "The phases > Phase 4. The switch-over":

- The coordinator's default, not a decision of his: with the switch-over, a new test carries the nine generic properties of `ProjectFortress/tests/ReflectiveQuickCheckTest.fss` at written types on both paths, and the reflective component and its test stay under walk as they are (P-177 has his decision, that what the reflective test covers stays covered on the compiled path; the new test is the coordinator's answer of 14:0x UTC on 2026-11-10 to his question what that means, against which he raised nothing).

- PLAN.md:68, under "The phases > Phase 4. The switch-over":

- The curator's first stress test, `value object CC64(re: RR64, im: RR64)`, compares field by field under walk since climb batch 27's rung E (F-326); compiled against the prelude its `=` waits for the switch-over, since the prelude declares no `=` over `Any` (`coordinator/CLIMB-BATCH-27.md`, fork E9). The second stress test is phase 5's, with the array design.

- PLAN.md:69, under "The phases > Phase 4. The switch-over":

- The walls that only the switch shows and that stand (`compile-ladder/plan-31/probes/switch-rehearsal.md`, section 6): the trait table's search by the prelude's api names, which goes with the prelude (`TraitTable.scala:76-100`; F-391); seven more source files that name the prelude; and R-1063, a grammar api's `Id` binder that crashes the checker under the selection, beside R-288.

- PLAN.md:70, under "The phases > Phase 4. The switch-over":

- The compiled `ZZ32`, `NN32` and `NN64` `^`, R-523, R-524 and R-525, each with its `XXX` test, from climb batch 6.5b's rung E: they come under P-153's integer power once the compiled path reads the one library.

- PLAN.md:79, under "The phases > Phase 4. The switch-over":

**After the switch-over.**

- PLAN.md:82, under "The phases > Phase 4. The switch-over":

- Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coercions that it inserts, in place of its choice by the run-time value, P-59), or the one after (`reviews/numeral-switch-judgement.md` section 4.4). Its numeral half is gone: before walk runs the checker it converts a numeral from its exact value place by place (P-76, P-173), as climb batch 29's rung N built it (`3de571bac7`), which closed R-443; rung C's `53a6074ed7` closed R-486. What it holds: Q1's default in rung K's `narrowest` and `bestMatchWithCoercion`, R-387's return conversion of a value that is not a numeral, the four natives reading `getInt()`, the coercion pass's symbolic-type bug; walk's `ZZ64` for a size of 2^31 or more read as a value is R-962 (review-queue item 461); the devices for R-395, R-511, R-1211 and R-1249 and `asif`, unless a walk rung takes them sooner; the three team tests restated (about 5 lines in 3 files) and the library catch-alls' tests, each shown to him. R-437's walk half, 395, 511 and 1083 are on its line, R-1083 being walk's arrow coercion of a function argument, which it does not convert, 'Unification error' (F-128; its compiled half, R-1084, goes with item 5 of climb batch 33's list for the batch after); his answers it needs are review-queue items 34, 232, 461, 527 and 631 (the queue's "Q-walk"); items 27, 90, 95 and 209 are answered by P-173. About 1.5M to 2.5M tokens, sized with the numeral half. That step is R7's second step and is not yet designed; if it is cut or comes late, Q-walk needs option 1's full set then.

- PLAN.md:85, under "The phases > Phase 4. The switch-over":

**Beside the steps, not climb batch 39's target: the fixes that P-180 and P-181 ask, kept listed from the lists for the batch after that climb batches 33 to 38 left.** Each row is its own home; the rows that runs 2 and 3 take are in `coordinator/CLIMB-BATCH-38.md`, and the record's reasons for those it leaves out are in its "What the batch leaves out". Until his word of 18:1x UTC on 2026-12-07 these were the target of the batch after the three runs (`reviews/batch-38-review.md`, Part 4, step 2); the batch that takes them is not decided.

- PLAN.md:87, under "The phases > Phase 4. The switch-over":

- The checker: R-579, a numeral's floor and ceiling brackets, `truncate` and `even` through the self-typed `Integral`, and its cure by fork K1 of `coordinator/CLIMB-BATCH-38.md` and P-46; R-1131 and R-1132, a numeral at another component's coercion, a design the record does not settle; R-1277, a numeral at `AnyIntegral`; R-918's checker half, the Meet and Return Type Rules for a unit's own declarations against the implicitly imported library's; R-1282, a `where` clause that binds a `bool` static parameter; R-1286 and the row of finding 1 of `reviews/batch-38-review.md`, after his word on judge-review.1 (review-queue item 632); R-1093, R-1071, R-1072 and R-1073; R-834 with R-1098; and R-1095, R-1229 and R-1096, which wait for a stage that checks the library's other components. Climb batch 38b's gather adds, each by what settles it (`compile-ladder/climb-batch-38b/RECORD.md`, "Items for the curator, and where each is in `PLAN.md`"): R-1294, a `typecase`'s variable narrowed at a clause whose meet with it is an intersection, by `checkClause`'s condition of `cee49adc0` restored once R-1072, R-1067's binder store and R-559 are repaired (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:346-349`; `ProjectFortress/compiler_tests/XXXTypecaseNarrowsToIntersection.test`), a checker row (T.worker.4 and T.skeptic.5, by fork X3 of `coordinator/CLIMB-BATCH-38.md` and ruling 1 of `compile-ladder/rung-checker-expressions/JUDGE.md`); R-1297, the contract's check split in `impls/Decls.scala`, the requires clause, each provided subclause and the invariant checked without the function's own `outcome` and each ensures expression with it, so that the `SContract` case's concealment (`impls/Misc.scala:184-201`) goes and an enclosing `outcome` stays in scope (`ProjectFortress/compiler_tests/XXXOutcomeInNestedRequires.test`), a checker row (T.skeptic.1, by P-180 and `Specification/basic/functions.tex:519-521`).

- PLAN.md:88, under "The phases > Phase 4. The switch-over":

- Walk: R-1268, R-1269, R-1270, R-1271 and R-1272 with R-762, walk's generic methods, as one walk rung (R-1271 with review-queue item 60); and R-1164, two `_` names in one `typecase` pattern, where the specification says nothing. Climb batch 38b's gather adds, each by what settles it (`compile-ladder/climb-batch-38b/RECORD.md`, "Items for the curator, and where each is in `PLAN.md`"): R-1290, a call of a functional method that writes static arguments, as `m[\ZZ32\](Ob, n)`, run at the instances of the generic declarations that take them, the plain functional method left out, as walk's dotted and top-level calls run since rung V (`ProjectFortress/tests/FunctionalMethodStaticArgsWalk.fss`, its pinned 'plain' turned to the generic answer), a walk row (V.worker.1 and V.skeptic.1, by P-26 read over the team's checker, `Functionals.scala:1894-1895`, as `coordinator/process-engineering/owed-checks-35b-2026-12-05.md`, section 2, reads it). R-1214, walk's `override` that overrides an inherited declaration only by a conditional extension's bound, refused as overriding nothing where an unconditional entry also brings that declaration, as the checker refuses the first skeptic's `SkCondOverDiamond` of rung O (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1762-1772`, the checker's reading per entry), a walk row (O.worker.3 and O.skeptic.3, by P-151: a type is the conditional entry's type only where its condition holds, and it inherits through the unconditional entry everywhere). R-1304, walk's check at load that a setter's parameter type is its getter's return type, as the compiled checker refuses `getter g(): ZZ32` beside `setter g(v: String)`, a walk row, `NEGATIVE-VERIFIED` since the gather read P-26 against its question (O.worker.4 and O.skeptic.4, by P-26: the team's checker states the rule, `OverloadingChecker.scala` at `a874948ac`, `:291-304`, pinned by the team's `ProjectFortress/compiler_tests/XXX6h.test`, as the note of `Specification/basic/traits.tex:442` gives it). Climb batch 38b's merged-diff review adds, each a test owed, not a question, by the walk rung of the batch that takes this line, before its repair of the row: review-routed.1, R-1304's gated `XXX` test (home 2, since the gather made the row `NEGATIVE-VERIFIED`), the row's `object Ob` with `getter g(): ZZ32` and `setter g(v: String)` as `ProjectFortress/tests/XXXSetterParameterGetterTypeWalk.fss` with a `.test` keyed on walk's refusal at load, green while walk runs it; review-routed.2, R-1305's gated `XXX` test (home 2, the Return Type Rule that the checker reads, F-394), the row's `object Ob extends T` that redeclares a dotted method and a getter at a wider return type as `ProjectFortress/tests/XXXRedeclaredWiderReturnTypeWalk.fss` with a `.test` keyed on walk's refusal at load.

- PLAN.md:89, under "The phases > Phase 4. The switch-over":

- The code generator: R-1055, R-1056 and R-1080, beside R-1054; R-1067 and R-1070, a `typecase`'s verification at a clause's name and at a `self` arm; R-1084, an arrow coercion of a function argument, and R-1088 beside R-818's forms; varargs' run test, `one_library_tests/XXXOneLibraryRunVarargs`, with R-1098 behind it, R-1086 and R-1228, an overloaded varargs method or a generic varargs function, and R-1085, a spread argument dropped on both paths; R-996, the order of a class's methods by identity hashes; R-1106, R-1230 and R-1281, `override` with static parameters and a bridge through a supertrait other than the first; R-594, a generic functional method whose `self` is not first; R-1255's half, a coercion with the modifier `widens`; R-448, an overloaded function as a value; and R-890, R-891 and R-892, from climb batch 25's rung C.

- PLAN.md:90, under "The phases > Phase 4. The switch-over":

- The library: R-1273 with R-1159's open-range half and R-1283, a list's subscripts, as one library rung, with R-1283's `XXX` test owed (review-routed.2 of `reviews/batch-38-review.md`), and R-1233, `Random`'s api, with it; R-1152, `QQ`'s conversion into `RR64` (`CONTESTED`). Climb batch 38b's gather adds (same record): R-1287 and R-1288, `Library/QuickCheck.fss:9-10`'s on-demand imports of `List` and `Set` given `except { singleton }`, and each unit that imports `Set` and `Map` on demand, the team's `ProjectFortress/tests/parametricListCompr.fss` and `explicitStaticArgsToAggregates.fss`, given `except` on the `opr {}` that it does not call, as R-101's `BIG CUP`; then R-1147's check of an import that declares a name once (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildTopLevelEnvironments.java:179`, `dae037f67`'s form), which closes R-1147 and R-1267, in a walk rung after that repair or with it (V.worker.2 and V.skeptic.2, by P-181 and `Specification/basic/components/source-code.tex:257-259`: the set that a unit declares and imports satisfies the overloading rules, so a unit that imports both excepts one).

- PLAN.md:91, under "The phases > Phase 4. The switch-over":

- Test edits that the static rules ask: R-1274, R-1275 and R-1276. Climb batch 38b's gather adds (same record): R-1293, the seventeen programs of `ProjectFortress/tests/` that read `asString` on a `typecase`'s variable of type `Any` in its `else` clause, respelled `else => "" || v` (T.worker.3 and T.skeptic.4, by P-12 with `ProjectFortress/LibraryBuiltin/AnyType.fsi:14` and `Specification/basic-lib/objects.tex`, "Objects", whose `Any` declares no `asString`, as R-1274, R-1275 and R-1276 are).

- PLAN.md:92, under "The phases > Phase 4. The switch-over":

- Owed by climb batch 37b's review: one compiled run of the three promoted tests that step 7's filter skipped, `AsIfTupleWalk`, `PostfixAfterExponentiation` and `TypecaseTypeOnlyElementWalk`, each that passes put back on the list (Part 1, finding 5); and a case of a postfix operator after an unparenthesised postfix application in `ProjectFortress/tests/PostfixAfterExponentiation.fss`, if the form can be written (Part 1, finding 2).

- PLAN.md:93, under "The phases > Phase 4. The switch-over":

- R-931, a `Char` past U+FFFF that a reader splits, and R-849 (`CONTESTED`), a helper string in a declaration with a varargs parameter: the natives' families that wait on their own obstacle.

- PLAN.md:94, under "The phases > Phase 4. The switch-over":

- The javadoc of `OWN_OPERATIONS` (`ProjectFortress/src/com/sun/fortress/interpreter/glue/NativeApp.java:42-46`) says that the library binds these names over `Any`. That holds for four of the eight names (`compile-ladder/climb-batch-28/RECORD.md`, "Left for the coordinator and the skill writer"). The next rung that edits the table rewords it.

- PLAN.md:105, under "The phases > Phase 4. The switch-over":

- His answers needed before the switch-over: review-queue items 2, 21, 30, 35, 36, 39, 212, 229, 230, 281, 319, 339, 450, 455, 460, 477 and 633 (the queue's "Before the switch-over"), each with its default there or none; and for Q-walk, items 34, 232, 461, 527 and 631 (the queue's "Q-walk"). The phase 3 exit judgement recommends a default for those of them that it read (`reviews/phase3-exit/judgement.md`, section 5.2).

- PLAN.md:109, under "The phases > Phase 5. microGPT compiles":

By P-33's order, this phase's work comes after phase 4's first milestone (its step 2), and phase 4's last step, the names, comes beside or after it. The ladder's walls of the model's own text are this phase's: R-1173, a size made at run time by `reflect`, which a program passes by writing its sizes in its types, decision D's direction (wall 7); the model's own types under the checker (wall 9; F-58); and R-537's kind, the model's two generic `^T` imported from an api (wall 12) (`compile-ladder/plan-38/probes/ladder.md`, section 3). P-85 and P-87 bring the array design and decision D back "after the switch-over", which P-33 now puts last; each stands as written until he decides how the two orders meet (`process-engineering/plan-consolidation-2026-12-07/REPORT.md`, "Decisions not taken"). The phase's order within is P-33's: microGPT's static types, the array design and the code generator's open gaps.

- PLAN.md:114, under "The phases > Phase 5. microGPT compiles":

  - The components that microGPT imports outside the distance, `File` (1 on `832f7d0d91`), `FileSupport` 24 and `FortressAst` 1 (F-290, on climb batch 22's code): each cleared before the first program that needs it (P-33). The ladder meets `File` against `FileSupport` under the checker, R-1172 (phase 4, step 2). `System` reads no error (F-290), and the switch-over needs it (P-33).

- PLAN.md:119, under "The phases > Phase 5. microGPT compiles":

  - The curator's second stress test of a program's own number types, when the array design returns: `CC64` and a quaternion type `HH64(a, b, c, d: RR64)` in the library's `Vector` and `Matrix`, each `extends { Number, MultiplicativeRing[\CC64\] }` (`[\HH64\]` for the quaternion) with its own `asFloat`, `=`, `zero` and `one`. Each declares its own `=` since `Number`'s `=` compares by `asFloat` at a type outside the library's number types (`coordinator/CLIMB-BATCH-27.md`, rung N, fork N2). It needs rung N of climb batch 27, P-160's second step, which opens `Number` (P-160; F-151, the element bound), and a factory that reads the element bound in place of its fixed list of the eight number types, since today `array1` and `array2` give a plain array at any other element type (F-229; R-729). The quaternion product does not commute, and the library's `MultiplicativeRing` states no commutativity (`Library/FortressLibrary.fsi:279-286`); its `ProdReduction` is a `CommutativeMonoidReduction` (`:1995`). One test program, in the rung that builds the factory (the curator's ask of 2026-11-06). The first stress test is `CC64` as a value object under `SEQV` (phase 4, step 4).

- PLAN.md:122, under "The phases > Phase 5. microGPT compiles":

- The code generator's gaps on generic and functional methods, intersections and varargs, each row its own home: R-559 (no run-time class for an intersection type; review-queue item 158 (closed at the cleanup of 2026-11-05: settled)), 564, 565, 594, 643 and 724 (walk's side, R-723). Climb batch 35b's rung M closed R-815 (`08860c527f`; F-406), and its checker sibling, R-770, stays open, now the export check's, and climb batch 38b's rung O takes it (phase 4, step 1). R-571 is fixed (F-372), and climb batch 35's rung S closed R-573 (`1db0e878c8`; F-399). Climb batch 33b closed R-566 by its rung N and R-624, varargs, under the selection by its rung G; against the prelude varargs stays refused (F-390).

- PLAN.md:124, under "The phases > Phase 5. microGPT compiles":

- His answers needed before microGPT compiles: review-queue items 3, 6, 31, 37, 60, 223, 248, 284, 320, 323, 325, 545 and 626 (the queue's "Before microGPT compiles"), each with its default there.

- PLAN.md:136, under "The phases > Phase 6. microGPT fast":

- Parallel reductions on the compiled path (P-175; `coordinator/HELD.md`, "Held in chat (2026-11-08)", 23:3x; `reviews/parallelism-foundations-2026-11-08.md`, sections 1.8, 7.1 and 8, and its question D3), ahead of this phase's order, since compiled programs reach the one library's reductions from the switch-over on. Climb batch 30's rung P built three parts before the switch-over (`76b21f4981`; F-350; R-947 and R-951, closed): every forked arm of a group joins before the group completes abruptly; the code generator forks a call's arguments where `ParallelismAnalyzer` judges them worth a task; and the one library's `ZZ32` parallel range stops its split at a grain size, 16 (`Library/RangeInternals.fss:1312-1350`). Three parts stay for the first batch after the switch-over: the grain's value, his "right forking constants", measured on compiled reductions at one and four threads (P-29; review-queue item 500); the end of R-982, since a reduction of the compiler's prelude runs its bodies one at a time until then; and the analyzer's judgement of which calls are worth a task, with its two defects (R-987; review-queue item 501).

- PLAN.md:215, under "Work that can start now, with no decision":

- Climb batch 12's review, finding 8 and measure 5: `STAGE_BLIND` (`coordinator/climb-batch-workflow.js:557-558`) does not hold `ProjectFortress/src/com/sun/fortress/interpreter/env/` and `interpreter/Driver.java`, which it gains if a reading of their uses outside walk shows that the stages cannot reach them (`compiler/environments/TopLevelEnvBenchmark.java` imports two classes of `interpreter/env/`); a walk rung there runs both stages for nothing, about 20 minutes of one core.

- PLAN.md:225, under "Work that can start now, with no decision":

- Climb batch 21's review, finding 10, and climb batch 21b's review, finding 8, their second half, for `coordinator/tools/batch-measures.py`: read the library order as agents run it, `for f in ... ../Library/CompilerLibrary.fss ...; do ../bin/fortress compile $f`, since `LIBRARY_SEG` (`:52`) wants `fortress compile ...CompilerLibrary`, and the column reads 0 for every agent in batches 20, 21 and 21b. Their first half, `nice -n N` before `ant`, is built (`BUILD_SEG`, `:51`).

- PLAN.md:230, under "Work that can start now, with no decision":

- Climb batch 34b's review, process finding 4: `compile-ladder/plan-31/probes/planner/codegen-measure.sh` patches a scratch worktree first, a patch that R-874 needed until climb batch 34b closed it; the script is to be retired or taught to run without its patch. F-34's count is a gated test since (`one_library_tests/OneLibraryComponents.test`).

- PLAN.md:238, under "Off the path, parked":

- The lineage cleanup: the files that still describe the tree as the port's migration wait for it (P-19); F-165 says what of the port can go with no change of behaviour.

- PLAN.md:243, under "Off the path, parked":

- R-1013, opened by climb batch 32 on the compiled path: a functional method of a generic trait passed as a value dies with `NoSuchMethodError`; no batch holds it (`reviews/batch-32-review.md`, Part 4).

- PLAN.md:255, under "Off the path, parked > Phase 3's candidates at its end":

- Walk's half of conditional extension (R-774; P-154): it waited until walk runs the checker (P-12) or R-364 is fixed, and climb batch 29's rung G fixed R-364 (F-344), so it can come as a walk rung of its own (`coordinator/CLIMB-BATCH-29.md`, section 5, "Left out, each with its home"); `XXXConditionalExtensionTypeTestWalk` stays an expected failure. Review-queue item 224 waits on this rung.

- PLAN.md:307, under "Off the path, parked > Climb batch 15, listed for his review":

- L.worker.1 of climb batch 15's rung L: the specification's "Array Expressions" makes a one-dimensional array whose elements are a subtype of `Number` a vector, and the same of a matrix (`Specification/basic/expressions/aggregate.tex:152-155`, `:165-166`), which the library's bound on `Vector` and `Matrix` does not allow at `Number` (F-151). Default: the text as it stands, the departure for a later text rung. R-729 (`CONTESTED`).

- PLAN.md:399, under "Off the path, parked > Climb batch 29, listed for his review":

- F.worker.1 and F.skeptic.1 of climb batch 29's rung F (R-957): the class that holds the field of a numeral's place at a program's type (P-176), read as the component's class; a place whose type names a type parameter is evaluated at each use, where P-176 has one value for each instance (R-957; fork A5 not built); needed before the names batch, and climb batch 30b's rung C builds R-957's compiled half first. Default: the component's class, as landed. Review-queue item 450.

- PLAN.md:401, under "Off the path, parked > Climb batch 29, listed for his review":

- N.skeptic.2 of climb batch 29's rung N and gather.2 of its gather (R-967, closed): a numeral that rounds to an infinity: outside the type's range, or `Infinity` (R-967, closed). Default: refused at a typed place on both paths, as climb batch 30 landed it. A numeral with a radix point that rounds to an infinity where nothing fixes a type: refused, or `Infinity` (R-980). No default on record; as landed, `Infinity` on both paths. Review-queue items 459 and 502.

- PLAN.md:409, under "Off the path, parked > Climb batch 29, listed for his review":

- gather.5 of climb batch 29's gather (R-960): `Literal[\v\]` not built, as rung T's text now has it, the radix being the static argument `r` (R-960). Default: T's text, as landed. Review-queue item 473.

- PLAN.md:441, under "Off the path, parked > Climb batch 31, listed for his review":

- M.worker.1 and the first part of M.skeptic.2 of climb batch 31's rung M, with fork M1 (R-1037): an object that reaches one trait's method along two paths, one through a trait that declares it again at the same parameter types (R-1037; fork M1): valid, running the lower declaration, or the object must declare the method. Default: as landed, the lower declaration runs. Review-queue item 559.

- PLAN.md:458, under "Off the path, parked > Climb batch 33, listed for his review":

- D.worker.1 and D.skeptic.1 of climb batch 33's rung D, with fork D1 (R-1064, CONTESTED), with finding 1 of the review: finding 1 of the review, fork D1 (R-1064; PLAN's item 102): the team's bare binder `x =>` refused and its tuple of names `(x, y) =>` kept (1a), an undefined name refused in a tuple too (1b), or the bare binder restored (1c). Default: 1a, as landed; the review recommends 1b. Review-queue item 592.

- PLAN.md:466, under "Off the path, parked > Climb batch 33b, listed for his review":

- N.worker.1 and N.skeptic.2 of climb batch 33b's rung N (R-1081, CONTESTED): a `typecase` clause whose type the selector's static type excludes, refused as unreachable (R-1081, CONTESTED): kept, or no static error, a warning at most. Default: the refusal kept, as landed. Review-queue item 598, with items 592 and 593.

- PLAN.md:467, under "Off the path, parked > Climb batch 33b, listed for his review":

- N.skeptic.1, N.judge.1 and N.judge.2 of climb batch 33b's rung N (R-1082): a built-in number type's name as a value, `x: Object = ZZ32` (R-1082): a static error on both paths, the type's zero on both paths, or the code generator's wall until one is chosen. Default: the wall, as landed. Review-queue item 599.

- PLAN.md:473, under "Off the path, parked > Climb batch 34, listed for his review":

- Finding A1 of climb batch 34's review, for him: finding A1 of the review, the form of his rule "state the expected failure, then run it": as built (1), the section's line as the statement for its own test (2), or the line in the shell call that first runs each test (3). Default: (3), as landed, taken by the coordinator and held in its first three batches; the review recommends (3) for a test that its section does not name and (2) for the section's own test. Review-queue item 608.

- PLAN.md:494, under "Off the path, parked > Climb batch 38, listed for his review":

- W.skeptic.5 of climb batch 38's rung W, asked: answer 9's positional rule, which the paper's [Return-Test] does not have and phase 5's dispatcher can lift. Default: as built. Its case since climb batch 38: `Om`'s `m[\T extends Number, V\](x: T)` beside `Tm`'s `m[\T extends Number\](x: T)`, which both paths accept (W.skeptic.5). Review-queue item 60.

- PLAN.md:495, under "Off the path, parked > Climb batch 38, listed for his review":

- judge-review.1 of climb batch 38's merged-diff review's judge, told and asked: where the overloading check refuses a set, the repair of R-1285 holds a call's ambiguity error among a unit's own declarations and reports the check's refusal (way a); or both errors are reported (way c). Default: (a), as landed, with the shape of the review's finding 1 recorded as a row with its test. Review-queue item 632.

- PLAN.md:497, under "Off the path, parked > Climb batch 38b, listed for his review":

### Climb batch 38b, listed for his review

- PLAN.md:499, under "Off the path, parked > Climb batch 38b, listed for his review":

The items for him that climb batch 38b, run 2 of `coordinator/CLIMB-BATCH-38.md` (rungs O, T, V and M, all four landed), left (`compile-ladder/climb-batch-38b/RECORD.md`, "Items for the curator, and where each is in `PLAN.md`"). None holds a launch.

- PLAN.md:500, under "Off the path, parked > Climb batch 38b, listed for his review":

- T.worker.1 and T.skeptic.2 of climb batch 38b's rung T, asked: does a typed binding's declared array type fix its literal's numerals' type, as walk reads it, so that `g: RR64[3] = [0 1 3]`, `q: QQ[2] = [0.5 1.5]` and `u: NN32[3] = [1 2 3]` bind, or do the numerals take their default and the literal is refused, as the checker reads P-173, which names no aggregate's element as a place that fixes a type, and `Specification/basic/expressions/aggregate.tex:132`? Default: as landed, the checker types a numerals' literal at its numerals' narrowest default and refuses these, walk binds them (R-1151, `CONTESTED`). Evidence: `ProjectFortress/one_library_tests/XXXNumeralArrayLiteralWiderElement.test`; `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:126-152`; `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:1002-1023`.

- PLAN.md:501, under "Off the path, parked > Climb batch 38b, listed for his review":

- T.worker.6 and T.skeptic.6 of climb batch 38b's rung T, asked: does an untyped binding of an `if` or a `try` whose branches end in `4` and `5.5` take the numerals' narrowest default, as the compiled checker joins them (`4.0`), or the taken numeral's own default, as walk binds it (`4`)? P-173 gives a numeral that nothing fixes its own default, and a type parameter that numerals fix their narrowest default, which the checker reads at an `if`'s branches (F-342); `Specification/basic/expressions/if.tex`, "If Expressions", types an `if` as its branches' union. No default on record; the test pins the compiled join (R-1296, `CONTESTED`). Evidence: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1561`, `:1594`; `ProjectFortress/compiler_tests/LiteralDefaultResultCompiled.test`.

- PLAN.md:502, under "Off the path, parked > Climb batch 38b, listed for his review":

- O.worker.1 and O.skeptic.1 of climb batch 38b's rung O, asked: does a component trait's method declaration without a body satisfy an api's declaration that is not `abstract` where each type that its `comprises` clause lists defines it, as the export section's note 2 says (`Specification/basic/components/source-code.tex:443`, a `\note` that a release build hides), or must the component give a definition, as `Specification/basic/components/apis.tex:251-255`'s "matching definition" asks? And without a `comprises` clause? The export check compares the desugared `abstract` modifier (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/AbstractDesugarer.java:42-45`; `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:969`). Default: as landed, the export check refuses it, and the rung's skeptic filed R-770 `CONTESTED` meanwhile; the workaround is `abstract` on the api's declaration. Evidence: `ProjectFortress/compiler_tests/XXXApiFunctionalMethodOfComprisedObject.test`; `explorations/compile-ladder/rung-checker-overriding-export/REPORT.md`, "R-770: not small".


## The lines added after the landing, 342b01da6..7241b7a7a

None.

## The other lines that name a changed entry or row

- PLAN.md:36, under "The phases > Phase 3. The checker at a true zero", 1024 characters, names F-53: F-53, F-288, F-111), and the count from 62 to 0;
- PLAN.md:262, under "Off the path, parked > Phase 3's candidates at its end", 677 characters, names R-723, R-760, R-770: - The other candidates of item 18, each with what it waits on, are in `coordinator/CLIMB-BATCH-20.md`, section 4: open among them, R-444, R-665, R-691, R-697, R-700, R-714, R-716, R-717, R-719, R-723, R-725, R-728, R-746, R-755, R-756, R-757, R-760, R-762, R-763, R-764, R-770, R-776, R-777, R-778, R-779, R-781, R-785 and R-787, R-788, R-789;

## The finished lines, and the lines that look stale, at 7241b7a7a

From `plan-moves.py --stale-at 7241b7a7a --since dc5a8bd2c`. Each line: its place, its kind, and its first words. A `DONE` line is finished and goes to PLAN-history, since `plan-moves.py` fails each one left in PLAN: "landed", a batch's line in the landed form; "settled", its own review-queue item is in (a), whether or not a cleanup marked it; "empty", a heading of the parked lists with no list line under it. A `LOOK` line may be finished: "list", a list of items that names a settled one, or that differs from the queue's list that it names; "finding", a commit that changes the tree names the review finding that the line holds, so a half of it may be built; "rows", every row that it names is closed, one by this batch. Each is a change for `owed.md`: a `DONE` line moved, with its kind; a `LOOK` line stale, built or answered, or weight none with the reason that it stays.

None.
