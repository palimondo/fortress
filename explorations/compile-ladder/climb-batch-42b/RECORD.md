<!-- The gather's record of climb batch 42b, the second run of explorations/coordinator/CLIMB-BATCH-42.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 42b, run 2: the gather's record

The second run of `explorations/coordinator/CLIMB-BATCH-42.md`, the record `CLIMB-BATCH-42`: rungs K1, Q, G, S, B, W2, Z2, M1 and M2, each cut from `2350a5d511` on `main`. The gather started from `a87e3c3c7f` (`main` after the base: the coordinator's commits, which touch `explorations/` and `.claude/` only), the HEAD it recorded before its first commit. Nothing is merged and each branch stays as it is. One launch of the gather worked the batch. Every rung was approved by its skeptic; rung G's skeptic's fix `166d493167` was contested and reverted by the judge (`a18527077a`, with its record lines by `48f6080b6d`; `compile-ladder/rung-checker-getter-beside-method/JUDGE.md`), and rung B's two contested fixes, `6fb22a0234` and `b48d2d0c1d`, were upheld (`compile-ladder/rung-library-saturating-operators/JUDGE.md`).

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| K1 | `rung-compiled-flatten-one-function` | `f28ee555bf` | `472524637b` |
| Q | `rung-checker-function-value-generic-arrow` | `987d2a309e` | `55dce8308d` |
| G | `rung-checker-getter-beside-method` | `64ceb352f7` | `69834f5f9c` |
| W2 | `rung-walk-choice-varargs-numerals` | `160ad1f49f` | `ca0ddd1fcb` |
| M1 | `rung-tests-move-compiler` | `b3e94dbd05` | `cc3fbfa7bc` |
| M2 | `rung-tests-move-other` | `45fb90de16` | `ad11144a60` |
| S | `rung-library-sqcap-rename` | `8b4b773652` | `686aec2953` |
| Z2 | `rung-runtime-size-decisions-once` | `f1b7d40f56` | `89bfdbb971` |
| B | `rung-library-saturating-operators` | `72044dbe1f` | `6fbe7d22d1` |

Then `888cf29b30`, "Close the rows climb batch 42b fixed", and this record's commit, which also holds the FACTS citations that the batch's hunks moved.

## The rungs applied, in order

K1, Q, G, W2, M1, M2, S, Z2, B. No rung lands only with another (`landsOnlyWith` is empty). Read from `git diff 2350a5d511...<branch>` per branch before anything was applied, three files are shared, and the lowest line each rung edits there (its first hunk's old start) orders them:

| File | Rungs, lowest edited line | Order it asks |
|---|---|---|
| `Library/FortressLibrary.fsi` | S 108, B 477 | S before B |
| `Library/FortressLibrary.fss` | S 145, B 770 | S before B |
| `explorations/compile-ladder/gate/suite-compiled.tsv` | M2 17, S 56, Z2 166, B 242 | M2, S, Z2, B |

No pair is ordered both ways, so the orders make no cycle. They ask M2 before S, S before Z2 and Z2 before B, against the manifest's S, B, W2, Z2, M1, M2. K1, Q, G, W2 and M1 share no file with any rung and keep the manifest's order. The order chosen takes each rung in turn at the first manifest place whose rungs before it in the file orders have landed: K1, Q and G as in the manifest; S waits for M2, B for Z2 and S; W2 and M1 then come in the manifest's order, M2 after M1 as the manifest has it, then S, Z2 and B. It keeps every pair of the manifest that no file orders but those that must cross, and M1 before M2, whose rewritten R-701 line names the tests that M1 moves (M2's skeptic's `95e2cc4b1b`). The later rung's cited lines are re-anchored below.

## Conflicts

None. Every hunk of the nine patches applied with `git apply --3way --index` (each by direct application) on the tree that the rungs before it left; no file needed a hand resolution. S's insertion at `suite-compiled.tsv:57` applied beside M2's in-place edit of the next line, and Z2's and B's insertions below it. The merged tree built at once (`ant compileAll`, 'BUILD SUCCESSFUL', 'Total time: 36 seconds', on `6fbe7d22d1`). Each rung's files on `main` after its commit equal its branch head's, but the shared files above, which hold the other rungs' hunks too; its `REPORT.md`, `SKEPTIC.md` and `JUDGE.md`, whose row placeholders the gather replaced with the rows' numbers; and `Specification/appendices/changes.tex`, which the gather corrected in B's commit. Each `record.md` was folded and not landed.

## The lines that another rung's hunks moved

The rungs' `REPORT.md`, `SKEPTIC.md` and `JUDGE.md` keep the lines of their branches, as written; the FACTS entries and the `PLAN.md` clauses that the gather wrote cite the merged tree. On `main`:

- `explorations/compile-ladder/gate/suite-compiled.tsv`: B's `tests/SaturatingOperatorsWalk.fss` line, `:243` on B's branch (its `SKEPTIC.md:11`, `:114`), is `:245`, below S's line at `:57` and Z2's at `:168`; Z2's `tests/NatPowerOutOfRangeWalk.fss` line, `:167` on its branch, is `:168`, below S's; S's `:57` and M2's in-place lines are unmoved.
- `Library/FortressLibrary.fss`: the `Maybe` types' `SQCAP` declarations that S's records cite at `:1845-1953` (its `REPORT.md:174`, `SKEPTIC.md:47`) are at `:1890-1998`, below B's 45 lines of saturating operators (`:771-1290`); S's own lines, `:145-218`, and B's are unmoved, S's hunks being line for line.
- `Library/FortressLibrary.fsi`: S's lines and B's are unmoved.
- No other file is shared: K1's `CodeGen.java`, `OverloadSet.java` and `NamingCzar.java`, Q's `Functionals.scala`, G's `ExprDisambiguator.scala` and `STypesUtil.scala`, W2's `OverloadedFunction.java`, Z2's `Naming.java`, `EvalType.java` and `TypeWellFormedChecker.scala` and B's `CompilerBuiltin.fss` stand at their branches' lines.

## The tests on the merged tree

On `6fbe7d22d1` (the last rung's commit; the code did not change after it), built by `ant compileAll` ('BUILD SUCCESSFUL', 'Caches .../default_repository/caches started again, empty', the same for `caches-one`), then the library order (each of the five compiles rc=0, the five jars in `default_repository/caches/bytecode_cache/`).

- The walk tests of the batch, in one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/gather/b42b/h1` with the 11 programs of `ProjectFortress/tests/` that the rungs added, renamed or changed, each of the four `.test` files named beside its `.fss` (`DispatchArgumentShape`, `DottedVarargsMethodChoiceWalk`, `GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, `SaturatingOperatorsWalk`, `NatPowerOutOfRangeWalk`, `NumeralMostSpecificWalk`, `ReturnRuleTupleInstanceRefused`, `ComparisonSqcapWalk`, `VarargsExpansionDispatch`): '# harness-one ...; tree 6fbe7d22d1; ...; cache empty', '. interpret .../GetterInheritedBesideMethodQP  OK Saw expected refusal at load', 'OK (11 tests)'.
- The compiled tests, one `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` call per corpus, each `.test` file with its compile or link step before its run step: `compiler_tests`, the eight `.test` files of rungs K1, Q, G, B and Z2 (`ImportedTupleVariableCompiledLink`, `XXXImportedTupleVariableCompiled`, `IntArithBeyondRun`, `XXXOverloadedFnValueGenericArrow`, `IntSemanticsRungB`, `BoxDotSpellingsRungWLink`, `BoxDotSpellingsRungW`, `TypecaseBinderMethodCall`), 'OK (14 tests)', among its lines 'File OverloadedFnValueGenericArrow.fss has 6 errors.', 'java.lang.ClassFormatError: Field "ONLY" in class XXXImportedTupleVariableCompiled has illegal signature ...', '. run ProjectFortress/compiler_tests/BoxDotSpellingsRungW (330ms) REACHED'; `library_tests`, `Integer.test` and `Comparison.test` (B's and S's), 'OK (29 tests)'; `one_library_tests` with `FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` first, then S's `ComparisonTest1OneLibrary.test` and M2's six expected failures (`XXXExportVarRungX`, `XXXOneLibraryEmptyLoop`, `XXXOneLibraryFixedWidthOverflowRungB`, `XXXRR64FunctionsRungF`, `XXXStridedRangeRungT`, `XXXVarargsContractUse`), '. link ProjectFortress/one_library_tests/ComparisonTest1  OK', 'OK (22 tests)'.
- No whole track was run, and no unit class: the gate's `testFast` and `testSystem` run them on this code. The moves of M1 and M2 are proved by the rungs' runs before the move and by the gate's onelibrary track; the gather ran none of the 198 moved test files.

## The demos and the specification

- The team demos, on the merged tree after its build, `bash tmp/gather/b42b/run-demos.sh tmp/gather/b42b/demos` from the tree's root (the driver of `compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", unchanged), under walk one at a time: 'demos: 52 run, 52 reached their end' (`Generator2Demo` reached its end on this run too, R-986). The gather ran them since W2 and Z2 edit walk and B and S the interpreter's library, and no stage of the gate runs the demos.
- The specification, built once on `main`'s text after `6fbe7d22d1`, the last commit that edits `Specification/` (the gather's correction of the natives' Effect): `cd Specification/fortress && ./ant genSource && ./ant tex`, each 'BUILD SUCCESSFUL' ('Total time: 45 seconds', 'Total time: 51 seconds'); the log's count of undefined references, multiply defined labels and undefined control sequences 0. Its PDF is copied to `tmp/gather/fortress-batch-42b.pdf` for the commit stage, and the build's files removed (`git clean -fXq -- Specification`).

## Rows opened

Each added by `ledger.py add`, its placeholder replaced by its number in the rung's files before the rung's commit.

| Row | Rung | Placeholder | Section | Claim, in short | Home |
|---|---|---|---|---|---|
| R-1556 | K1 (skeptic) | NEW-K1-1 | 12 | compiled, a component that reads an imported top-level variable of a tuple type dies as its class loads, `ClassFormatError` | `PLAN.md`, phase 4, the code generator's line |
| R-1557 | G | NEW-G-1 | 5 | both paths load a settable field `x` beside an inherited one-parameter method `x(s: String)`, the refusal comparing parameter lists by length | the checker's line |
| R-1558 | W2 (skeptic) | NEW-W2-1 | 4 | under walk two numerals reach neither a pair parameter nor two `NN32` parameters beside one parameter of type `Any` | walk's line |
| R-1559 | S | NEW-S-1 | 7 | the one library's `Comparison` declares no `asExprString`, so `LessThan.asExprString` is `no expression for LessThan` | the library's line |
| R-1560 | S | NEW-S-2 | 14 | a compiled `.test` file that names a program by a path compiles and links it, but its `run` stops | the test edits' line |
| R-1561 | S (skeptic) | NEW-S-3 | 7 | the one library's api declares no lazy meet of comparisons, so the compiled checker refuses `a SQCAP (fn (): Comparison => b)` | the library's line |
| R-1562 | S (skeptic) | NEW-S-4 | 12 | compiled against the one library, `CMP` of an extent range dies at class load, `VerifyError: Bad return type` | the code generator's line |
| R-1563 | Z2 | NEW-Z2-1 | 2 | the class loader's refusal garbles a failed size condition whose two sides are operations | the code generator's line, its run time's clause |
| R-1564 | Z2 | NEW-Z2-2 | 2 | under walk a size whose operation passes 2^63 on the way is refused though its value fits | walk's line |

Rung B's draft rows NEW-B-1 (`NN64`'s saturating product by zero) and NEW-B-2 (`NN32`'s saturating product past 2^63) were to be filed only if the judge reverted the skeptic's fix that repairs each (its `leftForGather`); the judge upheld both, so neither is filed, and the placeholders stand in B's files as the drafts' names.

## Rows rewritten or noted

- R-1513 (G): rewritten from G's record, `CONTESTED`, the redeclaration case, its first half fixed with R-1494. The judge's second question (a trait's redeclaration along another line of the extends clause) is in `PLAN.md`'s entry, the row having 11 characters left.
- R-1308 and R-1553 (W2): rewritten from W2's record, R-1308's walk sentence naming the promoted file, R-1553's walk half fixed and its coerced case added.
- R-19, R-322 and R-340 (M1, its skeptic's `leftForGather`): each moved test that the notes name in a list headed by a `compiler_tests/` path written with `one_library_tests/` (`InferCoercionShapes`, `TryInArmRungG`, `TryCompareCoerceRungE`), and R-340's unmoved `LabelNumeralValueCompiled` after it with `compiler_tests/`.
- R-343, R-514, R-1000, R-661, R-701, R-604, R-73, R-330 and R-747 (M2): rewritten from M2's record, each naming its moved test or in-place expected failure; R-1277 and R-1482 (M2): a note each.
- R-363 (S): a note, the team's `one_library_tests/ComparisonTest1.fss:33-36`.
- R-429 and R-1519 (B): rewritten from B's record, R-429's last sentence and R-1519's message at a `BOXTIMES` argument now that the one library declares it.
- R-1130 and R-661 (the closes' commit): R-1130's reproducer follows K1's rename to `ProjectFortress/tests/DispatchArgumentShape.fss`; R-661's names `ProjectFortress/one_library_tests/XXXStridedRangeRungT.fss`, the moved program, since the landing check matched its `.test` file's name with the deleted `compiler_tests/XXXStridedRangeRungT.test` (gather.1).

## Rows closed

In `888cf29b30`, each by its rung's commit on `main` and its test, run on the merged tree above:

- Q (`55dce8308d`): R-1491, `compiler_tests/XXXOverloadedFnValueGenericArrow.test`.
- G (`69834f5f9c`): R-1494, `tests/GetterInheritedBesideMethodPQ.fss`, with `GetterInheritedBesideMethodQP` in its note. R-1513 is not closed: rewritten (above).
- W2 (`ca0ddd1fcb`): R-1309, `tests/VarargsExpansionDispatch.fss` (the promoted `XXXVarargsBesidePlainWalk`); R-1508, `tests/NumeralMostSpecificWalk.fss`, its note naming R-1558; R-1550, `tests/DottedVarargsMethodChoiceWalk.fss`.
- S (`686aec2953`): R-1473, `tests/ComparisonSqcapWalk.fss` (the promoted `XXXComparisonSqcapWalk`).
- B (`6fbe7d22d1`): R-797, `tests/SaturatingOperatorsWalk.fss`; R-348, `compiler_tests/BoxDotSpellingsRungW.test` with `BoxDotSpellingsRungWLink.test` in its note.
- K1, Z2, M1 and M2 close none.

`ledger.py landing-check 2350a5d511c4210636eaf4522940b0dbe9884a6d` first printed two findings, 'template: row 1130 (line 1460): reproducer-path: ProjectFortress/tests/OverloadSingleParamUnbounded.fss is no path from the repository root and no test name' and 'xxx-gone: ProjectFortress/compiler_tests/XXXStridedRangeRungT.test, deleted: row 661 (NEGATIVE-VERIFIED)'; after the two rewrites above it printed '2350a5d51..HEAD: no finding'.

## FACTS entries

- K1 (`472524637b`): F-561 added ("Tuple spreading is one run-time function, `runtimeSystem/Flatten` ..."); F-378 gains its sentence on `Flatten`; F-354 rewritten, the byte oracle across two builds, the landed registry's 887 stamped classes and the limit of "wherever the source sits"; F-521's limit narrowed.
- Q (`55dce8308d`): F-562 added ("The compiled checker refuses a generic call whose overloaded function value argument fits the parameter at more than one instance ..."), its detail pointing to the skeptic's section for the report of the attempt with coercion.
- G (`69834f5f9c`): F-563 added ("Both paths refuse a getter, setter or field beside a dotted method of its name among the members that a trait, object or object expression provides ..."), with the judge's ruling on the second line.
- W2 (`ca0ddd1fcb`): F-564 added ("Walk's choice at a call reads a varargs declaration at its expansion ..."), its detail pointing to the skeptic's section for `numeralsAlone`; F-435's "walk's choice at a call reads no receiver (R-1550, R-1271)" now "... between generic dotted methods (R-1271)"; F-366 gains walk's reach through one tuple parameter.
- M1 (`cc3fbfa7bc`): F-565 added ("169 of `compiler_tests/`' test files run in `one_library_tests/` ..."); F-522 and F-496 dated by the move; and, its skeptic's `leftForGather`, the 28 entries whose list a `compiler_tests/` path heads and that name a moved test by its bare name after it, each moved name written with `one_library_tests/` and each unmoved name after it with `compiler_tests/`: F-351, F-507, F-37, F-38, F-67, F-71, F-73, F-75, F-226, F-233, F-255, F-256, F-277, F-282, F-297, F-320, F-325, F-370, F-428, F-444, F-134, F-136, F-347, F-372, F-374, F-377, F-382, F-181.
- M2 (`ad11144a60`): F-566 added ("A test file of `one_library_tests/` can compile or link a program of another folder named by a relative path, not run it ..."); F-522's tracks and step 7's list, F-496's folders and F-122's compiled gate of the ties rewritten.
- S (`686aec2953`): F-567 added ("The one library spells the comparisons' meet `SQCAP` ..."); S's record's second entry, the `.test` path that `run` cannot load, is F-566's fact, so F-566 took its evidence and R-1560 rather than a second entry; F-522's class of prelude-only names dated by `ComparisonTest1`'s move.
- Z2 (`89bfdbb971`): F-568 added ("A size's fit to its kind is decided by one function, `Naming.sizeOutOfKind` ..."), its detail pointing to the skeptic's section for the comment on a size not computed; F-140 and F-547 stay true (Z2's record).
- B (`6fbe7d22d1`): F-569 added ("The specification's saturating operators ⊞, ⊟, ⊡ and ⊠ are declared in the one library ..."), its detail pointing to the skeptic's section and the judge for the unsigned products' helpers; F-130, F-306 and F-313 rewritten in B's record's words.

`CLIMB-BATCH-42.md`'s list "For the record-landing workflow" is folded so: F-378 and F-354 (K1), F-522 (S), F-130 (B), F-522 and F-496 (M1, M2), F-366 and F-435 (W2) rewritten here; F-140 and F-547 (Z2) need none. The POSITIONS sentences that rungs S and B make false are the curator's and are left (below).

The citations that the batch's hunks moved (step 7, each entry read against `git diff -U0 2350a5d511 HEAD -- FILE` for the files it cites, each re-mapped line checked to hold the same text): F-356, F-512, F-513, F-333, F-482, F-373, F-451, F-264 (`Library/FortressLibrary.fss`, B's hunks); F-479, F-119, F-523 (`Library/FortressLibrary.fsi`, B's); F-525 (`FortressMethodAdapter.java`, K1's); F-556, F-557 (`NamingCzar.java`, K1's); F-558, F-490, F-456 and F-354 (`CodeGen.java`, K1's; F-354's `VarCodeGen.java`); F-484 (`ExprDisambiguator.scala`, G's); F-492 (`TypeWellFormedChecker.scala`, Z2's; `STypesUtil.scala` and `ExprDisambiguator.scala`, G's); F-567 (`FortressLibrary.fss:1845-1953` on S's branch, `:1890-1998`, B's), each by `record.py set` in this record's commit. Left as they are, since each cites a named commit's lines: F-519 (read in the code at `6c7b36080f`), F-489 (`8f138278c7:`), F-85, F-92 and F-403 (`a874948ac:`). The entries added in this batch cite the merged tree, but for one citation that the merged-diff review re-mapped: F-568's `runtimeSystem/MethodInstantiater.java:241`, Z2's citation of a file of K1's, is `:226` below K1's deleted lines, as is the same citation in `PLAN.md`'s code generator line. The review also rewrote F-566's and F-522's count of the library track, 71 by M2's move alone, to the merged tree's 69, which rung S's move of `ComparisonTest1` out of `library_tests/Comparison.test` lowers by two (`ant testFast` on `335031191a`: 'Testsuite: com.sun.fortress.tests.unit_tests.LibraryJUTest', 'Tests run: 69').

## The corrections owed, made by the gather

- Rung B's sentences of the specification made false (its `REPORT.md`, section 13; B.worker.2, B.skeptic.1), not edited by the rung: the Effect of the natives' entry, `Specification/appendices/changes.tex:5111-5114`, "377 of the 405 bindings of \library\ name a helper" now "402 of the 430", and the operators of the objects ℤ32, ℤ64 and ℤ now include ⊟, prefix and infix, ⊞, ⊡ and ⊠; and `:5126-5127`, "thirty-two bindings of the object ℕ64 ... thirty-one of ℕ32" now "thirty-seven ... thirty-six". Checked against the code: `git grep -c 'builtinPrimitive("'` over the one library's components less the compiler's counts 405 at the base and 430 now, and the 25 added bindings each name a helper of `nativeHelpers/`, five on each of `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`; in `6fbe7d22d1`.
- Rung M1's skeptic's `leftForGather`: the 28 FACTS entries and the notes of R-19, R-322 and R-340 (above), in `cc3fbfa7bc`; its third item, `.claude/skills/fortress-repo/references/sources.md:1422` and the bullet on `one_library_tests/` of `references/tests-writing.md`, is the skill writer's (below).
- Rung B's skeptic's `leftForGather`: the judge upheld `6fb22a0234` and `b48d2d0c1d`, so neither draft row is filed (above).
- No other rung's report lists a sentence of the specification made false that it did not edit: K1, Q, G, S, W2, M1 and M2 list none, and Z2 names `Specification/basic/expressions/constant.tex:15-16` as false at the base already (R-1564), which its fix would make true, on walk's line.

## Each skeptic's fixes and contested rulings

- K1 (approved): `fe497d2bea`, `07fcbfecd4` and `cb6b4b8012`, corrections of the report and the record (the oracle's tools cited from scratch, the sites that still decide by their own tests, the imported variable's run, R-1556 with its expected failure `XXXImportedTupleVariableCompiled`); `ec48ad367a`, the differential's programs and driver committed under `probes/skeptic/`.
- Q (approved): `1c847e4aef`, a defect: where only the attempt with coercion finds the instances, the call was refused with subtyping's words; it now reports the refusal's (`Functionals.scala:1331-1340`); `725e49f579`, corrections of citations.
- G (approved after a ruling): `166d493167`, a defect as the skeptic read it, a redeclaration hidden along every line of the extends clause; contested and reverted by the judge (`a18527077a`, its record lines by `48f6080b6d`), since it accepts diamonds that the letter of "inherits", the overloading check's premise and the section's default refuse; the reading reaches the curator as G.judge.1. `8e3f4dcd8d`, its record lines, reverted with it; `55e18e2a58`, a correction: R-1557's reproducer committed under `probes/`.
- S (approved): `f6aefc5599`, a correction of F-522's counts, with R-1561 and R-1562 and the lazy meet's limit.
- B (approved after rulings): `6fb22a0234`, a defect: `NN64`'s saturating product by zero died with `ArithmeticException` (`simpleUnsignedLongArith.java:150`); `b48d2d0c1d`, a defect: `NN32`'s saturating product answered 1 at MAX times MAX (`simpleUnsignedIntArith.java:138`); both contested and upheld by the judge (P-38, P-180); `22e5fda423`, a correction of the record, F-306 and F-313 among the sentences made false.
- W2 (approved): `a72e2d6a8d`, a defect: a value beside a numeral in a tuple converted to reach a pair parameter, `wideFirst(z, 1)` running `(ZZ64, NN32)`; `numeralsAlone` now admits only numerals; `8ffd197858`, corrections, with R-1558.
- Z2 (approved): `6a17d18439` and `726deb930c`, corrections of a comment and of citations.
- M1 (approved): `e60ef8c9e2`, a correction: the 28 FACTS lines, the three rows' notes and the skill line that the move leaves pointing at the old folder, for the landing.
- M2 (approved): `50af132a61`, a defect: two moved test files broke citations that clause 5 keeps (F-265's `Go1a.fss`, R-346's `IntConversionsRungW.test`), moved back; `95e2cc4b1b`, a correction of the counts and of R-701's line, which named tests that M1 moves, by their folder; `21a71cb5a8`, a correction: the open rows that cite the files the rung moves, R-330 and R-514, listed (fork X3).

## Files missing

None: each branch holds its rung's `REPORT.md`, `record.md` and `SKEPTIC.md` (`git cat-file -e`). Rungs G and B have a `JUDGE.md`, landed.

## The rungs that did not land

None: all nine were approved and landed. K1 landed, so its guard's commit needs no landing of its own (`CLIMB-BATCH-42.md`, "After the landing").

## Points to report

All reversible; none holds the push (each `holdsPush` false, `cannotBeUndone` false), and no step against a decision on record was taken.

The reserved points that a landed rung reached and that change what a program does or accepts, each landed with its default, as landed (the landing's one line):

- **G.reserved.1.** A program of the tracks that the new refusal refuses: `ProjectFortress/compiler_tests/TypecaseBinderMethodCall.fss:33-56`, whose `SidedFlagged` inherited `getter side()` from one trait beside `side(n: ZZ32)` from another, is refused as the base held it; it is respelled `tag(n)`/`tag()`, every value kept, and runs ('. run ProjectFortress/compiler_tests/TypecaseBinderMethodCall (566ms) PASS' on the merged tree). No library declaration is refused (the worker's sweep of `Library/` and `ProjectFortress/LibraryBuiltin/` under both libraries: 0). Default: as landed.
- **W2.reserved.1.** A neighbour's answer that changes: `explorations/compile-ladder/rung-walk-load-check-overloads/probes/DottedVarargsConverseCall.fss`'s third call, `x.m(n, n)`, ran `T.var` in one base run and `U.two` in the other from one caches folder, and runs `U.two` in each run of the final code (W2's `REPORT.md`, section 6; `SKEPTIC.md`, section 6). Default: as landed.
- **S.reserved.1.** The team's lines that the rename changes: 30 of the 41 renamed lines are the team's (`Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss:145-218`, `ProjectFortress/compiler_tests/Compiled17ee.fss`, `CompilerLibrary/FortressLibrary.fsi`), so a program that writes `SYMMETRIC_PARTIAL` is refused on both paths and `LessThan SQCAP GreaterThan` runs, and the walk program `ProjectFortress/tests/ComparisonSqcapWalk.fss` goes from 'Failed to find any matching overload, args = (LessThan,LessThan)' to its four asserts passing (S's `REPORT.md`, "Points to report" 1 and 2). Default: as landed.
- **S.reserved.2.** A line of the team's tests changed: `ProjectFortress/library_tests/Comparison.test:10`, 'tests=ComparisonTest1 ComparisonTest2' to 'tests=ComparisonTest2', and the team's `ComparisonTest1.fss` moved unchanged to `one_library_tests/`, where `ComparisonTest1OneLibrary.test` links it on the one library and nothing runs it (its run stops at R-1559 and R-363; the ask below). Default: as landed.
- **B.reserved.1.** A walk program whose output changes: `explorations/reviews/operator-diamond-local-function-2026-12-18/probes/OdExclSingle.fss` and `explorations/compile-ladder/fix-deterministic-compile/probes/OrphanDiamondB.fss` stopped '** bug! Expect all oprefs to be top level' on the base and stop 'Failed to find any matching overload, args = (Bar,3: ZZ32)', since the one library now declares `BOXTIMES` at top level (R-1519, rewritten; B's `REPORT.md`, section 9). Default: as landed.
- **B.reserved.2.** The prelude's spellings and R-348's lines: under the compiler's prelude `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXTIMES` now saturate and `DOTPLUS`, `DOTMINUS` and `DOTTIMES` wrap (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`), so a compiled program that wrote a box spelling to wrap now saturates; R-348's 89 test lines in nine programs are respelled to the meaning each asserts, and the lines whose assert does not tell the meanings apart keep their helper (`ProjectFortress/compiler_tests/IntSemanticsRungB.fss:126-127`, `:129-131`) or their spelling, `CROSS` becoming `TIMES` (`ProjectFortress/library_tests/Integer3.fss` and `Integer4.fss:53-84`, `NN32.fss:60-61`, `NN64.fss:101-102`, `ZZ.fss:58-59`, `ProjectFortress/compiler_tests/IntegerLiteralsFolding.fss:14-15`), `Integer3.fss` and `Integer4.fss:115-117` now duplicating `:121-123` (B's `REPORT.md`, section 5). Default: as landed.
- **Z2.reserved.1.** Walk's words for a size outside its kind, and a key that spelled them: 'Negative nats are unNATural: -1' is now 'The static argument -1 is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', and walk's other forms take the checker's words (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvalType.java:281-284`, `:295-298`, `:474-478`, `:517-520`); `ProjectFortress/tests/NatPowerOutOfRangeWalk.test:1` respelled, so that the program passes compiled under both libraries and joins step 7's list under the one library (`explorations/compile-ladder/gate/suite-compiled.tsv:168`). No size is accepted or refused otherwise. Default: as landed.

The other points that each rung reached, by its lists (the rung's `REPORT.md`, "Points to report", and its `SKEPTIC.md`):

- **K1.** `runtimeSystem/Flatten` as made (`Flatten.java:14`, `:22-58`), its imports `java.util` only; each of the six places and the factory's spread, one commit each; the call lines by role, `jvmTypeDesc` 51 lines (40 with a flag) at the base and 102 (none) now, with CAST_TARGET 28, CLASS 25, FIELD 13, RESULT 12, PARAMETERS 9, INTERFACE 5, METHOD 5, ELEMENT 4, LOCAL 1; the fold of `jvmMethodDesc`, its non-arrow answers kept by no role and now throwing, which no caller reaches (a reserved point that changes no program); three call lines keeping PARAMETERS at a one-value position (`OverloadSet.java:687`, `:749`; `CodeGen.java:8408`, R-1556), a reserved point in spirit that changes no answer; the byte oracle, 'TOTAL jars 243, entries 32835, classes 25548, jars differing 0', its negative control caught; no class file differed at any point in the oracle (the skeptic's first base side, a mixed setup, differed in 31 jars and was removed); the guard `tests/DispatchArgumentShape.fss` (A13, A14, A15) passing on the base and every commit; the distance stage's anchored text untouched; the open rows citing the edited files, each staying; the unit tests `NamingCzarJUTest.java` and `InstantiationMapJUTest.java` and the skeptic's `compiler_tests` files beyond the section's list.
- **Q.** The test red on the base ('Saw wrong failure') and green; the refusal as made (`Functionals.scala:380-443`, `ambiguousInstances`, and `:1331-1340`; `ApplicationError.scala:190-208`, its words at `:202-206`); the count and the distance equal to the last gate's ('#total 0', 'DISTANCE SAME 0'), no new refusal in the one library; the checker's timing (worker: base 95.4 s, change 87.1 s; skeptic: 88.1 s, 85.3 s; JFR 0 of 6,200 samples in the new code); the drift check's places, no finding; 23 open rows citing `Functionals.scala`, each another gap; no sentence of the specification made false.
- **G.** The three tests red on the base ('Tests run: 3, Failures: 3') and green; the refusal as made (`ExprDisambiguator.scala:1011-1046`, `:999`; `STypesUtil.scala:2311-2342` on the landed tree); the suites (`ant testQuick`, `testOneLibrary`, `testSystem`, green on the worker's head and on the skeptic's reverted fix), the demos '52 run, 52 reached their end' on the worker's head; the first code state's 215 refused library declarations, removed by the reading of what a type provides (none in the final code); the count and the distance equal; the checker's timing (base 83.9 s, change 85.6 s; skeptic's 114.9 s, 89.3 s); the drift check's places, what a type provides also read by `STypesUtil.scala:1926`, `:2021` and `Constructor.java:755-775`, for the batch after; a step not small, reported not widened: the third shape, an own `x()` beside an inherited getter, not refused (R-1513).
- **W2.** Each test red on the base and green, N6 passing before and after, R-1550's case red from walk's cache on the base and green from it after; the choice as made (`OverloadedFunction.java:3517-3566`, `:3205-3221`, `:3023-3044`, `:3622-3633`; `Overload.java:43-52`); the promotion `R090 ProjectFortress/tests/XXXVarargsBesidePlainWalk.fss ProjectFortress/tests/VarargsExpansionDispatch.fss`; R-1505's and R-1509's probes unchanged; the renamed program and `ReturnRuleTupleInstanceRefused` passing the gate's driver under the one library, 'LISTED 2 PASS 2 FAIL 0 LEAVES 0 GONE 0', the respelled key met; the worker's first form, which broke `tests/QuickCheckTest.fss`'s `Map.member`, corrected before landing; `ant testSystem` and the demos green on the skeptic's code; no listed program's verdict changed.
- **S.** The 41 renamed lines, 30 the team's, and `Comparison.test:10` (S.reserved.1, S.reserved.2); `ComparisonTest1` linked on the one library, its run red at `:28` (R-1559), then `:33-36` (R-363), its other 56 asserts passing in a probe copy; the count and the distance equal; the drift check, one widened overload set of `SQCAP` and no second deciding place; the open rows inside the edited ranges (R-416, R-462, R-1472, R-1470, R-1346), each staying; no sentence of the specification made false; `suite-compiled.tsv`, a path shared with M2 and B and not in the Overlaps, merged clean.
- **B.** The declarations as made with their helpers (B.reserved.2's lines; `Library/FortressLibrary.fsi:478-491` and on); the walk test red on the base and in the base's one-library compile, green after on each path, the respelled tests red under the base's prelude ('Tests run: 5, Failures: 3', 'Tests run: 27, Failures: 12') and green after; the count and the distance equal; no binding that the compiled path could not rewrite or walk refused; the drift check, saturation decided only by the four helpers of `nativeHelpers/`; R-429 rewritten, R-524 and R-525 staying; the specification's Effect, corrected by the gather; a path outside the section's files, `nativeHelpers/`, edited by the skeptic's upheld fixes.
- **Z2.** The two functions as made (`Naming.java:1309-1317`, `:1406-1427`, `PostfixSize` `:1375-1394`), +128 and -92 lines of source; each message before and after; the guard `compiler_tests/IntArithBeyondRun.test` passing on the base ('OK (3 tests)') and the final tree, its commit the rung's first; the suites green; the count and the distance equal; the checker's timing (worker: base 87.4 s, change 85.0 s; skeptic: 104.0 s, 113.3 s in one session; JFR 0 of 5,095 samples in the moved code); the drift check's places left for the batch after (Z2.worker.3, Z2.skeptic.3, Z2.skeptic.4); no sentence of FACTS or the specification made false.
- **M1.** The list, 169 test files moving, and each clause's count (130, 24, 3, 13, 573, 9, 0, 304, 0); the listed tests at their old place under the one library, 'OK (522 tests)', none dropped; the reserved point "a test that stays because a helper of its is shared with a test that stays", reached by nine tests (no program changes); the grep that no moved file names the prelude, empty; 383 renames in one commit; no decision site.
- **M2.** Each corpus's list and its clauses (`other_compiler_tests` 26 of 39 moving, `library_tests` 3 of 23); the run before the move, 'OK (199 tests)'; the four gaps, three moved and R-343 held in place since its api is shared with an `XXX` test that stays (a step not as the section wrote it); step 7's 107 lines turned, 'LISTED 107 PASS 107 FAIL 0 LEAVES 0 GONE 0'; R-1277 and R-747 given in-place expected failures, R-1482 none ('Could not load ...tests.GenericMethodOverloadSetWalk'); no decision site.

## Items for the curator, and where each is in `PLAN.md`

Each item was tested as the brief's "Points to report" asks, against POSITIONS, FACTS, its row, the batch workflow's manual, the batch record's forks, the team's text and the library. Two survive as questions for him, filed under "Off the path, parked", in the new list "Climb batch 42b, listed for his review"; neither holds a launch. Every other item is a settled fix routed to the list for the batch after (phase 4's lines "Beside the steps", each a clause "Climb batch 42b's gather adds ..."), work done in a commit of this batch, a sentence for the skill writer, or a question of form for the coordinator.

| Id(s) | Kind | Where |
|---|---|---|
| G.worker.1, G.skeptic.1, G.judge.1 | fork | "Off the path, parked", "Climb batch 42b, listed for his review": "Fork, G.worker.1, G.skeptic.1 and G.judge.1 of climb batch 42b's rung G (R-1513, `CONTESTED`)", default (a) with (a1), as landed |
| S.worker.1, S.skeptic.1 | ask | the same list: "Ask, S.worker.1 and S.skeptic.1 of climb batch 42b's rung S (R-363)", default the test linked and unrun |
| K1.worker.1, K1.worker.2, K1.skeptic.3 | settled fix | phase 4, the code generator's line, from rung K1: the one-value positions that keep PARAMETERS take RESULT and ELEMENT, a program first, settled by the design's rule that a one-value position never spreads |
| K1.skeptic.1 | settled fix | the same clause: the sites that decide a lone tuple parameter's spread by their own tests ask `Flatten`, settled by the drift check's rule (`coordinator/CLIMB-BATCH-42.md:863-870`) |
| K1.skeptic.2 | settled fix | the same clause: R-1556, settled by `Specification/basic/variables.tex`, "Top-Level Variable Declarations", and walk's answer |
| K1.worker.3, K1.skeptic.6 | form | "Left for the coordinator" below |
| K1.skeptic.4 | form | "Left for the coordinator" below |
| K1.skeptic.5 | form | "Left for the coordinator" below |
| Q.worker.1, Q.skeptic.1 | settled fix | phase 4, the checker's line, from rung Q: a program's own generic coercion from an arrow type, once a run shows it, settled by P-181 |
| Q.skeptic.2 | settled fix | the same clause: `ambiguousInstances` past 64 choices, once a run shows it, settled by P-181 |
| G.worker.2, G.skeptic.2 | settled fix | phase 4, the checker's line, from rung G: one reading of what a type provides, with R-1557, settled by `Specification/basic/traits.tex:555` and the drift check's rule |
| S.worker.2, S.skeptic.4 | settled fix | phase 4, the library's line, from rung S: R-1559, settled by `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:36` and P-37 |
| S.skeptic.2 | settled fix | the same clause: R-1561, settled by the component's declarations (`Library/FortressLibrary.fss:146`, `:156`), the prelude's api and P-180 |
| S.worker.3, S.skeptic.5 | settled fix | phase 4, the test edits' line, from rung S: R-1560, the harness's run of a program named by a path, settled by `compile` and `link` reading the token as a path |
| S.skeptic.3 | settled fix | phase 4, the code generator's line, from rung S's skeptic: R-1562, settled by walk's answer and `Specification/basic/expressions/if.tex` |
| S.worker.4, S.skeptic.6 | form | "Left for the coordinator" below, with the POSITIONS sentences |
| B.worker.1 | settled fix | done in `6fbe7d22d1`: the skeptic's upheld `6fb22a0234` |
| B.worker.2, B.skeptic.1 | settled fix | done in `6fbe7d22d1`: the natives' Effect corrected by the gather |
| B.skeptic.3 | settled fix | done in `6fbe7d22d1`: F-130, F-306 and F-313 rewritten; P-73's sentence, the curator's, in "Left for the coordinator" |
| B.worker.3, B.skeptic.2 | settled fix | for the skill writer, settled by `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`: "For the skill writer" below |
| B.worker.4, B.skeptic.4 | form | "Left for the coordinator" below |
| B.skeptic.5 | form | "Left for the coordinator" below |
| B.judge.1 | form | "Left for the coordinator" below |
| W2.worker.1, W2.skeptic.1 | settled fix | phase 4, walk's line, from W2, and "Left for the coordinator" below: the line `tests/ReturnRuleTupleInstanceRefused.fss<TAB>one` owed to step 7's list, settled by `explorations/coordinator/tools/suite-compiled/run.sh:48-54` |
| W2.worker.2, W2.skeptic.2 | settled fix | phase 4, the specification's line, from rung W2: `Specification/basic/overloading.tex:365-367` reworded to the pair, settled by `Specification/advanced/overloading.tex:418-420` |
| W2.worker.3, W2.skeptic.3 | settled fix | phase 4, walk's line, from rung W2: the load check's receiver reads made calls of `withReceiver`, settled by the drift check's rule |
| W2.skeptic.4 | settled fix | the same clause: R-1558, settled by P-46 and `Specification/basic/conversions-coercions.tex` |
| Z2.worker.1, Z2.skeptic.1 | settled fix | phase 4, the code generator's line, from rung Z2: R-1563, one display of a condition, settled by walk's and the checker's display |
| Z2.worker.2, Z2.skeptic.2 | settled fix | phase 4, walk's line, from rung Z2: R-1564, walk's size operations through `Naming.sizeOp`, settled by P-180 |
| Z2.skeptic.3 | settled fix | phase 4, the code generator's line, from rung Z2: the loader's stamp and `FZZ32.makeSize` call the one fit, settled by the rule that a consolidation deletes each copy |
| Z2.worker.3, Z2.skeptic.4 | settled fix | phase 4, the checker's line, from rung Z2: the numerals' range tables in one place, settled by the drift check's rule |
| M1.worker.1, M1.skeptic.1 | form | "Left for the coordinator" below |
| M1.skeptic.2 | form | "Left for the coordinator" below |
| M1.worker.2, M1.skeptic.3 | settled fix | phase 4, the test edits' line, from rung M1: the eight cited tests, for the tests' move's next rung, settled by the move's rule once the citations are rewritten |
| M1.worker.3, M1.skeptic.4 | settled fix | the same clause: `Compiled5.ax.A1.fss` beside its family, settled by the move's rule |
| M2.worker.1, M2.skeptic.1 | settled fix | phase 4, the test edits' line, from rung M2: `ExportVarRungX` with its helpers and two `XXX` tests, settled by the move's rules 6 and 8 |
| M2.skeptic.3 | settled fix | the same clause: `Go.test` and `IntConversionsRungW.test` with their two citations repointed, settled by the move's clause 5 |
| M2.worker.2, M2.skeptic.2 | settled fix | phase 4, the library's line, from rung M2: `XXXRR64FunctionsRungF` promoted with R-1000's repair, settled by the rows' claims |
| M2.skeptic.4 | form | "Left for the coordinator" below |
| gather.1 | form | "Left for the coordinator" below |
| G.reserved.1, W2.reserved.1, S.reserved.1, S.reserved.2, B.reserved.1, B.reserved.2, Z2.reserved.1 | reserved, landed with its default | "Points to report" above; none consequential, so none is filed for him |

## Left for the coordinator

From `CLIMB-BATCH-42.md`, "After the landing", none of which this run does:

- `PLAN.md`: run 2's lines in their landed form, and the lines it moves to `PLAN-history.md`; "Next" names run 3 of batch 42. The lines that name a closed row are listed below.
- The review queue: item 701 stays until the curator answers it; no line of `review-queue.md` names a row that run 2 closed (the brief's search prints none there).
- The post-batch review and the record-landing, then run 3's amendment.
- K1's guard: K1 landed whole, so its first commit needs no landing of its own.
- No measurement: the commit stage's microGPT checks are correctness checks.

From its "For the record-landing workflow": `process-engineering/record-growth/rungs.csv` gains one row per landed rung, K1 at phase 6 and Q, G, S, B, W2, Z2, M1 and M2 at phase 4, counted from this record's landed commits. The FACTS entries that the list names were rewritten here (above). The POSITIONS sentences that the rungs make false are the curator's to rewrite, each with its true words in the rung's record (on its branch):

- P-188, its last sentence, and P-189, its sentence on `ComparisonTest1` (`explorations/coordinator/POSITIONS.md:86`, `:87`; S.worker.4, S.skeptic.6): true words, "the team's test `one_library_tests/ComparisonTest1.fss`, whose 16 asserts write `SQCAP` between comparisons, compiles and links on the one library as written; its run stops at its `asExprString` asserts, which the prelude's `Comparison` answers by its name and the one library's does not (R-1559), and at its `asDebugString` asserts, which expect the prelude's form (R-363)" (`wip/rung-library-sqcap-rename:explorations/compile-ladder/rung-library-sqcap-rename/record.md`, "Sentences made false, with the words that make them true"). The same record gives `PLAN.md:56`'s true words: "so that the team's `ComparisonTest1`, moved to `one_library_tests/`, compiles and links on the one library; its run waits for R-1559 and the answer on its `asDebugString` lines".
- P-73's sentence "The saturating operators are not in the interpreter's library; they come in a step of their own (R-797), ..." (`POSITIONS.md:101`) is past, and P-38's "So the prelude's swapped spellings of them (R-348) take the specification's meaning, ..." (`POSITIONS.md:41`) is done (B.skeptic.3; `wip/rung-library-saturating-operators:explorations/compile-ladder/rung-library-saturating-operators/record.md`, "For FACTS").

Step 7's list, `explorations/compile-ladder/gate/suite-compiled.tsv`:

- `tests/ReturnRuleTupleInstanceRefused.fss<TAB>one` is owed: W2 changed only the program's `.test` key, so step 7 does not try the program as a candidate (`explorations/coordinator/tools/suite-compiled/run.sh:48-54`), though it passes the gate's driver under the one library with the respelled key (W2's `REPORT.md`, section 3: 'LISTED 2 PASS 2 FAIL 0 LEAVES 0 GONE 0'; W2.worker.1, W2.skeptic.1). The gather added no line, which would also move the lines that B's and Z2's records cite.
- Two listed programs were renamed: `tests/OverloadSingleParamUnbounded.fss` (`:221`) is K1's guard `tests/DispatchArgumentShape.fss`, which passed the driver under the one library ('tests/DispatchArgumentShape.fss one listed PASS', K1's `REPORT.md`, section 2), and `tests/XXXVarargsBesidePlainWalk.fss` (`:342`) is W2's `tests/VarargsExpansionDispatch.fss` (the same run as above). The gate's step 7 drops each old name as gone and tries the new one as a candidate (K1's section in `climb-batch-workflow.js:119`); the list's lines follow at the gate's or the coordinator's pass.

The questions of form:

- K1.worker.3, K1.skeptic.6: the commit message of `dd28658a3a`, on K1's branch, names the imported variable's method `forVarDeclPrePass`; it is `forVarRef` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8377`); K1's `REPORT.md` says so. The branch stays as it is.
- K1.skeptic.4: when K2 to K5 reuse `explorations/compile-ladder/rung-compiled-flatten-one-function/oracle/oracle.sh`, its base side must be given the base build as its tree, or 31 jars differ for reasons that have nothing to do with the rung (K1's `SKEPTIC.md`, "Rules for the skills"; F-354's limit).
- K1.skeptic.5: `explorations/compile-ladder/plan-42/manifest/lists42.py:196` anchors a briefing slice on `NamingCzar`'s 'public static String jvmMethodDesc(' declaration, which K1 deletes; a later briefing that extracts it will not find it.
- S.worker.4, S.skeptic.6: the record's lines that cite `ComparisonTest1`'s old path or its "runs as written" reading, `POSITIONS.md:86`, `:87`, `PLAN.md:56` and R-1473 (closed), with their true words above.
- B.worker.4, B.skeptic.4: the section asks for the walk test "with its .test", but a `.test` beside a plain walk test has no effect (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:841-866`), and none was written; the section's wording is the coordinator's.
- B.skeptic.5: B adds `tests/SaturatingOperatorsWalk.fss` to step 7's list (`suite-compiled.tsv:245` on `main`), M2's file, which the section's Overlaps by file do not name; it merged clean here.
- B.judge.1: the section's Files put `nativeHelpers/` under "Not" with a reason that covers only a missing helper (`explorations/coordinator/CLIMB-BATCH-42.md:1437`), so the worker left a defect of the rung's own operators to its skeptic; a later section that binds existing helpers can say that a wrong helper it binds is fixed in the helper, test first, by P-38.
- M1.worker.1, M1.skeptic.1: clause 5 of the move's rule (`CLIMB-BATCH-42.md:880`) lists the record's files and the skills, but texts that describe the tree also cite `compiler_tests` files by path (`bin/BytecodeOptimizeCompilerTests:17`, `explorations/coordinator/map/dormant-code.md:320`, `explorations/coordinator/tools/orientation/regression/key.md:329`, `CLIMB-BATCH-42.md:1501` with `climb-batch-workflow.js:334`); M1 read the clause over them; M2 and the next move rung should read it the same way.
- M1.skeptic.2: clause 5 and a list headed by a `compiler_tests/` path: decision 1 of M1's `REPORT.md` counts only the heading's own test as named (169 moving, where the other reading gives 123), the planner's figure agreeing; the gather repointed the 28 FACTS lines so.
- M2.skeptic.4: the move's clause 5 was checked by each mover's own script, and M2's pattern missed every citation written from `ProjectFortress/` (M2's `REPORT.md`, "Appendix: the list script"); the next move rungs' sections could give clause 5's check as one grep that the record holds.
- gather.1: `ledger.py landing-check`'s xxx-gone matches a deleted `XXX` test by its file name wherever a file of its stem remains, so R-661, which named the moved `one_library_tests/XXXStridedRangeRungT.test` after `compiler_tests/XXXStridedRangeRungT.test` was deleted, was a finding (`explorations/coordinator/tools/ledger.py:1332-1355`); the gather cleared it by naming the moved `.fss` as R-661's reproducer. The check could compare whole paths where the stem remains in the tree.

New rows with no line on the list for the batch after: none; each of R-1556, R-1557, R-1558, R-1559, R-1560, R-1561, R-1562, R-1563 and R-1564 is named in a clause of phase 4's lines.

Defects that a landed rung's `REPORT.md` or `SKEPTIC.md` gives as read in the code, with no run that shows them; no stage does them, and each owes the probe named:

- K1's `REPORT.md`, "10. Defects": `OverloadSet.getSignature` gives a one-value position the spread form (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:687`, `:749`). Probe owed: an overload set without a principal member at a tuple range, compiled, whose dispatch descriptor holds two types at one position.
- K1's `REPORT.md`, "10. Defects": with several parameters, the dispatch method's descriptor spreads a parameter whose joined type is a tuple (`OverloadSet.java:957`, `:969`), where each member's own method boxes it. Probe owed: an overloaded function of two parameters, one of whose joined types is a tuple, called through its dispatch method.
- Q's `REPORT.md`, "11. Defects and their homes", and `SKEPTIC.md`, "12": `CoercionOracle` infers a generic coercion's static arguments by `inferStaticParams` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:156`, `:243`, `:353`), so an overloaded function value could fix a coercion's instance by the `Or`'s first branch. Probe owed: a program's own generic coercion from an arrow type applied to an overloaded function value whose arrows give two instances, in both orders of its declarations (the skeptic's `SkCoerceArrowA`/`B` and `SkCoerceOpenA`/`B` did not reach it).
- Q's `SKEPTIC.md`, "12": past 64 choices of arrows, `ambiguousInstances` tries one value's arrows at a time (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:433-435`). Probe owed: a call with more than 64 choices whose ambiguity needs two values' arrows chosen together.

## Handover lines

- **K1.** K1 landed tuple spreading as one run-time function, `runtimeSystem/Flatten`, with `Flatten.Role` named at every descriptor call of the code generator; the byte oracle across the base build and dd28658a3a compares 25,548 classes with none differing; the guard `tests/DispatchArgumentShape.fss` (commit 4937c1795f) holds A13, A14 and A15 and the team's pair `h`.
- **Q.** Rung Q (climb batch 42b): the compiled checker refuses a generic call whose overloaded function value fits at more than one instance (R-1491 closed, `XXXOverloadedFnValueGenericArrow`); count and distance unchanged, the checker's time unchanged.
- **G.** Rung G (climb batch 42b, `wip/rung-checker-getter-beside-method`): the getter-beside-method refusal reaches what a trait, object or object expression inherits, on both paths, read over the members that the type provides; R-1494 closes, R-1513 is rewritten CONTESTED for the redeclaration case, a fork for the curator, and R-1557 holds the setter case that the count of parameters misses.
- **W2.** W2 (climb batch 42b): walk's choice at a call reads a varargs declaration at its expansion (R-1309), a numeral's coercion through one pair parameter (R-1508) and two plain dotted methods by their receivers (R-1550, also where the arguments convert), in `OverloadedFunction`'s choice and `Overload.MethodOverload.withReceiver`; R-1309's test promoted to `tests/VarargsExpansionDispatch.fss`; `ReturnRuleTupleInstanceRefused.test`'s key meets the checker's line break, and its program waits for a line in `suite-compiled.tsv`; R-1271, R-1505, R-1509 and R-1553 stay.
- **M1.** M1 (climb batch 42b): 169 of `compiler_tests/`' test files, 463 JUnit tests, moved as written into `one_library_tests/` by the move's rule (`4c6b28a338`); 1,056 stay, among them eight that pass as written but that a live text names by path and nine that share a helper with an expected failure, both for the next move rung.
- **M2.** M2 moved 29 test files of `other_compiler_tests/` and `library_tests/` (111 files) and 3 of the four real gaps onto the one library, held R-343 by an in-place expected failure since its api is shared with an `XXX` test that stays, turned 107 lines of step 7's list to `one` (433 one, 3 prelude), and gave R-1277 and R-747 in-place one-library expected failures; R-1482 has none, since the harness runs no program named by a path.
- **S.** Rung S of climb batch 42b: `SYMMETRIC_PARTIAL` is `SQCAP` everywhere (P-189), R-1473 closes with `ComparisonSqcapWalk`, which joins step 7's list under the one library; the team's `ComparisonTest1` moved to `one_library_tests/` and links there, its run stopped by R-1559 (`Comparison`'s `asExprString`, a settled fix for the batch after) and R-363 (the team's four `asDebugString` lines, an ask for the curator).
- **Z2.** Climb batch 42b rung Z2 (`wip/rung-runtime-size-decisions-once`, `5cf19a0efc` and the report after it): a size's fit to its kind is one function, `Naming.sizeOutOfKind`, that the loader, the checker and walk call, and a size's postfix spelling one reader, `Naming.readPostfix`; walk's refusal words are the checker's; no size accepted or refused otherwise; count 0 and distance 0 as at the last gate, the checker's time 87.4 s base and 85.0 s change; two rows filed, R-1563 (the loader's garbled condition) and R-1564 (walk's long arithmetic of a size).
- **B.** Rung B's branch holds four commits of code and tests (`1ef1e81d9e` test, `9e20f09fb9` one library, `ddcf4f2360` tests respelled and promoted, `5223f1dce1` prelude) and step 7's new line (`81ef4ba5e9`): the one library declares ⊞, ⊟, ⊡ and ⊠ over the saturating helpers, the prelude's box and dot spellings mean what the specification says, R-797 and R-348 close; the skeptic's fixes `6fb22a0234` and `b48d2d0c1d` repair the unsigned saturating products' helpers (NEW-B-1, `NN64` ⊡ by 0 died; NEW-B-2, `NN32` MAX ⊡ MAX was 1), both contested before the judge; count and distance unchanged (the worker's head's tables).

## PLAN.md and review-queue.md lines that name a closed row

Printed, after the closes' commit `888cf29b30`, by the brief's command over the rows that the batch's diff of the ledger shows closed or rewritten as closed (R-19, R-73, R-348, R-797, R-1130, R-1309, R-1473, R-1491, R-1494, R-1508, R-1550; R-19, R-73 and R-1130 were closed before and only rewritten here). Each line, with the closed rows that it names and what it says now, for the coordinator's pass at the landing; none was changed here. No line of `review-queue.md` is printed.

- `explorations/coordinator/PLAN.md:56`, naming R-1473: phase 4's paragraph "P-189's rename: climb batch 42's rung S", its row R-1473 and the expected failure that the rename promotes, and "so that the team's `library_tests/ComparisonTest1.fss` runs on the one library as written" (S's true words above).
- `explorations/coordinator/PLAN.md:64`, naming R-797, R-348: step 4's line on the names, "climb batch 42's rung B declares the specification's saturating operators ... (P-73; R-797), fixes the prelude's swapped ... spellings ... (R-348)" as work to come.
- `explorations/coordinator/PLAN.md:88`, naming R-1309, R-1550: walk's line, its earlier clauses listing R-1309 (a varargs declaration run where a plain one is more specific) and R-1550 (for rung W2 of batch 42's run 2) as open work.
- `explorations/coordinator/PLAN.md:90`, naming R-73: the library's line, the gather's clause from M2, "the compiled checks ... that R-73 and F-122 rest on" (R-73 closed before this batch; the clause is true).
- `explorations/coordinator/PLAN.md:92`, naming R-1550: the specification's line, the gather's clause from W2, "as R-1550's fix, R-1553 and F-435 read it" (true).
- `explorations/coordinator/PLAN.md:136`, naming R-1473: phase 6's batches, climb batch 42 taking "P-189's rename (R-1473; phase 4) as its rung S".
- `explorations/coordinator/PLAN.md:162`, naming R-1473: "Climb batch 42's content", rung S's entry.
- `explorations/coordinator/PLAN.md:163`, naming R-797, R-348: rung B's entry.
- `explorations/coordinator/PLAN.md:165`, naming R-1494: rung G's entry.
- `explorations/coordinator/PLAN.md:166`, naming R-1309, R-1508, R-1550: rung W2's entry.
- `explorations/coordinator/PLAN.md:167`, naming R-1491: rung Q's entry.

## The skill's sentences that the rungs' records name, for the skill writer

The batch writes no skill text. Each rung's record names, with the words that make it true, the sentences of the `fortress-repo` skill that its change makes false or that it adds to; `CLIMB-BATCH-42.md`, "For the skill writer: the passages of `fortress-repo` this batch makes false or needless", names the passages that run 2 reaches (each found on `main` at `68a92f5fa4`): the landed architecture of tuple spreading (K1's revival change, below); `references/compiler.md:51`, the prelude's bullet on the box spellings, and `:37`, "Do not add a declaration to the three prelude files", with its exceptions (B); `references/tests-writing.md:123`, the example `XXXBoxDotSpellingsRungW` (B), and `:58`, the bullet on `one_library_tests/` (M1, M2); `references/interpreter.md`, "What walk checks", and `references/compiler.md`, "The checker's gaps", where W2's, Q's or G's changes make a sentence false; and any sentence that names where a size's fit to its kind is decided (Z2). They are copied here from the records, which are folded and not landed (each still on its branch); line numbers are those of the skill when the rung ran.

### Rung K1

Its revival change's last sentences, below, give the compiler part's text: tuple spreading is one function, its class `runtimeSystem/Flatten`, its roles `Flatten.Role`; a new site that chooses a value's representation outside the sites the design documents name is a defect; three older kinds of site still test the syntax tree and wait for a later consolidation. Its skeptic's "Rules for the skills": a byte oracle's base side is the base build as its tree (K1.skeptic.4; F-354's limit).

### Rung Q

Words that `compiler.md`, "The checker's gaps", "Inference:", could take: "Where an argument is an overloaded function value at a parameter that mentions a static parameter other than as its whole type, the checker infers the static arguments at each of the value's arrows, and refuses the call where they give more than one instance: write the static arguments, as `app2[\String, ZZ32\](hh)`." No sentence of the skill is made false (its record's grep).

### Rung G

None made false: `interpreter.md`, "What walk checks", and `compiler.md`, "The checker's gaps", say nothing of a getter beside a method (G's record). The rule as landed is F-563.

### Rung W2

Its record's "Rules for the skills":

- A `.test` key that names the compiled checker's words must allow the line breaks that the checker's message puts inside them: write `\\s+` between the words (`tests/ReturnRuleTupleInstanceRefused.test`).
- A rung that changes only a program's `.test` file does not make the program a candidate of the gate's step 7, which reads the `.fss` files that the batch added, changed or renamed; such a program joins step 7's list only by a line added to `suite-compiled.tsv`.

The skill states no rule of walk's choice at a call that W2 makes false (`grep -n -i 'reads no receiver\|choice at a call' references/interpreter.md` prints nothing); the rule as landed is F-564, for `interpreter.md`, "How walk evaluates a program", should it take one.

### Rung B

B's `REPORT.md`, section 17 (B.worker.3, B.skeptic.2): `.claude/skills/fortress-repo/references/compiler.md:51`, "Its `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXCROSS` wrap. Its `DOTPLUS`, `DOTMINUS` and `DOTCROSS` saturate, where the one library's `DOTPLUS`, `DOTMINUS` and `DOTTIMES` wrap. It declares no `DOTTIMES` (ledger R-348).", is false: the prelude's box spellings saturate and its dot spellings wrap, with `BOXTIMES` and `DOTTIMES`, as the one library's do. `compiler.md:37`, "The case on record is the saturating and wrapping operators, whose spellings the prelude swaps (ledger R-348, P-73). The last item of the list below gives them.", is past. `references/tests-writing.md:123`, "Example: `compiler_tests/XXXBoxDotSpellingsRungW.test` and `BoxDotSpellingsRungWLink.test`.", names a pair promoted here; `compiler_tests/BoxDotSpellingsRungW.test` with `BoxDotSpellingsRungWLink.test` is now the plain form, and an example of the expected-failure pair needs another test. `library.md`'s bullet on the wrapping operators could name the saturating ones beside them; nothing in it is false.

### Rung Z2

None made false: `grep -rn 'unNATural\|NN32_MAX\|sizeOutOfRange\|refusedInstance\|foldSize\|out of range for a nat' .claude/skills` printed nothing (Z2's record). A sentence that names where a size's fit to its kind is decided, should one be added, names `Naming.sizeOutOfKind` (F-568).

### Rung M1

`.claude/skills/fortress-repo/references/sources.md:1422` names `SelfTypeFromClosureRun` after `compiler_tests/SelfTypeArmRun`, and the test now stands in `one_library_tests/` (M1's skeptic's `leftForGather`). `references/tests-writing.md`'s bullet on `one_library_tests/`, "Where a test goes, and how it passes", now also covers the team's compiled tests moved onto the one library (M1's revival change, below).

### Rung M2

The same bullet of `references/tests-writing.md`: `one_library_tests/` now also holds the team's compiled tests moved onto the one library, and in-place expected failures of programs of other folders, named by a relative path (`tests=../tests/X`), which compile and link there but cannot run (F-566; R-1560).

### Rung S

None named by its record.

## Revival changes, for the skill writer

Each landed rung's "Revival change" section, both its parts word for word, or its line "Revival change: none" with the reason, from the rung's `record.md` on its branch.

### Rung K1 (`rung-compiled-flatten-one-function`)

**The change.** The team's compiled path decided tuple spreading in several places of both layers:
`NamingCzar.jvmTypeDesc`'s `forTupleType` and its flag `boxed`, the clone `jvmMethodDesc`
("Clone of above, to clean things out, TYPE DESCRIPTORS != METHOD DESCRIPTORS"), the bridges of
`CodeGen` and `OverloadSet`, the loader's `Instantiater.visitMethod`, and a flag of
`InstantiationMap` overridden to false ("Quit flattening tuples!") with a second closure field
behind it ("This is a hack"), each call choosing a descriptor's form by flags
(`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1597-1641`,
`runtimeSystem/InstantiationMap.java:234`, `runtimeSystem/MethodInstantiater.java:81-84`, at
2350a5d511). The tree now decides it in one run-time class, `runtimeSystem/Flatten`
(`Flatten.java:14`), which both layers call, and each call of the code generator names the role of
its position, `Flatten.Role`; nothing a program does changes, as the byte oracle across two builds
shows (25,548 classes, 0 differing), and `tests/DispatchArgumentShape.fss` holds the argument's
shapes that spreading must keep. The reason: the representation program extends the spread to
value types, and on several copies chosen by flags each extension would add a copy; the curator's
words: "I fear we must perform some kind of refactoring of the existing code to simplify where
things sit before we go and make the architecture more complex, because it will collapse under its
own weight if we do not consolidate." For the skill's compiler part: tuple spreading is one
function, its class `runtimeSystem/Flatten`, its roles `Flatten.Role`; a new site where code
chooses a value's representation outside the sites the design documents name is a defect; three
older kinds of site, the callee's binding of a lone tuple parameter, the dispatch method's arm
conditions and the call's spread of a tuple-typed argument, still test the syntax tree, and wait for
a later consolidation.

**Provenance.** Rung K1 of climb batch 42, run 2 (42b): the compiler architecture review's
consolidation K1, at the curator's principle "consolidate before complicating" and his "Yes" to
dropping the test first for K1; fork X4's defaults (a string-level function in `runtimeSystem/`,
roles named in code, `jvmMethodDesc` folded); the proposal of 11:51 UTC on 2026-12-14 that the
skill's compiler section teach the landed architecture.

### Rung Q (`rung-checker-function-value-generic-arrow`)

**The change.** The team's checker solves the constraint of a call whose argument is an overloaded function value by any one of the value's arrows: "We solve an Or by solving one of its branches" (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Formula.scala:566-573`; `:428` at `a874948ac`), one branch per arrow (`scala_src/types/TypeAnalyzer.scala:145-156`), so `app2(hh)`, `app2[\T, U\](f: T -> U)`, with `hh(x: ZZ32)` and `hh(x: String)`, compiles at the instance of the declaration written first; the type group's POPL 2019 paper lets a checker take any applicable instance ("no matter which applicable method instance we choose", `Papers/Variance/resolve.tex:920-922`). The tree now refuses such a call wherever the value's arrows give more than one instance, nested domains included, and accepts it where the call writes its static arguments or its expected type leaves one instance (`ProjectFortress/compiler_tests/XXXOverloadedFnValueGenericArrow.test`). The reason: the order of declarations decided the call's static arguments, and no text ranks the instances; the specification makes the mirror case, a static argument that nothing static fixes, a static error that the program writes (`Specification/basic/inference.tex:252-256`).

**Provenance.** R-1491 and the dispatch edge-case suite's case F4; the curator's P-181 ("The order of declarations never decides a call: a rule of the language decides it, or the call is a static error"), read for this case in `explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md`, "Short answer"; nested domains by fork X20's default; climb batch 42b, rung Q.

### Rung G (`rung-checker-getter-beside-method`)

**The change.** The team's disambiguator refused a getter, setter or field beside a dotted method of its name only within one trait or object body (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:991-992` at `2350a5d511`, `partitionDecls`), and both walk and the compiled path loaded an object that inherits a getter `x` from one trait and a method `x()` from another, each running one body for `O.x` and `O.x()` by the order of the extends clause, walk the first trait's, the compiled path the second's. The tree now refuses, on both paths, a getter, setter or field beside a dotted method of its name among the members that a trait, object or object expression provides, its own and those it inherits, with the same words; an own declaration of a member's name at the member's parameter type keeps the member from being inherited, so such a redeclaration of the other kind loads, as the library's redeclarations of `Object`'s getters `asString` and `toString` as methods do. Tests: `ProjectFortress/tests/GetterInheritedBesideMethodPQ.fss`, `GetterInheritedBesideMethodQP.fss`, `GetterInheritedBesideOwnMethod.fss`. Reason: "Getter names may not overlap ordinary method names" (`Specification/basic/traits.tex:555`), read over what a type provides (`:584-591`); the review's probes printed 1, 1 under walk and 2, 2 compiled for one program.

**Provenance.** R-1494 and R-1513; the batch record's fork X15 (the disambiguator as the site); the redeclaration case, whose reading the batch record's default would refuse, left open for the curator (R-1513, CONTESTED); climb batch 42b, rung G.

### Rung W2 (`rung-walk-choice-varargs-numerals`)

**The change.** The team's walk chose between two applicable declarations by `FTypeTuple.moreSpecificThan` on their declared domains (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:837` at `a874948ac`), which reads a varargs parameter as a rest type that is more specific than no plain parameter but `Any`, and a dotted method without its receiver; so `f(n)` for `n: ZZ32` ran `f(xs: Object...)` beside `f(x: ZZ32)` where the varargs one came first, and `x.m(n, n)` at `x: U` ran either `T.m(x: ZZ32, y: ZZ32)` or `U.m(xs: ZZ32...)` by the order of the object's methods. A numeral's own coercion, which the revival added to walk's choice, reached only a declaration of as many parameters. The tree now compares the declarations at the call: a varargs declaration at its expansion to the call's arguments, one tuple parameter as its elements, two dotted methods without static parameters of their own by their receivers beside their parameter types, and a numeral's coercion reaches a declaration of one pair parameter element by element (`tests/VarargsExpansionDispatch.fss`, `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/NumeralMostSpecificWalk.fss`). The reason: "we can think of a functional declaration that has such parameters as though it were (possibly infinitely) many declarations, one for each set of arguments it may be called with" (`Specification/basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"); a declaration is more specific than another "when the second is applicable to every call to which the first is applicable, and not the other way round" (`advanced/overloading.tex`, "Declarations with Static Parameters"), and the rules read a dotted method with its receiver as the pair "$(\Ps_0, \Ps)$" (`advanced/overloading.tex`, "The Meet Rule for Dotted Methods"), so that "among all applicable declarations, one is more specific than all the others" (`basic/overloading.tex`, "Overloading Resolution"); a tuple coerces element by element (`basic/conversions-coercions.tex`, "Coercions for Tuple and Arrow Types"); and the measured failures of the three tests on the base.

**Provenance.** The dispatch edge-case suite's walk rung, its cases V3 and N1 (R-1309, R-1508), and R-1550, filed by the walk load check's rung of climb batch 42's first run; P-46 for the numeral's reach, P-181 that the order of declarations never decides a call; the batch's forks X19 and X28; climb batch 42, run 2, rung W2.

### Rung M1 (`rung-tests-move-compiler`)

Revival change: none. The move changes no rule of the language and no behaviour of either path or library: each moved test runs as the team or the revival wrote it, against the one library, which P-37 makes the compiled path's library; the change is where the tests stand, which the skill's `references/tests-writing.md`, "Where a test goes, and how it passes", describes (its bullet on `one_library_tests/` now also covers the team's compiled tests moved onto the one library).

### Rung M2 (`rung-tests-move-other`)

Revival change: none. The rung moves tests between folders, rewrites four tests' keys to the failure the one library gives, adds three expected failures and turns a list's library column; no behaviour of walk, the compiled path or either library changes, so the revival's Fortress does not differ from any team source by it.

### Rung S (`rung-library-sqcap-rename`)

**The change.** The team's interpreter library spells the operator that combines two comparisons axis by axis `SYMMETRIC_PARTIAL` (`Library/FortressLibrary.fss:143-144`, `:154`, `:182-183`, `:193-194`, `:206` and `Library/FortressLibrary.fsi:105`, `:138-139`, `:148-149`, `:160` at a874948ac), and walk ran `LessThan SYMMETRIC_PARTIAL GreaterThan`. The tree now spells it `SQCAP` (⊓), declaration for declaration, on both paths, and `SYMMETRIC_PARTIAL` names nothing: `tests/ComparisonSqcapWalk.fss` asserts `LessThan SQCAP GreaterThan = Unordered` and three more, under walk and compiled on the one library. The reason: the team's later source, the compiler's prelude (2011), names the same declarations `SQCAP` and states its rule, ``((a, b, c) SQCMP (d, e, f)) = ((a CMP d) SQCAP (b CMP e) SQCAP (c CMP f))`` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1438-1440`, `:1459-1460` on this tree; `:1384-1386`, `:1405` at a874948ac); the team's test `ComparisonTest1` writes `SQCAP` between comparisons; and the interpreter's library already named the `Maybe` types' meet `SQCAP`.

**Provenance.** The curator's P-189 ("Rename SYMMETRIC_PARTIAL to SQCAP everywhere"), his answer to fork P0 of climb batch 41 (review-queue item 659); built by climb batch 42b's rung S; R-1473 closed.

### Rung Z2 (`rung-runtime-size-decisions-once`)

Revival change: none. No rule of the language changes: every size that a path accepted or refused before is accepted or refused so after. Walk's words for a refused size are now the checker's, and the team's walk message 'Negative nats are unNATural' is gone, a message and no rule.

### Rung B (`rung-library-saturating-operators`)

**The change.** The team's compiler prelude spells the integer operators the other way round from the specification: on `ZZ32`, `ZZ64`, `NN32` and `NN64` its `BOXPLUS`, `BOXMINUS` and `BOXDOT` wrap and its `DOTPLUS` and `DOTMINUS` saturate, and its multiplication spellings are `BOXCROSS` (wrapping) and `DOTCROSS` (saturating), with no `DOTTIMES` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843` before this change); the team's compiled tests assert that meaning (`ProjectFortress/library_tests/Integer3.fss:94-126`, `Integer4.fss:94-126`, `NN32.fss:85-86`, `NN64.fss:76-105`). The team's interpreter library declares no saturating operator at all. The tree now follows the specification on both: in the interpreter's library, which both paths read, `BOXPLUS` (⊞), `BOXMINUS` (⊟, binary and prefix), `BOXDOT` (⊡) and `BOXTIMES` (⊠) saturate on the fixed-width integers and equal the plain operations on `ZZ`, declared on `Integral` beside the wrapping `DOTPLUS`, `DOTMINUS` and `DOTTIMES` (`tests/SaturatingOperatorsWalk.fss`, walk and compiled); in the prelude the box spellings saturate, the dot spellings wrap, and `BOXTIMES` and `DOTTIMES` replace `BOXCROSS` and `DOTCROSS` (`compiler_tests/BoxDotSpellingsRungW.test`, `library_tests/Integer.test`, its lines respelled to the meaning each asserts, values unchanged). The reason: the specification gives wraparound addition and subtraction as ∔ and ∸, saturating as ⊞ and ⊟, wraparound multiplication as ⨰ and saturating multiplication as ⊡ or ⊠, "These operations do not overflow." (`Specification/basic/operators/opr-overview.tex:172-176`, `:205-209`), and on ℤ each does exactly what the plain operation does (`Specification/basic-lib/basic-integers.tex:427-474`); the team's 2012 restart of the specification keeps these paragraphs (`Documentation/Specification/Prose/Language/Operators/operator-overview.tick:172-209`); the prelude's reversal comes from one commit that states no reason. A program that relied on the prelude's `BOXPLUS` to wrap now saturates; one that wants wrapping writes ∔, ∸ or ⨰.

**Provenance.** The curator's decisions P-73 (the boxed operators saturate, the dotted ones wrap, `BOXTIMES` and `DOTTIMES` the multiplication spellings, the reversal read as a mistake) and P-38 (a piece of the prelude that moves into the one library is made correct in the prelude, its test lines respelled once), with P-58 (each binding a `builtinPrimitive` of a helper); the batch record's forks X7 (the operators' places) and X10 (the prelude's fix); climb batch 42b, rung B; rows R-797 and R-348.
