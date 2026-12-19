<!-- The record-landing workflow's evidence of the gap ledger: each row that 2350a5d51..2e2334a29 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- noted: 19, 322, 340, 363, 429, 604, 701, 747, 1000, 1277, 1308, 1482, 1553
- rewritten: 73, 330, 343, 514, 661, 1130, 1513, 1519
- closed as FIXED: 348, 797, 1309, 1473, 1491, 1494, 1508, 1550
- opened: 1556, 1557, 1558, 1559, 1560, 1561, 1562, 1563, 1564

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 19, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: FIXED. Class: implementation gap (walk).
- Claim: under walk, coercion declarations parse and are then ignored; the compiled checker applies them, so that half of the claim never held
- Reproducer: `ProjectFortress/tests/CoercionCallRungC.fss`
- Notes now: fixed `b628871a2`; walk converts at a parameter, at an overloaded call and at a typed binding or assignment (`ProjectFortress/tests/CoercionCallRungC.fss` and five more); its open sites are R-387, R-395 and R-513, and its choice by the run-time value is P-59's limit (`XXXCoercionStaticRungC`). The compiled checker applies coercion declarations through `CoercionOracle`, wired by the team (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:159`, `:483`; `impls/Functionals.scala:386`), gated by `compiler_tests/CoercionGenericFnCompiledRungC` and `one_library_tests/InferCoercionShapes`; full text: history, R-19
- The notes gained: `one_library_tests/InferCoercionShapes`;; they lost: `InferCoercionShapes`;

## Row 73, rewritten (reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: library gap vs spec (prelude).
- Claim: G3 — no `exp` / `log`
- Reproducer: `ProjectFortress/one_library_tests/XXXRR64FunctionsRungF.test`
- Notes now: fixed b70ed4590 (climb batch 1, rung F); its test now runs under the one library, an expected failure at `round` (R-1000), so its `exp` and `log` asserts wait for that fix; full text: history, R-73
- The notes gained: its test now runs under the one library, an expected failure at `round` (R-1000), so its `exp` and `log` asserts wait for that fix;

## Row 322, noted

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: an `atomic do … end` block, a `try … catch` or a `label` block as a call's argument after the first, where the arguments run in order, produces a class that fails verification on the compiled path: `VerifyError`, the stack's size at a branch target
- Reproducer: `ProjectFortress/compiler_tests/XXXAtomicBlockLaterArgument.test`
- Notes now: siblings: R-526. `CodeGen.forAtomicBlock`, `forTry` and `forLabel` branch from a handler, which clears the operand stack, to a label reached with the earlier arguments on it, so each is right only on an empty stack. `two(k, atomic do … end)`, `two(k, try boomVal(k) catch e Boom => e.code end)` and `two(k, label out … end out)` fail when the class loads; the test's `bump`, `caught` and `left`. Not met in an arm of a `do … also`, nor in an argument that forks, which runs in a task on an empty stack (`compiler_tests/AtomicEndsArmCompiled`, `one_library_tests/TryInArmRungG`). Walk is right. Workaround: bind the block's value in a statement of its own. full text: history, R-322
- The notes gained: `one_library_tests/TryInArmRungG`).; they lost: `TryInArmRungG`).

## Row 330, rewritten (reproducer)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: the float types' `floor` and `ceiling` return a float where the specification returns an integer, and the brackets `⌊x⌋` and `⌈x⌉` are a `ZZ64` under walk and an `RR64` compiled
- Reproducer: `ProjectFortress/one_library_tests/XXXRR64FunctionsRungF.fss:75-82`

## Row 340, noted

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a `typecase` tuple clause spread into a call, and the other shapes below, crash the code generator where two paths reach a coercion at unlike stacks: 'Error trying to close method scope'
- Reproducer: `ProjectFortress/compiler_tests/XXXTupleClauseSpreadRungG.test`
- Notes now: siblings: R-498, R-526. ASM's `Frame.merge` fails. Shapes, measured before the checker converted a numeral at the expected type where it stands, not run since: an `if` argument coerced to an overloaded method's parameter; a size read in a clause; a numeral-valued `try` operand (R-526); a `ZZ32` function's `try` body with a numeral `catch` value. A `typecase` body, a `try` compared with a numeral and a `label` joining a numeral with a `ZZ32` compile and run (`compiler_tests/TypecaseBodyCoerceRungG`, `one_library_tests/TryCompareCoerceRungE`, `compiler_tests/LabelNumeralValueCompiled`). Workaround: `do … end` around it. full text: history, R-340
- The notes gained: `one_library_tests/TryCompareCoerceRungE`, `compiler_tests/LabelNumeralValueCompiled`).; they lost: `TryCompareCoerceRungE`, `LabelNumeralValueCompiled`).

## Row 343, rewritten (reproducer, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: **under walk, a top-level variable exported through an api is undefined when the implicitly imported library declares its name too** (`shared`), and neither path reports the static error of two declarations of one name in one namespace
- Reproducer: `ProjectFortress/one_library_tests/XXXExportVarRungX.test`
- Notes now: Walk: `undefined variable [shared]`, against the library's function `shared` (`Library/FortressLibrary.fsi:45`). `BuildApiEnvironment.forVarDecl` (`interpreter/evaluator/BuildApiEnvironment.java:118-140`) binds it only where `getValueRaw` finds a value (`:135`). Compiled under the one library too: the reproducer links `compiler_tests/ExportVarRungX` in place, 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`); the prelude has no `shared`, and the program passes there. The static error belongs in the checker. Workaround: a free name. full text: history, R-343
- The notes gained: the one library too: the reproducer links `compiler_tests/ExportVarRungX` in place, 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`); the prelude has no `shared`, and the program passes there. The static error belongs in the checker. Workaround: a free name.; they lost: `FORTRESS_LIBRARY=one` too: `compiler_tests/ExportVarRungX`, 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`), at e795b7e487 (plan-41/probes/prelude-harvest, section 3.2); the prelude has no `shared`. The static error belongs in the checker. Workaround: a free name. Probes `explorations/compile-ladder/rung-export-var/probes/skeptic/SkKw*.fss`, in the parent of `ab067d9b6`.

## Row 348, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (prelude).
- Claim: the compiler prelude inverts the specification's wraparound and saturating spellings on its four fixed-size integer types: `BOXPLUS`, `BOXMINUS`, …
- Claim at the base: the compiler prelude inverts the specification's wraparound and saturating spellings on its four fixed-size integer types: `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXCROSS` wrap, `DOTPLUS`, `DOTMINUS` and `DOTCROSS` saturate, and it declares no `DOTTIMES`
- Reproducer: `ProjectFortress/compiler_tests/BoxDotSpellingsRungW.test`
- Notes now: fixed `6fbe7d22d`; with BoxDotSpellingsRungWLink.test, the promoted XXXBoxDotSpellingsRungW; the eleven programs' lines respelled once; full text: history, R-348
- The notes gained: fixed `6fbe7d22d`; with BoxDotSpellingsRungWLink.test, the promoted XXXBoxDotSpellingsRungW; the eleven programs' lines respelled once;; they lost: siblings: R-700, R-797. At de6d905f5, `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:587-599` (`ZZ64`), `:672-684` (`ZZ32`), `:766-778` (`NN32`) and `:832-844` (`NN64`) bind `BOX` to the `Wrapping` helpers and `DOT` to the `Saturating` ones; the `NN32` maximum `BOXPLUS 1` is 0 and `DOTPLUS 1` is 4294967295. Walk's half is fixed: the one library's ∔, ∸ and ⨰ wrap (`ProjectFortress/tests/Wra...

## Row 363, noted

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED. Class: implementation gap (prelude).
- Claim: **`asDebugString` of an object with no `asString` of its own differs between the paths**: walk prints `a Box: Box`, the compiled path `Box`
- Reproducer: none
- Notes now: Walk's `asDebugString` is article + `ilkName` + `": "` + `asString` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:42-47`); the compiled `Object`'s is `self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:357`), the article body commented out, lacking a compiled `ilkName`. `ProjectFortress/not_working_library_tests/Comparison1.fss:33-36` asserts `U.asDebugString = "Unordered"`, which the article form changes. POSITIONS, "What an object with no `asString` prints": the debug marker lives in `asDebugString`. probe and The team's `one_library_tests/ComparisonTest1.fss:33-36` asserts the prelude's form; the one library's: `a Unordered: Unordered`. full text: history, R-363
- The notes gained: The team's `one_library_tests/ComparisonTest1.fss:33-36` asserts the prelude's form; the one library's: `a Unordered: Unordered`.

## Row 429, noted

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: the one library declares no unary ∔ (`DOTPLUS`), which the specification lists on `ZZ`, nor unary `+` or ⊞ beside it
- Reproducer: none
- Notes now: siblings: R-348, R-797. At 5223f1dce1, `grep -rn -E 'opr (\+\|DOTPLUS\|BOXPLUS\|∔\|⊞) ?\(self ?\)' --exclude-dir=incomplete Library/ ProjectFortress/LibraryBuiltin/` prints nothing; only the unloaded draft `Library/incomplete/basic/Fortress.Number.fsi:109-111` declares them. `Library/FortressLibrary.fsi` declares on `ZZ32` unary `DOTMINUS` and `BOXMINUS` and binary `DOTPLUS` and `BOXPLUS` (`:623-628`). The specification: unary +, ⊞ and ∔ each return their argument (`Specification/basic-lib/basic-integers.tex:417-424`). The curator's decision names the binary wrapping and saturating operators only, so the unary forms wait for a decision. full text: history, R-429
- The notes gained: 5223f1dce1, `grep -rn -E 'opr (\+\|DOTPLUS\|BOXPLUS\|∔\|⊞) ?\(self ?\)' --exclude-dir=incomplete Library/ ProjectFortress/LibraryBuiltin/` prints nothing; only the unloaded draft `Library/incomplete/basic/Fortress.Number.fsi:109-111` declares them. `Library/FortressLibrary.fsi` declares on `ZZ32` unary `DOTMINUS` and `BOXMINUS` and binary `DOTPLUS` and `BOXPLUS` (`:623-628`). The specification: unary +, ⊞ and ∔ each return their argument (`Specification/basic-lib/basic-integers.tex:417-424`). The curator's decision names the binary wrapping and saturating operators only, so the unary forms wait for a decision.; they lost: de6d905f5, `grep -rn -E 'opr (\+\|DOTPLUS\|BOXPLUS\|∔\|⊞) ?\(self ?\)' --exclude-dir=incomplete Library/ ProjectFortress/LibraryBuiltin/` prints nothing; only the unloaded draft `Library/incomplete/basic/Fortress.Number.fsi:109-111` declares them. `Library/FortressLibrary.fsi` declares unary `DOTMINUS` and binary `DOTPLUS` only (`:561-563` on `ZZ32`). The specification: unary +, ⊞ and ∔ each re...

## Row 514, rewritten (reproducer, notes)

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (prelude).
- Claim: the compiled path has no strided range: `seq(0:10:3)` is refused by the checker, "(ZZ32, ZZ32)->Range is not applicable to an argument of type (Range, NaturalNumeral[\1,10,3\])", while walk runs it (4 elements)
- Reproducer: none
- Notes now: siblings: R-661, R-71, R-74, R-314. The compiler library declares `opr :(lo:ZZ32, hi:ZZ32)` and `opr #(lo:ZZ32, sz:ZZ32)` only (`Library/CompilerLibrary.fsi:171-172`, at c124c6b65), so `0:10:3` parses as `(0:10):3`; a `nat` stride the same. The one library declares the strided `:` at `Range[\ZZ32\]`, which is no generator, so the checker refuses `seq(a:b:c)` against it too (R-661). No gated test pins this text since `XXXStridedRangeRungT` moved to `one_library_tests/` (R-661's); `fortress compile` of it there under the prelude prints it, rc 255. Workaround: a `#` or `:` range and a stride computed in the body. full text: history, R-514
- The notes gained: a `nat` stride the same. The one library declares the strided `:` at `Range[\ZZ32\]`, which is no generator, so the checker refuses `seq(a:b:c)` against it too (R-661). No gated test pins this text since `XXXStridedRangeRungT` moved to `one_library_tests/` (R-661's); `fortress compile` of it there under the prelude prints it, rc 255.; they lost: with a `nat` stride `0:10:n` the same. The one library declares the strided `:` at `Range[\ZZ32\]`, which is no generator, so the checker refuses `seq(a:b:c)` against it too (R-661). The test is a `compile` `.test` pinned by `compile_err_contains`.

## Row 604, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker's varargs: under the compiled library, which declares no `ImmutableArray`, every use of a varargs parameter, in a body, a contract or a function expression, is refused
- Reproducer: `ProjectFortress/compiler_tests/XXXVarargsBodyIterates.test`
- Notes now: siblings: R-314. 'The varargs parameter rest is used, whose type ImmutableArray[\ZZ32,ZZ32\] the libraries do not declare.', the `VarRef` rule (`scala_src/typechecker/impls/Misc.scala:629-640` at c124c6b65); it is bound at `ImmutableArray[\T, ZZ32\]` of the library in use (`staticenv/STypeEnv.scala:191-193`). A call with no varargs argument passes (`VarargsNoTrailingArgument`), as do the one library's `assert` calls with five and six (`Library/String.fss:446-447`, `:486`). Also `XXXVarargsParamNotItsElement` and `XXXVarargsFunctionExpressionUse`; all three go red at the switch-over, whose library declares `ImmutableArray`. Its contract case's test is R-701's now. full text: history, R-604
- The notes gained: `XXXVarargsParamNotItsElement` and `XXXVarargsFunctionExpressionUse`; all three go red at the switch-over, whose library declares `ImmutableArray`. Its contract case's test is R-701's now.; they lost: `XXXVarargsParamNotItsElement`, `XXXVarargsContractUse`, `XXXVarargsFunctionExpressionUse`; all four go red at the switch-over, whose library declares `ImmutableArray`.

## Row 661, rewritten (reproducer, notes)

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: against the one library a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator and has no size, so the compiled checker refuses `seq(a:b:c)`, a `for` or a reduction over it, and `\|a:b:c\|`, where walk runs each
- Reproducer: `ProjectFortress/one_library_tests/XXXStridedRangeRungT.fss`
- Notes now: siblings: R-514. `opr :[\I\](r: Range[\I\], stride:I): Range[\I\]` (`Library/FortressLibrary.fsi:2421` at c124c6b65), under the team's comment that a `FullRange` form "doesn't obey the subtyping rule"; `Range` extends no `Generator` (`:2189`), while walk builds a strided full range, which `RangeInternals` gives `seq`. The reproducer compiles `seq(0:10:3)`, 'Could not check call to function seq'. Step 7 at de505ec51f: 'Could not check call to function seq', 'No such method Range[\ZZ32\].loop.' (`tests/StridedGrainWalk.fss:10`), 'Could not check call to operator \|_\|' (`tests/StridedSpanWalk.fss:10`). Workaround, for stride -1: `seq((0 # n).reverse)`.
- The notes gained: The reproducer compiles `seq(0:10:3)`, 'Could not check call to function seq'.; they lost: Measured at `SUFFIX_SUM`, now written over `seq((0 # (\|x\| - 1)).reverse)` (`Library/FortressLibrary.fss:4944`).

## Row 701, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator refuses a function or method declaration with a contract (`requires`, `ensures`, `invariant`): `forFnDecl` stops with "Don't know how to compile this kind of FnDecl"; walk runs the contract, and a broken `requires` raises `CallerViolation`
- Reproducer: `ProjectFortress/compiler_tests/XXXFunctionContractCodeGeneration.test`
- Notes now: siblings: R-304, R-352, R-650, R-781, R-867. Guard: `header.getContract().isNone()` in `forFnDecl` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:3023` at c124c6b65); the object and trait guards hold the same condition (`:4384`, `:5303`), which no program reaches, as the disambiguator drops a trait's or object's contract (R-781). A `where` clause in a declaration's own header compiles, its constraints enforced by the checker only (`WhereBound*Compiled`); a `where`-clause variable's call dies (R-867). Also `one_library_tests/XXXVarargsContractUse`, a contract over a varargs parameter.
- The notes gained: `where` clause in a declaration's own header compiles, its constraints enforced by the checker only (`WhereBound*Compiled`); a `where`-clause variable's call dies (R-867). Also `one_library_tests/XXXVarargsContractUse`, a contract over a varargs parameter.; they lost: declaration whose own header carries a `where` clause compiles, and nothing is emitted for its constraints, which only the checker enforces (`compiler_tests/WhereBound*Compiled`, `ComprisesWhereFunctionalMethodCompiled`); a `where`-clause variable's call dies (R-867).

## Row 747, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-BOUNDED. Class: implementation gap (checker).
- Claim: the compiled checker types `fail`'s result-only `T` at its bound `Any` in a branch of an `if` with a generator clause, in a block as inside a reduction's body: `if r <- a then fail("…") end` for `a = Nothing[\ZZ32\]` is refused, 'Could not check call to function __cond'
- Reproducer: `explorations/perf-probes/integer-power/REPORT.md`
- Notes now: siblings: 560, 642, 438. Against the one library: `tests/maybeTest.fss:21`, 'not applicable to an argument of type (Nothing[\ZZ32\], ZZ32->Any)'; `:22`, `:24`, an `else fail("…")`, 'Non-last expression in a block has type Any'; `:36`, a `for` over a `Nothing` whose body ends in `fail("" \|\| x)`, 'ZZ32->()->() is not applicable to any type of the form _->_' (9ba7585988); so too `tests/emptyLoop.fss`'s six `for` loops, held in place by `one_library_tests/XXXOneLibraryEmptyLoop.test`. Which context drops the expected type is not traced. Against the prelude `if d <- e` is refused first (R-463). Workaround: `fail[\T\]`. Also `tests/naturalsTest.fss:36`, its copy. full text: history, row 747
- The notes gained: (9ba7585988); so too `tests/emptyLoop.fss`'s six `for` loops, held in place by `one_library_tests/XXXOneLibraryEmptyLoop.test`.; they lost: (9ba7585988). `strToInt` writes `fail[\ZZ32\]` (`Library/FortressLibrary.fss:4597`, at c124c6b65).

## Row 797, closed as FIXED

- Section: 6. Integer arithmetic. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (library).
- Claim: the one library declares none of the specification's saturating operators on the fixed-size integers: ⊞ (`BOXPLUS`), ⊟ (`BOXMINUS`), ⊡ (`BOXDOT`) and …
- Claim at the base: the one library declares none of the specification's saturating operators on the fixed-size integers: ⊞ (`BOXPLUS`), ⊟ (`BOXMINUS`), ⊡ (`BOXDOT`) and ⊠ (`BOXTIMES`)
- Reproducer: `ProjectFortress/tests/SaturatingOperatorsWalk.fss`
- Notes now: fixed `6fbe7d22d`; full text: history, R-797
- The notes gained: fixed `6fbe7d22d`; full text: history, R-797; they lost: siblings: R-348, R-429. At d4d454f9d, `grep -c -E 'BOXPLUS\|BOXMINUS\|BOXDOT\|BOXTIMES' Library/FortressLibrary.fsi Library/FortressLibrary.fss ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` prints 0 for each; Outside the compiler prelude (R-348), `BOXPLUS` stands in `Library/Pairs.fss`, on its own run ranges, and in the unloaded draft `Li...

## Row 1000, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-BOUNDED. Class: library bug (library).
- Claim: the one library's `RR64` declares `round(self): ZZ64` once, in its component and not in its api, so the compiled checker refuses `round` of an `RR64` and of a radix-point numeral; its helper answers `long`, and P-68 asks `ZZ` for a float's `round`, which is R-330's
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRoundNumeral.test`
- Notes now: siblings: R-330, R-439, R-579. `Library/FortressLibrary.fss:548`, at 046c410c43, binds `simpleDoubleArith.doubleRound`; the api's `RR64` (`Library/FortressLibrary.fsi:292-387`) declares no `round`, where `RR32`'s api does (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:114`). So for `round(3.5)` only `QQ`'s and `RR32`'s apply: "Ambiguous coercion in call to function round: ... QQ->ZZ; RR32->ZZ64." (the reproducer; walk runs it). Also `one_library_tests/XXXRR64FunctionsRungF`, its link stopped at six `round` calls (`:87-92`). Under walk `round(2.5).ilkName` prints `ZZ64`; `tests/RoundHalfEvenRungR.fss` asserts walk's values. full text: history, R-1000
- The notes gained: `one_library_tests/XXXRR64FunctionsRungF`, its link stopped at six `round` calls (`:87-92`).; they lost: at climb batch 36b's step 7: tests/NativeHelperFamilyFloatWalk.fss:251 (an `RR64`'s `round`), tests/NumeralTypesWalk.fss:74.

## Row 1130, rewritten (reproducer)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: FIXED. Class: implementation gap (codegen).
- Claim: a compiled call between a generic and a plain declaration depends on the state of the caches: from caches that hold no analyzed entry of the api …
- Reproducer: `ProjectFortress/tests/DispatchArgumentShape.fss`

## Row 1277, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker counts no declaration whose parameter at a numeral has a trait type that the numeral's default extends, as `AnyIntegral`, so a call that another reaches by coercion is 'Ambiguous coercion': `widen(1) LSHIFT 40` between `(ZZ64, ZZ64)` and `(ZZ, ZZ32)`
- Reproducer: `ProjectFortress/tests/FlatTowerRungF.fss`
- Notes now: siblings: R-579. `ZZ64` declares `opr LSHIFT(self,b:AnyIntegral):ZZ64` (`Library/FortressLibrary.fsi:705`), which `40` takes at its default `ZZ32` (P-173), and P-46 lets the numeral reach `LSHIFT(self,b:ZZ64)`. A program's own `k(a:W,b:ZZ64)`, `k(a:W,b:AnyIntegral)` beside `k(a:V,b:ZZ32)`, `V` with `coerce(w:W)`: `fortress typecheck` under the one library at 9262c7c41, 'Ambiguous coercion in call to function k: ... (W, ZZ64)->ZZ32; (V, ZZ32)->ZZ32.'; walk runs `k(W, ZZ64)`. Without `V`'s declaration it compiles. Step 7: :132. Not traced in the checker. Under the one library: `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test`, which compiles the step 7 program in place.
- The notes gained: Under the one library: `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test`, which compiles the step 7 program in place.

## Row 1308, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a call whose chosen declaration has a varargs parameter never runs another component's more specific plain declaration: `f(o)` at `o: Object = 3`, with one api's `f(xs: Object...)` and another's `f(x: ZZ32)`, runs the varargs body
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryCrossComponentVarargsReach.test
- Notes now: siblings: 1141, 1086, 1228. The checker keeps the applicable set where one has a varargs parameter (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1234-1240` at b3d243863a): a caller's overload method groups its arms by parameter count (`CodeGen.for_RewriteFnOverloadDecl`), and with a varargs arm its class failed verification, 'VerifyError: Operand stack underflow'. Walk runs `f(x: ZZ32)`, in one component (`tests/VarargsExpansionDispatch.fss`) and across the two apis.
- The notes gained: runs `f(x: ZZ32)`, in one component (`tests/VarargsExpansionDispatch.fss`) and across the two apis.; they lost: prints 'varargs' too, a defect of its own (`tests/XXXVarargsBesidePlainWalk.fss`).

## Row 1309, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a call at a `ZZ32` runs `f(xs: Object...)` beside `f(x: ZZ32)`, though `f(x: ZZ32)` is more specific than the varargs declaration expanded …
- Claim at the base: under walk a call at a `ZZ32` runs `f(xs: Object...)` beside `f(x: ZZ32)`, though `f(x: ZZ32)` is more specific than the varargs declaration expanded at one argument: `f(n)` at `n: ZZ32 = 3` prints 'varargs'
- Reproducer: `ProjectFortress/tests/VarargsExpansionDispatch.fss`
- Notes now: fixed `ca0ddd1fc`; the promoted XXXVarargsBesidePlainWalk; full text: history, R-1309
- The notes gained: fixed `ca0ddd1fc`; the promoted XXXVarargsBesidePlainWalk; full text: history, R-1309; they lost: The same with the two declarations in two apis, at `f(o)` for `o: Object = 3`. The compiled path, against the one library, prints 'ZZ32' with both declarations in one component. Run 2026-12-08 under the walk of bec5d583c4 and of rung D's head, which does not change walk.

## Row 1473, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (library).
- Claim: the one library names the product order's meet of two comparisons only `SYMMETRIC_PARTIAL`, not the team's later `SQCAP`, so `LessThan SQCAP …
- Claim at the base: the one library names the product order's meet of two comparisons only `SYMMETRIC_PARTIAL`, not the team's later `SQCAP`, so `LessThan SQCAP GreaterThan` finds no declaration on either path and the team's `library_tests/ComparisonTest1` does not compile on it
- Reproducer: `ProjectFortress/tests/ComparisonSqcapWalk.fss`
- Notes now: fixed `686aec295`; the promoted XXXComparisonSqcapWalk; the team's ComparisonTest1 links on the one library, its run stopped by R-1559 and R-363; full text: history, R-1473
- The notes gained: fixed `686aec295`; the promoted XXXComparisonSqcapWalk; the team's ComparisonTest1 links on the one library, its run stopped by R-1559 and R-363; full text: history, R-1473; they lost: The prelude declares `SQCAP` on `Comparison` and its objects and states its rule, the product order (`LibraryBuiltin/CompilerBuiltin.fss:1438-1440`, `:1459-1460`; Steele, 2011); the one library's `SYMMETRIC_PARTIAL` (`Library/FortressLibrary.fss:145-146`, `:192-193`, `:203-204`, `:218`; 2007) is that operation, body for body. `ComparisonTest1` with `FORTRESS_LIBRARY=one` at 080ccf9dd6: 16 error...

## Row 1482, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: against the one library a call of an overloaded generic dotted method at a numeral dies at run: with `g[\T\](t: T): T` beside `g[\T, V\](t1: T, t2: V): V` in an object, `Statics.g(1, "two")` raises `ClassCastException`, a `ZZ32` cast to `NaturalNumeral[\1,10,1\]`; walk runs it
- Reproducer: `ProjectFortress/tests/GenericMethodOverloadSetWalk.fss`
- Notes now: siblings: R-495, R-1354, R-957, R-1057. At b8fccfd90d, `FORTRESS_LIBRARY=one`: `fortress compile` then `run` of a program holding only that object and `assert(Statics.g(1, "two"), "two", "k")` raises it at run; with `g[\T, V\]` alone, or with the argument a `ZZ32` variable, it prints PASS; under walk it passes. The gate's step 7 runs the test under the prelude, where it passes. Not traced: where `T` is fixed at the numeral's type while the argument arrives coerced. Workaround: a typed variable for the numeral. No one-library expected failure holds it: a test of `one_library_tests/` runs no program named in place, 'Could not load ...tests.GenericMethodOverloadSetWalk'.
- The notes gained: No one-library expected failure holds it: a test of `one_library_tests/` runs no program named in place, 'Could not load ...tests.GenericMethodOverloadSetWalk'.

## Row 1491, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, a generic call's static argument fixed by an overloaded function value follows the order of the value's declarations, and from five the …
- Claim at the base: compiled, a generic call's static argument fixed by an overloaded function value follows the order of the value's declarations, and from five the compile JVM's identity hashes: `app2(hh)`, `app2[\T, U\](f: T -> U)`, `hh` at `ZZ32` then `String`, fixes `T` at `ZZ32`, walk `String`
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueGenericArrow.test`
- Notes now: fixed `55dce8308`; full text: history, R-1491
- The notes gained: fixed `55dce8308`; full text: history, R-1491; they lost: siblings: R-559, R-1487. At 2a995cfa23, `scala_src/typechecker/Formula.scala:567` solves `Or(cs)` by its first solvable branch, `scala_src/types/TypeAnalyzer.scala:145` makes one branch per arrow, and an inference variable's id is a `new Object()` (`nodes_util/NodeFactory.java:1167`). `ChkOrInferB`, swapped: compiled `String`, walk `ZZ32`. `ChkOrInferFive`, five declarations: by default `String...

## Row 1494, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker accepts an object that inherits a getter `x` from one supertrait and a method `x()` from another, and each path runs one body by …
- Claim at the base: the compiled checker accepts an object that inherits a getter `x` from one supertrait and a method `x()` from another, and each path runs one body by the order of the extends clause: `O.x` and `O.x()` give `1` under walk and `2` compiled for `extends { P, Q }`, the reverse for `extends { Q, P }`
- Reproducer: `ProjectFortress/tests/GetterInheritedBesideMethodPQ.fss`
- Notes now: fixed `69834f5f9`; with tests/GetterInheritedBesideMethodQP, the two orders of the extends clause; full text: history, R-1494
- The notes gained: fixed `69834f5f9`; with tests/GetterInheritedBesideMethodQP, the two orders of the extends clause; full text: history, R-1494; they lost: siblings: R-1073. "Getter names may not overlap ordinary method names" (`Specification/basic/traits.tex:555`). At 2a995cfa23 the refusal 'Getter/setter declarations should not be overloaded with method declarations.' looks at one body (`scala_src/disambiguator/ExprDisambiguator.scala:992`), and the overloading check keeps declared methods (`scala_src/typechecker/OverloadingChecker.scala:211`)....

## Row 1508, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a pair of numerals does not reach a declaration of one pair parameter that their coercions make more specific: `f(1, 2)` runs `f(a: Any, b: …
- Claim at the base: under walk a pair of numerals does not reach a declaration of one pair parameter that their coercions make more specific: `f(1, 2)` runs `f(a: Any, b: Any)` beside `f(p: (NN32, NN32))`; the compiled path runs `f(p)`
- Reproducer: `ProjectFortress/tests/NumeralMostSpecificWalk.fss`
- Notes now: fixed `ca0ddd1fc`; two numerals beside one parameter of type Any is R-1558; full text: history, R-1508
- The notes gained: fixed `ca0ddd1fc`; two numerals beside one parameter of type Any is R-1558; full text: history, R-1508; they lost: By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one its default fits, and a tuple coerces element by element. Walk does so for two parameters, `same(a: NN32, b: NN32)` in `tests/NumeralMostSpecificWalk.fss`, not for one pair parameter. At d90e35fd11 both libraries print `f(p: (NN32, NN32))`, walk `f(a: Any, b: Any)`. Batch...

## Row 1513, rewritten (claim, status, class, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, CONTESTED. Class: implementation gap (checker).
- Claim: both paths load an object whose own method `x()` redeclares an inherited getter `x`, or whose own field or getter `x` redeclares an inherited `x()`, and run the object's declaration for `O.x` and `O.x()`; whether a redeclaration at the getter's parameter type breaks the getter rule is open
- Claim at the base: walk loads an object whose getter and method of one name overlap across its body and its supertraits, and runs one body for both: `O.x` and `O.x()` give 1 for `extends { P, Q }`, and 2 for an object's own `x()` beside an inherited getter `x`
- Reproducer: explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeGetterBesideOwnMethod.fss
- Notes now: "Getter names may not overlap ordinary method names." It turns on "inherits" (same section): an own declaration at an inherited one's parameter type keeps it from being inherited, so the object provides no getter `x` (accepted, the reading of `ExprDisambiguator.checkAccessorsBesideInherited`); or the rule spans a type and its supertraits (refused). The overloading rules (`components/source-code.tex`, "Import Statements") do not settle it: the pair is no overload. `Object` declares getters `asString` and `toString`, which the library redeclares as methods 215 times (`Library/FortressAst.fss`, 203); `basic-lib/objects.tex` declares `toString()` a method. Siblings: 1494.
- The notes gained: "Getter names may not overlap ordinary method names." It turns on "inherits" (same section): an own declaration at an inherited one's parameter type keeps it from being inherited, so the object provides no getter `x` (accepted, the reading of `ExprDisambiguator.checkAccessorsBesideInherited`); or the rule spans a type and its supertraits (refused). The overloading rules (`components/source-code.tex`, "Import Statements") do not settle it: the pair is no overload. `Object` declares getters `asString` and `toString`, which the library redeclares as methods 215 times (`Library/FortressAst.fss`, 203); `basic-lib/objects.tex` declares `toString()` a method. Siblings: 1494.; they lost: siblings: 1494, 1073. "Getter names may not overlap ordinary method names." The disambiguator refuses the two in one body, 'Getter/setter declarations should not be overloaded with method declarations.', not across a body and its supertraits. At d90e35fd11 the review's `explorations/reviews/jvm-name-collisions-2026-12-17/probes/CgGetterBesideMethod.fss` prints 1, 1 under walk, and the own-metho...

## Row 1519, rewritten (claim, notes)

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call of a functional method that a type inherits from an `opr`-parameterised trait stops: for `opr OP(self, y: ZZ32): ZZ32 = 1` in `trait Baz[\opr OP\]` and `object Bar extends Baz[\BOXTIMES\]`, `Bar BOXTIMES 3` stops, 'Failed to find any matching overload'; compiled, it prints 1
- Claim at the base: under walk, a call of a functional method that a type inherits from an `opr`-parameterised trait stops: for `opr OP(self, y: ZZ32): ZZ32 = 1` in `trait Baz[\opr OP\]` and `object Bar extends Baz[\BOXTIMES\]`, `Bar BOXTIMES 3` stops, '** bug! Expect all oprefs to be top level'; compiled, it prints 1
- Reproducer: explorations/reviews/operator-diamond-local-function-2026-12-18/probes/OdExclSingle.fss
- Notes now: siblings: 1157, 1486. Walk resolves the operator at top level (`Evaluator.getOp`, `interpreter/evaluator/Evaluator.java:1157-1159` at 059a990bb5): where no top-level declaration names it, as `OTIMES`, it stops '** bug! Expect all oprefs to be top level'; where the library declares it, as `BOXTIMES` on the integer types at 5223f1dce1, 'Failed to find any matching overload, args = (Bar,3: ZZ32)', the inherited method not found. The diamond (`OdExcl.fss` beside the reproducer) and R-1486's probe with a filled cache stop the same way once walk's load checks pass. Compiled on both libraries the reproducer prints 1. No workaround was tried.
- The notes gained: Walk resolves the operator at top level (`Evaluator.getOp`, `interpreter/evaluator/Evaluator.java:1157-1159` at 059a990bb5): where no top-level declaration names it, as `OTIMES`, it stops '** bug! Expect all oprefs to be top level'; where the library declares it, as `BOXTIMES` on the integer types at 5223f1dce1, 'Failed to find any matching overload, args = (Bar,3: ZZ32)', the inherited method not found. The diamond (`OdExcl.fss` beside the reproducer) and R-1486's probe with a filled cache stop the same way once walk's load checks pass.; they lost: The bug is raised by `Evaluator.getOp` (`interpreter/evaluator/Evaluator.java:1157-1159` at 059a990bb5), which wants an operator reference at top level; no top-level declaration names the instance's operator. The diamond (`OdExcl.fss` beside the reproducer) stops the same way once walk's load checks pass, and so does R-1486's probe with a filled cache.

## Row 1550, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a dotted call that a subtrait's varargs `m(xs: ZZ32...)` and an inherited `m(x: ZZ32, y: ZZ32)` both take at two arguments runs either one …
- Claim at the base: under walk, a dotted call that a subtrait's varargs `m(xs: ZZ32...)` and an inherited `m(x: ZZ32, y: ZZ32)` both take at two arguments runs either one by the order of the overloads, not the varargs one, which its receiver makes more specific
- Reproducer: `ProjectFortress/tests/DottedVarargsMethodChoiceWalk.fss`
- Notes now: fixed `ca0ddd1fc`; full text: history, R-1550
- The notes gained: fixed `ca0ddd1fc`; full text: history, R-1550; they lost: siblings: 1525, 1309. Walk's choice at a call reads no receiver (`OverloadedFunction.bestMatchInternal`, `preferredDeclaration`, `interpreter/evaluator/values/OverloadedFunction.java` at 85ec412382), so the overloads' order decides: at 28c0b1834d the probe printed `U.var` in each first run, which analysed it, and `T.two` in each run from walk's cache, at 1 and 4 threads; a harness test assertin...

## Row 1553, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses as ambiguous a dotted call that a subtrait's varargs `m(xs: ZZ32...)` and an inherited `m(x: ZZ32, y: ZZ32)` both take at two arguments, where the varargs one is more specific by its receiver: `x.m(n, n)` at `x: U`
- Reproducer: explorations/compile-ladder/rung-walk-load-check-overloads/probes/DottedVarargsTwoArgumentCall.fss
- Notes now: siblings: 1525. 'Ambiguous method invocation U.m: of the declarations applicable to an argument of type (ZZ32, ZZ32), none is more specific than every other: (ZZ32, ZZ32)->String; (ZZ32...)->String.' (`FORTRESS_LIBRARY=one fortress typecheck`, cc98657cc4); where the arguments convert, as `x.w(n, n)` over `ZZ64`, 'Ambiguous coercion in method invocation U.w' (1fbb3c7f87). The receiver `U` is below `T` (`basic/overloading.tex`, "Applicability to Dotted Method Calls"). The converse, the plain one in `U`, checks clean. Walk's half, fixed: `tests/DottedVarargsMethodChoiceWalk.fss`, off step 7's list while this row stands; its cases move to `tests/DottedVarargsMethodDispatch.fss` with this fix.
- The notes gained: cc98657cc4); where the arguments convert, as `x.w(n, n)` over `ZZ64`, 'Ambiguous coercion in method invocation U.w' (1fbb3c7f87). The receiver `U` is below `T` (`basic/overloading.tex`, "Applicability to Dotted Method Calls"). The converse, the plain one in `U`, checks clean. Walk's half, fixed: `tests/DottedVarargsMethodChoiceWalk.fss`, off step 7's list while this row stands; its cases move to `tests/DottedVarargsMethodDispatch.fss` with this fix.; they lost: the checker of cc98657cc4). The expansion at two arguments has the receiver `U`, below `T`'s (`basic/overloading.tex`, "Applicability to Dotted Method Calls"). The checker accepts the declarations, and the converse, the plain one in `U`, checks clean. Walk's half: R-1550.

## Row 1556, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a component that reads a top-level variable of a tuple type that it imports dies as its class loads, `ClassFormatError`: `(a, b) = corner` for an api's `corner: (ZZ32, ZZ32)`; walk gives the pair
- Reproducer: ProjectFortress/compiler_tests/XXXImportedTupleVariableCompiled.test
- Notes: siblings: R-1055. 'ClassFormatError: Field "ONLY" in class XXXImportedTupleVariableCompiled has illegal signature "L…FZZ32;L…FZZ32;"', under the prelude and the one library: the importer's binding of the variable takes its field's descriptor by the PARAMETERS role, which spreads a tuple (`CodeGen.forVarRef`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8408` at 07fcbfecd4; at 2350a5d511 `jvmTypeDesc(ty, thisApi())`, the same answer), where the declaring component's field holds the pair boxed. Alike on the base and at K1's head; walk prints `PASS` on both. No workaround tried.

## Row 1557, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: both paths load an object whose settable field `x` beside an inherited one-parameter method `x(s: String)` overlaps the getter rule, and run `o.x` and `o.x("s")`; the refusal reads parameter types by their number, so the field's setter keeps the method from counting as inherited
- Reproducer: explorations/compile-ladder/rung-checker-getter-beside-method/probes/SettableFieldBesideInheritedMethodOtherType.fss
- Notes: "Getter names may not overlap ordinary method names": the field's getter `x` and the inherited `x(s: String)`, whose parameter type is not the setter's `ZZ32`, are both provided. `object O(var x: ZZ32) extends Q`, `Q` declaring `x(s: String): String = s`, prints `5` and `s` under walk and compiles against the prelude (`ExprDisambiguator.checkAccessorsBesideInherited`, `STypesUtil.exprProvidedMembers`, which compare parameter lists by length: the disambiguator has no type analyzer). The same reading misses a one-parameter method beside an inherited setter at another type.

## Row 1558, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk two numerals do not reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`: `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))`, and `h(1, 2)` runs `h(p: Any)` beside `h(a: NN32, b: NN32)`
- Reproducer: explorations/compile-ladder/rung-walk-choice-varargs-numerals/probes/NumeralPairBesideAnyParam.fss
- Notes: siblings: 1508, 1509, 1080. By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one that its default fits, and a tuple coerces element by element; `(NN32, NN32)` lies strictly below `Any`. Walk's `belowByNumerals` seeks only overloads whose normalized domain has as many types as the one that fits at the default (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3023` at a72e2d6a8d). The probe printed `g(p: Any)` and `h(p: Any)` on 2350a5d511 and on a72e2d6a8d. Compiled, both libraries stop in the code generator, 'Error trying to close method scope' (row 1080).

## Row 1559, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (library).
- Claim: the one library's `Comparison` declares no `asExprString`, so `LessThan.asExprString` is `no expression for LessThan` on both paths, where the compiler's prelude answers `LessThan`, an expression equal to the value; the team's `one_library_tests/ComparisonTest1` stops there, at `:28`
- Reproducer: none
- Notes: siblings: R-1206, R-363. The prelude's `Comparison` declares `getter asExprString(): String = self.asString` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1451`); the one library's (`Library/FortressLibrary.fss:133-148`) inherits `Object`'s `"no expression for " self.asString` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:47-48`), whose api says the text "when considered as Fortress expression, will equal self" (`FortressBuiltin.fsi:36`). At bd55efb79b, in `ProjectFortress/`, `../bin/fortress one_library_tests/ComparisonTest1.fss`: `FAIL: Assertion failed!` at `:28:3-37`; compiled, the same. Repair: the prelude's getter in the one library's `Comparison`.

## Row 1560, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: implementation gap (tests).
- Claim: a compiled `.test` file whose `tests` key names a program by a path compiles and links it, but its `run` stops, 'Could not load ...library_tests.ComparisonTest1', since the run takes the key's token as a class name
- Reproducer: none
- Notes: `FileTests.TestTest.testFile` runs `bin/fortress run` with the token as written (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:552-555`), and `MainWrapper.main` turns its `/` into `.` (`runtimeSystem/MainWrapper.java:81-97`); `compile` and `link` read it as a path from the `.test` file's folder. At 348130e17c, `junit.sh` with `FORTRESS_LIBRARY=one` on a file in `one_library_tests/` with `tests=../library_tests/ComparisonTest1`, `link`, `run`: `. link ... OK`, then `ClassNotFoundException: ///library_tests/ComparisonTest1`. Workaround: the program in the `.test` file's folder.

## Row 1561, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (library).
- Claim: the one library's api declares no lazy meet of comparisons, `opr SQCAP(self, other:()->Comparison)`, which its component declares and the compiler's prelude exports, so the compiled checker refuses `a SQCAP (fn (): Comparison => b)` and `a SQCAP: b` under the one library, where walk runs them
- Reproducer: none
- Notes: siblings: R-1000, R-841. `Library/FortressLibrary.fss:146`, `:156` declare it on `Comparison` and `Unordered`; the api's `Comparison` (`Library/FortressLibrary.fsi:101-110`) declares the lazy `LEXICO` and not the lazy meet, which the prelude's api does (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:672`). At 42a20dcb3e, `FORTRESS_LIBRARY=one bin/fortress compile` of `m(a: Comparison, b: Comparison): Comparison = a SQCAP (fn (): Comparison => b)`: 'Could not check call to operator SQCAP', 1 error; walk answers the meet's table; at 2350a5d511 `SYMMETRIC_PARTIAL` the same. Repair: the line in the api's `Comparison`.

## Row 1562, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `CMP` of an extent range dies at class load, `VerifyError: Bad return type`, in `ExtentScalarRange`'s `FORWARD_CMP`: `(#3) CMP (#4)`; walk answers `LessThan`
- Reproducer: none
- Notes: siblings: R-365, R-1472. The `elif`/`else` part of `if ext <- other.extent then ... elif ... then Unordered else LessThan end` (`Library/RangeInternals.fss:531-538`, at 42a20dcb3e) becomes a closure whose `apply` is declared to return the union of `LessThan` and `Unordered` while it returns an `Object`, R-365's mechanism: 'Bad return type' at `RangeInternals$\=fn@534\!9-538\!10.apply()`. Program: `println(((#3) CMP (#4)).asString)` compiled with `FORTRESS_LIBRARY=one`; the base 2350a5d511 dies the same way. The full ranges' and strides' `CMP` run.

## Row 1563, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: the compiled class loader's refusal of an instance whose type's size condition fails garbles the condition where both its sides are operations: `Two[\3,3\]` under `where { a + 1 < b + 1 }` reads 'does not meet the where clause of its type: 3 + 1) < (3 + 1.'
- Reproducer: none
- Notes: The loader shows each operation of a side in parentheses, then strips the first and last character of the whole condition where it starts with '(' and ends with ')' (`runtimeSystem/Naming.java:1350`, refusedInstance, at f1a4af6baf; `:1357` at 2350a5d511). With one side an operation it reads '(3 + 1) < 3.', where walk and the checker show '3 + 1 < 3' (`nodes_util/SizeConditions.java`, show). Probe, compiled on the prelude: `value object Two[\nat a, nat b\](v: ZZ32) where { a + 1 < b + 1 } end`, `mk[\nat k\](): Any = Two[\k, k\](0)`, `mk[\3\]()` in run(): REACHED, then java.lang.Error with the words above. Fix: one display of a condition, SizeConditions.show's form, for the loader too.

## Row 1564, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a size whose operation passes 2^63 on the way is refused though its value fits its kind: `Box[\2^63 - 2^63\]` for `object Box[\nat k\]` stops, 'The static argument 2^63 is out of range for a nat parameter, ...', where the compiled path computes 0 and runs
- Reproducer: none
- Notes: Walk computes a size's sum, difference, product and power in a long, each operator recognised by its own literal, and refuses at a long's overflow (`interpreter/evaluator/EvalType.java:502-519`, forIntBinaryOp, at f1a4af6baf), where the checker, the class loader and `SizeConditions` compute exactly through `runtimeSystem/Naming.java`'s sizeOp. Probe: `sz[\nat k\](b: Box[\k\]): ZZ64 = k`, `println(sz(Box[\2^63 - 2^63\](0)))` in run(): walk stops at 6:19-21 with the words above (the base's words: 'Static argument 2^63 is out of range ...'); compiled on the prelude it prints 0 and PASS. Fix: walk's operations through sizeOp, exactly.
