<!-- The gather's record of climb batch 40, run 1 of explorations/coordinator/CLIMB-BATCH-40.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, and each rung's revival change for the skill writer. -->

# Climb batch 40: the gather's record

Run 1 of `explorations/coordinator/CLIMB-BATCH-40.md`, rungs F, R, Y and M, each cut from `206b7614a0` on `main`. The gather started from `8c2cc0fa8b` (`main` after the base: the coordinator's record commits on P-30, P-87 and the boot note); the coordinator committed `44b3265082` (P-30's history) on `main` before the first rung's commit. Nothing is merged and each branch stays as it is. One launch of the gather worked the batch. Of the rungs' other roles, rung F's worker and rung R's worker each worked their rung in two launches (each `REPORT.md`, its opening), and rung Y's worker in one; each skeptic and rung M's judge in one (their files); rung M's report names no second launch. Every rung was approved; rung M's skeptic's one contested fix, `c6e938ed7d`, was upheld by its judge (`rung-model-vocabularies-checker/JUDGE.md`).

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| F | `rung-compiled-generic-functional` | `cd50c9b390` | `e0d4ff0e5e` |
| Y | `rung-library-loaders-comprehension` | `ea04904035` | `8b04e74170` |
| R | `rung-runtime-tuple-names` | `ce9dabffc6` | `3a681df653` |
| M | `rung-model-vocabularies-checker` | `3d80c4dffd` | `d093e0bbef` |

Then `f428b23f37`, "Close the rows climb batch 40 fixed", and this record's commit, which also re-maps two FACTS entries' citations (step 7 of the gather's brief; `FACTS-history.md` names the hunks read) and restores two blank lines that the gather's insertions in `PLAN.md` dropped.

## The rungs applied, in order

F, Y, R, M. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff 206b7614a0...<branch>` per branch before anything was applied, no file of the code, the library or the tests is shared; one file is shared, by all four rungs, and the lowest line each edits there decides:

| File | F | R | Y | M |
|---|---|---|---|---|
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 103 (after 102) | 210 (after 209) | 140 (after 139) | 391 (after 390) |

So Y goes before R, against the manifest's F, R, Y, M; F stays first and M last. No pair is ordered both ways and no cycle arises.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`, and each rung's files on `main` after its apply equal its branch head's (`git diff --cached <branch> -- <its files>` empty) but `suite-compiled.tsv`, which holds the earlier rungs' lines beside its own. Rung M's one code file, `ProjectFortress/src/com/sun/fortress/nodes_util/ExprFactory.java`, was applied to the work tree, unstaged, before rung R's commit, so that one build served the merged code; rung M's patch was then applied with that file excluded and the file staged, equal to M's branch head (`git diff --quiet wip/rung-model-vocabularies-checker -- .../ExprFactory.java`).

## The lines that another rung's hunks moved

- `explorations/compile-ladder/gate/suite-compiled.tsv`: F's `tests/GenericFunctionalMethodWalk.fss` and `tests/GenericTraitGenericFunctionalMethodWalk.fss` stay at `:103` and `:119`; F's `tests/overloadTest6.fss` is at `:372` (`:364` on F's branch, which F's `REPORT.md` and `SKEPTIC.md` cite). Y's six are at `:142`, `:245`, `:248`, `:307`, `:346` and `:385` (`:140`, `:241`, `:244`, `:302`, `:341`, `:379` on Y's branch); R's three at `:213`, `:222` and `:279` (`:210`, `:219`, `:274`); M's `tests/whileTest.fss` at `:403` (`:391`, which M's `REPORT.md` cites).
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`: rung R's files and rows cite the base's lines, `:7586` and `:7605` (`generateTupleTypeReference` and `generateArrowTypeReference`, the RTTI factory's class) and `:7235-7241` (the `lazyInit` handler's `eep`); after rung F's hunks they are at `:7782`, `:7801` and `:7431-7437`. Rung F's own citations are of its branch, equal to `main`'s file.
- `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`: rung R's `:2796-2804` (`generateClosureTableOwner` of the method dispatch) is at `:2818-2826` after F's hunks; the gather's entries in `PLAN.md` cite the merged lines.
- `Library/FortressLibrary.fsi`: rung M's and its judge's citations of the library's sized `DOT` and number-by-array products, `:1825-1840` and `:1953-1963` (and the judge's `:1825-1842`, `:1947-1963`, `:2595-2596`, `:2699-2701`), are of the base's api; after rung Y's two lines at `:1790-1791` each is two lines lower (`:1827-1842`, `:1955-1965`). F-479 cites the merged lines since this record's commit.
- `Library/FortressLibrary.fss`: F-451's `:2809`, `Vector`'s `scale`, is at `:2811` after Y's two lines, re-mapped in this record's commit.
- The rungs' REPORT.md, SKEPTIC.md and JUDGE.md files keep the lines of their branches, as written; this record, the rows the gather wrote and the gather's entries in `PLAN.md` cite the merged tree, but where a row names its commit.

## The tests on the merged tree

The build of the merged code (`ant compileAll` on the code of `d093e0bbef`, rung M's one code file applied to the work tree before rung R's commit: 'BUILD SUCCESSFUL', 'Total time: 50 seconds'; both caches folders 'started again, empty') and the library order (five compiles, `rc=0` each, the five jars in `default_repository/caches/bytecode_cache`) came first. Then each landed rung's tests, as the rung last ran them:

- Walk, one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh /home/user/fortress/tmp/gather/b40/h40` on 15 programs, each `.test` file named beside its program: F's `XXXGenericObjectFunctionalMethodStaticArgWalk`; Y's `AnyListElementTypeWalk`, `CovariantCollectionArmsWalk`, `ExportAlignedMembersWalk`, `MappedArrayReverseWalk`, `OpenParameterListComprehensionWalk`, `StringPieces`, `TraitConditionBesideGenericOperatorWalk` (with `.test`), `VectorOwnNumberScalarWalk`, `XXXGenericTraitNumberFirstOperatorWalk`, `XXXProgramVectorPlusBesideLibraryMethodWalk` (with `.test`) and the team's respelled `maybeTest` and `naturalsTest`; M's `XXXNumberTimesArrayBesideGenericVectorWalk` and `XXXTopLevelArrayPlusBesideAdditiveGroupWalk` (each with `.test`):

      # harness-one 2026-12-10T15:25:09Z; tree d093e0bbef; nproc=4; load 2.31 3.11 3.90; ...; FORTRESS_THREADS=4; cache empty
       Saw expected failure: loaded and ran, not refused at load
       OK Saw expected refusal at load
      OK (15 tests)

- `compiler_tests`, one call, each run test after the link test of its component: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh c40 ProjectFortress/compiler_tests` on F's `OverloadedFnValue`, `GenericObjectFunctionalMethodCompiled`, `GenericTraitGenericFunctionalMethodLink`, `GenericTraitGenericFunctionalMethod`, `GenericTraitFunctionalMethodOverride`, R-594's `GenericFunctionalMethodSelfSecondLink` and `XXXGenericFunctionalMethodSelfSecond`, `XXXOverloadedFnValueArities`, `OverloadedFnValueCapturedLink`, `XXXOverloadedFnValueCaptured`, `OverloadedFnValueReturnedLink`, `XXXOverloadedFnValueReturned`, and M's `XXXFunctionExpressionAppliedWhereItStands`:

      . run ProjectFortress/compiler_tests/OverloadedFnValue (455ms) PASS
      . run ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled (508ms) PASS
      . run ProjectFortress/compiler_tests/XXXGenericFunctionalMethodSelfSecond (522ms) REACHED
      Saw expected failure (Exit code != 0)
      OK (17 tests)

- `one_library_tests`, one call, `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh o40 ProjectFortress/one_library_tests OneLibraryComponents.test` and then F's two run tests, R's twelve files (each run test after its link test), Y's nine and M's `OneLibraryWhileClauseBinding.test`:

      . run ProjectFortress/one_library_tests/OneLibraryRunTupleIndexedArrays (2200ms) PASS
      . run ProjectFortress/one_library_tests/OneLibraryFileRead (1795ms) PASS
      . run ProjectFortress/one_library_tests/OneLibraryWhileClauseBinding (1469ms) PASS
      OK (50 tests)

  An earlier call of the same corpus on the same code, before rung R's commit, ran `OneLibraryComponents.test`, `OneLibraryListComprehensionLink.test` and `OneLibraryListComprehension.test` with the two cases that rung Y's skeptic left for the gather (below): '. run ProjectFortress/one_library_tests/OneLibraryListComprehension (2434ms) PASS', 'OK (17 tests)'.
- Rung F's unit-test class: `ant testOnly -DtestPattern=ClosureTableOrderJUTest`: '[junit] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0', 'BUILD SUCCESSFUL', both caches 'kept'.

Every expected failure of the batch stays an expected failure on the merged tree. No whole track ran: the gate's `testFast` and `testSystem` run them on this code. The checker count and the distance were rungs Y's and M's (each 'DISTANCE SAME   0', the count's table equal to climb batch 39d's gate's: Y's `REPORT.md`, section 8; M's `REPORT.md`, "The stages"); the gather runs neither.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (rung Y edits the interpreter's library and rung M the node factory, which both paths' desugaring calls): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/b40/demos` from the tree's root, from 15:19 to 15:43 UTC on the merged code (the code of `d093e0bbef`, built and in the work tree before rung R's commit; the later commits add tests and records only), while the merged tree's tests and the specification's build ran beside it:

      demos: 52 run, 52 reached their end
      EXIT=0

  `Generator2Demo` reached its end on this run, 'max sum of subs of x filtered by flat4 and ascending = 6' (R-986 stops it on some of its random data). The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

The specification, built once on `main`'s text after its last edit, rung R's commit `3a681df653` (rung M's commit and the later ones edit nothing under `Specification/`), as `cd Specification/fortress && ./ant genSource && ./ant tex`: 'BUILD SUCCESSFUL' twice ('Total time: 38 seconds', 'Total time: 43 seconds'), and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0. The PDF is copied for the commit stage as `tmp/gather/fortress-batch-40.pdf`; the build's files were removed (`git clean -fXq -- Specification`).

## Rows opened

| Row | Rung | Section | Claim |
|---|---|---|---|
| 1420 | F | 5 | compiled, an overloaded function as a value that no call's arrow-typed parameter takes stops the code generator where its declarations differ in arity or one is generic or varargs, as `f = gg` and `p: String -> () = println` (`compiler_tests/XXXOverloadedFnValueArities.test`) |
| 1421 | F (skeptic) | 5 | compiled, an overloaded function as a value held in a local that a function expression captures, or in a top-level variable, dies at run time, 'Unable to read serialized data for Intersection??' (`compiler_tests/XXXOverloadedFnValueCaptured.test`) |
| 1422 | F (skeptic) | 5 | compiled, an overloaded function returned at a declared arrow type dies where its result is called, 'IncompatibleClassChangeError' (`compiler_tests/XXXOverloadedFnValueReturned.test`) |
| 1423 | F (skeptic) | 4 | under walk, a call of a generic object's own generic functional method that writes the method's static argument stops, 'No matches for instantiation of overloaded function', where the compiled path gives 3 (`tests/XXXGenericObjectFunctionalMethodStaticArgWalk.fss`) |
| 1424 | Y | 4 | walk's load check refuses a valid pair of two generic traits' functional methods, a trait's `opr +(other: T, self)` beside `AdditiveGroup`'s `opr +(self, other: T)` (`tests/XXXGenericTraitNumberFirstOperatorWalk.fss`) |
| 1425 | Y (skeptic) | 4 | under walk, a program's top-level function more specific than a library trait's functional method of its name loads, and a call runs the method; the compiled run takes the program's body (`tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss`) |
| 1426 | R | 12 | on the compiled path an exception inside an RTTI's `lazyInit` reaches the program as 'IllegalMonitorStateException', its class and message lost, the handler's `InstantiatingClassloader.eep` loading a second class loader (reproducer `none`) |
| 1427 | M | 4 | walk loads a program's top-level operator over two arrays without sizes beside the library's `AdditiveGroup` `+` or `MultiplicativeRing` `TIMES`, a pair the Meet Rule refuses (`tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`) |
| 1428 | M | 2 | the compiled checker refuses a function expression whose parameter has no written type applied where it stands, `(fn x => x + 1)(3)`, 'Could not determine all parameter types of function expression.' (`compiler_tests/XXXFunctionExpressionAppliedWhereItStands.test`) |
| 1429 | M (skeptic) | 4 | walk loads a number-by-array product at `RR64` beside one generic in the element type over vectors, which the Meet Rule and the checker refuse (`tests/XXXNumberTimesArrayBesideGenericVectorWalk.fss`) |

Each was added with `ledger.py add` from its rung's `record.md`, in the section its record named, its placeholder (`NEW-F-1` to `NEW-F-4`, `NEW-Y-1` and `NEW-Y-2`, `NEW-R-1`, `NEW-M-1` to `NEW-M-3`, in that order) replaced by its number in the rows that cite each other (R-1009, R-1342, R-1300, R-918), the rung's REPORT.md and SKEPTIC.md, and Appendix I's departure sentence (`row~1420`, `Specification/appendices/changes.tex:5032` on `main`, `:5031` on F's branch), before the rung's commit; no test or code file cited a placeholder. Each new row that stays open has its clause on phase 4's list "Beside the steps" in `PLAN.md`: R-1420, R-1421, R-1422 and R-1426 on its "The code generator:" line (`PLAN.md:88`), R-1423, R-1424, R-1425, R-1427 and R-1429 on its "Walk:" line (`:87`), R-1428 on its "The checker:" line (`:86`).

## Rows rewritten

- R-996 (F): its whole new line, the closure-table fields given one order by name, line and column (`ClosureTableOrderJUTest`), the bridges within a name and a generic function class's locals left to run 2's rung D.
- R-594 (F): run once after R-1402's fix and still dying, 'NoSuchMethodError'; its notes cut back to what holds.
- R-1009 (F): its sentence on R-448 made false by R-448's close; the code generator's refusal named as R-1420 (rung F's skeptic's `leftForGather`).
- R-1342 (Y): the `Vector` half in part, `v + one` and `v - one` sized; the number-first two and `MIN` and `MAX` left, its reproducer the split expected failure `XXXSizedVectorNumberFirstMinMaxChecked`.
- R-1356 (Y): traced, eighteen casting sites, as its skeptic corrected the count (Y's skeptic's `leftForGather`).
- R-747 (Y): `maybeTest.fss:36`, the loop over a `Nothing` that R-1419's respelling leaves, a new site.
- R-339 (Y): a new case, a `for` over the default seq, its expected failure `XXXOneLibraryLoopOverDefaultSeq`.
- R-1300 and R-1354 (R): traced, not small for the rung, each with its cause for run 2's rung D.
- R-773 and R-1380 (R): each with the case met behind R-1279 and its new gated expected failure (`XXXOneLibraryRunListOfPairsEquality`, `XXXOneLibraryRunPairWithNumeralsEquality`).
- R-918 and R-1346 (M): R-918's mirror case (a top-level `+` over unsized arrays beside `AdditiveGroup`'s), R-1346's case outside a generic function.
- R-1387 was retired in the work tree by the coordinator, at the curator's answer to review-queue item 539, while the gather folded rung M; the gather's staging of the ledger swept that edit into rung M's commit `d093e0bbef` (gather.1, below).

## Rows closed

Each by its rung's commit on `main` and its test, which passed on the merged tree above (`f428b23f37`):

- F, `e0d4ff0e5e`: R-448, `compiler_tests/OverloadedFnValue.test` (promoted from `XXXOverloadedFnValue`, its forked argument's case by the skeptic's `ed0427786b`); R-1402, `GenericObjectFunctionalMethodCompiled.test`; R-564, `GenericTraitGenericFunctionalMethod.test`; R-565, `GenericTraitFunctionalMethodOverride.test` (each promoted).
- Y, `8b04e74170`: R-1172, `one_library_tests/OneLibraryFileRead.test`; R-1352, `OneLibraryListComprehension.test` (promoted); R-1383, `OneLibraryMappedArrayReverse.test` (a defect of the declarations that no program observes); R-1377, `tests/AnyListElementTypeWalk.fss`; R-1397, `tests/ExportAlignedMembersWalk.fss`; R-1398, `tests/StringPieces.fss`; R-1419, `tests/maybeTest.fss`; R-96, `tests/CovariantCollectionArmsWalk.fss`, by R-1352's singletons (Y.worker.5, Y.skeptic.5); R-825 (`CONTESTED`, settled by R-1352's singletons at the comprehension's static argument), `tests/OpenParameterListComprehensionWalk.fss` (Y.worker.4, Y.skeptic.4).
- R, `3a681df653`: R-1279, `one_library_tests/OneLibraryRunTupleIndexedArrays.test`; R-1371, `OneLibraryRunOpenedSizeTupleElement.test`; R-1388, `ObjectIlkAtTraitOneLibrary.test`; R-1368, `OneLibraryRunTupleElementsThroughGenericTrait.test` (each of the last three promoted).
- M, `d093e0bbef`: R-1401, `one_library_tests/OneLibraryWhileClauseBinding.test`.

Not closed: R-594 (F's, still failing), R-996 (its two orders left), R-1342 and R-1356 (Y's, not small), R-1300 and R-1354 (R's, for run 2's rung D). `ledger.py landing-check 206b7614a00eda3855f76a554ee2e4f5017610d1` printed 'no finding' after the closes.

## FACTS entries

- F (`e0d4ff0e5e`): F-473 ("A compiled reference to an overloaded function as a value, where a call's parameter of arrow type receives it, runs ..."), its forked argument the skeptic's form, its detail naming F's `SKEPTIC.md`, "The fix, the trim, the corrections"; F-474 ("A generic functional method of a generic trait or object compiles as a template ..."); F-444 and F-354 rewritten in F's record's words. F-399, F-455 and F-232 hold no sentence that the rung makes false (F's record).
- Y (`8b04e74170`): F-475 ("A program that imports `File` compiles, links and runs under the one library ..."); F-476 ("A comprehension makes each element's singleton at its own static argument `T` ..."); F-450, F-443, F-119 (its title too), F-264, F-143 and F-290 rewritten in Y's record's words as its skeptic corrected them.
- R (`3a681df653`): F-477 ("The compiled run time names a static argument that it forms from a run-time descriptor as the code generator names the type ..."); F-443, F-456, F-344, F-123 and F-378 rewritten in R's record's words. F-136 and F-268 hold no sentence that the rung makes false.
- M (`d093e0bbef`): F-478 ("An operator over two arrays whose types carry no size breaks the Meet Rule ..."); F-479 ("Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type."), the skeptic's fix's form, its detail naming M's `REPORT.md`, "The skeptic's fix", `SKEPTIC.md` and `JUDGE.md`; F-58 rewritten to M's counts on `2bf480581b`, its title made true (the vocabularies write the index bound). F-368 was rewritten in the work tree by the coordinator and swept into the same commit (gather.1).
- The closes (`f428b23f37`): F-450's sentence that named R-1172 as stopping the loaders stated as past.
- This record's commit: F-479's `Library/FortressLibrary.fsi:1825-1840`, `:1953-1963` re-mapped to `:1827-1842`, `:1955-1965`, and F-451's `Library/FortressLibrary.fss:2809` to `:2811` (step 7 of the gather's brief; `FACTS-history.md` names the hunks read).

So the record-landing list of `CLIMB-BATCH-40.md`, "For the record-landing workflow", "After run 1", is folded: F-444, F-354, F-443, F-456, F-344, F-123, F-378, F-450, F-290, F-119, F-264 and F-58 rewritten here; F-399, F-455, F-232, F-136 and F-268 hold no sentence made false.

## The corrections owed, made by the gather

- Rung F's skeptic's `leftForGather`: `row~NEW-F-1` in `Specification/appendices/changes.tex:5031` (`:5032` on `main`, after rung R's correction above it) and R-1009's new line name R-1420; `ledger.py rewrite 1009` (in `e0d4ff0e5e`).
- Rung R's sentence of the specification made false (its `REPORT.md`, section 8), which run 1 lets only rung F edit: `Specification/appendices/changes.tex:1752-1757` (`:1752-1756` at the base), "such a call of \VAR{array} at a tuple element type fails, its instance named at the class of the tuple's run-time descriptor (row~1371)", now "before 10~December 2026 such a call of \VAR{array} at a tuple element type failed, ... (row~1371)", the rung's words; the clause checked against `TupleRTTI.className()` (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/TupleRTTI.java:43-53`) and `one_library_tests/OneLibraryRunOpenedSizeTupleElement`, which passes on the merged tree (in `3a681df653`).
- Rung Y's skeptic's `leftForGather`, its first item: with rung R's names on the merged code, a list comprehension of pairs and one of functions run compiled under the one library, so both are added to `ProjectFortress/one_library_tests/OneLibraryListComprehension.fss` (`:11-19`), its comment lines and its `.test` comment widened (in `3a681df653`); on Y's branch alone both died behind R-1352 (Y's `SKEPTIC.md`, section 4, `SkComprBoth`).
- Rung Y's skeptic's `leftForGather`, its second item: R-1356's corrected line and R-1425 (its NEW-Y-2), in section 4 (in `8b04e74170`).

## Each skeptic's fixes and contested rulings

- F (approved): `ed0427786b`, a defect: a forked argument that is an overloaded function as a value died, 'Unable to read serialized data for Intersection??'; its task is typed at the parameter's arrow (`CodeGen.java:2545-2548`). `ce563eb627`, a trim (no code change). `b25ec90546`, `c51768a1e5`, `efd78b47e2`, corrections: three expected failures and their rows (R-1421, R-1422, R-1423), Appendix I's sentence narrowed to a call's parameter with its departure (R-1420), the report's and record's lines. No contested ruling.
- R (approved): `36b72cc44e`, gated expected failures for the two walls behind R-1279; `cf65bbae8a` and `96d5f4e359`, corrections to the record and report (finding 6's limit, R-773's notes, the handler's citation restored). No code changed; no contested ruling.
- Y (approved): `c0d4d8e1db`, a defect, settled: `Vector`'s `+` and `-` with a number built by `tabulate`, so a `Vector` at a program's own number type keeps working (`Library/FortressLibrary.fss:2809-2810`); `e614e9533d` and `041d4d52b0`, corrections (citations, three FACTS sentences, R-1356's count, R-1425 with its expected failure and its cold-cache note). No contested ruling.
- M (approved after ruling): `94af84d71e`, a correction (the probes committed, citations of scratch repointed, finding 8); `c6e938ed7d`, a defect, contested: the vocabularies' `DOT` and number-by-array products generic in the element type; `b39b819484` and `903d2a5c30`, corrections (R-1429 with its expected failure). The judge upheld `c6e938ed7d` (`3d80c4dffd`, `JUDGE.md`): at `RR64` alone the forms break the Meet Rule beside the library's generic sized ones (`Specification/advanced/overloading.tex:551-553`); nothing reverted.

## Files missing

None: each rung's branch holds its `REPORT.md`, `record.md` and `SKEPTIC.md` (`git cat-file -e <branch>:explorations/compile-ladder/<slug>/<file>`); rung M's also holds `JUDGE.md`. Each `record.md` is folded here and is not on `main`.

## The rungs that did not land

None: every rung of run 1 was approved, rung M after its judge's ruling.

## Points to report

All reversible; none holds the push (each `holdsPush` false). The reserved points that a landed rung reached and that change what a program does or accepts, each landed with its default, as landed, for the landing's one line:

- **F.reserved.1** (a program of the compiled tracks that changes its verdict): `tests/overloadTest6.fss`, `tests/GenericFunctionalMethodWalk.fss` and `tests/GenericTraitGenericFunctionalMethodWalk.fss` pass compiled under the one library and join the gate's list, `explorations/compile-ladder/gate/suite-compiled.tsv:103`, `:119`, `:372`. The skeptic's `run4.sh overloadTest6 one`: old 'Unable to read serialized data for AbstractIntersection??', exit 1; new 'a3 called', '3', 'pass', exit 0 (F's `SKEPTIC.md`, "The reserved point"). Default: as landed.
- **R.reserved.1** (the same kind): `tests/RatioReadAtQQWalk.fss`, `tests/StringIlkWalk.fss` and `tests/XXXListMapPairFunctionWalk.fss` pass compiled under the one library and join the list, `suite-compiled.tsv:213`, `:222`, `:279`, each failing on the old code for R-1388 or R-1279 (R's `REPORT.md`, section 7). Default: as landed.
- **Y.reserved.1** (a program of the walk suites that changes its verdict): `ProjectFortress/tests/OpenParameterListComprehensionWalk.fss:17-18`, its two `CastError` assertions respelled to the elements with R-1352's fix: old walk 'CastError', rc 1; new walk 'PASS' (Y's `SKEPTIC.md`, section 1, "Reserved points"). Default: as landed.
- **Y.reserved.2** (a program of the compiled tracks): `tests/UnwrittenComprehensionDeclaredTypeWalk.fss`, `tests/UnwrittenSequentialReductionWalk.fss`, `tests/bigEncloserCall.fss`, `tests/importBig.fss` and `tests/simpleBig.fss` pass compiled under the one library and join the list, `suite-compiled.tsv:245`, `:248`, `:307`, `:346`, `:385` (Y's `REPORT.md`, section 9); the rung showed no verdict of theirs on the base's code, and the compiled suite of 2026-11-24 stopped each at `typecheck` or `link` (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`). Default: as landed.
- **M.reserved.1** (a site of the checker that only a model line clears, consequential): `explorations/run-c4/src/MicroGptFlat.fss:27`, `:52`, `:72` and `explorations/apl/mg/MicroGptApl.fss:46`, `:48`, `+`, `-` and `×` between arrays without sizes, each needing decision D's sized types; no model line changed (M's `REPORT.md`, "Reserved points: sites that only a model line clears"). Filed for the curator with M's ask, item 103 under "Pavol's answers, in the order they are needed".
- **M.reserved.2** (a program of the compiled tracks): `tests/whileTest.fss` passes compiled under the one library, where it stopped at `typecheck`, and joins the list, `suite-compiled.tsv:403` (M's `REPORT.md`, "The interpreter's suite on the compiled path"). Default: as landed.

The rungs' other points, as their lists give them (each rung's REPORT.md and SKEPTIC.md hold the detail):

- F: each row's fix by file and member (`CodeGen.java` `declarationReceivedAt`, `declarationAt`, `overloadedValueArity`, `genParallelExprs` at `:2545-2548` (the skeptic's fix), `functionalMethodWrapper`, `receiverOfTemplate`, `tabledInWrittenOrder`; `OverloadSet.java` `getArrow`); three expected failures promoted (`XXXOverloadedFnValue`, `XXXGenericTraitGenericFunctionalMethod`, `XXXGenericTraitFunctionalMethodOverride`); R-996's test on the base under both hash modes, 'Tests run: 5,  Failures: 5' each, and its one order; Appendix I's sentence, `Specification/appendices/changes.tex:5024-5025` at the base, now `:5019-5022` on `main` (`:5018-5021` on F's branch) with its departure at `:5029-5032` (R-1420); 38 open rows cite `CodeGen.java`, 10 `OverloadSet.java`, 7 `changes.tex`, each staying (REPORT.md, section 10); R-1420, R-1421, R-1422 not small, filed whole; the files edited, none under `Library/`.
- R: each row's fix by file and member (`TupleRTTI.className()`, `ArrowRTTI.className()`, beyond the section's files, `stringOps.fortressTypeName` and `LANGUAGE_TRAITS`, `Instantiater.visitMethod` and `visitEnd`); three expected failures promoted and two tests new, two expected failures from its skeptic; R-1300 and R-1354 not small, traced for run 2's rung D (`CodeGen.java:7782`, `:7801` and `OverloadSet.java:2818-2826` on `main`); R-1426 from the trace; the sentence `changes.tex:1753-1755`, corrected by the gather (above); R-321, R-896, R-913 and R-1056 cite its files and stay (REPORT.md, section 9).
- Y: each row's fix by file and member (REPORT.md, section 1); two expected failures promoted or split (`XXXOneLibraryListComprehension`, `XXXSizedScalarExtensionVectorChecked`), the skeptic's new tests; the lines of the five respelled tests before and after (REPORT.md, sections 3 and 6); C5's vocabulary's two lines removed (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:21-22`, `.fsi:22-23` at the base), C5's quick check 7 of 7 before and after; R-1342 and R-1356 not small; the count's and the distance's tables unchanged ('DISTANCE SAME   0'); no sentence of the specification made false.
- M: R-1401's fix (`ExprFactory.java:1573-1577`, `makeWhile(Span, Expr)`), its test red on the base ('java.util.NoSuchElementException: last of empty list') and green after; each vocabulary line before and after (REPORT.md, "The vocabularies: each line before and after", and "The skeptic's fix"); F-58's sites before and after (C4 41 to 2, the APL program 52 to 3, C5 a crash to 0); the three quick checks under walk 7 of 7; the count's and the distance's tables unchanged; R-693, R-310, R-1092, R-798, R-305, R-1002, R-299, R-295 and R-286 cite its files and stay; no sentence of the specification made false; three expected failures added and `tests/whileTest.fss` joining the compiled list.

## Items for the curator, and where each is in `PLAN.md`

Each item was read against the decisions on record, FACTS, its row and the team's text before it was filed; only forks and asks are filed for him.

| Item | Kind | Where |
|---|---|---|
| M.worker.1, M.skeptic.1, with M.reserved.1 | ask: decision D's sized types for C4 and the APL program now, reading P-87's "microGPT compiles" as C5 compiling, or both stay refused at the checker | `PLAN.md`, "Pavol's answers, in the order they are needed", item 103 (`:159`) |
| Y.worker.1, Y.skeptic.1 | fork: R-1342's `MIN` and `MAX` at a `Vector`, a conditionally extended trait or left unsized | `PLAN.md`, "Off the path, parked", "Climb batch 40, listed for his review" (`:359`) |
| Y.worker.2, Y.skeptic.2 | fork: where R-1356's repair goes, eighteen sites by `tabulate`, `replica` at a sized array, or the factories (R-729) | same list (`:360`) |
| Y.worker.3, Y.skeptic.3 | fork: whether an `Indexed`'s `reverse` reverses its subscripts | same list (`:361`) |
| F.skeptic.1 | settled fix: R-1421 and R-1422, settled by `Specification/basic/functions.tex:227-235` and P-180 | work on phase 4's list, `PLAN.md:88`, "Climb batch 40's gather adds ..., from its rung F" |
| F.skeptic.2 | settled fix: R-1420, settled likewise | the same clause, `PLAN.md:88` |
| F.skeptic.3 | settled fix: R-1423, settled by `Specification/basic/overloading.tex:149-151` and P-180 | `PLAN.md:87`, "Climb batch 40's gather adds ..., from its rung F" |
| F.skeptic.4 | settled fix: R-594, settled by `Specification/basic/traits.tex:616-622` and P-180 | held already: `PLAN.md:123`, "The code generator's gaps on generic and functional methods, intersections and varargs ... 594" |
| R.worker.1, R.skeptic.1 | settled fix: R-1300's two factory owners through `Naming.stemClassToRTTIclass`, as `MethodInstantiater.rttiReference` writes them (`runtimeSystem/MethodInstantiater.java:111`, `:135`), and P-180 | held already: `PLAN.md:51`, climb batch 40b's rung D, "the code generator's R-1300" |
| R.worker.2, R.skeptic.2 | settled fix: R-1426, settled by fork D1 of `CLIMB-BATCH-40.md` and P-180 | `PLAN.md:88`, "From its rung R (same record): R-1426" |
| R.worker.3, R.skeptic.3 | settled fix: R-1354's closure-table owner, settled by P-180 | held already: `PLAN.md:101`, "From the generic-`distribute` probe ... R-1354", its traced cause appended |
| R.worker.4, R.skeptic.4 | settled fix: Appendix I's clause on row~1371 | done in `3a681df653` (the gather's step 3) |
| R.worker.5, R.skeptic.5 | settled fix: R-1056, settled by P-180 (fork X3) | held already: `PLAN.md:88`, "The code generator: R-1055, R-1056 and R-1080" |
| Y.worker.4, Y.skeptic.4 | settled fix: close R-825 | done in `f428b23f37` |
| Y.worker.5, Y.skeptic.5 | settled fix: close R-96 | done in `f428b23f37` |
| M.worker.2, M.skeptic.4 | settled fix: R-1427, settled by `Specification/advanced/overloading.tex`, "Meet Rule", and P-180 | `PLAN.md:87`, "From its rung M (same record): R-1427" |
| M.worker.3, M.skeptic.5 | settled fix: R-918's mirror case, settled by `Specification/basic/overloading.tex`, "Principles of Overloading", the compiled half with the switch-over as its row says | held already: `PLAN.md:86`, "R-918's checker half, the Meet and Return Type Rules for a unit's own declarations against the implicitly imported library's" |
| M.worker.4, M.skeptic.6 | settled fix: R-1428, settled by `Specification/basic/components/type-inference.tex` and P-180 | `PLAN.md:86`, "Climb batch 40's gather adds ..., from its rung M: R-1428" |
| M.worker.5, M.skeptic.7 | settled fix: R-1346, settled by P-180 | the same clause, `PLAN.md:86` |
| M.worker.6, M.skeptic.8 | settled fix: `explorations/apl/mg/FlatArrays2.fsi:9-15`, `:37-41`, comments that call `/`, `SQRT`, `exp` and `log` element-generic where they are declared at `RR64`; settled by plain sense, a comment states the declaration | `PLAN.md:89`, the library line of phase 4's list, "Climb batch 40's merged-diff review adds ..., from its rung M, the vocabularies' work", for the batch after climb batch 40b (put there by the merged-diff review; the gather had left it under "Left for the coordinator") |
| M.skeptic.2 | settled fix: the vocabularies' `DOT` at arrays without sizes to fail on arrays of different run-time sizes, settled by the library's ranged assignment, which fails so (`Library/FortressLibrary.fss`, `opr[r:Range[\I\]]:=(a:Indexed[\E,I\])`) | the same clause, `PLAN.md:89` (put there by the merged-diff review) |
| M.skeptic.3 | settled fix: R-1429, settled by `Specification/advanced/overloading.tex`, "Declarations with Static Parameters", and P-180 | `PLAN.md:87`, "R-1429" in rung M's clause |
| F.reserved.1, R.reserved.1, Y.reserved.1, Y.reserved.2, M.reserved.2 | reserved points, not consequential | landed with their defaults in `e0d4ff0e5e`, `3a681df653`, `8b04e74170`, `d093e0bbef`; listed above for the landing's one line |
| gather.1, gather.2, gather.3 | form | "Left for the coordinator", below |
| review.1 (the merged-diff review) | fork: whether a call that leaves unfixed a type parameter whose bound names itself is valid at an open instance or needs its static argument written, R-1432 (`CONTESTED`) | `PLAN.md`, "Off the path, parked", "Climb batch 40, listed for his review" |
| review-routed.1 (the merged-diff review) | routed: R-1430's gated compiled `XXX` test, for climb batch 41's code-generator rung | `PLAN.md:88`, "Climb batch 40's merged-diff review adds ..., R-1430" |
| review-routed.2 (the merged-diff review) | routed: `tests/CovariantCollectionArmsWalk.fss:88` respelled at its static types (R-1431), for climb batch 41's library rung | `PLAN.md:90`, "Climb batch 40's merged-diff review adds ..., review-routed.2" |

## Left for the coordinator

What `explorations/coordinator/CLIMB-BATCH-40.md`, "After the landing", leaves after this run to the coordinator's tools and lists, each due at this landing:

- **The ladder**, run again on the landed build (`explorations/compile-ladder/plan-38/probes/ladder.sh`), its count and its walls reported to the curator.
- **microGPT compiled**: C5's quick check compiled and linked on the one library and run beside its walk run, as the planner's probe ran it (`explorations/compile-ladder/plan-40/probes/recheck/notes.md`, section 1), its verdict and first wall reported; F-58's command over C4's and the APL program's components on the landed tree (rung M's counts on `2bf480581b` and on `c6e938ed7d` are in F-58 now).
- **PLAN**: `explorations/compile-ladder/plan-40/plan-change.md`, applied after the landing; then phase 4's line for run 1 (`PLAN.md:50`, which names the run's rows as its target) and "Next"; the lines that name a closed row are listed below.
- **The review queue**: fork M1 and question Q1, each at its default, and the model diff (`explorations/compile-ladder/plan-40/model-diff.md`) for the curator's sight; M's ask, filed as `PLAN.md` item 103, is fork M1's consequence for C4 and the APL program.
- **The post-batch review** of run 1.
- **The skill writer** (`CLIMB-BATCH-40.md`, "For the skill writer"): `references/compiler.md`, "What the compiled path cannot compile yet", the sentence on R-1300's 'IllegalMonitorStateException', stays until run 2's rung D, since rung R traced R-1300 and did not stop it (R-1300 and R-1426 open); the trap for a `while` clause that binds needs no passage after R-1401's fix.
- **For run 2's rung D** (`CLIMB-BATCH-40.md:621-654`): rung R's trace, which D's step 1 reads from this record, is R's `REPORT.md`, section 1, "R-1300: traced, for run 2's rung D (stays open)", and R-1300's, R-1354's and R-1426's lines; on `main` the factory owners are at `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7782` and `:7801`, the `lazyInit` handler's `eep` at `:7431-7437`, and the method dispatch's `generateClosureTableOwner` at `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2818-2826`.

The items of the kind form, the gather's own (step 4):

- **gather.1**: the coordinator's uncommitted edits of the ledger and FACTS, R-1387 retired at the curator's answer to review-queue item 539 (`explorations/fortress-gap-ledger.md:1077`; two blocks "### Row 1387" in `explorations/fortress-gap-ledger-history.md:21945`, `:21951`) and F-368 rewritten (`explorations/coordinator/FACTS.md:352`; `FACTS-history.md:17313`), were in the main tree when the gather staged those two files for rung M's commit, and they landed inside `d093e0bbef` under rung M's message. Their text is the coordinator's and stands; the commit message does not name them. The gather stages a record file whole, so it cannot separate two agents' edits of one file in one tree; the coordinator's edits of `POSITIONS.md`, `POSITIONS-history.md` and `review-queue.md`, which no stage of the gather touches, stay uncommitted in the tree.
- **gather.2**: `CLIMB-BATCH-40.md:645`, run 2's rung D's "Specification." paragraph, asks D to rewrite rung R's sentence at `Specification/appendices/changes.tex:1754-1755` (R-1371's clause); the gather made that correction in `3a681df653` by its brief's step 3 (`changes.tex:1752-1757`, above), so D's item is done and its brief can drop it.
- **gather.3**: `PLAN.md:88`, climb batch 39d's gather's clause on R-996, names "the closure-table fields written from a set of `Functional`s (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2909-2913`)" among the orders that still follow the identity hashes; rung F gave them one order (`CodeGen.java:1321`, `tabledInWrittenOrder`; `compiler/codegen/ClosureTableOrderJUTest`; R-996's new line), and R-996 stays open at the two orders left, so only that clause's first order is stale.

Settled work that the gather left here, since no line of phase 4's list held a vocabulary's work (rung M's items); the merged-diff review put it on the library line, `PLAN.md:89`, as work for the batch after climb batch 40b ("The merged-diff review's corrections", below):

- M.worker.6 and M.skeptic.8: `explorations/apl/mg/FlatArrays2.fsi:9-15` and `:37-41` call `/`, `SQRT`, `exp` and `log` element-generic, where they are declared at `RR64`; a comment edit, which moves the file's spans, for a later rung that edits the APL program's vocabulary.
- M.skeptic.2: the vocabularies' `DOT` at arrays without sizes answers the dot of a prefix, or dies with Java's `ArrayIndexOutOfBoundsException`, for two arrays of different run-time sizes (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/skeptic/SkDotMismatch.fss`, `SkDotMismatch2.fss`; F-479); a size check in the forwarding body, failing as the library's ranged assignment does, and the same for C4's own `×` and `/` between two arrays (`explorations/run-c4/src/FlatArrays.fss:25-26`), for a later rung.

Every new row of the batch has its line on phase 4's list (above); none is left here.

Defects that a landed rung's files give as read in the code with no run that shows it (`grep -n "no run shows it"` finds none; one more is marked "Read, not run"):

- Rung F's `SKEPTIC.md`, "Findings", its last paragraph: `tabledInWrittenOrder` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1321`) leaves two declarations of one name, line and column in the sets' order, and only an orphaned functional method cloned from another file's trait for an `opr` parameter (`CodeGen.java:570-603`) could be such a pair. The probe owed: a component whose trait with an `opr` parameter yields two such cloned functional methods of one name, compiled twice, under the default identity hashes and under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, its component class's closure-table fields compared.

## Handover lines

One per rung, from its `record.md`, each placeholder replaced by its row's number.

- **F.** Climb batch 40, run 1, rung F (the code generator's function values, generic functional methods and closure-table order) on `wip/rung-compiled-generic-functional`: R-448 (a value at the receiving arrow type's declaration, a library one too), R-1402 with R-564 and R-565 (a generic type's generic functional method a template over the type's parameters then its own), and R-996's closure-table order (name, line, column) fixed, test first; R-594 run once and still failing; C5's `ArrayAlgebra` compiles under the one library, exit 0, without R-448's lambda; three programs of `tests/` added to the compiled suite's list; `ant testQuick` and `ant testOneLibrary` green; Appendix I's sentence on a covered function as a value rewritten; no stage run (STAGE_BLIND); one new row (R-1420, `XXXOverloadedFnValueArities`). Its skeptic made a forked argument that is an overloaded function as a value run (`ed0427786b`, R-448's test), widened R-1420 to a generic or varargs declaration and to a typed variable, narrowed Appendix I's sentence to a call's parameter, and filed three rows with expected failures: R-1421 (a captured or top-level variable that holds an overloaded function), R-1422 (one returned at an arrow type) and R-1423 (walk, a generic object's generic functional method with its static argument written).
- **Y.** Climb batch 40, run 1, rung Y (the library's loaders, its comprehension and its own declarations) on `wip/rung-library-loaders-comprehension`: `File` and `FileSupport` pass the checker and a program that imports `File` links and runs (`OneLibraryFileRead`), a compiled list comprehension gives its elements (`OneLibraryListComprehension`, promoted), `SimpleMappedIndexed`'s `reverse` at the meet of its two getters, `v + one` and `v - one` keep a `Vector`'s size (the number-first two and `MIN`/`MAX` left, R-1342), R-1356 traced and left, five walk tests respelled; six programs join the gate's compiled list; the count 0 and the distance 0, as the last gate; `ant testSystem` (1,005), `ant testQuick` (2,420) and `ant testOneLibrary` (175) green, microGPT's three quick checks 7 of 7 under walk; R-1172, R-1352, R-1383, R-1377, R-1397, R-1398, R-1419, R-96 and R-825 to close; R-1342, R-1356, R-747 and R-339 rewritten; one new row (R-1424, `XXXGenericTraitNumberFirstOperatorWalk`). The skeptic's fix (c0d4d8e1db): `Vector`'s `+` and `-` with a number build by `tabulate`, so a `Vector` at a program's own number type plus a number answers a `Vector` (`VectorOwnNumberScalarWalk`, `OneLibraryVectorOwnNumberScalar`), where the worker's cast raised `CastError`; `ant testOneLibrary` (175) green on it and microGPT's three quick checks 7 of 7 under walk; one row from the skeptic (R-1425, `XXXProgramVectorPlusBesideLibraryMethodWalk`).
- **R.** Rung R landed R-1279 and R-1371 (a tuple static argument named `Tuple` by the run time), R-1388 (the compiled ilk `String`, `QQ`), R-1368 (an interface's element methods) and the arrow name beside R-1279; it traced R-1300 to `CodeGen.java:7586` and `:7605` (the RTTI factory's class without `$RTTIc`) and to R-1426 (the `lazyInit` handler's `eep`), and R-1354 to `OverloadSet.java:2796`, both for run 2's rung D; C5's `C5Step` stops at R-1300 at `seq(m)` and, with the two-line scratch fix of `CodeGen`, runs to its end with walk's lines.
- **M.** Climb batch 40, rung M: R-1401 fixed in the node factory (`one_library_tests/OneLibraryWhileClauseBinding`); the vocabularies of C4 and of the APL program carry the index bound and have no site of their own; C4 and the APL program now stop at `+`, `-` and `×` between arrays without sizes, which no vocabulary declaration can clear by the Meet Rule, so their next step is decision D's sized types or the curator's word on P-87 (the rung's forCurator item).

## PLAN.md and review-queue.md lines that name a closed row

Printed after `f428b23f37` by the brief's command (`N=$(git diff -U0 206b7614a0... HEAD -- explorations/fortress-gap-ledger.md | sed -n ...)`, then `grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md`), over the work tree as it stood, with the coordinator's uncommitted edit of `review-queue.md` in it. Its rows are the batch's eighteen closes and R-1387, which the coordinator retired (gather.1). Each line is left as it is, for the coordinator's pass at the landing:

- `explorations/coordinator/PLAN.md:48` (R-448, R-564, R-1172, R-1279, R-1352, R-1401, R-1402): step 2's second target, climb batch 40, names these as the walls that C5's compiled run met, in the order met.
- `PLAN.md:50` (R-448, R-564, R-565, R-1172, R-1279, R-1352, R-1368, R-1371, R-1377, R-1383, R-1388, R-1397, R-1398, R-1401, R-1402): "**Climb batch 40**, run 1", the rows the run takes.
- `PLAN.md:56` (R-1172): "The model's loaders: R-1172, `File` against `FileSupport` under the checker, with six more causes ...: climb batch 40's rung Y."
- `PLAN.md:57` (R-1279): "The other walls of a compiled run under the one library that F-443 names: R-1279, climb batch 40's rung R, and R-1300 behind it".
- `PLAN.md:87` (R-1387): the walk line, "Climb batch 39c's rung V adds: R-1387, a rank-3 array literal's horizontal elements on index 1 under walk, after his answer to review-queue item 539".
- `PLAN.md:88` (R-448, R-1368, R-1371, R-1388): the code generator line, its clauses on R-448 ("an overloaded function as a value"), R-1371 (S.skeptic.2), R-1368, and climb batch 39c's gather's R-1388.
- `PLAN.md:89` (R-1352, R-1383): the library line, climb batch 39's gather's R-1352 and climb batch 39c's gather's R-1383.
- `PLAN.md:90` (R-1377, R-1397, R-1398, R-1419): the test-edits line, review-routed items for climb batch 40's library rung.
- `PLAN.md:287` (R-825): R.skeptic.2 of climb batch 22's rung R, listed for his review, "Default: today's behaviour, asserted by `OpenParameterListComprehensionWalk.fss`. R-825 (`CONTESTED`)."
- `PLAN.md:289` (R-825): review-routed.1 of climb batch 22's merged-diff review, a citation in `OpenParameterListComprehensionWalk.fss` that "the next batch that edits that test or R-825 respells".
- `explorations/coordinator/review-queue.md:785` (R-1387): item 539, the rank-3 literal's index order, "R-1387 retired".

By bare numbers, which the command does not match: `PLAN.md:123`, phase 5's "The code generator's gaps on generic and functional methods ... 564, 565, 594, 643 and 724" (R-564 and R-565 closed; R-594 open).

## Revival changes, for the skill writer

One subsection per landed rung, its "Revival change" section from its `record.md`, word for word but each placeholder replaced by its row's number.

### Rung F (`rung-compiled-generic-functional`)

Revival change: none. The rung brings the compiled path to what the specification says and walk does (`Specification/basic/functions.tex`, "Function Applications"; `basic/traits.tex`, "Method Declarations"): an overloaded function as a value, and a generic type's generic functional method, compile and run as walk runs them, where the team's code generator crashed or died at the call; the closure tables' order is no behaviour of the language. No rule of revived Fortress differs from a team source's by this change; the case it leaves (R-1420) is a defect, recorded.

### Rung Y (`rung-library-loaders-comprehension`)

#### The change

- The team's api of `FileSupport` declared `ReadStream`'s `characters()` at `Generator[\String\]`, beside `characters(n:ZZ32):Generator[\Char\]` and under a doc comment that says characters, where the component answers `Generator[\Char\]` (`Library/FileSupport.fsi:100`, `Library/FileSupport.fss:120`, both unchanged since `a874948ac`); `File.fsi` restated `ReadStream`'s members on `FileReadStream`, in the other order of its `extends` clause; `FileSupport.fss` called the getters `eof` and `ready` with `()` at ten sites, declared `eofCheckedReadChar():ZZ32` answering a `Char`, wrote a pair of two `()` calls as a block's non-last element, and declared `SeqFileGenerator[\S\]`'s `seq` at `SequentialGenerator[\String\]`. The tree now declares `characters():Generator[\Char\]`, `FileReadStream` in `Writer.fsi`'s form, the getters read without `()`, `eofCheckedReadChar():Char`, the pair as `do ... also do ... end`, `seq` at `SequentialGenerator[\S\]`, and `abstract` on the nine bodiless api members (`one_library_tests/OneLibraryFileRead`). The reason: the compiled checker refused every program that imports `File`, 'the return type of FileReadStream->Generator[\Char\] ... should be a subtype of the return type of FileSupport.ReadStream->Generator[\String\]', and 24 errors behind it in `FileSupport`; a getter is invoked with the field access syntax only (`Specification/basic/traits.tex:556`).
- The team's `covariantCompr` gave its `Comprehension` the plain `CVSingleton(a: Any): AnyCovColl = Singleton(a)` (`Library/CovariantCollection.fss:152-156`), which walk instantiates at the element's run-time type and the checker at `Any`. The tree now gives it `fn (a: T): AnyCovColl => Singleton[\T\](a)`, a singleton at the comprehension's static argument, on both paths (`one_library_tests/OneLibraryListComprehension`, `tests/CovariantCollectionArmsWalk.fss`, `tests/OpenParameterListComprehensionWalk.fss`). The reason: compiled, the unwrapping's `upward` found no arm for an `Append[\Any,Any,Any\]` at `T = ZZ32` and raised `CastError`; under walk, values of two instantiations of one generic object had no common supertype for `APPCOV`, 'have no common supertype!'.
- The team's `MappedGenerator` declared `getter reverse(): SimpleMappedGenerator[\E,F\]`, and `SimpleMappedIndexed` inherited it beside `Indexed`'s `reverse(): Indexed[\F,I\]` (`Library/FortressLibrary.fss:4053`, `:4069-4070` at the base). The tree now has `MappedGenerator`'s `reverse` answer `MappedGenerator[\E,F\]` and `SimpleMappedIndexed` declare its own at `SimpleMappedIndexed[\E,F,I\]` (`:4055`, `:4080`; `tests/MappedArrayReverseWalk.fss`, `one_library_tests/OneLibraryMappedArrayReverse`). The reason: two inherited getters whose return types neither lie below the other, with no declaration at their meet, break the Meet Rule (`Specification/advanced/overloading.tex`, "Meet Rule"); no program observed it.
- The team's library declared no `+` or `-` between a `Vector` and a number that keeps its size. The tree now declares `opr +(self, other: T): Vector[\T,s0\]` and `opr -(self, other: T): Vector[\T,s0\]` in trait `Vector` (`Library/FortressLibrary.fsi:1790-1791`; `one_library_tests/SizedScalarExtensionVectorChecked`). The reason: the checker typed `v + one` at the unsized `Array[\T,ZZ32\]`, 'Right-hand side has type Array[\RR64,ZZ32\], but declared type is Vector[\RR64,3\].', so C5's vocabulary declared the two itself.
- The team's `maybeTest.fss:38` and `naturalsTest.fss:38` wrote `fail(x)` for `x: ZZ32` in a loop over a `Nothing`; the tree writes `fail("" || x)` (`fail[\T\](s:String):T`, `Library/FortressLibrary.fsi:37`), as it respells four of the revival's walk tests at their static types.

#### Provenance

- Fork Y1 at its default (the batch record's section 3, "Forks the batch takes", item 6): R-1172 and its six causes as probe B's prototype (`explorations/compile-ladder/plan-40/probes/loaders/loaders.patch`, its report's section 4); R-1352 by a singleton at the comprehension's `T`; R-1383 by the trait's `reverse` and the object's own at the meet; R-1342's `Vector` half as functional methods of trait `Vector`, here only the vector-first `+` and `-`; the five tests respelled. P-27, P-33, P-48, P-180. Section 3's reading that `File` and `FileSupport` stay outside the distance's fourteen.
- Forks X2 and X3; climb batch 40, run 1, rung Y.

### Rung R (`rung-runtime-tuple-names`)

The change: the team's compiler named a tuple static argument formed from a run-time descriptor `ConcreteTuple⟦…⟧` and an arrow `AbstractArrow⟦…⟧` with its domain flattened (`TupleRTTI.className()` and `ArrowRTTI.className()` at `a874948ac`, `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/TupleRTTI.java:43-49`, `ArrowRTTI.java:60-66`), and its class loader declared a method at a tuple's elements only in a class, never in an interface (`runtimeSystem/Instantiater.java:128` at `a874948ac`); the tree now names them `Tuple⟦…⟧` and `Arrow⟦D,R⟧`, the code generator's own names, and declares the element method in the interface too, so a value of a tuple or arrow type passes where its type is expected whichever side named it (`one_library_tests/OneLibraryRunTupleIndexedArrays`, `OneLibraryRunArrowIndexedArrays`, `OneLibraryRunTupleElementsThroughGenericTrait`). The reason: a tuple type is its elements' types and covariant, whatever class carries it (`Specification/basic/types-vals-vars.tex:330-334`), and the two names gave one type two classes, so casts failed where walk runs the program: on the team's names, `|ms|` of a varargs array of two matrices dies, 'ClassCastException: class NativeArray$PrimImmutableArray⟦Array⟦FRR64,Tuple⟦FZZ32,FZZ32⟧⟧,2⟧ cannot be cast to class … ReadableArray1⟦Array⟦FRR64,ConcreteTuple⟦FZZ32,FZZ32⟧⟧,0,2⟧', where walk answers 2. The compiled ilk of a string and of a `QQ` value now names the trait, `String` and `QQ`, as walk's does (`interpreter/glue/prim/ObjectPrims.java`, `tests/StringIlkWalk.fss`), where it named the object that holds the value, `FlatString` or `Ratio` (`one_library_tests/ObjectIlkAtTraitOneLibrary`); the reason is the rule that the ilk is the trait's name on both paths, no object that holds a value of a trait of the language being a type that a program prints, and the team's own `tests/StringTests.fss`, which asserts `String` for a string's ilk.

Provenance: rows R-1279, R-1371, R-1368 and R-1388, and the arrow form beside R-1279; fork R1 (a tuple named `Tuple` where the run time names a static argument, `ConcreteTuple` the stem of a tuple value's class) and fork X2; R-1388's rule is the curator's decision recorded in the row; climb batch 40, run 1, rung R.

### Rung M (`rung-model-vocabularies-checker`)

Revival change: none. The node factory's fix makes the compiled checker accept a `while` clause that binds, which the specification describes (`Specification/basic/expressions/while.tex:12-38`) and walk ran; no team source says or does otherwise (the team's compiler refused such a loop earlier, at the prelude's missing `__whileCond`, R-463). The vocabularies are the revival's own files, not a team source.

## The merged-diff review's corrections

The review's commit, "Fold the review's corrections", after the gate's step 7 (`explorations/coordinator/tools/suite-compiled/run.sh` on the merged tree, its lines 'LISTED 388 PASS 388 FAIL 0 LEAVES 0 GONE 0', 'CANDIDATES 14 JOINS 4', 'EXIT=0'):

- R-747: a note, `tests/naturalsTest.fss:36`, the same loop over a `Nothing` as `maybeTest.fss:36`, which rung Y's `REPORT.md` gives beside it (section 6, its table; section 14) and the row's new line left out.
- `PLAN.md`: rung M's vocabulary items, M.worker.6 and M.skeptic.8 (the APL vocabulary's comments) and M.skeptic.2 (a size check in the vocabularies' `DOT` and C4's `×` and `/`), are settled work, not questions of form; the gather had left them under "Left for the coordinator" for want of a line that holds a vocabulary's work. They are now one clause on phase 4's library line (`PLAN.md:89`), for the batch after climb batch 40b, and this record's table of items names it.
- Rows from step 7's failing candidates, each read against the specification:
  - R-1430: `tests/AnyListElementTypeWalk.fss`, which the checker accepts since rung Y's respelling, compiles under the one library and its run dies at `:11`, 'NoClassDefFoundError: E#160$RTTIc', in the arrow class of the `app` instance that `AnyList`'s `||` calls (`Library/List.fss:86-91`), named at the `where`-clause variables of `AnyList`'s `comprises` clause; walk runs the program. With it review-routed.1, its gated compiled `XXX` test, on the code-generator line (`PLAN.md:88`).
  - R-1431: `tests/CovariantCollectionArmsWalk.fss:88`, added by rung Y for R-96's case, reads `ms[1][3,2]` on a list comprehension that writes no static argument and has no declared type, which the checker types `List[\Any\]` by the rule for a type parameter that no argument fixes (`Specification/basic/inference.tex:103-108`; `opr BIG <|[\T\]|>`, `Library/List.fsi:114`), 'No such method Any._[_]'. A probe of the review, `FORTRESS_LIBRARY=one bin/fortress typecheck` on `ms = <| m23 | i <- 0#2 |>` and `println(ms[1][1,2])` for `m23 = matrix[\RR64,2,3\]().fill(1.0)`, with `import List.{...}`, prints the same refusal; written as `<|[\Array[\RR64,(ZZ32,ZZ32)\]\] m23, m43 |>`, or as a display of two values of one declared type, the subscript checks. With it review-routed.2, its respelling through a `typecase`, on the test-edits line (`PLAN.md:90`).
  - R-1432 (`CONTESTED`): `tests/OpenParameterListComprehensionWalk.fss:14`, `emptyOf()` for `emptyOf[\T extends SelfBound[\T\]\](): List[\T\]`, which the checker refuses, 'is not applicable to an argument of type ()', and walk runs at an open instance (`Specification/basic/inference.tex:483-487`). The text's rule gives such a parameter the intersection of its upper bounds (`:103-108`), which here names the parameter itself, and no decision on record reads it; filed for the curator as review.1, a fork.
  - Held by open rows: `tests/ExportAlignedMembersWalk.fss:49` by R-1396; `tests/maybeTest.fss` and `naturalsTest.fss`, `:21`, `:22`, `:24` and `:36`, by R-747; `tests/XXXNumberTimesArrayBesideGenericVectorWalk.fss`, which the checker refuses as the Meet Rule asks, 'Invalid overloading of SCALE', by R-1429, walk's load of it; `tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss` and `XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`, which the checker accepts against the library, by R-918, beside walk's R-1425 and R-1427. `tests/TraitConditionBesideGenericOperatorWalk.fss` is refused on both paths, the checker's 'Invalid overloading of MIN' where its walk key names 'fails the Meet Rule'. Under the compiler's prelude each failing candidate stops at a name that the prelude does not declare (`ImmutableArray`, `Char`, `DelegatedIndexed`, `StandardMin`, `MultiplicativeRing`, `Vector`, `Index`, the operator `NOTIN`), the prelude's (P-38).
- Checked and left as landed: the four rungs share no declaration, member or trait body, and the gather's runs on the merged code cover the two dependencies across rungs (rung Y's `OneLibraryListComprehension` cases of pairs and functions, which need rung R's names); each skeptic's fix does what its finding says, the two code fixes (`ed0427786b`, `c0d4d8e1db`) seen failing through the harness on the worker's head and passing in their skeptics' transcripts; no FACTS citation of a line that the batch's hunks moved is left unmapped; Appendix I's two sentences that the rungs made false are corrected (`Specification/appendices/changes.tex:1752-1757`, `:5019-5032`).
