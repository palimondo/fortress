<!-- Climb batch 37b's gather record, run 2 of CLIMB-BATCH-37.md: rungs W, L, U and N applied on main in that order and why, their commits, the rows opened, rewritten and closed, the FACTS entries written and re-anchored, the merged tree's tests, the demos and the specification's build, the points to report, the items for the curator and where each is in PLAN.md, and each rung's revival change for the skill writer. -->

# Climb batch 37b: the gather's record

Written at the gather stage of climb batch 37b (2026-11-30), the second of the two runs of `explorations/coordinator/CLIMB-BATCH-37.md`, after climb batch 37, which landed rungs K, G, A and P. All four rungs of this run were approved and landed: W (seven small defects of walk's evaluator), L (six small defects of walk's load checks and run time), U (characters past U+FFFF on both paths, and `ZZ`'s `CHOOSE` out of range) and N (eight small defects of the interpreter's library's numbers and comparisons, and Appendix I's citations of the library). N landed after its judge upheld its skeptic's contested fix.

**Preconditions.** `git status --porcelain` printed nothing, and `39d7718690aa330a46633730e5804a5f20e4cfd6` is an ancestor of `HEAD` (`git merge-base --is-ancestor`, exit 0). The batch's commits start after `6af76c4b0173b6566651adf346f28ff52584762f`, the `HEAD` the gather started from; the 14 commits between the base and it touch only `.claude/settings.json` and files under `explorations/coordinator/` and `explorations/reviews/` (the post-mortem of row 932, the boot note, the held list, INDEX, a process note and two reviews), none a file a rung edits.

**Scratch.** Each patch is `git diff 39d7718690...<branch>`, applied on `main` with `git apply --3way --index`; each applied cleanly (U's with git's warning of 25 lines of trailing whitespace in the generated parsers, applied as they are). Each rung's `record.md` was folded and taken out of the index and the tree in its rung's commit. The branches are left as they were. One launch of the gather worked the batch.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| W | `rung-walk-evaluator-small-defects` | `e33a85d757` | `6fdfb985db` |
| L | `rung-walk-load-coercion-spawn` | `520f464f33` | `7ae58b5efe` |
| U | `rung-characters-past-ffff` | `f4682476a2` | `8eb16ab541` |
| N | `rung-library-numbers-comparisons` | `7937506e43` | `c94f7cefc4` |

Then `05540014c6`, "Close the rows climb batch 37b fixed", and this record's commit.

## The rungs applied, in order

W, L, U, N, the manifest's order. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff -U0 39d7718690...<branch>` per branch before anything was applied, W shares no file with any rung (walk's `Evaluator.java`, `LHSEvaluator.java`, `BuildLetEnvironments.java`, `DesugarerVisitor.java` and its tests), so it keeps its place. L, U and N share two files; the lowest line each edits there:

| File | L | U | N |
|---|---|---|---|
| `Specification/appendices/changes.tex` | 2419 | 5156 | 1312 |
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 49 | 31 | 95 |

Each pair is ordered both ways: by `changes.tex` N before L before U, by the list U before L before N. So each pair keeps the manifest's order, L, U, N, and no cycle arises; the cited lines that a later rung's hunks moved are re-anchored below.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`. Rung L's worker and skeptic (L.worker.1, L.skeptic.2) expected a textual conflict in `suite-compiled.tsv` near `tests/XXXPostfixAfterExponentiation.fss`, which rung W renames; W does not edit the list, so none arose and L's edit stands whole. W's three renamed programs (`tests/XXXAsIfTupleWalk.fss`, `XXXPostfixAfterExponentiation.fss`, `XXXTypecaseTypeOnlyElementWalk.fss`, at `suite-compiled.tsv:174`, `:199`, `:203`) keep their old lines; the gate's step 7 rewrites the list, dropping a program whose file is gone and taking a changed program that passes (the list's header, `suite-compiled.tsv:11-14`).

## The lines that another rung's hunks moved

N's hunks in `Specification/appendices/changes.tex` add 9 lines net above L's and U's entries (`git diff -U0 8eb16ab541 c94f7cefc4 -- Specification/appendices/changes.tex`), and U's and L's hunks in `suite-compiled.tsv` move each other's and N's lines. On the merged tree:

- L's spans of `changes.tex`: `:2418-2421` is `:2423-2426`; `:2720-2727` is `:2725-2732`; `:5532-5536` is `:5541-5545`; the entry "The features not yet supported" (`:6535-6570` on L's branch) opens at `:6542`; the new effect sentence (`:6601-6603`) is at `:6609-6611`.
- U's sentence of `changes.tex`, `:5156-5158` on U's branch, is `:5165-5167`.
- The list's lines: L's three cyclic-hierarchy programs are `suite-compiled.tsv:53-55` and its two promoted numeral-type programs `:137` and `:140`; U's four programs `:31`, `:32`, `:37` and `:51`; N's two `:102` and `:110`.

The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record and the gather's entries in `PLAN.md` cite the merged tree.

## The tests on the merged tree

The build of the merged tree: `ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 43 seconds'; it started both default caches folders again ('Caches .../default_repository/caches started again, empty', and the same for `caches-one`), so the library order ran before the compiled tests (all five compiles 'rc=0', the five jars present).

- The walk tests of the four rungs, 31 programs in one call, each `.test` beside its `.fss`: `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/gather/h37b`, naming under `ProjectFortress/tests/` `ArrayLiteralLocalVar`, `AsIfTupleWalk`, `BlockArrayLiteralSize` (with `.test`), `BoolStaticArgMethod`, `CharAsStringSupplementaryWalk`, `CharLiteralShortName`, `CharLiteralSupplementary`, `ChooseZZOutOfRangeWalk`, `ConcatenateCharSupplementaryWalk`, `CyclicGenericTraitHierarchyWalk`, `CyclicSelfInstanceTraitHierarchyWalk`, `CyclicTraitHierarchyWalk` (each with `.test`), `DivRemDivModWalk`, `EnsuresWithoutProvidedWalk`, `ExclusionRemainderRungH`, `GenZZPerturbWalk`, `GenericFunctionTopLevelVariableWalk` (with `.test`), `LexicoUnorderedWalk`, `MaybeIsNothingWalk`, `NativeHelperFloatMixedWalk`, `NonValueOfValue`, `NumeralTypeBoundWalk`, `NumeralTypeTypecaseWalk` (each with `.test`), `PostfixAfterExponentiation`, `SpawnAbruptCompletionWalk`, `StrToFloatWalk`, `TypecaseTupleArmMixedBinderWalk`, `TypecaseTypeOnlyElementWalk`, `WriterCharSupplementaryWalk`, `XXXPostfixAfterSubscriptPower` and the team's `compoundArray`, each `.fss`:

      # harness-one 2026-11-30T06:50:55Z; tree c94f7cefc4; nproc=4; load 1.64 0.68 1.62; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
       OK Saw expected refusal at load
      OK (31 tests)

- The compiled tests of `compiler_tests/` that the batch added or changed, eight `.test` files in one call (each of U's five holds its `link` and its `run`): `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh c37b ProjectFortress/compiler_tests XXXEnsuresOutcomeBound.test XXXTypecaseNestedTupleUnderAny.test CharAsStringSupplementaryCompiled.test CharLiteralSupplementaryCompiled.test ChooseZZOutOfRangeCompiled.test ConcatenateCharSupplementaryCompiled.test WriterCharSupplementaryCompiled.test NativeHelperFamilyFloatMixedCompiled.test`:

      # junit.sh c37b 2026-11-30T06:52:06Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 1.99 1.01 1.67; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; tree c94f7cefc4
       Saw expected failure
      OK (14 tests)

- The compiled tests of `one_library_tests/`, with `FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` named first and the run test after the link test that builds its component: `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh o37b ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryIntegralBrackets.test XXXOneLibraryIntegralNumeral.test OneLibraryTryIgnorePairLink.test XXXOneLibraryTryIgnorePair.test`:

      # junit.sh o37b 2026-11-30T06:52:27Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 1.61 1.01 1.65; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; tree c94f7cefc4
      Saw expected failure (Exit code != 0)
      OK (18 tests)

- No whole track ran: the gate's `testFast` and `testSystem` run them on this code. No row of this batch has the checker count or the distance stage as its test; each of L, U and N ran both stages on its own code (their REPORT.md files), and the gate's tables on the merged tree are their check.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (W and L edit walk, U the parser and four helpers that walk's library names, N the interpreter's library): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos37b`:

      demos: 52 run, 52 reached their end
      EXIT=0

  The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

- The specification, built once on `main`'s text after the last edit under `Specification/` (`c94f7cefc4`, rung N's): `( cd Specification/fortress && ./ant genSource && ./ant tex )`, both 'BUILD SUCCESSFUL'; the log's count of reference, label and undefined-control-sequence warnings is 0, 'Output written on fortress.pdf (730 pages, 2557095 bytes).' The PDF is copied into the gather's scratch for the commit stage, as the brief asks, and the build's files are removed (`git clean -fXq -- Specification`).

## Rows opened

| Row | Rung | Placeholder | Section | Claim |
|---|---|---|---|---|
| 1162 | W | NEW-W-1 | 14 | the compiled checker does not bind `outcome` in a function's `ensures` clause, with or without its `provided` part, where walk binds it |
| 1163 | W (its skeptic) | NEW-W-2 | 1 | under walk a postfix operator after the exponentiation of a subscripted element, `a[1]^2!`, is refused, where the reassociation applies it to the power and the compiled path runs it |
| 1164 | W (its skeptic) | NEW-W-3 | 11 | under walk a `typecase` clause whose tuple pattern names two elements `_` stops, 'Redefinition of Var/value _' |
| 1165 | W (its skeptic) | NEW-W-4 | 11 | the compiled checker refuses as unreachable a `typecase` clause whose tuple pattern nests a tuple at an element of static type `Any`, which walk takes |
| 1166 | N | NEW-N-1 | 12 | on the compiled path a `try` whose block ignores a pair-valued call, with a `catch` of `DivisionByZero`, fails the JVM's verification when its class loads |

Each placeholder is replaced by its number in the rung's REPORT.md and SKEPTIC.md and in this batch's FACTS entry F-417; no test or source file named one.

## Rows rewritten

- Row 1151 (W): its notes name the `ZZ32` case, `ZZ32[2] = [5 6]` in `tests/ArrayLiteralLocalVar.fss`, which the checker refuses against the one library (`ledger.py rewrite 1151`, the line of W's record.md, "Ledger").
- Row 938 (L), before its close: `ready()` answered `true` on the base, so the claim names only `wait()` and `val()` (`ledger.py rewrite 938`, the line of L's record.md, "Ledger").
- Row 579 (N): its `ZZ32` half fixed; the row now states the numeral's brackets, `truncate` and `even`, a checker gap, with `one_library_tests/XXXOneLibraryIntegralNumeral.test` (`ledger.py rewrite 579`, the line of N's record.md, "Ledger").

## Rows closed

In `05540014c6`, each by its rung's commit on `main` and its test, which passed on the merged tree above:

| Row | Rung | Commit | Test |
|---|---|---|---|
| 1006 | W | `6fdfb985db` | `ProjectFortress/tests/PostfixAfterExponentiation.fss` |
| 1068 | W | `6fdfb985db` | `ProjectFortress/tests/TypecaseTypeOnlyElementWalk.fss` |
| 1065 | W | `6fdfb985db` | `ProjectFortress/tests/TypecaseTupleArmMixedBinderWalk.fss` |
| 1022 | W | `6fdfb985db` | `ProjectFortress/tests/BlockArrayLiteralSize.fss` with its `.test` |
| 1024 | W | `6fdfb985db` | `ProjectFortress/tests/ArrayLiteralLocalVar.fss` |
| 920 | W | `6fdfb985db` | `ProjectFortress/tests/AsIfTupleWalk.fss` |
| 119 | W | `6fdfb985db` | `ProjectFortress/tests/EnsuresWithoutProvidedWalk.fss` |
| 372 | L | `7ae58b5efe` | `ProjectFortress/tests/CyclicTraitHierarchyWalk.fss` with its `.test` (and the generic and self-instance forms) |
| 761 | L | `7ae58b5efe` | `ProjectFortress/tests/BoolStaticArgMethod.fss` |
| 1135 | L | `7ae58b5efe` | `ProjectFortress/tests/NumeralTypeBoundWalk.fss` with its `.test` (and `NumeralTypeTypecaseWalk`) |
| 1019 | L | `7ae58b5efe` | `ProjectFortress/tests/GenericFunctionTopLevelVariableWalk.fss` with its `.test` |
| 938 | L | `7ae58b5efe` | `ProjectFortress/tests/SpawnAbruptCompletionWalk.fss` |
| 1045 | L | `7ae58b5efe` | `ProjectFortress/tests/NonValueOfValue.fss` with its `.test` |
| 925 | U | `8eb16ab541` | `ProjectFortress/tests/CharLiteralShortName.fss` (and `compiler_tests/CharLiteralSupplementaryCompiled`) |
| 924 | U | `8eb16ab541` | `ProjectFortress/tests/CharLiteralSupplementary.fss` (and `compiler_tests/CharLiteralSupplementaryCompiled`) |
| 872 | U | `8eb16ab541` | `ProjectFortress/tests/CharAsStringSupplementaryWalk.fss` (and `compiler_tests/CharAsStringSupplementaryCompiled`) |
| 915 | U | `8eb16ab541` | `ProjectFortress/tests/ConcatenateCharSupplementaryWalk.fss` (and `compiler_tests/ConcatenateCharSupplementaryCompiled`) |
| 927 | U | `8eb16ab541` | `ProjectFortress/tests/WriterCharSupplementaryWalk.fss` (and `compiler_tests/WriterCharSupplementaryCompiled`) |
| 887 | U | `8eb16ab541` | `ProjectFortress/tests/ChooseZZOutOfRangeWalk.fss` (and `compiler_tests/ChooseZZOutOfRangeCompiled`) |
| 881 | N | `c94f7cefc4` | `ProjectFortress/tests/DivRemDivModWalk.fss` |
| 456 | N | `c94f7cefc4` | `ProjectFortress/tests/ExclusionRemainderRungH.fss` |
| 457 | N | `c94f7cefc4` | `ProjectFortress/tests/LexicoUnorderedWalk.fss` |
| 140 | N | `c94f7cefc4` | `ProjectFortress/tests/StrToFloatWalk.fss` |
| 332 | N | `c94f7cefc4` | `ProjectFortress/tests/MaybeIsNothingWalk.fss` |
| 431 | N | `c94f7cefc4` | `ProjectFortress/tests/GenZZPerturbWalk.fss` |
| 905 | N | `c94f7cefc4` | none, with its note: Appendix I's prose, whose citations of the library name each declaration by its name and file |

Row 579 stays open, rewritten (above). `ledger.py landing-check 39d7718690aa330a46633730e5804a5f20e4cfd6` prints '39d771869..HEAD: no finding'.

## FACTS entries

Written with `record.py apply`, each from its rung's record.md, in its rung's commit:

- W (`6fdfb985db`): F-417 added under "Landed semantics", a `typecase` tuple pattern binding by position (it names row 1164); F-368 and F-325 rewritten to the words record.md gives (rows 1022, 1024 and 920 closed).
- L (`7ae58b5efe`): F-418 added under "Execution model", a spawned thread's deferred exception; F-419 under "Landed semantics", a cyclic hierarchy refused at load; F-367 and F-341 rewritten (rows 1019 and 1135 closed).
- U (`8eb16ab541`): F-420 added under "Landed semantics", a character past U+FFFF as one code point on both paths; F-329, F-323, F-314 (its title too) and F-316 (its title too) rewritten (rows 924, 872 and 887 closed).
- N (`c94f7cefc4`): F-421 added under "The library's arrays and algebra", the comparisons, `DIVREM`, `DIVMOD` and `isNothing`; it states `DIVMOD`'s body as the skeptic's fix `933c2d5238` left it and points to N's SKEPTIC.md, "Findings and fixes", for it.

In this record's commit, the citations that the batch's hunks moved, each entry rewritten with `record.py set` and a note naming the hunks read (`git diff -U0 39d7718690 HEAD`): F-19 (`parallelism.tex`, L's box), F-35, F-63, F-79, F-85, F-276, F-279, F-285, F-286, F-303, F-305, F-306, F-312, F-324, F-327, F-330, F-332, F-356 and F-379 (`Library/FortressLibrary.fss` and `.fsi`, N's hunks), F-329 (`parser/Literal.rats`, U's), F-363 and F-398 (`Evaluator.java`, W's; F-363's span, which W's deletion of the `a^b!` branch cut, found again by its words at `:957-962`), F-397 (`ExprFactory.java`, U's) and F-175 (`changes.tex`, N's). `record.py check --base 6af76c4b01` prints '0 failures'.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung W, `rung-walk-evaluator-small-defects` (`6fdfb985db`)

- `aa030d084d`, correction: the nested-pattern branch of `bindByPosition`, `bindNested` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1511-1517`), had no assertion; `third()` added to `tests/TypecaseTypeOnlyElementWalk.fss`.
- `4d2bcbbe53`, correction: REPORT.md and record.md said the two refusals kept are of the rule at `juxtameaning.tex:150-151`; `Evaluator.java:1255-1259` refuses a postfix operator after a subscripted element's exponentiation, `a[1]^2!`, which the rule does not name. Rows 1163, 1164 and 1165, with `tests/XXXPostfixAfterSubscriptPower.fss` and `compiler_tests/XXXTypecaseNestedTupleUnderAny.fss` and `.test`.
- No contested ruling. The gather's corrections: none owed (no `leftForGather`; REPORT.md names no sentence of the specification made false).

### Rung L, `rung-walk-load-coercion-spawn` (`7ae58b5efe`)

- `c8dd72af50`, correction: `changes.tex`'s list of refused places (now `:5541-5545`) read as a list again, with the two new places inside it; REPORT.md's paths `interpreter/evaluator/BaseEnv.java:333`, `:614` and its account of `NodeComparator.subtypeCompareTo`'s commented-out cases (`DimArg` and `UnitArg` only, `NodeComparator.java:426`, `:434`).
- No contested ruling. The gather's corrections: none owed; every sentence of the specification that REPORT.md lists as made false the rung edited itself (`changes.tex`, `inference.tex`, `parallelism.tex`, `preamble.tex`).

### Rung U, `rung-characters-past-ffff` (`8eb16ab541`)

- No fix of the skeptic's; no contested ruling. The gather's corrections: none owed; the one sentence made false, `changes.tex:5165-5167` on the merged tree, the rung edited.

### Rung N, `rung-library-numbers-comparisons` (`c94f7cefc4`)

- `933c2d5238`, defect: `Integral`'s `DIVMOD` (`Library/FortressLibrary.fss:787` on the worker's head) raised `IntegerOverflow` where the floor quotient and `MOD` fit (`ZZ32` -2147483648 `DIVMOD` 3, 2147483647 `DIVMOD` -2, `ZZ64`'s least `DIVMOD` 3); its body is now the truncating quotient stepped down by one where `MOD` and `REM` differ (`Library/FortressLibrary.fss:787-791`).
- `aa58ca3ef1`, defect, contested: `strToFloat` read a leading `+` as the digit -5, `strToFloat("+1.5") = -48.5`; it now strips a leading `+` as `strToInt` does (`Library/FortressLibrary.fss:4877`).
- `e642cdd967`, correction: REPORT.md's citations of the `LEXICO` table (`comparison.tex:166-178`) and of `ZZ`'s `RSHIFT`, and record.md's account of `DIVMOD`'s body.
- The judge's ruling on `aa58ca3ef1`: uphold (`explorations/compile-ladder/rung-library-numbers-comparisons/JUDGE.md`): row 140's claim is a misread sign, not only a minus, and `strToInt` (`Library/FortressLibrary.fss:4843-4859`) strips both signs; fork N1 requires the minus and does not forbid the plus. JUDGE.md lands in N's commit.
- The gather's corrections: none owed. REPORT.md's "What changed and why, row by row", item 1, still gives the worker's `DIVMOD` body; SKEPTIC.md, "Where I differ from the worker's account", says so, and F-421 states the landed body.

### Sentences of the specification

No sentence of the specification that a rung's REPORT.md lists as made false was left for the gather, and no rung's text disagrees with another rung's code: L's and U's Appendix I sentences state walk's and the parser's behaviour after the whole batch, and N's edits of Appendix I rewrite citations only.

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md (N its JUDGE.md too), and no rung had a repair round, so no `journal-text.py` command ran.

## Not landed

None: every rung of this batch was approved and landed, N after its judge's ruling.

## Handover lines

- Rung W: Rung W of climb batch 37b fixed rows 1006, 1068, 1065, 1022, 1024, 920 and 119 under walk, each with its test (five `XXX` tests promoted, one asserting test respelled, one new), respelled the team's `compoundArray` for row 1022's fix, and recorded the checker's unbound `outcome` (row 1162, `XXXEnsuresOutcomeBound`) and the `ZZ32` case of row 1151; `ant testSystem` on `2609d14228` had one failure, `compoundArray`, repaired after.
- Rung L: Rung L of climb batch 37b landed rows 372, 761, 1135, 1019, 938 and 1045 on wip/rung-walk-load-coercion-spawn (e5827c9951..03887103e8): walk refuses a cyclic hierarchy and a numeral type as a bound or a typecase arm at load, loads a method over a bool static argument, gives a typed top-level variable a generic function's instance, and defers a spawned thread's exception; the team's XXXNonValueOfValue is NonValueOfValue; testSystem 919/0 and testQuick 2227/0 on the final code, count and distance unchanged; the compiled list renames the two promoted numeral-type tests and takes the three cyclic-hierarchy tests under the one library.
- Rung U: Rung U of climb batch 37b closed rows 925, 924, 872, 915, 927 and 887: characters past U+FFFF are one code point in the parser and the four helpers on both paths, the short names that begin with two hexadecimal digits read, and `ZZ`'s `CHOOSE` is 0 out of range; testSystem and testQuick green, count 0 and distance 0 unchanged.
- Rung N: Rung N landed rows 881, 456, 457, 140, 332, 431 and 905 and row 579's ZZ32 half in the one library and Appendix I; row 579's numeral half (a checker gap) and row 1166 (a compiled try discarding a pair, VerifyError) stay open with XXX tests.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list). Lines are on the merged tree.

### Rung W

- Each row's fix as made, by file and member: 1006 in `Evaluator.forOpExpr`, its `isExponentiation` branch deleted (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:954-962`); 1068 and 1065 in `Evaluator.forTypecase`, with the new `isTuplePattern`, `bindByPosition` and `bindNested` (`:1485-1517`, `:1554-1555`); 1022 and 1024 in `LHSEvaluator.forLValue` (`LHSEvaluator.java:205-217`); 920 in `BuildLetEnvironments.forLocalVarDecl` (`BuildLetEnvironments.java:105-106`); 119 in `DesugarerVisitor.translateEnsures` (`interpreter/rewrite/DesugarerVisitor.java:1588-1601`).
- Each expected failure promoted: `XXXPostfixAfterExponentiation` to `PostfixAfterExponentiation`, `XXXTypecaseTypeOnlyElementWalk` to `TypecaseTypeOnlyElementWalk`, `XXXBlockArrayLiteralSize` (`.fss`, `.test`) to `BlockArrayLiteralSize`, `XXXArrayLiteralLocalVar` to `ArrayLiteralLocalVar`, `XXXAsIfTupleWalk` to `AsIfTupleWalk`; new `EnsuresWithoutProvidedWalk`, `compiler_tests/XXXEnsuresOutcomeBound`, and the skeptic's `XXXPostfixAfterSubscriptPower` and `compiler_tests/XXXTypecaseNestedTupleUnderAny`.
- Each line of a test whose asserted value changed: `ProjectFortress/tests/TypecaseTupleArmMixedBinderWalk.fss:18`, before `SEQV ("s", 3)`, after `SEQV "s"` (a revival test); the team's `ProjectFortress/tests/compoundArray.fss:33`, `b : RR64[2,2]` respelled `RR64[2,4]`, its printed values unchanged (`7.071067811865475 0.1` twice on both codes).
- Walk's suite on the rung's code: `ant testSystem` on `2609d14228`, '[junit] Tests run: 231, Failures: 1' in shard 3, 'BUILD FAILED': `compoundArray`, 'Type mismatch binding __DefaultMatrix[\RR64,2,4\] ... to b (type Array2[\RR64,0,2,0,2\])', row 1022's check, repaired by the respelling above. It is also the reserved point below.
- Files edited beyond those named: `ProjectFortress/tests/compoundArray.fss` (the worker); the skeptic's `ProjectFortress/tests/XXXPostfixAfterSubscriptPower.fss` and `ProjectFortress/compiler_tests/XXXTypecaseNestedTupleUnderAny.fss` and `.test`.
- Open rows that cite a file edited and stay (P-180; fork X3): W's REPORT.md, "Open rows that cite the files edited"; the new rows 1163 and 1164 cite `Evaluator.java` and stay by fork X3.
- Reserved points of the section (a model line; a program of walk's suite that changes its verdict, besides the rung's tests; a demo that no longer reaches its end): one reached, W.reserved.1, below. No model line; all 52 demos reach their end on the merged tree.

### Rung L

- Each row's fix as made, by file and member: `FTraitOrObject.visitTrait` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java:244-265`, row 372); `NodeComparator.compare(BoolArg, BoolArg)` and `subtypeCompareTo` (`nodes_util/NodeComparator.java:337-347`, `:424`, row 761); `BuildEnvironments.checkNumeralTypesWritten`'s `forStaticParam` and `forTypecaseClause` (`interpreter/evaluator/BuildEnvironments.java:1229-1239`, row 1135); `Coercions.coerceToDeclared` (`interpreter/evaluator/values/Coercions.java:346`, row 1019); `SpawnTask.compute` and `result` (`interpreter/evaluator/tasks/SpawnTask.java:28-47`, `:64-72`, row 938); `ProjectFortress/tests/NonValueOfValue.fss:18` (row 1045).
- Each test failing on the base and passing after; `SpawnAbruptCompletionWalk` at four threads through the harness and at one by a direct run. Promoted: `XXXBoolStaticArgMethod`, `XXXNumeralTypeBoundWalk`, `XXXNumeralTypeTypecaseWalk`, `XXXGenericFunctionTopLevelVariableWalk` and the team's `XXXNonValueOfValue`, each to its plain name.
- The line of a team test that changed: `ProjectFortress/tests/NonValueOfValue.fss:18`, `other + f()` respelled `other + self.f`; it now checks walk's refusal 'non-value subtype of value type T' (`NonValueOfValue.test:1`), where it stopped at 'Variable f is not defined.'. It is also the reserved point below.
- Walk's suite and the stages on the rung's code: `ant testSystem` 919 tests, 0 failures, and `ant testQuick` 2227 tests, 0 failures; the count's diff against `explorations/compile-ladder/climb-batch-37/gate/checker-count.txt` empty; `distance/compare.sh`, 'DISTANCE SAME   0'.
- The sentences of the specification made false, each edited by the rung: `Specification/appendices/changes.tex:2423-2426`, `:2725-2732`, `:5541-5545`, the entry at `:6542` and the effect sentence at `:6609-6611`; `Specification/basic/inference.tex:265-268`, `:512-515`; `Specification/basic/evaluation/parallelism.tex:16-22`; `Specification/fortress/preamble.tex:111-112`.
- Open rows that cite a file edited and stay, each medium in the triage (P-180; fork X3): `FTraitOrObject.java` 371, 846; `BuildEnvironments.java` 551, 597, 598, 665, 693, 754, 755, 1023; `Coercions.java` 395, 511, 1105.
- Files edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv:53-55`, `:137`, `:140`; `changes.tex`'s entry "The features not yet supported" and the new effect sentence, outside the five spans named.
- Reserved points of the section (a model line; a line of the library or a team test that walk now refuses at load; a team test's checked value changed; a demo that no longer reaches its end): one reached, L.reserved.1, below; no library line is refused (`ant testSystem` 'BUILD SUCCESSFUL'); all 52 demos reach their end.

### Rung U

- Each row's fix as made, by file and member: `CharLiteralContent` and the new `SupplementaryCharacter` (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:446-461`); `ExprFactory.makeCharLiteralExpr` (`nodes_util/ExprFactory.java:687-712`); `simpleChar.charToString` (`nativeHelpers/simpleChar.java:16-21`); `FChar.getString` (`interpreter/evaluator/values/FChar.java:97-102`); `simpleConcatenate.nativeConcatenateChar` (`nativeHelpers/simpleConcatenate.java:20-25`); `fileOps.jbwWriteChar` (`nativeHelpers/fileOps.java:105-111`); `simpleArbitraryPrecisionArith.choose` (`nativeHelpers/simpleArbitraryPrecisionArith.java:174-192`).
- Each test failing on the base and passing after, under walk and compiled; promoted `XXXCharLiteralShortName`, `XXXCharLiteralSupplementary`, `XXXWriterCharSupplementaryWalk` and `XXXChooseZZOutOfRangeWalk`, each to its plain name; five compiled twins new.
- The lines of tests whose asserted value changed, all revival tests: `ProjectFortress/tests/CharAsStringSupplementaryWalk.fss:6-7`; `ProjectFortress/tests/NativeHelperFloatMixedWalk.fss:57-58`; `ProjectFortress/compiler_tests/NativeHelperFamilyFloatMixedCompiled.fss:74-75` (before and after in U's REPORT.md, "Points to report").
- Walk's suite, the compiled tracks and the stages on `a0c67c8125`: `ant testSystem` 'BUILD SUCCESSFUL', 916 tests, 0 failures; `ant testQuick` 'BUILD SUCCESSFUL'; the count table identical to climb batch 37's gate's; `compare.sh`, 'DISTANCE SAME   0'.
- The sentence of the specification made false, edited by the rung: `Specification/appendices/changes.tex:5165-5167`.
- Open rows that cite a file edited and stay, each for its triage class (P-180; fork X3): 200, 376, 1120, 183 (`Literal.rats`); 693 (`ExprFactory.java`); 857, 912 (`simpleChar.java`); 931 (`fileOps.java`).
- Files edited beyond those named: the generated `parser/preparser/PreFortress.java`; the two respelled tests above; `explorations/compile-ladder/gate/suite-compiled.tsv:31`, `:32`, `:37`, `:51`.
- Reserved points of the section (a model line; a character literal of the library or a test that the parser reads otherwise; a value of a native helper that changed below U+10000): none reached. The worker's sweep of 1,000 files, old 'OK 960 ERR 40 LIT 1727' and new 'OK 963 ERR 37 LIT 1735', differs only in the rung's three test files, and the skeptic's 251 literals read alike; the helpers' digests are equal over -70000..65535.

### Rung N

- Each row's fix as made, by file and member: `Integral`'s `DIVREM` and `DIVMOD` (`Library/FortressLibrary.fss:786-791`, `DIVMOD`'s body the skeptic's `933c2d5238`; `Library/FortressLibrary.fsi:493-494`); `Integral`'s api brackets and `round` (`Library/FortressLibrary.fsi:509-511`); `LessThan`'s and `GreaterThan`'s `CMP` (`Library/FortressLibrary.fss:189`, `:201`); `LEXICO` at `Unordered` (`:179`, `:215`); `strToFloat` (`:4873-4885`, the `+` of `aa58ca3ef1`); `Maybe`'s `isNothing` (`:1833`); `genZZ`'s `perturb` (`Library/QuickCheck.fss:322`); Appendix I's citations (row 905).
- Each test failing on the base and passing after: `tests/XXXDivRemDivModWalk.fss` promoted to `DivRemDivModWalk.fss`; `tests/XXXLexicoUnorderedRungH.fss` to `LexicoUnorderedWalk.fss`; new `StrToFloatWalk`, `MaybeIsNothingWalk`, `GenZZPerturbWalk` and `one_library_tests/OneLibraryIntegralBrackets`.
- A row that turned out not to be small: row 579's numeral half (`ProjectFortress/one_library_tests/XXXOneLibraryIntegralNumeral.fss:6-9`, 'Ambiguous coercion in call to operator |\_/|: ... QQ->ZZ; RR32->ZZ64.' after the fix); the row rewritten (above).
- The lines of tests whose asserted value changed, and the values walk prints that changed: `ProjectFortress/tests/ExclusionRemainderRungH.fss:24`, `:25` `GreaterThan` to `LessThan`, `:29`, `:30` `LessThan` to `GreaterThan`, `:55` `GreaterThan` to `LessThan`; `strToFloat("-1.5")` -28.5 to -1.5; `strToFloat("+1.5")` -48.5 to 1.5 (the skeptic's fix, the reserved point below); `LessThan` and `GreaterThan` `LEXICO Unordered`, `Unordered` to the left argument; `genZZ`'s perturbation of a `ZZ` outside `ZZ32`.
- Walk's suite, the onelibrary track and the stages: the worker's `ant testSystem` 'BUILD SUCCESSFUL' and `ant testOneLibrary` on `504acc27e4`, count and distance '#total 0', as climb batch 37's gate; the skeptic's `ant testOneLibrary` on `aa58ca3ef1`, 'Tests run: 68, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL'.
- Each citation of Appendix I rewritten, before and after: N's REPORT.md, "Citations rewritten (row 905), before and after" (19 lines, from `changes.tex:1312` to `:5016` on N's branch, which are the merged tree's: L's and U's hunks lie below them).
- Open rows that cite a file edited and stay: N's REPORT.md, "Open rows that cite the files edited (P-180; fork X3)".
- Files edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv:102`, `:110`; `ProjectFortress/one_library_tests/XXXOneLibraryTryIgnorePair.fss`, `.test` and `OneLibraryTryIgnorePairLink.test` (row 1166); `one_library_tests/XXXOneLibraryIntegralNumeral.fss` and `.test` (row 579).
- Reserved points of the section (a model line; a value that walk prints changed, beyond the lines named; a demo that no longer reaches its end): one reached, N.reserved.1, below; all 52 demos reach their end.

### The reserved points filed

Each landed with its default, as landed, by the coordinator's rule for a reversible reserved point; none is consequential (no model line, no line of the library that microGPT calls), so none is an entry of `PLAN.md` of its own; N.reserved.1 is named in N.judge.1's entry (below; the review's correction).

- W.reserved.1: the team's `tests/compoundArray.fss` at the base's text binds a 2x4 literal at `RR64[2,2]` in a block, which walk now refuses (row 1022's check, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:205-217`); the skeptic's `OldCompoundArray`, rc=0 on the base and rc=1 on the head. The batch respells the declaration `RR64[2,4]` (`ProjectFortress/tests/compoundArray.fss:33`), its printed values unchanged. Default: as landed.
- L.reserved.1: the team's `tests/NonValueOfValue.fss`, respelled at `:18`, is refused at load for its own check, 'O: non-value subtype of value type T' (`ProjectFortress/tests/NonValueOfValue.fss:21-22`; `NonValueOfValue.test:1`), where the base stopped at 'Variable f is not defined.' and the team's `XXX` test passed on any failure. Default: as landed.
- N.reserved.1: `strToFloat("+1.5")` prints 1.5, where the base printed -48.5 and the section's lines name only the minus (`Library/FortressLibrary.fss:4877`; `ProjectFortress/tests/StrToFloatWalk.fss`); the judge upheld it (N.judge.1). Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Each was read against POSITIONS, FACTS, its ledger row, the batch record's forks and the batch workflow's manual before it was filed. None holds a launch.

| Items | Where | Entry, by its opening words |
|---|---|---|
| W.skeptic.1 | "Off the path, parked", "Climb batch 37b, listed for his review" (the review's correction: fork W1 keeps the refusal by name, so P-180 alone does not settle it); row 1163 stays on the list for the batch after as the default | "W.skeptic.1 of climb batch 37b's rung W (row 1163)" |
| N.worker.1, N.skeptic.2 (its first half) | settled by P-180 and fork X3; the same line | the same sentence: row 579's numeral half |
| N.worker.2, N.skeptic.2 (its second half) | already held (the review's correction): row 792, `CONTESTED`, with its route on record, `DivisionByZero` written into the listing by the next edit of the chapter, and `PLAN.md`'s entry under "Climb batch 20, listed for his review"; the gather's new entry, which said "No default on record", is taken out | "I.worker.1 and I.skeptic.1 of climb batch 20's rung I" |
| N.judge.1, N.reserved.1 | the same group | "N.judge.1 of climb batch 37b's rung N, with N.reserved.1 (row 140, closed by the batch)" |
| L.skeptic.1 | the same group | "L.skeptic.1 of climb batch 37b's rung L (row 1135, closed by the batch)" |
| W.reserved.1, L.reserved.1 | not filed (the review's correction): neither is consequential, so each lands at its default and is named in the landing's one line, from "The reserved points filed" above (`coordinator/climb-batch-workflow.md`, "Reserved points."); the gather's entry is taken out | not filed |
| N.skeptic.1 | settled by fork N1 (`coordinator/CLIMB-BATCH-37.md:504`), taken at its default on his go: its `DIVREM` and `DIVMOD` take "the bodies of their definitions in the operators chapter", which defines `m DIVMOD n` as the floor of m/n with `m MOD n` (`Specification/basic/operators/opr-overview.tex:139-140`) and raises `IntegerOverflow` only for a result that does not fit (`:155`); the skeptic's body computes that definition, where the section's step-1 body did not at a fixed width's edge. No work owed. | not filed |
| L.worker.1, L.skeptic.2 | done in `7ae58b5efe`: no textual conflict arose in `suite-compiled.tsv`, since W does not edit it, and L's edit stands whole ("Conflicts", above) | not filed |
| L.worker.2 | done in `c94f7cefc4`: the entry "The features not yet supported" was checked at the merge; U's and N's hunks lie at other entries and applied cleanly | not filed |

W.skeptic.1 asks whether walk's refusal at `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1255-1259` goes. Fork W1 kept it believing it one of the juxtaposition rule's refusals; the skeptic shows the rule (`Specification/basic/operators/juxtameaning.tex:150-151`) does not name it and the compiled path runs the form. P-180 has a batch fix a defect that makes the two paths differ or departs from the specification, so the refusal is row 1163, a small walk row for the batch after, as climb batch 37's rows 837 and 1160 went by P-180. N.worker.1 asks whether row 579's numeral half goes to the checker's next batch: by fork X3 a row not small stays open with its new line, and by P-180 it is fixed, so it is on the same list as a checker row.

### The gather's own points

None. No rung's specification text disagrees with another rung's code.

### Not put into `PLAN.md`

None.

## Left for the coordinator and the skill writer

- `PLAN.md` lines that state as open a row this batch closed, for the coordinator's pass at the landing: `explorations/coordinator/PLAN.md:67` (rows 872, 915 and 927 among the families that wait on a `Char` past U+FFFF; row 931 stays), `:69` (row 881, `DIVREM` and `DIVMOD`, with the natives), `:83` (row 938, a spawned thread that ends with an exception never ready), `:95` (row 579, `Integral`'s api not stating the brackets; its numeral half stays), `:102` (row 920, a tuple under an assumption).
- The skill's sentences that the batch makes false are named in the revival changes below: `interpreter.md`'s block `var` bound to an array literal being immutable (W), its immutable top-level variable of arrow type keeping the generic value and its numeral type loading as a bound or a `typecase` arm's type (L).
- The skill's update for the two landings before this batch has not run (the brief): its `asFloat` passages, and F-282, F-380 and F-414 to F-416.

## Revival changes, for the skill writer

Each rung's "Revival change" section, both its parts word for word, from its record.md as the branch holds it.

### Rung W, `rung-walk-evaluator-small-defects`: a postfix operator after a power, typecase tuple patterns by position, a block's array literal and its var, a tuple under asif, a bare ensures

**The change.** The team's walk refused a postfix operator after an exponentiation, `n^2!` (`Evaluator.java` at `39d7718690`, `:974-977`); bound a `typecase` tuple pattern's names from the first element, skipping no type-only element (`:1535-1563`); bound a block's array literal at its own size, immutable (`LHSEvaluator.java` at `39d7718690`, `:204-206`); refused to take apart a tuple under `asif` (`BuildLetEnvironments.java:105-106` at `39d7718690`); and crashed on an `ensures` without `provided` (`DesugarerVisitor.java:1594-1598` at `39d7718690`). The tree now applies the operator to the power (`tests/PostfixAfterExponentiation.fss`), binds tuple patterns by position (`tests/TypecaseTypeOnlyElementWalk.fss`), refuses a block literal of another size and binds a `var` mutable (`tests/BlockArrayLiteralSize.fss`, `tests/ArrayLiteralLocalVar.fss`), takes the assumed tuple apart (`tests/AsIfTupleWalk.fss`), and checks a bare `ensures` (`tests/EnsuresWithoutProvidedWalk.fss`). Reason: `juxtameaning.tex:150-151` refuses only an exponentiation followed by a subscripting or an exponentiation; the compiled path runs `n^2!` and binds a typecase element by position; the top-level binding already checked a literal's size; `variables.tex`, "Local Variable Declarations", makes a `var` mutable; `functions.tex`'s grammar lets `provided` be omitted. The skill's sentence in `interpreter.md` that a block's `var` bound to an array literal is immutable no longer holds.

(The review's note: walk still refuses a postfix operator after the exponentiation of a subscripted element, `a[1]^2!`, `Evaluator.java:1255-1259` on the merged tree, row 1163; only the operator after a plain power, `n^2!`, now applies.)

**Provenance.** Rows 1006, 1068, 1065, 1022, 1024, 920 and 119; the defaults of fork W1 of `CLIMB-BATCH-37.md`, "Forks the batch takes"; climb batch 37b, rung W.

### Rung L, `rung-walk-load-coercion-spawn`: a cyclic hierarchy and a numeral type as a bound or a typecase arm refused at load, a bool static argument, a typed top-level variable's generic instance, a spawned thread's deferred exception, the team's NonValueOfValue

The change:
- The team's walk overflowed the stack on a cyclic trait hierarchy (`interpreter/evaluator/types/FTraitOrObject.java`, `visitTrait`, which recursed on `getExtends()` with no mark); the compiled checker refused it, 'Cyclic type hierarchy: Type X transitively extends itself.' (`scala_src/typechecker/TypeHierarchyChecker.scala:199-201`). The tree's walk refuses it at load with that message (`tests/CyclicTraitHierarchyWalk.fss`). Reason: a `StackOverflowError` with no location, measured on the base for the three forms of the tests.
- The team's walk stopped at load on a method whose parameter type has a `bool` static argument, 'subtypeCompareTo(BoolArg, BoolArg) is not implemented!' (`nodes_util/NodeComparator.java`, the `BoolArg` case commented out); the tree's walk loads and runs it (`tests/BoolStaticArgMethod.fss`). Reason: `basic/trait-parameters.tex`, "Bool Parameters", gives `bool` static parameters to methods.
- Walk loaded a numeral type written as a static parameter's bound or a `typecase` arm's type; the tree's walk refuses both at load, 'NaturalNumeral cannot be written in a program except as a parameter's type.' (`tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`). Reason: a numeral type is written only as a coercion's or an operator's parameter type, and the checker refuses both forms.
- Walk's immutable top-level variable of arrow type kept a generic function as it was; the tree's walk gives it the instance at its arrow type, so `g(w)` at another size is refused, 'Closure/Constructor for half param 1' (`tests/GenericFunctionTopLevelVariableWalk.fss`). Reason: `basic/expressions/var-ref.tex`, "Identifier References", and the checker refuses the call.
- The team's walk left `wait` and `val` spinning on a spawned thread that completed abruptly (`interpreter/evaluator/tasks/SpawnTask.java`), and the specification's draft note says deferred exceptions are not yet supported (`Specification/basic/evaluation/parallelism.tex:15`). The tree's walk keeps the exception: `val` throws it, `wait` returns, `ready` answers `true` (`tests/SpawnAbruptCompletionWalk.fss`). Reason: `parallelism.tex`, "Threads and Parallelism": "Any invocation of the \VAR{val} method on the spawned thread throws the deferred exception", and \VAR{wait} "does not return a value and will not throw a deferred exception"; on the base the test's threads that called them never became ready.
- The team's test `tests/XXXNonValueOfValue.fss` called the getter `f` as `f()` at its line 18 and so failed at the disambiguator; the tree's `tests/NonValueOfValue.fss` reads `self.f` and asserts walk's refusal, 'non-value subtype of value type T'. Reason: 'Variable f is not defined.' on the base, before any type was built.
- The skill's `interpreter.md` teaches two of these as departures: an immutable top-level variable of arrow type keeping the generic value (its "How walk evaluates a program", rows 1019, 1036; row 1036's half stays) and a numeral type as a bound or a `typecase` arm's type loading (its list under "Numbers", row 1135).

Provenance:
- Rows 372, 761, 1135, 1019, 938 and 1045, each the way its row gives, by the fork L1, "Walk's load checks and run time", of the batch record CLIMB-BATCH-37.md, run 2 (climb batch 37b), rung L; P-180 for fixing each; P-174 for row 1135.

### Rung U, `rung-characters-past-ffff`: a character past U+FFFF as one code point in the parser and four helpers, the short character names, ZZ's CHOOSE out of range

**The change.**

- The team's parser read one 16-bit unit as the character of a character literal (`parser/Literal.rats`, the single-character and redundant choices of `CharLiteralContent`, `a1:(!InvalidCharLiteralContent _)`), and `ExprFactory.makeCharLiteralExpr` took `s.charAt(0)`, so `'😀'` and `'😀 1f600'` were syntax errors on both paths. The tree now reads a surrogate pair as one character, `tests/CharLiteralSupplementary.fss` and `compiler_tests/CharLiteralSupplementaryCompiled.fss`. Reason: `basic/lexical-structure.tex`, "Character Literals": "The sequence of enclosed characters may be a single character ...", and a character literal "represents an abstract Unicode character"; the team's parser had a code of five or six digits for the same characters.
- The team's parser tried a hexadecimal code before the short names, so `'BETA'`, `'delta'`, `'CAP'`, `'DEL'` and seven more names that it lists were refused, "a hexadecimal character literal has fewer than four hexadecimal digits" (`parser/Literal.rats:198-200`, `:473-477` on the base). The names now read, `tests/CharLiteralShortName.fss`. Reason: the parser's own list of names, which no other rule reaches, and `appendices/ascii-to-unicode.tex`, "Converting Names of Unicode Characters and ASCII Shorthand".
- The team's walk wrote a `Char` past U+FFFF as its low 16 bits in `asString` (`FChar.getString`, `String.valueOf((char) val)`, with the team's comment "This needs to get fixed"), and the helper `simpleChar.charToString` likewise ("This implementation is incorrect for supplementary characters!"); `||` with a string and a `Writer`'s `write` kept 16 bits too. Each now gives the whole character, `tests/CharAsStringSupplementaryWalk.fss`, `tests/ConcatenateCharSupplementaryWalk.fss`, `tests/WriterCharSupplementaryWalk.fss` and their compiled twins. Reason: the team's own comments name the defect; measured, `char(66560).asString` equalled `char(1024).asString`.
- The team's walk answered 1 for `ZZ`'s `n CHOOSE k` at `k < 0` or `k > n` (`interpreter/glue/prim/BigNum.java`, `choose`, copied into `simpleArbitraryPrecisionArith.choose`). It now answers 0 there, `tests/ChooseZZOutOfRangeWalk.fss`. Reason: `basic-lib/basic-integers.tex`, "Integers", opr CHOOSE: "If n<0 or n>m, the result is 0", which the fixed widths' helpers already gave.

**Provenance.** Rows 925, 924, 872, 915, 927 and 887 of the gap ledger; fork U1 of climb batch 37's record, default taken; P-180; climb batch 37b, rung U.

### Rung N, `rung-library-numbers-comparisons`: DIVREM and DIVMOD, CMP and LEXICO of the total comparisons, strToFloat's sign, Maybe's isNothing, Appendix I's citations of the library

**The change.**
- The team's interpreter library answered `LessThan CMP EqualTo` and `LessThan CMP GreaterThan` with GreaterThan, and `GreaterThan CMP` a smaller total comparison with LessThan, the converse of their own `<` (Library/FortressLibrary.fss:188, :200 on the base). The tree answers LessThan and GreaterThan (tests/ExclusionRemainderRungH.fss:24-30, :55). Reason: the objects' own `<` (:191, :202), EqualTo's CMP and the compiler's library (ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1511, :1531) give that answer.
- The team's interpreter library answered `LessThan LEXICO Unordered` and `GreaterThan LEXICO Unordered` with Unordered (only Comparison's `LEXICO` applied, Library/FortressLibrary.fss:138). The tree answers the left argument (tests/LexicoUnorderedWalk.fss). Reason: Specification/advanced-lib/comparison.tex's LEXICO table.
- Neither team library declared `DIVREM` or `DIVMOD`, which the operators chapter specifies ('Operator DIVREM is not defined.' on the base). The interpreter's library declares both on Integral (tests/DivRemDivModWalk.fss); they throw DivisionByZero where basic-integers.tex:281-282 names IntegerDivisionByZero. Reason: Specification/basic/operators/opr-overview.tex, "Multiplication, Division, Modulo, and Remainder Operators".
- The team's interpreter library's Maybe had no `isNothing` (the compiler's had, Library/CompilerLibrary.fss:529); it has now (tests/MaybeIsNothingWalk.fss). Reason: Specification/basic-lib/convenience.tex declares it.
- The team's interpreter library's `strToFloat` read a leading `-` as a digit and overflowed past nine digits; it reads a leading `-` or `+` and any mantissa (tests/StrToFloatWalk.fss). Reason: the measured -28.5 for "-1.5".

**Provenance.** Ledger rows 456, 457, 881, 332 and 140; the batch's fork N1, its default ("so"); climb batch 37b, rung N.

## The review's corrections

Made by the merged-diff review, in its commit "Fold the review's corrections".

- `PLAN.md`, "Climb batch 37b, listed for his review": the gather's entry for N.worker.2 and N.skeptic.2 taken out, since row 792 and the entry "I.worker.1 and I.skeptic.1 of climb batch 20's rung I" already hold the question with its default, `DivisionByZero` written into the integer chapter's listing; the entry for W.reserved.1 and L.reserved.1 taken out, since neither is consequential (`coordinator/climb-batch-workflow.md`, "Reserved points."); an entry for W.skeptic.1 added, since fork W1 (`coordinator/CLIMB-BATCH-37.md:501`) keeps the refusal at `Evaluator.java:1255-1259` by name, so P-180 alone does not settle it; row 1163 stays on the list for the batch after as its default.
- The candidates of the gate's step 7 that failed (9 programs, each under both libraries, by the gate's verdicts), routed. Under the prelude each fails at a declaration the compiler's prelude lacks until the switch-over (`strToFloat`, `Array`, `Range`, `Char`, `Generator2`, `Thread`'s methods; row 82), or as under the one library. Under the one library:
  - `EnsuresWithoutProvidedWalk`: 'Variable 'outcome' not found.', row 1162.
  - `ExclusionRemainderRungH`: 'No such method Maybe[\ZZ32\].getDefault.' at `:89`, new row 1167; the numerals' array literal at `:93`, row 1151; 'Generator2[\ZZ32\] has no getter called p' at `:102`, an assertion that the specification refuses too, review-routed.1.
  - `GenZZPerturbWalk`: `QuickCheck` refused by the checker, new row 1168 (row 1095 holds `Random`'s getters and has no room for a note).
  - `NativeHelperFloatMixedWalk`: `flatConcat` at a string literal, a `String`, where `FlatString` is declared (`:54-57`), review-routed.2.
  - `SpawnAbruptCompletionWalk`: 'Can't compile Spawn', row 82.
  - `StrToFloatWalk`: 'AbstractMethodError ... CompactFullParScalarRange ... left()' at run time, row 1149, which names `strToFloat`.
  - `TypecaseTupleArmMixedBinderWalk`: the clause `(first, ZZ32)` at an `Any` selector 'is unreachable', row 1064 (`CONTESTED`).
  - `XXXPostfixAfterSubscriptPower` and the team's `compoundArray`: the numerals' array literal at a declared array type, row 1151.
