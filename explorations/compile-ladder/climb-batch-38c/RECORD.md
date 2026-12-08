<!-- The gather's record of climb batch 38c, run 3 of explorations/coordinator/CLIMB-BATCH-38.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, and each rung's revival change for the skill writer. -->

# Climb batch 38c: the gather's record

Run 3 of `explorations/coordinator/CLIMB-BATCH-38.md`, rungs D, C and E, cut from `bec5d583c4`. The gather started from `686063c379` on `main`, the record's commits after the base among it; nothing is merged and each branch stays as it is. One launch of the gather worked the batch.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| D | `rung-compiled-dispatch-components` | `6d14f1caea` | `aa0f065bd9` |
| C | `rung-checker-conditional-parents` | `e737f104e0` | `fb99b32ee9` |
| E | `rung-walk-evaluator-where` | `e51c3f4a0c` | `d371fc0b91` |

Then `51295ef063`, "Close the rows climb batch 38c fixed", and this record's commit.

## The rungs applied, in order

D, C, E, the manifest's order. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff -U0 bec5d583c4...<branch>` per branch before anything was applied, D and C share one file, `explorations/compile-ladder/gate/suite-compiled.tsv`; no file of the code, the library or the tests is shared, and E shares no file with either. The lowest line each edits there:

| File | D | C |
|---|---|---|
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 45 (after 44) | 134 (after 133) |

So D goes before C; E keeps its third place. No pair is ordered both ways and no cycle arises. The gather's own corrections of Appendix I (`Specification/appendices/changes.tex`), owed by D and C, went into D's and C's commits, before E's patch, which edits the same file at its own lines.

## Conflicts

None. Every hunk of the three patches applied cleanly with `git apply --3way --index`: C's two lines of `suite-compiled.tsv` below D's ten, and E's entry of `changes.tex` below the gather's corrections, each at its own text.

## The lines that another rung's hunks moved

- `explorations/compile-ladder/gate/suite-compiled.tsv`: D's three lines above C's move C's `tests/NonValueBelowValueTypeWalk.fss` and `tests/NonValueOfValue.fss` to `:137-138` on the merged tree (`:134-135` on C's branch); F-445 cites them there. C's two lines move D's lines below `:136` by two: `tests/OverloadSingleParamUnbounded.fss` is at `:162`, `tests/XXXImportedCoverExportedWalk.fss` at `:227`.
- `Specification/appendices/changes.tex`: the gather's corrections (C's sentence, 3 lines to 7; D's two, 6 lines to 3 and 4 to 2) move E's entry "A wider declaration that satisfies an exported function" to `:4874-4964` on the merged tree (`:4873-4960` on E's branch), its Effect, corrected, at `:4917-4933`, and R-1157's clause to `:6690` (`:6687` on E's branch).
- The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record, the rows the gather wrote, the FACTS entries and the gather's entries in `PLAN.md` cite the merged tree.

## The tests on the merged tree

The build of the merged tree (`ant compileAll` on the code of `d371fc0b91`, 'BUILD SUCCESSFUL', the caches started again, empty) and the library order (five compiles, rc 0, five jars) came first. Then each landed rung's tests, as the rung last ran them:

- Walk, one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh .../tmp/gather/h1` on `ProjectFortress/tests/CrossComponentDispatchWalk.fss`, `XXXImportsReturnRuleWalk.fss` with its `.test`, `XXXVarargsBesidePlainWalk.fss` (D); `PostfixAfterSubscriptPower.fss`, `TypedTupleArrayLiteralWalk.fss`, `WhereBoundFunctionCallWalk.fss` with its `.test`, `GenericWhereOverloadsSameParamNameWalk.fss`, `GenericMethodBoundObjectRefusedWalk.fss` with its `.test`, `GenericBoundObjectTupleRefusedWalk.fss` with its `.test`, `XXXGenericWhereBesideUnboundedWalk.fss`, `XXXWhereBoundOwnParamMethodCallWalk.fss` with its `.test` (E):

      # harness-one 2026-12-08T08:21:07Z; tree d371fc0b91; nproc=4; load 3.49 3.36 3.40; ...
      OK (11 tests)

- `compiler_tests`, one call, the compile and link tests first: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh gather38c ProjectFortress/compiler_tests` on D's 22 files (`CoverWiderApi.test`, the five `...Link.test`, `CoverWiderCall`, `CoverWiderArm`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentDispatch`, `CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchArity`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchGeneric`, `XXXExportCoverWiderReturn` and the five `XXX` run tests) and C's five (`ConditionalParentExclusionChecker`, `ConditionalParentExcludesChecker`, `OverloadConditionalExtensionChecker`, `XXXNonValueBelowValueTraitChecker`, `XXXOverloadConditionalExtensionTwoPathsRefused`):

      Saw expected failure (Exit code != 0)
      OK (48 tests)

- `one_library_tests`, one call, `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh gather38c1 ProjectFortress/one_library_tests` with `OneLibraryComponents.test` first, then `OneLibraryHalf.test` and `OneLibraryVarargsCount.test`, which build the components that the promoted run tests run, D's `OneLibraryCrossComponentVarargsReachLink.test`, `OneLibraryRunHalf.test`, `OneLibraryRunVarargs.test`, C's `AbbreviatedArrayExtendsOneLibrary.test`, and D's `OneLibraryCrossComponentVarargs.test` and `XXXOneLibraryCrossComponentVarargsReach.test`:

      . run ProjectFortress/one_library_tests/AbbreviatedArrayExtendsOneLibrary (807ms) holder
      OK (25 tests)

No whole track ran: the gate's `testFast` and `testSystem` run them on this code.

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (rung E edits walk): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos` from 08:19 to 08:39 UTC on `d371fc0b91`'s code, while the merged tree's tests and the specification's build ran beside it:

      demos: 52 run, 51 reached their end
      EXIT=0

  `Generator2Demo` stopped, 'IntegerOverflow' at `Library/FortressLibrary.fss:3730`, `ProdReduction`'s `join`, over its random data: R-986, which the gate's runs and the base share (the row's claim: a run whose first fifty or so numbers hold no zero overflows). Run again alone on the same code under the driver's limit, `timeout -k 15 600 ../../bin/fortress Generator2Demo.fss` from `ProjectFortress/demos`, it reached its end, rc 0 and no "fail" in its output, 'max sum of subs of x filtered by flat4 and ascending = 4'. So no demo stops by the batch's change, and E's reserved point "a demo that no longer reaches its end" is not reached. The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

The specification, built once on `main`'s text after its last edit, E's commit `d371fc0b91` (`cd Specification/fortress && ./ant genSource && ./ant tex`): 'BUILD SUCCESSFUL' twice, and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0. The PDF is copied to `tmp/gather/fortress-batch-38c.pdf` for the commit stage; the build's files were removed. E's skeptic's box (`Specification/basic/components/source-code.tex:372-381`) prints in it, "The sentence adds the return clause of the sentence before it, which that check did not ask."

## Rows opened

| Row | Rung | Section | Claim |
|---|---|---|---|
| 1306 | D (skeptic) | 5 | a compiled call whose chosen declaration is generic, its static arguments inferred, never runs another component's more specific plain declaration (`compiler_tests/XXXCrossComponentDispatchGenericReach.test`) |
| 1307 | D (skeptic) | 5 | a compiled call never runs another component's more specific functional method (`compiler_tests/XXXCrossComponentDispatchMethod.test`) |
| 1308 | D (skeptic) | 5 | compiled against the one library, a call whose chosen declaration has a varargs parameter never runs another component's more specific plain declaration (`one_library_tests/XXXOneLibraryCrossComponentVarargsReach.test`) |
| 1309 | D (skeptic) | 4 | under walk a call at a `ZZ32` runs `f(xs: Object...)` beside `f(x: ZZ32)` (`tests/XXXVarargsBesidePlainWalk.fss`) |
| 1310 | D (skeptic) | 5 | a compiled call never runs another component's more specific declaration of another number of parameters (`compiler_tests/XXXCrossComponentDispatchTupleParam.test`) |
| 1311 | D (skeptic) | 4 | walk loads a unit whose two imports break the Return Type Rule, and runs the more specific body (`tests/XXXImportsReturnRuleWalk.fss`) |
| 1312 | C (skeptic) | 3 | the compiled checker accepts an object expression that extends a value trait; reproducer none, since no gated test passes while the checker accepts it |
| 1313 | E (skeptic) | 2 | under walk, a dotted call of a generic method runs where its argument breaks the method's own `where` clause (`tests/XXXWhereBoundOwnParamMethodCallWalk.fss`) |
| 1314 | E (skeptic) | 4 | under walk, a generic declaration whose `where` clause bounds its static parameter is refused at load beside the same declaration without the clause (`tests/XXXGenericWhereBesideUnboundedWalk.fss`) |
| 1315 | E (skeptic) | 2 | the compiled checker accepts a tuple of numerals at a type parameter bounded by `Object`; reproducer none (F-103) |

Each was added with `ledger.py add` from its rung's `record.md`, its placeholder (`NEW-D-1` to `NEW-D-6`, `NEW-C-1`, `NEW-E-1` to `NEW-E-3`) replaced by its number in the rung's REPORT.md and SKEPTIC.md before the rung's commit; no test or code file cited a placeholder.

## Rows rewritten or noted

- R-1257 (D): not small; the rung's whole new line, its reproducer `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled.test`, the code generator naming the component's generic dispatch template (`CodeGen.java:4764` at `2c6e4b5c6a`).
- R-1130 (D): its notes' last sentence, "The gate's step 7 ... leaves this program out of its list", made false by D's addition of the program to step 7's list (`suite-compiled.tsv:162`), now says that the row does not reproduce at `bec5d583c4` and that step 7 lists it; the claim stands until his answer (D.worker.1, below).
- R-1087 (C): the rung's whole new line, the prelude's crash on an abbreviated array type in an `extends` entry added.
- R-115 (C): noted, the compiled checker refuses a reference object below a value trait too.
- R-1157 (E): not small; the rung's whole new line.
- R-871 (E): the rung's whole new line; walk now loads and runs the `h` pair by each clause.
- R-1025 (E): noted, an array literal inside a tuple is built at an assignment too.

## Rows closed

Each by its rung's commit on `main` and its test, which passed on the merged tree above (`51295ef063`):

- D, `aa0f065bd9`: R-1098, `compiler_tests/CoverWiderCall.test` (also `one_library_tests/OneLibraryRunHalf.test`, `OneLibraryRunVarargs.test`); R-1266, `compiler_tests/XXXExportCoverWiderReturn.test`; R-1141, `compiler_tests/CrossComponentDispatch.test` (also `CoverWiderArm.test`); R-1265, `compiler_tests/CallerOverloadArm.test` (also `CallerOverloadArmCovered.test`); R-1143, `compiler_tests/CrossComponentCoveredTie.test` (also `CrossComponentCoveredTieSwapped.test`).
- C, `fb99b32ee9`: R-1240, `compiler_tests/ConditionalParentExclusionChecker.test`; R-1302, `compiler_tests/OverloadConditionalExtensionChecker.test` (the skeptic's repair of its readings, `7530a7e963` on the branch, with `XXXOverloadConditionalExtensionTwoPathsRefused.test`); R-1252, `compiler_tests/ConditionalParentExcludesChecker.test`; R-1259, `compiler_tests/XXXNonValueBelowValueTraitChecker.test`; R-1260, `one_library_tests/AbbreviatedArrayExtendsOneLibrary.test`.
- E, `d371fc0b91`: R-1163, `tests/PostfixAfterSubscriptPower.fss`; R-1105, `tests/TypedTupleArrayLiteralWalk.fss`; R-1256, `tests/WhereBoundFunctionCallWalk.test`; R-1248, `tests/GenericWhereOverloadsSameParamNameWalk.fss`; R-1247, `tests/GenericMethodBoundObjectRefusedWalk.test`.

Not closed: R-1257 and R-1157, not small; R-471, which E's change answers, stays open until its cases have gated tests (E.worker.1, below). `ledger.py landing-check bec5d583c4` printed 'bec5d583c..HEAD: no finding'.

## FACTS entries

- D: F-444 added ("A compiled call dispatches over every visible declaration of its name below the declaration that the checker names ..."), the landed form with the skeptic's limits of the set, its detail in D's REPORT.md, "1. What changed and why", and SKEPTIC.md, "The fixes"; F-390, F-443 and F-381 rewritten (a compiled `println` of a number runs against the one library; the promoted tests' names), F-408 (the order by place decides the body across components only where the dispatch keeps the checker's set) and F-433 (R-1257's run pairs).
- C: F-445 added ("The compiled checker refuses a declared trait or object without the modifier `value` that extends a value trait ..."); F-255 rewritten (the ancestors, the inherited `excludes` clauses and a provider's readings read a conditional parent where its constraints hold, the readings as C's skeptic repaired them, its detail in C's SKEPTIC.md, "The fix"), F-268 (an abbreviated array type in an `extends` entry, R-1087 under the prelude).
- E: F-446 added ("Under walk, a generic function's own `where` clause bounds its instances ...") and F-447 ("Under walk, an argument outside a generic's written bound is a type error ..."); F-363, F-369, F-253 and F-265 rewritten (R-1163, R-1105, R-1247 and R-471's cases).
- Step 7: F-235 re-mapped, `TypeAnalyzer.scala:601-621` to `:607-627` and `:994-1024` to `:1000-1030`, by C's hunks of that file (`git diff -U0 bec5d583c4 HEAD`: `@@ -526,0 +527,4 @@`, `@@ -528,2 +532,6 @@`, `@@ -546,2 +553,0 @@` above both, and `@@ -1023 +1029 @@` inside the second, the signature of `condition`, found again by its words). No other entry cites a line of a file that the batch's diff moves: every other citation of a changed file is at a commit or above every hunk.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung D, `rung-compiled-dispatch-components` (`aa0f065bd9`)

- One launch. Fixes, each test first: `984b73ce80`, a call whose chosen declaration takes static arguments, written or inferred, keeps the checker's set, since a caller's overload method with a generic member died, 'Unable to read serialized data' (`compiler_tests/CrossComponentDispatchGeneric`); `3d621e5823`, a call with a type assumption among its arguments keeps it, since the dispatch ran the declaration at the run-time type (`CrossComponentDispatchAssumption`); `b3d243863a`, where a declaration with a varargs parameter is applicable or would be added, since the overload method failed verification under the one library (`one_library_tests/OneLibraryCrossComponentVarargs`); `2b736ecd32`, `CodeGen.forwardToMember`, a member's method for a parameter count that it alone has, since the call died 'NoSuchMethodError' (`CrossComponentDispatchArity`). Corrections: `90c4488a60` (the `XXX` tests of the cases left unreached and of walk's varargs defect), `b8a191f965` (the record and REPORT.md section 11), `77f69215a5` (walk's `XXXImportsReturnRuleWalk` and R-1311).
- No contested ruling.
- `leftForGather`: the six new rows, added (1306 to 1311 above); the Appendix I sentences made false, corrected with the words that D's `record.md` gave: `changes.tex:4095-4097` and `:6675-6676` on the merged tree, in D's commit, and E's Effect at `:4917-4933`, in E's commit, its departures sentence kept for rows 448, 769, 834 and 841, the cover's and the call's landed forms stated before it (each clause read against `ExportChecker.scala:617-640` and D's REPORT.md, section 3); the FACTS sentences, rewritten (F-390, F-443, F-381, F-408); P-182's sentence on R-1098 is the record-landing workflow's (below). `changes.tex:3068-3071` stays true (R-1257 open).
- The gather's corrections: R-1130's notes (above); F-433's tests.

### Rung C, `rung-checker-conditional-parents` (`fb99b32ee9`)

- One launch. Fix: `7530a7e963`, a provider's reading is skipped only where a reading whose constraints it holds provides the same declarations, since a declaration reached under two constraints was checked under whichever came first (`compiler_tests/OverloadConditionalExtensionTwoPathsRefused.fss` with `XXXOverloadConditionalExtensionTwoPathsRefused.test`). Corrections: `94458983e7` (the record's finding 2, R-1259's hand-over on object expressions, R-1312, R-1302's close, a test's citation).
- No contested ruling.
- `leftForGather`: R-1312 added, R-1087 rewritten and R-115 noted; R-1302 closed by C's commit on `main`, which holds both `da09461552` and the repair `7530a7e963`, its repair's test passing on the merged tree. The Appendix I sentence made false, corrected in C's commit with the record's words: `changes.tex:239-245` (each clause read against `TypeAnalyzer.scala:1029-1053`, `:527-538` and `:1084-1100`).

### Rung E, `rung-walk-evaluator-where` (`d371fc0b91`)

- One launch. No fix of the code. Corrections: `7ac941dd04` (R-471's first case gated, `tests/GenericBoundObjectTupleRefusedWalk.fss`), `324367d706` (rows 1313, 1314 and 1315 with their tests where one can pass, the record's reach of R-1105 and R-1025's note), `1fd6b0c202` (the export section's box names the return clause), `432995bdcf` (the citation of `trait-parameters.tex:351-352`).
- No contested ruling.
- `leftForGather`: rows 1313, 1314 and 1315 added, in the sections `record.md` named; R-1025 noted. R-1315's compiled expected-failure checker test is not written: an `XXX` compile test whose program compiles is red (F-103), so no gated test can pass while the checker accepts the program; its row keeps reproducer `none`, and its test goes with the checker rung that fixes it, on the list for the batch after (E.skeptic.3, below). The specification's one build checked the skeptic's box (above).

### Text mismatches

None. E's text of the export rule and D's code agree once E's Effect is corrected to D's landed cover and call; the case that the cover reads under the Return Type Rule alone, where either declaration has static parameters, is stated there, read in the code (`ExportChecker.scala:630-639`, `returnBelow`), with no run that shows a component that it lets through and so no row. No rung's text names C's or E's other changes: `grep -rn '~1240\|~1302\|~1252\|~1259\|~1260\|~1163\|~1105\|~1248\|~1256\|~1247' Specification --include=*.tex` prints nothing.

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md, none of them only the word "committed", and no rung had a repair round, so no `journal-text.py` command ran. E's branch carries its `decision-record.md`, landed in E's commit; no rung has a JUDGE.md. Each `record.md` was folded and not landed.

## Not landed

None: every rung of this batch was approved and landed.

## Handover lines

- Rung D: Rung D (climb batch 38c) on `wip/rung-compiled-dispatch-components` at `5520e6073b`: the one library's six api prints struck, a compiled call of a covered api declaration names the declaration above it, the cover's return clause, a compiled call's dispatch over every visible declaration below the chosen one across components, and a caller's overload method's plain arms: R-1098, R-1266, R-1141, R-1265 and R-1143 fixed; R-1257 not small, open with two expected-failure run pairs; ten programs joined step 7's list; R-1130 does not reproduce at the base.
- Rung C: Rung C (climb batch 38c) on `wip/rung-checker-conditional-parents` at `d5b9919e88` and this file: the checker's ancestors, inherited `excludes` clauses and a provider's overloading check read a conditional parent where its constraints hold, the checker refuses a non-value type below a value trait in walk's words, and an abbreviated array type in an `extends` entry is read as its trait: R-1240, R-1302, R-1252, R-1259 and R-1260 fixed; two walk refusal tests joined step 7's list; count and distance unchanged at 0; the checker's time unchanged.
- Rung E: Climb batch 38c rung E (`wip/rung-walk-evaluator-where`, `f2fbdbd575`): walk applies `a[1]^2!`, builds a typed tuple's array literal, checks and keys a generic function's where clause, and gives a type error for an argument outside a written bound (R-1163, R-1105, R-1256, R-1248, R-1247 closed; the last also answers R-471's cases); R-1157 not small, its line rewritten; the export section states the note's cover rule (`revival-export-cover`); walk's suite 946, 0 failures.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list). Lines are on the merged tree unless a commit is named.

### Rung D

- The fix as made: `ExportChecker.scala:613-672` (`coveredBy`, `returnBelow`, `uncoveredIn`, `uncoveredAbove`); `STypesUtil.scala:1230-1261` and `:1295-1297` (`reachedOverloadings`, the skeptic's varargs and `assumesType` conditions, `rewriteApplicand`); `CodeGen.java:1861-1949` (`callStaticSingleOrOverloaded`, `coveredApiCallTarget`, `apiDeclarationAbove`, `plainForCover`, `setCallTargets`), `:9019-9038` and the skeptic's `forwardToMember` (`:9051-9071`); `OverloadSet.java:2804-2864` (`CallTargets`, `AmongApis.invokeParticularMethod`) and `TaggedFunctionName.getA` (`:127`). The set stays the checker's at a call with static arguments, a type assumption or a varargs declaration.
- Each test failing on the base and passing after, with the verifier on: D's REPORT.md, section 2, and SKEPTIC.md, "The fixes"; promoted `XXXOneLibraryRunHalf.test` to `OneLibraryRunHalf.test` and `XXXOneLibraryRunVarargs.test` to `OneLibraryRunVarargs.test` (`1a78508a49` on the branch); seven new `XXX` tests (`90c4488a60`, `77f69215a5`).
- The six api prints: `Library/FortressLibrary.fsi:2737-2742` at `bec5d583c4`, struck; `OneLibraryRunHalf` ('1/2') and `OneLibraryRunVarargs` ('4 2 2 0') pass ('OK (25 tests)' above).
- Each site where a compiled call names an api declaration's method: D's REPORT.md, section 3's table (the direct call `CodeGen.java:1861` and the plain arm `OverloadSet.java:2832` name the declaration above; the generic, at-template-params and varargs arms do not; a reference as a value, R-448), and the skeptic's `forwardToMember`.
- Rows not small: R-1257, its whole new line (above); the cases the dispatch leaves unreached, R-1306, R-1307, R-1308 and R-1310.
- Programs of the compiled tracks that change their verdict or output, besides the rung's tests, and components that the export check now refuses: none ('Tests run: 1991, Failures: 0' in `ant testQuick` and 'Tests run: 83, Failures: 0' in `ant testOneLibrary` on `2b736ecd32`'s code; `compiler_tests/AsIfApiTraitCompiled` 'PASS' on the base and after; no component refused besides `XXXExportCoverWiderReturn`).
- Step 7's runner on the three walk programs: `ImportedCoverMeetRuleWalk.fss` and `XXXImportedCoverExportedWalk.fss` pass under both libraries; `DottedStaticArgsPlainBesideGenericWalk.fss` fails under the one library ('java.lang.AbstractMethodError', R-1140) and the prelude ('FAIL:  plain =/= generic', R-1257). The ten programs added to `suite-compiled.tsv` (`5520e6073b` on the branch) pass under `one`.
- The stages and the checker's time: count equal to `climb-batch-38b/gate/checker-count.txt`, '#total 0'; distance 'DISTANCE SAME   0'; count timed 71.1 s on the base and 74.0 s on the change (worker), 85.98 s and 80.70 s (skeptic), on the worker's head; no stage ran after the skeptic's fixes, so the gate's tables are the record.
- The sentences of the specification made false: `changes.tex:4091-4096` and `:6580-6585` at the base, and E's `:4921-4928` on its branch; corrected by the gather (above).
- Open rows that cite a file edited stay (P-180; fork X3): D's REPORT.md, section 10.
- Files edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv` (step 10); the walk twin `tests/CrossComponentDispatchWalk.fss` and its `test_library` apis; the skeptic's `tests/XXXVarargsBesidePlainWalk.fss`, `tests/XXXImportsReturnRuleWalk.fss` and `.test`, and `test_library/ImportsReturnRuleA.fsi`, `.fss`, `ImportsReturnRuleB.fsi`, `.fss`.
- Reserved points of the section (a model line; a program of the compiled tracks that changes its verdict or its output, besides the rung's tests and the promoted run tests; a compile of the one library's fourteen components that stops; a component that the export check now refuses): none reached.

### Rung C

- Each row's fix as made: R-1240, `TypeAnalyzer.ancestors` with `heldConditionalParents`, `holds` and `condition` (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:1029-1053`); R-1302, `OverloadingChecker.checkProvider` (`OverloadingChecker.scala:527-609`, the skeptic's repair `:579-582`); R-1252, `TypeAnalyzer.excludesClause` and the exclusion test's `checkEC` (`TypeAnalyzer.scala:527-538`, `:1084-1103`); R-1259 and R-1260, `TypeHierarchyChecker.checkDeclComprises` (`TypeHierarchyChecker.scala:311-314`, `:288-293`).
- Each test failing on the base and passing after: 'Tests run: 4,  Failures: 4' and 'Tests run: 2,  Failures: 2' on the base before the first edit, R-1302's expected failure still green after R-1240's fix and red after its promotion (C's REPORT.md, "Runs: the failure on the base, the pass after"); promoted `XXXConditionalParentExclusionChecker`, `XXXOverloadConditionalExtensionChecker` and `XXXConditionalParentExcludesChecker`; new `NonValueBelowValueTraitChecker` with `XXXNonValueBelowValueTraitChecker.test`, `one_library_tests/AbbreviatedArrayExtendsOneLibrary`, and the skeptic's `OverloadConditionalExtensionTwoPathsRefused` with its `XXX` test; `ant testQuick` 'Tests run: 1952, Failures: 0' on `7530a7e963`'s code.
- The readers of the conditional-extension report's section 10 changed and left: C's REPORT.md, "The readers of section 10, changed and left"; `ExclusionOracle` is constructed by no code (`ExclusionOracle.scala:48`; C.worker.1, below).
- Types below a value trait without `value`: none in `Library/` (outside `Library/incomplete/`), `ProjectFortress/LibraryBuiltin/` or the compiled test folders; walk's `tests/NonValueBelowValueTypeWalk.fss` and `tests/NonValueOfValue.fss` are now refused compiled in walk's words and join step 7's list (`suite-compiled.tsv:137-138`); an object expression below a value trait is still accepted (R-1312).
- The stages and the checker's time: count equal to `climb-batch-38b/gate/checker-count.txt`, distance 'DISTANCE SAME   0' on `bea7b62fae`; count timed 1m21.996s base, 1m21.016s change (worker), 1m51.388s and 1m54.921s (skeptic), tables and `run.txt` equal; no stage ran after `7530a7e963`.
- The sentence of the specification made false: `changes.tex:239-241` at the base; corrected by the gather (above).
- Open rows that cite a file edited stay (P-180; fork X3): C's REPORT.md, "Open rows that cite the edited files".
- Files edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv` (step 10).
- Reserved points of the section (a model line; a line of the library or a team test whose verdict under the checker changes; a type of the prelude that the checker now refuses): none of the three; one related point reached, C.reserved.1, below.

### Rung E

- Each row's fix as made: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1235-1262` (R-1163); `values/Coercions.java:320-353` (R-1105); `values/FGenericFunction.java:108-152` (R-1256); `values/GenericFunctionOrMethod.java:73-115` and `values/GenericConstructor.java:172-198` (R-1248); `EvaluatorBase.java:144-150` (R-1247).
- Each test failing on the base and passing after: 'Tests run: 6, Failures: 6' at `bec5d583c4` (E's REPORT.md, section 2); promoted `XXXPostfixAfterSubscriptPower`, `XXXTypedTupleArrayLiteralWalk`, `XXXGenericWhereOverloadsSameParamNameWalk`, `XXXWhereBoundFunctionCallWalk` with its `.test`; new `GenericMethodBoundObjectRefusedWalk`; the skeptic's `GenericBoundObjectTupleRefusedWalk` and two `XXX` tests.
- Rows not small: R-1157 ('Missing value: + in environment' at `types/FTraitOrObjectOrGeneric.java:161` via `types/FTypeGeneric.java:96-105`), its whole new line.
- Lines of a test that changed: `WhereBoundFunctionCallWalk.fss` (the call moved into a top-level variable, its key 'Ob must subtype A' unchanged) and `GenericWhereOverloadsSameParamNameWalk.fss` (asserts in place of a print); no line of a team test changed.
- Walk's suite: `ant testSystem` at `08a1c4ead0`, 'Tests run: 230/235/238/243, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL', 946 tests; the skeptic's three test files make 949 at the gate.
- The sentences of the specification made false: the new entry's Effect on R-1098 and R-1266 once D lands; corrected by the gather (above). R-1157's clause (`changes.tex:6690`) stays true.
- The export section's passage before and after, in the revision form: `Specification/basic/components/source-code.tex:361-381`, its box naming the return clause (`1fd6b0c202`); its entry `changes.tex:4874-4964`, naming rows 448, 769, 834 and 841 on the merged tree.
- Open rows that cite a file edited stay (P-180; fork X3): E's REPORT.md, section 13; R-471 answered by the R-1247 change (E.worker.1, below).
- Files edited: only under `interpreter/evaluator/`, `ProjectFortress/tests/`, `Specification/` and `explorations/`; none beyond the section's list.
- Reserved points of the section (a model line; a program of walk's suite that changes its verdict, besides the rung's tests; a value that walk prints that changes; a demo that no longer reaches its end): no model line, no program of walk's suite, and the demos as above; values and refusals reached, E.reserved.1 to E.reserved.3, below.

### The reserved points filed

Each landed with its default, as landed, by the manual's rule for a reserved point (`explorations/coordinator/climb-batch-workflow.md`, "Reserved points."); none is consequential (no model line; no line of the library that microGPT calls), so none is an entry of `PLAN.md`.

- C.reserved.1: under the compiler's prelude, an abbreviated array type in an `extends` entry, as `object O extends Holder[\RR64[3]\]`, now crashes the checker, 'RuntimeException: Not in the trait table: CompilerLibrary.Array1', where the base refused it, 'Type O excludes Holder but it extends Holder.' (the worker's probe `AbbrevObjOnly`, C's REPORT.md, "Old code against new"), by `TypeHierarchyChecker.checkDeclComprises` reading the entry through the normalizer (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:288-293`); R-1087 holds the crash. Default: as landed.
- E.reserved.1: values that walk prints change: `V[1]^2!` prints 1036 where walk stopped, 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.'; an array literal inside a typed tuple binds and its sums print, at a local, a `var`, an assignment, a parameter and a field, where walk refused it; two generic overloads whose `where` clauses differ print 'A 1, B 2' where the base printed 'A 2, B 2' and 'A 1, B 1' by the order of the declarations (`explorations/compile-ladder/rung-walk-evaluator-where/SKEPTIC.md:35-41`, `:50`), by `Evaluator.forMathPrimary` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1235-1262`), `Coercions.coerceTuple` (`values/Coercions.java:320-353`) and `GenericFunctionOrMethod.GenericComparer` (`values/GenericFunctionOrMethod.java:73-115`). Default: as landed.
- E.reserved.2: programs that walk ran are now refused: `f[\T\](x: T) where { T extends A } = 1` beside `f(x: B) = 2`, `A` and `B` unrelated, refused at load, 'fails the Meet Rule', where the base printed 'A 1, B 2' (the compiled checker accepts the pair, R-871); a generic functional method's call that breaks its own `where` clause, `g(Ot, Ob)`, 'Failed to find any matching overload'; a generic function's call that breaks its clause, 'Ob must subtype A', '(ZZ32,ZZ32) must subtype Object' (`SKEPTIC.md:43-48`), by `FGenericFunction.checkWhere` (`values/FGenericFunction.java:108-152`). Default: as landed.
- E.reserved.3: messages that walk prints change: an argument outside a generic's written bound gives 'Unification error: Cannot unify ZZ32 with Shape, the bound of T' where walk printed '** bug! Meet(ZZ32, Shape) not a singleton: []' or 'Actual type ZZ32 out of bounds for variable T', and R-471's cases give 'Cannot unify (ZZ32,ZZ32) with Object, the bound of T' (`SKEPTIC.md:54-56`), by `BoundingIntervals.joinPut` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:144-150`). Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Each was read against POSITIONS, FACTS, its ledger row, the batch record's forks and the batch workflow's manual before it was filed. None holds a launch. The list for the batch after is phase 4's list "Beside the steps" (PLAN, "Where we stand", "Next"); this gather's clauses close its lines "The checker" and "Walk", each opening "Climb batch 38c's gather adds".

| Items | Where | Entry, by its opening words |
|---|---|---|
| D.worker.1, D.skeptic.1 | "Off the path, parked", "Climb batch 38c, listed for his review": no entry says whether a row whose defect does not reproduce at its base closes with no fixing commit or is rewritten; the ledger template defines `FIXED` by a landed commit and `RETIRED` by a source's claim falsified | "D.worker.1 and D.skeptic.1 of climb batch 38c's rung D (R-1130), asked" |
| C.worker.1, C.skeptic.1 | "Off the path, parked", "Climb batch 38c, listed for his review": no entry rules on the team's dead code in the checker | "C.worker.1 and C.skeptic.1 of climb batch 38c's rung C (R-1252), asked" |
| C.worker.2, C.skeptic.2 | settled by P-38 (the compiler prelude's defects go with it at the switch-over) with phase 4's step 4 line, which lists R-1087's crash under the prelude among them; the program is invalid there either way; R-1087's new line holds the case; no work owed | not filed |
| E.worker.1, E.skeptic.1 | settled by P-180 (a ledger row records a defect until its fix lands) and fork X3 (no row is fixed without its test), as climb batch 38c's merged-diff review read them, taking the gather's entry out of "Climb batch 38c, listed for his review": R-471 closes by `d371fc0b91` once its cases have gated tests, which `tests/GenericBoundObjectTupleRefusedWalk.fss` holds for the first; its work, the tests of the `()`, arrow and `Index` cases, on the list, phase 4, "Walk" | "review-routed.1, R-471's other cases" |
| E.worker.2, E.skeptic.2 | settled by P-180 (a row records a defect until its fix lands, and a batch fixes it) and fork X3 (a row not small stays open with its whole new line); its work on the list, phase 4, "Walk" | "R-1157, an object whose `opr` static parameter names its own operator method" |
| E.skeptic.3 | settled by F-103 (an `XXX` compile test whose program compiles is red, so no gated test can pass while the checker accepts R-1315's program) and P-102 (the fixing rung writes its test first); its work on the list, phase 4, "The checker" | "R-1315, a tuple of numerals accepted at a type parameter bounded by `Object`" |
| C.reserved.1, E.reserved.1, E.reserved.2, E.reserved.3 | landed at their defaults by the manual's rule for a reserved point, not consequential (above) | not filed |

### The gather's own points

None. No rung's specification text disagrees with another rung's code once the gather's corrections are in (above).

### Not put into `PLAN.md`

None.

## Left for the coordinator

- Step 7's list (`explorations/compile-ladder/gate/suite-compiled.tsv`), as `explorations/coordinator/CLIMB-BATCH-38.md`, "After the landing", gives it after run 3: D's runs of step 7's runner on its three programs are done, the two that pass put on the list in D's commit (`tests/ImportedCoverMeetRuleWalk.fss` at `:102`, `tests/XXXImportedCoverExportedWalk.fss` at `:227`), and `tests/DottedStaticArgsPlainBesideGenericWalk.fss` stays off (R-1257, R-1140). E's run on `OprParamMethodWalk.fss` is not due: R-1157 stays open, no `tests/OprParamMethodWalk.fss` exists, and the list keeps `tests/XXXOprParamMethodWalk.fss` (`:235`); it falls due with R-1157's fix (E's REPORT.md, section 4). The list's header (`suite-compiled.tsv:8-10`) still says that `tests/OverloadSingleParamUnbounded.fss` is left out for row 1130, which D's commit made false by listing it (`:162`); the gate's commit stage, which rewrites the list, or the coordinator rewords it.
- P-182's sentence "A compiled call that names an api declaration whose component meets it only by a wider one dies today (R-1098)" is false since D's commit (`compiler_tests/CoverWiderCall`), for the record-landing workflow, as the batch record's "For the record-landing workflow" gives it; `ledger.py landing-check` does not report it. F-39's sentence on R-1157 stays true.
- The skill's passages that the batch makes false, for the skill writer, as the batch record's "For the skill writer" lists them: `references/compiler.md`, "What the compiled path cannot compile yet", its sentences on a compiled `println` of a number against the one library (R-1098, closed by D) and on an abbreviated type in an `extends` clause (R-1260, closed by C; under the prelude the checker now crashes on it, R-1087).

## PLAN.md and review-queue.md lines that name a closed row

Printed after `51295ef063` by `N=$(git diff -U0 bec5d583c4d0a4236250dd82b08d029f134efff4 HEAD -- explorations/fortress-gap-ledger.md | sed -n 's/^+| \([0-9]\{1,\}\) | .* | \(FIXED\|DUPLICATE\|RETIRED\) | .*/\1/p' | sort -un | paste -sd'|'); [ -z "$N" ] || grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md`, the closed rows being 1098, 1105, 1141, 1143, 1163, 1240, 1247, 1248, 1252, 1256, 1259, 1260, 1265, 1266 and 1302. None is changed here; each is for the coordinator's pass at the landing:

- `explorations/coordinator/PLAN.md:46` (R-1098, R-1302, R-1240, R-1252): phase 4's step 1, "**Climb batch 38c**, run 3 ... a compiled call's dispatch over every visible declaration, with R-1098, `println` of a number, by P-182; the checker's conditional parents, with R-1302, ... after R-1240 and beside R-1252; ...", states the run as to come; it landed and the four rows are closed.
- `explorations/coordinator/PLAN.md:50` (R-1098): step 2's first item, "The ladder run again on climb batch 38c's landed tree ... and run 3 takes R-1098 (wall 1)": R-1098 is closed; the ladder's run again stays due.
- `explorations/coordinator/PLAN.md:87` (R-1098): "The checker" line of the list for the batch after, "R-834 with R-1098": R-1098 is closed; R-834 stays.
- `explorations/coordinator/PLAN.md:89` (R-1098): "The code generator" line, "varargs' run test, `one_library_tests/XXXOneLibraryRunVarargs`, with R-1098 behind it": the test is promoted to `OneLibraryRunVarargs` by D and R-1098 is closed; R-1086, R-1228 and R-1085 stay.
- `explorations/coordinator/PLAN.md:508` (R-1252): the gather's entry C.worker.1 names R-1252 as the row its item came from; the row is closed, the question stands.
- `explorations/coordinator/PLAN.md:509` (R-1247): the gather's entry E.worker.1, "rung E's change for R-1247": the row is closed, the question on R-471 stands.
- `explorations/coordinator/review-queue.md:15` (R-1098): "**The batch after the three runs of climb batch 38** (... phase 4's list "Beside the steps", which climb batch 38's runs take from: R-1098, by P-182)": R-1098 is closed.
- `explorations/coordinator/review-queue.md:1303` (R-1098): item 616, "R-1098 stays open as a gap of the code generator, its repair the coordinator's proposal that he answered "OK" ...": the repair landed in D and R-1098 is closed.
- `explorations/coordinator/review-queue.md:1413` (R-1141, R-1143): item 419, its home "F-408; R-1136, R-1141, R-1142, R-1143, R-1144, R-1145, R-1146, R-1147": R-1141 and R-1143 are closed by D.

## Revival changes, for the skill writer

### Rung D, `rung-compiled-dispatch-components`: the compiled call's dispatch across components and its call of a covered api declaration

**The change.**

- The team's library api declared `print`, `println` and `errorPrintln` at `Number` and at `Boolean` (`Library/FortressLibrary.fsi:2737-2742` at `bec5d583c4`), which its component meets only by the declarations at `Any` (`Library/FortressLibrary.fss:4815-4816`). The tree declares them at `String` and `Any` only; a compiled `println` of a number runs `println(Any)` (`one_library_tests/OneLibraryRunHalf.test`, '1/2'). The reason: a compiled print of a number died at run time, 'NoSuchMethodError: ... fortress.FortressLibrary.println(fortress.FortressLibrary$Number)', where walk printed it.
- The team's code generator called the api declaration that the checker chose at that declaration's own descriptor (`CodeGen.callStaticSingleOrOverloaded`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1860-1872` at `bec5d583c4`), also where the export check lets the component meet it only by a wider declaration. The tree calls the api's uncovered declaration above it, whose header the export check asks of the component, and casts the result back (`compiler_tests/CoverWiderCall`). The reason: the call died, 'NoSuchMethodError: ... CoverWiderApi.pick(com.sun.fortress.compiler.runtimeValues.FZZ32)', where walk runs the component's `pick(x: Object)`.
- The team's export check let a wider api declaration cover a narrower one under the Return Type Rule alone (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613-621` at `bec5d583c4`, Guy Steele's form of 2012). The tree also asks the covering declaration's return type to be a subtype of the covered one's, where neither has static parameters (`compiler_tests/XXXExportCoverWiderReturn`, refused). The reason: `Specification/basic/components/source-code.tex:356-361` asks it of each satisfying declaration, and without it a component's `f(x: Object): Object = "str"` met an api's `f(x: ZZ32): ZZ32`.
- The team's checker handed the code generator only the statically applicable candidates below the declaration it chose (`STypesUtil.rewriteApplicand`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1239-1244` at `bec5d583c4`), so a compiled call dispatched only over the chosen declaration's component. The tree dispatches over every visible declaration of the name below the chosen one where they span components (`compiler_tests/CrossComponentDispatch`, `CrossComponentCoveredTie`). The reason: one overload set across components (`Specification/basic/components/source-code.tex`, "Cross-Component Overloading"); the designers' static stage only optimises a dynamic dispatch (`Papers/Dispatch/body.tick:216-250`); walk runs the imported `choose(v: V)` (`tests/CrossComponentDispatchWalk.fss`), where the compiled call ran `choose(s: S)`.
- The team's caller's overload method called a member of another component at its renamed body (`OverloadSet.AmongApis.invokeParticularMethod`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2821-2823` at `bec5d583c4`). The tree calls the member's plain method, the component's dispatch method (`compiler_tests/CallerOverloadArm`, `CallerOverloadArmCovered`). The reason: the call ran 'q(Any)' where walk runs the component's narrower 'q(Narrow)', and died 'NoSuchMethodError' where the component had one body.

**Provenance.** P-181, the compiled call's dispatch over every visible declaration, and the tie-rule review's way 2a; P-182, the strike, the cover kept and the call's repair, from the dispatch-way note (`explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md`, sections 2 and 3); fork D1 of `explorations/coordinator/CLIMB-BATCH-38.md`, the defaults built; climb batch 38c, rung D.

### Rung C, `rung-checker-conditional-parents`: the checker's conditional parents, a value trait's extenders and an abbreviated array type

**The change.**

- The team's compiled checker read the modifier `value` nowhere, so it accepted a reference object below a value trait (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeHierarchyChecker.scala:273-374` at `bec5d583c4`, `checkDeclComprises`), where the team's walk refused it at load (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTraitOrObject.java:102-109`). The tree's checker refuses a declared trait or object without `value` that extends a value trait, in walk's words (`compiler_tests/XXXNonValueBelowValueTraitChecker.test`). The reason: `Specification/basic/traits.tex:957-960` requires every subtrait of a value trait to have the modifier and every object extending it to be a value object; the program compiled and ran under both libraries.
- The team's checker compared a type's `extends` entries as written with the normalized trait table (`TypeHierarchyChecker.scala:288` and `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:189`, `:210-219` at `bec5d583c4`), so it refused `object O extends Holder[\RR64[3]\]`, 'Type O excludes Holder but it extends Holder.', where the team's walk ran it. The tree reads the entry as the trait it abbreviates (`one_library_tests/AbbreviatedArrayExtendsOneLibrary`). The reason: `Specification/basic/expressions/aggregate.tex:129-137` makes `T[n]` an abbreviation of the array trait type, which written out compiled and ran.
- The readers of a type's ancestors, of its inherited `excludes` clauses and of a provider's inherited declarations read a conditional parent where its constraints hold (`compiler_tests/ConditionalParentExclusionChecker`, `ConditionalParentExcludesChecker`, `OverloadConditionalExtensionChecker`). The team's sources have no conditional extension (`Specification/appendices/changes.tex:156-262`, "Conditional extension", which records the revival's paragraph); these readers complete it, by `Specification/basic/trait-parameters.tex:386-399`.

**Provenance.** P-151, conditional extension built; P-180, defects fixed as the work goes; fork C1 of `explorations/coordinator/CLIMB-BATCH-38.md`, the defaults built, and fork X2 for the order of R-1302 after R-1240; climb batch 38c, rung C.

### Rung E, `rung-walk-evaluator-where`: walk's evaluator and where clauses, and the export rule's text

**The change.**
- The team's walk refused a postfix operator after a math primary that ends in an exponentiation, 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.' (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1255-1259` at `bec5d583c4`, the team's `d115a03b46` of 2008). The tree applies the operator to the power: `a[1]^2!` is `(a[1]^2)!` (`tests/PostfixAfterSubscriptPower.fss`). Reason: the specification refuses only a subscripting or an exponentiation after an exponentiation (`Specification/basic/operators/juxtameaning.tex:150-151`), and the compiled path runs the form.
- The team's walk ran a call of a generic function whose argument breaks the function's own where clause, and keyed the function's symbolic instance without its where clause (the team's TODO, `interpreter/evaluator/values/FGenericFunction.java:49-51` at `bec5d583c4`), so two overloads that differ only in their clauses were refused as duplicates. The tree refuses the instance, 'Ob must subtype A', skips such a declaration in an overload set, and keys the instance by its clause (`tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`). Reason: a where clause places constraints on static parameters (`Specification/basic/trait-parameters.tex:351-352`), and the compiled checker refuses the call: '[\T extends A\]T->ZZ32 is not applicable to an argument of type Ob.'
- The team's walk stopped with an internal error, '** bug! Meet(ZZ32, Shape) not a singleton: []', at an argument outside an object's generic method's bound, or a top-level function's (`interpreter/evaluator/types/TypeLatticeOps.java:42`). The tree refuses it with a type error, 'Cannot unify ZZ32 with Shape, the bound of T' (`tests/GenericMethodBoundObjectRefusedWalk.fss`). Reason: the team's walk gives that type error, its unification error (`interpreter/evaluator/types/FType.java:579-588`), for the same method declared in a trait, and a value outside the bound is no value of the parameter (`Specification-1.0-frozen/basic/types-vals-vars.tex:135-136`).
- The team's specification stated the cover of an exported function by a wider declaration only in a draft note (`Specification-1.0-frozen/basic/components/source-code.tex:362-370`); its compiled export check built the rule (`06b72ca72`, 2012). The tree's text states it (`Specification/basic/components/source-code.tex:362-371`), with each satisfying return type a subtype of the exported one's. Reason: the team's latest word on the export rule is the check's cover, which agrees with the note.

**Provenance.** Climb batch 38c, rung E: rows R-1163, R-1256, R-1248 and R-1247 under the batch's fork E1 (R-1163 by P-26, the team's later word, with R-1006's dates; the where clause by P-151); the export text by P-182, the curator's "OK" of 7 December 2026 to the coordinator's proposal that the specification's text state the note's rule, in the revision form of P-96. R-1105's change departs from no team source that says otherwise: the team's walk did not build the literal, and `Coercions.java` is the revival's.
