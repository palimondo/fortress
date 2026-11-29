<!-- Climb batch 36b's gather record, run 2 of CLIMB-BATCH-36.md: rungs F, Y, B and T applied on main in that order and why, their commits, the rows opened, rewritten and closed, the FACTS entries written, the merged tree's tests, the demos and the specification's build, the points to report, the items for the curator and where each is in PLAN.md, and each rung's revival change for the skill writer. -->

# Climb batch 36b: the gather's record

Written at the gather stage of climb batch 36b (2026-11-29), the second of the two runs of `explorations/coordinator/CLIMB-BATCH-36.md`, after climb batch 36. All four rungs of this run were approved and landed: F (the getter `asRR64` in place of `asFloat` on the one library's eight number types), Y (three run-time differences of a compiled program against the one library), B (`OPLUS`, `NAND`, `NOR` and `majority` of booleans in the one library) and T (walk's `tryatomic` passes an exit and an exception through unwrapped).

**Preconditions.** `git status --porcelain` printed nothing, and `557de08c7d8ad1545b3a89a4169417c55df74e22` is an ancestor of `HEAD` (`git merge-base --is-ancestor`, exit 0). The batch's commits start after `08f132b64749e0deca00d63283a2e0fac3ff02ab`, the `HEAD` the gather started from; the four commits between the base and it (`211c48a402`, `5c0776421d`, `0c1ee941ec`, `08f132b647`) touch only `explorations/coordinator/` (the boot note and climb batch 37's record).

**Scratch.** Each patch is `git diff 557de08c7d...<branch>`, applied on `main` with `git apply --3way --index`; each applied cleanly. Each rung's `record.md` was folded and taken out of the index and the tree in its rung's commit. The branches are left as they were.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| F | `rung-as-rr64-getter` | `90039e9508` | `dad1b1c96f` |
| Y | `rung-one-library-run-time-names` | `d4ec6fabe5` | `4939f0f149` |
| B | `rung-boolean-operators-one-library` | `42f21d6efa` | `8b4f8167fa` |
| T | `rung-walk-tryatomic-rethrow` | `9fe8c1d55c` | `95e32419c2` |

Then `e22f1d8516`, "Close the rows climb batch 36b fixed", and this record's commit.

## The rungs applied, in order

F, Y, B, T, the manifest's order. No rung lands only with another (`landsOnlyWith` is empty in this batch). F and B share three files, and the lowest line that each one's hunks edit there, read from `git diff -U0 557de08c7d...<branch>` per branch before anything was applied, is:

| File | F | B |
|---|---|---|
| `Library/FortressLibrary.fsi` | 321 | 2795 |
| `Library/FortressLibrary.fss` | 386 | 4925 |
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 19 | 24 |

Each file orders F before B, as the manifest does, so no pair is ordered both ways and no cycle arises. Y and T share no file with any other rung (Y: the run time's `Utility.java` and the second set under `ProjectFortress/src-one/`; T: walk's `Evaluator.java`), so they keep the manifest's places.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`.

## The lines that another rung's hunks moved

B's hunks land below F's in both library files, and F's net change in each is zero lines, all of it above B's first line (`git diff --numstat`: `Library/FortressLibrary.fsi` 10 in, 10 out; `.fss` 26 in, 26 out), so the lines B's records cite, `Library/FortressLibrary.fsi:2795-2798` and `Library/FortressLibrary.fss:4925-4928`, stand on the merged tree as cited (`sed -n 2795,2798p Library/FortressLibrary.fsi` prints the four declarations). B's `suite-compiled.tsv:24` follows F's added line 19 in the same file and was measured on B's branch; it now stands at `:25`. The gather re-anchored one citation that it touched itself: row 1041's `interpreter/evaluator/Evaluator.java:1453-1456` (the `catch (LabelException exc)` arm of the label block) is `:1456-1459` after T's three added lines at `:229-231`.

## The tests on the merged tree

The build of the merged tree: `ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 53 seconds'; it started both default caches folders again, so the library order ran before the compiled tests (all five compiles 'rc=0', the five jars present).

- The walk tests of the four rungs, in one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/gather/hw36b ProjectFortress/tests/AsRR64GetterWalk.fss ProjectFortress/tests/AnyNativesIntrinsicWalk.fss ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss` (none has a `.test` file):

      # harness-one 2026-11-29T20:07:34Z; tree 95e32419c2; nproc=4; load 1.49 0.72 1.14; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
      OK (5 tests)

- The compiled tests of `compiler_tests/`: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh merged36b ProjectFortress/compiler_tests HelperRaiseSingletonCompiled.test`:

      . link ProjectFortress/compiler_tests/HelperRaiseSingletonCompiled  OK (time = 4067ms)
      OK (2 tests)

- The compiled tests of `one_library_tests/`, with `FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` named first: `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh merged36b-one ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryAsRR64Getter.test XXXOneLibraryRoundNumeral.test OneLibraryOpenRangeSubscript.test XXXOneLibraryRunOpenRangeSubscript.test OneLibraryDot.test OneLibraryGenericAsString.test OneLibraryRunGenericAsString.test OneLibraryUncaughtRaise.test OneLibraryUncaughtLongFail.test OneLibraryUncaughtAsStringFails.test OneLibraryThrowRunsNoAsString.test OneLibraryHelperRaiseSingleton.test OneLibraryRunHelperRaiseSingleton.test OneLibraryBooleanOplusNandNorMajority.test`:

      OK (34 tests)

  A first call of the same list without the two compile tests that the run tests `OneLibraryRunGenericAsString.test` and `OneLibraryRunHelperRaiseSingleton.test` run (`OneLibraryGenericAsString.test`, `OneLibraryHelperRaiseSingleton.test`) failed those two with 'Could not load OneLibraryGenericAsString' and 'Could not load OneLibraryHelperRaiseSingleton' ('Tests run: 32,  Failures: 2'): a run test needs its compile test in the same call. The call above names both.

- No whole track ran: the gate's `testFast` and `testSystem` run them on this code. The rows whose test is the checker count or the distance stage: none in this batch.

- The 52 team demos under walk, after the last edit of code (F rewrites 18 of them and edits the interpreter's library; T edits walk): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/demos36b`:

      demos: 52 run, 52 reached their end
      EXIT=0

  Each of F's 18 rewritten demos (`ArrayListLong`, `BiCGSTAB`, `BiCGSTAB2`, `BirdCount1m`, `BirdCount1n`, `BirdCount1o`, `DemoGenerator22D`, `HeapShakedown`, `Integrate2`, `IntegrationStats`, `PureListLong`, `SatEx`, `aStar`, `buffons`, `mg`, `npbft`, `wordcount`, `wordcount2`) is 'END', 'rc=0' in the summary. The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

- The specification, built once on `main`'s text after the last edit under `Specification/` (`dad1b1c96f`, rung F's): `( cd Specification/fortress && ./ant genSource && ./ant tex )`, both 'BUILD SUCCESSFUL'; the log's count of reference, label and undefined-control-sequence warnings is 0, 'Output written on fortress.pdf (730 pages, 2557140 bytes).' The PDF is copied into the gather's scratch for the commit stage, as the brief asks, and the build's files are removed (`git clean -fXq -- Specification`).

## Rows opened

| Row | Rung | Placeholder | Claim |
|---|---|---|---|
| 1149 | F (its skeptic) | NEW-F-1 | compiled against the one library, a string subscripted by a left-bounded implicit range, `s[2:]`, compiles and dies at run time, 'AbstractMethodError: Receiver class RangeInternals$LeftScalarRange does not define or inherit ... left()', where walk answers the rest of the string; section 12, `NEGATIVE-VERIFIED`, reproducer `ProjectFortress/one_library_tests/XXXOneLibraryRunOpenRangeSubscript.test` |
| 1150 | B (its skeptic) | NEW-B-1 | on the compiled path a component's own top-level declaration at the parameter types of a library's boolean operator stops the code generator, 'malformed overload set not rejected'; walk runs the component's own; section 5, `CONTESTED` |

Each placeholder is replaced by its number in the rung's `SKEPTIC.md`; no test or other file cites one.

## Rows rewritten

- Row 579 (F): its claim takes `round` of a radix-point numeral, its reproducer the new `ProjectFortress/one_library_tests/XXXOneLibraryRoundNumeral.test`, its notes cut back to what holds now; the rung's line, word for word.
- Row 1121 (B): its reproducer the promoted `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss`, its notes as they stand now; the rung's line, then closed (below).
- Row 1041 (T, the skeptic's measure): its notes were at the 700-character limit, so the note that the record asked for went in through `rewrite`, the notes cut back: "Such an exit commits the `atomic` blocks it leaves, on both paths, and under walk a `tryatomic` outside `atomic`, where a `try` catches it." The cuts: the clause on the specification's scoping shortened to "The specification is silent on an exit to a label block no longer evaluated.", the clause on `LabelException` to "Codegen never throws the libraries' `LabelException` (`Library/CompilerLibrary.fss:191`).", and "(walk keeps a `w := 5` there)" dropped; the `Evaluator.java` citation re-anchored (above).

## Rows closed

All in `e22f1d8516`, each by its rung's commit on `main` and the test that passed on the merged tree (above):

| Row | Commit | Test |
|---|---|---|
| 1101 | `4939f0f149` (Y) | `ProjectFortress/one_library_tests/OneLibraryRunGenericAsString.test` |
| 1102 | `4939f0f149` (Y) | `ProjectFortress/one_library_tests/OneLibraryUncaughtRaise.test`; note: `OneLibraryUncaughtLongFail.test`, `OneLibraryThrowRunsNoAsString.test`, `OneLibraryUncaughtAsStringFails.test` |
| 1103 | `4939f0f149` (Y) | `ProjectFortress/one_library_tests/OneLibraryRunHelperRaiseSingleton.test`; note: `compiler_tests/HelperRaiseSingletonCompiled.test` |
| 1110 | `95e32419c2` (T) | `ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss` |
| 1111 | `95e32419c2` (T) | `ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss` |
| 1121 | `8b4f8167fa` (B) | `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss`; note: `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` |

`explorations/coordinator/tools/ledger.py landing-check 557de08c7d8ad1545b3a89a4169417c55df74e22`: 'ledger.py landing-check: 557de08c7..HEAD: no finding', at the first run.

## FACTS and POSITIONS entries

Written with `explorations/coordinator/tools/record.py`, each in its rung's commit, from the rung's `record.md`:

- F: F-324 rewritten (the getter `asRR64`, its tests).
- Y: F-410 added, under "The checker and the one library" (the run time's `asString`, the report of an uncaught exception, a helper's raise of an object); F-336, F-396 and F-353 rewritten (rows 1101, 1102 and 1103 out of their departures; F-353 points to F-410).
- B: F-411 added, under "Landed semantics" (the four boolean declarations); F-403's clause naming row 1121 cut.
- T: F-401's sentence on `tryatomic` rewritten, its two tests added.

No POSITIONS entry was written.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

No skeptic contested a ruling in this run, and no rung had a judge.

### Rung F, `rung-as-rr64-getter` (`dad1b1c96f`)

- `c8752ac1ca`, correction: `ProjectFortress/tests/AnyNativesIntrinsicWalk.fss:19`, where the rewrite `r: RR64 = asFloat(3)` to `r: RR64 = 3` made the assertion 'a computed RR64's ilk' false against the rung's own D4; it now reads `i.asRR64`.
- `2b4ddd4995`, correction: the defect at `strToFloat`'s `self[(n+1):]` (`Library/FortressLibrary.fss:4672`), compiled under the one library 'AbstractMethodError: Receiver class RangeInternals$LeftScalarRange does not define or inherit ... left()', the same on the base, got its home: `ProjectFortress/one_library_tests/OneLibraryOpenRangeSubscript.fss` with `XXXOneLibraryRunOpenRangeSubscript.test`, and row 1149.
- `9d9d2ea409`, correction: record.md's citation of the Working Draft's getter rule moved to `Specification-1.0-frozen/basic/traits.tex:431`.
- The gather: no correction of its own. Its skeptic's leftForGather: the skill passages that name `asFloat` (`references/revival-changes.md`, `references/library.md`) are for the skill writer (below); F-324's rewrite, row 579's rewrite and row 1149's add are done (above).

### Rung Y, `rung-one-library-run-time-names` (`4939f0f149`)

- `546aa43fb2`, defect: the second set's `FException` took the report's text in its constructor, so a throw ran the exception's `asString`, and where that `asString` failed, the throw raised its `FailCalled` and no `catch` of the thrown exception took it. The text is now taken when the report first asks for it; two tests added, `OneLibraryThrowRunsNoAsString` and `OneLibraryUncaughtAsStringFails`.
- `2a2a2c2d2c`, correction: record.md's findings and FACTS text described the text as taken in the constructor; rewritten, with the new tests and the final `ant testOneLibrary` count.
- The gather: no correction of its own.

### Rung B, `rung-boolean-operators-one-library` (`8b4f8167fa`)

- `b6175fb9cb`, correction: `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss` kept to its one comment line; two citations of REPORT.md corrected; row NEW-B-1 (now 1150) added to record.md for the compiled path's refusal of a component's own boolean operator.
- The gather: no correction of its own.

### Rung T, `rung-walk-tryatomic-rethrow` (`95e32419c2`)

- `90ed2c78e0`, correction: the late exit (row 1041) out of a `tryatomic`, which REPORT.md left unmeasured, measured by `SkTaLateExit`: new 'caught exception', 't=4'; old 'exit from nonexistent label block gone', rc=1; the `atomic` form prints 'caught exception', 't=4' on both codes. Row 1041's note, written by rewrite (above).
- The gather: no correction of its own.

### Sentences of the specification

F's REPORT.md lists eight sentences that its change makes false, each edited by the rung in the revision form (`Specification/basic-lib/numbers.tex:61-63`, `:70-71`, `:72-76`; `Specification/appendices/changes.tex:578`, the entry `revival-asfloat`, `:4951`, `:5350`, `:5418`). Y, B and T each list none. So no sentence was left for the gather to correct.

## Files written from the journal

None. Each branch carries its `REPORT.md` and `record.md` from the run's journal and its skeptic's `SKEPTIC.md`, each a review, none only the word committed; no rung had a repair round (`repaired` false for all four), so no `textCommands` line was run.

## Not landed

None: all four rungs of the run were approved and landed.

## Handover lines

Each rung's own line:

- Rung F (rung-as-rr64-getter) landed P-165's getter: the one library's eight number types declare `x.asRR64` and no `asFloat`, every use in the library, the tests and the 18 demos is rewritten, numbers.tex and Appendix I's `revival-asfloat` follow; walk's suite (909) and the onelibrary track (52) pass, the count and the distance stay 0; row 579 takes the numeral's `round` with an XXX test.
- Climb batch 36b, rung Y: rows 1101, 1102 and 1103 closed in the run time (second set's FValue, MutableFValue, FException and stub String; the shared Utility's raise reads ONLY); two expected failures promoted, four tests added (two by the skeptic's fix: a throw runs no asString).
- Climb batch 36b, rung B: the one library declares `OPLUS`, `NAND`, `NOR` over two booleans and `majority` over three, beside `<->` (`2a30121186`); row 1121 rewritten and closes; the promoted `tests/BooleanOplusNandNorMajorityWalk.fss` joins the suite on the compiled path under the one library (`728b29a9c4`); count and distance unchanged; the `NOR` sentence of `booleans.tex:293-294` still waits for the curator.
- Rung T landed walk's `tryatomic` rethrow: an exit and a Fortress exception leave a `tryatomic` that no `atomic` encloses as they are (`Evaluator.java:229-231`); rows 1110 and 1111 close by `tests/ExitOutOfTryAtomicWalk.fss` and `tests/ThrowOutOfTryAtomicWalk.fss`; testSystem 908 of 908, the atomic runs 72 of 72.

Beside them: rung F also opened row 1149, rung B row 1150 (above).

## Points to report

Each rung's points, as its worker and its skeptic reported them; none holds the push, and every step is reversible.

### Rung F

- The declarations as written: `Library/FortressLibrary.fsi:321`, `:412`, `:521`, `:585`, `:657`, `:727`; `Library/FortressLibrary.fss:422`, `:642`, `:727`, `:862`, `:971`, `:1085`, `:1193`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65`, `:131`. Every use rewritten: `Library/FortressLibrary.fss:386-387`, `:514-518`, `:727`, `:2893-2899`, `:4866`; `FortressBuiltin.fss:193`; `QuickCheck.fss:371-372`; `Random.fss:203`; `String.fss:529`; `Timing.fss:30-32`; 32 test files, 18 demos and `ProjectFortress/one_library_tests/OneLibraryDot.fss:9` (`explorations/compile-ladder/rung-as-rr64-getter/REPORT.md`, "What changed and why").
- The tests, each failing on the base and passing after: `ProjectFortress/tests/AsRR64GetterWalk.fss:24` ('Cannot find definition for method asRR64 given receiver 7: ZZ32' on the base), `ProjectFortress/one_library_tests/OneLibraryAsRR64Getter.fss:5` ('ZZ32 has no getter called asRR64' on the base); both pass on the merged tree (above).
- Walk's suite on `70c02a126a`, 909 tests, 0 failures; the onelibrary track on `229aa86b0f`, 'Tests run: 52, Failures: 0'; the 18 rewritten demos reach their end on the merged tree (above).
- The two stages on `229aa86b0f`: the count's table equals `explorations/compile-ladder/climb-batch-36/gate/checker-count.txt`, and `compare.sh` prints 'DISTANCE SAME   0'.
- The eight sentences of the specification, before and after: `Specification/basic-lib/numbers.tex:61-63`, `:70-71`, `:72-76`; `Specification/appendices/changes.tex:578`, `:2881-2971`, `:4951`, `:5350`, `:5418`.
- Files edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv:19` (AsRR64GetterWalk under `one`); `ProjectFortress/one_library_tests/XXXOneLibraryRoundNumeral.fss:6` and `.test` (row 579); the skeptic's `ProjectFortress/one_library_tests/OneLibraryOpenRangeSubscript.fss:8`, `.test` and `XXXOneLibraryRunOpenRangeSubscript.test` (row 1149).
- Reserved points (a model line, a demo that no longer reaches its end, a team test's checked value changed): none reached. No model line changed; each team test checks the value it checked (REPORT.md's table); every demo reaches its end (above).

### Rung Y

- Each fix, in the shared run time: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:46-56`, `:70`, `:88` (`singletonException` and both `makeFortressException` raises); in the second set: `ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FValue.java:26-42`, `MutableFValue.java:38-40`, `FException.java` (its constructor, `errorString`, `errorText`, `toString`, `printStackTrace`; the skeptic's `546aa43fb2`), `ProjectFortress/src-one/fortress/FortressLibrary.java:12-16`.
- The expected failures promoted, `XXXOneLibraryRunGenericAsString` to `OneLibraryRunGenericAsString`, `XXXOneLibraryRunHelperRaiseSingleton` to `OneLibraryRunHelperRaiseSingleton`: on the base 'Tests run: 22,  Failures: 4'; after, 'OK (28 tests)'; on the merged tree 'OK (34 tests)' (above).
- `ant testOneLibrary` on `546aa43fb2`'s code: '[junit] Tests run: 56, Failures: 0, Errors: 0, Skipped: 0'.
- Files edited beyond those named: `ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FException.java` and `ProjectFortress/src-one/fortress/FortressLibrary.java`.
- Reserved points (a model line): none reached.

### Rung B

- The declarations as written: `Library/FortressLibrary.fsi:2795-2798`, `Library/FortressLibrary.fss:4925-4928`, beside `opr <->`.
- The tests, each failing on the base and passing after: `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss:1`, `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.test:1`.
- `ant testOneLibrary` on `2a30121186`, 'Tests run: 51, Failures: 0'; the count '#total 0'; 'DISTANCE SAME   0'.
- File edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv`, the new program under `one` (`:24` on the branch, `:25` on the merged tree).

### Rung T

- The fix: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:229-231`, `Evaluator.forTryAtomicExpr`.
- The two expected failures promoted, `ProjectFortress/tests/ExitOutOfTryAtomicWalk.fss:2` and `ProjectFortress/tests/ThrowOutOfTryAtomicWalk.fss:2`: on the base 'Tests run: 2,  Failures: 2,  Errors: 0'; after, 'OK (4 tests)' at four threads, direct runs rc=0 at one thread; on the merged tree in 'OK (5 tests)' (above).
- `ant testSystem` on `754d937430`: shards 224, 224, 228 and 232, 'Failures: 0, Errors: 0', 'BUILD SUCCESSFUL'.
- Files edited: `Evaluator.java` and the two tests; none beyond those named.
- Reserved points (a model line, an atomic run that fails): none reached; the atomic runs 72 of 72 'PASS'.

### The reserved point filed

- **B.reserved.1**, a program loaded where the base refused it, landed with its default, as landed: a walk program that imports the APL experiments' `AplCore` and applies the library's `⊕`, `⊼`, `⊽` and `majority` to booleans now runs, 't OR (f NOR f): true', '(t NAND f) AND (t OPLUS t): false', 'majority(f NOR t, t, t NAND f): true', where the base stopped, 'Operator NOR is not defined.', 'Operator OPLUS is not defined.', 'Variable majority is not defined.'; `AplCore` declares none of the four, and a program over it without them prints the same line on both codes, 'AplCore x EQV y: 0.0, t OR f: true, t XOR t: false' (`explorations/compile-ladder/rung-boolean-operators-one-library/SKEPTIC.md:29`; `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md:115-121`). Not consequential: no gated program and no line of microGPT imports `AplCore`.

## Items for the curator, and where each is in `PLAN.md`

Each new entry went into `explorations/coordinator/PLAN.md` under "Off the path, parked", in the batch's group "Climb batch 36b, listed for his review" (`PLAN.md:813`), made after climb batch 36's group. None asks for an answer before work on the path can go on: each lands at its default or as landed, or asks a question with no default that no planned work waits on, and none touches microGPT's two programs.

| Id | Section | Entry |
|---|---|---|
| F.worker.1 | Off the path, parked | `PLAN.md:816`, "F.worker.1 and F.skeptic.1 of climb batch 36b's rung F: three gated test files keep `AsFloat` in their names ...": default as landed, the names kept |
| F.skeptic.1 | Off the path, parked | the same entry, `PLAN.md:816` |
| F.worker.2 | Off the path, parked | `PLAN.md:817`, "F.worker.2 and F.skeptic.2 of climb batch 36b's rung F: `QQ`'s getter `asRR64` divides the floats ...": default as landed, the quotient of floats |
| F.skeptic.2 | Off the path, parked | the same entry, `PLAN.md:817` |
| F.worker.3 | Off the path, parked | `PLAN.md:818`, "F.worker.3 of climb batch 36b's rung F: walk and the compiled checker under the one library both accept a getter on a numeral receiver ...": no default on record |
| B.worker.1 | Off the path, parked | held already: `PLAN.md:804`, "E.skeptic.3 of climb batch 35b's rung E: the typeset `NOR` entry ...", under "Climb batch 35b, listed for his review"; not written again |
| B.skeptic.2 | Off the path, parked | the same entry, `PLAN.md:804` |
| B.worker.2 | Off the path, parked | `PLAN.md:819`, "B.worker.2 of climb batch 36b's rung B, with gather.1 of climb batch 36b's gather (row 1121, closed by the rung): the one library writes `OPLUS`, `NAND` and `NOR` as top-level operators ...": default as landed, the top-level form |
| B.skeptic.1 | Off the path, parked | `PLAN.md:820`, "B.skeptic.1 of climb batch 36b's rung B (row 1150, `CONTESTED`) ...": no default on record, row 1150 open |
| gather.1 | Off the path, parked | the same entry as B.worker.2, `PLAN.md:819` |
| B.reserved.1 | not in `PLAN.md` | not consequential, so named under "The reserved point filed", above, for the landing's one line; the gather filed it at `PLAN.md:821` in rung B's commit and took that line out in this record's commit, as climb batch 36's merged-diff review did with G.reserved.1 |

### The gather's own points

- **gather.1**: `PLAN.md:802`, "E.skeptic.1 of climb batch 35b's rung E (row 1121) ...", asks whether the one library should declare `⊕`, `⊼`, `⊽` and `majority` in the top-level form, with the default "as landed, row 1121 open with its expected failure, its repair a later rung's by P-180". Rung B did that work by fork B1's default and row 1121 is closed (`e22f1d8516`), so the entry's default no longer holds; what stays open is the form itself, which B.worker.2's entry (`PLAN.md:819`) asks. Left for the coordinator: whether E.skeptic.1's entry leaves the plan at the landing.

No rung's specification text disagrees with another rung's code on the merged tree: F's sentences on the getter hold on B's library (the four boolean declarations name no conversion), and Y, B and T change no sentence.

### Not put into `PLAN.md`

B.reserved.1, not consequential ("The reserved point filed", above).

## Left for the coordinator and the skill writer

- For the record-landing (`explorations/coordinator/CLIMB-BATCH-36.md`, "For the record-landing workflow", "After run 2"): F-324, F-403, F-396, F-353, F-336 and F-401 are rewritten here, from the rungs' records. Still to be brought in line by the record-landing, each naming the conversion as `asFloat`: F-323, F-311, F-151, F-168, F-109, and F-299, F-308, F-310 and F-313 (the native bindings' name).
- For the skill writer (`CLIMB-BATCH-36.md`, "For the skill writer", "After run 2"): `references/revival-changes.md` ("A numeral converts where it stands", "`Number` declares nothing (P-165)", "`/` on two integers answers a `QQ`") and `references/library.md` name `asFloat` as the one library's conversion (F's leftForGather); `references/compiler.md`, the bullets on rows 1101 and 1102 in "What the compiled path cannot compile yet" and on row 1103 in "Traps of the compiled path" (Y's record, "Skill text for the skill writer"); `references/compiler.md`'s "The prelude has no `asFloat`" (F).
- For the coordinator, the batch record's "After the landing" (`CLIMB-BATCH-36.md`): `PLAN.md`'s lines, item 617 built by Y, and the post-batch review of this run.

## Revival changes, for the skill writer

Each landed rung's "Revival change" section, word for word from its `record.md` (the change, and its provenance), in the order applied.

### Rung F, `rung-as-rr64-getter`: the getter `asRR64` in place of `asFloat`

**The change.** The team's interpreter library declared the conversion into `RR64` as the functional method `asFloat(self): RR64` on `trait Number` (5a68404fdf:`Library/FortressLibrary.fss:355`), called `asFloat(x)`; the team's later compiler library declares it as the dotted method `asRR64(): RR64` on `ZZ32` and `NN32` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`, `:327`), called `x.asRR64()`; the Working Draft names neither. The tree's one library now declares the getter `asRR64` on each of the eight number types, `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` (`Library/FortressLibrary.fsi:321`, `:412`, `:521`, `:585`, `:657`, `:727`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65`, `:131`), called `x.asRR64` with no parentheses, and no `asFloat`; `Number` declares no conversion. A value of an integer type converts exactly where `RR64` holds it, else to the nearest `RR64`; a `QQ` converts as the quotient of the floats of its numerator and denominator. Shown by `ProjectFortress/tests/AsRR64GetterWalk.fss` (walk, and compiled under the one library) and `ProjectFortress/one_library_tests/OneLibraryAsRR64Getter.test` (compiled under the one library). A numeral has no getter of its own: write the numeral where an `RR64` place takes it (`y: RR64 = 2.5`), or bind it first. The getter stands among its type's getters, since walk's parser refuses a getter after a method ('Field/getter/setter declarations should come before method declarations.'). The reason: the team's compiler library, the later of the team's two libraries, names the conversion `asRR64` and declares it on each number type, not on a shared trait (`CompilerBuiltin.fsi:268`); its other conversions named for their target type are getters (`asZZ32`, `asZZ`); and a getter may throw an unchecked exception (`Specification-1.0-frozen/basic/traits.tex:431`).

**Provenance.** P-165 (the getter `asRR64`, the curator's words of 23 November 2026), with P-161 for the getter's form and P-79 for the demos; the batch's fork F1, its default: the getter on each of the eight types, `asFloat` gone with no alias, every use `x.asRR64`. Climb batch 36b, rung F.

### Rung Y, `rung-one-library-run-time-names`: a helper's raise of an exception object gives the object itself

**The change.** The team's compiled run time raised a helper's exception object without value parameters by a new instance: `Utility.makeFortressException(name)` called `Class.forName(name).getConstructor()` and `newInstance()` (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/Utility.java:47` at 5a68404fdf, 2012-07-19), so a caught `IntegerOverflow` was not `SEQV` the object `IntegerOverflow`, while walk gave the object itself. The tree now gives the object's one instance, the class's static field `ONLY` that the code generator fills (`Utility.java:40-56`), under either library: `compiler_tests/HelperRaiseSingletonCompiled.test` and `one_library_tests/OneLibraryRunHelperRaiseSingleton.test`. The reason: `Specification/basic/objects.tex`, "Object Declarations", "A singleton declaration declares a sole, stand-alone, singleton object", and the measured failure 'FAIL: the caught IntegerOverflow is the object IntegerOverflow' on the old code.

**Provenance.** Row 1103; fork Y1 of the batch record ("a helper's raise of an object without value parameters gives the object itself"), default taken; climb batch 36b, rung Y. The asString type and the report (rows 1101, 1102) change only the revival's own second set of run-time classes, not a team's source.

### Rung B, `rung-boolean-operators-one-library`: the exclusive or, the nand, the nor and majority of booleans

**The change.** The specification declares `⊕`, `⊼` and `⊽` as operator methods of the trait `Boolean` with `self` as their first parameter, and `majority(self, other1: Boolean, other2: Boolean)` as its method, with no return type (`Specification/basic-lib/booleans.tex:122`, `:128-129`, `:131`); the compiler's library declares the three operators as methods of its `Boolean` and no `majority` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:464`, `:469-470`); the interpreter's library declared none of the four, so walk refused `t OPLUS f`, 'Operator OPLUS is not defined.'. The tree's one library declares the three as top-level operators over two booleans and `majority` as a top-level function of three booleans returning `Boolean` (`Library/FortressLibrary.fsi:2795-2798`, `Library/FortressLibrary.fss:4925-4928`). A call reads as the specification writes it, `a ⊕ b`, `a ⊼ b`, `a ⊽ b`, `majority(a, b, c)`, on walk and on the compiled path under the one library (`ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss`, `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`). `⊽` answers `NOT (a OR b)`, the trait's property (`booleans.tex:138`), though the entry's sentence (`:293-294`) says it is false only where both arguments are false. The reason: the interpreter's library writes every boolean operator top-level over two booleans (`Library/FortressLibrary.fsi:2784-2794`), and its `value object Boolean` holds no operator (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:184-186`); the compiler's library is not extended. For `⊽`, the name 'not or' and the property agree, and the sentence describes `∨`.

**Provenance.** Row 1121; fork B1 of climb batch 36's record (the default, the form of fork E1 of climb batch 35b for `EQV` and `NEQV`), under P-37 (the prelude gains no declaration); the `NOR` sentence is item E.skeptic.3 of climb batch 35b, left open for the curator; climb batch 36b, rung B.

### Rung T, `rung-walk-tryatomic-rethrow`: walk's `tryatomic` passes an exit and an exception through unwrapped

**The change.** The team's walk wrapped every exception other than `AbortedException` that left a `tryatomic` block outside a transaction in a Java `RuntimeException` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:229-230` on the base), so an `exit` out of it never reached its label ('exit from nonexistent label block done') and a Fortress exception out of it never reached a `catch` ('java.lang.RuntimeException: java.lang.RuntimeException: FortressException: Boom'). The tree now passes both out as they are, as walk's `atomic` block does: `tests/ExitOutOfTryAtomicWalk.fss` (the exit reaches its label, the block's write kept) and `tests/ThrowOutOfTryAtomicWalk.fss` (the `catch` takes the exception, the write discarded). The reason: the specification says a `tryatomic` "acts exactly like `atomic`" except that it may throw `TryAtomicFailure` (`Specification/basic/expressions/atomic.tex:45-48`), and that an `atomic` expression whose body completes abruptly "completes abruptly in the same way", an exit keeping the writes and an exception discarding them (`atomic.tex:59-66`).

**Provenance.** Ledger rows 1110 and 1111; the fork T1, "Walk's `tryatomic` lets an exit and a Fortress exception leave it as they are, as `atomic` does", default taken; climb batch 36b, rung T.
