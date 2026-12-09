# Rung N, climb batch 39b: the checker's numerals at their places

- problem: the numerals audit's 39 compiled-checker cells, one cause: a numeral typed by its own type and converted afterwards by a list of shapes (`explorations/reviews/numeral-places-audit-2026-12-08.md:462-491`)
- spec: `Specification/basic/expressions/literals.tex:216-232` ("Literals": a numeral converts at the type its place fixes, else into its default); `Specification/basic/expressions/aggregate.tex` ("Array Expressions"); P-173
- precedent: the result positions that already passed their expected type, `if`, `typecase`, `label` and `exit` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:549-605`, `:684-716`, `:727-790` at ed7fe1a9a3), and the tuple's element types (`Misc.scala:506-528`)
- deviation: the array-literal tests keep the `typecheck` key, not the brief's `compile`, since the code generator has no case for an array literal (R-1245) — `ProjectFortress/one_library_tests/XXXArrayLiteralCompiled.test:3`
- deviation: `OneLibraryNumeralComprehension.test` compiles only, since the compiled run of every list comprehension dies at R-1352 — `ProjectFortress/one_library_tests/XXXOneLibraryListComprehension.test:1`
- deviation: the folded quotient's test is `one_library_tests/OneLibraryFoldedQuotientAtRR64`, not `compiler_tests/FoldedQuotientAtRR64Compiled`, since under the prelude `a: RR64 = 7/2` already prints 3.5 on the base, its one `/` being `RR64`'s — `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:417`
- deviation: `joinInto`, `tupleJoin`, `defaultAtUnfixed`, `defaultFits` and `defaultReceiver` stay, served by the one meeting rule, where the audit lists them as replaced (decision 3) — `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1616`
- deviation: a negated numeral takes the prefix minus at `QQ` only, not at every library type (decision 2) — `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:219`
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala`, `impls/Functionals.scala`, `impls/Decls.scala`, `STypeChecker.scala`, `CoercionOracle.scala`; `ProjectFortress/compiler_tests/XXX5r.test`, `XXXPatternMatchingc.test` (now `PatternMatchingc.test`) — `ProjectFortress/compiler_tests/XXX5r.test:10`

## What changed and why

Six code commits on `wip/rung-checker-numeral-places`, each with its tests:

1. `73e7e6dc5b`, the leaf (R-1151, R-1334, R-1328). The numeral cases convert at an expected type that declares a coercion from the numeral type (`numeralAt`, `Misc.scala:1010`, called at `:492`, `:497`), by `buildCoercion` with its range check; out of range, the numeral stays and its place refuses it as before. `SArrayElement` and `SArrayElements` pass the expected array type's element type to their elements and rows (`:870`, `:906`, `arrayElementType` `:1017`). A negated numeral at a library type whose constant the code generator does not sign, `QQ`, takes the type's prefix minus on the coercion of the numeral as written (`CoercionOracle.scala:219`, `NumeralConversion.signedConstant` `:621`); the integer and float types keep the code generator's signed constant, so `-2147483648` at `ZZ32` is not a minus on an out-of-range 2147483648.
2. `75062cf8af`, every result position (R-963, R-1326). `STry` checks its block and catch clauses at the try's expected type (`Misc.scala:823`); `forAtomic` takes the expected type of an atomic block and an atomic or tryatomic expression (`:152`); a typecase's selector is a place that fixes no type (`:692`). A comprehension whose expected type is not itself its big operator's instance tries each of its static arguments (`Functionals.scala:686`), so `List[\RR64\]` gives `BIG <||>[\RR64\]`.
3. `5a25387c25`, one meeting rule (R-1295, R-1327, R-978, R-1325, R-1324). `numeralMeeting` (`Functionals.scala:1495`): every result a numeral, their narrowest default; else the typed results' join where each numeral converts into it; else the default where it holds each typed result; else none. `resultLeaves` (`:1586`) is the one collector of a join's results, in place of `joinNumerals` and the shape list of `numeralResult`, and adds `typecase` and `label` with its exits; `joinInto` rebuilds those two (`:1657`, `:1663`); `defaultNumeral` (`:1471`), the untyped array literal (`Misc.scala:1032`) and `preDefault`'s groups at a bare type parameter (`Functionals.scala:1777`, `:1791`) all meet by it; `mayDefault` reaches every join (`:1701`).
4. `e58a22eaf2`, R-980's and R-1316's checker halves. `NumeralConversion.infiniteDefaults` (`CoercionOracle.scala:754`), called once a component is checked beside `numberRefusals` (`impls/Decls.scala:88`), refuses each radix-point numeral still at its own type that rounds to an infinity at `RR64`. `foldedQuotientAt` (`STypeChecker.scala:579`, called at `:551`) re-checks a folded `n / d` at a declared `RR64` or `RR32` with each numeral converted where it is exact (`NumeralConversion.exactFloat`, `CoercionOracle.scala:631`), so the type's `/` rounds the exact quotient once, as the fold's own `p.0 / d` form does.
5. `0a47473db0`, a regression of step 1 found by `ant testQuick`, and three of R-340's shapes. With the leaf converting, an `if` clause's out-of-range numeral stayed a numeral, the winner's coercion (`checkSubstitutable`, no range check) took it, and `compiler_tests/NumeralJoinBeyondRange` lost two refusals (lines 10 and 12). The winner now requires each clause in its range (`Misc.scala:571`), and `outOfRangeAt` reads a typecase's clauses and a label's body and exits (`CoercionOracle.scala:707`); the test gains a `typecase` and a `label` exit. The same conversion lets the code generator compile three of R-340's shapes; their expected failures were promoted.
6. `59d9b7f1e2`, a crash of step 3 found by the interpreter's suite on the compiled path (`tests/labelExit.fss`). A typed label whose non-last inner label, refused for its value, exits to it keeps that exit's numeral unchecked, and `numeralMeeting` read its type, 'None.get'. A join with a numeral result without a type is left as it is (`Functionals.scala:1495`). Test: `compiler_tests/NestedLabelExitNonLastRefused` (`XXXNestedLabelExitNonLastRefused.test`), keyed on the base's refusal 'Non-last expression in a block has type NaturalNumeral[\1,10,7\], but it must have () type.'; its failing run, on `0a47473db0`: 'UNEXPECTED exception', 'java.util.NoSuchElementException: None.get', `Tests run: 1,  Failures: 1`.

## The runs

Every failing run below ran on the base's code (the worktree before its first build, or the old code through `old-fortress.sh`), before the fix it tests was built.

Step 1 to 4's tests, one library, `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1 ProjectFortress/one_library_tests NumeralArrayLiteralWiderElement.test ...` (8 tests), after `Expected failure:` lines for each:

    Right-hand side has type Array1[\ZZ32,0,3\], but declared type is Array1[\RR64,0,3\].
    Right-hand side has type (Array1[\ZZ32,0,2\], NaturalNumeral[\1,10,3\]), but declared type is (Array1[\RR64,0,2\], ZZ32).
    ProjectFortress/one_library_tests/OneLibraryNumeralTypecaseLabel.fss:14:13-67:2: Error trying to close method scope.
    FAIL: q: QQ = -0.5 is -1/2
    Tests run: 13,  Failures: 11,  Errors: 0

The typecase-and-label test failed in the code generator, not the checker: on the base the checker accepted its untyped typecases and labels at their numeral types and the code generator stopped. A probe of its typecase cells alone (`tmp`, `TcOnly.fss`) stopped the same way, 'Error trying to close method scope', so the cause is the numeral types the checker left (R-1324), settled before the edit. Prelude tests, `ONE_JVM=1 ... junit.sh base2 ProjectFortress/compiler_tests NumeralTypecaseSelector.test XXXRadixNumeralInfinityRefused.test`:

    The typecase clause, ZZ32, is unreachable.
    Saw failure, but did not satisfy compile_err_contains; expected
    Tests run: 3,  Failures: 3,  Errors: 0

The first `XXX` test, `XXXRadixNumeralInfinityRefused.test`, is red there (its compile passed, 'Saw wrong failure') and green after the fix (`junit.sh s4b`: 'Saw expected failure', `OK (1 test)`). The promoted R-340 tests on the old code (`old-fortress.sh ... junit .../TryCompareCoerceRungE.test LabelNumeralValueCompiled.test TypecaseBodyCoerceRungG.test`): 'Error trying to close method scope.' for each, `Tests run: 6,  Failures: 6`. `PatternMatchingc.test` on the old code: 'The typecase clause, Pattern at ...:30.10, is unreachable.', `Tests run: 1,  Failures: 1`. `XXXNumeralJoinBeyondRange.test` with its new typecase and label lines on the old code: 'Saw failure, but did not satisfy compile_err_WImatches', `Tests run: 1,  Failures: 1`.

Passing runs, on the final code (`59d9b7f1e2`), in the whole tracks after the last edit (below): `ant testOneLibrary` prints for the rung's one-library tests

    [junit]  typecheck ProjectFortress/one_library_tests/NumeralArrayLiteralWiderElement  OK (time = 38ms)
    [junit]  run ProjectFortress/one_library_tests/OneLibraryNegatedNumeralAtQQ (1059ms) Passed
    [junit]  run ProjectFortress/one_library_tests/OneLibraryNumeralTypecaseLabel (990ms) Passed
    [junit]  run ProjectFortress/one_library_tests/OneLibraryNumeralMeetingRule (969ms) Passed
    [junit]  run ProjectFortress/one_library_tests/OneLibraryFoldedQuotientAtRR64 (1196ms) Passed

with `NumeralArrayLiteralMixedElement`, `OneLibraryNumeralArrayInTuple` (typecheck) and `OneLibraryNumeralComprehension` (compile) `OK`; `ant testQuick` prints for the compiler tests

    [junit]  run ProjectFortress/compiler_tests/NumeralTypecaseSelector (709ms) Passed
    [junit]  compile ProjectFortress/compiler_tests/RadixNumeralInfinityRefused  Saw expected failure
    [junit]  compile ProjectFortress/compiler_tests/NestedLabelExitNonLastRefused  Saw expected failure
    [junit]  typecheck ProjectFortress/compiler_tests/Compiled7.PatternMatching.c.fss  OK (time = 63ms)

with `NumeralJoinBeyondRange` and `Compiled5.r` 'Saw expected failure', and `TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled` run 'Passed'.

## Where the fix belongs, and the precedent

`explorations/coordinator/map/modules-and-phases.md`, B.6 (type checking): the numeral's typing is `Misc.scala`'s literal cases and the post-hoc conversions of `STypeChecker.checkExpr` and `Functionals.scala`. The precedent for passing an expected type down is in the same file: `if`, `typecase`, `label`, `exit` and the tuple; `try`, `atomic` and the array literal were the three result positions without it, the audit's count (`numeral-places-audit-2026-12-08.md:493-514`). The precedent for a post-check refusal is `numberRefusals` (`impls/Decls.scala:86`), one site; `infiniteDefaults` sits beside it. The precedent for one rounding of a quotient is the fold's own `p.0 / d` form for an exact double operand (`compiler/desugarer/IntegerLiteralFoldingVisitor.java:238-243`).

## What the specification settles

P-173 and `literals.tex`, "Literals": a numeral converts where it stands, at the type its place fixes, else into its default, and is refused out of range or at an infinity there; a type parameter that numerals alone fix takes the narrowest default. `basic/inference.tex`'s whole-type rule gives the meeting of typed values and numerals at one type. `aggregate.tex`, "Array Expressions", with P-173's sentence on an array literal at a declared array type. The revision box of "Literals" gives the folded constant's one rounding at a declared float type.

## Programs run old against new

- `tmp/rung-checker-numeral-places/probe/FqProbe.fss`, `a: RR64 = 7/2` under the prelude, old code: prints `3.5`; so the folded quotient's defect is the one library's, where `/` on integers answers a `QQ`.
- `CompA.fss`, `CompB.fss` (new code only): `c1: List[\ZZ32\] = <| j | j <- 0#2 |>` and `c0: List[\RR64\] = <| 1.0 | j <- 0#2 |>` die compiled with 'CastError' in `CovariantCollection`'s `cast`, R-1352, independent of numerals.

## The stages and the checker's time

Machine: 4 CPUs, Intel Xeon @ 2.30GHz, OpenJDK 25, `FORTRESS_THREADS=1`, other rungs' agents running beside it.

- Count stage, timed in one session: `base` on the base build 79.1 s (load 1.31 at start), `change` on `e58a22eaf2` 78.4 s, `0a47473db0` 74.6 s, and the final tree `59d9b7f1e2` 90.8 s, the last at a load of 3.60 at start beside other rungs' builds; a smoke test, no difference of several times. The three tables are equal (`diff` prints nothing), `#total 0`, `#locations 0`, `#crash none`, and equal to the last gate's `explorations/compile-ladder/climb-batch-39/gate/checker-count.txt`. The `run.txt` files of `base`, `change`, `0a47473db0` and `59d9b7f1e2` are equal once each tree's path is replaced by `TREE` (`diff` prints nothing, 34 lines each).
- Second pass: a JFR profile of the count stage on `e58a22eaf2` (4,564 execution samples). Top frames: `Walker.walkCases7$` 331, `walkCases5` 186, `walkCases4` 185, `BoxesRunTime.equals2` 167, `walkCases2` 146, `walkCases6` 144, `Statics.anyHash` 127. The rung's members appear in few samples, inclusive: `defaultNumeral` 11, `preDefault` 3, `numeralAt` 2, `numeralResult` 2, `reductionApplication` 1, `infiniteDefaults` 0 (`buildCoercion`, the existing conversion, 97). No gain to take; no code changed, so `change`'s results stand for `pass`.
- Distance stage on `59d9b7f1e2`, the final tree: `#total 0`, `#crash none`; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-39/gate/distance.txt <final>` prints `DISTANCE SAME   0`; `dist-post/errors.tsv` holds no site, as the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` holds none. Earlier runs on `e58a22eaf2` and `0a47473db0`, before steps 5 and 6, gave the same.

## Whole suites

On the final code, `59d9b7f1e2`, after the last edit: `ant testQuick` 'BUILD SUCCESSFUL', 13 minutes 30 seconds, `Tests run: 2026, Failures: 0` (compiler), `86, Failures: 0` (library), `263, Failures: 0` (othercompiler); `ant testOneLibrary` 'BUILD SUCCESSFUL', 4 minutes 42 seconds, `Tests run: 127, Failures: 0`. An earlier `ant testQuick` on `e58a22eaf2` failed 4: the three R-340 expected failures that the change fixed and `NumeralJoinBeyondRange`'s lost refusals, which steps 5 settled; one on `0a47473db0` passed, 2025 compiler tests.

## The interpreter's suite on the compiled path

`explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-checker-numeral-places/suite-list.tsv - .../suite .../suite-out`, on `0a47473db0`, over the three programs of `ProjectFortress/tests/` that the list does not hold and that write a `typecase` of a numeral, a `label` exit with a numeral, a negated numeral at `QQ` or a folded quotient at a float type, without a list comprehension (R-1352): `tests/labelExit.fss`, `tests/newlineTest.fss`, `tests/typecaseTest.fss`, each under both libraries. None passes; nothing is added to `explorations/compile-ladder/gate/suite-compiled.tsv`:

    tests/labelExit.fss	one	listed	FAIL	compile exit 1: Exception in thread "main" java.util.NoSuchElementException: None.get
    tests/newlineTest.fss	one	listed	FAIL	compile exit 255: File newlineTest.fss has 1 error.
    tests/typecaseTest.fss	prelude	listed	FAIL	compile exit 255: File typecaseTest.fss has 7 errors.

The `labelExit` crash is step 6's, fixed after this run; on `59d9b7f1e2` its compile under the prelude gives the base's refusals exactly (the sorted messages' checksums equal). Under the prelude, old code against new: `typecaseTest.fss` loses one refusal, 'The typecase clause, ZZ32, is unreachable.' at line 45, the `w:ZZ32` clause of `typecase 5 of`, whose selector is a numeral (R-963), 8 errors to 7; its refusals at lines 23, 24 and 44, of clauses that the selector's default excludes, stay, their spans now ending in `CompilerBuiltin.fsi` (NEW-N-1); `newlineTest.fss` loses 'The typecase clause, (ZZ32, RR64), is unreachable.' at line 19, 2 errors to 1. The rest of each stays: other rows' refusals.

## Sentences of the specification made false

- `Specification/appendices/changes.tex:5696-5699`: "the compiled path keeps a numeral's own type, \EXP{\TYP{NaturalNumeral}\llbracket{}n,r,v\rrbracket}, at the selector of a \KWD{typecase} (row~963)". False now: the compiled path gives a typecase's numeral selector its default. The words that make it true: drop the clause. It is the one line that `grep -rn '~1151\b\|...\|~1316\b' Specification --include=*.tex` prints.
- No other sentence: `literals.tex:226-227` and `changes.tex:5634-5640` state the rule, which the compiled path now builds for these places.

## Points to report

- Each row's fix as made: R-1151, R-1334 (`Misc.numeralAt`, `SArrayElement`, `SArrayElements`), R-1328 (`CoercionOracle.buildNonTuple`, `NumeralConversion.signedConstant`), R-963 (`Misc`, `STypecase`), R-1326 (`Functionals.reductionApplication`), R-1295, R-1327, R-978, R-1325, R-1324 (`Functionals.numeralMeeting`, `resultLeaves`, `joinInto`, `defaultNumeral`, `preDefault`, `mayDefault`; `Misc.numeralsAtDefault`), R-980 (`NumeralConversion.infiniteDefaults`, `Decls.checkDecls`), R-1316 (`STypeChecker.foldedQuotientAt`, `NumeralConversion.exactFloat`); the range guard (`Misc`, `SIf`; `NumeralConversion.outOfRangeAt`).
- Tests failing on the base and passing after: those of "The runs". Expected failures promoted: `one_library_tests/XXXNumeralArrayLiteralWiderElement` to `NumeralArrayLiteralWiderElement`, `XXXNumeralArrayLiteralMixedElement` to `NumeralArrayLiteralMixedElement`, `compiler_tests/XXXNumeralTypecaseSelector` to `NumeralTypecaseSelector`, and of R-340 `XXXTypecaseBodyCoerceRungG`, `XXXTryCompareCoerceRungE`, `XXXLabelNumeralValueCompiled` to their plain names.
- Lines of team tests whose pinned message changed: `compiler_tests/XXX5r.test:16` and `:18`, before `${STATIC_TESTS_DIR}/Compiled5.r.fss:16:3-Compiler internal generated.:0:0:` (and `17:3`), after `${STATIC_TESTS_DIR}/Compiled5.r.fss:16:3-${FORTRESS_AUTOHOME}/ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:210:16:` (and `17:3`); the two messages and the count of errors kept. `compiler_tests/XXXPatternMatchingc.test` became `PatternMatchingc.test`: before, `compile` with `compile_err_equals` of 'The typecase clause, Pattern at ...:30.10, is unreachable.' and 'This typecase clause is unreachable: ZZ32 excludes the type of a field of the selector.'; after, `typecheck` with `typecheck_out_equals=` (empty): by P-173 the selector `(3, 4)` is `(ZZ32, ZZ32)` and the clause `(x, y: ZZ32)` is reachable, and its compile stops at R-964's wall, which `XXXTypecasePatternUntypedBinder` records.
- Programs of the compiled tracks that the checker now accepts or refuses, besides the rung's tests: `Compiled7.PatternMatching.c.fss` now accepted (above); of the interpreter's suite, `tests/typecaseTest.fss` and `tests/newlineTest.fss` lose their numeral selectors' unreachable refusals and keep others (section above); `TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled` now compile and run; `NumeralJoinBeyondRange` refuses as before, plus its two new lines. No program of the library: the count's and the distance's tables and `run.txt` are unchanged.
- The two stages' tables on `59d9b7f1e2`: unchanged against the gate's; the checker's time, base 79.1 s, final 90.8 s under a higher load.
- The specification's sentence made false: `changes.tex:5696-5699`, above.
- Files edited beyond those named: `impls/Decls.scala` (one call, `:88`), and the team tests and R-340's tests above.
- Open rows citing a file edited, beyond the section's, and why each stays (P-180; fork X3): rows of other rules or areas, none in this section: `Misc.scala`: R-26, R-392, R-1239, R-1071, R-82, R-604, R-1294, R-1297, and R-1350 (run 4's rung C, as the section says); `Functionals.scala`: R-470, R-506, R-507, R-756, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-1009, R-1286, R-1292, R-579, R-480, R-482, R-1298 (the checker's overloading, inference and reductions), R-1017 (P-46's other rule, the audit's), R-446 (runtime), R-705, R-1296, R-1008, R-1085 (walk's, rung W's); `STypeChecker.scala`: R-392; `CoercionOracle.scala`: R-1131 (another component's coercion); `Decls.scala`: R-773, R-1010, R-781. R-340, the code generator's, is narrowed (record.md).

## Decisions

1. The leaf converts only where the expected type is no numeral type and the numeral's type is no subtype of it; at `Any`, `Object`, `Number` or a type variable the numeral stays and the existing default applies (`defaultAtUnfixed`). Ways not taken: converting into the default at every place without a coercion at the leaf, which would retype numerals the call's ranking reads (F-408) before a declaration is chosen; arguments are checked without an expected type, so the leaf reaches none of them. Evidence: the count's `run.txt` unchanged.
2. A negated numeral takes the prefix minus only at a library type whose constant the code generator does not sign (`QQ`). Way not taken: the prefix minus at every library type, the audit's words, which would make `-2147483648` at `ZZ32` a minus on an out-of-range 2147483648 (`CodeGen.forIntLiteralExpr` signs the JVM constant itself, `compiler/codegen/CodeGen.java:5131-5165`).
3. One meeting function, `numeralMeeting`, with one leaf collector, `resultLeaves`, used by `defaultNumeral`, the array literal and `preDefault`; `joinInto` stays as the step that rebuilds a join at the met type, and as the post-hoc conversion of an argument's join at its parameter type, which arguments need because they are checked before their declaration is chosen; `tupleJoin`, `defaultAtUnfixed`, `defaultFits` and `defaultReceiver` stay as callers. Way not taken: deleting all six functions of the audit's list for one, which would move the arguments' conversion into the overload resolution, a larger change than the rows need (fork X3). The meeting's fallback, a union of the typed values with the numerals at their default, is not built: no row's case needs it and it would retype the library's mixed joins.
4. The comprehension's instance by its expected type's static arguments, each tried and accepted only where the whole call is accepted and fits the expected type. Way not taken: unifying the big operator's declared result with the expected type, which the reduction's desugared form (`__bigOperator(BIG OP(), clauses)`) does not expose.
5. R-980's refusal as a pass over the checked component, beside `numberRefusals`, not inside `defaultNumeral`, which also runs in trial checks (`defaultFits` in overload resolution), where a refusal must not be signalled.
6. R-1316 by `/` at the float type on exactly converted operands (53 or 24 bits), the fold's own form for a radix-point constant. Way not taken: a decimal numeral of the quotient, which exists only where the denominator divides a power of ten.
7. The array-literal tests keep `typecheck`, and the comprehension's test compiles only (deviation line). Way not taken: `compile_exception_contains` on the code generator's 'Can't compile ArrayElements', which would tie the checker's test to R-1245's wall.
8. `PatternMatchingc.test` asserts the checker's acceptance with `typecheck`. Way not taken: `compile_exception_contains=typcase match failure!` on the team's component, which the harness counts as an unexpected exception since the component's name holds no `XXX`.
9. The quick loop between builds restored the filled caches folders from a copy, stamped as the new build, so that a compiled test needed no library order; every passing run cited above ran with the caches filled fresh on the final build (testQuick, testOneLibrary and the junit run of "Passing runs").

## Defects and their homes

- R-1151, R-1334, R-1328, R-963, R-1326, R-1295, R-1327, R-1324, R-978, R-1325: home 1, repaired, each by the test named in record.md.
- R-980 and R-1316, the checker's halves: home 1; walk's halves stay with rung W (record.md's new lines).
- R-340's three shapes: home 1, their tests promoted; its other shapes stay (record.md's new line).
- The unreachable clause's span that ends in `CompilerBuiltin.fsi`: home 3, `XXX5r.test` asserting today's span and NEW-N-1; no rule gives a span.
- A mixed join that the meeting rule does not meet, as `if c then k else 2.5 end` for `k: ZZ32`, keeps a union with a numeral type, also at the base: home 2, `compiler_tests/XXXTypecaseSelectorNumeralBesideValue.test` and NEW-N-2 (record.md), measured by the skeptic (SKEPTIC.md).
- A folded quotient at a parameter of `RR64`, as `f(7/2)`, and one whose operand is wider than 53 bits, as `9007199254740993/2` at `RR64`, are refused: home 2, `one_library_tests/XXXOneLibraryFoldedQuotientBeyondBinding.test` and NEW-N-3 (record.md), measured by the skeptic (SKEPTIC.md).
- A division by a zero numeral at a declared float type, `a: RR64 = 1/0` and `b: RR32 = 1/0.0`, bound an infinity after step 4, where the base and walk refuse it: home 1, the skeptic's fix `ec72a130e1`, `one_library_tests/OneLibraryDivisionByZeroAtFloatRefused`.
- A numeral out of range in an `atomic` or `tryatomic` expression at a typed place, as `viaAtomic(): NN32 = atomic 4294967296`, was not refused, and the compiled run died with a `VerifyError` (also at the base): home 1, the skeptic's fix `1865a4c1fc`, `compiler_tests/NumeralJoinBeyondRange`'s `viaAtomic`.
- R-1352, a compiled list comprehension's run: home of its own row, met by `CompB.fss`.
