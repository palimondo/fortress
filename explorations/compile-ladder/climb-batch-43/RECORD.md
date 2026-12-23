<!-- The gather's record of climb batch 43, run 1 of explorations/coordinator/CLIMB-BATCH-43.md: the order of the rungs, their commits on main, the rows and entries written, what ran on the merged tree, the points to report, the items for the curator and where each is, what is left for the coordinator, and each rung's revival change for the skill writer. -->

# Climb batch 43, run 1: the gather's record

The first run of `explorations/coordinator/CLIMB-BATCH-43.md`: rungs Q, D, N, T, X and K, six finished patches, each cut from `a45ec22ded` on `main`. The gather started from `6980003d80` (`main` after the base: the coordinator's commits, which touch `explorations/` and `.claude/` only), the HEAD it recorded before its first commit. Nothing is merged and each branch stays as it is. One launch of the gather worked the batch. Every rung was approved by its skeptic, with no fix contested.

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| Q | `rung-checker-answers-asked-once` | `2b9ff878d0` | `b82bca83f0` |
| D | `rung-compiled-call-reaches-functional-method` | `bf37bffbc0` | `75f4ac8e29` |
| N | `rung-numeral-beside-value-generic-equals` | `d3b13005f1` | `82a6177fb4` |
| T | `rung-tests-else-clause-compiled` | `c30ece6e8e` | `61ab61cfa9` |
| X | `rung-dead-files-deleted` | `ce0e166ac0` | `6d3792ba92` |
| K | `rung-loader-ten-slow-lines` | `7c21312f9f` | `5e3fcaed6d` |

Then `555bd180ad`, "Close the rows climb batch 43 fixed", and this record's commit, which also holds the FACTS citations that the batch's hunks moved, F-610's limit and `PLAN.md`'s clause on three shifts.

## The rungs applied, in order

Q, D, N, T, X, K, the order that the batch's text gives and that the planner tried (`coordinator/CLIMB-BATCH-43.md`, "The merge of run 1"). No rung lands only with another. The lowest line that each rung edits in a shared file, read from `git diff -U0 a45ec22ded...<branch>` before anything was applied:

| File | Rungs, lowest edited line | Order it asks |
|---|---|---|
| `scala_src/useful/STypesUtil.scala` | Q 536, D 1422 | Q before D |
| `scala_src/overloading/OverloadingOracle.scala` | D 57, Q 74 | D before Q |
| `scala_src/typechecker/CoercionOracle.scala` | Q 81, N 577 | Q before N |
| `compiler/codegen/CodeGen.java` | D 3199, N 5911 | D before N |
| `Specification/appendices/changes.tex` | N 3130, D 3334 | N before D |
| `explorations/compile-ladder/gate/suite-compiled.tsv` | T 21, N 106, D 147 | T, N, D |
| `ProjectFortress/tests/RR32SiblingRungV.fss` | T 10, N 53 | T before N |
| `runtimeSystem/Naming.java` | K 984, N 1369 | K before N |

By these lines alone, two pairs are ordered both ways and keep the manifest's order, Q before D and D before N; T would go before D and N, and K before N. The batch's text settles the order otherwise, T after N and K last, and it costs nothing: T's hunk in `RR32SiblingRungV.fss` and K's in `Naming.java` replace lines one for one and shift none, and no record cites a line of `suite-compiled.tsv`.

## Conflicts

None: all six patches applied cleanly with `git apply --3way --index`. Each rung's files on `main` after its commit equal its branch head's, but the shared files above, which hold the other rungs' hunks too; its `REPORT.md` and `SKEPTIC.md`, whose row placeholders the gather replaced with the rows' numbers; and the files that the gather corrected (below). Each `record.md` was folded and not landed; rung N's `decision-record.md` landed.

## The lines that another rung's hunks moved

The rungs' `REPORT.md`, `SKEPTIC.md` and `decision-record.md` keep the lines of their branches; the FACTS entries that the gather wrote cite the merged tree. On `main`, for a line at the branch head:

- `scala_src/useful/STypesUtil.scala`: D's lines below `:1134` move +4 (`reachedOverloadings`, `:1439-1508`, is `:1443-1512`). Q's are unmoved.
- `compiler/codegen/CodeGen.java`: D's lines below `:5928` move -2 (`forwardToMember`, `:10488-10514`, is `:10486-10512`); N's below `:3202` move +8. T's `:9394-9395`, `evalArg`, is `:9400-9401`.
- `scala_src/typechecker/CoercionOracle.scala`: N's lines move by Q's hunks, +1 below `:137` to +3 below `:339`; Q's below `:579` by N's, -6.
- `Specification/appendices/changes.tex`: N's lines below `:3350` move +1 (its two entries, `:7808-8009`, are `:7809-8010`); D's below `:3146` +3 (`:3331-3337` is `:3334-3340`).
- `runtimeSystem/Naming.java`, `scala_src/overloading/OverloadingOracle.scala`: K's and D's lines are unmoved, and so are N's in the first.

## What ran on the merged tree

On `5e3fcaed6d`, the last rung's commit; the code did not change after it.

- **`ant clean`, once, before the first build**, as rung X's skeptic left it: 'BUILD SUCCESSFUL', and `find ProjectFortress/build -name 'HygienicRenamer*.class'`, which printed the old class before it, prints nothing after it. Then `ant compileAll`: 'BUILD SUCCESSFUL', 'Total time: 1 minute 12 seconds', both caches folders started again, empty; then the library order, five compiles with rc=0 and the five jars in `default_repository/caches/bytecode_cache/`.
- **The program that rung D's skeptic left**, `explorations/perf-probes/generic-equals/programs/InGeneric.fss`, compiled against the one library, whose fourteen components were compiled first ('OK (14 tests)'), and under walk. `Plain`'s own `=` runs below the library's generic one, as under walk: both paths print 'same: RR64 true, RR32 true, String true, Digit true, Plain true'. So the case that R-1307 held in the one library is cured, and no row is owed. Both paths also print 'diff: ... Plain true', since the library's `=/=` compares a type below no trait of its own by `SEQV` (R-807). The compiled run then dies at the program's list of pairs, 'ClassCastException' of a `FlatString` to `StandardPartialOrder`, which R-773 holds, on the base too; walk runs to the end.
- **Three programs that rung T left for rung N's rule**, `FORTRESS_LIBRARY=one fortress typecheck`: `tests/IntSemanticsRungI.fss` is accepted. `tests/NativeHelperShiftPowerWalk.fss` has 2 errors, `:171` and `:172`, and `tests/WrapOperatorsRungD.fss` 1, `:68`, each an `NN64` shifted by a written numeral, 'Ambiguous coercion in call to operator RSHIFT' or 'LSHIFT' (R-1277, as rung N rewrote it). So rung T's sentence that rung N's rule "reaches all thirteen lines" (its `REPORT.md`, section 3) holds for the ten shifts of a `ZZ64` and not for these three (gather.1).
- **The specification**, built once on `main`'s text after `82a6177fb4`, the last commit that edits `Specification/`: `./ant genSource && ./ant tex`, 'BUILD SUCCESSFUL' twice, the count of undefined references, multiply defined labels and undefined control sequences 0. Its PDF is copied to `tmp/gather/fortress-batch-43.pdf` for the commit stage, and the build's files are removed.
- **No demo and no test of a rung ran**: the planner ran the 52 demos on the six patches merged (`coordinator/CLIMB-BATCH-43.md`, section 2), and the gate runs the tests on this tree.

## Rows opened

Each has its home, a clause of `PLAN.md` on the line named:

| Row | Placeholder | Section | Claim, in short | Home |
|---|---|---|---|---|
| R-1673 | NEW-Q-1 | 5 | The compiled checker never finds two written types with a type parameter alike | phase 4, the checker's line |
| R-1674 | NEW-Q-2 | 5 | A reference to a name with a generic declaration refused beside another argument, 'Unbound type: T' | phase 4, the checker's line |
| R-1675 | NEW-D-1 | 5 | Compiled, a method that a generic trait or object declares at its own static parameter never runs where a call reaches the object at a wider supertrait | phase 4, the code generator's line |
| R-1676 | NEW-T-1 | 3 | `tests/InferCoercionRungK.fss:21` is ill-typed: it adds two values of `T extends Number` | phase 4, the test edits' line |
| R-1677 | NEW-T-2 | 10 | `Library/String.fsi` declares no getter `avFlat` on `StringStats` | phase 4, the library's line |
| R-1678 | NEW-T-3 | 12 | `tests/ArrayElementAlgebra.fss:6` is ill-typed: it reads members of an `Any` | phase 4, the test edits' line |
| R-1679 | NEW-T-4 | 12 | Compiled, the void value written as the argument of a parameter of type `Any` stops the code generator | phase 4, the code generator's line |
| R-1680 | NEW-X-1 | 14 | `ant compileAll` keeps the class files of a deleted source | "Climb batch 42's content, and the list for the next planning", "The build and the last leftovers of the dead code" |

N and K open none.

## Rows rewritten or noted

- D: R-537, narrowed to a set of generic declarations of which none is less specific than every other; R-1212, whose `U` form runs now; R-1587, which now also holds across components; R-854, the later bound in a `where` clause refused by the code generator too.
- N: R-1277, narrowed to an `NN64` shifted by a numeral and a program's `k(W, 40)`; R-1449, R-528, R-1016, R-1166 and R-1541. Its new line of R-1307 was left out, since rung D closes the row.
- T: a note on R-339 and one on R-661.

## Rows closed

In `555bd180ad`, each by its rung's commit on `main` and its test:

- D (`75f4ac8e29`): R-1307, `compiler_tests/CrossComponentDispatchMethod.test`; R-1635, `CrossComponentDispatchGenericBelow.test`; R-1662, `FunctionalMethodOverloadSelfPlaces.test`; R-1663, `OverloadGenericArmBoundUnmet.test`; R-1664, `CrossComponentDispatchGenericCover.test`.
- N (`82a6177fb4`): R-1628, `tests/NumeralEqualsNumberWalk.fss`; R-1017, `tests/NumeralMostSpecificWalk.fss`; R-1566, `tests/SmallIntegerTypes.fss`; R-1444, `tests/NumeralMeetingRuleWalk.fss`; R-506, `compiler_tests/InferManyLoneParameters.test`; R-1661, `tests/NumberMixedEqualityWalk.fss`.
- T (`61ab61cfa9`): R-1293, `tests/IntegerMaxNumMinNum.fss`; R-1653, `tests/ArrayFactoryNumberTypes.fss`.
- Q, X and K close none.

`ledger.py landing-check a45ec22dede17b4e365a38f7948c479ab2399a53` printed no finding after the closes, and again before this record's commit.

## FACTS entries

- Q: F-586 rewritten under a new title (the checker's repeated questions asked once), F-621 (what a comparison of two declarations costs).
- D: F-444 and F-603 rewritten to the landed form, the skeptic's two fixes in them; F-620, F-622, F-50, F-174, F-250 and F-547.
- N: F-599 and F-622 replaced by the rung's text; F-324, F-341, F-342, F-349, F-366, F-566 and F-571; and three that its record does not name, F-73 (R-1444 and R-506 cured), F-620 (the 37 declarations gone) and F-173 (the inference chapter's new rule, in `555bd180ad`).
- T: F-138, F-616, F-617, F-610, F-97 (step 7's list on the merged tree, 493 programs under the one library and 2 under the prelude) and F-133.
- X: F-623 added (`ant compileAll` keeps a deleted source's classes); F-236 and F-591.
- K: F-624 added (what the first array of a new length costs); F-25, which lock the class loader holds.

The citations that the batch's hunks moved, each entry read against `git diff -U0 a45ec22ded HEAD -- FILE` and written by `record.py set` in this record's commit: F-75, F-119, F-140, F-174, F-264, F-314, F-333, F-349, F-356, F-373, F-408, F-437, F-451, F-456, F-479, F-482, F-492, F-502, F-503, F-510, F-512, F-513, F-523, F-547, F-549, F-561, F-562, F-563, F-564, F-567, F-569, F-600. Left as they are: F-519, whose lines are those of the code that it names, and each citation pinned to a commit, as F-85's, F-92's, F-403's and F-489's.

## The corrections owed, made by the gather

- Rung X's leftover, the territory map's lines that name a deleted file or folder, in `6d3792ba92`: `map/dormant-code.md`, four rows deleted and one name taken out; `map/modules-and-phases.md`, two rows deleted, six lines corrected and three folders counted again; `map/spec-to-implementation.md`, six lines, `ExclusionOracle.scala` out of two of them.
- Rung X's `ant clean` (above).
- Rung D's two sentences of the specification stand as its skeptic corrected them (`cf90b393c1`). No rung lists another sentence made false and left.
- Rung N's new lines of rows: seven were owed, six written and R-1307's left out (above).

## Each skeptic's fixes and contested rulings

No ruling was contested.

- Q (approved): `091a9ac131`, a correction: the expected failure of R-1674; `bc33d431e9`, a correction: F-586 and F-621, which the rung makes false; `e935fce0f9`, a correction: a gated test that a coercion's answer under one `where` clause is not another's; `ebac9f91cf`, a correction: one comment line.
- D (approved): `5c60b3517b`, a defect: a call whose set holds the caller's own lone generic declaration died, 'NoSuchFieldError ... table'; `79a1693d06`, a defect: a generic arm did not ask the bound that a `where` clause gives, so a wrong body ran; `82581b6b5d`, a correction: the expected failure of R-1675; `cf90b393c1`, a correction: the specification's two sentences; `61d758edbb`, a correction of the record.
- N (approved): `4c97dba53d`, a correction: a number typed by a type parameter or `AnyIntegral` in the text, a test and the record, with R-1541's expected failure; `36eaeb81d1`, a correction: what a generic body's `b = 0` does compiled.
- T (approved): `3af5802ca6`, a correction: R-1678 and R-1679, and the base's refusal of two programs shown by a run.
- X (approved): `e3db470c88`, a correction of the record: what else names the Derby jars, the rule for the skills, a file that the map named though it was gone.
- K (approved): `e9eff7a9d8`, a trim: the set named by the file's imports, the unused import of `Vector` dropped; `3c6ff48f35`, corrections of the record.

## Files missing

None: each branch holds its rung's `REPORT.md`, `record.md` and `SKEPTIC.md` (`git cat-file -e`).

## The rungs that did not land

None: all six were approved and landed.

## Points to report

All reversible; none holds the push (each `holdsPush` false, `cannotBeUndone` false), and no step against a decision on record was taken.

The reserved points that a landed rung reached and that change what a program does or accepts, each landed with its default, as landed (the landing's one line):

- **D.reserved.1.** Three programs of step 7's list pass compiled that did not before, beyond the three promoted tests: `tests/XXXOverloadExistentialMeetWalk.fss`, which died at its overload class, `tests/GenericWhereBesideUnboundedWalk.fss`, whose generic arm now asks its `where` clause's bound, and `tests/TraitGenericMethodInference.fss`, not run on the base, so no cause is claimed for it (`explorations/compile-ladder/gate/suite-compiled.tsv:389`, `:149`, `:320`; `compile-ladder/rung-compiled-call-reaches-functional-method/REPORT.md:112`, `:116`). Default: as landed.
- **N.reserved.1.** Compiled, `=` beside a number typed by a type parameter, by `AnyIntegral` or by a `T extends Integral[\T\]` turns from `true` to `false` where the two types differ, so a generic Euclid whose base case is `if b = 0` raises `DivisionByZero` at a `ZZ64` and a `ZZ32`, where the base and walk give 6 (`compile-ladder/rung-numeral-beside-value-generic-equals/SKEPTIC.md:51-82`; `ProjectFortress/tests/XXXNumeralBesideAnyWalk.fss`; `ProjectFortress/one_library_tests/XXXOneLibraryIfBranchConverted.fss`). Consequential, so it is filed for the curator too, with N.skeptic.1. No library component, no suite and no line of microGPT that the rung searched holds such a comparison. Default: as landed, `false`.

The reserved points that none reached or that change nothing: Q's (no answer of the checker changed, by the tables, the outputs and 29 programs on both checkers); N's second (no line of the team's changed beyond `=`, `=/=`, `assert` and `deny` of two values); T's (none); X's (no command stopped working on a clean build; over a build older than the deletion `MethodSizeJUTest` is red until `ant clean`, which the gather ran); K's (no name of 17,177 spelled otherwise).

The other points that each rung reached, by its lists (the rung's `REPORT.md`, "Points to report", and its `SKEPTIC.md`):

- **Q.** The four patches are the probe's, by the hashes of their changed lines; the unit test counts 256 comparisons on the base and 16 on the change; the count stage 449.9 s and 151.7 s (worker), 344.2 s and 205.2 s (skeptic), tables and outputs equal; two tests in `compiler_tests/`, a folder that the section's list lacks.
- **D.** The patch is the probe's byte for byte, and the skeptic's two fixes follow it in `OverloadSet.java` and `CodeGen.java`; each test red on the base and green on the change; the count stage 256 s and 294 s (worker), 320 s and 381 s (skeptic), tables equal; three paths outside the section's files (the two of the specification, step 7's list). Two answers that change and that the section does not reserve, from its `SKEPTIC.md:67` and `:91`: a function whose `where` clause bounds a parameter by one declared later, `where { A extends B }` for `[\A, B\]`, stops the compile, 'Bad Scoping of static parameters', where the base ran its body at every value (R-854); and an api's declaration whose size condition is false at the call runs in place of the caller's own (R-1587).
- **N.** The five patches are the probe's, five hunks' line numbers apart; no answer differs from the probe's table as corrected; `n SEQV 7` and the ten pairs with no common type unchanged; four tests of the prelude whose verdict changed (`REPORT.md`, section 4); 17 places of the specification (`decision-record.md`, section 2); the team's lines changed, `Library/FortressLibrary.fss:96,98,311-336` and `.fsi:69,71,251,252,260,261`; the count stage 5m24.9s and 4m37.4s (worker), 4m56.6s and 3m1.5s (skeptic), tables equal; three files for R-1541 outside the section's list.
- **T.** Eighteen of eighteen files pass under walk, eleven compiled; the seven lines that stop the others (`REPORT.md`, section 3), three of them read again above; two expected failures and step 7's list outside the section's files.
- **X.** No hit of any name beyond the patch's edits; the build and `MethodSizeJUTest` pass after `ant clean`.
- **K.** 17,177 names and none differs; 22.57 s and 11.73 s for the first arrays of 200 lengths.

## Items for the curator, and where each is in `PLAN.md`

Each item was tested as the brief's "Points to report" asks, against POSITIONS, FACTS, its row, the batch workflow's manual, the batch record, the review queue, the team's text and the library. One survives as a question for him, a fork that is evidence for review-queue item 714; it holds no launch.

| Id(s) | Kind | Where |
|---|---|---|
| N.skeptic.1, N.reserved.1 | fork | "Off the path, parked", the new list "Climb batch 43, listed for his review": "Fork, N.skeptic.1 of climb batch 43's rung N, evidence for review-queue item 714 and no new item"; default, as landed: `false` |
| Q.worker.1, Q.skeptic.1 | settled fix | phase 4, the checker's line, from rung Q: R-1673, settled by the function's own comment (`types/TypeSchemaAnalyzer.scala:267-273`) |
| Q.skeptic.2 | settled fix | the same clause: R-1674, settled by `Specification/basic/inference.tex`, "The Static Arguments of a Call" |
| T.worker.1, T.skeptic.1 | settled fix | phase 4, the test edits' line, from rung T: R-1676, settled by P-165 |
| T.worker.2, T.skeptic.2 | settled fix | the same clause: the key of `tests/NatValueZZ32Walk.test:1`, settled by the form of `tests/ReturnRuleTupleInstanceRefused.test:1` |
| T.skeptic.4 | settled fix | the same clause: R-1678, settled by `Specification/basic/expressions/field-access.tex`, "Dotted Field Accesses" |
| T.worker.3, T.skeptic.3 | settled fix | phase 4, the library's line, from rung T: R-1677, settled by the component, `Library/String.fss:529` |
| T.skeptic.5 | settled fix | phase 4, the code generator's line, from rung T: R-1679, settled by `Specification/basic/types-vals-vars.tex`, "Special Types" |
| T.worker.4, T.skeptic.6 | form | left for the coordinator (below) |
| X.worker.1 | settled fix | done by the gather: `ant clean` on `5e3fcaed6d` before the first build of the merged tree (above) |
| X.worker.2, X.skeptic.3 | settled fix | "Climb batch 42's content, and the list for the next planning", "The build and the last leftovers of the dead code": R-1680 |
| X.worker.3, X.skeptic.4 | settled fix | the same entry: the Derby jars |
| X.skeptic.1, X.skeptic.2 | form | left for the coordinator (below) |
| K.worker.1 | settled fix | done in `5e3fcaed6d` (the skeptic's `e9eff7a9d8`) |
| K.worker.2, K.skeptic.1 | settled fix | phase 4, the code generator's line, from rung K: the two expressions of `MethodInstantiater.java` |
| K.worker.3, K.skeptic.2 | form | left for the coordinator (below) |
| gather.1 | settled fix | phase 4, the test edits' line: three shifts of an `NN64` that still stop two programs, settled by R-1277 |
| gather.2 | form | left for the coordinator (below) |
| judge-gate.1, judge-gate.2, judge-gate.3 | form | left for the coordinator (below) |
| D.reserved.1 | reserved point | "Points to report", above, for the landing's one line |

None was left without a home.

## The review's corrections

The merged-diff review ran twelve small programs on `084ebfb544`, whose code is `5e3fcaed6d`'s, each into a private caches folder, and two of them on the base `a45ec22ded` too, through `old-fortress.sh`. What it changed in the record:

- **Rung N cures two rows that nobody had listed.** Both are closed by `82a6177fb4`.
  - R-1547. `m(1, 2)` for `m[\U\](x: U): String = "generic"` beside `m(a: ZZ32, b: ZZ32): String = "pair"`, compiled, prints `generic` on the base and `pair` here, on both libraries, as walk does. A tuple of numerals that a type parameter takes whole now stands at its numerals' defaults (`scala_src/typechecker/impls/Functionals.scala:2376-2379`, from patch 3). The dotted form still dies (R-1546). No gated test holds the answer, so one is owed (review-routed.1).
  - R-327. `verify(3037000500+j, 2)` for `verify(n: ZZ64, k: ZZ64)` and `j` in -1 to 1, compiled on the prelude, prints -1257966797, -1257966796 and -1257966795 on the base, a wrong value with no error, and 3037000499, 3037000500 and 3037000501 here. The team's `library_tests/ChooseTest3.fss`, whose line 125 has that call, runs compiled to `PASS`. The cause, by reading, is R-1566's, a range check that did not look through the type of `self`, so R-1566's test holds it.
  - Both are answers that change beyond the sections of the probe's report that N's first reserved point names, and both are the right ones.
- **R-1681 opened**, and F-421 and F-138 corrected: a run in place of a reading. For `i: ZZ32` and `n: ZZ64`, `i DIVREM n`, `i DIVMOD n` and `i DIVIDES n` are refused on both paths; compiled against the one library, 'Could not check call to operator DIVREM - (Integral[\I\], I)->(I, I) is not applicable to an argument of type (ZZ32, ZZ64).' `n DIVREM i` and `100 DIVREM n` run at `ZZ64` on both paths, 9 and 0, 2 and 10 for `n` 45 and `i` 5. The two entries said that a numeral first is refused too. The repair was on the library's line of phase 4 already.
- **FACTS that rung N made false and its `record.md` does not name:** F-131 and F-597 (the `=` between two number types), F-139 (an `RR32` with a float numeral), F-280 (the general `=/=` and `assert`, generic now). F-569's citation of `FortressBuiltin.fss`, which the batch moved and which was wrong before it too.
- **Rows that quote what the batch changed:** R-807 and R-923 (the general `=`, now generic, and its lines), and R-1679 (the lines of `evalArg` on `main`).
- **Seen again on the merged tree, D's dispatch and N's `=` together:** a generic Euclid whose base case is `if b = 0` gives 6 at `ZZ` and raises `DivisionByZero` at a `ZZ64` and a `ZZ32`, compiled, and gives 6 at each under walk (N.reserved.1); with `if b = b - b` it gives 6 at both on both paths.
- **For the coordinator, with gather.2:** P-46's last sentence, "R-537: the compiled dispatch between two generic declarations of one name with different bounds", names what rung D cured. R-537 is now a set of which no declaration is less specific than every other; two whose static parameters share a name are R-1212.
- **For the coordinator, `coordinator/CLIMB-BATCH-44-notes.md`, rung B's section** (review.1): its step 1, the check of `z DIVREM w`, is done and its row is R-1681, not `NEW-B-1`; `2 DIVIDES w` answers. Step 1's program is `ProjectFortress/tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, the row's expected failure, which rung B's step 2 promotes. Its step 5 is climb batch 43's rung T. In place of it the step takes review-routed.1 and review-routed.2 of `PLAN.md`'s test edits' line (phase 4): a compiled test of `m(1, 2)` and of `3037000500 + j`, and four messages of `tests/RR32SiblingRungV.fss`. Its step 4's `Library/FortressLibrary.fss:5338` is `:5288` now.

The gate's step 7 ('LISTED 495 PASS 495 FAIL 0 LEAVES 0 GONE 0', 'CANDIDATES 7 JOINS 1', `tests/IntSemanticsRungI.fss` joining under the one library): the six candidates that failed, each on record before it, so no row is new.

- Under the one library:
  - `tests/InferCoercionRungK.fss:21` ('Could not check call to operator +' at `(T, T)`), R-1676. The test is ill-typed: its `T extends Number` declares no `+`.
  - `tests/IntegerOrderNumerals.fss`, which compiles and whose run dies at `:60` (R-339), then is refused when it is linked, at `Library/Shuffle.fss:23` ('Could not check call to function seq' at a `Range[\ZZ32\]`), R-661. Both constructs are valid, and walk runs them.
  - `tests/NatValueZZ32Walk.fss:19` ('Right-hand side has type ZZ32, but declared type is NN32.'), a right refusal in the checker's words, where the test's key names walk's. The settled fix of the key is on the test edits' line of `PLAN.md`, phase 4 (T.worker.2).
  - `tests/NativeHelperShiftPowerWalk.fss:171`, `:172` and `tests/WrapOperatorsRungD.fss:68` ('Ambiguous coercion in call to operator RSHIFT', 'LSHIFT', at an `NN64` and a numeral), R-1277. The calls are valid (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution").
  - `tests/StringAvFlat.fss:17` ('String.StringStats has no getter called avFlat'), R-1677. The refusal is right by the api as it stands.
- Under the prelude, those six and `IntSemanticsRungI`, at names that it does not declare ('Array is undefined', 'ZZ8 is undefined', 'Variable big is not defined', 'No such method String.stats'), and `NatValueZZ32Walk` and `StringAvFlat` also at `"" || v` for a `v: Any`, since the prelude's `||` takes an `Object`. The prelude's own text is not repaired (P-38; F-97).

## The gate's red line, and its repair

The gate on `084ebfb544` had one red line and no failed test: 'COUNT DOWN	system/SystemJUTest	1122 -> 1121'. Rung N deleted `ProjectFortress/tests/XXXNumeralBesideTypeParameterWalk.fss`, whose one assertion, `g(5)` giving "nn32", stands with its value at `ProjectFortress/tests/NumeralMostSpecificWalk.fss:118` and passes.

The gate's judge (`JUDGE-gate.md`) keeps the deletion, finds no rung at fault, and has the batch write the test that R-1681 owed. The review had opened that row with the reproducer `none`, where a defect that the specification settles gets a gated expected failure in the change that measures it.

The new test is `ProjectFortress/tests/XXXDivRemNarrowerIntegerFirstWalk.fss`: `DIVREM`, `DIVMOD` and `DIVIDES` of a `ZZ32` on the left of a `ZZ64`. Walk refuses it at its first call, `i DIVREM n`, 'Failed to find any matching overload, args = (-45: ZZ32,7: ZZ64)'. With both narrower operands declared `ZZ64` every assertion holds, and the harness reports the file red, as it will once the repair lands. It is one test of `testSystem`, so the count is 1122 again.

R-1681 stays open and names the test, as F-421 and the library's line of `PLAN.md`, phase 4, now do. The repair's report is `REPAIR-gate.md`.

## Left for the coordinator

From `CLIMB-BATCH-43.md`, "After the landing", none of which this run does:

- `process-engineering/record-growth/rungs.csv`: one row per landed rung, with the phases of the record's table: Q, D, N and T at phase 4, X and K at phase 6.
- POSITIONS: P-173 gains the words on a value that counts as beside a numeral only where the declaration takes both at one type, his answer to review-queue item 715, and loses "Both paths depart beside a typed value (R-1628) and at a type parameter without a bound (R-1017)"; P-165 loses "The tree departs: it declares 82 `=` between two number types ... (R-1661)".
- The review queue: item 715 is answered; items 713 and 714 stay open, 714 with the evidence of N.skeptic.1. Item 713's entry gives the default `true`, by the probe's patch 5, which the rung did not apply: `n SEQV 7` stays `false` as landed.
- `PLAN.md`: the entries that this run built, "The checker's growth with the library", "The numeral rule and the generic `=`" with its six sub-lines, and "A compiled call that reaches another component's functional method", in their landed form; R-1293's and R-1653's edits off the test edits' line; step S7 of "The disk caches", two of whose four folders are gone; and "Where we stand". The lines that name a closed row are listed below.
- `CLIMB-BATCH-43.md`, "After the landing", its last line: the probe programs that D's section leaves out go into `tests/CrossComponentDispatchWalk.fss` in a later rung; no line of `PLAN.md` names it.

Step 7's list, `explorations/compile-ladder/gate/suite-compiled.tsv`, 495 programs on the merged tree (477 on the base): D adds three programs, N four and moves `FixedWidthOverflowRungB.fss` to the one library, T eleven. `tests/IntSemanticsRungI.fss` is not on it and passes the compiled checker since rung N (above); the gate's step 7 tries it as a changed program. `tests/NativeHelperShiftPowerWalk.fss` and `tests/WrapOperatorsRungD.fss`, which `CLIMB-BATCH-43.md`'s section T and PLAN's test edits expect to join, still stop at R-1277.

The questions of form:

- T.worker.4, T.skeptic.6: the limit of 900 s for the one library's build in `explorations/coordinator/tools/suite-compiled/run.sh:97` ran out where several rungs ran beside it, at the seventh of fourteen components, at a load of 22 to 24 on 4 CPUs (`compile-ladder/rung-tests-else-clause-compiled/REPORT.md:54`).
- X.skeptic.1: `coordinator/CLIMB-BATCH-44-notes.md:554` still gives rung S the deletion of `presyntax_cache` and `syntax_cache`, which X did; its `:220` says that X edits only `JavaDBRepository.java` under `repository/`, but X also edits `ProjectProperties.java:304-325`.
- X.skeptic.2: the skill gives only `ant compileAll` for an edit of Java or Scala (`references/build-and-caches.md`, "Two layers of code"); after the deletion of a source, each tree with an older build needs `ant clean` once first (F-623). Other worktrees seeded before this batch, `/home/user/fortress-base43` among them, hold the 22 old classes.
- K.worker.3, K.skeptic.2: `coordinator/CLIMB-BATCH-43.md`, section K, "For the skeptic", says that `loadClass` holds a lock for each name, not one for all; it is the loader's own monitor, one for all names (`runtimeSystem/InstantiatingClassloader.java:252`; F-25).
- gather.2: P-46 (`coordinator/POSITIONS.md:54`) and P-49 (`:57`) also say that both paths, or the checker, depart beside a typed value (R-1628). False since rung N; the batch's "After the landing" names P-165 and P-173 alone.
- judge-gate.1: a batch that rightly deletes a test file turns its own gate red, even where its record foresaw the loss (`coordinator/CLIMB-BATCH-43.md:92`). Two ways: `gate_compare` takes declared losses from the manifests, as step 7 takes its `LEAVES` and `checker_compare` its declared crash; or the planner's record names, beside each file that a rung deletes, the test that keeps its suite's count, as climb batches 8 and 29b did (`JUDGE-gate.md`, "For the coordinator").
- judge-gate.2: after this repair the script runs `testSystem` again, 7 min 25 s at this gate, and with it the whole of step 7, about 52 minutes, because it ties step 7 to `testSystem` (`coordinator/climb-batch-workflow.js:1407-1410`, `:1739`). The library, the compiler and the 495 listed programs are unchanged by one new file that is not on the list, so only that file's own trial is new. A step 7 on the changed files alone would say the same in minutes.
- judge-gate.3: `coordinator/CLIMB-BATCH-44-notes.md`, rung B, its steps 1 and 2 and "The test first" can name `tests/XXXDivRemNarrowerIntegerFirstWalk.fss`, to be promoted, in place of a program still to write.

New rows with no line on the list for the next planning: none ("Rows opened", above).

Defects that a landed rung's `REPORT.md` or `SKEPTIC.md` gives as read in the code, with no run that shows them:

- X's `REPORT.md:89`: `${build}` is on the compile class path (`build.xml:192-194`), so in a tree built before a deletion a source that still uses a deleted class should compile, and fail only on a clean build. Probe owed: a scratch source that uses a deleted class, compiled over an old build and over a clean one. The other half of R-1680, on its line.

## Handover lines

Each rung's line from its `record.md`, its placeholders replaced by the rows' numbers:

- **Q.** Rung Q: the checker compares a reference's types within one outline, answers a judgement on two types once, and keeps a type's coercion arrows; the count stage fell from 449.9 s to 151.7 s in one session under load, its table and output equal. The amount is held by `TypeSchemaAnalyzerJUTest` and `AnswersMemoJUTest`. `XXXSizeConditionCoercionTwoScopes` holds that an answer under one `where` clause is not another's. Left open: the comparison of written types never finds two types with a type parameter alike (R-1673), and a reference to a name with a generic declaration is refused beside another argument (R-1674).
- **D.** A compiled call now runs the most specific declaration of its name in any component also where that is a functional method or a generic declaration, as walk does: one function decides the call's set, by the probe's patch. R-1307, R-1635, R-1662, R-1663 and R-1664 are closed, R-537 is left with a set of generic declarations that has no principal member. A generic arm now asks its `where` clause's bound too. Not reached: a functional method that a generic trait declares at its own static parameter, where another component declares the wider one (R-1675). The checker's count and its whole output over the library are the base's.
- **N.** The rung on a numeral beside a value and the generic `=` is done on its branch: the five patches as on file, the two new entries of Appendix I, two new expected failures (an `NN64` shifted by a numeral, R-1277; an `if` that converts its block's value, R-1541); six rows close, seven are rewritten, one of them (R-1307) by the dispatch rung if it lands. Left as they are, the curator's: `n SEQV 7` and `=` between two numbers whose types no type takes both, each `false` on both paths.
- **T.** Rung T: the seventeen programs of R-1293 and `ArrayFactoryNumberTypes` (R-1653) are respelled; all eighteen pass under walk, eleven pass compiled against the one library and are in step 7's list, three wait for rung N's rule at R-1277, and four stop at other causes, two of them new rows. Two more new rows come from the check of the rung: one more test that reads members of an `Any`, and the void value at a parameter of type `Any`.
- **X.** Rung X deleted 19 source files that nothing used (1,814 lines) and the caches folders `presyntax_cache` and `syntax_cache`. Undone whole by `54323c51ee`, by the curator's order (P-210), and with it the deletion of the Derby jars that X.worker.3 and X.skeptic.4 ask for. A tree built before it needs `ant clean` once, or `MethodSizeJUTest` fails on an old class file (R-1680).
- **K.** Rung K: the class loader spells names without regular expressions and keeps its loaded names in a set (`cfc2a73adc`). 17,177 names compared, none differs; 200 first arrays take 11.7 s in place of 22.6 s.

## PLAN.md and review-queue.md lines that name a closed row

Every line that the search for the thirteen closed rows prints after `555bd180ad`, in `explorations/coordinator/`, for the coordinator's pass at the landing; none was changed:

- `PLAN.md:85`, R-1444, R-1566: the checker's line: R-1444 as a settled fix of climb batch 42d's rung I2, 'repaired in the rung that builds the curator's rule on numerals', and R-1566 as one of climb batch 42c's rung I for the batch after. Both are done by N.
- `PLAN.md:87`, R-1017, R-1307: the code generator's line: R-1017 as the row beside R-1547, and 'the rung of R-1307', pointing to "A compiled call that reaches another component's functional method", as the place of another fix. Both rows are closed; the fixes named beside them stay.
- `PLAN.md:89`, R-1293, R-1653: the test edits' line: R-1293's seventeen programs and R-1653's line as two of the three edits that matter most, R-1293's respelling (climb batch 38b), step 7's additions 'after R-1293's and R-1277's repairs' (42c) and R-1653's respelling (42d). Done by T; this gather's clause at its end says so.
- `PLAN.md:196`, R-506, R-1017, R-1307, R-1444, R-1566, R-1628, R-1661: "The numeral rule and the generic `=`", as one rung for the next planning, which closes these rows. Landed as N; R-1307 closed by D.
- `PLAN.md:199`, R-1628: a sub-line of the same entry, on the skill's words that name the tree's departure (R-1628). The departure is gone.
- `PLAN.md:203`, R-1307, R-1635, R-1662, R-1663, R-1664: "A compiled call that reaches another component's functional method", as one rung for the next planning, which closes these rows. Landed as D.
- `review-queue.md:680`, R-1017: item 537, under "Settled or stale": climb batch 35's planner holds R-1017 as a repair that needs no decision. Done.
- `review-queue.md:1090`, R-1661: item 712's answer: its home names R-1661 as 'the pairs that answer `false` today'. They answer by value now.
- `review-queue.md:1091`, R-1566: item 713's second case: 'That `300 + b` raises stays a defect (R-1566)'. It is 500, cured.

## Revival changes, for the skill writer

Each landed rung's section from its `record.md`, word for word, a placeholder of a row replaced by its number.

### Rung Q (`rung-checker-answers-asked-once`)

Revival change: none. The four patches change how often the checker computes an answer, not any answer, so no program is accepted, refused or run otherwise.

### Rung D (`rung-compiled-call-reaches-functional-method`)

**The change.** The team's compiled path dispatched a call over the declarations that the static call found applicable, and over nothing else: `rewriteApplicand` kept the pruned candidates (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1122-1153` at `a874948ac`), so a more specific declaration ran only where the chosen declaration's own component held it. The specification says that a call dispatches to a most specific declaration among those applicable at run time (`Specification/basic/overloading.tex:298-315`), and that an imported functional, "either a top-level function or a functional method", overloads with the component's own (`Specification/basic/components/source-code.tex:494-509`). Walk already ran calls so.

A compiled call now runs the most specific visible declaration of its name, whichever component declares it, whether it is a top-level function or a functional method, plain or generic. Visible is what the calling component imports: a trait's functional method that the caller does not import is not reached, on either path. With `choose(s: S)` in one api and `trait V extends S` with `choose(self)` in another, `choose(s)` at a `V` held as an `S` runs `V`'s method (`ProjectFortress/compiler_tests/CrossComponentDispatchMethod.test`); with the caller's own `gb(x: Any)` and an api's `gb[\X extends Object\](x: X)`, `gb(s)` at a string held as an `Any` runs the generic one (`CrossComponentDispatchGenericBelow.test`). Two functional methods of one name with `self` at different places are ordered by their whole parameter lists, `self` at its place (`FunctionalMethodOverloadSelfPlaces.test`): the team's comparison appended each one's declaring trait to its list and found the two unordered (`scala_src/overloading/OverloadingOracle.scala:55-61` at `a874948ac`). Two generic declarations whose bounds differ, as `name[\T extends Shape\](x: T)` beside `name[\U extends Round\](x: U)`, run compiled where their static parameters have two names, each value at the most specific declaration whose bound it meets, a `where` clause's bound too (`OverloadTwoGenericBare.test`, `OverloadGenericArmBoundUnmet.test`); where they share a name, the code generator still stops (`XXXGenericBoundsSharedNameCompiled.test`; R-1212). A set of generic declarations of which none is less specific than every other still dies when the call is first run: 'Unable to read serialized data' (`XXXGenericBoundsMeet.test`; R-537).

The reason, measured on the code before the change: compiled, `choose(s)` printed 'top-level at S' where walk prints 'method at V', with no error; `a = r` and `a =/= r` were both `true` for `a: ZZ16 = 3` and `r: RR64 = 3.0`; and the call of `name` died with a `NoClassDefFoundError`.

**Provenance.** P-181, "The order of declarations never decides a call", its sentence on a compiled call; P-204, one place that decides a call's set; the design of the probe `explorations/perf-probes/dispatch-functional-methods/REPORT.md`; climb batch 43, rung D.

### Rung N (`rung-numeral-beside-value-generic-equals`)

#### The change: a numeral beside a value

- **The team's source.** The Working Draft gives a numeral a type of its own and says that numerals are "not directly converted" and "polymorphic" (`Specification-1.0-frozen/basic/expressions/literals.tex:132-141`); it does not say how a numeral beside a value is read. The team's interpreter library declares its two numeral types as objects below number types, `IntLiteral extends ZZ32` and `FloatLiteral extends RR64` (`a874948ac:ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:194,461`), so a numeral keeps that type whatever stands beside it.
- **What the tree does.** Beside a value, another argument or operand of its call, a numeral has the value's type, where the declaration that the call runs takes both at one type: two parameters of one type, or `self` and a parameter of the declaring type or below it. The nearest value on the left whose type holds the numeral decides, then the next; then those on the right. The numeral converts once, from its exact value, into its parameter's type. So:
  - `f = 0.1` is `true` for `f: RR32 = 0.1`, and `e^2.5` for an `RR32` is an `RR32` (`tests/NumeralEqualsNumberWalk.fss`, `RR32SiblingRungV.fss`);
  - `f(n, 7)` for `n: ZZ64` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)` (`tests/NumeralMostSpecificWalk.fss`);
  - `300 + c` for an `NN8` `c` is a `ZZ32`: a type that cannot hold the numeral gives it nothing (`tests/SmallIntegerTypes.fss`);
  - a power's base keeps its default, since a power takes an integer exponent at `AnyIntegral`: `10^n` for `n: ZZ64 = 2` is the `ZZ32` 100, `x / 10^n` for an `RR64` `x` is right, and `2^m` for `m: ZZ64 = 40` raises `IntegerOverflow`. For a wide power bind the base: `b: ZZ64 = 2`, then `b^m`. The 1 of `1 LSHIFT m` for a `ZZ64` `m` is a `ZZ64`, since that type takes a count at itself; for a `ZZ` or an `NN64` count it is a `ZZ32` (`tests/SmallIntegerTypes.fss`);
  - `n SEQV 7` is `false` for `n: ZZ64 = 7`: `SEQV` takes both at `Any`, so the 7 is a `ZZ32`;
  - `g(5)` for `g[\T\](x: T)` beside `g(x: NN32)` runs the second: with no value beside it a numeral goes to the most specific declaration that its coercion reaches, and a type parameter without a bound is no type of its own (`tests/NumeralMostSpecificWalk.fss`).
- **The defects that a reader meets.** Under walk a value typed `Any`, `Number` or a type parameter counts by its run-time type, so `a = 0` is `true` for `a: Any` holding a zero `NN32` (R-1016). Compiled, the 0 beside a value typed `AnyIntegral` or by a `T extends Integral[\T\]` is a `ZZ`, so `b = 0` in a generic body is `false` for a zero of every other type, also a `ZZ32` (R-1541): write a value of `T`, as `b = b - b`. Compiled, `w LSHIFT 3` for `w: NN64` is refused, 'Ambiguous coercion' (R-1277): bind the count, `three: ZZ64 = 3`.
- **The reason.** Before, `f = 0.1` was `false` on both paths, since the 0.1 was read as an `RR64`; `r = 3000000001` was `true` for `r: RR64 = 3000000000`, since the numeral was rounded to an `RR32`; and `300 + c` raised `IntegerOverflow` compiled.

#### The change: the general `=`

- **The team's source.** The interpreter's library declares `opr =(a: Any, b: Any): Boolean = a SEQV b` and `=/=` and the two-value `assert` and `deny` over `Any` (`a45ec22ded:Library/FortressLibrary.fss:96,98,311,329`). The team's compiler prelude declares no `=` over `Any`, and none between two number types.
- **What the tree does.** The library declares `opr =[\T\](a: T, b: T): Boolean = a SEQV b`, `=/=` as its negation, and `assert` and `deny` of two values generic in the same way (`Library/FortressLibrary.fss:96,98,311-336`). No `=` stands between two number types. Two numbers of different types compare at the narrowest type into which both convert: `i = u` for a `ZZ32` and an `NN32` at `ZZ64`; so do tuples of one size, element by element (`tests/NumberMixedEqualityWalk.fss`). A program's number type declares one `=`, for two values of its own, and needs no pair for the types that it converts from (`tests/NumberEqualityOwnTypeWalk.fss`). Where no type takes both, as a `ZZ64` and an `RR64`, `=` is `false` with no error: write `x = n.asRR64`. Two containers of different element types, as `<|n|> = <|i|>`, are `false`: their types are invariant. Compiled, a number typed `Any`, `Number` or a type parameter is not converted: `a = i` is `false` for `a: Any` holding the `ZZ64` 7 and `i: ZZ32 = 7`, and `true` under walk (R-1016).
- **The reason.** An `=` over `Any` applied to every pair without a conversion, so it answered `false` for a `ZZ32` 1 and an `NN32` 1, beside `<=` `true`; 82 declarations between two number types covered only the pairs where one type converts into the other.

#### Sentences of the skill that are false after this change

- `SKILL.md`, "Fortress as a language", "Numbers are siblings, not a tower": "`x = 0.1` must be `true` for `x: RR32 = 0.1`, but both paths answer `false` (R-1628)". Both answer `true`.
- `references/revival-changes.md`, "Numbers": the three "Silent defect" sentences on R-1628 (after `f(n, 7)`), R-1017 (after `k(5)`) and R-1661 (after "Each number type declares its own `=`"), with "Until the repair, convert there too". Rule 1 needs the condition that the declaration takes both at one type, with `10^n` as its example.
- `references/compiler.md`, "The checker's gaps": "For an `RR32` value `c`, the checker refuses `c = 0`" on the compiler's prelude. It compiles, and overflows the stack when it runs (R-528).

#### Provenance

P-173, a numeral's type from where it stands; the answer of 23 December 2026 to item 715 of the review queue, a value counts only where the declaration takes both at one type; P-165, each number type's own `=` and the generic one; P-209, both paths give one answer, with walk's exception. Items 713 and 714 stay open. Climb batch 43, run 1, rung N; the patches: `explorations/perf-probes/generic-equals/`.

### Rung T (`rung-tests-else-clause-compiled`)

Revival change: none. The rung respells tests of the revival's own and adds two expected failures; the specification, walk, the compiler and the library say and do what they did.

### Rung X (`rung-dead-files-deleted`)

Revival change: none. No deleted file had a caller, and no program, command or library declaration could reach one, so revived Fortress does nothing differently.

### Rung K (`rung-loader-ten-slow-lines`)

Revival change: none. The names, the classes and every program's results are those of before; only the time to make a class changes.
