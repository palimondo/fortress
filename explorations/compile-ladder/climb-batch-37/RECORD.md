<!-- Climb batch 37's gather record, run 1 of CLIMB-BATCH-37.md: rungs K, G, A and P applied on main in that order and why, their commits, the rows opened, rewritten and closed, the FACTS entries written, the merged tree's tests, the demos and the specification's build, the points to report, the items for the curator and where each is in PLAN.md, and each rung's revival change for the skill writer. -->

# Climb batch 37: the gather's record

Written at the gather stage of climb batch 37 (2026-11-30), the first of the two runs of `explorations/coordinator/CLIMB-BATCH-37.md`, the batch that clears the gap ledger's small defects before the switch-over. All four rungs of this run were approved and landed: K (seven small defects of the compiled checker: the export check, the numeral joins and an array literal), G (six small defects of the code generator and the compiled run time), A (eight small defects of the interpreter's library: arrays, lists and strings) and P (six small defects of the front end and the build).

**Preconditions.** `git status --porcelain` printed nothing, and `44f8a2e307789f27f4b82be850d6521a29d548be` is an ancestor of `HEAD` (`git merge-base --is-ancestor`, exit 0). The batch's commits start after `2ca2b48be246441f2837e2cf7abfb8f626373316`, the `HEAD` the gather started from; the one commit between the base and it (`2ca2b48be2`, the boot note) touches only `explorations/coordinator/BOOT.md`.

**Scratch.** Each patch is `git diff 44f8a2e307...<branch>`, applied on `main` with `git apply --3way --index`; each applied cleanly. Each rung's `record.md` was folded and taken out of the index and the tree in its rung's commit. The branches are left as they were. One launch of the gather worked the batch.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| K | `rung-checker-small-defects` | `ab1eb76ee0` | `bdee2a4c65` |
| G | `rung-codegen-runtime-small-defects` | `ad55efcc2c` | `e0b8983dbc` |
| A | `rung-library-arrays-strings` | `15935f195b` | `b465ba04ab` |
| P | `rung-front-end-build` | `6d6a998d85` | `e3623bfec0` |

Then `ee5ef67b05`, "Close the rows climb batch 37 fixed", and this record's commit.

## The rungs applied, in order

K, G, A, P, the manifest's order. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff -U0 44f8a2e307...<branch>` per branch before anything was applied, the rungs share one file of the tree, `Specification/appendices/changes.tex`, which K and G edit at their own entries; the lowest line each edits there is:

| File | K | G |
|---|---|---|
| `Specification/appendices/changes.tex` | 4856 | 6616 |

So K goes before G, as the manifest has them. A and P share no file with any rung (A: the interpreter's library and its walk and one-library tests; P: the parser, the syntax check, the disambiguator, `RatsUtil.java`, `build.xml` and their tests), so they keep the manifest's places. No pair is ordered both ways and no cycle arises.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`.

## The lines that another rung's hunks moved

K's hunks in `Specification/appendices/changes.tex` take out 15 lines net above G's entry (`git diff --numstat 44f8a2e307...wip/rung-checker-small-defects -- Specification/appendices/changes.tex`: 2 in, 17 out), so the Effect sentence that G's records cite at `changes.tex:6615-6616` stands at `:6600-6601` on the merged tree; with the gather's correction of it (below) the sentence is `:6600-6603`. The gather cited it there in `PLAN.md`. No other cited line moved.

## The tests on the merged tree

The build of the merged tree: `ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 47 seconds'; it started both default caches folders again, so the library order ran before the compiled tests (all five compiles 'rc=0', the five jars present).

- The walk tests of the four rungs, in one call, each `.test` beside its `.fss`: `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/gather/h37 ProjectFortress/tests/Array2ShiftedSlice.fss ProjectFortress/tests/DimWithoutDefaultWalk.fss ProjectFortress/tests/NativeArraySubscriptBoundsWalk.fss ProjectFortress/tests/NativeArraySubscriptBoundsWalk.test ProjectFortress/tests/ObjectExprFieldNamesWalk.fss ProjectFortress/tests/ObjectExprGetterInBlockWalk.fss ProjectFortress/tests/ObjectExprVarFieldInTraitWalk.fss ProjectFortress/tests/PureListStridedSubscriptObjectsWalk.fss ProjectFortress/tests/RangeDeclarations.fss ProjectFortress/tests/StringPieces.fss ProjectFortress/tests/UndeclaredChainOperatorWalk.fss ProjectFortress/tests/UndeclaredChainOperatorWalk.test ProjectFortress/tests/VectorMatrixCastsWalk.fss ProjectFortress/tests/XXXOprParamMethodWalk.fss`:

      # harness-one 2026-11-30T02:04:21Z; tree e3623bfec0; nproc=4; load 1.29 0.73 2.12; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
      . interpret tmp/gather/h37/tests/UndeclaredChainOperatorWalk  OK Saw expected refusal at load
      OK (12 tests)

- The compiled tests of `compiler_tests/`, the 32 `.test` files the batch added or changed, the compile and link tests first and each run test after them, in one call: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh g37 ProjectFortress/compiler_tests AtomicExprNumeralBodyLink.test DuplicateExtendsEntryLink.test ExportBoolStaticArg.test ExportFieldByGetter.test ExportOprStaticArg.test ExportSettableFieldByAccessors.test OprParamOnlyObjectCompiledLink.test TryAtomicExprNumeralArms.test TupleLocalVarCompiledLink.test TypeBoundDispLink.test XXXArrayLiteralElementFailsCompiled.test XXXExportBoolStaticArgDiffers.test XXXExportSettableFieldGetterOnly.test XXXExportValueParameterNames.test XXXExportValueParameterNamesSwapped.test XXXExtendsGenericAtNestedTuple.test XXXLocalFnModifierAfterNestedBlock.test XXXObjectMethodAfterObjectExpr.test XXXTryFinallyValueCompiled.test AtomicExprNumeralArms.test AtomicExprNumeralBody.test DuplicateExtendsEntry.test ExportFieldByGetterRead.test ExtendsGenericAtTupleOfAny.test NatBoundDisp.test NativeHelperPrivateUnmappedCompiled.test NumeralEndsUntypedTryCompiled.test NumeralTryAfterDeclarationCompiled.test NumeralTupleBranchesUntypedCompiled.test OprParamOnlyObjectCompiled.test TupleLocalVarCompiled.test TypeBoundDisp.test`:

      # junit.sh g37 2026-11-30T02:05:24Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 2.57 1.36 2.25; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; tree e3623bfe...
      OK (46 tests)

- The compiled tests of `one_library_tests/`, with `FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` named first: `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh o37 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryPureListImport.test XXXOneLibraryPureListRangeSubscript.test`:

      ########## [o37] fortress junit, one JVM: OneLibraryComponents.test OneLibraryPureListImport.test XXXOneLibraryPureListRangeSubscript.test
      OK (16 tests)

- Row 702's test, a unit test of testFast's misc track: `ant testOnly -DtestPattern=RatsTempDirJUTest`, '[junit] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0', 'BUILD SUCCESSFUL'.

- No whole track ran: the gate's `testFast` and `testSystem` run them on this code. The rows whose test is the checker count or the distance stage: none in this batch; each of K, A and P ran both stages on its own code (their REPORT.md files), and the gate's tables on the merged tree are their check.

- The 52 team demos under walk, after the last edit of code (A edits the interpreter's library; P edits the parser, the syntax check and the disambiguator, which walk runs): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos37`:

      demos: 52 run, 52 reached their end
      EXIT=0

  The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

- The specification, built once on `main`'s text after the last edit under `Specification/` (`e0b8983dbc`, rung G's, with the gather's corrections): `( cd Specification/fortress && ./ant genSource && ./ant tex )`, both 'BUILD SUCCESSFUL'; the log's count of reference, label and undefined-control-sequence warnings is 0, 'Output written on fortress.pdf (730 pages, 2556636 bytes).' The PDF is copied into the gather's scratch for the commit stage, as the brief asks, and the build's files are removed (`git clean -fXq -- Specification`).

## Rows opened

| Row | Rung | Placeholder | Section | Claim |
|---|---|---|---|---|
| 1156 | K (its skeptic) | NEW-K-1 | 12 | the compiled checker types a `try` with a `finally` clause as the join of its block's, its catch clauses' and its finally clause's types, so `x: ZZ32 = try four() catch e Exception => five() finally () end` is refused |
| 1157 | G | NEW-G-1 | 2 | under walk, an object whose `opr` static parameter names its own operator method dies at instantiation, where the compiled path gives 3 |
| 1158 | G (its skeptic) | NEW-G-2 | 12 | the code generator crashes on an `extends` clause whose tuple or arrow static argument holds a tuple or an arrow element, as `Holder[\((String, ZZ32), ZZ32)\]` |
| 1159 | A | NEW-A-1 | 12 | under the one library, PureList's api declares no range subscript, so the compiled checker types a pure list's `l[0:4:2]` or `l[#]` at `ZeroIndexed`'s |
| 1160 | P | NEW-P-1 | 14 | the walk harness's `load_` keys do not count a refusal of the parser's syntax check as a refusal at load |

Each placeholder is replaced by its number in the rung's REPORT.md and SKEPTIC.md; no test or source file named one.

## Rows rewritten

- Row 368 (G): its private half fixed; the row now states the refusal for a public method with an unmapped type, and that the message names no method (`ledger.py rewrite 368`, the line of G's record.md, "Ledger changes").
- Row 837 (A): its notes name PureList's one-library compile stopping at `Library/PureList.fss:499`'s `ls` (`ledger.py rewrite 837`, the line of A's record.md, "Ledger").

## Rows closed

In `ee5ef67b05`, each by its rung's commit on `main` and its test, which passed on the merged tree above:

| Row | Rung | Commit | Test |
|---|---|---|---|
| 842 | K | `bdee2a4c65` | `ProjectFortress/compiler_tests/ExportFieldByGetter.test` |
| 768 | K | `bdee2a4c65` | `ProjectFortress/compiler_tests/ExportBoolStaticArg.test` |
| 839 | K | `bdee2a4c65` | `ProjectFortress/compiler_tests/XXXExportValueParameterNames.test` |
| 1074 | K | `bdee2a4c65` | `ProjectFortress/compiler_tests/NumeralEndsUntypedTryCompiled.test` (second form: `NumeralTryAfterDeclarationCompiled`) |
| 1075 | K | `bdee2a4c65` | `ProjectFortress/compiler_tests/NumeralTupleBranchesUntypedCompiled.test` |
| 1043 | K | `bdee2a4c65` | `ProjectFortress/compiler_tests/AtomicExprNumeralArms.test` (its `atomic 1`: `AtomicExprNumeralBody`) |
| 1129 | K | `bdee2a4c65` | `ProjectFortress/compiler_tests/XXXArrayLiteralElementFailsCompiled.test` |
| 790 | G | `e0b8983dbc` | `ProjectFortress/compiler_tests/DuplicateExtendsEntry.test` |
| 396 | G | `e0b8983dbc` | `ProjectFortress/compiler_tests/TupleLocalVarCompiled.test` |
| 413 | G | `e0b8983dbc` | `ProjectFortress/compiler_tests/NatBoundDisp.test` (and `TypeBoundDisp`) |
| 889 | G | `e0b8983dbc` | `ProjectFortress/compiler_tests/ExtendsGenericAtTupleOfAny.test` |
| 366 | G | `e0b8983dbc` | `ProjectFortress/compiler_tests/OprParamOnlyObjectCompiled.test` |
| 808 | A | `b465ba04ab` | `ProjectFortress/tests/Array2ShiftedSlice.fss` |
| 607 | A | `b465ba04ab` | `ProjectFortress/tests/StringPieces.fss` |
| 603 | A | `b465ba04ab` | `ProjectFortress/tests/RangeDeclarations.fss` |
| 109 | A | `b465ba04ab` | `ProjectFortress/tests/VectorMatrixCastsWalk.fss` |
| 824 | A | `b465ba04ab` | `ProjectFortress/tests/PureListStridedSubscriptObjectsWalk.fss` |
| 355 | A | `b465ba04ab` | `ProjectFortress/one_library_tests/OneLibraryPureListImport.test` |
| 674 | A | `b465ba04ab` | none: a comment, its advice now `self.bounds.narrowToRange(r)` |
| 932 | A | `b465ba04ab` | `ProjectFortress/tests/NativeArraySubscriptBoundsWalk.fss` with its `.test` |
| 27 | P | `e3623bfec0` | `ProjectFortress/tests/DimWithoutDefaultWalk.fss` |
| 128 | P | `e3623bfec0` | `ProjectFortress/tests/ObjectExprGetterInBlockWalk.fss` |
| 127 | P | `e3623bfec0` | `ProjectFortress/tests/ObjectExprFieldNamesWalk.fss` |
| 1118 | P | `e3623bfec0` | `ProjectFortress/tests/UndeclaredChainOperatorWalk.fss` with its `.test` |
| 702 | P | `e3623bfec0` | none by the tool's rule, since the test is a unit test outside the test folders: `ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsTempDirJUTest.java`, named in the close's note |
| 1116 | P | `e3623bfec0` | none: a build file's edit (`build.xml`'s `testUntil` and `testCruiseControl`) |

Row 368 stays open, rewritten (above). `ledger.py landing-check 44f8a2e307789f27f4b82be850d6521a29d548be` prints 'no finding'.

## FACTS entries

Written with `record.py apply`, each from its rung's record.md, in its rung's commit:

- K (`bdee2a4c65`): F-412 and F-413 added under "The checker and the one library"; F-282, F-288, F-294, F-297, F-374 and F-380 rewritten to the words record.md gives. F-380's words say that a `try` without a `finally` clause takes the default and name row 1156; F-413 points to SKEPTIC.md, "Findings and fixes", for the skeptic's `tupleJoin` cases.
- G (`e0b8983dbc`): F-414 added under "Landed semantics"; F-39, F-129, F-268, F-315 and F-106 rewritten. F-268 names the nested element's crash, row 1158, which the skeptic measured.
- A (`b465ba04ab`): F-415 added under "The library's arrays and algebra"; F-279, F-83, F-286, F-82, F-152, F-264, F-285 and F-225 rewritten.
- P (`e3623bfec0`): F-416 added under "Landed semantics"; F-403 rewritten in the skeptic's corrected words (refused at load under walk, statically on the compiled path). F-416 points to SKEPTIC.md, "Fixes and corrections", for the `inTrait` save and the `forBlock` test.

`record.py check --base 2ca2b48be2` prints '0 failures'.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung K, `rung-checker-small-defects` (`bdee2a4c65`)

- `170010fb1b`, a defect: `tupleJoin` had no `SAtomicExpr` or `STryAtomicExpr` case (`Functionals.scala:1405-1406` on the worker's head), so an untyped tuple binding of an atomic expression of numeral tuples was refused where `atomic do ... end` binds. Fixed, with new cases in `NumeralTupleBranchesUntypedCompiled` and `TryAtomicExprNumeralArms`.
- `cf440893a7`, a correction: a home for the try-finally typing the skeptic's programs measured, `compiler_tests/XXXTryFinallyValueCompiled`, now row 1156.
- `0d5bdd3bf6`, a correction of record.md: finding 4, the FACTS lines and F-380's words name `tupleJoin`'s atomic cases, and the Ledger section holds row 1156.
- No contested ruling. The gather's work: row 1156 added (the skeptic's leftForGather item), its placeholder replaced in REPORT.md and SKEPTIC.md.

### Rung G, `rung-codegen-runtime-small-defects` (`e0b8983dbc`)

- `9d7a51457a`, a correction: the nested tuple or arrow element of an `extends` static argument still crashes the code generator (`CodeGen.java:6758`, `:6787`), on old and new code alike; recorded as row 1158 with `compiler_tests/XXXExtendsGenericAtNestedTuple`. REPORT.md's problem line cited one triage line for all six rows.
- `6961743cd2`, a correction: record.md's words for F-268 kept the crash that stays.
- `5f4ef5ece2`, a correction: the five programs that moved to the one library in `explorations/compile-ladder/gate/suite-compiled.tsv` (`:57`, `:71`, `:74`, `:180`, `:206`) pass under the one library on the base too; REPORT.md and record.md say so.
- No contested ruling. The gather's corrections (step 3), from REPORT.md section 8: the preamble's list of what is not built named "\KWD{opr} static parameters in compiled code", which no longer holds of the forms measured; it now reads "under the interpreter, an \KWD{opr} static parameter that names an operator method of its own object" (`Specification/fortress/preamble.tex:101-103`), as row 1157 and `tests/XXXOprParamMethodWalk.fss` show. Appendix I's Effect of "The features not yet supported" now names row 1157 (`Specification/appendices/changes.tex:6600-6603`).

### Rung A, `rung-library-arrays-strings` (`b465ba04ab`)

- `aa679d2168`, a correction: REPORT.md's problem line cited `slice-5.md:39, :71, :72` for all eight rows; each row's own triage line is now cited.
- No defect of the change and no contested ruling. The gather's work: row 1159 added, row 837 rewritten with its note.

### Rung P, `rung-front-end-build` (`e3623bfec0`)

- `c7ae20e5f7`, a correction: the `forBlock` restore of `inBlock` (`SyntaxChecker.java:347-352`) had no test that reaches it; `compiler_tests/XXXLocalFnModifierAfterNestedBlock` now gates it.
- `589c756fb6`, a defect: `forObjectExpr` left `inTrait` set, so an object expression in a trait's method had its `var` field refused as a trait's; fixed (`SyntaxChecker.java:170-181`), with `tests/ObjectExprVarFieldInTraitWalk.fss`.
- `f78a1c1078`, a correction of record.md: F-403's words said walk and the compiled path both refuse at load; the compiled path refuses statically. The record now names the trait case and the new tests.
- No contested ruling. The gather's work: row 1160 added.

### Sentences of the specification

K removed the sentences its change made false (`changes.tex`, the export Effect on rows 839 and 842, and the numeral clause on rows 1074 and 1075; K's REPORT.md, "Sentences of the specification made false"). G removed the row-366 clause of the features Effect; the gather corrected the preamble and named row 1157 (above). A and P: none (their REPORT.md files, sections 8 and "Sentences that my change makes false").

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md, and no rung had a repair round, so no `journal-text.py` command ran.

## Not landed

None: every rung of this batch was approved and landed.

## Handover lines

- Rung K: Rung K (climb batch 37) fixed the seven small checker defects of rows 842, 768, 839, 1074, 1075, 1043 and 1129, one commit each, test first, with Appendix I's two Effects corrected; ant testQuick green, the count and the distance unchanged at 0.
- Rung G: Climb batch 37 rung G landed rows 790, 396, 413, 889 and 366 and row 368's private half on the compiled path, each with its promoted or new compiled test; walk's crash on an opr that names its own operator method is row 1157 (`tests/XXXOprParamMethodWalk`), and `Specification/fortress/preamble.tex:105-106`'s "\KWD{opr} static parameters in compiled code" no longer holds of the forms measured. The gather has since reworded that preamble item to walk's gap and named row 1157 in Appendix I's Effect.
- Rung A: Rung A of climb batch 37 landed eight library fixes, one commit each (rows 808, 607, 603, 109, 824, 355, 674, 932), on `wip/rung-library-arrays-strings`, its code at `2aa88f5b6b` and its tests at `492acf7890`. Walk's suite, the onelibrary track and both stages are clean: count and distance 0, the same as climb batch 36b's gate. No program joins the compiled suite's list. It recorded one new defect that row 355's fix uncovered, PureList's api's missing subscripts (row 1159, `XXXOneLibraryPureListRangeSubscript`). Open for the curator: (1) row 932's test is a stop at load whose initializers catch each failure, since a plain walk test cannot catch a library `fail`, which prints `FAIL:`. Is that within X3, or does the row stay open? (2) PureList's component still stops a one-library compile at an untyped field (row 837). Should the library write that field's type, as CovariantCollection does, or wait for the checker's fix?
- Rung P: Rung P landed rows 27, 128, 127, 1118, 702 and 1116 on `wip/rung-front-end-build`, each with its test (1116 a build-file edit, no test), and a fix in passing of the syntax check after a nested object expression; row 1160 records that the walk harness counts no syntax-check refusal as a refusal at load; suites, count and distance unchanged against climb batch 36b's gate.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list).

### Rung K

- Each row's fix as made: `ExportChecker.scala:811`, `:851-853`, `:893-955` (row 842), `:671-691` (row 768), `:722-734` (row 839); `Functionals.scala:1407-1410` (the skeptic's `tupleJoin` atomic cases), `:1422-1436`, `:1453-1454`, `:1474-1481`, `:1499-1502` (rows 1074, 1075, 1043); `Misc.scala:907-908` (row 1129).
- Six expected failures promoted, each to its plain name: `XXXExportFieldByGetter`, `XXXExportBoolStaticArg`, `XXXNumeralEndsUntypedTryCompiled`, `XXXNumeralTupleBranchesUntypedCompiled`, `XXXAtomicExprNumeralArms`, `XXXAtomicExprNumeralBody`; junit.sh on the base 'Tests run: 16,  Failures: 16'; the skeptic's ant testQuick 'Tests run: 1866, Failures: 0'.
- The lines of tests whose keys changed: the promoted `.test` files' keys (REPORT.md, "Points to report"), the skeptic's added cases in `ProjectFortress/compiler_tests/NumeralTupleBranchesUntypedCompiled.fss:1,20-22` and `TryAtomicExprNumeralArms.fss:1,11-13`; no asserted value changed; all revival tests.
- The stages: count '#total 0' and distance 'DISTANCE SAME   0' on the worker's head; the skeptic's count, base 1m57.698s against head 2m0.672s, tables equal; both of `eaa269f9e7`, before the skeptic's `tupleJoin` cases.
- The sentences of the specification made false: `Specification/appendices/changes.tex:4853-4856` and `:5594-5598` (`e331d24c28` on the branch).
- The open rows that cite an edited file and stay (P-180; fork X3): REPORT.md, "Points to report"; and row 1156, which cites `Misc.scala:822-826`, outside the rung's lines.
- Members edited beyond those named: `ExportChecker.scala:73-74` (the header comment), `:811` (`allAbstractsMadePublic`), `:851-853` (`handleOne` beyond its message).
- A new ledger row: 1156 (above).
- Reserved points of the section (a model line; a line of the library the checker now refuses; a team test's checked value or pinned message changed): none reached. The distance stays at 0, and every changed test is the revival's.

### Rung G

- Each row's fix as made: `NamingCzar.java:914-916` (790); `VarCodeGen.java:455-462`, `:560`, `:743` (396); `OverloadSet.java:1912-1922`, `:1941-1942` (413); `CodeGen.java:6693-6700`, `:6755-6756`, `:6784-6785`, `:6809` (889); `FortressMethodAdapter.java:262-264` (368); `MethodInstantiater.java:131-136` (366).
- Each test failing on the base and passing after, the verifier on; six expected failures promoted (`XXXDuplicateExtendsEntry`, `XXXTupleLocalVarCompiledRungC`, `XXXNatBoundDisp`, `XXXTypeBoundDisp`, `XXXExtendsGenericAtTupleOfAny`, `XXXOprParamRungS` to `DuplicateExtendsEntry`, `TupleLocalVarCompiled`, `NatBoundDisp`, `TypeBoundDisp`, `ExtendsGenericAtTupleOfAny`, `OprParamOnlyObjectCompiled`); junit.sh on the base 'Tests run: 19,  Failures: 11,  Errors: 0'.
- Row 368 not small in full: rewritten for its public-method half (G's record.md, "Ledger changes").
- The compiled tracks and the onelibrary track on `cc525a4713`: ant testQuick 'BUILD SUCCESSFUL', 1858/86/263 tests, 0 failures; ant testOneLibrary 'BUILD SUCCESSFUL', 62 tests.
- The sentences of the specification: `changes.tex`'s row-366 clause removed, the bool clause kept; `Specification/fortress/preamble.tex` not edited by the rung, corrected by the gather (above).
- The open rows that cite an edited file and stay (P-180; fork X3): REPORT.md section 9.
- Files edited beyond those named: `ProjectFortress/tests/XXXOprParamMethodWalk.fss` (row 1157's home), `explorations/compile-ladder/gate/suite-compiled.tsv` (five programs from the prelude to the one library, `:57`, `:71`, `:74`, `:180`, `:206`), and the skeptic's `ProjectFortress/compiler_tests/XXXExtendsGenericAtNestedTuple.fss` and `.test` (row 1158's home).
- Reserved points of the section (a model line; a program of the compiled tracks that changes its verdict, besides the rung's tests): none reached. The five programs moved to the one library pass there on the base too (`old-fortress.sh` with `FORTRESS_LIBRARY=one`, compile and run of each, 'PASS', exit 0; REPORT.md section 6).

### Rung A

- Each row's fix as made: `Library/FortressLibrary.fss:3083`, `:4584`, `:3129-3130`, `:2253`; `Library/FortressLibrary.fsi:2571`, `:1900`, `:1446`; `Library/FlatString.fss:115`; `Library/PureList.fss:73`; `Library/PureList.fsi:41-42`; `ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`.
- Two expected failures promoted: `tests/XXXArray2ShiftedSlice.fss` to `tests/Array2ShiftedSlice.fss`; `tests/XXXPureListStridedSubscriptObjectsWalk.fss` to `tests/PureListStridedSubscriptObjectsWalk.fss`.
- The lines of tests whose asserted value changed: `ProjectFortress/tests/StringPieces.fss:74-75` (`false` to `true`); `ProjectFortress/tests/RangeDeclarations.fss:58` (`'SimpleReversedIndexed(mapped(seq(0,2,4,6)))'` to `'mapped(6,4,2,0)'`); all revival tests, none in `a874948ac`.
- The values walk prints that changed: `seq(...).map(f).reverse.asString` is now `mapped(...)`; string `rangeContains` and `IN` past the first occurrence; a native array's out-of-bounds subscript now prints 'FAIL: Index of dimension 1 out of bounds; got 5 which is not in 0#2' and raises `FailCalled`, where it printed a Java exception.
- Walk's suite and the onelibrary track on the final tree: ant testSystem, four shards 220/233/230/230, 0 failures; ant testOneLibrary 'Tests run: 63, Failures: 0'; the count diff against `climb-batch-36b/gate/checker-count.txt` empty; distance 'DISTANCE SAME   0'.
- The open rows that cite an edited file and stay (P-180; fork X3): REPORT.md section 9, 114 rows by triage class.
- Files edited beyond those named: `ProjectFortress/tests/VectorMatrixCastsWalk.fss:89-92`, `:143-145`; `ProjectFortress/tests/NativeArraySubscriptBoundsWalk.test`; `ProjectFortress/one_library_tests/XXXOneLibraryPureListRangeSubscript.fss` and `.test` (row 1159).
- A row's test that could not take the section's form (row 932): `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:384-385`; `Library/FortressLibrary.fss:54-57`; the precedent `tests/TrivialOpenRangeAtMostStop.test`. In `PLAN.md` (below).
- Reserved points of the section (a model line; a value that walk prints changed, beyond the lines named; a demo that no longer reaches its end): none reached. The printed values that changed are the named rows' own; all 52 demos reach their end on the merged tree.

### Rung P

- Each row's fix as made: `ProjectFortress/src/com/sun/fortress/parser/OtherDecl.rats:74-90`; `parser_util/SyntaxChecker.java:170-181` (`forObjectExpr`, with the skeptic's `inTrait` save), `:347-352` (`forBlock`); `scala_src/disambiguator/ExprDisambiguator.scala:342-345`, `:509-516`; `syntax_abstractions/rats/RatsUtil.java:138-149`; `build.xml:1343`, `:1422`.
- One expected failure promoted: `tests/XXXUndeclaredChainOperatorWalk.fss` and `.test` to `tests/UndeclaredChainOperatorWalk.fss` and `.test`; new `tests/ObjectExprVarFieldInTraitWalk.fss` and `compiler_tests/XXXLocalFnModifierAfterNestedBlock.test` from the skeptic.
- The build file's filesets before and after: `build.xml:1343` (`testUntil`) and `:1422` (`testCruiseControl`), quoted in REPORT.md, "The two filesets before and after".
- Walk's suite and the compiled tracks on `589c756fb6`: ant testSystem 'BUILD SUCCESSFUL', 913 tests, 0 failures; ant testQuick 'BUILD SUCCESSFUL'; the worker's count and distance on `731c90a2bb`: diff prints nothing, 'DISTANCE SAME   0'; the skeptic's count base 1m58.551s, head 1m55.522s, tables equal.
- The sentences of the specification made false: none.
- The open rows that cite an edited file and stay (P-180; fork X3): rows 121, 177, 838, 92, 147, 167, 852, 50, 640 and 268, each with its triage class (REPORT.md, "Points to report").
- Files edited beyond those named: the generated, tracked `ProjectFortress/src/com/sun/fortress/parser/Fortress.java` and `parser/templateparser/TemplateParser.java`; `compiler_tests/XXXObjectMethodAfterObjectExpr.fss` and `.test`; `compiler_tests/XXXLocalFnModifierAfterNestedBlock.fss` and `.test`.
- Reserved point of the section, a line of the library or a team test that the parser, the syntax check or the disambiguator now refuses: none found (ant testSystem and testQuick pass on `589c756fb6`). A program that the base ran is now refused, filed below as P.reserved.1. A demo that no longer reaches its end: none, all 52 reach their end on the merged tree.

### The reserved point filed

- P.reserved.1, landed at its default (as landed): the `forBlock` restore of `inBlock` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:347-352`) refuses a modifier of a local function declared after a nested block of its block, as before any nested block: the skeptic's `SkNestedBlockLocalFn` printed 'f 3' on the base and is refused 'private cannot modify a local function, f' now (`ProjectFortress/compiler_tests/XXXLocalFnModifierAfterNestedBlock.test`). No gated test, line of the library or line of microGPT holds the form, so it is not consequential and is not in `PLAN.md`.

## Items for the curator, and where each is in `PLAN.md`

All are in `explorations/coordinator/PLAN.md`, "Off the path, parked", under the new group "Climb batch 37, listed for his review"; none holds a launch.

| Items | Entry, by its opening words |
|---|---|
| G.worker.1, G.skeptic.1, G.worker.2, G.skeptic.3 | "G.worker.1, G.skeptic.1, G.worker.2 and G.skeptic.3 of climb batch 37's rung G: after the rung the compiled path runs every `opr` form measured" |
| G.worker.3, G.skeptic.2 | "G.worker.3 and G.skeptic.2 of climb batch 37's rung G, for the skill writer" |
| A.worker.1, A.skeptic.1 | "A.worker.1 and A.skeptic.1 of climb batch 37's rung A (row 932, closed by the batch)" |
| A.worker.2 | "A.worker.2 of climb batch 37's rung A (row 837)" |
| A.worker.3 | "A.worker.3 of climb batch 37's rung A (row 1159)" |
| P.worker.1, P.skeptic.1 | "P.worker.1 and P.skeptic.1 of climb batch 37's rung P (row 1160)" |
| P.worker.2, P.skeptic.2 | "P.worker.2 and P.skeptic.2 of climb batch 37's rung P, for the skill writer (row 702, closed by the batch)" |

G.worker.2 and G.skeptic.3 asked the gather for work it has done (row 1157 named in the Effect; rows 1157 and 1158 numbered); their entry tells him so beside the preamble's rewording, which G.worker.1 and G.skeptic.1 asked about.

### The gather's own points

None.

### Not put into `PLAN.md`

None.

## Left for the coordinator and the skill writer

- The skill passages that the batch makes false, for the skill writer: `.claude/skills/fortress-repo/references/compiler.md:84` (a tuple that holds `Any` in an `extends` clause) and `:129` (the wrapper generator wraps private methods), from rung G; `build-and-caches.md:13`, `:39` and `gate.md:32` (the parser folder), from rung P; and rung A's finding 10, that a walk test asserts a library `fail` only as a stop at load, for `tests-writing.md`. The batch writes no skill text.

## Revival changes, for the skill writer

### Rung K, `rung-checker-small-defects`: the export check meets a field by a getter and compares bool and opr arguments and object parameter names; the numeral joins take a try, a case or try of tuples and an atomic expression

**The change.** The team's compiled checker's export check (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala` at `a874948ac`) met an api's field only by a component field (`equalMember`, `:790-794`), listed `BoolArg` and `OpArg` among the static arguments "ignored for now" (`:73-76`) so that no declaration over such an argument matched (`equalStaticArgs`, `:636-643`, `case _ => false`), and compared an object's value parameters by their modifiers and types, not their names (`equalParams`, `:651-661`). The tree now meets a field that is not `hidden` by a getter of its name and type, and a `settable` or `var` one by a getter and a setter (`compiler_tests/ExportFieldByGetter`, `ExportFieldByGetterRead`, `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly`); matches two `bool` arguments of one value or name and two `opr` arguments of one operator (`ExportBoolStaticArg`, `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`); and refuses an object whose value parameters are named otherwise, or in another order, than its api's (`XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`). The reason: `Specification/basic/components/source-code.tex`, "Export Statements": "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration, depending on whether the field is declared to be hidden and/or settable by the exported declaration"; a declaration over a `bool` static argument is satisfied by one "that is the same"; an object's value parameters name its fields, and a compiled client's `Np(3).a` against a component's `Np(z)` died with `NoSuchMethodError`. The team's checker also threw 'head of empty list' on an array literal whose every element failed (`impls/Misc.scala:876` at `a874948ac`); the tree reports each element's own error (`XXXArrayLiteralElementFailsCompiled`).

**Provenance.** Climb batch 37, rung K: rows 842, 768, 839 and 1129 by fork K1 and K2's defaults of `explorations/coordinator/CLIMB-BATCH-37.md`, "Forks the batch takes", within P-180; the numeral joins (rows 1074, 1075, 1043) extend the revival's own joins of P-173 and differ from no team source.

### Rung G, `rung-codegen-runtime-small-defects`: a repeated extends entry, a tuple-typed local var, a bound dispatch arm, Any inside an extends tuple, private methods skipped by the wrapper generator, an all-opr object

#### The change

- The team's code generator wrote one JVM interface per `extends` entry (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:887-914` on the base), so an object listing one trait twice died at class load; the tree writes each once, at its first place (`compiler_tests/DuplicateExtendsEntry`). Reason: `traits.tex`, "Trait Declarations", reads the clause as a set of trait references, and walk runs such a program.
- The team's code generator cast a tuple-typed mutable local's value to its element descriptors (`VarCodeGen.java:550`, `:733` on the base), a 'ClassFormatError' at load; the tree casts to the boxed tuple class (`compiler_tests/TupleLocalVarCompiled`). Reason: `variables.tex`, "Local Variable Declarations"; the measured failure.
- The team's dispatcher stopped the compile on a sized bound and named the wrong RTTI factory for a type-instance bound (`OverloadSet.java:1904-1941` on the base); the tree dispatches both (`compiler_tests/NatBoundDisp`, `TypeBoundDisp`). Reason: `overloading.tex`, "Applicability to Named Functional Calls"; walk runs both.
- The team's code generator crashed on `Any` inside a tuple or an arrow static argument of an `extends` clause (`CodeGen.java:6748`, `:6775` on the base); the tree emits it (`compiler_tests/ExtendsGenericAtTupleOfAny`). The skill's `compiler.md`, "What the compiled path cannot compile yet", says "With a tuple that holds `Any` there, the code generator crashes"; no longer so.
- The team's wrapper generator wrapped private methods and refused an import for a private method's unmapped type (`FortressMethodAdapter.java:257-272` on the base); the tree skips private methods (`compiler_tests/NativeHelperPrivateUnmappedCompiled`). The skill's `compiler.md`, "Natives", says "The wrapper generator wraps every method of a class that it is given, the private methods too" and asks for a mappable signature "also a private method"; now true of public methods only. Reason: no wrapper can call another class's private method.
- The team's run time called a factory that an all-opr instance's RTTI class lacks (`MethodInstantiater.java:129-132` on the base); the tree reads its singleton, so `Op[\+\]()` prints `Op[\+\]` and an opr that names an operator method runs it (`compiler_tests/OprParamOnlyObjectCompiled`). Reason: `trait-parameters.tex`, "Operator Parameters"; walk prints `Op[\+\]`. Walk still dies on the operator-method form (`tests/XXXOprParamMethodWalk.fss`).

#### Provenance

Rows 790, 396, 413, 889, 368 (its private half) and 366, by fork G1 of the batch record (`explorations/coordinator/CLIMB-BATCH-37.md:487-502`, "G1. The code generator's six") and P-180; climb batch 37, rung G.

### Rung A, `rung-library-arrays-strings`: the library's shifted Array2 slice, rangeContains, the mapped sequential reverse, Matrix's pmul, PureList's subscript and api header, and native arrays' bounds

**The change.**

- The team's `Library/FortressLibrary.fss` (`a874948ac`, `SubArray2.subarray`, `:2468` there) computed a slice of a slice from the output's base, `index(on0 - bo0, on1 - bo1)`. The tree computes it from the slice's own base, `index(on0 - b0, on1 - b1)` (`Library/FortressLibrary.fss:3083`). Test: `tests/Array2ShiftedSlice.fss`. The reason: `__SimpleSubArray1.subarray` subtracts its own base (`:2763`), and the team's form read the wrong elements of a shifted `Array2`, 23 where 12 is `s[1,2]`.
- The team's `Library/FlatString.fss:115` answered `rangeContains` by the first occurrence, `self.javaIndexOf(c) ∈ self.bounds[r]`. The tree answers by any occurrence in the range (same line). Test: `tests/StringPieces.fss:74-77`. The reason: Generator's `IN` contract (`Library/FortressLibrary.fsi:928-930`); the team's answered `false` for `"abca".rangeContains(3#1, 'a')`.
- The revival's `SimpleMappedSeqIndexed` (`Library/FortressLibrary.fss`, added in `631fb867e3`; `a874948ac` has no such object) took `Indexed`'s `reverse`. The tree's declares a mapped reverse (`:4584`, `.fsi:2571`). Test: `tests/RangeDeclarations.fss:58-61`. The reason: its parallel twin, through `MappedGenerator`, answers `mapped(6,4,2,0)` (`:4012`).
- The team's `trait Matrix` declared no elementwise product, where `Vector` declares `pmul`. The tree's `Matrix` declares `pmul` (`Library/FortressLibrary.fss:3129-3130`, `.fsi:1900`). Test: `tests/VectorMatrixCastsWalk.fss:89-92`. The reason: the library has the form for one sibling trait and lacked it for the other; under walk the call stopped, 'Cannot find definition for method pmul given receiver __DefaultMatrix[\ZZ32,2,2\]'.
- The team's `Library/PureList.fss` (`:72` at `a874948ac`) built a strided subscript with an unwritten comprehension. The tree writes `[\E\]` (`Library/PureList.fss:73`). Test: `tests/PureListStridedSubscriptObjectsWalk.fss`. The reason: walk took the elements' run-time types, 'RHS expression type PureList[\Circle\] is not assignable to LHS type List[\Shape\]'.
- The team's `Library/PureList.fsi:41` declared `List[\E\] extends { Equality[\E\], ZeroIndexed[\E\] }` and a `zip` that no component declares. The tree's api declares the component's header and no `zip`. Test: `one_library_tests/OneLibraryPureListImport.test`. The reason: the checker refused the team's, 'The static argument E does not satisfy the corresponding bound Equality[\E\]'.
- The team's api comment on `Indexed`'s range subscript advised `(bounds())[r]`, which reads `r` as positions. The tree's advises `self.bounds.narrowToRange(r)` (`Library/FortressLibrary.fsi:1446`, `.fss:2253`). The reason: `(5#3)[5#2]` stops walk, while `narrowToRange` takes indices (`tests/RangeSubscriptPositions.fss`).
- The team's `ProjectFortress/LibraryBuiltin/NativeArray.fss` subscripted its three arrays at the raw index, so walk ended with Java's `ArrayIndexOutOfBoundsException`, 'Index 5 out of bounds for length 2'. The tree's subscript through `offset` (`:17`, `:19`, `:29`, `:39`) and raise `FailCalled`. Test: `tests/NativeArraySubscriptBoundsWalk.fss`. The reason: the api's `Array1` subscript checks its bounds in `offset` (`Library/FortressLibrary.fsi:1714-1716`), as the subscripts that these objects override do (`Library/FortressLibrary.fss:2384`, `:2457`).

**Provenance.** Gap ledger rows 808, 607, 603, 109, 824, 355, 674 and 932, each classed small by the batch's triage, built by fork A1 of climb batch 37 (rangeContains by any index of the range; the three native arrays through `offset`; `Matrix`'s `pmul` dotted, with no overload, by P-27), under P-180; climb batch 37, rung A.

### Rung P, `rung-front-end-build`: a dim without its default, an object expression's own members, an undeclared chain operator refused at load, the parser folder deleted, and the build's two sweeps

**The change.** The team's parser refused a `dim` declaration without its `default` clause, 'null is not a valid unit name.' (`ProjectFortress/src/com/sun/fortress/parser/OtherDecl.rats:74-83` on the team's tree), though its grammar makes the clause optional (`Specification/advanced/defining-dimensions.tex:25`); the tree now parses it with no default unit (`tests/DimWithoutDefaultWalk.fss`). The team's syntax check refused a getter of an object expression at the end of a `do` block as a local function, 'getter cannot modify a local function' (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:170-174,340-344` on the team's tree), and lost the enclosing object after a nested object expression; the team's disambiguator took an object expression's fields for top-level variables, 'Top-level variable data is already declared.' (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:308-313,329-348`). The tree now checks and names an object expression's members as the object's, also in a trait's method (`tests/ObjectExprGetterInBlockWalk.fss`, `tests/ObjectExprVarFieldInTraitWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`, `compiler_tests/XXXObjectMethodAfterObjectExpr.test`), as `Specification/basic/expressions/object.tex`, "Object Expressions", makes the members the object's own. Walk loaded a program that applies an undeclared operator as a link of a chain and stopped at the call with an internal error, '** bug! Expect all oprefs to be top level APPROX'; it now refuses it at load, 'Operator APPROX is not defined.', as the compiled path does (`tests/UndeclaredChainOperatorWalk.fss`), a name not in scope being a static error (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations"). The team's grammar runs left a 5.8 MB parser folder in the temporary directory at every run (`ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsUtil.java:138-145`); the tree deletes it when the JVM exits (`syntax_abstractions/rats/RatsTempDirJUTest.java`), since the folders once filled the disk allowance.

**Provenance.** Ledger rows 27, 128, 127, 1118 and 702, each classed small in the triage of climb batch 37's plan (`compile-ladder/plan-37/triage/slice-1.md`, `slice-2.md`, `slice-3.md`); the defaults of fork P1 of `explorations/coordinator/CLIMB-BATCH-37.md`, "Forks the batch takes", within P-180; climb batch 37, rung P.
