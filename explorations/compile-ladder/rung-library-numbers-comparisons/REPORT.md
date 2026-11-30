# Rung N of climb batch 37b: the library's numbers and comparisons, and Appendix I's citations of the library

- problem: ledger rows 881, 579, 456, 457, 140, 332, 431 and 905, the triage's small rows of this rung (explorations/compile-ladder/plan-37/triage/slice-4.md:83, and slice-6.md for 332); explorations/coordinator/CLIMB-BATCH-37.md:489
- spec: Specification/basic/operators/opr-overview.tex:136-141 (DIVREM, DIVMOD); Specification/basic-lib/basic-integers.tex:519-522 (their table); Specification/advanced-lib/comparison.tex:166-178 (LEXICO's table); Specification/basic-lib/convenience.tex:48 (isNothing); rows 456, 140 and 431: none, `grep -rn 'strToFloat\|perturb' Specification --include=*.tex` prints nothing and comparison.tex says nothing of CMP between two total comparisons
- precedent: Integral's DIVIDES, Library/FortressLibrary.fss:785; EqualTo's CMP and the prelude's, ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1511; TotalComparison's LEXICO at a thunk, Library/FortressLibrary.fss:181; the prelude's isNothing, Library/CompilerLibrary.fss:529; genZZ64's perturb, Library/QuickCheck.fss:293
- deviation: DIVREM and DIVMOD throw the library's DivisionByZero (the DIV they call), where basic-integers.tex:281-282 declares throws IntegerDivisionByZero, and they sit on Integral[\I\] at every integer type, where the chapter declares them on ZZ; Library/FortressLibrary.fss:786-787
- historical: Library/FortressLibrary.fsi, Library/FortressLibrary.fss, Library/QuickCheck.fss, ProjectFortress/tests/ExclusionRemainderRungH.fss is the revival's; Specification/appendices/changes.tex is the revival's

## Two launches

Two launches of this role worked the rung. The first made the eight commits of the rows (698942eece..504acc27e4, each row its own commit, test first), ran walk's suite, the one library's suite and the count stage on 504acc27e4, and the compiled suite on its candidates, and stopped while its second compiled list ran. The second (this report's) verified those commits against their logs, ran nothing again whose log was whole, let the second compiled list finish, ran the distance stage, recorded the one defect that list measured (NEW-N-1, commit f14122e9f2), added the two programs that pass compiled to the gate's list, and wrote this report.

## What changed and why, row by row

1. Row 881 (698942eece). `opr DIVREM(self,b:I):(I,I) = (self DIV b, self REM b)` and `opr DIVMOD(self,b:I):(I,I) = ((self - (self MOD b)) DIV b, self MOD b)` on `Integral[\I\]`, Library/FortressLibrary.fss:786-787, with their api lines at Library/FortressLibrary.fsi:493-494 (fork N1). The bodies are the operators chapter's definitions: `(m - m MOD n) DIV n` is the floor quotient, since `m - m MOD n` is a multiple of n. Test: tests/XXXDivRemDivModWalk.fss promoted to tests/DivRemDivModWalk.fss (git mv), with basic-integers.tex:519-522's four rows of each.
2. Row 579 (57e8c84d25). The api's Integral states `opr |\self/|: I`, `opr |/self\|: I` and `round(self): I` (Library/FortressLibrary.fsi:509-511), which its component declares (Library/FortressLibrary.fss, trait Integral). Test: one_library_tests/OneLibraryIntegralBrackets (a ZZ32 variable's two brackets and round). The numeral's brackets are not fixed by it: see "A row that is not small".
3. Row 456 (3e32d7dd7c). LessThan's `opr CMP(self, other:TotalComparison)` answers LessThan (Library/FortressLibrary.fss:189), GreaterThan's GreaterThan (:201), as their own `<` (:191, :202), EqualTo's CMP and the prelude (CompilerBuiltin.fss:1511, :1531) give. Test: tests/ExclusionRemainderRungH.fss:24, :25, :29, :30 and :55 rewritten to the answers that agree with `<`.
4. Row 457 (2c0cfc63cb). `opr LEXICO(self, other:Unordered): Comparison = self` in TotalComparison (Library/FortressLibrary.fss:179) and `= other` in EqualTo (:215), with api lines at Library/FortressLibrary.fsi:137 and :170. Test: tests/XXXLexicoUnorderedRungH.fss promoted to tests/LexicoUnorderedWalk.fss, with EqualTo LEXICO Unordered added.
5. Row 140 (d3b2e9f5a1). strToFloat (Library/FortressLibrary.fss:4869-4877) strips and remembers a leading `-`, sums the digits under `SUM[\ZZ\]` with `ten: ZZ = 10` and `big` of each digit, and negates the quotient before `.asRR64`. Test: tests/StrToFloatWalk.fss ("-1.5", a 17-digit whole mantissa, a 17-digit mantissa with a fraction, "3.25"). tests/FlatTowerRungF.fss:128 stays and passes.
6. Row 332 (b3a35d4f64). `getter isNothing(): Boolean = NOT self.holds` in value trait Maybe (Library/FortressLibrary.fss:1829), and `getter isNothing(): Boolean` in its api (Library/FortressLibrary.fsi:1081). Test: tests/MaybeIsNothingWalk.fss.
7. Row 431 (0e1b6430ce). genZZ's perturb recurses on `obj RSHIFT 32` (Library/QuickCheck.fss:322), ZZ's `RSHIFT(self, b: ZZ32): ZZ` (Library/FortressLibrary.fsi:773), as genZZ64's perturb at :293 peels its high half. Test: tests/GenZZPerturbWalk.fss (no QuickCheckTest in its name).
8. Row 905 (504acc27e4). Each citation of Appendix I that named lines of a library file now names the declaration it means: the 24 lines that `grep -n 'nolinkurl{Library\|nolinkurl{ProjectFortress/LibraryBuiltin' Specification/appendices/changes.tex` printed on the base, listed under "Citations rewritten". The specification built once (`cd Specification/fortress && ./ant genSource && ./ant tex`: "BUILD SUCCESSFUL", "Total time: 47 seconds").

## The failing runs and the passing runs

Every failing run went through the harness on the base build's code (FORTRESS_HOME=/home/user/fortress-base37b, its head e4a970eafc, the base 39d7718690 with the coordinator's record) before the edit it tests, or, for row 881, in this worktree before the library was edited; each command was preceded by its "Expected failure:" echo in the first launch's transcript.

- Row 881: `explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-library-numbers-comparisons/h1 ProjectFortress/tests/DivRemDivModWalk.fss` at 2026-11-30T04:33:40Z, tree 39d7718690:
  `tmp/.../DivRemDivModWalk.fss:39:35-39:` / `Operator DIVMOD is not defined.` / `Operator DIVREM is not defined.`
  Pass, 04:34:07Z: `OK (1 test)`.
- Row 579: `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r579 ProjectFortress/one_library_tests OneLibraryIntegralBrackets.test ...` on the base's api:
  `Ambiguous coercion in call to operator |\_/|: of the declarations applicable to an argument of type ZZ32 only by coercion, none is more specific than every other: RR64->ZZ64; QQ->ZZ.` / `Right-hand side has type ZZ, but declared type is ZZ32.` / `File OneLibraryIntegralBrackets.fss has 5 errors.`
  Pass, junit.sh r579b at 04:37:25Z: `. compile ProjectFortress/one_library_tests/OneLibraryIntegralBrackets  OK (time = 2776ms)`; in the same run `XXXOneLibraryRoundNumeral ... Saw expected failure` and `XXXOneLibraryIntegralNumeral ... Saw expected failure`.
  The first XXX test added, XXXOneLibraryIntegralNumeral, shown red on a deliberate change of its expected string (junit.sh r579x, 04:37:53Z): `Saw failure, but did not satisfy compile_err_contains; expected` / `Tests run: 1,  Failures: 1,  Errors: 0`.
- Row 456: `FORTRESS_HOME=/home/user/fortress-base37b .../harness-one.sh $PWD/tmp/.../old-harness $PWD/ProjectFortress/tests/ExclusionRemainderRungH.fss` at 04:35:33Z:
  `FAIL: a GreaterThan: GreaterThan =/= a LessThan: LessThan; LessThan CMP EqualTo agrees with LessThan < EqualTo` / `FAILURES!!!`
  Pass, 04:38:10Z with LibraryMeetDeclarations: `OK (2 tests)`.
- Row 457: the same form on tests/LexicoUnorderedWalk.fss at 04:38:39Z:
  `FAIL: a Unordered: Unordered =/= a LessThan: LessThan; advanced-lib/comparison.tex, trait Fortress.Standard.Comparison, opr LEXICO: LEXICO returns its left argument unless it is EqualTo`
  Pass, 04:38:58Z with ExclusionRemainderRungH: `OK (2 tests)`.
- Row 140: the same form on tests/StrToFloatWalk.fss at 04:39:28Z:
  `FAIL: a RR64: -28.5 =/= a RR64: -1.5; strToFloat of -1.5` / `FAILURES!!!`
  (the first assert stops the test, so the run does not reach the long mantissa's `Overflow of ZZ32`, the row's second case). Pass, 04:39:52Z with FlatTowerRungF: `OK (2 tests)`.
- Row 332: the same form on tests/MaybeIsNothingWalk.fss at 04:40:19Z:
  `Cannot find definition for method isNothing given receiver Just[\ZZ32\]`
  Pass, 04:40:47Z: `OK (1 test)`.
- Row 431: the same form on tests/GenZZPerturbWalk.fss at 04:41:24Z:
  `FAIL: 2^40+7 and 2^50+7 perturb to different states` / `FAILURES!!!`
  Pass, 04:41:47Z, with walk's QuickCheck tests in one JVM (`git ls-files 'ProjectFortress/tests/*QuickCheck*'` and tests/AnyGenPerturbOtherType.fss): `. interpret .../ReflectiveQuickCheckTest` `OK (time = 55942ms)`, `.../QuickCheckTest` `OK (time = 27237ms)`, `OK (4 tests)`.
- NEW-N-1: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh nv1 ProjectFortress/one_library_tests OneLibraryTryIgnorePairLink.test XXXOneLibraryTryIgnorePair.test` at 05:22:55Z, tree 504acc27e4: `. link ... OK (time = 7065ms)` / `. run ... Exception in thread "main" java.lang.VerifyError: Inconsistent stackmap frames at branch target 60` / `OK (2 tests)` (the expected failure seen).

## Whole suites and the stages, on 504acc27e4

No code changed after 504acc27e4; f14122e9f2 adds tests and the gate's list only.

- `ant testSystem` (walk's suite), 04:48 to 04:58: `BUILD SUCCESSFUL`, `Total time: 10 minutes 28 seconds`.
- `ant testOneLibrary`, to 05:03: `BUILD SUCCESSFUL`, `Total time: 5 minutes 8 seconds`. XXXOneLibraryRoundNumeral stays an expected failure, as row 1000's.
- Count stage (explorations/coordinator/tools/checker-count/run.sh), on 504acc27e4: every api 0, `#total 0`, `#crash none`; `diff explorations/compile-ladder/climb-batch-37/gate/checker-count.txt` against it prints nothing. No tie at `ten: ZZ` (review-queue item 455): FortressLibrary stays 0.
- Distance stage (explorations/coordinator/tools/distance/run.sh), started 05:16:50 on 504acc27e4: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-37/gate/distance.txt <this table>` prints `DISTANCE SAME   0`. errors.tsv holds its header line only, as explorations/compile-ladder/gate/distance-sites.tsv does: no site moved.
- The comparand is climb batch 37's gate (the newest landed gate by commit; climb-batch-N sorts after it by name only).
- The interpreter's suite on the compiled path (explorations/coordinator/tools/suite-compiled/run.sh), after the edit, on two lists of the programs that the gate's list does not hold and that the edit could make pass, each under both libraries. Verdicts: tests/LexicoUnorderedWalk.fss and tests/MaybeIsNothingWalk.fss PASS under the one library (they join explorations/compile-ladder/gate/suite-compiled.tsv under "one", f14122e9f2); under the prelude both FAIL ('has 3 errors', no LEXICO at Unordered and no such test's names). tests/DivRemDivModWalk.fss: under the one library it compiles and fails the JVM's verification in its helper (NEW-N-1), under the prelude 6 errors (no DIVREM, P-37). tests/StrToFloatWalk.fss under the one library: `AbstractMethodError: Receiver class RangeInternals$CompactFullParScalarRange does not define or inherit an implementation of the resolved method ... left()`, row 1149's, whose notes already say compiled strToFloat dies at String's beyond. tests/GenZZPerturbWalk.fss: 15 errors under the one library, 203 under the prelude (QuickCheck does not compile). The eight others of the first list (ExclusionRemainderRungH, AnyGenPerturbOtherType, UnwrittenBigOperatorsWalk, ReflectiveNumberTypes, ReflectiveQuickCheckTest, TupleOrderBounds, QuickCheckTest, FlatTowerRungF) fail under both, each at compile, as before the edit could reach them. No listed program was run by these lists, so none can leave.

## Where the fix belongs, and the precedents

Every fix is a declaration or a line of the one library (explorations/coordinator/map/modules-and-phases.md: the library is read by both paths through the same parse; walk reads Library/*.fss at the run). The ways the library offers, per row:

- 881: a functional operator on Integral (taken, beside DIVIDES, the other derived operator of the trait); one per integer type (five copies of one body); a top-level `opr DIVREM[\I extends Integral[\I\]\](a: I, b: I)` (a top-level operator is component-scoped, row 30, and generic code over Integral would not see it); the prelude (P-37: no).
- 579: the api states the three (taken; the component already declares them); declaring them on each integer type (they would duplicate Integral's).
- 456: change the bodies (taken); delete LessThan's and GreaterThan's catch-all CMP and inherit (TotalComparison declares no CMP default that agrees, and the converse would remain at other arguments).
- 457: declarations at Unordered in TotalComparison and EqualTo (taken; the thunk forms at :180-182 and :216-217 are the precedent, a declaration per argument type); one in Comparison that tests self (Comparison's `LEXICO` at :138 is the specification's general case, and typecase on self in a value trait is what the library's own pattern avoids).
- 140: strip the sign and sum at ZZ (taken, fork N1); a parse through Java's Double (a new native, rung beyond small); the run-c `parseFloat` of explorations/run-c/src/FlatData.fss:13 (a wider function: exponents, the high minus).
- 332: a getter on Maybe (taken, the specification and the prelude's form); a method `isNothing()` (convenience.tex declares a field, which an api states as a getter).
- 431: `obj RSHIFT 32` (taken); `big(obj.asZZ64 RSHIFT 32)` (overflows outside ZZ64, the row's second case). Precedent count in Library/QuickCheck.fss: one other site peels 32 bits, genZZ64's `narrow(obj RSHIFT 32)` at :293, a right shift; no site shifts left.
- 905: name each declaration (taken, fork N1); new line numbers (they would move at the next edit, the row's cause).

## What the specification settles

- DIVREM and DIVMOD: the operators chapter's definitions and basic-integers.tex's table; the tests assert all eight entries and the chapter's -7 and 2.
- LEXICO: comparison.tex's table answers LessThan LEXICO Unordered = LessThan, GreaterThan LEXICO Unordered = GreaterThan, EqualTo LEXICO Unordered = Unordered.
- isNothing: convenience.tex:48 declares it on Maybe.
- CMP between two total comparisons: the specification is silent; the library's own `<` and the prelude settle it.
- strToFloat and perturb: silent; each function's own purpose settles it (a sign, every 32-bit part).

## Programs run old against new

All under walk, through the harness, the old from the base build: each row's test above, failing on the old code and passing on the new. No other program.

## Sentences of the specification this change makes false

- `grep -rn '~881\|~579\|~456\|~457\|~140\|~332\|~431\|~905' Specification --include=*.tex` prints nothing, before and after.
- None beside row 905's citations, which the change rewrites. basic-integers.tex:281-282 declares `throws IntegerDivisionByZero` on ZZ's DIVREM and DIVMOD; the library throws DivisionByZero, as its DIV does and as opr-overview.tex's "division by zero throws a DivisionByZero" says: this was so of DIV before the change and is not made false by it (the deviation line).

## Citations rewritten (row 905), before and after

Specification/appendices/changes.tex, at the lines after the change:
- :1312: `Library/CompilerLibrary.fsi`, lines 180--184 -> the declarations of BIG + and BIG MAX (Library/CompilerLibrary.fsi:178-182).
- :1426: lines 173--174 -> the declarations of the operators : and # (Library/CompilerLibrary.fsi:171-172).
- :1637-1638: line 434 -> the comment after the declaration of AnyIntegral (Library/FortressLibrary.fsi:471).
- :1652-1653: NatReflect.fss, lines 15--26 -> the comment on the declaration of NatParam (ProjectFortress/LibraryBuiltin/NatReflect.fss:24).
- :1663-1664: List.fsi, line 56 -> inside the declaration of AnyList until the revival built that clause (the comment left at 24db899faa).
- :1673: lines 433--436 -> the declaration of AnyIntegral (Library/FortressLibrary.fsi:468).
- :1810-1811: lines 459--460 -> the declarations of LSHIFT and RSHIFT on Integral.
- :1924-1926: lines 510--511 and 552--553 -> the declarations of ZZ32 and ZZ64 when this change was made, with the clause that each integer type is now a value object, which excludes every type that it does not extend (P-178).
- :1967: lines 387--388 -> the declaration of QQ.
- :1969: lines 1898--1909 -> in the same file (the bounds of its SUM and PROD).
- :1974: lines 291--292 -> the declaration of RR64 in the same file.
- :2827-2829: FortressBuiltin.fsi, lines 47--48; FortressLibrary.fsi, lines 291--296 -> the declaration of RR32; the declaration of RR64 and its coercion from RR32.
- :2834: CompilerBuiltin.fsi, lines 433--435 and 475 -> the declarations of RR64 and RR32.
- :2905-2906: CompilerBuiltin.fss, lines 510--511 -> the declaration of Number.
- :3951-3953: FortressBuiltin.fss, lines 495--496 before this change -> the comment after the comparisons of the object IntLiteral before this change (removed at 9d2e4c8563).
- :3956-3957: CompilerBuiltin.fsi, lines 390--431 -> the declarations of Numeral and the numeral types below it.
- :4534-4535: CompilerAlgebra.fsi, lines 16 and 24 -> the declarations of StandardTotalOrder and Equality (Library/CompilerAlgebra.fsi:16, :24).
- :4815-4816: CompilerLibrary.fsi, lines 110--120, and .fss, lines 301--312 -> the declaration of GeneratorZZ32 in each (Library/CompilerLibrary.fsi:111).
- :5016: FortressBuiltin.fsi, lines 14--29 -> the comment on builtinPrimitive at its head (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:14).
Each is more than 50 lines from rung L's and rung U's clauses (their rows 761, 1135, 925 and the others sit in other entries).

## Points to report reached

- Each row's fix, by file and member: above, "What changed and why".
- Each test failing on the base and passing after: above; the expected failures promoted: tests/XXXDivRemDivModWalk.fss -> tests/DivRemDivModWalk.fss, tests/XXXLexicoUnorderedRungH.fss -> tests/LexicoUnorderedWalk.fss.
- A row not small: row 579, its numeral half (below).
- Asserted values changed: tests/ExclusionRemainderRungH.fss:24 `LessThan CMP EqualTo` GreaterThan -> LessThan; :25 `LessThan CMP GreaterThan` GreaterThan -> LessThan; :29 `GreaterThan CMP LessThan` LessThan -> GreaterThan; :30 `GreaterThan CMP EqualTo` LessThan -> GreaterThan; :55 `c CMP d` GreaterThan -> LessThan. Values walk prints that changed: these five, `strToFloat("-1.5")` -28.5 -> -1.5, `LessThan LEXICO Unordered` and `GreaterThan LEXICO Unordered` Unordered -> the left argument, genZZ's perturbation of a ZZ outside ZZ32 (QuickCheck's generated data for such values; walk's QuickCheck tests still pass).
- Walk's suite and the one library's suite on the final code: both green; the stages: both the same as the comparand.
- Each citation of Appendix I rewritten: above.
- Open rows that cite the files edited: below.
- Files edited beyond those named: explorations/compile-ladder/gate/suite-compiled.tsv (the step 10 additions) and the test files of NEW-N-1 under ProjectFortress/one_library_tests/.

## A row that is not small: row 579's numeral

The api's three declarations fix the brackets and round of a ZZ32 variable, but not of a numeral: after the fix, `|\7/|` and `|/7\|` are still 'Ambiguous coercion in call to operator |\_/|: ... QQ->ZZ; RR32->ZZ64.', and a probe found truncate and even of a numeral refused the same way ('Integral[\I\]->Boolean is not applicable to an argument of type NaturalNumeral[\1,10,7\].' for even). A numeral does not reach an inherited method of the self-typed Integral through its default ZZ32, a cause in the checker beyond the api. Its case stays row 579's, narrowed to the numeral, with its expected failure one_library_tests/XXXOneLibraryIntegralNumeral; `ledger.py find --open` on "numeral truncate", "numeral even" and "numeral Integral" prints no other row that holds these cases. Its whole new line is in record.md.

## Open rows that cite the files edited (P-180; fork X3)

`ledger.py find --open --all --cites FILE`: Library/FortressLibrary.fsi, 47 rows; Library/FortressLibrary.fss, 71; Library/QuickCheck.fss, 431 alone; Specification/appendices/changes.tex: 405, 537, 538, 713, 893, 905. Beside this rung's rows, each stays for its triage class in explorations/compile-ladder/plan-37/triage/ (decision: 30 141 145 147 255 293 374 429 460 462 639 713 729 792 857 880 913 923 986 1098 1148; medium: 35 56 100 123 169 343 369 436 440 465 466 609 700 735 785 797 798 893 918 1040 1077 1092 1115 1137 1138; large: 37 53 54 58 221 254 292 294 405 458 537 538 661 716 747 807 914 928 1079 1140; goes with the prelude or at the switch-over: 75 76 305 314 316 330 344 381 383 463 525 795 1000), 357 for row 354's checker change (CLIMB-BATCH-37.md, section 5), 1161 for its own section's reason (Array2's shift, rung A's files), and the rest, which carry no triage line (25 120 138 150 160 162 170 174 189 192 214 224 225 246 249 281 298 299 965 1149 1152), as outside this rung's section: fork X3 fixes no row beyond the section's.

## Decisions, with the ways not taken

- Each row's way: as "Where the fix belongs" lists, the way taken being fork N1's.
- Row 579's numeral half left open with an XXX test, not widened into the checker (fork X3); way not taken: a coercion change in the checker.
- The new defect NEW-N-1 recorded as home 2 (an XXX run pair), not traced: it is a code-generator defect outside the rung's files.
- The compiled list: StrToFloatWalk's failure filed under row 1149, which already holds it, with no note (the row's notes already say compiled strToFloat dies; a note would pass the row's 1,200 characters).
- The comparand: climb batch 37's gate, the newest landed by commit.

## Every defect, with its home

- Rows 881, 456, 457, 140, 332, 431: home 1, each repaired, its test named above.
- Row 579, a ZZ32 variable: home 1 (OneLibraryIntegralBrackets); a numeral: home 2 (XXXOneLibraryIntegralNumeral; the specification's Integral declares them and the numeral's default fixes ZZ32).
- Row 905: repaired in prose; no test (Appendix I, specification.md).
- NEW-N-1, a try ignoring a pair-valued call fails verification compiled: home 2, XXXOneLibraryTryIgnorePair with OneLibraryTryIgnorePairLink (tests-writing.md: a VerifyError of a program the checker accepts).
- StrToFloatWalk compiled: row 1149's, already recorded.
