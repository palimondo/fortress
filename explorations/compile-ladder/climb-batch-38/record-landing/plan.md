<!-- The record-landing workflow's evidence of PLAN.md at 85592da64: its headings, the lines that the batch added (da7e3d7eb..31a63ffb3) or that came after the landing, the other lines that name a changed entry or row, and the lines that look stale, written by evidence.py. -->

# PLAN.md

Print a section with `facts-extract.sh 'doc:explorations/coordinator/PLAN.md#HEADING'`, from the worktree.

## Its headings, with their lines

- 7: Where we stand (8 lines)
- 15: The principle for the batches (6 lines)
- 21: The phases (2 lines)
  - 23: Phase 1. Batch 5: what is decided and shares nothing (4 lines)
  - 27: Phase 2. Batch 6: the tower flips, the specification with it (4 lines)
  - 31: Phase 2b. The repair batch from the conformance reviews (4 lines)
  - 35: Phase 3. The checker at a true zero (6 lines)
  - 41: Phase 4. The switch-over (69 lines)
  - 110: Phase 5. microGPT compiles (20 lines)
  - 130: Phase 6. microGPT fast (13 lines)
- 143: Pavol's answers, in the order they are needed (82 lines)
- 225: Work that can start now, with no decision (23 lines)
- 248: Off the path, parked (45 lines)
  - 293: Phase 3's candidates at its end (22 lines)
  - 315: Climb batch N's first run, listed for his review (9 lines)
  - 324: Climb batch 6.5b, listed for his review (10 lines)
  - 334: Climb batch 7b, listed for his review (20 lines)
  - 354: Climb batch 8, listed for his review (17 lines)
  - 371: Climb batch 9, listed for his review (22 lines)
  - 393: Climb batch 10, listed for his review (16 lines)
  - 409: Climb batch 11, listed for his review (12 lines)
  - 421: Climb batch 12, listed for his review (13 lines)
  - 434: Climb batch 13, listed for his review (19 lines)
  - 453: Climb batch 14, listed for his review (16 lines)
  - 469: Climb batch 15, listed for his review (20 lines)
  - 489: Climb batch 15b, listed for his review (4 lines)
  - 493: Climb batch 16, listed for his review (10 lines)
  - 503: Climb batch 17, listed for his review (14 lines)
  - 517: Climb batch 18, listed for his review (14 lines)
  - 531: Climb batch 19, listed for his review (18 lines)
  - 549: Climb batch 20, listed for his review (16 lines)
  - 565: Climb batch 21, listed for his review (18 lines)
  - 583: Climb batch 21b, listed for his review (12 lines)
  - 595: Climb batch 22, listed for his review (12 lines)
  - 607: Climb batch 22c, listed for his review (19 lines)
  - 626: Climb batch 23, listed for his review (12 lines)
  - 638: Climb batch 24, listed for his review (15 lines)
  - 653: Climb batch 25, listed for his review (15 lines)
  - 668: Climb batch 26, listed for his review (9 lines)
  - 677: Climb batch 27, listed for his review (7 lines)
  - 684: Climb batch 28, listed for his review (6 lines)
  - 690: Climb batch 29, listed for his review (16 lines)
  - 706: Climb batch 29b, listed for his review (7 lines)
  - 713: Climb batch 30, listed for his review (10 lines)
  - 723: Climb batch 32, listed for his review (10 lines)
  - 733: Climb batch 31, listed for his review (11 lines)
  - 744: Climb batch 31b, listed for his review (7 lines)
  - 751: Climb batch 33, listed for his review (8 lines)
  - 759: Climb batch 33b, listed for his review (7 lines)
  - 766: Climb batch 34, listed for his review (6 lines)
  - 772: Climb batch 34b, listed for his review (6 lines)
  - 778: Climb batch 35, listed for his review (14 lines)
  - 792: Climb batch 35b, listed for his review (8 lines)
  - 800: Climb batch 36, listed for his review (5 lines)
  - 805: Climb batch 38, listed for his review (11 lines)
  - 816: Not classified, to check (13 lines)
- 829: The rule for every edit under the sealed tree (kept from 2026-09-17) (17 lines)
- 846: Testing techniques written 2026-09-17 (never put to Pavol for a yes, `postmortem-2026-09-29/archaeology.md` § 6; his position is P-103, "The suite's verdict is the check.") (12 lines)
- 858: Stop conditions for autonomous work (widened 2026-09-17 on Pavol's word; kept) (6 lines)

## The lines that the batch added, da7e3d7eb..31a63ffb3

- PLAN.md:64, under "The phases > Phase 4. The switch-over":

- **Climb batch 37b**, phase 4's 22nd batch, landed 2026-11-30 at `d56b64bcb0`, run 2 of `coordinator/CLIMB-BATCH-37.md`, rungs W, L, U and N on run 1's landed tree, with its forks at the planner's defaults on his go of 2026-11-29; its review is `reviews/batch-37b-review.md`. Its items for him left this file at the landing, each with what settles it (`PLAN-history.md`, "Climb batch 37b's landing, 2026-11-30"). Its rows join the list for the batch after (`reviews/batch-37b-review.md`, Part 4, step 2): R-1162, the checker's `outcome`, and 1165, the checker's nested pattern under `Any`, with the checker's small rows; R-1164, a small walk row beside R-1163; R-1166, the code generator's verification, with run 1's R-1158. Owed besides: one compiled run of the three promoted tests that step 7's filter skipped, `AsIfTupleWalk`, `PostfixAfterExponentiation` and `TypecaseTypeOnlyElementWalk`, each that passes put back on the list (Part 1, finding 5); and a case of a postfix operator after an unparenthesised postfix application in `ProjectFortress/tests/PostfixAfterExponentiation.fss`, if the form can be written (Part 1, finding 2). Climb batch 38's gather adds to that list, each by what settles it (`compile-ladder/climb-batch-38/RECORD.md`, "Items for the curator, and where each is in `PLAN.md`"): R-918's checker half, the Meet and Return Type Rules for a unit's own declarations against the implicitly imported library's, which the checker judges by the No Duplicates Rule only (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:296-301`) and walk by all three at load, a checker row (K.worker.1 and K.skeptic.1, by P-180 and `Specification/basic/components/source-code.tex:257-259`, `:306`); R-579's cure, a numeral at a generic trait's functional-method `self` read at its default where `checkApplicable` infers the lifted static parameters (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:157-160`), the checker row that climb batch 37's line lists (K.worker.2 and K.skeptic.2, by fork K1 of `coordinator/CLIMB-BATCH-38.md` and P-46); R-1269, walk's check of a generic trait's generic methods read when the trait or object is loaded, not where an extending object's `Constructor` is first made (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Constructor.java:388`; `ProjectFortress/tests/XXXGenericTraitMethodsReturnRuleAtLoadWalk.fss`), a walk row (W.worker.2 and W.skeptic.2, by fork W1 and P-180); R-1272 with R-762, each key's symbolic instance made in the environment that declares its bounds, the second step of R-1134's repair that the rung left (`Constructor.java:216`; `ProjectFortress/tests/XXXGenericMethodBoundUnimportedApiWalk.fss`), a walk row (W.worker.3 and W.skeptic.3, by fork W1 and P-180); R-1275, `ProjectFortress/tests/FlatTowerRungF.fss:84` respelled to what the static rules allow, its `dotShaped[\T extends Number\]` bounded as the library's `DOT` over vectors is, since `Number` declares no operator, a test edit (W.worker.5, by P-165); R-1255's code-generator half, a coercion with the modifier `widens` compiled, which `fnDeclCompilableModifiers` refuses (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:3558-3561`; `ProjectFortress/compiler_tests/XXXWideningCoercionCompiled.test`), a code-generator row (L.worker.1 and L.skeptic.1, by fork X3, which keeps a row not small open with its new line, and P-180); R-1159's open-range subscript, `PureList`'s `opr[_:TrivialOpenRange]: List[\E\]` declared in `Library/PureList.fss` and its api, as each array type declares its own (`Library/FortressLibrary.fsi:1582`, `:1609`, `:1629`), so that a pure list's `l[#]` checks as a `List` where walk runs it as one, a library row (L.worker.2 and L.skeptic.2, by P-180). Climb batch 38's review adds (`compile-ladder/climb-batch-38/RECORD.md`, "The review's corrections"): review-routed.1, R-1267's walk test: the program of `ProjectFortress/compiler_tests/OnDemandImportsMeet.fss`, which walk loads and runs by one body where the Meet Rule refuses the set (`Specification/basic/components/source-code.tex:257-259`), as `ProjectFortress/tests/XXXOnDemandImportsMeetWalk.fss` with a `.test` whose `load_` key names walk's refusal at load, its two apis and their components in `ProjectFortress/test_library/`, so the step owed is to write it and name it in R-1267's reproducer cell; review-routed.2, R-1283's test: a list's `l[1#2]` bound at `List[\ZZ32\]` under the one library, as `ProjectFortress/one_library_tests/XXXOneLibraryListRangeSubscript` (`.fss`, `.test`), an expected failure of its compile, so the step owed is to write it and name it in R-1283's reproducer cell; review-routed.1 owned by the walk rung, and review-routed.2 by the library rung, of the first batch after the three runs of `coordinator/CLIMB-BATCH-38.md`.

- PLAN.md:805, under "Off the path, parked > Climb batch 38, listed for his review":

### Climb batch 38, listed for his review

- PLAN.md:807, under "Off the path, parked > Climb batch 38, listed for his review":

The items for him that climb batch 38, run 1 of `coordinator/CLIMB-BATCH-38.md` (rungs K, W, G and L, all four landed), left (`compile-ladder/climb-batch-38/RECORD.md`, "Items for the curator, and where each is in `PLAN.md`"). None holds a launch.

- PLAN.md:808, under "Off the path, parked > Climb batch 38, listed for his review":

- W.worker.4 and W.skeptic.4 of climb batch 38's rung W, asked: the skill's `worktrees.md`, "Running the old code", runs interpreter tests on the old code with the base build's `harness-one.sh` and `FORTRESS_HOME` set to the base build (`.claude/skills/fortress-repo/references/worktrees.md:66-68`), which the batch's brief forbids ("Nobody builds, compiles or runs anything else in it") and which the automatic permission check refused; so a test added after a fix is seen failing on the base only by a direct `old-fortress.sh` run. An allow rule for that harness run, or the skill's lines brought to the brief? Default: the brief holds where it and the skill differ, as both say, and the old code runs through `old-fortress.sh` alone. Evidence: `explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md`, section 13.

- PLAN.md:809, under "Off the path, parked > Climb batch 38, listed for his review":

- W.skeptic.5 of climb batch 38's rung W, asked: P-45 keeps, as a rule of the language, that a more specific generic declaration's static parameters line up with the other's position by position ("One rule of the old sentence survives"), where `Specification/advanced/overloading.tex:644-652` calls it "one restriction that is not a rule of the language", the compiled implementation's, for two declarations with as many static parameters of their own. Is `Om`'s `m[\T extends Number, V\](x: T)` beside its trait `Tm`'s `m[\T extends Number\](x: T)` a valid overloading? Walk, refusing it at load before the batch, now loads it and answers 1; the compiled path accepts it and answers 2 (R-1271). No default on record; P-45 and the text stand as written. Evidence: `explorations/compile-ladder/rung-walk-generic-method-load/SKEPTIC.md:36`, `:74`.

- PLAN.md:810, under "Off the path, parked > Climb batch 38, listed for his review":

- L.skeptic.4 of climb batch 38's rung L, asked: a coercion's `widens` and the constraint `T widens or coerces U` now pass the front end, but neither path gives them a meaning, since automatic widening (`Specification/basic/conversions-coercions.tex`, "Automatic Widening") is not built, as the preamble's list of features not yet supported says (`Specification/fortress/preamble.tex:77`). No row holds it: does it get a design-limit row, as R-26 is for dimensions and units? Default: no row; the preamble's list names it. Evidence: `explorations/compile-ladder/rung-library-apis-front-end/SKEPTIC.md`, "5. Findings and fixes".

- PLAN.md:811, under "Off the path, parked > Climb batch 38, listed for his review":

- judge-review.1 of climb batch 38's merged-diff review's judge, told and asked: the repair of R-1285 holds a call's ambiguity error among a unit's own declarations in the error log until the overloading check has run; `StaticChecker` reports the check's refusal where it refuses a set, and the held errors where it refuses nothing (way a). The record settles only the behaviour (fork K1, `coordinator/CLIMB-BATCH-38.md:673`). Ways not taken: (b) a predicate at the call that copies the check's pair rules, which misjudges methods that the check judges only in a type that provides both (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:706-710`) and brings back R-1136's first by place there; (c) the check's refusal and the call's error both, as way 1a's cost line reads (`reviews/tie-rule-2026-11-24.md:77`), where K1 gives 'Ambiguous call' only to an accepted set. Costs of (a): `StaticChecker.java` and `ErrorLog.scala`, team files, change in a few lines; where the check refuses some other set, a tie of an accepted set goes unreported; and, measured by the repair, beside another error of the type check a refused set's tie is still reported as ambiguous (R-1286), where dropping the held errors there would defer an accepted set's error instead. Default: (a), as landed. Evidence: `compile-ladder/climb-batch-38/JUDGE-review.md`, "How the repair decides"; `compile-ladder/climb-batch-38/REPAIR-review.md`, "Defects" and "Decisions".

- PLAN.md:812, under "Off the path, parked > Climb batch 38, listed for his review":

- judge-gate.1 of climb batch 38's gate judge, asked: the count stage checks an instrumented copy of `StaticChecker.java` against a recorded checksum, so every edit of that file turns the next gate red until the copy and the checksum are refreshed by hand. Keep the copy and refresh it at each edit (a), make the count stage's shadow from the tracked source at each run by text edits, as the distance stage does, with no copy and no checksum but anchors that can break (b), or land the instrumentation in the tracked file behind a system property, an edit of a team file for a tool's sake (c)? Default: (a), taken by the gate's repair, reversible by either other way. Evidence: `explorations/compile-ladder/climb-batch-38/JUDGE-gate.md`, "For the curator", 1; `explorations/coordinator/tools/checker-count/run.sh:31-44`, `:70`; `explorations/coordinator/tools/distance/run.sh:52-56`.

- PLAN.md:813, under "Off the path, parked > Climb batch 38, listed for his review":

- judge-gate.2 of climb batch 38's gate judge, told: a rule for the batch skill, that a repair round on the merged tree that edits a file the count and distance stages read runs both stages before it lands, as `coordinator/CLIMB-BATCH-38.md:35` asks of a rung, and that a judge's instructions for a repair of the checker's Java or Scala name the stages; the review's repair ran neither (`compile-ladder/climb-batch-38/JUDGE-review.md`, step 6), and the gate found the omission at the cost of one more round. Recommendation: the rule, the judge's; none on record. Evidence: `explorations/compile-ladder/climb-batch-38/JUDGE-gate.md`, "For the curator", 2.

- PLAN.md:814, under "Off the path, parked > Climb batch 38, listed for his review":

- judge-gate.3 of climb batch 38's gate judge, told: the gate's command for the last landed distance table (`explorations/coordinator/climb-batch-workflow.js:1315`, step 9) picks `explorations/compile-ladder/climb-batch-10/gate/distance.txt`, not climb batch 37b's, because `7fb5e256d` touched every landed table and `git log` lists that commit's files alphabetically; it changed nothing at this gate, whose first distance run made no table, but wants a fix before a gate where it matters. No default on record. Evidence: `explorations/compile-ladder/climb-batch-38/JUDGE-gate.md`, "For the curator", 3; `explorations/compile-ladder/climb-batch-38/REPAIR-gate.md`, "For the curator".


## The lines added after the landing, 31a63ffb3..85592da64

None.

## The other lines that name a changed entry or row

- PLAN.md:9, under "Where we stand", 2031 characters, names F-34, F-396 and R-643, R-1137, R-1138: The code generator refuses no declaration of the fourteen components that the distance stage checks, and every gate compiles them to jars (F-34). | Since climb batch 34b, a program compiled so can run against those jars, as one that prints a line of text does (F-381, F-396). | F-396). | `println` of a number does not run yet (R-1098), nor a reduction over a zip of two lists (R-1137), and a `Vector` still stops (R-643 and R-1138).
- PLAN.md:10, under "Where we stand", 1314 characters, names F-53: At the last landed gate, climb batch 37b's (`d56b64bcb0`, run 2 of `coordinator/CLIMB-BATCH-37.md`), the distance is 0 and the checker count 0 over the fourteen components, with no crash row (F-53;
- PLAN.md:12, under "Where we stand", 835 characters, names F-396: F-396, F-355, F-356, F-358, F-388, F-379). | The work now rests on these decisions of his: P-178, each built-in number type one `value object` under its own name, which both libraries now build (F-379, F-388, F-396);
- PLAN.md:13, under "Where we stand", 2197 characters, names R-1120: The checks that climb batch 35b's review owed before the batch after are done: R-744 takes the generic instance, with R-1257 for the compiled run time, and R-1120 is a revision of the operators' overview (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`).
- PLAN.md:37, under "The phases > Phase 3. The checker at a true zero", 1024 characters, names F-53: F-53, F-288, F-111), and the count from 62 to 0;
- PLAN.md:60, under "The phases > Phase 4. The switch-over", 2135 characters, names R-1120, R-1123: R-1123 and R-1126; | R-744 with R-1257, and R-1120, both settled (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`);
- PLAN.md:61, under "The phases > Phase 4. The switch-over", 2086 characters, names R-643, R-780, R-1120, R-1123, R-1133, R-1134, R-1136, R-1137, R-1138, R-1139, R-1140, R-1142, R-1144, R-1145, R-1149, R-1150: The list for the batch after (`reviews/batch-36-review.md`, Part 5), by P-180 and in this order: R-1136, the checker's error at a tie among one unit's own declarations, with the error's test in place of `GenericTieInUnitFirstByPlace`, a static error by P-181; | walk's load check of generic methods in one rung, R-780, the `Both` set refused at load (R-1139), and R-1133 and R-1134; | R-1137 and R-1138, the compiled one library's next walls, with R-643, R-1149 and R-1150, a string's `s[2:]` and a component's own declaration at a library operator's parameter types, and R-1140, the `assert` crash, which run 2's rung Y did not take; | R-1144, a tie among coercions; | R-1142, two on-demand imports of one signature; | R-1145, the error reported; | R-1123 and R-1126; | R-744 with R-1257, and R-1120, both settled (`coordinator/process-engineering/owed-checks-35b-2026-12-05.md`);
- PLAN.md:62, under "The phases > Phase 4. The switch-over", 959 characters, names R-1149, R-1150: Its R-1149, R-1150 and R-1151 join climb batch 36's list, the line above (`reviews/batch-36b-review.md`, Part 5).
- PLAN.md:63, under "The phases > Phase 4. The switch-over", 2896 characters, names R-579, R-1159, R-1160, R-1167: R-837 and R-1160 are defects to fix, by P-180. | Its rows join the list for the batch after (`reviews/batch-37-review.md`, Part 5): R-1156, R-1158, R-1159 and R-1160 as small rows of the next small-defect batch; | R-579's numeral half, a numeral's brackets, `truncate` and `even` through the self-typed `Integral`, a checker row for the next batch on the compiled path now that `Integral`'s api states the declarations (`Library/FortressLibrary.fsi:509-511`; | Climb batch 37b's review adds (`compile-ladder/climb-batch-37b/RECORD.md`, "The review's corrections"): R-1167, `Condition`'s api without `getDefault`, and 1168, `QuickCheck` refused by the checker against the one library, as small library rows;
- PLAN.md:71, under "The phases > Phase 4. The switch-over", 509 characters, names F-396: Under the selection, since climb batch 34b's rung C, the second set's `FJavaBufferedWriter` and `FJavaBufferedReader` implement the one library's traits and the boxed-type table's two entries name its types, and the helpers' raise strings name an exception by its simple name, which each set's `LibraryNames` maps (F-396;
- PLAN.md:72, under "The phases > Phase 4. The switch-over", 1393 characters, names F-396: F-388, F-396).
- PLAN.md:77, under "The phases > Phase 4. The switch-over", 3202 characters, names F-34, F-396 and R-1137, R-1138: ...- The code generator over the one library (F-34): under the switch-over's setting it refuses no declaration of the fourteen components on climb batch 34's landed code (`285efad802`), 754 emitted, with no component failure, against 1 on climb batch 33b's (... | F-34). | F-396), and the compiled tests are cleared before the prelude is deleted with its tests kept (P-37; | climb batch 36 closed R-1091 and R-1099 by its rung C (`3a0bae976`) and R-1100 by its rung K (`da5f70777`), and what stands between its jars and a run are now a closure class that fails the verifier and a bridge to a method that does not exist (R-1137 and R-1138;
- PLAN.md:79, under "The phases > Phase 4. The switch-over", 3442 characters, names F-396: - What the rehearsal met and no other line of this phase holds (F-396; | Walls that only the switch shows, built under the selection by climb batch 34b's rung C (F-396): the carriers beyond N5's table, that is the types that are objects in the one library (`Boolean`, `Char`, `NN32`, `RR32`, `FlatString`), now over payload classes; | F-396). | its first refusals, R-1091 and R-1099, and the dispatch method's package in `OverloadSet` (R-994), were closed by climb batch 36's rung C (`3a0bae976`), and R-1100 by its rung K (`da5f70777`) (F-396). | The hand-written run-time classes are now abstract payload classes, and under the selection the second set's `LibraryNames` names the one library's seven over them (F-388, F-396).
- PLAN.md:80, under "The phases > Phase 4. The switch-over", 1467 characters, names F-396: Climb batch 34b's rung C wrote the one library's seven over the same payload classes, fork N4 (F-388, F-396);
- PLAN.md:96, under "The phases > Phase 4. The switch-over", 339 characters, names R-579: - R-579, the switch-over's library work: `Integral`'s api states the brackets and `round` since climb batch 37b (`c94f7cefc`);
- PLAN.md:149, under "Pavol's answers, in the order they are needed", 255 characters, names R-918: The checker over the one library accepts a program trait's functional `+` beside the library's imported array `+` (R-918): a gap to fix at the switch-over, or overloading across an import outside the rules? No default on record.
- PLAN.md:295, under "Off the path, parked > Phase 3's candidates at its end", 634 characters, names P-45: Among them are P-45's rows, where walk or the checker still judges a pair against its overloading rules: 779, 780 and 786 to 788;
- PLAN.md:301, under "Off the path, parked > Phase 3's candidates at its end", 316 characters, names P-45 and R-779, R-780: P-45's walk R-779, R-780, R-787 and R-788 beside them.
- PLAN.md:305, under "Off the path, parked > Phase 3's candidates at its end", 648 characters, names R-444, R-779, R-780: - The other candidates of item 18, each with what it waits on, are in `coordinator/CLIMB-BATCH-20.md`, section 4: open among them, R-444, R-665, R-691, R-697, R-700, R-714, R-716, R-717, R-719, R-723, R-725, R-728, R-746, R-755, R-756, R-757, R-760, R-762, R-763, R-764, R-770, R-776, R-777, R-778, R-779, R-780, R-781, R-785 and R-787, R-788, R-789;
- PLAN.md:512, under "Off the path, parked > Climb batch 17, listed for his review", 726 characters, names P-45: - G.skeptic.1 of climb batch 17's rung G: the team's expected failure `XXXGenericOverload` says "Should not compile" (`ProjectFortress/tests/XXXGenericOverload.fss:15`) of a set (`:24-26`) that P-45's reading finds valid; | Should these two expected failures stay as the team wrote them, or become tests of what the sets do under P-45? Default: as the team wrote them.
- PLAN.md:764, under "Off the path, parked > Climb batch 33b, listed for his review", 1239 characters, names F-396: The one library's seven meet the same question since they took form 2 with climb batch 34b's rung C (F-388, F-396).
- PLAN.md:795, under "Off the path, parked > Climb batch 35b, listed for his review", 774 characters, names R-1120: - E.skeptic.2 of climb batch 35b's rung E (R-1120), told: the parser reads the operators appendix's ASCII names `NEQV`, `NSUBSET` and `NSUBSETEQ`, not the overview's `NOTEQUIV`, `NOTSUBSET` and `NOTSUBSETEQ`, and is right. | Default: R-1120 is a defect of the overview's text, repaired by a revision of `overview.tex:401-405` with the next batch that edits the specification;

## The lines that look stale at 85592da64

From `plan-moves.py --stale-at 85592da64`. Each line: its place, why it looks stale, and its first words. "settled": its own review-queue item is in (a). "list": a list of items that names a settled one, or that differs from the queue's list that it names. "finding": a commit that changes the tree names the review finding that the line holds, so a half of it may be built. Each is a change for `owed.md`: stale, built or answered, or weight none with the reason that it stays.

LOOK PLAN.md:102, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 91. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:246, under "Work that can start now, with no decision": finding: a commit names this finding: 40302280c "Batch script and manual: the commit stage folds F-240's seconds by record.py set; a resume". The line: - Climb batch 23's review, finding 2, the review's proposal: the gather's resume on a dirty tree, against `delegating.md:61`'s stash rule, waits for his yes on 
LOOK PLAN.md:776, under "Climb batch 34b, listed for his review": settled: its own review-queue item is in (a): 616. The line: - C.worker.1 and C.skeptic.1 of climb batch 34b's rung C (R-1098, `CONTESTED`): which export rule holds? The text asks that the parameter types of the satisfyin
