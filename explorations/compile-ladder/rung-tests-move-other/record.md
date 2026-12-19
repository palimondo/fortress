# Climb batch 42b, rung M2 (rung-tests-move-other): record lines

The lines below are for the gather to fold. Every run named here ran on this rung's tree, whose code is the base's (`2350a5d511`): the rung changed test files and step 7's list only. Detail and every command's lines: `REPORT.md` beside this file.

## Findings

1. **29 of the 39 + 23 test files of `ProjectFortress/other_compiler_tests/` and `ProjectFortress/library_tests/` pass under the one library as written and moved into `ProjectFortress/one_library_tests/` (26 and 3, 111 files with their programs and helpers).** Conditions: the move's rule of climb batch 42 (`explorations/coordinator/CLIMB-BATCH-42.md`, "The move's rule, for M1 and M2"), applied by a script (`REPORT.md`, "Appendix: the list script"); the 31 ran under the one library in one JVM at their old place, after `one_library_tests/OneLibraryComponents.test`, before the move: `junit.sh before ProjectFortress one_library_tests/OneLibraryComponents.test other_compiler_tests/A.B.test ... library_tests/Test1.test` with `ONE_JVM=1 FORTRESS_LIBRARY=one` and a private caches folder printed `OK (199 tests)` (14 of them the library's compiles, 185 the 31 files' then listed; the skeptic's `50af132a61` moved `Go.test` and `IntConversionsRungW.test` back, which clause 5 keeps, so 29 files and 171 tests stay moved). Evidence: commit `81aaeea8cc` (git mv only, no line changed; none had a `STATIC_TESTS_DIR` key; a grep of the moved programs for the prelude's seven names prints nothing). Meaning: the othercompiler track keeps 105 JUnit tests of its 263 and the library track 71 of its 86; the onelibrary track gains 178 (171 moved, 2 of `XXXRR64FunctionsRungF`, 2 of the two moved compile tests of `compiler_tests/`, 3 new), so the four compiled tracks' sum rises by 3 (2,745 to 2,748 on this rung's tree alone).
2. **`compiler_tests/ExportVarRungX` (R-343) cannot move whole: the api it imports, `ExportVarRungXApi`, is also imported by `compiler_tests/XXXExportVarRungXFrozen`, an expected failure that stays (the move's rule, clauses 6 and 8), and `ExportVarRungXLib` and `ExportVarRungXLibApi`, which the section listed with it, are not imported by it at all but by `compiler_tests/XXXExportVarRungXLinked`.** Conditions: `Shell.sourcePath` puts the compiled file's own folder first on the source path (`ProjectFortress/src/com/sun/fortress/Shell.java:1186-1199`), so a helper found by a test of another folder is lost when it moves. Evidence: with the four helper files moved out for one run, `ONE_JVM=1 junit.sh trial ProjectFortress/compiler_tests XXXExportVarRungXFrozen.test XXXExportVarRungXLinked.test` under the prelude: 'Could not find an implementation for API ExportVarRungXApi on path ...', 'Saw failure, but did not satisfy compile_err_contains', `Tests run: 2, Failures: 1` (the Linked test's key, 'Could not find an implementation for API ExportVarRungXLibApi', is met by the missing api too). Meaning: the gap is held under the one library in place, by fork X9's form, `one_library_tests/XXXExportVarRungX.test` (`tests=../compiler_tests/ExportVarRungX`, `link`, `link_err_contains=Variable 'shared' not found.`); ExportVarRungX, its four helpers and the two `XXX` tests move together when a later move rung reads the two `XXX` tests against their rows (R-320, and F-120's Frozen test).
3. **A test file of `one_library_tests/` compiles or links a program of another folder named by a relative path, as `OneLibraryComponents.test` names the library's files, but cannot run it.** Conditions: `CommandTest` compiles or links `join(dir, name + ".fss")` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:765-768`), while `TestTest` passes the name itself to `fortress run` (`FileTests.java:552-555`), which loads it as a class. Evidence: `XXXOneLibraryFixedWidthOverflowRungB.test` and `XXXOneLibraryEmptyLoop.test` (`tests=../tests/...`, `compile`) each 'Saw expected failure', `OK (15 tests)`; the attempted pair for `tests/GenericMethodOverloadSetWalk.fss` linked ('link ProjectFortress/one_library_tests/../tests/GenericMethodOverloadSetWalk OK') and its run printed 'Could not load ...tests.GenericMethodOverloadSetWalk', 'java.lang.ClassNotFoundException: ///tests/GenericMethodOverloadSetWalk', `Tests run: 16, Failures: 1`. Meaning: a run-time gap of a program that stays in place has no one-library expected failure (R-1482); the harness would need its run to take the component's name apart from its path.
4. **The four real gaps of the tracks fail under the one library as probe X quotes them, on this rung's tree.** R-343: 'Variable 'shared' not found.' at `compiler_tests/ExportVarRungX.fss:9`, `:10`, `:11`; R-1000: 'Could not check call to function round', six times (`one_library_tests/XXXRR64FunctionsRungF.fss:87-92`), and 'Could not load XXXRR64FunctionsRungF' at the run; R-661: 'Could not check call to function seq' (`one_library_tests/XXXStridedRangeRungT.fss:8`); R-701: the code generator's 'Don't know how to compile this kind of FnDecl' ('OK Saw expected exception'). Each through `junit.sh` with `ONE_JVM=1 FORTRESS_LIBRARY=one`, `OneLibraryComponents.test` first: `OK (15 tests)`, `OK (16 tests)`, `OK (15 tests)`, `OK (15 tests)`. R-343's test turned red on a deliberate fix (`shared` renamed in the program and its api for one run: 'Saw wrong failure. link', `Tests run: 15, Failures: 1`; by hand the link exits 0 and the run prints PASS).
5. **107 of step 7's 110 `prelude` programs pass under the one library on this run's base, `tests/GenericBesidePlainTwoBounds.fss` (changed by run 1's rung U) among them; the list now holds 433 programs under the one library and 3 under the prelude.** Evidence: `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-tests-move-other/list107.tsv - tmp/rung-tests-move-other/s7 tmp/rung-tests-move-other/s7-out`: 'LISTED 107 PASS 107 FAIL 0 LEAVES 0 GONE 0', `EXIT=0`; commit `406df08da8`. The three that keep `prelude`: `tests/FixedWidthOverflowRungB.fss` (R-1277), `tests/emptyLoop.fss` (R-747), `tests/GenericMethodOverloadSetWalk.fss` (R-1482); the first two have in-place one-library expected failures (`ff0ba997b8`, `2e1a1e0b49`), the third none (finding 3); `fortress run GenericMethodOverloadSetWalk` after that link, under the one library, raises 'java.lang.ClassCastException: class fortress.FortressLibrary$ZZ32 cannot be cast to class fortress.FortressLibrary$NaturalNumeral?1,10,1?', as probe X quotes.
6. **Moving `RR64FunctionsRungF` leaves no green compiled test of `exp`, `log`, the trigonometric functions or `round`'s ties at `RR64` until R-1000 is fixed.** Conditions: its link stops at `round` under the one library, so its other asserts are not reached; no other test of `compiler_tests/` or `one_library_tests/` calls `exp(` or `log(` (a grep). Meaning: R-73's closing test and F-122's compiled gate of the ties wait for R-1000's repair; R-1000's repair turns `XXXRR64FunctionsRungF` red, its promotion then restores them (its asserts at `:75-82`, R-330's, compare an `RR64` `floor` with the `ZZ64` brackets and were not run under the one library: no run shows whether they hold there).

## FACTS

**A test file of `one_library_tests/` can compile or link a program of another folder named by a relative path, not run it.** `CommandTest` compiles `join(dir, name + ".fss")` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:765-768`) and `TestTest` runs `fortress run name` (`:552-555`), so `tests=../tests/X` compiles and links `tests/X.fss` under the one library, while its run prints 'Could not load ...tests.X'. Tests: `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test`, `XXXOneLibraryEmptyLoop.test` and `XXXExportVarRungX.test` (each green, an expected failure in place); the failing run attempt for `tests/GenericMethodOverloadSetWalk.fss` (`REPORT.md`, "Step 7's three"). The choice it guards: a run-time gap of a program that stays in its folder gets a ledger note, not an in-place `XXX` pair. Detail: `compile-ladder/rung-tests-move-other/REPORT.md`, "Step 7's three".

## Ledger: rows' whole new lines (for `ledger.py rewrite`)

Each line below passed `ledger.py check --rows` (`ledger.py check: ..., 0 fail the template`).

R-343:

```
| 343 | **under walk, a top-level variable exported through an api is undefined when the implicitly imported library declares its name too** (`shared`), and neither path reports the static error of two declarations of one name in one namespace | NEGATIVE-VERIFIED | implementation gap (walk) | `Specification-1.0-frozen/basic/declarations.tex:426-431`, "Reach and Scope of Declarations"; `Specification/basic/components/source-code.tex`, "Export Statements" | `ProjectFortress/one_library_tests/XXXExportVarRungX.test` | ours (rung X's skeptic) | Walk: `undefined variable [shared]`, against the library's function `shared` (`Library/FortressLibrary.fsi:45`). `BuildApiEnvironment.forVarDecl` (`interpreter/evaluator/BuildApiEnvironment.java:118-140`) binds it only where `getValueRaw` finds a value (`:135`). Compiled under the one library too: the reproducer links `compiler_tests/ExportVarRungX` in place, 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`); the prelude has no `shared`, and the program passes there. The static error belongs in the checker. Workaround: a free name. full text: history, R-343 |
```

R-514:

```
| 514 | the compiled path has no strided range: `seq(0:10:3)` is refused by the checker, "(ZZ32, ZZ32)->Range is not applicable to an argument of type (Range, NaturalNumeral[\1,10,3\])", while walk runs it (4 elements) | NEGATIVE-VERIFIED | library gap vs spec (prelude) | `Specification/basic/expressions/ranges.tex`, "Ranges" | none | climb batch N rung T | siblings: R-661, R-71, R-74, R-314. The compiler library declares `opr :(lo:ZZ32, hi:ZZ32)` and `opr #(lo:ZZ32, sz:ZZ32)` only (`Library/CompilerLibrary.fsi:171-172`, at c124c6b65), so `0:10:3` parses as `(0:10):3`; a `nat` stride the same. The one library declares the strided `:` at `Range[\ZZ32\]`, which is no generator, so the checker refuses `seq(a:b:c)` against it too (R-661). No gated test pins this text since `XXXStridedRangeRungT` moved to `one_library_tests/` (R-661's); `fortress compile` of it there under the prelude prints it, rc 255. Workaround: a `#` or `:` range and a stride computed in the body. full text: history, R-514 |
```

R-1000:

```
| 1000 | the one library's `RR64` declares `round(self): ZZ64` once, in its component and not in its api, so the compiled checker refuses `round` of an `RR64` and of a radix-point numeral; its helper answers `long`, and P-68 asks `ZZ` for a float's `round`, which is R-330's | NEGATIVE-BOUNDED | library bug (library) | `basic-lib/numbers.tex`, "Rational Numbers" | `ProjectFortress/one_library_tests/XXXOneLibraryRoundNumeral.test` | number-object merge probe | siblings: R-330, R-439, R-579. `Library/FortressLibrary.fss:548`, at 046c410c43, binds `simpleDoubleArith.doubleRound`; the api's `RR64` (`Library/FortressLibrary.fsi:292-387`) declares no `round`, where `RR32`'s api does (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:114`). So for `round(3.5)` only `QQ`'s and `RR32`'s apply: "Ambiguous coercion in call to function round: ... QQ->ZZ; RR32->ZZ64." (the reproducer; walk runs it). Also `one_library_tests/XXXRR64FunctionsRungF`, its link stopped at six `round` calls (`:87-92`). Under walk `round(2.5).ilkName` prints `ZZ64`; `tests/RoundHalfEvenRungR.fss` asserts walk's values. full text: history, R-1000 |
```

R-661:

```
| 661 | against the one library a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator and has no size, so the compiled checker refuses `seq(a:b:c)`, a `for` or a reduction over it, and `\|a:b:c\|`, where walk runs each | NEGATIVE-VERIFIED | library gap vs spec (library) | `basic/expressions/ranges.tex`, "Ranges" | `ProjectFortress/one_library_tests/XXXStridedRangeRungT.test` | climb batch 12 rung S | siblings: R-514. `opr :[\I\](r: Range[\I\], stride:I): Range[\I\]` (`Library/FortressLibrary.fsi:2421` at c124c6b65), under the team's comment that a `FullRange` form "doesn't obey the subtyping rule"; `Range` extends no `Generator` (`:2189`), while walk builds a strided full range, which `RangeInternals` gives `seq`. The reproducer compiles `seq(0:10:3)`, 'Could not check call to function seq'. Step 7 at de505ec51f: 'Could not check call to function seq', 'No such method Range[\ZZ32\].loop.' (`tests/StridedGrainWalk.fss:10`), 'Could not check call to operator \|_\|' (`tests/StridedSpanWalk.fss:10`). Workaround, for stride -1: `seq((0 # n).reverse)`. |
```

R-701:

```
| 701 | the code generator refuses a function or method declaration with a contract (`requires`, `ensures`, `invariant`): `forFnDecl` stops with "Don't know how to compile this kind of FnDecl"; walk runs the contract, and a broken `requires` raises `CallerViolation` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/functions.tex`, "Function Contracts" | `ProjectFortress/compiler_tests/XXXFunctionContractCodeGeneration.test` | territory map (spec-to-implementation) | siblings: R-304, R-352, R-650, R-781, R-867. Guard: `header.getContract().isNone()` in `forFnDecl` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:3023` at c124c6b65); the object and trait guards hold the same condition (`:4384`, `:5303`), which no program reaches, as the disambiguator drops a trait's or object's contract (R-781). A `where` clause in a declaration's own header compiles, its constraints enforced by the checker only (`WhereBound*Compiled`); a `where`-clause variable's call dies (R-867). Also `one_library_tests/XXXVarargsContractUse`, a contract over a varargs parameter. |
```

R-604:

```
| 604 | the compiled checker's varargs: under the compiled library, which declares no `ImmutableArray`, every use of a varargs parameter, in a body, a contract or a function expression, is refused | NEGATIVE-VERIFIED | implementation gap (checker) | `Specification/basic/functions.tex`, "Function Declarations", "Function Applications" | `ProjectFortress/compiler_tests/XXXVarargsBodyIterates.test` | ours (climb batch 9, rung S) | siblings: R-314. 'The varargs parameter rest is used, whose type ImmutableArray[\ZZ32,ZZ32\] the libraries do not declare.', the `VarRef` rule (`scala_src/typechecker/impls/Misc.scala:629-640` at c124c6b65); it is bound at `ImmutableArray[\T, ZZ32\]` of the library in use (`staticenv/STypeEnv.scala:191-193`). A call with no varargs argument passes (`VarargsNoTrailingArgument`), as do the one library's `assert` calls with five and six (`Library/String.fss:446-447`, `:486`). Also `XXXVarargsParamNotItsElement` and `XXXVarargsFunctionExpressionUse`; all three go red at the switch-over, whose library declares `ImmutableArray`. Its contract case's test is R-701's now. full text: history, R-604 |
```

R-73:

```
| 73 | G3 — no `exp` / `log` | FIXED | library gap vs spec (prelude) | `library/default-libraries.tex`, "FortressLibrary" (subsection Numeric hierarchy, typeset from `Library/FortressLibrary.fsi`) | `ProjectFortress/one_library_tests/XXXRR64FunctionsRungF.test` | ours | fixed b70ed4590 (climb batch 1, rung F); its test now runs under the one library, an expected failure at `round` (R-1000), so its `exp` and `log` asserts wait for that fix; full text: history, R-73 |
```

R-330:

```
| 330 | the float types' `floor` and `ceiling` return a float where the specification returns an integer, and the brackets `⌊x⌋` and `⌈x⌉` are a `ZZ64` under walk and an `RR64` compiled | NEGATIVE-VERIFIED | library gap vs spec (library) | `Specification/basic-lib/numbers.tex`, "Rational Numbers" | `ProjectFortress/one_library_tests/XXXRR64FunctionsRungF.fss:75-82` | climb batch 1 rung F | Interpreter: `floor` and `ceiling` at `RR64`, the brackets and `truncate` at `ZZ64`, in the api (`Library/FortressLibrary.fsi:375-379`) and the component's `value object RR64` (`Library/FortressLibrary.fss:538-547`), at 046c410c43; `round` `ZZ64` there (`:548`, R-1000). Compiler world: `floor`, `ceiling` and the brackets at `RR64` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:457-458`, `:468-469`). P-68's rung makes the brackets, `round` and `truncate` `ZZ`. On both paths `round` and `truncate` are `0` at NaN and saturate at ±∞ and past `2^63`. Decision: P-68. full text: history, R-330 |
```

R-747:

```
| 747 | the compiled checker types `fail`'s result-only `T` at its bound `Any` in a branch of an `if` with a generator clause, in a block as inside a reduction's body: `if r <- a then fail("…") end` for `a = Nothing[\ZZ32\]` is refused, 'Could not check call to function __cond' | NEGATIVE-BOUNDED | implementation gap (checker) | silent | `explorations/perf-probes/integer-power/REPORT.md` | integer-power probe | siblings: 560, 642, 438. Against the one library: `tests/maybeTest.fss:21`, 'not applicable to an argument of type (Nothing[\ZZ32\], ZZ32->Any)'; `:22`, `:24`, an `else fail("…")`, 'Non-last expression in a block has type Any'; `:36`, a `for` over a `Nothing` whose body ends in `fail("" \|\| x)`, 'ZZ32->()->() is not applicable to any type of the form _->_' (9ba7585988); so too `tests/emptyLoop.fss`'s six `for` loops, held in place by `one_library_tests/XXXOneLibraryEmptyLoop.test`. Which context drops the expected type is not traced. Against the prelude `if d <- e` is refused first (R-463). Workaround: `fail[\T\]`. Also `tests/naturalsTest.fss:36`, its copy. full text: history, row 747 |
```

Why each: R-343, its reproducer, `none`, becomes the in-place expected failure, and its notes say how it is held; R-514, its reproducer, `compiler_tests/XXXStridedRangeRungT.fss`, moved and no longer pins its prelude text, so `none`, its notes the command that still shows the text; R-1000, R-661 and R-701 name their moved tests (R-661 takes it as its reproducer, its reproducer being `none`; the three rows' notes were too long for a note, so each line is cut where a measurement's history stood); R-701's `WhereBound*Compiled` is written without its folder, since rung M1 moves four of its seven tests into `one_library_tests/` (`WhereBoundBesideUnboundedCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, at `b3e94dbd05`), the skeptic's correction; R-604, `XXXVarargsContractUse` no longer pins its text; R-73 and R-330, the moved path of `RR64FunctionsRungF` (R-73 is `FIXED`: its closing test is now an expected failure, said in its notes); R-747, `tests/emptyLoop.fss` and its in-place expected failure (a note did not fit; the line drops `strToInt`'s citation).

Rows 320 and 344 are unchanged: `compiler_tests/ExportVarRungX`, `ExportVarRungXApi.fsi` and the `XXX` tests they name did not move (finding 2).

## Ledger: notes (for `ledger.py note`)

- R-1277, add: `Under the one library: `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test`, which compiles the step 7 program in place.` (the row with it: 1,152 characters, notes 688; linted).
- R-1482, add: `No one-library expected failure holds it: a test of `one_library_tests/` runs no program named in place, 'Could not load ...tests.GenericMethodOverloadSetWalk'.` (the row with it: 1,168 characters, notes 676; linted).

New rows: none.

## The ledger's and FACTS' lines that name a moved gap file (for the landing's routing)

At the base `2350a5d511`, a grep of `explorations/fortress-gap-ledger.md` and `explorations/coordinator/FACTS.md` for `ExportVarRungX`, `RR64FunctionsRungF`, `XXXStridedRangeRungT` and `XXXVarargsContractUse`:

| file:line | entry | the words that name the file | new path or name |
|---|---|---|---|
| `explorations/fortress-gap-ledger.md:361` | R-320 | reproducer `ProjectFortress/compiler_tests/XXXExportVarRungXLinked.test`; notes "test `ExportVarRungX`" | unchanged: not moved |
| `explorations/fortress-gap-ledger.md:363` | R-343 | notes "`compiler_tests/ExportVarRungX`" | unchanged path; reproducer now `ProjectFortress/one_library_tests/XXXExportVarRungX.test` (its line above) |
| `explorations/fortress-gap-ledger.md:898` | R-330 | reproducer `ProjectFortress/library_tests/RR64FunctionsRungF.fss:75-82` | `ProjectFortress/one_library_tests/XXXRR64FunctionsRungF.fss:75-82` |
| `explorations/fortress-gap-ledger.md:1049` | R-514 | reproducer `ProjectFortress/compiler_tests/XXXStridedRangeRungT.fss` | `none` (its line above); the test is `ProjectFortress/one_library_tests/XXXStridedRangeRungT.fss` |
| `explorations/fortress-gap-ledger.md:1314` | R-73 | reproducer `ProjectFortress/library_tests/RR64FunctionsRungF.test` | `ProjectFortress/one_library_tests/XXXRR64FunctionsRungF.test` |
| `explorations/fortress-gap-ledger.md:1328` | R-344 | notes "`ProjectFortress/compiler_tests/ExportVarRungXApi.fsi`" | unchanged: not moved |
| `explorations/fortress-gap-ledger.md:1340` | R-604 | notes "`XXXVarargsContractUse`" | `ProjectFortress/one_library_tests/XXXVarargsContractUse` (its line above drops it from R-604's list) |
| `explorations/coordinator/FACTS.md:16` | F-22 | "`compiler_tests/XXXExportVarRungXLinked.test`" | unchanged: not moved |
| `explorations/coordinator/FACTS.md:257` | F-496 | "`ExportVarRungX`, refused at name binding by R-343's collision" | unchanged: not moved |
| `explorations/coordinator/FACTS.md:296` | F-120 | "`compiler_tests/ExportVarRungX.test`", "`XXXExportVarRungXFrozen.test`" | unchanged: not moved |
| `explorations/coordinator/FACTS.md:297` | F-122 | "on the compiled path, for `RR64`, by `library_tests/RR64FunctionsRungF.fss`" | `one_library_tests/XXXRR64FunctionsRungF.fss`, an expected failure at `round` (R-1000): the sentence that it gates the ties on the compiled path is false until R-1000 is fixed |

The 29 moved test files: no line of FACTS, POSITIONS, the ledger, PLAN, the review queue, the boot note, the held list, the rung table or the skills names them (the move's rule, clause 5, with the skeptic's correction of the script's pattern; `REPORT.md`, "The lists").

## For the landing

- F-522: "The compiler, othercompiler and library tracks (2,114, 263 and 86 tests)" and "Of step 7's 110 prelude-only programs, 107 pass under the one library as written": after this rung the othercompiler and library tracks hold 105 and 71 JUnit tests (the compiler track 2 fewer, beside M1's moves), and step 7's list holds 433 programs under the one library and 3 under the prelude, the 3 F-522 names.
- F-496: "the `XXX` tests, `other_compiler_tests/` and `library_tests/` were not run": 26 and 3 of those folders' test files now run under the one library in `one_library_tests/`.
- F-122: the sentence above (its table's last row).
- The skill's `references/tests-writing.md`, "Where a test goes, and how it passes", the bullet on `one_library_tests/`: it now also holds the team's compiled tests moved onto the one library, and in-place expected failures of programs of other folders, named by a relative path (`tests=../tests/X`), which compile and link there but cannot run (FACTS above).

## Handover

M2 moved 29 test files of `other_compiler_tests/` and `library_tests/` (111 files) and 3 of the four real gaps onto the one library, held R-343 by an in-place expected failure since its api is shared with an `XXX` test that stays, turned 107 lines of step 7's list to `one` (433 one, 3 prelude), and gave R-1277 and R-747 in-place one-library expected failures; R-1482 has none, since the harness runs no program named by a path.

## Revival change

Revival change: none. The rung moves tests between folders, rewrites four tests' keys to the failure the one library gives, adds three expected failures and turns a list's library column; no behaviour of walk, the compiled path or either library changes, so the revival's Fortress does not differ from any team source by it.
