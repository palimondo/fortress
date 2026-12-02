<!-- The record-landing workflow's evidence of PLAN.md at dcd3f310e: its headings, the lines that the batch added (557de08c7..c1e4e3085) or that came after the landing, the other lines that name a changed entry or row, and the lines that look stale, written by evidence.py. -->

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
  - 41: Phase 4. The switch-over (66 lines)
  - 107: Phase 5. microGPT compiles (20 lines)
  - 127: Phase 6. microGPT fast (13 lines)
- 140: Pavol's answers, in the order they are needed (82 lines)
- 222: Work that can start now, with no decision (23 lines)
- 245: Off the path, parked (46 lines)
  - 291: Phase 3's candidates at its end (23 lines)
  - 314: Climb batch N's first run, listed for his review (9 lines)
  - 323: Climb batch 6.5b, listed for his review (10 lines)
  - 333: Climb batch 7b, listed for his review (20 lines)
  - 353: Climb batch 8, listed for his review (17 lines)
  - 370: Climb batch 9, listed for his review (24 lines)
  - 394: Climb batch 10, listed for his review (16 lines)
  - 410: Climb batch 11, listed for his review (12 lines)
  - 422: Climb batch 12, listed for his review (13 lines)
  - 435: Climb batch 13, listed for his review (20 lines)
  - 455: Climb batch 14, listed for his review (16 lines)
  - 471: Climb batch 15, listed for his review (20 lines)
  - 491: Climb batch 15b, listed for his review (4 lines)
  - 495: Climb batch 16, listed for his review (10 lines)
  - 505: Climb batch 17, listed for his review (14 lines)
  - 519: Climb batch 18, listed for his review (14 lines)
  - 533: Climb batch 19, listed for his review (18 lines)
  - 551: Climb batch 20, listed for his review (16 lines)
  - 567: Climb batch 21, listed for his review (18 lines)
  - 585: Climb batch 21b, listed for his review (12 lines)
  - 597: Climb batch 22, listed for his review (13 lines)
  - 610: Climb batch 22c, listed for his review (21 lines)
  - 631: Climb batch 23, listed for his review (12 lines)
  - 643: Climb batch 24, listed for his review (15 lines)
  - 658: Climb batch 25, listed for his review (16 lines)
  - 674: Climb batch 26, listed for his review (9 lines)
  - 683: Climb batch 27, listed for his review (7 lines)
  - 690: Climb batch 28, listed for his review (7 lines)
  - 697: Climb batch 29, listed for his review (16 lines)
  - 713: Climb batch 29b, listed for his review (7 lines)
  - 720: Climb batch 30, listed for his review (10 lines)
  - 730: Climb batch 32, listed for his review (10 lines)
  - 740: Climb batch 31, listed for his review (11 lines)
  - 751: Climb batch 31b, listed for his review (7 lines)
  - 758: Climb batch 33, listed for his review (8 lines)
  - 766: Climb batch 33b, listed for his review (7 lines)
  - 773: Climb batch 34, listed for his review (6 lines)
  - 779: Climb batch 34b, listed for his review (6 lines)
  - 785: Climb batch 35, listed for his review (14 lines)
  - 799: Climb batch 35b, listed for his review (9 lines)
  - 808: Climb batch 36, listed for his review (5 lines)
  - 813: Climb batch 36b, listed for his review (12 lines)
  - 825: Not classified, to check (13 lines)
- 838: The rule for every edit under the sealed tree (kept from 2026-09-17) (17 lines)
- 855: Testing techniques written 2026-09-17 (never put to Pavol for a yes, `postmortem-2026-09-29/archaeology.md` § 6; his position is P-103, "The suite's verdict is the check.") (12 lines)
- 867: Stop conditions for autonomous work (widened 2026-09-17 on Pavol's word; kept) (6 lines)

## The lines that the batch added, 557de08c7..c1e4e3085

- PLAN.md:802, under "Off the path, parked > Climb batch 35b, listed for his review":

- E.skeptic.1 of climb batch 35b's rung E (R-1121): fork E1 covers `EQV` and `NEQV` only. Should the one library declare `Boolean`'s `⊕` (`OPLUS`), `⊼` (`NAND`) and `⊽` (`NOR`) in the same top-level form, before the switch-over drops the prelude's three, and `majority`, which neither library declares? Default: as landed, R-1121 open with its expected failure, its repair a later rung's by P-180. Evidence: `explorations/compile-ladder/rung-boolean-equivalence/SKEPTIC.md:58`; `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss` (the expected failure, promoted by climb batch 36b's rung B); `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:464`, `:469-470`; `Specification/basic-lib/booleans.tex:306`.

- PLAN.md:813, under "Off the path, parked > Climb batch 36b, listed for his review":

### Climb batch 36b, listed for his review

- PLAN.md:815, under "Off the path, parked > Climb batch 36b, listed for his review":

The items for him that climb batch 36b, run 2 of `coordinator/CLIMB-BATCH-36.md` (rungs F, Y, B and T, all four landed), left (`compile-ladder/climb-batch-36b/RECORD.md`, "Items for the curator, and where each is in `PLAN.md`"). None holds a launch.

- PLAN.md:816, under "Off the path, parked > Climb batch 36b, listed for his review":

- F.worker.1 and F.skeptic.1 of climb batch 36b's rung F: three gated test files keep `AsFloat` in their names after the rename to the getter `asRR64` (`ProjectFortress/tests/NumberOwnTypeNoAsFloatWalk.fss`, `ProjectFortress/tests/NativeHelperFamilyAsFloatWalk.fss`, `ProjectFortress/compiler_tests/NativeHelperFamilyAsFloatCompiled.fss`). Rename them to the getter? Renaming moves lines of `explorations/compile-ladder/gate/suite-compiled.tsv` and F-324's citations. Default: as landed, the names kept (the worker's D7). Evidence: `explorations/compile-ladder/rung-as-rr64-getter/REPORT.md:180`.

- PLAN.md:817, under "Off the path, parked > Climb batch 36b, listed for his review":

- F.worker.2 and F.skeptic.2 of climb batch 36b's rung F: `QQ`'s getter `asRR64` divides the floats of its numerator and its denominator, under the team's note that this "will be wrong if num is very large", so a large rational does not convert to the nearest `RR64`; the specification does not say how a `QQ` rounds. Should the conversion round once? Default: as landed, the team's quotient of floats, which Appendix I's effect of `revival-asfloat` now states. Evidence: `Library/FortressLibrary.fss:723-727`; `Specification/basic-lib/numbers.tex:58-63`; `explorations/compile-ladder/rung-as-rr64-getter/REPORT.md:136`.

- PLAN.md:818, under "Off the path, parked > Climb batch 36b, listed for his review":

- F.worker.3 of climb batch 36b's rung F: walk and the compiled checker under the one library both accept a getter on a numeral receiver, `(2.5).asRR64`, where the skill's rule says that a numeral type has no getters; the compiled run of such a probe stops with a `NoSuchMethodError` that was not traced. Is the receiver meant to take its default type, so that the call is valid, or is it refused? No default on record; the rung writes no getter on a numeral (its D3), but it writes one on a folded quotient of numerals, `(1/256).asRR64` in the team's `expTest` (review.1 of climb batch 36b's merged-diff review), which runs under walk and, under the one library, on the compiled path (the rung's compiled suite: `expTest` `one listed PASS`), so a gated test now holds the receiver at its default `QQ`. Evidence: `explorations/compile-ladder/rung-as-rr64-getter/REPORT.md:176`, `:46`, `:118`; `ProjectFortress/tests/expTest.fss:22`, `:24`.

- PLAN.md:819, under "Off the path, parked > Climb batch 36b, listed for his review":

- B.worker.2 of climb batch 36b's rung B, with gather.1 of climb batch 36b's gather (R-1121, closed by the rung): the one library writes `OPLUS`, `NAND` and `NOR` as top-level operators over two booleans and `majority` as a top-level function of three, where the specification writes all four as methods of `Boolean`; this is fork B1's default, which extends fork E1's for `EQV` and `NEQV`, and the curator has decided neither (F-403, F-411). Keep the top-level form, or write the boolean operators as methods of `Boolean`? Default: as landed, the top-level form. The landing also did the work that E.skeptic.1 of climb batch 35b asks above, under "Climb batch 35b", at that entry's form, so its default ("R-1121 open with its expected failure") no longer holds. Evidence: `Library/FortressLibrary.fsi:2784-2798`; `Specification/basic-lib/booleans.tex:122-131`; `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md:141`.

- PLAN.md:820, under "Off the path, parked > Climb batch 36b, listed for his review":

- B.skeptic.1 of climb batch 36b's rung B (R-1150, `CONTESTED`): a component's own top-level declaration at the parameter types of a library's boolean operator, as `opr XOR(a: Boolean, b: Boolean)`, runs the component's own under walk (R-237: the component's declaration wins), and on the compiled path stops the code generator, 'malformed overload set not rejected'. The No Duplicates Rule would make the pair a static error, but not with this message. Which reading holds? No default on record; the row stays open. Evidence: `Specification/advanced/overloading.tex:548-549`; `explorations/compile-ladder/rung-boolean-operators-one-library/SKEPTIC.md:19`.

- PLAN.md:821, under "Off the path, parked > Climb batch 36b, listed for his review":

- review-routed.1 of climb batch 36b's merged-diff review, test files to change, not a question, for the next batch that edits them or the natives' tests: three walk programs that the gate's step 7 tried on `3815c21612` assert as valid what the compiled checker refuses under both libraries, and the specification agrees with the checker. `ProjectFortress/tests/NativeHelperFamilyUnsignedWalk.fss:7` and `ProjectFortress/tests/NativeHelperFamilyZZ32Walk.fss:7` write `f()` of type `NN32` or `ZZ32` as a block's non-last expression ('Non-last expression in a block has type NN32, but it must have () type.'), against `Specification/basic/expressions/blocks.tex:49-50`; write `ignore(f())`. `ProjectFortress/tests/FlatTowerRungF.fss:6` calls `v.asString` on `v: Any` ('Any has no getter called asString'), where `Any` declares no `asString` (`Specification/basic-lib/objects.tex:45-51`, whose one string method is `toString()`; the library's `ProjectFortress/LibraryBuiltin/AnyType.fsi` declares nothing); take `v` at the types the test passes, or use the library's string conversion. Walk runs all three, having no static types (P-12).

- PLAN.md:822, under "Off the path, parked > Climb batch 36b, listed for his review":

- review-routed.2 of climb batch 36b's merged-diff review, rows owed, not a question: five programs that the gate's step 7 tried on `3815c21612`, whose only change in the batch was rung F's rename, fail under the one library for causes no row holds and this review did not trace; each failed at the same phase in the count of 2026-11-24 (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`), so none comes from the batch. The next batch on the compiled path traces each and files its row: `tests/ArrayListQuick.fss:163-166`, a `List[\Object\]` joined by `||` typed `AnyList` ('No such method List.AnyList.drop'; perhaps R-752); `tests/FlatTowerRungF.fss:84`, `:108-110`, `:132` (a generic `SUM` body's juxtaposition at `(T, T)`, `DOT` of two `RR64` vectors, `widen(1) LSHIFT 40` an ambiguous coercion); `tests/NativeHelperFloatMixedWalk.fss:54-57`, `flatConcat` on a string literal typed `String`; `tests/NumberOwnTypeArrayWalk.fss`, which compiles and dies at link, 'NoClassDefFoundError: n#75$RTTIc'; `tests/simpleBig.fss`, which dies, 'ClassCastException: class CovariantCollection$\=Singleton... cannot be cast to class CovariantCollection$CovariantCollection'. The raw outputs are the gate's, not kept.

- PLAN.md:823, under "Off the path, parked > Climb batch 36b, listed for his review":

- review.2 of climb batch 36b's merged-diff review, told, not asked: P-165 cites `Specification-1.0-frozen/basic/traits.tex:430` for "a getter may raise an unchecked exception", where the sentence, "A getter method must not throw any checked exception.", stands at `:431`, as rung F's skeptic found for its own record (`explorations/compile-ladder/rung-as-rr64-getter/SKEPTIC.md:43`). The entry is his to correct. Evidence: `explorations/coordinator/POSITIONS.md:101`; `Specification-1.0-frozen/basic/traits.tex:431`.


## The lines added after the landing, c1e4e3085..dcd3f310e

None.

## The other lines that name a changed entry or row

- PLAN.md:9, under "Where we stand", 1632 characters, names F-396: Since climb batch 34b, a program compiled so can run against those jars, as one that prints a line of text does (F-381, F-396). | F-396).
- PLAN.md:10, under "Where we stand", 1036 characters, names F-53: At the last landed gate, climb batch 36's (`61b50cd34a`, run 1 of `coordinator/CLIMB-BATCH-36.md`, its gate on `b99b95517d`), the distance is 0 and the checker count 0 over the fourteen components, with no crash row (F-53;
- PLAN.md:12, under "Where we stand", 842 characters, names F-353, F-396: F-352, F-353, F-355, F-356, F-358, F-359, F-361). | The work now rests on these decisions of his: P-178, each built-in number type one `value object` under its own name, which both libraries now build (F-379, F-388, F-396);
- PLAN.md:37, under "The phases > Phase 3. The checker at a true zero", 1024 characters, names F-53: F-53, F-288, F-289), and the count from 62 to 0;
- PLAN.md:57, under "The phases > Phase 4. The switch-over", 718 characters, names R-1095: R-1095 and R-1096 wait for a stage that checks the library's other components;
- PLAN.md:58, under "The phases > Phase 4. The switch-over", 866 characters, names R-1101, R-1102, R-1103: new, R-1101 and R-1102, fork C3's question, and R-1103, the singleton;
- PLAN.md:59, under "The phases > Phase 4. The switch-over", 965 characters, names R-1101, R-1102, R-1103, R-1110, R-1111: The list that its review gave (`reviews/batch-35-review.md`, Part 5): climb batch 34b's list stands, R-994 and R-1091, then `Arr` and `Dot` as run tests, then R-1098, R-1099, R-1100, R-1101, R-1102, R-1103; | R-1110 and R-1111, one rethrow;
- PLAN.md:60, under "The phases > Phase 4. The switch-over", 1976 characters, names R-1101, R-1102, R-1103, R-1110, R-1111, R-1121: The list for the batch after (`reviews/batch-35b-review.md`, Part 5): climb batch 34b's list stands, R-994 and R-1091, then `Arr` and `Dot` as run tests, then R-1098, R-1099, R-1100, R-1101, R-1102, R-1103, R-1098 after review-queue item 616's default; | R-1110 and R-1111, one rethrow; | R-1121; | The rest is run 2's, climb batch 36b (R-1101, R-1102, R-1103, R-1110, R-1111 and R-1121, and P-165's getter), or in climb batch 36's list, the next line;
- PLAN.md:68, under "The phases > Phase 4. The switch-over", 509 characters, names F-396: Under the selection, since climb batch 34b's rung C, the second set's `FJavaBufferedWriter` and `FJavaBufferedReader` implement the one library's traits and the boxed-type table's two entries name its types, and the helpers' raise strings name an exception by its simple name, which each set's `LibraryNames` maps (F-396;
- PLAN.md:69, under "The phases > Phase 4. The switch-over", 1334 characters, names F-396: F-388, F-396).
- PLAN.md:74, under "The phases > Phase 4. The switch-over", 3216 characters, names F-396: F-396), and the compiled tests are cleared before the prelude is deleted with its tests kept (P-37;
- PLAN.md:76, under "The phases > Phase 4. The switch-over", 3482 characters, names F-396: Walls that only the switch shows, built under the selection by climb batch 34b's rung C (F-396): the carriers beyond N5's table, that is the types that are objects in the one library (`Boolean`, `Char`, `NN32`, `RR32`, `FlatString`), now over payload classes; | F-396). | its first refusals, R-1091 and R-1099, and the dispatch method's package in `OverloadSet` (R-994), were closed by climb batch 36's rung C (`3a0bae976`), and R-1100 by its rung K (`da5f70777`) (F-396). | The hand-written run-time classes are now abstract payload classes, and under the selection the second set's `LibraryNames` names the one library's seven over them (F-388, F-396).
- PLAN.md:77, under "The phases > Phase 4. The switch-over", 1480 characters, names F-396: Climb batch 34b's rung C wrote the one library's seven over the same payload classes, fork N4 (F-388, F-396);
- PLAN.md:93, under "The phases > Phase 4. The switch-over", 466 characters, names R-579: - R-579, the switch-over's library work: against the one library the checker refuses the floor and ceiling brackets of a `ZZ32` or a numeral as an ambiguous coercion and types `round(z)` at `QQ`'s `ZZ`, since `Integral`'s body declares them and its api does not;
- PLAN.md:105, under "The phases > Phase 4. The switch-over", 1986 characters, names F-353: probe Y puts the second road's extra cost at two rungs, perhaps three, and about 200 s a gate, F-353).
- PLAN.md:150, under "Pavol's answers, in the order they are needed", 466 characters, names R-1041: Finding 2: three answers on `exit` that the record does not settle and that walk gives otherwise: which evaluation an exit leaves (R-1042), whether a `catch` clause takes an exit (R-1040 and R-890), and what an exit is after its label block has completed (R-1041).
- PLAN.md:745, under "Off the path, parked > Climb batch 31, listed for his review", 315 characters, names R-1041: - L.worker.2 and L.skeptic.2 of climb batch 31's rung L (R-1040 and R-1041, the second CONTESTED): is an exit that passes a `try` a `LabelException` that a `catch` clause may take? Default: as landed, the compiled path follows the specification and walk's answer is R-1040.
- PLAN.md:771, under "Off the path, parked > Climb batch 33b, listed for his review", 1245 characters, names F-396: The one library's seven meet the same question since they took form 2 with climb batch 34b's rung C (F-388, F-396).
- PLAN.md:793, under "Off the path, parked > Climb batch 35, listed for his review", 365 characters, names R-1041: - A.worker.1 and A.skeptic.1 of climb batch 35's rung A (R-1041, `CONTESTED`): an exit after its label block has completed, run inside an atomic block, now commits the block's writes on both paths.
- PLAN.md:804, under "Off the path, parked > Climb batch 35b, listed for his review", 663 characters, names R-1121: the text stands as it is, and R-1121's test follows the property.

## The lines that look stale at dcd3f310e

From `plan-moves.py --stale-at dcd3f310e`. Each line: its place, why it looks stale, and its first words. "settled": its own review-queue item is in (a). "list": a list of items that names a settled one, or that differs from the queue's list that it names. "finding": a commit that changes the tree names the review finding that the line holds, so a half of it may be built. Each is a change for `owed.md`: stale, built or answered, or weight none with the reason that it stays.

LOOK PLAN.md:99, under "Phase 4. The switch-over": list: it names items in (a) among open ones: 91. The line: - Q-walk, walk's work in the batch whose step gives walk the checker's static types, after the switch-over (P-12: walk runs the checker and uses the static coer
LOOK PLAN.md:243, under "Work that can start now, with no decision": finding: a commit names this finding: 40302280cd "Batch script and manual: the commit stage folds F-240's seconds by record.py set; a resume". The line: - Climb batch 23's review, finding 2, the review's proposal: the gather's resume on a dirty tree, against `delegating.md:61`'s stash rule, waits for his yes on
