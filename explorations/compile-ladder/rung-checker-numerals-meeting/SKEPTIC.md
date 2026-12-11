# Skeptic's check of rung N of climb batch 40b: the checker's numerals at their meeting

Head judged: `b892e1e900`, the worker's last commit. Head after: the commit of this file. One launch of this role worked the rung; no earlier SKEPTIC.md was on the branch.

## Verdict

**contested.** The rung is right with three fixes of mine (`5cd32c7fc5`, `c361dacf0c`, `75bc7026d3`) and one correction (`0eb69360b6`). One fix, `75bc7026d3`, is contested: it takes back the worker's change to the numeral fold, which acted against literals.tex, "Literals" (P-174), on both paths, and fixes R-1375 in the checker instead.

## What I checked

1. **REPORT.md and record.md** are on the branch (the first step printed both).
2. **The count and distance stages.** The worker's files under its `tmp/` hold them. The count on `783df467bc` and again on `1e0356d39f`, the last code commit, equals the gate's table (`#total 0`, `#crash none`). The distance ran on `783df467bc`, one code commit before the last, and prints `DISTANCE SAME 0`; REPORT.md names that commit. I ran the count stage myself, base build and worker's head in one session (`count-timing.sh`, as compiler.md, "The checker's time", gives a reviewer): nproc 4, Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 173, 2300.000 MHz, boot 2026-12-10 20:52:30, load at start 1.46, openjdk 25.0.5.1, `FORTRESS_THREADS=1`:

       base rc=0 seconds=71
       change rc=0 seconds=72
       (diff base.txt change.txt: nothing; diff climb-batch-40/gate/checker-count.txt change.txt: nothing)
       (cmp of the two run.txt files, each tree path replaced: equal)

   The worker's 78 s and 82 s are of the same size. The tables in REPORT.md are those of the worker's head; I ran no stage after my fixes, which change the checker (the gate's tables on the merged tree are the record).
3. **Test first**, in the worker's transcript. The first harness runs, each after its `Expected failure:` echo, were `uvvUr9` (22:01:43, `TypecaseSelectorNumeralBesideValue`, 'The typecase clause, ZZ32, is unreachable.', `Tests run: 2,  Failures: 2`), `ay7kaL` (22:04:06, six compiler tests, `Tests run: 7,  Failures: 7`) and `rHSGjz` (22:04:26, fourteen one-library tests, its wait `oXrLMi` at 22:05:15: `Tests run: 20,  Failures: 19`; the one pass is `InferTupleMixedWidthsOneLibrary`'s link, whose defect shows at run time, and its run failed). The first build started at 22:05:25 (`Aqg2DE`). Tests whose text changed later were run red on the old code: `MtnEZH` (22:11:51), `guKz8D` and `BEa4iU` (22:38). The passes: `chain.txt` 'OK (22 tests)' on `1e0356d39f`; `ant testQuick` 'BUILD SUCCESSFUL' on `1e0356d39f`. recordedFailure and recordedPass quote these lines.
4. **The diff**, line by line, against the section, `inference.tex`, "The Static Arguments of a Call" and "A Numeral Whose Conversions Tie", `aggregate.tex`, "Array Expressions", `literals.tex`, "Literals", and P-173, P-174 and P-185. Findings 1 to 4 below.
5. **My own programs**, under `tmp/rung-checker-numerals-meeting/skeptic/p/`, each under walk and compiled against the one library, old code by `old-fortress.sh` and new by the rung's build; no mutable state, field or atomic block is in the diff, so one thread:
   - joins of a numeral and a typed value (`SkJoins`): compiled, base `ZZ32 RR64 ZZ32 RR64 QQ RR32 NN32 ZZ32`, head `ZZ32 RR64 ZZ64 RR64 QQ RR32 NN32 RR64`; the two that changed, `if c then u else -1` at `ZZ64` and `"s"` beside 1 and 2.5 at `RR64`, are inference.tex's ("numerals there take the narrowest default that holds them all");
   - a generic identity at a declared type (`SkIdg`): compiled = walk, `ZZ64 RR64 ZZ64 RR64 RR64 RR64 QQ`; the base refused `f: Box[\RR64\] = firstOf(1, 2)`;
   - tuples at tuple parameters (`SkTup`): compiled `RR64 RR64 ZZ64 RR64 ZZ32 ZZ64` and `ZZ32/RR64 ZZ64/RR64 true true ZZ32`; the base refused `(1,2) < (1,2.5)`;
   - function expressions applied where they stand (`SkFn`): compiled = walk, `ZZ32 4 RR64 5.0 String hi! ZZ64 6 RR64 ZZ32`; the base refused the first;
   - type assumptions on concrete members (`SkAsIf`): still accepted, each running the trait's body, as walk;
   - written static arguments (`SkSargs`, `SkSargsBad2`, `SkSargsBad3`): the forms of P-185 accepted, a size or a lower bound that does not match refused with the rung's messages;
   - folded quotients at overloads (`SkQuot2`), negative folded constants (`SkNegFold`, `SkNegFold2`, `SkFoldOwnType`), array literals (`SkArrJoin`, `SkQuotArr`) and a typed value beside a numeral at one type parameter (`SkBig2`, `SkBig3`): findings 1 to 4.
6. **Sibling sites, the ledger, the homes and the record**: findings 2 to 5; `ledger.py find --open` on the words of each new row.
7. **The reserved point**, a refusal of the checker on the library or on microGPT's three programs that is new: none. The count equals the gate's. Against the one library, `typecheck` of C5's quick check (its `lib/`, `src/` and `check/` files in one folder) prints no error on the base's code and on the rung's with my fixes; of C4's `MicroGptFlatQuick` none on either, of `FlatArrays` none on either, of `FlatData` the same two `parseRow` sites on both (`cmp` equal), of `MicroGptFlat` the same 'T is not in the kind env' stop on both. The APL program's sized form after my fixes, `decision-d/apl/run.sh <tree> check`: `AplMgSyntax.fsi:1:2 typecheck Could not determine all parameter types of function expression.`, `total 1`, `@@TC COMPONENT MicroGptApl errors=6`, as the worker's (NEW-N-1).
8. **Competing declarations**: each test component name occurs once in the test folders; each Scala member the rung adds is declared once, but for `numeralsAtDefault`, private in both `impls/Functionals.scala` (the rung's join fallback) and `impls/Misc.scala` (the array literal's, older): two members of one name in two traits of one checker. It compiles and each is private; reported, not changed.

## Findings and fixes

### 1. The fold's new form let a folded constant reach a program's own type (contested fix `75bc7026d3`)

The worker's `028df7f6fd` made `IntegerLiteralFoldingVisitor.written` write a negative radix-point constant as one numeral under its minus, `"-0.5"`, the form of a written `-0.5`. That form is `NumeralNumbers.Kind.NEGATED`, and loses the fold's static mark, `Kind.STATIC` (a parenthesized text), which the checker (`CoercionOracle.buildNonTuple`, `numeralRefusal`) and walk (`Numerals.isStaticExpression`) read to keep a folded constant from a program's own type's numeral coercions. literals.tex, "Literals": "any other static expression of numerals alone is folded first and reaches the type only through the type's coercion from the folded constant's default type". My program `SkFoldOwnType`, a value object `CC` with both numeral coercions and a prefix minus and no coercion from `RR64`, and `c: CC = 0.25 - 0.75`:

    old-fortress.sh ... SkFoldOwnType.fss            Type mismatch binding -0.5:RR64 (type RR64) to c (type CC)
    bin/fortress SkFoldOwnType.fss (rung's head)      FAIL: the folded constant 0.25 - 0.75 at a type with numeral coercions only was accepted, -1.0
    old-fortress.sh ... compile SkFoldOwnType.fss     Right-hand side has type RR64, but declared type is CC.
    bin/fortress compile SkFoldOwnType.fss (head)     (no error)

The integer form, `c: CC = 1 - 3`, the static `(-2)`, is refused on both before and after. So the rung acted against a decision on record on both paths. No fold form within this rung's files keeps both rules: a static negative radix-point numeral would need walk's `Numerals.java` and the code generator's `forFloatLiteralExpr` to read its sign. The fix: the fold and `NumeralFoldJUTest` go back to the base's form, prefix minus on the folded numeral `(0.5)`; R-956's walk test goes back to `XXXNumeralFoldNoPrefixMinusWalk`; and R-1375 is fixed in the checker, `STypeChecker.foldedNegativeAt`, which reads `-(0.5)` at a declared type of the library's numbers as the numeral `-0.5` (beside `foldedQuotientAt` at a typed place, and in `placedAt` for an argument). The tests, each echoed first:

    Expected failure: XXXNumeralFoldedNegativeOwnTypeRefused red on the worker's head: the compile reports no error, so its compile_err_contains key is unmet ...
    junit.sh skc1 ... XXXNumeralFoldedNegativeOwnTypeRefused.test (head):   Saw wrong failure. compile / Tests run: 1,  Failures: 1
    old-fortress.sh ... junit ... (base):                                      Saw expected failure / OK (1 test)
    junit.sh skfinc ... (after):                                               Saw expected failure / OK (1 test)
    Expected failure: NumeralFoldedNegativeOwnTypeRefusedWalk red on the worker's head: walk loads the program and run() prints 'FAIL: ...'
    harness-one.sh ... (head):  Loaded and ran, and FAIL or fail appears in output / Tests run: 1,  Failures: 1
    harness-one.sh ... (after): OK Saw expected refusal at load
    FoldedNegativeConstantAtRR32 with an assignment, an argument and a return type, old code: 'Function body has type RR64, but declared return type is RR32.', 'Could not assign an expression of type RR64 to variable s of type RR32.', ... Tests run: 5,  Failures: 5; after: junit.sh skfin ... OK (22 tests)
    XXXFoldedNegativeConstantAtRR32Walk: head 'Missing expected failure' (red); after 'OK Saw expected exception'; with the written -0.5 in its place for one run, 'Missing expected failure' (red), then restored
    XXXFoldedNegativeConstantTupleAssignment: after 'Saw expected failure', OK (1 test)

What the fix leaves, each recorded: a tuple assignment, which checks its right-hand side with no expected type (`impls/Operators.scala`), still refuses the constant at `RR32` (R-1375's whole new line, home 2, `one_library_tests/XXXFoldedNegativeConstantTupleAssignment`); walk refuses it at `RR32`, as on the base (NEW-N-3, home 2, `tests/XXXFoldedNegativeConstantAtRR32Walk.fss`); R-956's radix-point case stands as on the base; and a component that writes no prefix minus keeps `0.25 - 0.75` unfolded (R-956).

**Contested.** The worker's argument (REPORT.md, "Decisions"): "R-1375: the fold's form changed (shared phase) rather than the checker's typing of prefix minus, since a written `-0.5` already is one numeral; the fold's unit test asserts the new form", and R-956's promotion "because R-1375's fold passes it". That form also passed walk at `RR32` and the tuple assignment. Mine: the form erases the mark that P-174's rule reads on both paths, so it makes both paths accept programs that literals.tex refuses; a regression against a decision on record holds the push, and no form within N's files keeps both; the checker fix closes R-1375 at a binding, an assignment, an argument and a return type, and the rest is recorded for a fold form that carries the static mark and the sign together (forCurator). If the judge reverts `75bc7026d3`, the rung acts against P-174 on both paths, and its record must then also list `Specification/appendices/changes.tex:5792-5794`, "both leave an expression of numerals alone as written where the form of its result needs a prefix - or a / that its component writes nowhere (row~956)", as made false for a negative radix-point result.

### 2. A placed argument ranked as no coercion (settled fix `5cd32c7fc5`)

`placedAt`, which the rung added for R-1374 and R-1378, admitted a folded quotient or an array literal at its parameter type in a form that the ranking reads as needing no coercion. `SkQuot2`, with `ovq(x: QQ)` and `ovq(x: RR64)`:

    old-fortress.sh ... compile/run (base):   Any QQ QQ RR64 QQ QQ QQ QQ      (walk the same)
    bin/fortress compile (head):              Ambiguous call to function ovq: of the declarations applicable to an argument of type QQ, none is more specific than every other: QQ->String; RR64->String.
    bin/fortress compile/run (after):         Any QQ QQ RR64 QQ QQ QQ QQ

and `ovb([1 2 3])` at `ZZ32[3]` and `RR64[3]` became ambiguous too (`SkQuotArr`). Settled by inference.tex, "The Static Arguments of a Call": a coercion "never changes which declaration is chosen when one is applicable to the call without it". The placed argument now counts as a coercion (`NumeralConversion.countsAsCoercion`, the rung's own device for R-1396). Test: `OneLibraryFoldedQuotientBeyondBinding` asserts `ovq(7/2)` is "QQ"; head: 'Ambiguous call to function ovq', `Tests run: 5,  Failures: 2` with the next test; base red ('Could not check call to function f'); after `OK (22 tests)`.

### 3. An array literal still kept a numeral's own type (settled fix `c361dacf0c`)

R-1373's fallback, each numeral at its default where no type holds a join, was added at a join only (`Functionals.numeralsAtDefault`). `SkArrJoin`, `apart = ["s" 1]` and a `typecase` on its element:

    bin/fortress typecheck (head):   SkArrJoin.fss:7:7: The typecase clause, ZZ32, is unreachable.
    bin/fortress typecheck (after):  (that error gone; the program's one other error, [k l 2.5] at QQ where it asks RR64[3], stays, as walk's __DefaultVector[\QQ,3\])

Settled by aggregate.tex, "Array Expressions": "where there is no such narrowest type, T is the union type of the types of the element expressions, each numeral at its default". `Misc.numeralsAtDefault` now converts each numeral of such a literal into its default (`defaultNumeral`). Test: `ArrayLiteralTypedElementsMeet` adds `["s" 1]`; head 'The typecase clause, ZZ32, is unreachable.'; base red; after `OK (22 tests)`.

### 4. One type parameter does not meet a typed value and a tied numeral (correction `0eb69360b6`, NEW-N-4)

record.md said the one rule, "a tie of a float numeral's conversions read as RR64", holds at a type parameter. `SkBig3` and `SkBig2`, `firstA[\T\](x: T, y: T): T` and `k: ZZ32`:

    bin/fortress typecheck (after), x1 = firstA(k, 2.5); y1: String = x1:  Right-hand side has type OR(ZZ32,RR64), but declared type is String.
    the same for firstA(k, 3000000000):                                   Right-hand side has type OR(ZZ32,ZZ64), but declared type is String.
    walk (base and after):                                                RR64 3.0 ... ZZ64 3
    compiled run (base and after):                                        ZZ32 3 ... ZZ32 3

while the rung's own test types `[k 2.5]` at `RR64[2]`. The base gave the numeral's own type in that union; the rung gives its default, and the tie (`QQ` and `RR64`; `ZZ64` and `RR64`) is not broken at a type parameter, since `checkApplicableWithCoercion` reads numerals only where numerals alone fix it. Not fixed: the two texts give two answers (inference.tex reads a tie by the numeral's default only "in the instantiation of a type parameter that only numerals fix", where the bound then stands; P-173 and row 1413 read 2.5's tie as `RR64` beside a typed value), so it is in forCurator as a fork, and NEW-N-4 records the departure between the array literal and the type parameter, which aggregate.tex makes one choice.

### 5. Corrections (`0eb69360b6`)

REPORT.md's provenance cited `CLIMB-BATCH-40.md:587`, the forks' heading, for fork N1 (`:600`); `Functionals.scala:1543`, a comment of `defaultNumeral`, for `numeralMeeting` and `joinInto` (`:1589`, `:1744`); and `STypeChecker.scala:579`, `foldedQuotientAt`, for `placedAt` (`:626`). record.md's finding on a placed argument gains its ranking.

### 6. Where I differ from REPORT.md, which I leave as the worker's account

- R-1375 is fixed in the checker at a binding, an assignment, an argument and a return type, not by the fold; its tuple assignment stays open; R-956 is not narrowed and its walk test is an expected failure again; `NumeralFoldJUTest.java:150-152` is the base's again, so no line of that test changes.
- `impls/Operators.scala` (the worker's R-1428 hunk) and `explorations/compile-ladder/gate/suite-compiled.tsv` are paths outside the section's list of files; my walk tests are in `ProjectFortress/tests/`, outside it too. Each is in pointsReached.
- "Fourteen of seventeen rows": thirteen close; R-1375 keeps its tuple assignment.

## The runs after my last fix of code (`75bc7026d3`'s code state, built once)

    ant compileAll                     BUILD SUCCESSFUL (caches started again; library order and one-library fill: OK (14 tests))
    junit.sh skfin (15 .test files of one_library_tests, the rung's and mine)   OK (22 tests)
    ant testQuick                      BUILD SUCCESSFUL, Total time: 11 minutes 11 seconds; CompilerJUTest Tests run: 2087, Failures: 0
    ant testSystem                     BUILD SUCCESSFUL, Total time: 7 minutes 25 seconds; shards 251, 258, 253, 250, Failures: 0
    ant testOnly -DtestPattern=NumeralFoldJUTest   Tests run: 9, Failures: 0
    bash tmp/run-demos.sh tmp/sk-demos demos: 52 run, 52 reached their end
    suite-compiled/run.sh, the three programs the rung lists under one   LISTED 3  PASS 3  FAIL 0

## Contested

- `75bc7026d3`, finding 1: the worker's argument and mine are above.
