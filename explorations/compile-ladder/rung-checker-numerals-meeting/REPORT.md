# Rung N of climb batch 40b: the checker's numerals at their meeting, and an array literal's static arguments

- problem: the rows of climb batch 39's runs 2 to 4 and run 1 of climb batch 40 in the compiled checker's numeral meeting and array literals, each with its reproducer: `explorations/fortress-gap-ledger.md:915` (R-1373), and R-1381, R-1380, R-1374, R-1375, R-1378, R-1379, R-1372, R-1396, R-1415, R-1416, R-1411, R-1428, R-1410 beside it; `explorations/coordinator/CLIMB-BATCH-40.md:600` (fork N1)
- spec: `Specification/basic/inference.tex:45` ("The Static Arguments of a Call"); `Specification/basic/expressions/aggregate.tex:136` ("Array Expressions"); `Specification/basic/components/type-inference.tex` ("Type Inference for Components"); `Specification/basic/expressions/type-annotation.tex` ("Type Assumption")
- precedent: `numeralMeeting` and `joinInto`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1589` and `:1744` (climb batch 39b rung N's one meeting rule); `foldedQuotientAt`, `scala_src/typechecker/STypeChecker.scala:579` at the base; the negated written numeral of the fold, `compiler/desugarer/IntegerLiteralFoldingVisitor.java:401-408`
- deviation: R-1381's and R-1410's typecheck tests are in `one_library_tests/`, not `compiler_tests/`, since the prelude declares no `QQ` and no array type (`ProjectFortress/one_library_tests/IdentityNumeralAtDeclaredTypeRefused.fss:1`); R-1378's test is a typecheck test, since the code generator stops at an array literal (R-1245); R-1372's report is the point where the clause's pattern begins where the met type's span ends in another file, the span kept where it ends in the program (`impls/Misc.scala:352`); R-1411's two cases join the existing `compiler_tests/AsIfAbstractDeclarationRefused.fss:1`, whose key's two lines move; R-1374 and R-1378 share one commit and one mechanism, `placedAt` (`STypeChecker.scala:626`); R-1415's `impls/Misc.scala` hunk landed in R-1416's commit a09bcf08b9
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, `impls/Misc.scala`, `impls/Operators.scala`, `STypeChecker.scala`, `CoercionOracle.scala`; `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java` (`NumeralFoldJUTest.java` is the revival's); `ProjectFortress/compiler_tests/XXX5r.test`

## What changed and why

Fourteen of the section's seventeen rows are fixed, each test first, failing on the base and passing on the final tree; R-1362 and R-1370 were not started, and R-1390's fix was tried and withdrawn (below). One launch worked the rung.

| row | commit | member | test |
|---|---|---|---|
| R-1373 | 67429db1da | `numeralMeeting`'s fallback: the narrowest of the typed values' types, the default and their coercion targets that each typed value is substitutable for and each numeral converts into; else `numeralsAtDefault`, each numeral at its default and the join's type the join of the typed types and that default; `joinInto` coerces a typed result into the meeting type | `compiler_tests/TypecaseSelectorNumeralBesideValue` (promoted) |
| R-1381 | 8618e2aadd | `checkApplicableWithCoercion`: a type parameter that numerals alone fix takes their default also under an expected type, unless the declared return type mentions it other than as its whole type; that attempt is made without the expected type | `one_library_tests/XXXIdentityNumeralAtDeclaredTypeRefused` (refusal) |
| R-1380 | a8c7f28ed9, b82590b0f2 | `preDefault`: a tuple argument at a tuple parameter type stands element by element; `numeralMeeting` takes the element types of a typed tuple argument | `one_library_tests/PairOrderNumeralsOfTwoDefaults`; `PairOfNumeralsEqualsPair` and `OneLibraryRunPairWithNumeralsEquality` (promoted) |
| R-1375 | 028df7f6fd | `IntegerLiteralFoldingVisitor.written`: a negative radix-point constant written as one numeral under its minus, as a written `-0.5` is | `one_library_tests/FoldedNegativeConstantAtRR32` (promoted) |
| R-1374, R-1378 | 599ce9f8a0 | `STypeChecker.placedAt`: `foldedQuotientAt` reads the operands through their conversions, `roundedQuotientAt` rounds a quotient whose operands are not exact once into `RR64` or `RR32`, `arrayLiteralAt` checks a literal again at an array parameter type; the argument admission of `checkApplicableWithCoercion` and `checkApplicableWithoutInference` tries it last | `one_library_tests/OneLibraryFoldedQuotientBeyondBinding` (promoted), `ArrayLiteralArgumentWiderElement` |
| R-1379 | 1e1d09600b | `CoercionOracle.rejects`: a numeral coercion's domain excludes every type but a numeral type, so `ZZ64` is no less specific than `QQ` and the promotion of a `ZZ32` and a `ZZ64` finds `ZZ64`; `checkApplicableWithCoercion` reads a tuple argument at a tuple parameter element by element | `one_library_tests/InferTupleMixedWidthsOneLibrary` |
| R-1372 | 55f293c5af, 1e0356d39f | `checkClause`: the unreachable clause reported where its pattern begins where the met type's span ends in another file; the span kept where it ends in the program, as the team's `XXX6bm`, `XXX6bn`, `XXX5s` and `XXX5q` pin it | `compiler_tests/XXX5r` (key rewritten) |
| R-1415 | 7e6524cdde (+ a09bcf08b9) | `typedMeeting`; `numeralsAtDefault` (Misc) meets typed elements alone; a tie of a numeral's conversions, as 2.5's into `QQ` and `RR64`, read at its default | `one_library_tests/ArrayLiteralTypedElementsMeet` |
| R-1416 | a09bcf08b9 | `SArrayElement` converts an element into the place's element type; `SArrayElements` types the literal at it where it holds every element | `one_library_tests/ArrayLiteralTypedPlaceElements` |
| R-1428 | 037b2986a4 | `typedWhereItStands` in the application's case; a tight juxtaposition of such a function expression and a parenthesized argument checked as that application (`impls/Operators.scala`) | `compiler_tests/FunctionExpressionAppliedWhereItStands` (promoted), `FunctionExpressionTupleParametersApplied`, `XXXFunctionExpressionParameterMisuseRefused` (refusal) |
| R-1410 | 7851c8ad43 | `writtenElementType`, `staticInt`; the literal's cases read one argument as the element type and a whole list against 0 and the counted sizes, each mismatch refused with its own message | `one_library_tests/ArrayLiteralElementTypeArgChecker` (promoted), `ArrayLiteralWholeStaticArgList`, `XXXArrayLiteralWholeStaticArgListRefused` (refusal) |
| R-1396 | d59f5484ce | `buildNonTuple`'s negated numeral at `QQ` registered as a counted conversion (`NumeralConversion.countsAsCoercion`) | `one_library_tests/TruncateNumeralDefaultTie` |
| R-1411 | 783df467bc | `checkMethodInvocation` refuses an assumed receiver's abstract method whatever the arguments; the getter's case (`impls/Misc.scala`, `abstractGetter`) | `compiler_tests/XXXAsIfAbstractDeclarationRefused` (two cases added) |

## The failing runs and the passing runs

Every test was first run through the harness on the base's code: the tests written before the first build on the seeded, unbuilt tree, the others and every test whose text changed after that through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40b ... junit`. Each call echoed its `Expected failure:` line first; they are in this rung's transcript.

    Expected failure: TypecaseSelectorNumeralBesideValue's link reports the static error 'The typecase clause, ZZ32, is unreachable.', red (FAILURES!!!)
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1373 ProjectFortress/compiler_tests TypecaseSelectorNumeralBesideValue.test
        The typecase clause, ZZ32, is unreachable.
    FAILURES!!!
    Tests run: 2,  Failures: 2,  Errors: 0

    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh base2 ProjectFortress/one_library_tests IdentityNumeralAtDeclaredTypeRefused.test PairOrderNumeralsOfTwoDefaults.test ... (14 files)
        Right-hand side has type RR64, but declared type is RR32.
        - Array1[\RR64,0,3\]->RR64 is not applicable to an argument of type Array1[\ZZ32,0,3\].
        Ambiguous call to function truncate: of the declarations applicable to an argument of type RadixPointNumeral[\2,1,10,25\], none is more specific than every other: RR64->ZZ64; QQ->ZZ.
    FAIL: J18/0:3 : ZZ32, 4 : ZZ64 =/= J18/0:3 : ZZ64, 4 : ZZ64; a ZZ32 and a ZZ64 through a tuple parameter (T, T)
    Tests run: 20,  Failures: 19,  Errors: 0

    $ (cd ProjectFortress && old-fortress.sh /home/user/fortress-base40b tmp/old-caches junit compiler_tests/XXX5r.test compiler_tests/XXXAsIfAbstractDeclarationRefused.test compiler_tests/XXXFunctionExpressionParameterMisuseRefused.test)
    File AsIfAbstractDeclarationRefused.fss has 2 errors.
        Could not determine all parameter types of function expression.
    3) ProjectFortress/compiler_tests/FunctionExpressionParameterMisuseRefused(...)AssertionFailedError: Saw wrong failure. typecheck
    FAILURES!!!

    $ (cd ProjectFortress && FORTRESS_LIBRARY=one old-fortress.sh ... tmp/old-caches-one junit one_library_tests/PairOfNumeralsEqualsPair.test one_library_tests/OneLibraryRunPairWithNumeralsEqualityLink.test one_library_tests/OneLibraryRunPairWithNumeralsEquality.test)
        NaturalNumeral cannot be written in a program except as a parameter's type.
    Caused by: java.lang.ClassCastException: class fortress.FortressLibrary$ZZ32 cannot be cast to class fortress.FortressLibrary$NaturalNumeral?1,10,1?

Three base runs failed partly another way, by the test programs' own errors, each corrected and run again red on the old code before the fix's pass: a product of numbers of three types in `println` (the array tests), the words `value` and `label`, reserved (R-1390's and R-1411's programs), and a getter declared after a method. The last runs, on 783df467bc, the last change of code, after a fresh library order and one-library fill:

    $ bash tmp/rung-checker-numerals-meeting/final-tests.sh   (compiler_tests: 6 files; one_library_tests: 12 files)
    OK (8 tests)
    OK (17 tests)
    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh pairs2 ProjectFortress/one_library_tests PairOfNumeralsEqualsPair.test OneLibraryRunPairWithNumeralsEqualityLink.test OneLibraryRunPairWithNumeralsEquality.test
    OK (5 tests)

## Where the fix belongs, and the precedents

Every numeral site goes through the one meeting function (fork N1): `numeralMeeting` holds the rule, and its callers are `defaultNumeral` (joins and bindings), `preDefault` (a type parameter's arguments, now a tuple argument's elements too) and `numeralsAtDefault` (an array literal's elements). Ways not taken: a second meeting function for tuples (R-1380), where `preDefault`'s groups already are the rule's; a coercion of a typed array literal in the code generator (R-1245's file, rung D's). For a folded quotient the precedent is the typed binding's `foldedQuotientAt`: the call's argument now reaches it through `placedAt`, and the array literal at a parameter takes the same route, as R-1151's typed binding. R-1379's cause was not the tuple form: under the prelude `firstR(z, w)` and the tuple both gave `ZZ64`; under the one library both gave `OR(ZZ32,ZZ64)`, its promotion finding `Any`, `ZZ64`, `ZZ` and `QQ` with no narrowest, since `noLessSpecific(ZZ64, QQ)` read `ZZ64`'s numeral coercion as reachable from `QQ` (`CoercionOracle.scala:92-97`); the one site of that kind in the file. R-1372's message is signalled at three sites of `getTypeAndIdTyList` and one in `checkClause`; only `checkClause`'s reports it in `Compiled5.r`, and a tuple pattern's own span runs to `19:2` there, so the report is a point.

## What the specification settles

`inference.tex`, "The Static Arguments of a Call", settles R-1373, R-1379, R-1380 and R-1415 (the narrowest type into which the arguments convert) and R-1381 (an expected type fixes a type parameter only where the return type mentions it other than as its whole type; `b: ZZ64 = id(3)` is its own example). P-173 settles R-1374, R-1375, R-1378, R-1416 and R-1396 (a numeral converts where it stands; a tie of a float numeral's conversions reads `RR64`). P-185 settles R-1410. `type-inference.tex` settles R-1428. Item 422's answer, through `type-annotation.tex`, settles R-1411.

## Programs run old against new

The base runs above, and on the final build: `ProbeTupT.fss` (`tmp/`) gives `ZZ64` for `firstR(z, w)` and `tupS((z, w))` under the one library where the base gave `OR(ZZ32,ZZ64)`; `ProbeTrunc.fss` refused `truncate(-2.5)` before R-1396's edit and accepted `truncate(2.5)`; `ProbeFnBind.fss`, nested function expressions applied where they stand, checks.

## The APL program's sized form (R-1428)

    $ bash explorations/compile-ladder/plan-40/decision-d/apl/run.sh /home/user/fortress-checker-numerals-meeting check   (at 037b2986a4's code)
    AplMgSyntax.fsi	1
    total	1
    AplMgSyntax.fsi:1:2	typecheck	Could not determine all parameter types of function expression.

Against the prototype's 1 site and 0 stopped, the sized form keeps its 1 site, at `AplMgSyntax.fsi:1:2-66`, reported in the object `Gpt` (its `step`) and in `adam`, and 0 declarations stopped (`@@TC COMPONENT MicroGptApl errors=6`, two kept). The checker does not read the sized step and Adam to their end. The same form written in a component checks, so the grammar's expansion makes a node that neither the application's case nor the tight juxtaposition's reaches; not traced: R-1441.

## The stages and the checker's time

The count, first on 783df467bc, then again on 1e0356d39f, the last code commit, whose only change after 783df467bc is R-1372's diagnostic span (its table in the section at the end): the table equals the last landed gate's (`diff explorations/compile-ladder/climb-batch-40/gate/checker-count.txt` prints nothing), `#total 0`, `#crash none`. Timed in one session on `nproc` 4, Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 173, 2300.000 MHz, boot 2026-12-10 20:52:30, load at start 2.88, openjdk 25.0.5.1, `FORTRESS_THREADS=1`: base (`/home/user/fortress-base40b`) 78 s, change 82 s. The two tables are equal, and the two `run.txt` files are equal after each tree's path is replaced by `TREE` (`cmp` prints nothing). No second pass was made: no profile was taken (see "Not done").

The distance, on 783df467bc, one code commit before the last (1e0356d39f changes only where an unreachable clause is reported, no error's count): `explorations/coordinator/tools/distance/compare.sh` against `climb-batch-40/gate/distance.txt` prints `DISTANCE SAME 0`; the tables differ only in their `#seconds` and `#machine` lines; `dist-post/errors.tsv` holds its header alone, so no site moved against `explorations/compile-ladder/gate/distance-sites.tsv`.

## Suites

`ant testQuick` and `ant testSystem` (the fold is a phase that walk runs too) and the demo driver run after the commits; their verdicts are in the section "Suites, demos and the compiled suite" at the end.

## Sentences of the specification made false

- `Specification/appendices/changes.tex:7231-7236`: "The compiled type checker types an array expression of typed values alone at the union of their types without converting them, as [k l] ... (row~1415), and keeps a numeral's own type in the union beside a typed value that does not take the numeral (row~1373)." True now: it types such an array expression at the narrowest type into which its elements convert, `ZZ64` for `[k l]`, and gives a numeral beside a typed value that does not take it its default.
- `Specification/appendices/changes.tex:7237-7242`: "At a place whose declared type is an array type it converts the numerals ... but types the literal at the union of the other elements' types, so that it refuses ... (row~1416)." True now: at such a place each element converts into the element type, and the literal has the place's array type.
- `changes.tex:1756-1757` (row~1370) stands: R-1370 is not fixed. `grep -rn '~1396\b\|~1390\b\|~1411\b\|~1428\b\|~1410\b' Specification --include=*.tex` prints nothing; the grep for each closed row prints only the lines above.

## Points to report

- Each row's fix, by file and member: the table above.
- Each test failing on the base and passing after; promoted: `XXXTypecaseSelectorNumeralBesideValue.test` to `TypecaseSelectorNumeralBesideValue.test`; `XXXFoldedNegativeConstantAtRR32` to `FoldedNegativeConstantAtRR32`; `XXXOneLibraryFoldedQuotientBeyondBinding.test` to `OneLibraryFoldedQuotientBeyondBinding.test`; `XXXFunctionExpressionAppliedWhereItStands` to `FunctionExpressionAppliedWhereItStands`; `XXXArrayLiteralElementTypeArgChecker.test` to `ArrayLiteralElementTypeArgChecker.test`; `XXXPairOfNumeralsEqualsPair` to `PairOfNumeralsEqualsPair`; `XXXOneLibraryRunPairWithNumeralsEquality` to `OneLibraryRunPairWithNumeralsEquality` (its Link file's `tests=` line renamed).
- Lines of a test whose asserted value changed: `compiler_tests/XXX5r.test:14,16`, the team's key, before `Compiled5.r.fss:16:3-${FORTRESS_AUTOHOME}/ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:210:16:` and `17:3-...:210:16:`, after `Compiled5.r.fss:16:3:` and `17:3:`; `compiler_tests/XXXAsIfAbstractDeclarationRefused.test:4-5`, before `has 2 errors.` and lines `:18:` and `:19:`, after `has 4 errors.` and lines `:22:`, `:23:`, `:25:`, `:26:` (two cases added, the program's lines moved); `ProjectFortress/src/com/sun/fortress/compiler/desugarer/NumeralFoldJUTest.java:150-152`, before `0.1 - 0.3` folded into prefix minus on the numeral `(0.2)`, after one numeral `-0.2`. (Not as landed: the skeptic reverted this fold form and the judge upheld the reversal; `SKEPTIC.md`, section 6; `JUDGE.md`, "The contested fix: `75bc7026d3`, upheld".)
- Rows not small: R-1390 (below); R-1362 and R-1370, not started.
- The count's and the distance's tables, and the checker's timing: above.
- F-58's command over the APL program's sized form: 1 site, 0 stopped, the checker does not read step and Adam to their end.
- Sentences of the specification made false: above.
- R-956, beyond the section: R-1375's fold passes its example, so `tests/XXXNumeralFoldNoPrefixMinusWalk` went red under `ant testSystem` and is promoted to `tests/NumeralFoldNoPrefixMinusWalk.fss` (c6e33d30a4); R-956's whole new line, narrowed to its other forms, is in `record.md`. (Not as landed: the skeptic reverted the fold form, so R-1375 and R-956's radix-point case stay open; `SKEPTIC.md`, section 6; `JUDGE.md`, "The contested fix: `75bc7026d3`, upheld".)
- Open rows citing a file I edited beyond my section's, each staying by fork X3 (the rung fixes no row beyond its section's): `impls/Functionals.scala` 470, 506, 507, 756, 764, 805, 1007, 1012, 1015, 400, 1009, 1286, 1292, 579, 1017, 1008, 480, 482, 1085, 1298; `impls/Misc.scala` 26, 392, 1239, 1071, 82, 604, 1294, 1297; `STypeChecker.scala` 392; `CoercionOracle.scala` 1131; `impls/Operators.scala` 320, 290; `IntegerLiteralFoldingVisitor.java` 956.
- A refusal of the checker on the library or on microGPT's programs that is new: none on the library (the count equal, the distance the same); the APL program's site is the prototype's own.

## Decisions

- R-1373's fallback: a numeral that meets no typed value takes its default and the join keeps the union, as walk does. Way not taken: the type parameter's bound for a join, which the text gives a call's type parameter, not a join (P-173: elsewhere a numeral takes its default).
- R-1381: the expected type does not constrain the attempt at the numerals' default where it fixes no static parameter; the result is then held against it by subtyping or coercion. Way not taken: dropping the default under any expected type, which `b: ZZ64 = id(3)` (`inference.tex`) refutes.
- R-1374: the exact quotient rounded once into the float type at compile time and written as the numeral of that value, in place of the type's own `/` on exact operands only. Way not taken: a run-time conversion of a `QQ`, which would round at run time and is no constant.
- R-1375: the fold's form changed (shared phase) rather than the checker's typing of prefix minus, since a written `-0.5` already is one numeral; the fold's unit test asserts the new form. (Not as landed: the skeptic reverted this form and the judge upheld the reversal; `SKEPTIC.md`, section 6; `JUDGE.md`, "The contested fix: `75bc7026d3`, upheld".)
- R-1379: `rejects` reads a numeral type's domain as excluding every other type (no type extends a numeral type, P-174), the one cause found; way not taken: a special case for `QQ` in the promotion.
- R-1372: the point where the pattern begins, only where the met type's span ends in another file; the first commit reported the point everywhere, and the first `ant testQuick` showed the team's four tests that pin a span ending in the program red (`XXX6bm`, `XXX6bn`, `XXX5s`, `XXX5q`, 'Saw wrong failure. compile'), so 1e0356d39f keeps their span. Ways not taken: the pattern's span, which the parser gives as `17:3-19:2` for the second clause; the clause's span, which ends at `19:2` too.
- R-1410: a written list whose bounds or sizes are not numerals is refused with its own message; the code that gave a literal with static arguments no type is gone.
- R-1411: the getter's abstractness read from the trait index's getter declaration; an abstract field (a binding) is not read as abstract.
- R-1428: the argument is first checked by a try checker, so that it reports nothing twice; the tight juxtaposition is turned into the application before its front is checked.
- R-1390: the edit at `keptAttempt` was withdrawn when `ee(5)` stayed accepted; the row stays open (fork X3).
- The checker's second pass was not made (see "Not done").

## Defects and their homes

- R-1373, R-1381, R-1380, R-1374, R-1375, R-1378, R-1379, R-1372, R-1415, R-1416, R-1411, R-1428, R-1410, R-1396: home 1, each fixed with its test.
- The APL grammar's binding template still refused after R-1428's fix: home 3, R-1441, since no gated test imports the grammar.
- `tests/ExportAlignedMembersWalk.fss` compiled under the one library dies with `IndexOutOfBoundsException`: home 3, R-1442, the site not traced.
- R-956's example fixed by R-1375's fold: home 1, `tests/NumeralFoldNoPrefixMinusWalk.fss`; the row narrowed. (Not as landed: the skeptic reverted the fold form; `SKEPTIC.md`, section 6; `JUDGE.md`, "The contested fix: `75bc7026d3`, upheld".)
- R-1390: open, its note in `record.md`; R-1362 and R-1370: open, not started.

## Not done

- R-1362, R-1370: not started. R-1390: tried, withdrawn.
- The checker's second pass and its profile (`compiler.md`, "The checker's time", step 3): not made; the change's 82 s against the base's 78 s.

## Suites, demos and the compiled suite

    $ ant testQuick          (first, on 783df467bc)
    BUILD FAILED; CompilerJUTest Tests run: 2086, Failures: 4: compiler_tests/XXX6bm, XXX6bn, XXX5s, XXX5q, 'Saw wrong failure. compile'
    $ ant testQuick          (on 1e0356d39f, after R-1372's narrowing)
    BUILD SUCCESSFUL
    Total time: 13 minutes 47 seconds
    $ ant testSystem         (on 1e0356d39f)
    BUILD FAILED
    system-3: Tests run: 249, Failures: 1 (ProjectFortress/tests/XXXNumeralFoldNoPrefixMinusWalk); system-0, -1, -2: 250, 260, 251, Failures: 0

The one failure is R-1375's fold passing R-956's example; the test is promoted (c6e33d30a4) and passes through `harness-one.sh` (`OK (1 test)`); no code changed after the suite. The one-library tests again on 1e0356d39f after a fresh fill: `OK (22 tests)`. The count again on 1e0356d39f, from a fresh scratch folder: its table equals the landed gate's (`diff` prints nothing), `#total 0`.

The demo driver on 1e0356d39f (`bash tmp/run-demos.sh tmp/demos`, its summary counted by hand, the driver's last line lost to text copied after the script): 52 run, 51 reached their end. `Generator2Demo` stops with `IntegerOverflow` at `RangeInternals.fss:1354` on its random data (`Generator2Demo.fss:62-64` draw from `random(10)`), which R-986 records; the old code's run of it gives other values on other data (`old-fortress.sh ... Generator2Demo.fss`, stopped at 120 s).

The interpreter's suite on the compiled path: candidates written in `tmp/` under both libraries and run with `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`:

    tests/TupleOrderMixedWalk.fss	one	listed	PASS
    tests/NumeralMeetingRuleWalk.fss	one	listed	PASS
    tests/ExportAlignedMembersWalk.fss	one	listed	FAIL	run exit 1: java.lang.IndexOutOfBoundsException
    tests/StrictEquivalenceRuleWalk.fss	one	listed	PASS

and each under the prelude FAIL at its compile. The three that pass are added to `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`. `NumeralMeetingRuleWalk` passing compiled includes `pickb(u, -1)` at `ZZ64` (`tests/NumeralMeetingRuleWalk.fss:33`). `ExportAlignedMembersWalk`, which the checker accepts since R-1396's fix, dies at run time: R-1442, home 3, not traced.
