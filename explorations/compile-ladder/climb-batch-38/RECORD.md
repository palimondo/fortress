<!-- Climb batch 38's gather record, run 1 of CLIMB-BATCH-38.md: rungs K, W, G and L applied on main in that order and why, their commits, the rows opened, rewritten and closed, the FACTS entries written, the merged tree's tests, the demos and the specification's build, the points to report, the items for the curator and where each is in PLAN.md, and each rung's revival change for the skill writer. -->

# Climb batch 38: the gather's record

Written at the gather stage of climb batch 38 (2026-12-07), the first of the three runs of `explorations/coordinator/CLIMB-BATCH-38.md`. All four rungs of this run were approved and landed: K (the compiled checker under P-181: ties, imports and a numeral's brackets), W (walk's load check of generic methods), G (the compiled one library's walls) and L (the one library's apis and the front end). No rung had a repair round and none a judge.

**Preconditions.** `git status --porcelain` printed nothing, and `da7e3d7ebc2ea9bbc61b40fc52f37b5383803e53` is an ancestor of `HEAD` (`git merge-base --is-ancestor`, exit 0). The batch's commits start after `3d80a92bb9af3dc3ca46b7cb63158eebb11da530`, the `HEAD` the gather started from; the two commits between the base and it touch only `explorations/coordinator/BOOT.md`, which no rung edits.

**Scratch.** Each patch is `git diff da7e3d7eb...<branch>`, applied on `main` with `git apply --3way --index`; each applied cleanly. Each rung's `record.md` was folded and taken out of the index and the tree in its rung's commit. The branches are left as they were. One launch of the gather worked the batch.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| K | `rung-checker-ties-imports` | `d6f83ce4fe` | `9dac09d54e` |
| W | `rung-walk-generic-method-load` | `2b00ce31d6` | `b4361557df` |
| G | `rung-compiled-one-library-walls` | `2d5a88708b` | `d6d3485bea` |
| L | `rung-library-apis-front-end` | `0afc2f79bf` | `c199610c6d` |

Then `fea7f843a9`, "Close the rows climb batch 38 fixed", and this record's commit.

## The rungs applied, in order

K, W, G, L, the manifest's order. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff da7e3d7eb...<branch>` per branch before anything was applied, the four rungs share one file, `Specification/appendices/changes.tex`, edited by W and L. W's lowest edited line there is 3160 (the clauses of rows 780, 1133 and 1134 taken out), L's 6698 (its new entry after it), so W goes before L, which the manifest's order already gives. K (the checker's Scala and `compiler_tests/`) and G (`CodeGen.java`, its tests and `explorations/compile-ladder/gate/suite-compiled.tsv`) share no file with any rung, so they keep their places. No pair is ordered both ways and no cycle arises.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`; L's hunk of `changes.tex` applied after W's hunks and the gather's corrections above it (below), at the same lines as on its branch.

## The lines that another rung's hunks moved

- `Specification/appendices/changes.tex`: W's hunks take out 7 lines net above L's entry, and the gather's corrections of W's effect (below) add 7, so L's entry "The ASCII shorthands of three operators, in the overview" stands at `:6699-6766` on the merged tree as on L's branch, and L's citations of it hold.
- `Library/FortressLibrary.fsi`: L adds two lines in `Condition` (`:1024`, `:1028`), which moves every later line by two. G's new rows, written on G's branch, cited lines below them, so R-1275 (`DOT`, `:1823` to `:1825`), R-1276 (`DOT`'s block `:1823-1840` to `:1825-1842`, the factory `array` `:1643` to `:1645`) and R-1280 (`BoundedRange`'s `every` `:2404` to `:2406`, `Range`'s `:2347` to `:2349`) are re-anchored by symbol in this record's commit. R-1277's `:705` lies above L's hunks and stands.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`: G's hunks move L's citation of `fnDeclCompilableModifiers` (`:3469-3472`, read at `:3544`, on L's branch) to `:3558-3561`, read at `:3633`; R-1255's new line cites the merged tree's lines (rewritten in L's commit).

The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record, the rows the gather wrote and the gather's entries in `PLAN.md` cite the merged tree.

## The tests on the merged tree

The build of the merged tree: `ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 46 seconds'; it started both default caches folders again ('Caches /home/user/fortress/default_repository/caches started again, empty', and the same for `caches-one`), so the library order ran before the compiled tests (all five compiles 'rc=0', the five jars present).

- The walk tests of the landed rungs, 19 programs and their 6 `.test` files in one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh /home/user/fortress/tmp/gather/h38`, naming under `ProjectFortress/tests/` W's `GenericFunctionalMethodsExcludingWalk`, `GenericMethodBoundRedeclaredThroughApiWalk`, `GenericMethodBoundSameNameWalk`, `GenericMethodBoundsInheritedNoMeetWalk` (with `.test`), `GenericMethodBoundsMeetWalk`, `GenericMethodObjectWiderBoundNoMeetWalk` (with `.test`), `GenericTraitFunctionalMethodsNestedWalk`, `ExclusionRemainderRungH`, `FlatTowerRungF`, `NativeHelperFamilyUnsignedWalk`, `NativeHelperFamilyZZ32Walk`, `NativeHelperFloatMixedWalk`, `XXXGenericMethodBoundUnimportedApiWalk`, `XXXGenericMethodReceiverEqualDomainWalk`, `XXXGenericMethodSameBoundsDuplicateWalk` (with `.test`), `XXXGenericMethodSharedKeyMeetWalk`, `XXXGenericTraitMethodsReturnRuleAtLoadWalk` (with `.test`), and L's `SyntaxCheckRefusalAtLoad` and `NotEquivShorthandWalk` (each with `.test`):

      # harness-one 2026-12-07T06:18:23Z; tree c199610c6; nproc=4; load 1.15 0.64 1.42; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
      . interpret tmp/gather/h38/tests/SyntaxCheckRefusalAtLoad  OK Saw expected refusal at load
      OK (19 tests)

- The compiled tests of `compiler_tests/` that the batch added or changed, 23 `.test` files in one call, each run test after the link test that builds its component: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh c38 ProjectFortress/compiler_tests` with K's `XXXCoercionTieAmbiguous`, `CoercionTieCovered`, `XXXGenericTieInUnitAmbiguous`, `XXXOnDemandImportsDuplicate`, `XXXOnDemandImportsMeet`, `XXXOwnOperatorAtLibraryTypes`, `XXXTieErrorOrderA`, `XXXTieErrorOrderB`, `XXXTieNoValueAmbiguous`, the four whose programs K changed (`XXXDottedMethodMeetBothBodies`, `XXXGenericBoundsNoMeet`, `XXXGenericPairFreeArgument`, `XXXOverrideReturnTypeNotSubtype`) and `XXXOverrideOverStaticParameterCompiled`; G's `GenericMethodClosureSelfThroughTraitLink`, `GenericMethodClosureSelfThroughTrait`, `NarrowingBridgeTargetParameterNameLink`, `NarrowingBridgeTargetParameterName`, `NarrowingBridgeInheritedNotFirst`, `OwnDeclarationBridgeParameterName`, `OverrideBridgeInheritedTargetLink`, `XXXOverrideBridgeInheritedTarget`; L's `XXXWideningCoercionCompiled`:

      # junit.sh c38 2026-12-07T06:19:20Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 3.15 1.34 1.62; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; tree c199610c6
       Saw expected failure
      OK (29 tests)

- The tests of `parser_tests/` that L promoted or added, in one call: `ONE_JVM=1 .../junit.sh p38 ProjectFortress/parser_tests WhereWidensOrCoerces.test WideningCoercionModifier.test XXXWhereWidensOrCoercesWithoutWidens.test`:

      # junit.sh p38 2026-12-07T06:19:33Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 3.58 1.49 1.67; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; tree c199610c6
       Saw expected failure
      OK (3 tests)

- The compiled tests of `one_library_tests/`, with `FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` named first and each run test after the compile or link test that builds its component: `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh o38 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunAssertMessageLink.test XXXOneLibraryRunAssertMessage.test OneLibraryConditionalReduction.test OneLibraryRunConditionalReduction.test OneLibraryOpenRangeSubscript.test OneLibraryRunOpenRangeSubscript.test OneLibraryConditionReverse.test OneLibraryMaybeGetDefault.test OneLibraryPureListMap.test OneLibraryPureListRangeSubscript.test XXXOneLibraryQuickCheckImport.test`:

      # junit.sh o38 2026-12-07T06:19:35Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 3.78 1.56 1.69; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; tree c199610c6
      Saw expected failure (Exit code != 0)
      OK (25 tests)

- No whole track ran: the gate's `testFast` and `testSystem` run them on this code. No row of this batch has the checker count or the distance stage as its test; K and L each ran both stages on their own code (their REPORT.md files), and the gate's tables on the merged tree are their check, K's skeptic's fix `c397e67ba` among it.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (W edits walk, L the parser, its syntax check and the interpreter's library's apis): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos38` from 06:23 to 06:51 UTC on `c199610c6d`'s code:

      demos: 52 run, 52 reached their end
      EXIT=0

  The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

- The specification, built once on `main`'s text after the last edit under `Specification/` (`c199610c6d`, rung L's): `( cd Specification/fortress && ./ant genSource && ./ant tex )`, both 'BUILD SUCCESSFUL'; the log's count of reference, label and undefined-control-sequence warnings is 0, 'Output written on fortress.pdf (731 pages, 2562142 bytes).' The PDF is copied into the gather's scratch for the commit stage, as the brief asks, and the build's files are removed (`git clean -fXq -- Specification`).

## Rows opened

| Row | Rung | Placeholder | Section | Claim |
|---|---|---|---|---|
| 1267 | K (its skeptic) | NEW-K-1 | 4 | walk loads a unit whose two on-demand imports declare one name at two types that do not exclude each other, with nothing at their meet, and runs one body by no rule |
| 1268 | W | NEW-W-1 | 4 | under walk two generic dotted methods of one object with one name, the same bounds and the same parameter types load, the second dropped as a redeclaration |
| 1269 | W | NEW-W-2 | 4 | under walk an invalid overloading of two generic methods of a generic trait is refused only when an object of the trait is first made, and never where none is |
| 1270 | W (its skeptic) | NEW-W-3 | 4 | under walk generic dotted methods of one object with one key, neither declared domain inside the other's, are refused at load where a third covers their overlap |
| 1271 | W (its skeptic) | NEW-W-4 | 4 | under walk, of an object's generic dotted method and an inherited one with equal declared parameter types, a call runs the inherited one |
| 1272 | W (its skeptic) | NEW-W-5 | 4 | under walk an object whose generic dotted method is bounded by an api that its component does not import stops where it is made, 'Missing api name' |
| 1273 | G | NEW-G-1 | 12 | under the one library, `List`'s api declares no range subscript, so the checker types a list's `l[#]` at an inherited declaration's |
| 1274 | G | NEW-G-2 | 3 | `tests/ArrayListQuick.fss:163-168` is ill-typed under the static rules |
| 1275 | G | NEW-G-3 | 3 | `tests/FlatTowerRungF.fss:84` is ill-typed under the static rules: `dotShaped[\T extends Number\]` juxtaposes two `T` values |
| 1276 | G | NEW-G-4 | 9 | `tests/FlatTowerRungF.fss:108-110` is ill-typed under the static rules: `two DOT two` for arrays |
| 1277 | G | NEW-G-5 | 7 | the compiled checker counts no declaration whose parameter at a numeral has a trait type that the numeral's default extends, as `AnyIntegral` |
| 1278 | G | NEW-G-6 | 5 | on the compiled path a dispatch method's generic arm casts its answer to the arm's return type at the arm's own static parameters |
| 1279 | G | NEW-G-7 | 12 | compiled against the one library, `tests/StrictEquivalenceRuleWalk.fss` dies, 'ClassCastException' at a tuple's `ConcreteTuple` |
| 1280 | G | NEW-G-8 | 8 | compiled against the one library, `((0,0)#).every(-1,-1)` dies, 'AbstractMethodError' |
| 1281 | G (its skeptic) | NEW-G-9 | 12 | on the compiled path an object that inherits a generic trait's `override` through a supertrait not its first dies at a call at the overridden one's signature, 'NoSuchMethodError' |
| 1282 | L | NEW-L-1 | 2 | the compiled checker crashes on a `where` clause that binds a `bool` static parameter, as in `tests/whereTest.fss` |

Each placeholder is replaced by its number in the rung's REPORT.md and SKEPTIC.md before the rung's commit; no test or source file named one. W's rows 1270 and 1271 cite 1268 and 1270 by number.

## Rows rewritten

- R-579 (K): not small; its cure lies in `checkApplicable`'s lifted inference at `self` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:157-160`), the line of K's record.md, "Ledger".
- R-918 (K): a note, the library's declarations judged against a unit's own by the No Duplicates Rule only (`OverloadingChecker.scala:296-301`), so the row's pair still passes.
- R-444 and R-779 (W): the lines of W's record.md, "Changes to existing rows": R-444's notes cut back and the generic dotted pair read with its receivers named; R-779's claim no longer has the pair in a trait with static parameters stop at an extending object's first instance.
- R-1140 (G): its claim narrowed to the varargs array's missing `map` at `Generator`'s schema, its reproducer the new `one_library_tests/XXXOneLibraryRunAssertMessage.test`, its notes naming R-1170 (the skeptic's correction `8bc13cb46`); R-643 (G): a note, unchanged after `4bf04e027`, and `tests/VectorMatrixCastsWalk.fss` at `Vector`'s `+`.
- R-1159 (L): its range subscripts fixed; the row now holds a pure list's open-range subscript `l[#]` (`Library/FortressLibrary.fsi:1460`). R-1255 (L): its syntax check fixed; the row now holds the code generator's refusal of `widens` (`CodeGen.java:3558-3561` on the merged tree). R-1233 (L): its reproducer the gated `one_library_tests/XXXOneLibraryQuickCheckImport.test`, its errors the ten that remain.
- R-1275, R-1276 and R-1280 (G), in this record's commit: their lines of `Library/FortressLibrary.fsi` re-anchored after L's hunks (above).

## Rows closed

In `fea7f843a9`, each by its rung's commit on `main` and its test, which passed on the merged tree above:

| Row | Rung | Commit | Test |
|---|---|---|---|
| 1136 | K | `9dac09d54e` | `ProjectFortress/compiler_tests/XXXGenericTieInUnitAmbiguous.test` |
| 1145 | K | `9dac09d54e` | `ProjectFortress/compiler_tests/XXXTieErrorOrderA.test` |
| 1144 | K | `9dac09d54e` | none, with its note: the `javap` reading of `CoCovA`'s run over 15 compiles; `XXXCoercionTieAmbiguous` pins the new refusal |
| 1142 | K | `9dac09d54e` | `ProjectFortress/compiler_tests/XXXOnDemandImportsDuplicate.test` |
| 1150 | K | `9dac09d54e` | `ProjectFortress/compiler_tests/XXXOwnOperatorAtLibraryTypes.test` |
| 780 | W | `b4361557df` | `ProjectFortress/tests/GenericTraitFunctionalMethodsNestedWalk.fss` |
| 1139 | W | `b4361557df` | `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss` with its `.test` |
| 1133 | W | `b4361557df` | `ProjectFortress/tests/GenericMethodBoundsMeetWalk.fss` |
| 1134 | W | `b4361557df` | `ProjectFortress/tests/GenericMethodBoundSameNameWalk.fss` |
| 1123 | W (rung V's row in run 2) | `b4361557df` | `ProjectFortress/tests/GenericFunctionalMethodsExcludingWalk.fss` |
| 1138 | G | `d6d3485bea` | `ProjectFortress/compiler_tests/NarrowingBridgeTargetParameterName.test` |
| 1137 | G | `d6d3485bea` | `ProjectFortress/compiler_tests/GenericMethodClosureSelfThroughTrait.test` (and `one_library_tests/OneLibraryRunConditionalReduction.test`) |
| 1149 | G | `d6d3485bea` | `ProjectFortress/one_library_tests/OneLibraryRunOpenRangeSubscript.test` |
| 1167 | L | `c199610c6d` | `ProjectFortress/one_library_tests/OneLibraryMaybeGetDefault.test` |
| 1168 | L | `c199610c6d` | `ProjectFortress/one_library_tests/XXXOneLibraryQuickCheckImport.test` (its `compile_err_does_not_contain=For generate`) |
| 1254 | L | `c199610c6d` | `ProjectFortress/parser_tests/WhereWidensOrCoerces.test` |
| 1160 | L | `c199610c6d` | `ProjectFortress/tests/SyntaxCheckRefusalAtLoad.fss` with its `.test` |
| 1120 | L | `c199610c6d` | `ProjectFortress/tests/NotEquivShorthandWalk.fss` with its `.test` |

R-579, R-643, R-1140, R-1159, R-1255 and R-1233 stay open, rewritten or noted (above). `ledger.py landing-check da7e3d7ebc2ea9bbc61b40fc52f37b5383803e53` prints 'da7e3d7eb..HEAD: no finding'.

## FACTS entries

Written with `record.py apply`, each from its rung's record.md, in its rung's commit:

- K (`9dac09d54e`): F-434 added under "The checker and the one library", a call that no rule decides refused among a unit's own declarations, and the overloading check's reading of on-demand-only names and of the implicit library; F-408 rewritten to the words of K's record.md and its skeptic's (the tie at excluding parameter types, `c397e67ba`), and F-429 (the compiled on-demand set, and walk's miss of the Meet Rule across two on-demand imports, R-1267).
- W (`b4361557df`): F-435 added under "Landed semantics", walk's load check of two generic dotted methods with their receivers by the three rules; F-405, F-26, F-257 and F-174 rewritten to the words of W's record.md, F-174 also naming the rows that the gather's correction of Appendix I names; P-45's list of the pairs that walk still judges against the rules drops R-780 (`record.py set P-45`, as W's record.md left to the gather).
- G (`d6d3485bea`): F-436 added under "The checker and the one library", the code generator's bridges at a narrower return type, its detail for the override and tuple-joining bridges pointing to G's SKEPTIC.md, "Findings", item 1, and "Fixes and corrections", the skeptic's fix `9734b39b9`; F-34 and F-396 rewritten (R-1137, R-1138 and R-1149 fixed; R-1140's cause).
- L (`c199610c6d`): F-437 added under "Landed semantics", the front end's `widens` and `widens or coerces`, its detail for the refusal without `widens` pointing to L's SKEPTIC.md, "5. Findings and fixes", the skeptic's fix `a6d3751f6`; F-285 and F-383 (its title too) rewritten.

The FACTS citations that the batch's hunks moved: for each file that `git diff --name-only da7e3d7eb HEAD` prints, every FACTS entry that cites a line of it, by its whole path or its last parts, as `FILE:N` or `FILE:N-M` or a bare `:N` after it, was listed by a scan of `FACTS.md`; the only such entry is F-437, written by this gather against the merged tree (`SyntaxChecker.java:301`, `:334-339`, `MayNewlineHeader.rats:162`), whose lines hold. No entry is re-mapped. In this record's commit, F-408 and F-429 get a noted block each: their rewrite's provenance named K's record.md, which is folded and not landed; the words come from K's REPORT.md, "What changed and why", and its SKEPTIC.md, "The fixes". `record.py check --base 3d80a92bb` prints '0 failures'; it still reports the two earlier blocks' `from` path, which it reads without failing.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung K, `rung-checker-ties-imports` (`9dac09d54e`)

- `fe0654f24`, correction: the on-demand-only set is checked by every overloading rule, but only No Duplicates had a test; `compiler_tests/XXXOnDemandImportsMeet.test`, two on-demand apis with `pick(x: S)` and `pick(x: T)` and nothing at their meet, which the base compiled and ran by the first api's body. Walk's miss is R-1267.
- `c397e67ba`, defect: `tieType` read every tie among declarations without static parameters as P-60's and typed it by the intersection of the return types, so `f(x: A): ZZ32` beside `f(x: B): String`, `trait A excludes B`, was typed `Bottom` and the code generator stopped, on the base and on the worker's head; a tie at excluding parameter types is now 'Ambiguous call' (`Functionals.scala`, `tieType`, `:1008-1026` on the merged tree; `compiler_tests/XXXTieNoValueAmbiguous.test`).
- `1832b87e2`, correction: a trim, the resolution's head ends in `decideByOverride(distinct).orElse { ... }` (`Functionals.scala:1285`), behaviour unchanged.
- `4e874efb3`, defect, part of `c397e67ba`: `compiler_tests/XXXOverrideReturnTypeNotSubtype.fss:13` respelled through a typed binding, so it reports its pinned override error again.
- `6f3beefed`, correction: REPORT.md's citations of `Functionals.scala` name their commit; record.md gains the skeptic's additions.
- No contested ruling. The gather's corrections, the two `leftForGather` items: R-1267 added; F-408's sentence on P-60's tie rewritten to the skeptic's words. No sentence of the specification is made false (K's REPORT.md, "Sentences of the specification made false").

### Rung W, `rung-walk-generic-method-load` (`b4361557df`)

- `27cf5701d`, correction: three walk defects that the skeptic's programs measured, each with its expected failure, `tests/XXXGenericMethodSharedKeyMeetWalk.fss` (R-1270), `XXXGenericMethodReceiverEqualDomainWalk.fss` (R-1271) and `XXXGenericMethodBoundUnimportedApiWalk.fss` with four `test_library` files (R-1272); each also on the base, and the checker accepts each program.
- `e3b37a112`, correction: R-1271's notes say what decides the call, the instances' domains through `moreSpecificDeclaration`.
- No contested ruling. The gather's corrections, the three `leftForGather` items: Appendix I's clause of row 1123 (`Specification/appendices/changes.tex:3161-3164` on W's branch), false since R-780's fix, taken out of the effect of "Overloading with static parameters"; in its place the effect names walk's departures that the batch measured, a generic trait's pair checked only in an object (row~1269), a set of one key whose overlap a third covers refused (row~1270) and an inherited method run before the object's at equal declared parameter types (row~1271) (`changes.tex:3161-3169` on the merged tree); the sentence that the interpreter refuses at load two declarations with static parameters whose parameter types are each a subtype of the other (`:3196-3201`), false for row 1268's case on the base too, now says that it loads two generic dotted methods of one object of one key, dropping the second (row~1268); and rows 1268, 1269, 1270, 1271 and 1272 numbered as W's record.md gives them. Each clause is checked against its row's measured test, each of which passed on the merged tree as an expected failure (above).

### Rung G, `rung-compiled-one-library-walls` (`d6d3485bea`)

- `9734b39b9`, defect: R-1138's repair passed no instance for the target only at the narrowing bridge (`CodeGen.java:1756`); the override bridge (`:1557`) and the tuple-joining shadowed bridge (`:1722`) forwarded to the type's own declaration through the parent's instance, 'NoSuchMethodError' where walk prints PASS; both now pass none (`compiler_tests/OwnDeclarationBridgeParameterName.test`).
- `8bc13cb46`, correction: the inherited override's bridge (`CodeGen.java:1243-1258`) gets its XXX pair, `compiler_tests/XXXOverrideBridgeInheritedTarget.test` with `OverrideBridgeInheritedTargetLink.test`, and R-1281; R-1140's new line names R-1170; REPORT.md's citation for `self`; the record after `9734b39b9`.
- `4b518c710`, correction: `compiler_tests/NarrowingBridgeInheritedNotFirst.test`, a gated test of `narrowingBridges` without the one library.
- No contested ruling. The gather's corrections, the `leftForGather` item: R-1281 added and R-1140 rewritten as record.md gives them. No sentence of the specification is made false (G's REPORT.md, "Points to report").

### Rung L, `rung-library-apis-front-end` (`c199610c6d`)

- `a6d3751f6`, defect: once `0ab3e17da` made the constraint `T widens or coerces U` reachable, both paths accepted it in a coercion without `widens`, which `Specification/basic/conversions-coercions.tex:278-279` forbids; the syntax check refuses it (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:334-339`; `parser_tests/XXXWhereWidensOrCoercesWithoutWidens.test`).
- `0dba8f6ab`, defect, a sibling site of R-1167: `Condition`'s api states its getter `reverse` (`Library/FortressLibrary.fsi:1024`; `one_library_tests/OneLibraryConditionReverse.test`).
- `d944dbb42`, defect, a sibling site of R-1159: `PureList`'s api states its `List`'s `map` and `ivmap` (`Library/PureList.fsi:83-84`; `one_library_tests/OneLibraryPureListMap.test`).
- `7316c5feb`, correction: REPORT.md's and record.md's citations of `FortressLibrary.fsi` after the `Condition` fix, and Appendix I's new entry's citation of the Working Draft's lines.
- No contested ruling. The gather's corrections, the `leftForGather` item: the closes, the rewrites of R-1159, R-1255 and R-1233, and R-1282 added; R-1255's citation of `CodeGen.java` re-anchored to the merged tree. No sentence of the specification is made false (L's REPORT.md, section 9). Beside them, L.worker.3 and L.skeptic.3: the comment of `ProjectFortress/tests/NotEquivShorthandWalk.fss:1` respelled "The Working Draft overview's ASCII shorthand NOTEQUIV", since the revision makes the overview give `NEQV`; the test checks the same refusal.

### Text mismatches

None. K's and G's rungs edit no text; W's Appendix I sentences and the gather's corrections of them state walk's behaviour after the whole batch; L's overview and Appendix I entry agree with the parser on both paths, and no other rung's code reaches them.

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md, none of them only the word "committed", and no rung had a repair round, so no `journal-text.py` command ran.

## Not landed

None: every rung of this batch was approved and landed.

## Handover lines

- Rung K: Rung K (climb batch 38) fixed R-1136, R-1145, R-1144, R-1142 and R-1150 in the compiled checker (f525b98dc to d8df33331): a tie that no rule decides is 'Ambiguous call' among a unit's own declarations, an override decides its tie, the error follows the decided declaration, coercions go by place and cover, and the overloading check reads on-demand-only names and the implicit library (No Duplicates only); R-579 stays open, its cure in `checkApplicable`'s lifted inference at `self`, not in `numeralTie`.
- Rung W: Climb batch 38, rung W landed on its branch: R-780, R-1139, R-1133 and R-1134 fixed, each with its promoted test, and R-1123 fixed by R-780's fix (rung V's item in run 2 has nothing left); five routed walk tests respelled; two new expected failures and rows, R-1268 (No Duplicates for generic methods of one key) and R-1269 (a generic trait's methods checked only in an object's instance); Appendix I's clauses of rows 780, 1133 and 1134 taken out, its clause of row 1123 (`Specification/appendices/changes.tex:3161-3164`) left for the gather.
- Rung G: Climb batch 38, rung G (`wip/rung-compiled-one-library-walls`, head 8c4271f52 before this file): R-1138, R-1137 and R-1149 fixed in `compiler/codegen/CodeGen.java` with their promoted tests; R-643 unchanged; R-1140 traced to the varargs array's missing `map` at `Generator`'s schema and given its XXX run pair; three step 7 programs join the list under `one`; the four traced programs filed at R-1173 and R-1273, R-1274, R-1275, R-1276, R-1277 and R-1278, two more programs at R-1279 and R-1280; `ant testQuick` (1898, 263 and 86 tests) and `ant testOneLibrary` (71 tests) green at 3df9704c1's code; no stage run. The skeptic's fix 9734b39b9 gives the override and tuple-joining bridges R-1138's repair (`OwnDeclarationBridgeParameterName`), and R-1281 has its XXX pair.
- Rung L: Rung L landed R-1159's range subscripts, R-1167, R-1168, R-1254, R-1255's syntax check, R-1160 and R-1120 on wip/rung-library-apis-front-end; R-1159 stays open for a pure list's `l[#]` (a declaration in `Library/PureList.fss`) and R-1255 for the code generator's refusal of `widens` (`CodeGen.java:3469-3472`, `:3558-3561` on the merged tree), with R-1233 and R-1282 measured beside them.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list). Lines are on the merged tree unless a commit is named.

### Rung K

- Each row's fix as made, by file and member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/`): R-1136, `impls/Functionals.scala`, the resolution's head (`:1264-1288`) and `inherits`, `overrides`, `selfDeclaration`, `decideByOverride` (`:1041-1096`); R-1145, `distinctOf`, `decide` and `callType` (`:1027-1040`, `:1101-1107`); R-1144, `CoercionOracle.checkCoercionTrait` (`CoercionOracle.scala:339-409`) and the oracle's error log (`:40-43`), made at `STypeChecker.scala:159`; R-1142, `OverloadingChecker.checkOverloading` (`OverloadingChecker.scala:403-427`); R-1150, `implicitLibrary` and `checkDuplicatesBesideLibrary` (`:278-302`) and their call (`:320`). The skeptic's fix: `tieType` (`Functionals.scala:1008-1026`).
- Each test failing on the base and passing after: the worker's `junit.sh` base run at 02:28:48 UTC, 'Tests run: 10,  Failures: 5', and `ant testQuick` on `d8df33331`, 'Tests run: 1902, Failures: 0'; the skeptic's `XXXTieNoValueAmbiguous` and `XXXOnDemandImportsMeet`, 'Tests run: 2,  Failures: 2' on the old code and 'OK (13 tests)' on `1832b87e2`. Renamed: `compiler_tests/GenericTieInUnitFirstByPlace.fss` and `.test` to `GenericTieInUnitAmbiguous.fss` and `XXXGenericTieInUnitAmbiguous.test`. No expected failure promoted: R-579's promotion was undone.
- A row not small: R-579, its cure in `checkApplicable` (`Functionals.scala:157-160`), its new line written (above).
- Each line of a test whose pinned behaviour changed, all revival tests: `compiler_tests/DottedMethodMeetBothBodies.fss:15`, `println(C.m(0))` to `println("ran")`; `GenericBoundsNoMeet.fss:16`, `println(sort(ListI[\C\]))` removed; `XXXGenericPairFreeArgument.fss:15`, `println(o(Mixed, Box[\ZZ32\]))` to `println("ran")`; `GenericTieInUnitFirstByPlace`'s `assert(f1(Ao) + f12(Ao), 13, ...)` dropped with the run; `XXXOverrideReturnTypeNotSubtype.fss:13`, `run(): () = println(f(B, 17))` to `r: String = f(B, 17)` and `println(r)` (`4e874efb3`). No team test changed.
- The two stages and the checker's time: on `d8df33331` the count table equals the base's and `explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt` ('#total 0'), `run.txt` equal; `compare.sh`, 'DISTANCE SAME   0'; the count stage timed 87.7 s on the base and 96.1 s on `d8df33331` (load 5.70 at start), the skeptic's 86.0 s and 93.0 s. The skeptic's fix came after these tables; the gate's tables on the merged tree record it.
- Open rows that cite a file edited and stay (P-180; fork X3): K's REPORT.md, "Points to report" (`Functionals.scala` 20 rows, `CoercionOracle.scala` R-1131, `OverloadingChecker.scala` 13 rows, `STypeChecker.scala` R-392).
- Files edited beyond those named: `STypeChecker.scala:159`; the revival tests above.
- Reserved points of the section (a model line; a line of the library or of a team test that the checker now refuses; a team test's pinned message changed): none reached. No model line; the count and the distance are unchanged, and no team test's message changed.

### Rung W

- Each row's fix as made, by file and member (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/`): R-780 (and R-1123), `GenericMethod.getParams` (`GenericMethod.java:219-222`); R-1139, `OverloadedFunction.methodPairValid` with the receivers (`OverloadedFunction.java:1132-1157`); R-1133, `genericMeetCovered`, `methodMeetCovered`, `whereOf`, `typeEnvOf`, `meetParams` (`:1470-1561`, `:1574`); R-1134, `Constructor.BoundWriter.forAPIName` (`Constructor.java:954-956`).
- Each expected failure promoted: `XXXGenericTraitFunctionalMethodsNestedWalk`, `XXXGenericMethodBoundsInheritedNoMeetWalk` (`.fss`, `.test`), `XXXGenericMethodBoundsMeetWalk`, `XXXGenericMethodBoundSameNameWalk` and `XXXGenericFunctionalMethodsExcludingWalk`, each to its plain name; failing on `da7e3d7eb` at 03:32:14 to 03:33:11 UTC, 'OK (13 tests)' at 04:12:04 UTC; new `GenericMethodObjectWiderBoundNoMeetWalk`, `GenericMethodBoundRedeclaredThroughApiWalk`, `XXXGenericMethodSameBoundsDuplicateWalk`, `XXXGenericTraitMethodsReturnRuleAtLoadWalk`, and the skeptic's three expected failures.
- Each line of a test that changed, the review-routed items among them: `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.test:1`; `NativeHelperFamilyUnsignedWalk.fss:7` and `NativeHelperFamilyZZ32Walk.fss:7`, `f()` to `ignore(f())`; `FlatTowerRungF.fss:6`, `shown(v: Any)` to `shown(v: Object)`; `ExclusionRemainderRungH.fss:102-106`, `g.p` read through a `typecase`; `NativeHelperFloatMixedWalk.fss:59-62`, `flatConcat` at `asFlat(s)`; `ProjectFortress/test_library/BoundSameNameTrait.fsi:9` and `.fss:10` (W's REPORT.md, section 9).
- Walk's suite on the rung's code: `ant testSystem`, 'BUILD FAILED', one failure, `XXXGenericFunctionalMethodsExcludingWalk`, 'Expected failure or exception, saw none.', caused by R-780's fix and promoted in `b5cedf461`. It is also the reserved point below.
- The sentences of the specification made false: `Specification/appendices/changes.tex`, the clauses of rows 780, 1133 and 1134 and the preface list's row 780, edited by the rung (`1e977f748`); the clause of row 1123 and the No Duplicates sentence, corrected by the gather (above).
- Open rows that cite a file edited and stay (P-180; fork X3): W's REPORT.md, section 12; R-444 and R-779 rewritten; R-762 stays (decision D4).
- Files edited beyond those named: `ProjectFortress/test_library/BoundSameNameTrait.fsi` and `.fss` (`126bf3d44`) and the skeptic's `BoundUnimportedApiInner.fsi`, `.fss`, `BoundUnimportedApiOuter.fsi`, `.fss` (`27cf5701d`); no stage reads `test_library`.
- Reserved points of the section (a model line; a program of walk's suite that changes its verdict, besides the rung's tests; a demo that no longer reaches its end): one reached, W.reserved.1, below. No model line; all 52 demos reach their end on the merged tree.

### Rung G

- Each row's fix as made, by file and member (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`): R-1138, `generateForwardingFor` and the narrowing bridge's call (`:815-881`, `:1756`); R-1137, `GenericMethodBodyMakerFnDecl` and `generateGenericMethod` (`:2918-2955`, `:3053`); R-1149, `narrowingBridges` and its call in `forObjectDeclPrePass` (`:1261-1314`, `:5447`); the skeptic's fix of R-1138's two sibling bridges (`:1557`, `:1722`).
- Each test failing on the base and passing after, with the verifier on: `junit.sh` base runs at 02:25:04 UTC, 'Tests run: 6,  Failures: 2', and 02:25:25 UTC, 'Tests run: 20,  Failures: 2'; the skeptic's 'OK (37 tests)' and 'OK (20 tests)' at 04:41 UTC. Promoted: `XXXNarrowingBridgeTargetParameterName`, `XXXGenericMethodClosureSelfThroughTrait`, `XXXOneLibraryRunConditionalReduction.test` and `XXXOneLibraryRunOpenRangeSubscript.test`, each to its plain name; new `XXXOneLibraryRunAssertMessage` with its link test (R-1140), and the skeptic's `OwnDeclarationBridgeParameterName`, `XXXOverrideBridgeInheritedTarget` with its link test, and `NarrowingBridgeInheritedNotFirst`.
- The programs of the gate's step 7 traced, each with its row: `tests/ArrayListQuick.fss` (R-1273 at `:90`, R-1274 at `:163-168`), `tests/FlatTowerRungF.fss` (R-1275 at `:84`, R-1276 at `:108-110`, R-1277 at `:132`), `tests/NumberOwnTypeArrayWalk.fss` (R-1173, unchanged), `tests/simpleBig.fss` (R-1278); and two more met, `tests/StrictEquivalenceRuleWalk.fss` (R-1279) and `tests/RangeBoundedEveryForward.fss` (R-1280).
- The compiled tracks and the onelibrary track: `ant testQuick` on `3df9704c1`'s code, 'Tests run: 1898, Failures: 0', 'BUILD SUCCESSFUL'; `ant testOneLibrary`, 'Tests run: 71, Failures: 0'. After the skeptic's fix only the tests it reaches ran; the gate runs the tracks on the merged tree.
- No sentence of the specification is made false: `grep -rn '~1137\|~1138\|~1149\|~1140\|~643\b' Specification --include=*.tex`, no output.
- Open rows that cite `CodeGen.java` and stay (P-180; fork X3): 41 rows, G's REPORT.md, "Open rows that cite `CodeGen.java`".
- Files edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv:159`, `:164-165`; nothing under `Library/` or `ProjectFortress/LibraryBuiltin/`.
- Reserved points of the section (a model line; a program of the compiled tracks that changes its verdict, besides the rung's tests): one reached, G.reserved.1, below. No model line.

### Rung L

- Each row's fix as made, by file and member: `Library/PureList.fsi:69-70` (`List`'s subscripts) and the skeptic's `:83-84` (`map`, `ivmap`); `Library/FortressLibrary.fsi:1028` (`Condition.getDefault`) and the skeptic's `:1024` (`reverse`); `Library/QuickCheck.fsi:112` and `Library/QuickCheck.fss:134` (`GenGenerator.generate`); `ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:258`, `:301-303` and the skeptic's `:334-339` (`forFnDeclOnly`); `ProjectFortress/src/com/sun/fortress/parser/MayNewlineHeader.rats:162-165` (`WhereConstraint`); `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:882-885` (`InterpreterTest.thrownAtLoad`); `Specification/preliminaries/overview.tex:401`, `:403`, `:405`.
- Each test failing on the base and passing after; promoted `one_library_tests/XXXOneLibraryPureListRangeSubscript`, `parser_tests/XXXWideningCoercionModifier` and `XXXWhereWidensOrCoerces`, each to its plain name; new `OneLibraryMaybeGetDefault`, `XXXOneLibraryQuickCheckImport`, `compiler_tests/XXXWideningCoercionCompiled`, `tests/SyntaxCheckRefusalAtLoad`, and the skeptic's `parser_tests/XXXWhereWidensOrCoercesWithoutWidens`, `one_library_tests/OneLibraryConditionReverse` and `OneLibraryPureListMap` (L's REPORT.md, section 2; SKEPTIC.md, sections 2 and 5).
- Rows not small: R-1159 for `l[#]` (`Library/FortressLibrary.fsi:1460`; `tests/PureListQuick.fss:90`) and R-1255 for the code generator (`CodeGen.java:3558-3561`), each rewritten (above).
- The checker's errors against `QuickCheck` after the first: ten, 'Ill-formed type: Random.RandomGen[\U\]' and 'Vector[\N,degree\]', at `Library/Random.fsi:15`, `:56`, `:73`, `:142`, `:143`, `:151`, `:214`, `:223`, R-1233's.
- The overview's three lines before and after, in the revision form: `Specification/preliminaries/overview.tex:401`, `:403`, `:405`, `NOTSUBSET`, `NOTSUBSETEQ`, `NOTEQUIV` to `NSUBSET`, `NSUBSETEQ`, `NEQV`; the box at `:422-427`; Appendix I's entry at `Specification/appendices/changes.tex:6699-6766`; `explorations/compile-ladder/rung-library-apis-front-end/decision-record.md`.
- Walk's suite, the onelibrary track, the parser track and the stages: on the worker's head `af2c33075`, `ant testSystem` 929/0, `ant testOneLibrary` 71/0, `ant testParser` 190/0, `ant testQuick` 1897, 263 and 86 tests, 0 failures, the count's diff against `explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt` empty, 'DISTANCE SAME 0'; on the skeptic's code `d944dbb42`, `testSystem` 929/0, `testQuick` 1898, 263 and 86/0, `testOneLibrary` 73/0, `testParser` 191/0.
- No sentence of the specification is made false (`Specification/fortress/preamble.tex:77` and `changes.tex:6632-6634` stay true).
- Open rows that cite a file edited and stay (P-180; fork X3): L's REPORT.md, section 10.
- Files edited beyond those named: `Specification/appendices/changes.tex:6699-6766` and the decision record (the revision form's parts); `compiler_tests/XXXWideningCoercionCompiled`; the generated `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`.
- Reserved points of the section (a model line; a line of the library or a team test that the parser or the checker now refuses; a walk test whose verdict changes under the harness): none reached. No model line; no library line or team test is refused (`testSystem` 929/0, `testQuick` no failure, `testParser` 191/0, the count '#total 0'); the 132 walk tests with a `load_` key pass through the harness, and only the new `SyntaxCheckRefusalAtLoad` changed, by design.

### The reserved points filed

Each landed with its default, as landed, by the coordinator's rule for a reversible reserved point; neither is consequential (no model line, no line of the library that microGPT calls), so neither is an entry of `PLAN.md`.

- W.reserved.1: `ProjectFortress/tests/GenericFunctionalMethodsExcludingWalk.fss`, rung V's expected failure for R-1123 in run 2, now passes under walk: on the old code it stopped, 'Failed to find any matching overload, args = (4: ZZ32,"a")', rc=1, and on the rung's code it runs, rc=0 (W's SKEPTIC.md, "Programs run old against new"), by R-780's fix (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:219-222`); the test is promoted (`b5cedf461`) and R-1123 closed. Default: as landed.
- G.reserved.1: `tests/StrToFloatWalk.fss`, `tests/RangeTupleShiftWalk.fss` and `tests/StridedRange3DShiftWalk.fss` now pass compiled under the one library at the gate's step 7, where the old code died, 'AbstractMethodError', and join the list (`explorations/compile-ladder/gate/suite-compiled.tsv:159`, `:164-165`; `8c4271f52`), by R-1149's bridges (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1261-1314`). Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Each was read against POSITIONS, FACTS, its ledger row, the batch record's forks and the batch workflow's manual before it was filed. None holds a launch. The list for the batch after is on climb batch 36's line in phase 4, and the later lines add to it; this gather's clauses close climb batch 37b's line, "Climb batch 38's gather adds to that list".

| Items | Where | Entry, by its opening words |
|---|---|---|
| K.worker.1, K.skeptic.1 | settled by P-180: walk refuses at load, 'fails the Meet Rule', the pair that the checker accepts against the library's operator (R-918), and the specification makes the set of a component's own and imported declarations, the implicit core apis among them, satisfy the overloading rules (`Specification/basic/components/source-code.tex:257-259`, `:306`); its work on the list for the batch after, phase 4 | "R-918's checker half, the Meet and Return Type Rules for a unit's own declarations against the implicitly imported library's" |
| K.worker.2, K.skeptic.2 | settled by fork K1 (`coordinator/CLIMB-BATCH-38.md:673`, "A numeral at a functional method of the self-typed `Integral` runs the declaration that its default type reaches, by P-46"): R-579 is a checker row on the list already (climb batch 37's line); the clause gives its cure's place | "R-579's cure, a numeral at a generic trait's functional-method `self` read at its default" |
| K.worker.3, K.skeptic.3 | settled by P-181: a rule of the language decides the tie, `override` from a type below, by which the type does not inherit the overridden declaration (`Specification/basic/traits.tex`, "Method Declarations"); the clause reads `override` without that section's condition that the overridden parameter type be strictly narrower, and no accepted program differs (K's SKEPTIC.md, "What I checked"; F-434 states it). No work owed. | not filed |
| W.worker.1, W.skeptic.1 | done in `b4361557df`: R-1123 is fixed by R-780's fix, its test promoted (`b5cedf461`) and the row closed in `fea7f843a9`, and its clause of Appendix I corrected (above). Run 2's rung V finds nothing left of R-1123: for the coordinator (below) | not filed |
| W.worker.2, W.skeptic.2 | settled by fork W1 (`coordinator/CLIMB-BATCH-38.md:674`, the pair read "when the trait or object is loaded, not at an instance") and P-180: R-1269 holds what the rung left; its work on the list for the batch after, phase 4 | "R-1269, walk's check of a generic trait's generic methods read when the trait or object is loaded" |
| W.worker.3, W.skeptic.3 | settled by fork W1 ("each key's symbolic instance reads the bound in the environment that declares it"), the step that decision D4 left: R-1272 and R-762; their work on the list for the batch after, phase 4 | "R-1272 with R-762, each key's symbolic instance made in the environment that declares its bounds" |
| W.worker.4, W.skeptic.4 | "Off the path, parked", "Climb batch 38, listed for his review": which rule holds is settled by the brief, which holds where it and the skill differ; an allow rule for the base build's harness is his alone (the skill's `session.md`, "When the automatic permission check refuses a call") | "W.worker.4 and W.skeptic.4 of climb batch 38's rung W" |
| W.worker.5 | settled by P-165 (generic code over `T extends Number` calls no operator of the number types), with R-1275, which rung G opened for the same line; its respelling on the list for the batch after, phase 4 | "R-1275, `ProjectFortress/tests/FlatTowerRungF.fss:84` respelled" |
| W.skeptic.5 | "Off the path, parked", "Climb batch 38, listed for his review": P-45's sentence and `Specification/advanced/overloading.tex:644-652` disagree on whether the static parameters' lining up is a rule of the language; no entry settles which | "W.skeptic.5 of climb batch 38's rung W" |
| L.worker.1, L.skeptic.1 | settled by fork X3 (`coordinator/CLIMB-BATCH-38.md:672`): a row that turns out not to be small stays open, with its whole new line, as R-1255 does; its code-generator half on the list for the batch after, phase 4 | "R-1255's code-generator half, a coercion with the modifier `widens` compiled" |
| L.worker.2, L.skeptic.2 | settled by P-180: walk runs a pure list's `l[#]` as a `List`, through PureList's range subscript, where the checker types it at `Indexed`'s; the library's own way is each type's `opr[_:TrivialOpenRange]` at its own type (`Library/FortressLibrary.fsi:1582`, `:1609`, `:1629`); its work on the list for the batch after, phase 4 | "R-1159's open-range subscript, `PureList`'s `opr[_:TrivialOpenRange]: List[\E\]`" |
| L.worker.3, L.skeptic.3 | done in `c199610c6d`: the comment respelled (above) | not filed |
| L.skeptic.4 | "Off the path, parked", "Climb batch 38, listed for his review": whether automatic widening, specified and not built, gets a design-limit row; no entry settles it | "L.skeptic.4 of climb batch 38's rung L" |
| gather.1 | settled by P-180, as K.worker.1 is; the gather filed it under "Off the path, parked", "Climb batch 38, listed for his review", and the review took the entry out, since a settled item goes under no heading for him; answer 70 and item 374 are left for the coordinator (below) | not filed |

### The gather's own points

- gather.1: `PLAN.md`'s answer 70, "The checker over the one library accepts a program trait's functional `+` beside the library's imported array `+` (R-918): a gap to fix at the switch-over, or overloading across an import outside the rules? No default on record. Review-queue item 374." (`explorations/coordinator/PLAN.md:149`), is settled by the same entries as K.worker.1: P-180, since walk refuses the pair at load where the checker accepts it (R-918's row), and `Specification/basic/components/source-code.tex:257-259` and `:306`. Rung K's fix judges the library's declarations against a unit's own by the No Duplicates Rule only (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:296-301`), and R-918's checker half is on the list for the batch after. Its default: answer 70 and review-queue item 374 leave his list at the landing's routing.

No rung's specification text disagrees with another rung's code.

### Not put into `PLAN.md`

None.

## Left for the coordinator and the skill writer

- Run 2's rung V (`explorations/coordinator/CLIMB-BATCH-38.md:879`, its step 2, and its clause of Appendix I at `:890`): R-1123 is closed by rung W's fix (`b4361557df`), its test promoted and its Appendix I clause gone, so V's item for R-1123 has nothing left (W.worker.1, W.skeptic.1).
- `PLAN.md` lines that state as open a row this batch closed, for the coordinator's pass at the landing: `explorations/coordinator/PLAN.md:61` (climb batch 36's list: R-1136, R-780, R-1139, R-1133, R-1134, R-1137, R-1138, R-1149, R-1150, R-1144, R-1142, R-1145 and R-1123; R-643 and R-1140 stay), `:62` (R-1149 and R-1150; and climb batch 36b's review-routed.1, the three walk programs that rung W respelled, and review-routed.2, the five programs of step 7 that rung G traced to R-1173 and R-1273 to R-1278, `NativeHelperFloatMixedWalk` respelled by rung W), `:63` (R-1159, its open-range half stays, R-1160, R-1167 and R-1168, and the two review-routed test edits, made by rung W), `:9` and `:77` (R-1137 and R-1138), `:13` (R-1120), `:60` (R-1123 and R-1120), `:795` (R-1120's entry under climb batch 35b).
- `PLAN.md`'s answer 70 (`explorations/coordinator/PLAN.md:149`, R-918, review-queue item 374), settled by P-180 and `Specification/basic/components/source-code.tex:257-259`, `:306` (gather.1, "The gather's own points"), for the landing's routing: it leaves his list, R-918's checker half being on the list for the batch after.
- The skill's sentences that the batch makes false: `interpreter.md:82`, "At load, it does not check two functional methods of a generic trait or object on their declared domains ... (ledger R-780)": the pair is read on its declared domains where the object's constructor is made, and a generic trait's set in no object is not checked (R-1269); `tests-writing.md:45`, "a static error of a phase after the parse and before the run": the parse's refusal, its syntax check's among it, now counts too (R-1160, F-383); `worktrees.md:66-68`, the old code's harness run, which the batch's brief forbids (W.worker.4).

## The review's corrections

Made by the merged-diff review, in its commit "Fold the review's corrections". The tree's lines are the merged tree's, `da2698c58`.

- R-1273 rewritten. Its case, a list's `l[#]` at `tests/ArrayListQuick.fss:90`, is typed at `Indexed`'s because `List` declares no open-range subscript, not because its api leaves out the range subscript, the cause that rung L's run refuted for PureList (R-1159's new line). With the component's `opr [n:Range[\ZZ32\]]: List[\E\]` (`Library/List.fss:146`) added to a copy of `Library/List.fsi`, `FORTRESS_LIBRARY=one fortress typecheck` of a probe still refuses `li[#]`, 'List.List[\ZZ32\]->ZZ32 is not applicable to an argument of type Indexed[\ZZ32,ZZ32\].', and checks `li[1#2]`; against the library's api the same probe is refused at both, the second 'not applicable to an argument of type ZeroIndexed[\ZZ32\]'. The api's omission is the new R-1283 (section 12).
- R-1284 added (section 14): the gate's step 7 compiles each program with `fortress compile`, which builds no component that the program imports, so three candidates of this batch whose helper in `ProjectFortress/test_library/` is a component die at run, 'NoClassDefFoundError'; `fortress link` builds the helper, and the program then runs clean.
- R-1285 added (section 5), this review's blocking finding: a call of the tie that a set the overloading check refuses leaves is now refused 'Ambiguous call' or 'Ambiguous method invocation', and that error stops the checker before the set's own refusal. `fortress compile` of `ProjectFortress/tests/GenericMethodBoundsInheritedNoMeetWalk.fss` under the prelude gives on the base 'Invalid overloading of tb in object Both' and on `da2698c58` 'Ambiguous method invocation Both.tb'; without the call, 'Invalid overloading of tb in object Both'. Fork K1 (`coordinator/CLIMB-BATCH-38.md:673`) gives 'Ambiguous call' to a tie "that the overloading check accepts", and asks "where the pair breaks a rule, that rule's refusal in both orders". Rung K's decision 2 removed the tied call from three revival tests (its REPORT.md, "Tests that pin an overloading refusal"), so no gated test shows it. Climb batch 38's review repair (`compile-ladder/climb-batch-38/REPAIR-review.md`) restores the three tests' tied calls and holds the call's error until the overloading check has run: its commit repairs R-1285, whose close follows that commit (`ledger.py close` takes a commit in `HEAD`), and lifts the hold of rung K's first point (hold.1). Beside another error of the type check the tie is still reported as ambiguous (R-1286).
- F-436: a generic method's missing finders are R-1170's, R-1140's varargs `map` a case of them, as G's skeptic put R-1140's line (`8bc13cb46`). F-434: its limits name R-1285.
- `PLAN.md`: gather.1's entry taken out of "Climb batch 38, listed for his review", since P-180 settles it, as it does K.worker.1; W.worker.5's clause on climb batch 37b's line loses its owner "the walk rung that next edits the file"; review-routed.1 (R-1267's walk test) and review-routed.2 (R-1283's test) added to that line.
- This record: gather.1's row of the items' table; the list left for the coordinator gains answer 70 and line 62's two routed items of climb batch 36b, which rungs W and G did.

The candidates of the gate's step 7 that failed, 12 programs, 27 rows of `verdicts.tsv` ('LISTED 298 PASS 298 FAIL 0', 'CANDIDATES 19 JOINS 7'). Under the prelude a program fails where the compiler's prelude lacks the one library's declarations until the switch-over, or as under the one library:

- `ExclusionRemainderRungH`: one, the numerals' array literal at `ZZ32[10]` (`:93`), R-1151; prelude, `CovariantCollection.fsi`'s `ImmutableArray`, R-71.
- `FlatTowerRungF`: one, five errors, `:84` R-1275, `:108-110` R-1276, `:132` R-1277, the first two lines a test that asserts what the static rules refuse (P-165; `DOT` declared over vectors and matrices); prelude, `QQ` undefined, the prelude's lack.
- `GenericFunctionalMethodsExcludingWalk` and `GenericTraitFunctionalMethodsNestedWalk`, both libraries: 'ClassCastException: ... FunctionalMethod cannot be cast to ... Method', R-724 (R-779's notes name it for two generic functional methods).
- `GenericMethodBoundSameNameWalk`, `GenericMethodBoundRedeclaredThroughApiWalk` and `XXXGenericMethodBoundUnimportedApiWalk`, both libraries: 'NoClassDefFoundError' of the helper's class, R-1284.
- `GenericMethodBoundsInheritedNoMeetWalk`, both libraries: on the merged tree refused at the call, 'Ambiguous method invocation Both.tb', R-1285; after the review repair refused rightly, 'Invalid overloading of tb in object Both', in the checker's words, where its key is walk's 'fails the Meet Rule' (`fortress compile` under each library on the repaired tree): no row, as `GenericMethodObjectWiderBoundNoMeetWalk`.
- `GenericMethodObjectWiderBoundNoMeetWalk`, both libraries: refused rightly, 'Invalid overloading of m in object Om', in the checker's words, where its key is walk's 'fails the Meet Rule': a walk refusal test that the checker also refuses; no defect.
- `GenericMethodBoundsMeetWalk`, both libraries: 'ZipException: duplicate entry', R-1212.
- `NativeHelperFamilyUnsignedWalk`, prelude: `NN64` has no getter `asRR64`, R-442. `NativeHelperFamilyZZ32Walk`, prelude: no `DOTTIMES`, R-348. `NativeHelperFloatMixedWalk`, prelude: `FlatString.fsi`'s `DelegatedIndexed` and `Char`, the prelude's lack. Each passes under the one library and joins the list there.
- `XXXGenericMethodSameBoundsDuplicateWalk`, both libraries: refused rightly, 'There are multiple declarations of m with the same parameter type: (A)', where walk loads the set, R-1268.
- `XXXGenericTraitMethodsReturnRuleAtLoadWalk`, both libraries: refused rightly by the Return Type Rule, where walk checks no generic trait in no object, R-1269.

The gate's distance comparand. The landed `gate/summary.txt` compares the distance against climb batch 10's table, not climb batch 37b's: 'distance SETTING CHANGED ... DISTANCE DOWN 253 -> 0'. Against climb batch 37b's table the distance is 'DISTANCE SAME 0' (`tmp/gate-batch-38/distance-compare-37b.txt`; `reviews/batch-38-review.md`, Part 1, finding 3).

## Revival changes, for the skill writer

Each rung's "Revival change" section, both its parts word for word, from its record.md as the branch holds it.

### Rung K, `rung-checker-ties-imports`: a tie among a unit's own declarations, a value's coercion, on-demand imports and the implicit library in the compiled checker

**The change.**

- The team's compiled checker sorted a call's candidates and took the head, under the comment "// ensure that head is actually more specific." with no check beneath (`git show a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, line 453), so a call with no most specific declaration compiled against one of them. The tree refuses such a call among a unit's own declarations, 'Ambiguous call to function f1' (`compiler_tests/XXXGenericTieInUnitAmbiguous`), save P-60's covered tie, a tie among duplicates, and a tie that an override decides (`compiler_tests/XXXOverrideOverStaticParameterCompiled` reaches its code-generator wall). Reason: "it should be a static error if there does not exist a statically most applicable declaration for that expression" (`Specification/advanced/overloading.tex:67-69`).
- The team's checker named a value's coercion by the head of its candidates sorted from a hashed set (`git show a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala`, lines 211-230), so the JVM's identity hashes chose the method named. The tree takes the coercions by place, names the first of a covered tie, and refuses any other tie, 'Ambiguous coercion in coercion to K' (`compiler_tests/XXXCoercionTieAmbiguous`, `CoercionTieCovered`). Reason: the same sentence, and the measured hash dependence (javap of CoCovA, T 8 times and S 7 in 15 compiles on the base).
- The team's overloading check read a name that the unit declares, with its imports, and a name imported by name (`git show a874948ac:ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, lines 165-265), never a name that on-demand imports alone bring, nor the library that every component imports implicitly. The tree refuses two on-demand imports of one signature and a unit's own declaration at a library declaration's parameter types, 'There are multiple declarations of pick' and '... of XOR' (`compiler_tests/XXXOnDemandImportsDuplicate`, `XXXOwnOperatorAtLibraryTypes`). Reason: "The set of all declarations that are declared or imported (either explicitly or on demand) by a component must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`) and "Every component implicitly imports the Fortress core APIs" (`:306`); on the base the code generator stopped on both, 'malformed overload set not rejected'.

**Provenance.** The curator's decision P-181 and the tie-rule review's cases A, C, D and E (`explorations/reviews/tie-rule-2026-11-24.md`, "(9) The decisions"), with fork K1 of the batch record `explorations/coordinator/CLIMB-BATCH-38.md`, "Forks the batch takes"; ledger rows R-1136, R-1145, R-1144, R-1142, R-1150; climb batch 38, rung K.

### Rung W, `rung-walk-generic-method-load`: walk's load check of generic methods

Revival change: none. Walk now does what the specification's rules for declarations with static parameters and its Meet Rule for Dotted Methods (`Specification/advanced/overloading.tex:417-430` and "Declarations with Static Parameters") already say, and what the compiled checker already does; no rule of the language, of the library or of the specification changes.

### Rung G, `rung-compiled-one-library-walls`: the code generator's bridges and a generic method's self

Revival change: none. The change repairs the team's code generator (`compiler/codegen/CodeGen.java`) where it wrote a bridge's or a closure's class that the JVM refuses for programs that the checker accepts and that walk runs; no rule of the language, no answer of walk and no declaration of the library changes.

### Rung L, `rung-library-apis-front-end`: the overview's ASCII names, a coercion's widens and the constraint widens or coerces, the one library's apis

**The change.**

- The Working Draft's overview named the ASCII shorthands of ⊄, ⊈ and ≢ `NOTSUBSET`, `NOTSUBSETEQ` and `NOTEQUIV` (`Specification-1.0-frozen/preliminaries/overview.tex:545`, `:547`, `:549`). The specification now gives `NSUBSET`, `NSUBSETEQ` and `NEQV` there (`Specification/preliminaries/overview.tex:401`, `:403`, `:405`), the names that the operators appendix gives (`Specification/appendices/operators.tex:452`, `:643`, `:645`) and the parser reads; `NOTEQUIV` between two booleans is no operator on either path (`ProjectFortress/tests/NotEquivShorthandWalk.fss`). Reason: the overview defers to the ASCII appendix, which places operators' short names in the operators appendix (`ascii-to-unicode.tex:218-224`); the team's 2012 restart does the same (`Documentation/Specification/Prose/Language/lexical-structure.tick:585-589`), and the team's operator data gives those names (`ProjectFortress/src/com/sun/fortress/parser_util/precedence_resolver/operators.txt:210`, `:352`, `:354`).
- The team's parser refused `coerce(x: ZZ32) widens = e`, 'widens cannot modify a method, coerce' (its syntax check read a coercion as a method), and refused the `where` constraint `T widens or coerces U`, 'Syntax Error' (its grammar tried `T widens U` first), though its grammar and the specification give both (`Specification/basic/conversions-coercions.tex:228`, `:243`, `:273`). The front end now reads both on both paths (`parser_tests/WideningCoercionModifier`, `parser_tests/WhereWidensOrCoerces`), and refuses the constraint in a coercion without `widens`, as the specification asks (`Specification/basic/conversions-coercions.tex:278-279`; `parser_tests/XXXWhereWidensOrCoercesWithoutWidens`); the code generator still refuses the modifier (`compiler_tests/XXXWideningCoercionCompiled`). Reason: the specification's grammar, and the failing runs on the team's code.
- Against the one library, the team's apis left out `PureList`'s two subscripts, its `map` and `ivmap`, and `Condition`'s `getDefault` and `reverse`, and declared `GenGenerator`'s `generate` at `Generator[\E\]` (`Library/QuickCheck.fsi:112`); the apis now state the components' members, so a pure list's range subscript, `map` and `ivmap` are `List`s, a `Maybe`'s `getDefault` checks and its `reverse` is a `Condition`, and `generate` keeps the Return Type Rule (`one_library_tests/OneLibraryPureListRangeSubscript`, `OneLibraryPureListMap`, `OneLibraryMaybeGetDefault`, `OneLibraryConditionReverse`, `XXXOneLibraryQuickCheckImport`). Reason: the checker's refusals of programs that walk runs.

**Provenance.** R-1120, R-1159, R-1167, R-1168, R-1254, R-1255; fork L1 of climb batch 38 ("Each api states the declaration that its component declares, at the component's header; the grammar tries widens or coerces before widens; the syntax check lets a coercion take the modifier widens; ... the overview's three entries give the operators appendix's names, in the revision form"), building P-26, P-37, P-96 and P-180; climb batch 38, rung L.

