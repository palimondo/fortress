<!-- The record-landing workflow's evidence of the gap ledger: each row that c065187c3..b9bc77376 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- rewritten: 12, 340, 1274, 1317, 1318
- closed as FIXED: 49, 395, 510, 511, 799, 857, 963, 977, 978, 980, 983, 1025, 1151, 1171, 1173, 1211, 1249, 1295, 1296, 1316, 1319, 1320, 1321, 1322, 1324, 1325, 1326, 1327, 1328, 1330, 1333, 1334, 1335, 1363, 1364
- noted: 307, 430, 1049, 1293
- opened: 1366, 1367, 1368, 1369, 1370, 1371, 1372, 1373, 1374, 1375, 1376, 1377, 1378, 1379, 1380

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 12, rewritten (claim, notes)

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an array literal's static arguments, the specification's `[[\T\] 1 2 3]`, parse but are ignored: bound without a type, `[[\RR64\] 1 2 3]` is the array of its elements' narrowest type, `ZZ32`; `[\T\ 1 2 3]`, not the specification's form, is an unmatched delimiter
- Claim at the base: under walk, an array literal's static arguments, the specification's `[[\T\] 1 2 3]`, parse but are ignored: bound without a type, the literal stops, 'Can't infer element type for array construction'; `[\T\ 1 2 3]`, not the specification's form, is an unmatched delimiter
- Reproducer: none
- Notes now: The form parses (`ProjectFortress/src/com/sun/fortress/parser/NoSpaceLiteral.rats:25-39`, `ExprFactory.addStaticArgsToArrayExpr`); walk's `forArrayElements` reads no static argument, and an untyped literal is built at its elements' meet (`Numerals.pasteDefault`, at d4dcc1e9b2 on wip/rung-walk-numeral-places): `a = [[\RR64\] 1 2 3]` then `a[0]` is the `ZZ32` 1, where it stopped, 'Can't infer element type for array construction', on the base. `[\ZZ32\ 1 2 3]` gives 'Unmatched delimiters "[\" and "]".'
- The notes gained: reads no static argument, and an untyped literal is built at its elements' meet (`Numerals.pasteDefault`, at d4dcc1e9b2 on wip/rung-walk-numeral-places): `a = [[\RR64\] 1 2 3]` then `a[0]` is the `ZZ32` 1, where it stopped, 'Can't infer element type for array construction', on the base. `[\ZZ32\ 1 2 3]` gives 'Unmatched delimiters "[\" and "]".'; they lost: and `LHSEvaluator.forLValue` do not read the static arguments, and `interpreter/evaluator/LHSEvaluator.java:196` raises the error (at f9d6b40514, `explorations/compile-ladder/plan-37/triage/slice-1.md`); `[\ZZ32\ 1 2 3]` gives 'Unmatched delimiters "[\" and "]".' The compiled path not run. Probe `explorations/libvector-probes/p27_literal_staticargs.fss`, in the parent of `e879b6a44`.

## Row 49, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: an array literal with no declared type is not built into an array under walk: an untyped binding fails with `Can't infer element type for array …
- Claim at the base: an array literal with no declared type is not built into an array under walk: an untyped binding fails with `Can't infer element type for array construction`, and a literal in argument position is passed on as a paste, an `IUOTuple` never built into an array
- Reproducer: `ProjectFortress/tests/ArrayLiteralArgument.fss`
- Notes now: fixed `0bd4e6a5b`; promoted from XXXArrayLiteralArgRungC; also tests/ArrayLiteralUntypedWalk.fss; full text: history, R-49
- The notes gained: fixed `0bd4e6a5b`; promoted from XXXArrayLiteralArgRungC; also tests/ArrayLiteralUntypedWalk.fss;; they lost: siblings: R-104, R-142. `LHSEvaluator.forLValue` builds the array only from a declared type; with none it reports the error, the join of the element types left as a comment (`LHSEvaluator.java:140-145`, at c124c6b65). `Evaluator.forArrayElements` returns the paste, an `IUOTuple` (`Evaluator.java:854-861`), so `3 - [1 2]` fails dispatch with `(1,2): (ZZ32,ZZ32)`. `RR64` elements fail as a user t...

## Row 307, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: **the compiled checker refuses by name to infer a `bool`, `dim` or `unit` static parameter**
- Reproducer: `ProjectFortress/compiler_tests/XXXNatBoolChecker.test`
- Notes now: siblings: R-761, R-763, R-764. `makeInferenceArg` throws '… bool static parameter b is not supported by the type checker.' (`STypesUtil.scala:585-606` at `63e420a33`) at the declaration's parameter, not the call, hiding the component's other errors; `nat` and `int` ones are inferred. So it refuses `pick(x: Shape)` beside `pick[\bool b\](x: BoolBox[\b\])` (probe at `2ac58ab65c`). Walk does not unify a `bool` one. A size that `reflect` makes at run time runs compiled, read back, dispatched on or opened at a call (`tests/NatReflectTest.fss`, `compiler_tests/NatOpenRun`). full text: history, R-307
- The notes gained: So it refuses `pick(x: Shape)` beside `pick[\bool b\](x: BoolBox[\b\])` (probe at `2ac58ab65c`). Walk does not unify a `bool` one. A size that `reflect` makes at run time runs compiled, read back, dispatched on or opened at a call (`tests/NatReflectTest.fss`, `compiler_tests/NatOpenRun`).; they lost: Walk does not unify a `bool` one. A size that `reflect` makes at run time runs compiled (`tests/NatReflectTest.fss`); a call that opens one is R-1173.

## Row 340, rewritten (claim, reproducer, notes)

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a `typecase` tuple clause spread into a call, and the other shapes below, crash the code generator where two paths reach a coercion at unlike stacks: 'Error trying to close method scope'
- Claim at the base: a `typecase` that is a function's or method's body, its integer-literal clause values coerced to the declared `ZZ32`, crashes the code generator: 'Error trying to close method scope'
- Reproducer: `ProjectFortress/compiler_tests/XXXTupleClauseSpreadRungG.test`
- Notes now: siblings: R-498, R-526. ASM's `Frame.merge` fails. Shapes, measured before the checker converted a numeral at the expected type where it stands, not run since: an `if` argument coerced to an overloaded method's parameter; a size read in a clause; a numeral-valued `try` operand (R-526); a `ZZ32` function's `try` body with a numeral `catch` value. A `typecase` body, a `try` compared with a numeral and a `label` joining a numeral with a `ZZ32` compile and run (`compiler_tests/TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled`). Workaround: `do … end` around it. full text: history, R-340
- The notes gained: ASM's `Frame.merge` fails. Shapes, measured before the checker converted a numeral at the expected type where it stands, not run since: an `if` argument coerced to an overloaded method's parameter; a size read in a clause; a numeral-valued `try` operand (R-526); a `ZZ32` function's `try` body with a numeral `catch` value. A `typecase` body, a `try` compared with a numeral and a `label` joining a numeral with a `ZZ32` compile and run (`compiler_tests/TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled`). Workaround: `do … end` around it.; they lost: Two paths reach the coercion at unlike stacks; ASM's `Frame.merge` fails. Workaround: `do … end` around it. Same crash (walk runs all but the last): an `if` argument coerced to an overloaded method's parameter; a size read in a clause; a named tuple clause spread into a call (`XXXTupleClauseSpreadRungG`); `r = try … end` then `r = -1` (`XXXTryCompareCoerceRungE`); a numeral-valued `try` operand...

## Row 395, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under `walk`, an overloaded function's tuple-typed parameter, and an assignment to a tuple-typed field, are not converted by coercion: …
- Claim at the base: under `walk`, an overloaded function's tuple-typed parameter, and an assignment to a tuple-typed field, are not converted by coercion: `over((NarrowOf(3), 4))` for `over(p: (Wide, ZZ32))` beside `over(s: String)` is "Failed to find any matching overload", where the compiled run converts
- Reproducer: `ProjectFortress/tests/CoercionTupleOverload.fss`
- Notes now: fixed `0bd4e6a5b`; promoted from XXXCoercionTupleOverloadRungC; full text: history, R-395
- The notes gained: fixed `0bd4e6a5b`; promoted from XXXCoercionTupleOverloadRungC;; they lost: siblings: R-397, R-1211, R-1249. `OverloadedFunction.bestMatchWithCoercion` (`interpreter/evaluator/values/OverloadedFunction.java:2311` at c124c6b65) asks `Coercions.coercionFor` (`values/Coercions.java:58`) for each position, and it finds only a trait's or object's lifted `coerce_` functions, so a tuple-typed position is never applicable with coercion; `Coercions.moreSpecific` (`:329`) has no...

## Row 430, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, the overload check's ambiguity message names its two declarations in an order that is not a property of the program: it varies from run to run, and with the JVM's flags and the library's contents
- Reproducer: `ProjectFortress/tests/XXXInheritedOverload.fss`
- Notes now: By default the test named `a(x:Sub1,y:Base)` first in 11 of 16 runs; three JVM flags set together fix it per library; verdicts never change. By reading (d4d454f9d): `Constructor` keys methods by signature in a `GHashMap`, iterated in hash order (`interpreter/evaluator/values/Constructor.java:348-349`); a signature hashes its domain `FType`s (`values/SingleFcn.java:87-95`), hashed from a global counter (`types/FType.java:96-101`); `FunctionClosure.hashCode` adds `System.identityHashCode(getEnv())` (`values/FunctionClosure.java:130-131`); `_WrappedFValue` can hash by identity. Workaround: compare without the order; full text: history, R-430
- The notes gained: nothing; they lost: `XXXCoercionTupleOverloadRungC.fss` varies too;

## Row 510, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under `walk`, a typed binding does not fix a static argument that only a call's result mentions: `a: BoxK[\ZZ64\] = wrapK(3)` is refused, 'RHS …
- Claim at the base: under `walk`, a typed binding does not fix a static argument that only a call's result mentions: `a: BoxK[\ZZ64\] = wrapK(3)` is refused, 'RHS expression type BoxK[\ZZ32\] is not assignable to LHS type BoxK[\ZZ64\]', and a method's `a: BoxT[\ZZ64\] = Fac.mk()` takes `BoxT[\Any\]`
- Reproducer: `ProjectFortress/tests/InferExpectedTypeCall.fss`
- Notes now: fixed `0bd4e6a5b`; promoted from XXXInferExpectedTypeRungK; also tests/ExpectedTypeFixMethodField.fss; full text: history, R-510
- The notes gained: fixed `0bd4e6a5b`; promoted from XXXInferExpectedTypeRungK; also tests/ExpectedTypeFixMethodField.fss;; they lost: siblings: R-705, R-706. `i: ZZ64 = idK(3)` answers `3 : ZZ64`, since the binding converts a result that is the type parameter itself, and no coercion converts a `BoxK[\ZZ32\]`. The method form is `XXXExpectedTypeFixRungT`, which also asserts an assignment and a field. A clause form takes the binding's declared type; a generic call does not. The compiled checker fixes `T = ZZ64`. Repair: walk ta...

## Row 511, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under `walk`, a generic call over mixed widths through a varargs parameter `T...` is not promoted: `varS[\T\](xs: T...)` with a `ZZ32` and a `ZZ64` …
- Claim at the base: under `walk`, a generic call over mixed widths through a varargs parameter `T...` is not promoted: `varS[\T\](xs: T...)` with a `ZZ32` and a `ZZ64` runs at the join, unconverted
- Reproducer: `ProjectFortress/tests/InferVarargs.fss`
- Notes now: fixed `0bd4e6a5b`; promoted from XXXInferVarargsRungK; full text: history, R-511
- The notes gained: fixed `0bd4e6a5b`; promoted from XXXInferVarargsRungK;; they lost: The first pass unifies a varargs argument unpromoted (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:606-610`, at d4d454f9d). Compiled, the varargs program is refused, 'No such method T._[_]'. The tuple shape is another row's. Workaround: `varR[\ZZ64\](z, w)`.

## Row 799, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (library).
- Claim: `AnyList`'s `addLeft` and `addRight` are declared and defined in `AnyList`, respelled under its live `comprises { List[\E\] } where [\E\]` clause, …
- Claim at the base: `AnyList`'s `addLeft` and `addRight` are declared and defined in `AnyList`, respelled under its live `comprises { List[\E\] } where [\E\]` clause, where P-151 moves them into `List`
- Reproducer: `ProjectFortress/tests/ListAddLeftForeignElementRefusedWalk.fss`
- Notes now: fixed `c15600203`; full text: history, R-799
- The notes gained: fixed `c15600203`; full text: history, R-799; they lost: `Library/List.fsi:57-61` at c124c6b65 declares `addLeft(e:Any): AnyList` and `addRight(e:Any): AnyList` in `AnyList`, under its `comprises { List[\E\] } where [\E\]`, and `Library/List.fss:89-90` defines them there. P-151 moves them into `List`; the library keeps them in `AnyList`. Their repair moves them in a library change; nothing built later rests on the respelling. `ProjectFortress/tests/A...

## Row 857, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, `char` takes a negative code point or one past U+10FFFF and answers a `Char` that holds it, with no exception: `char(-1).codePoint` is …
- Claim at the base: under walk, `char` takes a negative code point or one past U+10FFFF and answers a `Char` that holds it, with no exception: `char(-1).codePoint` is `-1` and `char(1114112).codePoint` is `1114112`
- Reproducer: `ProjectFortress/tests/CharCodePointOutOfRangeWalk.fss`
- Notes now: fixed `c15600203`; also compiler_tests/CharCodePointOutOfRangeCompiled.test; full text: history, R-857
- The notes gained: fixed `c15600203`; also compiler_tests/CharCodePointOutOfRangeCompiled.test; full text: history, R-857; they lost: `char` (`Library/FortressLibrary.fss:4540`) names a helper that returns its `int` as is (`nativeHelpers/simpleChar.java:63`). The api: "we don't presently deal gracefully with %Char%s outside the 16-bit plane" (`Library/FortressLibrary.fsi:2578-2580`). The compiler's prelude has no `char`; its `makeCharacter` raises `IntegerOverflow` outside 0 to 1114111, "Really should be IndexOutOfRange" (`Li...

## Row 963, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: on the compiled path a numeral as a `typecase`'s selector keeps its own type, `NaturalNumeral[\1,10,7\]`, where P-173 gives it its default: `typecase …
- Claim at the base: on the compiled path a numeral as a `typecase`'s selector keeps its own type, `NaturalNumeral[\1,10,7\]`, where P-173 gives it its default: `typecase 7 of ZZ32 => ...` is refused, 'The typecase clause, ZZ32, is unreachable.', where walk takes the `ZZ32` clause
- Reproducer: `ProjectFortress/compiler_tests/NumeralTypecaseSelector.test`
- Notes now: fixed `ea661910b`; promoted from XXXNumeralTypecaseSelector; full text: history, R-963
- The notes gained: fixed `ea661910b`; promoted from XXXNumeralTypecaseSelector; full text: history, R-963; they lost: siblings: R-79. The selector is checked with no expected type and no default (`scala_src/typechecker/impls/Misc.scala`, the `typecase` case). The default there changes two team tests: the pinned span of `XXX5r.test`'s unreachable clauses, and `XXXPatternMatchingc.test`, whose `typecase (3, 4) of (x, y: ZZ32)` becomes reachable and then stops the code generator (964). Workaround: bind the select...

## Row 977, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a generic call does not promote a numeral with a radix point beside a `QQ`, nor a numeral beside a program's own number type: `same(h, …
- Claim at the base: under walk, a generic call does not promote a numeral with a radix point beside a `QQ`, nor a numeral beside a program's own number type: `same(h, 0.5)`, `same(q, 0.1)` and `same(y, 7)` are `false`, `SEQV` run on two types, where P-74 gives the instances `QQ` and `Byte`
- Reproducer: `ProjectFortress/tests/NumeralMeetingRuleWalk.fss`
- Notes now: fixed `0bd4e6a5b`; full text: history, R-977
- The notes gained: fixed `0bd4e6a5b`; full text: history, R-977; they lost: siblings: R-511, R-973. The program declares `same[\T\](a: T, b: T): Boolean = a SEQV b`; `h` and `q` are `QQ` values, `y: Byte = 7` a value object with a numeral coercion. Walk does promote `same(u, 0)` and `same(0, u)` for `u: NN32`, and `same(f, 0)` for an `RR32`: `true`. Against the one library the checker instantiates at `QQ` and at `Byte`, the numeral converted to that type. No compiled r...

## Row 978, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker instantiates `same[\T\](a: T, b: T)` on `(u, 0)`, for `u: NN32`, at the union of `NN32` and …
- Claim at the base: against the one library the compiled checker instantiates `same[\T\](a: T, b: T)` on `(u, 0)`, for `u: NN32`, at the union of `NN32` and `NaturalNumeral[\1,10,0\]` and converts nothing, where P-74 gives `NN32` and P-174 lets no static argument hold a numeral type
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryNumeralMeetingRule.test`
- Notes now: fixed `ea661910b`; full text: history, R-978
- The notes gained: fixed `ea661910b`; full text: history, R-978; they lost: siblings: R-973. The body is `a SEQV b`. For a `QQ`, an `RR32` and a program's `Byte` beside a numeral the checker instantiates at that type, the numeral converted to it. It reports no error. On the prelude the compiled run of the call prints `true`, and under walk `same(u, 0)` is `true`. Measured by reading the checked tree that the distance stage's driver writes, `DistanceMulti -order check -...

## Row 980, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: a numeral with a radix point that no place types and that rounds to an infinity at `RR64`, its default, is the `RR64` infinity on both paths, with no …
- Claim at the base: a numeral with a radix point that no place types and that rounds to an infinity at `RR64`, its default, is the `RR64` infinity on both paths, with no error: `x = 17976931348623157081...680.0`, of 309 digits before the point, prints `Infinity` under walk and compiled
- Reproducer: `ProjectFortress/tests/RadixNumeralInfinityRefusedWalk.fss`
- Notes now: fixed `0bd4e6a5b`; walk's half; the checker's half by ea661910b, compiler_tests/RadixNumeralInfinityRefused; the notes' folded constants are R-1376; full text: history, R-980
- The notes gained: fixed `0bd4e6a5b`; walk's half; the checker's half by ea661910b, compiler_tests/RadixNumeralInfinityRefused; the notes' folded constants are R-1376; full text: history, R-980; they lost: siblings: 967, 325. The text makes such a numeral a static error at a place that fixes a type, and says of a place that fixes none only that it is converted into its default; an integer numeral there takes `ZZ`, and one with a radix point has only `RR64`. Walk makes the default in `Numerals.radixPoint` (`interpreter/evaluator/values/Numerals.java`), with no range check. Probe at 7b13e86f83: `bi...

## Row 983, closed as FIXED

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a task captures every variable in scope that is named as a static parameter in the type of a function its expression calls: `n`, …
- Claim at the base: on the compiled path a task captures every variable in scope that is named as a static parameter in the type of a function its expression calls: `n`, `r` and `v` for every numeral, whose coercion is `coerce[\nat n, nat r, nat v\]`; the extra value is passed to the task and never read
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunClosureSizedCapture.test`
- Notes now: fixed `c27be3936`; full text: history, R-983
- The notes gained: fixed `c27be3936`; full text: history, R-983; they lost: siblings: R-497, R-1335. `FreeVariables.forId` collects the name of each `StaticParam` and `IntRef` in a `FnRef`'s arrow type (`compiler/codegen/FreeVariables.java:98`), and `CodeGen.getFreeVars` keeps each that names a variable in scope (`compiler/codegen/CodeGen.java:5563`). An instrumented copy printed 'PROBE Id r' for the `1` of `up(k + 1)`. Where the name was the variable a binding declare...

## Row 1025, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an array literal assigned to a variable of an array type is not built into an array: `t := [7 8]` for `var t: ZZ32[2]` stops with `Type …
- Claim at the base: under walk an array literal assigned to a variable of an array type is not built into an array: `t := [7 8]` for `var t: ZZ32[2]` stops with `Type mismatch assigning (7,8): (ZZ32,ZZ32) (type (ZZ32,ZZ32)) to t (type Array1[\ZZ32,0,2\])`
- Reproducer: `ProjectFortress/tests/ArrayLiteralAssigned.fss`
- Notes now: fixed `0bd4e6a5b`; promoted from XXXArrayLiteralAssigned; full text: history, R-1025
- The notes gained: fixed `0bd4e6a5b`; promoted from XXXArrayLiteralAssigned; full text: history, R-1025; they lost: siblings: R-49, R-104, R-142. Only a declaration builds the paste: `LHSEvaluator.forLValue` in a block, the variable's cell and `BuildEnvironments.forVarDecl4` at the top level; an assignment compares the paste with the variable's type. The same at a top-level `var` and at a local one. Workaround: bind the literal to an immutable name of the type and assign the name. An array literal inside a t...

## Row 1049, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk's load check loads a generic declaration beside a plain one over an arrow type whose return type breaks the Return Type Rule: `ident[\T\](x: T): T` beside `ident(x: Circle -> Circle): (Circle -> Circle)` loads and prints `ident arrow`
- Reproducer: none
- Notes now: siblings: R-998, R-550. `Any -> Circle` is a subtype of `Circle -> Circle`; the generic's instance there returns that type, the plain one only a `Circle -> Circle`. The checker refuses the pair. Under walk, `bin/fortress P.fss` with `f: Circle -> Circle = ident(same)`, `same(c: Circle): Circle = c`, prints `ident arrow` and exits 0. With rung V's load check of climb batch 31 beside it the pair loads still, by the same run on the merged tree. No gated test yet. Also at a trait type: `h(x: String): String` beside `h[\T extends Object\](x: T): T` loads and runs under walk ('h hh'); the checker refuses it (climb batch 39b rung S's skeptic, program Cov2, SKEPTIC.md).
- The notes gained: Also at a trait type: `h(x: String): String` beside `h[\T extends Object\](x: T): T` loads and runs under walk ('h hh'); the checker refuses it (climb batch 39b rung S's skeptic, program Cov2, SKEPTIC.md).

## Row 1151, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the checker refuses a numerals' array literal whose numerals' default is not the declared element type, which fixes their type: `g: RR64[3] = [0 1 …
- Claim at the base: the checker refuses a numerals' array literal whose numerals' default is not the declared element type, which fixes their type: `g: RR64[3] = [0 1 3]`, 'Right-hand side has type Array1[\ZZ32,0,3\], but declared type is Array1[\RR64,0,3\].', and `q: QQ[2] = [0.5 1.5]`; walk binds both
- Reproducer: `ProjectFortress/one_library_tests/NumeralArrayLiteralWiderElement.test`
- Notes now: fixed `ea661910b`; promoted from XXXNumeralArrayLiteralWiderElement; full text: history, R-1151
- The notes gained: fixed `ea661910b`; promoted from XXXNumeralArrayLiteralWiderElement; full text: history, R-1151; they lost: siblings: 1245, 1295. The checker types the literal at its numerals' narrowest default (`impls/Misc.scala`, `numeralsAtDefault`, at 2e5c9aa0f), with no use of the binding's declared type; walk converts each numeral into the declared element type (`interpreter/evaluator/LHSEvaluator.java:126-152`). The curator decided on 2026-12-08 that a typed binding's declared array type fixes its literal's n...

## Row 1171, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `w[i,j]` read on a program's object below `Matrix`, as FlatArrays' `PView`, dies, 'NoSuchMethodError: …
- Claim at the base: compiled against the one library, `w[i,j]` read on a program's object below `Matrix`, as FlatArrays' `PView`, dies, 'NoSuchMethodError: ...PView⟦12,2,3⟧.\=_\{_\}(FZZ32, FZZ32)'; the library's `Matrix` dies alike
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunMatrixRead.test`
- Notes now: fixed `c27be3936`; also one_library_tests/OneLibraryRunViewBelowMatrix.test; full text: history, R-1171
- The notes gained: fixed `c27be3936`; also one_library_tests/OneLibraryRunViewBelowMatrix.test; full text: history, R-1171; they lost: siblings: R-992, R-1054. The read calls the subscript at the pair's two elements, as a compiled method takes a parameter of a declared tuple type, on the object's class, which has no such method. Since R-1054's fix (`85e55f672`) the library's matrices load with the verifier on and die here: `V04bMatSized` and four more of the ladder on rung P's branch (`compile-ladder/rung-compiled-pair-dispatc...

## Row 1173, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, **a call that opens a value of a `comprises { N[\n\] } where [\nat n\]` trait to its size dies at load**: the code generator writes the …
- Claim at the base: compiled, **a call that opens a value of a `comprises { N[\n\] } where [\nat n\]` trait to its size dies at load**: the code generator writes the checker's opened size name into the call's classes. Cases: the factory `array[\ZZ32\](20000)`, `XXXNatOpenRun`, `size(reflect(t))`
- Reproducer: `ProjectFortress/compiler_tests/NatOpenRun.test`
- Notes now: fixed `c27be3936`; promoted from XXXNatOpenRun; also one_library_tests/OneLibraryRunArrayRunTimeSize.test and OneLibraryRunListGrow.test; full text: history, R-1173
- The notes gained: fixed `c27be3936`; promoted from XXXNatOpenRun; also one_library_tests/OneLibraryRunArrayRunTimeSize.test and OneLibraryRunListGrow.test; full text: history, R-1173; they lost: siblings: R-25, R-305, R-867. The checker opens the value to a fresh size `n#k` (`Formula.openedSizeName`), which the code generator writes as a static argument (at a4bca9f38): `__arr1⟦E,n#75⟧` in `FortressLibrary`'s `array` template (`Library/FortressLibrary.fss:2499-2503`), `size⟦n#3⟧` in `XXXNatOpenRun$Opener`. Where it is read sets the message: 'NoClassDefFoundError: n#75$RTTIc'; a `VerifyE...

## Row 1211, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under `walk`, a lone type parameter over tuples of mixed widths is not promoted: `firstR[\T\](a: T, b: T)` with `((z, z), (w, w))` runs at the join, …
- Claim at the base: under `walk`, a lone type parameter over tuples of mixed widths is not promoted: `firstR[\T\](a: T, b: T)` with `((z, z), (w, w))` runs at the join, so the pair order refuses mixed numbers at a position, `(1,2) < (1,2.5)`
- Reproducer: `ProjectFortress/tests/TupleOrderMixedWalk.fss`
- Notes now: fixed `0bd4e6a5b`; the claim's firstR form gave the ZZ64 pair on the base already; closed by the pair order, which was refused; full text: history, R-1211
- The notes gained: fixed `0bd4e6a5b`; the claim's firstR form gave the ZZ64 pair on the base already; closed by the pair order, which was refused; full text: history, R-1211; they lost: siblings: R-511, R-395. `Coercions.coercionTargets` finds no coercion of a tuple (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java:199-219`, at d4d454f9d), so `T` stays at the tuples' join. `TupleOrderMixedRefused` asserts the pair order's refusal of mixed numbers. A tuple parameter `(T, T)` is another row's.

## Row 1249, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under `walk`, a generic call over mixed widths through a tuple parameter `(T, T)` is not promoted: `tupS[\T\](p: (T, T))` with `(z, w)` runs at the …
- Claim at the base: under `walk`, a generic call over mixed widths through a tuple parameter `(T, T)` is not promoted: `tupS[\T\](p: (T, T))` with `(z, w)` runs at the join, unconverted
- Reproducer: `ProjectFortress/tests/InferTupleMixedWidthsWalk.fss`
- Notes now: fixed `0bd4e6a5b`; full text: history, R-1249
- The notes gained: fixed `0bd4e6a5b`; full text: history, R-1249; they lost: siblings: R-511, R-395, R-1211. The first pass unifies a tuple type holding `T` unpromoted (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:634-637`, at d4d454f9d). Compiled, the tuple runs at the join too. No test reproduces it: the skeptic's probe `explorations/compile-ladder/rung-inference-walk/probes/skeptic/progs/SkK20.fss`, with its capture `probes/skeptic/w...

## Row 1274, rewritten (claim, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/ArrayListQuick.fss:163-166` is ill-typed under the static rules, which walk does not check: it binds `testStr \|\| testLens`, an `AnyList`, at `List[\Object\]`, and calls `drop` on `AnyList` values, which `AnyList` does not declare, so the compiled checker refuses the program
- Claim at the base: `tests/ArrayListQuick.fss:163-168` is ill-typed under the static rules, which walk does not check: it binds `testStr \|\| testLens`, an `AnyList`, at `List[\Object\]`, and calls `drop` on `AnyList` values, which `AnyList` does not declare, so the compiled checker refuses the program
- Reproducer: `ProjectFortress/tests/ArrayListQuick.fss`
- Notes now: `List[\String\] \|\| List[\ZZ32\]` takes `AnyList`'s `opr \|\|(self, f:AnyList): AnyList` (`Library/List.fsi:59`). Generics are invariant, so no `List[\E\]` is a `List[\Object\]`, and an `AnyList` opened to `List[\E\]` (P-151) is none either; not R-752, whose value is passed where a listed type is expected. Step 7 at 9262c7c41, one library: 'Right-hand side has type List.AnyList, but declared type is List.List[\Object\].' (:163), 'No such method List.AnyList.drop.' (:165, :166). Lines 167-169 add "Hello" to a `List[\Object\]` copy of the list. Fix: respell the test at its static types.
- The notes gained: :166). Lines 167-169 add "Hello" to a `List[\Object\]` copy of the list.; they lost: :166), `chkApp` not applicable (:167, :168).

## Row 1293, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (tests).
- Claim: seventeen programs of `ProjectFortress/tests/` read `asString` on a `typecase`'s variable of type `Any` in its `else` clause, `else => v.asString`, which the compiled checker refuses against the one library, 'Any has no getter called asString'; walk runs them
- Reproducer: `ProjectFortress/tests/IntegerMaxNumMinNum.fss`
- Notes now: siblings: 1128. The `else` clause has no guarding type, so the variable keeps its type there; `Any` declares no member (`ProjectFortress/LibraryBuiltin/AnyType.fsi:14`) and `Object` the getter (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:32-34`). The programs, each `tests/X.fss`: InferCoercionRungK, InferExpectedTypeCall, InferVarargs, IntSemanticsRungI, IntegerConversionsWalk, IntegerMaxNumMinNum, IntegerMinMaxRungM, IntegerOrderNumerals, IntegerPowerContractWalk, NatValueZZ32Walk, NativeHelperShiftPowerWalk, NumeralLeftOfRR32Walk, NumeralWithNN32, RR32SiblingRungV, StringAvFlat, WrapOperatorsRungD, ZZ32BigEndsWalk. Workaround: `else => "" \|\| v`.
- The notes gained: InferExpectedTypeCall, InferVarargs, IntSemanticsRungI, IntegerConversionsWalk, IntegerMaxNumMinNum, IntegerMinMaxRungM, IntegerOrderNumerals, IntegerPowerContractWalk, NatValueZZ32Walk, NativeHelperShiftPowerWalk, NumeralLeftOfRR32Walk, NumeralWithNN32, RR32SiblingRungV, StringAvFlat, WrapOperatorsRungD,; they lost: IntSemanticsRungI, IntegerConversionsWalk, IntegerMaxNumMinNum, IntegerMinMaxRungM, IntegerOrderNumerals, IntegerPowerContractWalk, NatValueZZ32Walk, NativeHelperShiftPowerWalk, NumeralLeftOfRR32Walk, NumeralWithNN32, RR32SiblingRungV, StringAvFlat, WrapOperatorsRungD, XXXInferExpectedTypeRungK, XXXInferVarargsRungK,

## Row 1295, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses an array literal of numerals beside a `ZZ32` value at a `ZZ32` array type: `[k 2 3]` for `k: ZZ32`, …
- Claim at the base: against the one library the checker refuses an array literal of numerals beside a `ZZ32` value at a `ZZ32` array type: `[k 2 3]` for `k: ZZ32`, 'Right-hand side has type Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],...),0,3\], ...'; walk binds it; `[-1 2 3]` is refused only by `fortress typecheck`
- Reproducer: `ProjectFortress/one_library_tests/NumeralArrayLiteralMixedElement.test`
- Notes now: fixed `ea661910b`; promoted from XXXNumeralArrayLiteralMixedElement; full text: history, R-1295
- The notes gained: fixed `ea661910b`; promoted from XXXNumeralArrayLiteralMixedElement; full text: history, R-1295; they lost: siblings: 1151, 1245, 1330. `numeralsAtDefault` (`scala_src/typechecker/impls/Misc.scala`, at 2e5c9aa0f) converts a literal's numerals into their default only where every element is a numeral. `fortress compile` folds `-1` into one numeral first, so `[-1 2 3]` at `ZZ32[3]` and `[-1 2; 3 4]` at `ZZ32[2,2]` compile (the numerals audit, at 0c906b96d7); `fortress typecheck`, and the test's `typeche...

## Row 1296, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an untyped binding of an `if` or a `try` whose branches end in an integer and a radix-point numeral binds the taken numeral at its own …
- Claim at the base: under walk an untyped binding of an `if` or a `try` whose branches end in an integer and a radix-point numeral binds the taken numeral at its own default, where the numerals take the narrowest default that holds them all: `y = if pick(true) then 4 else 5.5 end` prints `4`, and `4.0` compiled
- Reproducer: `ProjectFortress/tests/NumeralJoinNarrowestWalk.fss`
- Notes now: fixed `0bd4e6a5b`; full text: history, R-1296
- The notes gained: fixed `0bd4e6a5b`; full text: history, R-1296; they lost: siblings: 1156. True on the base (dc5a8bd2c) for an `if` and a `try` without a `finally` clause; the checker joins a `try` with one too. The checker's joins (`impls/Functionals.scala`, `joinNumerals`, `joinInto`) read the branches as one type parameter that the numerals fix, at their narrowest default, as `inference.tex` states for the branches of an `if` or `case` bound to a variable declared...

## Row 1316, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: on both paths a folded quotient of integer numerals is refused at a binding of `RR64`, where it converts from its exact value: `a: RR64 = 7/2` gives …
- Claim at the base: on both paths a folded quotient of integer numerals is refused at a binding of `RR64`, where it converts from its exact value: `a: RR64 = 7/2` gives 'RHS expression type Ratio is not assignable to LHS type RR64' under walk, and 'Right-hand side has type QQ, ...' compiled; the text gives 3.5
- Reproducer: `ProjectFortress/tests/FoldedQuotientAtRR64Walk.fss`
- Notes now: fixed `0bd4e6a5b`; walk's half; the checker's half by ea661910b, one_library_tests/OneLibraryFoldedQuotientAtRR64.test; full text: history, R-1316
- The notes gained: fixed `0bd4e6a5b`; walk's half; the checker's half by ea661910b, one_library_tests/OneLibraryFoldedQuotientAtRR64.test; full text: history, R-1316; they lost: The fold leaves `7 / 2` as written (F-339), a call of `/` on two numerals, which both paths type as `QQ`; `RR64` takes a `QQ` by no coercion. The revision box of "Literals" says the constant "is rounded at most once where a floating-point type is declared, since at a number type of \library\ it is converted from its exact value". Not traced further. Workaround: `3.5`.

## Row 1317, rewritten (claim, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk an untyped binding of an `if` whose branches end in a numeral and a value of a wider type takes the taken numeral at its own default: `y = if c then 1 else k end` for `k: ZZ64` binds the `ZZ32` 1, where `k` fixes the type and the numeral converts into `ZZ64`
- Claim at the base: under walk a `case`, `typecase` or `label` bound without a type, an `if` with a wider typed branch, and an `if` passed to a type parameter take the taken result at its own default: `y = case k of 1 => 4; 2 => 5.5 else => 6 end` prints `4`, and `y = if c then 1 else k end` for `k: ZZ64` is a `ZZ32`
- Reproducer: `explorations/reviews/numeral-places-audit/walk/NpIf.fss`
- Notes now: siblings: 1296. Walk evaluates one result. A join whose results are numerals alone gives the taken numeral at the narrowest default of them all, read from the tree (`Evaluator.numeralJoin`, `Numerals.atJoin`, at 61a4803b56 on wip/rung-walk-numeral-places), but a typed result's type is known only where its branch runs: cell if.11 of `explorations/reviews/numeral-places-audit-2026-12-08.md`, which waits for walk's use of the checker's types (P-12). Workaround: bind the numeral at the type first, `w: ZZ64 = 1`.
- The notes gained: result. A join whose results are numerals alone gives the taken numeral at the narrowest default of them all, read from the tree (`Evaluator.numeralJoin`, `Numerals.atJoin`, at 61a4803b56 on wip/rung-walk-numeral-places), but a typed result's type is known only where its branch runs: cell if.11 of `explorations/reviews/numeral-places-audit-2026-12-08.md`, which waits for walk's use of the checker's types (P-12). Workaround: bind the numeral at the type first, `w: ZZ64 = 1`.; they lost: result; its numeral reaches the place marked, and `LHSEvaluator.forLValue` keeps its default (`Numerals.plain`, `interpreter/evaluator/LHSEvaluator.java:270`, at 0c906b96d7). A generic infers from it alone. No pass gathers the other results. Cells case.2, tc.2, lbl.3, if.11, if.7 and lst.9 of `explorations/reviews/numeral-places-audit-2026-12-08.md`. R-1296 holds `if` and `try` of numerals. Wor...

## Row 1318, rewritten (claim, class, reproducer, notes)

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a tuple assignment converts no numeral at its variables' types: `(c, d) := (1, 0.5)` for `var d: QQ` is refused, 'Type mismatch assigning 0.5:RR64 (type RR64) to d (type QQ)'; also at `NN32`, where a single assignment converts
- Claim at the base: on both paths a tuple assignment converts no numeral at its variables' types: `(c, d) := (1, 0.5)` for `var d: QQ` is refused, 'Type mismatch assigning 0.5:RR64 ...' under walk and 'Could not assign an expression of type RR64 to variable d of type QQ.' compiled; also at `NN32`
- Reproducer: `ProjectFortress/tests/XXXTupleAssignNumeralsWalk.fss`
- Notes now: Walk runs no desugaring of a tuple assignment (`Shell.useInterpreterLibraries` sets `setScala(false)`, so `PreTypeCheckDesugarer` skips `AssignmentAndSubscriptDesugarer`; `PreDisambiguationDesugaringVisitor`'s rewrite is off on both paths). `Evaluator.forAssignment` (`interpreter/evaluator/Evaluator.java:121-181`, at c065187c33) assigns the elements of the evaluated tuple, where the numeral has taken its default; the step that drops its conversion is not traced. A single assignment converts (`LHSEvaluator.java:100-116`). The compiled path converts (`one_library_tests/TupleAssignNumeralsCompiled`). Workaround: one assignment for each variable.
- The notes gained: Walk runs no desugaring of a tuple assignment (`Shell.useInterpreterLibraries` sets `setScala(false)`, so `PreTypeCheckDesugarer` skips `AssignmentAndSubscriptDesugarer`; `PreDisambiguationDesugaringVisitor`'s rewrite is off on both paths). `Evaluator.forAssignment` (`interpreter/evaluator/Evaluator.java:121-181`, at c065187c33) assigns the elements of the evaluated tuple, where the numeral has taken its default; the step that drops its conversion is not traced. A single assignment converts (`LHSEvaluator.java:100-116`). The compiled path converts (`one_library_tests/TupleAssignNumeralsCompiled`).; they lost: The desugaring before name binding, which both paths run, rewrites `(c, d) := e` as an untyped tuple binding of `e` to temporaries and one assignment each (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:531-546`, at 0c906b96d7), so each numeral takes its default at the binding. A single assignment converts: `q := 0.5`.

## Row 1319, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a generic call whose type parameter a numeral and an `NN32` value fix runs at `ZZ64`, where the numeral converts into `NN32`: `pickb(u, 1)` …
- Claim at the base: under walk a generic call whose type parameter a numeral and an `NN32` value fix runs at `ZZ64`, where the numeral converts into `NN32`: `pickb(u, 1)` for `pickb[\T\](a: T, b: T): T = b` and `u: NN32` answers the `ZZ64` 1
- Reproducer: `ProjectFortress/tests/NumeralMeetingRuleWalk.fss`
- Notes now: fixed `0bd4e6a5b`; full text: history, R-1319
- The notes gained: fixed `0bd4e6a5b`; full text: history, R-1319; they lost: siblings: 977, 978. `Numerals.forInference` gives inference each numeral at its default (`interpreter/evaluator/values/Numerals.java:643-650`, at 0c906b96d7), and promotion meets an `NN32` and a `ZZ32` at `ZZ64`, P-74's own example. Compiled, the checker types the call at a union (R-978) and the run answers the `ZZ32` 1. Workaround: `n: NN32 = 1`, then `pickb(u, n)`.

## Row 1320, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a numeral passed to a varargs parameter converts by its default's run-time type, not from its value: `vq(0.5, 1)` for `vq(xs: QQ...)` …
- Claim at the base: under walk a numeral passed to a varargs parameter converts by its default's run-time type, not from its value: `vq(0.5, 1)` for `vq(xs: QQ...)` stops, 'Unification error: ... (v:QQ) got arg 0.5:RR64 of type RR64', and so does `vn(5, 6)` at `NN32...`; compiled, both convert
- Reproducer: `ProjectFortress/tests/NumeralVarargsConvertsWalk.fss`
- Notes now: fixed `0bd4e6a5b`; full text: history, R-1320
- The notes gained: fixed `0bd4e6a5b`; full text: history, R-1320; they lost: `NonPrimitive` puts `Numerals.plain(arg)` into the varargs array (`interpreter/evaluator/values/NonPrimitive.java:247`, at 0c906b96d7), so the array's `put` sees the default: a `ZZ32` coerces into `RR64` (`vr(1, 2)` runs), a `RR64` into `QQ` and a `ZZ32` into `NN32` do not. Workaround: pass values of the element type.

## Row 1321, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk a list display of numerals at a declared `List` type is built at its numerals' defaults and refused: `l: List[\RR64\] = <\|1, 2\|>`, 'RHS …
- Claim at the base: under walk a list display of numerals at a declared `List` type is built at its numerals' defaults and refused: `l: List[\RR64\] = <\|1, 2\|>`, 'RHS expression type ArrayList[\ZZ32\] is not assignable to LHS type List[\RR64\]', and at `List[\QQ\]` and `List[\NN32\]`; compiled, each binds
- Reproducer: `ProjectFortress/tests/NumeralListDisplayDeclaredWalk.fss`
- Notes now: fixed `0bd4e6a5b`; full text: history, R-1321
- The notes gained: fixed `0bd4e6a5b`; full text: history, R-1321; they lost: siblings: 510, 511, 20. A display is the varargs operator `opr <\|[\E\] xs: E... \|>` (`Library/List.fsi:114`). Walk infers `E` from the elements' run-time types and fixes no static argument by a declared type (R-510), where the expected type fixes `E`, which the result type mentions. R-20's fix covers radix-point elements at `RR64`. Workaround: `<\|1.0, 2.0\|>`.

## Row 1322, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk an array literal that is a function's body at a declared array return type is returned as a paste, not an array: `f = fa()` for `fa(): …
- Claim at the base: under walk an array literal that is a function's body at a declared array return type is returned as a paste, not an array: `f = fa()` for `fa(): RR64[3] = [1 2 3]` stops, 'Can't infer element type for array construction'
- Reproducer: `ProjectFortress/tests/ArrayLiteralReturnDeclaredWalk.fss`
- Notes now: fixed `0bd4e6a5b`; full text: history, R-1322
- The notes gained: fixed `0bd4e6a5b`; full text: history, R-1322; they lost: siblings: 49, 1025. `Evaluator.forArrayElements` returns the paste (`interpreter/evaluator/Evaluator.java:857-865`, at 0c906b96d7), and only a typed declaration builds it (`LHSEvaluator.forLValue`); the return converts a numeral (`Numerals.atReturn`) but builds no paste. A typed binding of the result builds it: `g: ZZ32[3] = fz()` runs. Workaround: bind the literal to a typed local and return it.

## Row 1324, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the checker leaves the numerals of a `typecase`'s clauses or a `label`'s body and exits at their numeral types: `y = typecase …
- Claim at the base: against the one library the checker leaves the numerals of a `typecase`'s clauses or a `label`'s body and exits at their numeral types: `y = typecase s of String => 4 else => 5.5 end` is typed `OR(RadixPointNumeral[\2,1,10,55\],NaturalNumeral[\1,10,4\])`; so is such a label, which binds the `ZZ32` 4
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryNumeralTypecaseLabel.test`
- Notes now: fixed `ea661910b`; full text: history, R-1324
- The notes gained: fixed `ea661910b`; full text: history, R-1324; they lost: siblings: 1296, 963, 340. `defaultNumeral`, `joinNumerals`, `joinInto` and `numeralResult` (`scala_src/typechecker/impls/Functionals.scala:1454-1625`, at 0c906b96d7) match `If`, `CaseExpr`, `Try`, `Block`, `Do`, `AtomicExpr` and `LetExpr`, not `Typecase` or `Label`. Of `1` and `2` the type is `OR(NaturalNumeral[\1,10,1\],NaturalNumeral[\1,10,2\])`, a numeral type that P-174 gives no variable. T...

## Row 1325, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the checker instantiates a generic call at a union of numeral types where its argument is an `if` of two numerals: `idg(if c …
- Claim at the base: against the one library the checker instantiates a generic call at a union of numeral types where its argument is an `if` of two numerals: `idg(if c then 4 else 5.5 end)`, the identity at `T`, is typed `OR(RadixPointNumeral[...],NaturalNumeral[\1,10,4\])` and answers the `ZZ32` 4, not `RR64` 4.0
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryNumeralMeetingRule.test`
- Notes now: fixed `ea661910b`; full text: history, R-1325
- The notes gained: fixed `ea661910b`; full text: history, R-1325; they lost: siblings: 978. Inference takes `T` from the `if`'s own type; `defaultAtUnfixed` (`scala_src/typechecker/impls/Functionals.scala:1636-1641`, at 0c906b96d7) defaults a join only where its type is already below the parameter's. Walk answers the `ZZ32` 4 too, by R-1317. Workaround: `4.0`.

## Row 1326, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses a list comprehension of a numeral at a declared element type other than its default: `l: List[\RR64\] = …
- Claim at the base: against the one library the checker refuses a list comprehension of a numeral at a declared element type other than its default: `l: List[\RR64\] = <\| 1 \| j <- 0#2 \|>` gives 'Right-hand side has type List.List[\Any\], but declared type is List.List[\RR64\].', also at `QQ`; walk binds both
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryNumeralComprehension.test`
- Notes now: fixed `ea661910b`; the checker's half; the compiled run dies at R-1352 for any element type; full text: history, R-1326
- The notes gained: fixed `ea661910b`; the checker's half; the compiled run dies at R-1352 for any element type; full text: history, R-1326; they lost: The checker instantiates the comprehension's big operator at its bound, `Any`, and at the expected type only where the comprehension at the bound does not fit it (`inference.tex`, the revision box after "A Numeral Whose Conversions Tie"); the body's numeral is typed without the element type, so the instance at `RR64` does not take it. Not traced further. Workaround: `1.0`.

## Row 1327, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the checker types an untyped array literal of numerals beside a typed value at a union with the numerals' own types: `a = [k 2 …
- Claim at the base: against the one library the checker types an untyped array literal of numerals beside a typed value at a union with the numerals' own types: `a = [k 2 3]` for `k: ZZ32` is an `Array1[\OR(ZZ32,NaturalNumeral[\1,10,2\],NaturalNumeral[\1,10,3\]),0,3\]`, where the numerals convert into `ZZ32`
- Reproducer: `ProjectFortress/one_library_tests/NumeralArrayLiteralMixedElement.test`
- Notes now: fixed `ea661910b`; full text: history, R-1327
- The notes gained: fixed `ea661910b`; full text: history, R-1327; they lost: siblings: 1295, 1151, 978. `numeralsAtDefault` (`scala_src/typechecker/impls/Misc.scala:1002-1027`, at 0c906b96d7) converts only where every element is a numeral, and the element type is the join of the elements' types; P-174 lets no static argument hold a numeral type. R-1295 holds the refusal at a declared type. The code generator stops first (R-1245). Workaround: declare the type.

## Row 1328, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled against the one library a negated numeral at `QQ` loses its sign, with no error: `q: QQ = -0.5` runs as `1/2` and `q: QQ = -3` as `3`, where …
- Claim at the base: compiled against the one library a negated numeral at `QQ` loses its sign, with no error: `q: QQ = -0.5` runs as `1/2` and `q: QQ = -3` as `3`, where walk gives `-1/2` and `-3`; at `ZZ64`, `ZZ`, `RR64` and `RR32` the sign holds
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryNegatedNumeralAtQQ.test`
- Notes now: fixed `ea661910b`; full text: history, R-1328
- The notes gained: fixed `ea661910b`; full text: history, R-1328; they lost: Read in the code: at a library type the checker converts a negated numeral through the type's coercion over its four numbers, which carry no sign; only at a program's own type does it apply the prefix minus (`CoercionOracle.buildNonTuple`, `scala_src/typechecker/CoercionOracle.scala:208-219`, at 0c906b96d7). The code generator signs a JVM constant itself (`compiler/codegen/CodeGen.java:2550-256...

## Row 1330, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (tools).
- Claim: `fortress typecheck`, and a `.test` file's `typecheck` key, check a program without the numeral fold, so they refuse what `fortress compile` accepts: …
- Claim at the base: `fortress typecheck`, and a `.test` file's `typecheck` key, check a program without the numeral fold, so they refuse what `fortress compile` accepts: `q: QQ = -0.5` gives 'Right-hand side has type RR64, but declared type is QQ.', and `[-1 2 3]` at `ZZ32[3]` a union element type
- Reproducer: `ProjectFortress/one_library_tests/TypecheckFoldsNumerals.test`
- Notes now: fixed `c15600203`; full text: history, R-1330
- The notes gained: fixed `c15600203`; full text: history, R-1330; they lost: siblings: 1295. `PhaseOrder.typecheckPhaseOrder` has no `INTEGERLITERALFOLDING` (`compiler/phases/PhaseOrder.java:108-114`, at 0c906b96d7), nor has `desugarPhaseOrder` (`:116-123`); `compilerPhaseOrder` has it (`:138-148`). R-1295's negated half shows only so, and its `XXX` test uses the `typecheck` key; 66 `.test` files of the compiled folders use that key. Workaround: check with `compile`.

## Row 1333, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a compiled call of an api declaration that the api's cover drops below a generic declaration names the dropped one and dies 'NoSuchMethodError': …
- Claim at the base: a compiled call of an api declaration that the api's cover drops below a generic declaration names the dropped one and dies 'NoSuchMethodError': `f(3)` with an api's `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T`, its component declaring only the generic; walk prints its value
- Reproducer: `ProjectFortress/compiler_tests/GenericCoverCall.test`
- Notes now: fixed `c27be3936`; full text: history, R-1333
- The notes gained: fixed `c27be3936`; full text: history, R-1333; they lost: siblings: R-1098, R-1332. The export check's cover drops `f(x: ZZ32)` and asks the component for the generic alone, but `CodeGen.apiDeclarationAbove` answers null where either declaration is not plain (`plainForCover`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1920-1944`, at 690f0eaa69), so the call names `f(FZZ32)`, which the component lacks. Linked, both libraries; w...

## Row 1334, closed as FIXED

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the checker refuses an array literal of numerals inside a tuple bound at a tuple type naming a wider element type: `t: …
- Claim at the base: against the one library the checker refuses an array literal of numerals inside a tuple bound at a tuple type naming a wider element type: `t: (RR64[2], ZZ32) = ([1 2], 3)`, 'Right-hand side has type (Array1[\ZZ32,0,2\], NaturalNumeral[\1,10,3\]), but declared type is (Array1[\RR64,0,2\], ZZ32).'
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryNumeralArrayInTuple.test`
- Notes now: fixed `ea661910b`; full text: history, R-1334
- The notes gained: fixed `ea661910b`; full text: history, R-1334; they lost: siblings: R-1151, R-1323, R-1245. R-1151's refusal at a tuple's element, at the top level and in a block; a tuple binding, `(a, n): (RR64[2], ZZ32) = ([4 5], 6)`, gives R-1151's own message. At `ZZ32[2]` the checker passes the tuple and the code generator stops, 'Can't compile ArrayElements' (R-1245). Walk builds both forms (R-1323).

## Row 1335, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a closure in a generic declaration that captures, unread, a local whose type names a size the closure does not otherwise name dies when it …
- Claim at the base: compiled, a closure in a generic declaration that captures, unread, a local whose type names a size the closure does not otherwise name dies when it is made: 'NoSuchMethodError' on the closure class's `<init>`. The unread capture is R-983's, of a local named `n`, `m`, `r` or `v` beside a numeral
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunClosureSizedCapture.test`
- Notes now: fixed `c27be3936`; full text: history, R-1335
- The notes gained: fixed `c27be3936`; full text: history, R-1335; they lost: siblings: R-983. `check[\nat a, nat b\]` with `v: Vector[\RR64,b\]` and `for i <- 0#a do e[i] := 2.0 end`: '... ShpCaptureV$\=fn@9\!9-18?3?.<init>(...FRR64,3?, ...FRR64,5?)'. `forFnExpr` names the class by the sizes `fvt.freeVarTypes` finds in the body (`a`); `getFreeVars` adds a captured local's type only when it is a bare type variable (`compiler/codegen/CodeGen.java`, at 690f0eaa69). Walk pr...

## Row 1363, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `v[:] := w` on two vectors dies, 'AbstractMethodError: Receiver class __DefaultVector⟦FRR64,3⟧ does not define or …
- Claim at the base: compiled against the one library, `v[:] := w` on two vectors dies, 'AbstractMethodError: Receiver class __DefaultVector⟦FRR64,3⟧ does not define or inherit ... Indexed⟦FRR64,FZZ32⟧ \=_\{_\}(TrivialOpenRange)': the narrowing bridges of `Array`'s class do not reach `Array1`'s
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunWholeVectorAssign.test`
- Notes now: fixed `c27be3936`; full text: history, R-1363
- The notes gained: fixed `c27be3936`; full text: history, R-1363; they lost: siblings: R-1170, R-1234, R-1357. `ReadableArray`'s class holds `Indexed _{_}(TrivialOpenRange)` and `Array`'s holds `ReadableArray _{_}(TrivialOpenRange)`, but `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }` (`Library/FortressLibrary.fss:2610-2611`), so `Array1`'s class extends `Indexed1`'s and neither bridge reaches `Vector`'s; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` throug...

## Row 1364, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a dispatch method's arm whose return type names its trait's static parameters casts wrongly: `seq(names)` over a …
- Claim at the base: compiled against the one library, a dispatch method's arm whose return type names its trait's static parameters casts wrongly: `seq(names)` over a `String...` dies, 'ClassCastException: SimpleMappedSeqGenerator⟦FZZ32,String⟧ cannot be cast to ... ⟦String,F⟧', in `seq⟦String⟧`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunSeqOverStrings.test`
- Notes now: fixed `c27be3936`; full text: history, R-1364
- The notes gained: fixed `c27be3936`; full text: history, R-1364; they lost: siblings: R-1278, R-1279. R-1278's fix casts to the dispatcher's range where the arm's return type names the arm's own static parameters (`OverloadSet.java:2102-2128`, `namesStaticParameter`), not its trait's: here `MappedGenerator[\E,F\]`'s `seq(self): SimpleMappedSeqGenerator[\E,F\]` (`Library/FortressLibrary.fss:4028`), the loader writes the dispatcher's `E` for the trait's `E` and leaves `F...

## Row 1366, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker crashes, 'ClassCastException: NamedOp cannot be cast to Id' (`SNodeUtil.alphaRenameTypeSchema`), comparing a declaration whose type has an `opr` static parameter: `pick[\opr ODOT\](x: OpBox[\ODOT\])` beside `pick(x: Shape)`, or an object `OpBox[\opr ODOT\]` with a trait's method
- Reproducer: ProjectFortress/compiler_tests/XXXOprArmDispatch.test
- Notes: siblings: R-366, R-1157. Stack: `SNodeUtil.scala:197`, `TypeSchemaAnalyzer.subtypeEDInner` (`:167`), `OverloadingOracle.lteq` (`:71`), at `ac5c0f3140`. `object Op[\opr ODOT\]() end` (`compiler_tests/OprParamOnlyObjectCompiled`) compiles. Walk runs both forms, its dispatch apart (R-1367). So a dispatch arm whose return type names an `opr` static parameter is not reached compiled.

## Row 1367, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call dispatched over a plain declaration and one generic in a `bool` or `opr` static parameter runs the plain one where the generic one is more specific: `pickO(o)` for an `OpBox[\+\]` runs `pickO(x: Shape)`, not `pickO[\opr ODOT\](x: OpBox[\ODOT\])`
- Reproducer: ProjectFortress/tests/XXXGenericArmBoolOprWalk.fss
- Notes: siblings: R-761, R-1157. The same at `pickB[\bool b\](x: BoolBox[\b\])`: 'FAIL: a ZZ32: 1 =/= a ZZ32: 2', at `2ac58ab65c`. A type parameter in the same shape runs the generic arm on both paths (rung S's probe `TypeArmTag`, PASS on each). The compiled checker refuses the bool form (R-307) and crashes on the opr one (R-1366). Walk's choice (`values/OverloadedFunction.java`) is not traced.

## Row 1368, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a dotted call at a pair's elements on a generic trait that an object instantiates at the pair dies, 'NoSuchMethodError: … Grid⟦Tuple⟦FZZ32,FZZ32⟧⟧.pick(FZZ32, FZZ32)', where the trait also declares the method at two parameters; walk runs the body at the pair
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryRunTupleElementsThroughGenericTrait.test
- Notes: siblings: R-1171, R-1056. `Grid[\J\] extends Getter[\J\]`, with `Getter`'s `pick(i: I)` and `Grid`'s `pick(i: ZZ32, s: String)`: `g.pick(1, 2)` names the method at the elements (`CodeGen.callTakesTupleBoxed` is false beside the two-parameter one), which the class loader writes in a class instantiated at the tuple, never in an interface (`runtimeSystem/Instantiater.java:109-165`), and which R-1171's fix writes only where a trait's own `extends` clause fixes the tuple (`CodeGen.tupleElementsMethods`). The same on the base c065187c33 and at da4f875a0d. Linked by `OneLibraryRunTupleElementsThroughGenericTraitLink.test`. Workaround: no overload at two parameters.

## Row 1369, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a value that a call returns at a size the call opens dies at a later use: `w = filled(reflect(n))`, `filled[\nat k\](v: N[\k\]): Vector[\RR64,k\]`, then `\|w\|` 'ClassCastException … to ReadableArray1⟦FRR64,0,n#1⟧' and `w[0] := 2.5` 'IncompatibleClassChangeError'; walk runs
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryRunOpenedSizeResult.test
- Notes: siblings: R-1173, R-751. R-1173's fix instantiates the call when it runs and casts its answer to its nearest supertype naming no opened size (`CodeGen.openedSizeCall`, `supertypeNamingNoOpenedSize`, at da4f875a0d), but the checker types `w` at `Vector[\RR64,n#1\]`, and a later dotted or functional call on it writes the opened size into the class that it names. A generic call that opens it again runs, as `sizeOf(w)` for `sizeOf[\nat k\](v: Vector[\RR64,k\])`. On the base c065187c33 the call itself died, before REACHED. Linked by `OneLibraryRunOpenedSizeResultLink.test`. Workaround: return the value at a type that names no size, as C4's `view` does.

## Row 1370, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a call that opens a value to its size as a juxtaposition operand: `"size " sizePlus(1, reflect(n))` for `sizePlus[\nat k\](x: ZZ32, v: N[\k\])`, 'is not applicable to an argument of type (ZZ32, NatReflect.NatParam)'; bound to a variable first, it compiles; walk runs it
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryOpenedSizeAsOperand.test
- Notes: siblings: R-751, R-1173. 'Could not check call to function sizePlus - [\n#k\](ZZ32, NatReflect.N[\n#k\])->ZZ32 is not applicable …'. The same with a `String` or a type parameter's argument beside the opened one, as a `println` operand; `k1 = sizeZ(z, reflect(n))` and `k2: ZZ32 = sizeZ(2, reflect(n))` compile and run. Not traced: the retyping of a call written as an operand against each declaration's parameter type (P-51) may not open the value. The same on the base c065187c33 and at da4f875a0d. Workaround: bind the call's value to a variable first.

## Row 1371, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: compiled against the one library, `array[\(ZZ32,String)\](m)` at a size `m` computed at run time dies, 'ClassCastException: … PrimitiveArray⟦ConcreteTuple⟦FZZ32,String⟧,3⟧ cannot be cast to … Array⟦Tuple⟦FZZ32,String⟧,…⟧'; walk makes and reads the array
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryRunOpenedSizeTupleElement.test
- Notes: siblings: R-1173, R-1353. R-1173's fix instantiates `__arr1` when the call runs through `RTHelpers.loadClosureClass`, which names the instance by each descriptor's Java class (`RTTI.className`, `compiler/runtimeValues/RTTI.java:55-60`, at da4f875a0d): a tuple's descriptor names `ConcreteTuple⟦…⟧` where the code generator names the type `Tuple⟦…⟧`, so the array's class is not below `Array⟦Tuple⟦…⟧,…⟧`. An arrow type's names `AbstractArrow⟦…⟧` (read, not run). On the base c065187c33 the call died at load, 'NoClassDefFoundError: n#1$RTTIc' (R-1173). Linked by `OneLibraryRunOpenedSizeTupleElementLink.test`. Workaround: an array of a trait or object type.

## Row 1372, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker reports an unreachable `typecase` tuple clause at a span that ends outside the program, at the selector's type: `typecase 3 of (String, ZZ32) => ...` in `Compiled5.r.fss` is reported at `16:3-.../LibraryBuiltin/CompilerBuiltin.fsi:210:16`, the declaration of `ZZ32`
- Reproducer: `ProjectFortress/compiler_tests/XXX5r.test`
- Notes: Before the selector took its default (R-963) the span ended at 'Compiler internal generated.:0:0', the numeral type's own; at a selector of a library type it ended so on the base too, `tests/typecaseTest.fss:36:10-.../CompilerBuiltin.fsi:401:16`. The message is signalled at the clause's pattern, `signal(tp, ...)` in `getTypeAndIdTyList` (`scala_src/typechecker/impls/Misc.scala`); where the pattern's span takes its end is not traced. The team's test pins the span.

## Row 1373, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker keeps a numeral's own type in an untyped join or at a type parameter beside a value whose type neither takes the numeral nor lies below its default: `if c then "s" else 1 end` is `OR(NaturalNumeral[\1,10,1\],String)`, so a `typecase` on it refuses its `ZZ32` clause
- Reproducer: `ProjectFortress/compiler_tests/XXXTypecaseSelectorNumeralBesideValue.test`
- Notes: siblings: 1324, 1327. `numeralMeeting` (`scala_src/typechecker/impls/Functionals.scala`, at 9b3313e1dd) meets the numerals with the typed results only at the typed results' join where each numeral converts into it, or at the numerals' default where it holds each typed result; else their union keeps the numeral type. So at the base. `k: ZZ32` beside `2.5` gives `OR(RadixPointNumeral[\2,1,10,25\],ZZ32)`, also as `[k 2.5]`; `pickb(u, -1)` for `u: NN32` runs at the `ZZ32` -1 (`tests/NumeralMeetingRuleWalk.fss:33`, climb batch 39b's step 7). Walk takes the `ZZ32` clause and meets at `ZZ64`. Workaround: bind the numeral at a typed variable first.

## Row 1374, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses a folded quotient of integer numerals at a float type as a call's argument, or with an operand wider than its precision: `f(7/2)` for `f(x: RR64)`, 'RR64->RR64 is not applicable to an argument of type QQ.', and `9007199254740993/2` at `RR64`
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryFoldedQuotientBeyondBinding.test`
- Notes: siblings: 1316. `foldedQuotientAt` (`scala_src/typechecker/STypeChecker.scala`, at 9b3313e1dd) converts `n / d` only where an expression is checked against its declared type, and only where both operands are exact in that type, 53 or 24 bits, as the fold writes `p.0 / d` (F-339); an argument is checked without its parameter type. The revision box of "Literals" rounds the constant once where a floating-point type is declared, and a parameter type fixes a type. Walk refuses both (R-1316). Workaround: write `3.5`.

## Row 1375, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses, at `RR32`, a constant that the numeral fold makes negative with a radix point: `r: RR32 = 0.25 - 0.75` gives 'Right-hand side has type RR64, but declared type is RR32.', where the numeral `-0.5` converts
- Reproducer: `ProjectFortress/one_library_tests/XXXFoldedNegativeConstantAtRR32.test`
- Notes: siblings: 956, 1179, 1328. The fold writes a negative constant with a radix point as prefix minus on a parenthesized numeral (`IntegerLiteralFoldingVisitor.written`, `compiler/desugarer/IntegerLiteralFoldingVisitor.java`), where a written `-0.5` becomes one numeral; the step that types the written form `RR64` is not traced. A single assignment and a tuple assignment are refused alike: `r := 0.25 - 0.75`, 'Could not assign an expression of type RR64 to variable r of type RR32.'. With rung N's checker commits of climb batch 39b in the tree, its `XXX` test stays an expected failure ('Saw expected failure', the gather's run on the merged tree). Workaround: write the numeral, `-0.5`.

## Row 1376, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk a constant that the numeral fold makes and that rounds to an infinity at `RR64` is that infinity, with no error: `(1.5 TIMES 10^400) + d` for `d: RR64 = 1.0` prints `Infinity`, and `e: RR64 = -1.5 TIMES 10^400` binds `-Infinity`
- Reproducer: none
- Notes: siblings: 980, 1316. The fold makes each one exact constant, which converts as a numeral does (P-173): into its default at the operand, into `RR64` at `e`'s place, where the text refuses a numeral that rounds to an infinity. Walk's refusal of R-980's numeral (`Numerals.atDefault`, `interpreter/evaluator/values/Numerals.java`) does not reach them: under walk the base and rung W's code print `operand: Infinity` and `typed: -Infinity` (`compile-ladder/rung-walk-numeral-places/REPORT.md`, section 7). Not traced. R-980's notes gave the same on the compiled path at climb batch 30; not run since the checker's `infiniteDefaults`.

## Row 1377, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/AnyListElementTypeWalk.fss:13` is ill-typed under the static rules, which walk does not check: `\|c\|` for `c = a \|\| <\|[\String\] "x"\|>`, an `AnyList`, which declares no `\|_\|` and is opened only where its listed `List[\E\]` is expected, so the compiled checker refuses the program
- Reproducer: `ProjectFortress/tests/AnyListElementTypeWalk.fss`
- Notes: siblings: 1274. Step 7 of climb batch 39b's gate, one library, the program's one error: 'Could not check call to operator \|_\|' at `:13`, each declaration 'not applicable to an argument of type List.AnyList.'. `AnyList` declares only `\|\|` (`Library/List.fsi:57-60`; P-151), and a value of it is opened to `List[\E\]` only where that type is expected (`Specification/appendices/changes.tex:1714-1716`), where `\|_\|` takes an `Indexed` or a `Generator`. Walk dispatches on the run-time `List`. Fix: respell the line at its static types, keeping the value it checks.

## Row 1378, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker refuses a numerals' array literal as a call's argument at a parameter of a wider element type: `sumA([1 2 3])` for `sumA(a: RR64[3])`, 'Array1[\RR64,0,3\]->String is not applicable to an argument of type Array1[\ZZ32,0,3\].'; walk builds it at `RR64`
- Reproducer: `ProjectFortress/tests/ArrayLiteralArgument.fss`
- Notes: siblings: 1374, 1151, 1245. Step 7 of climb batch 39b's gate, one library, the program's one error, at `:18`. A parameter's type fixes a type (P-173), and a literal's numerals stand at its element type, as at a typed binding, where the checker converts them since R-1151's fix (`one_library_tests/NumeralArrayLiteralWiderElement`); an argument is checked without its parameter type, as R-1374's folded quotient is. Past the checker the code generator stops at the literal (R-1245). Workaround: bind the literal at the parameter's type first.

## Row 1379, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: compiled against the one library, a generic call at a tuple parameter `(T, T)` with a `ZZ32` and a `ZZ64` value runs with the `ZZ32` element unconverted: `tupS((z, w))` for `tupS[\T\](p: (T, T))` gives '3 : ZZ32, 4 : ZZ64', where walk and the compiler's prelude give `ZZ64` for both
- Reproducer: `ProjectFortress/tests/InferTupleMixedWidthsWalk.fss`
- Notes: siblings: 1249, 395. Step 7 of climb batch 39b's gate: under one, 'run exit 1: FAIL: J18/0:3 : ZZ32, 4 : ZZ64 =/= J18/0:3 : ZZ64, 4 : ZZ64; a ZZ32 and a ZZ64 through a tuple parameter (T, T)'; under the prelude the program passes. P-74: the call instantiates `T` at the narrowest type into which every element coerces and converts each. Not traced: whether the checker instantiates `T` otherwise against the one library or no conversion of the pair's element is inserted. The run stops there, so the program's `firstR((z, z), (w, w))` case was not reached. Walk converts since R-1249's fix.

## Row 1380, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses the order on pairs whose elements at one position are numerals of two defaults: `(1,2) < (1,2.5)`, 'Could not check call to operator <', the pair order `[\A, B\]((A, B), (A, B))` not applicable to the pairs of numeral types; walk gives `true`
- Reproducer: `ProjectFortress/tests/TupleOrderMixedWalk.fss`
- Notes: siblings: 1211, 1373. Step 7 of climb batch 39b's gate, both libraries, 2 errors, at `:6` and `:7`. A type parameter that numerals alone fix takes the narrowest default that holds them all (P-173), so `B` is `RR64` from 2 and 2.5, as F-457's meeting rule gives a type parameter's numerals; here they stand as elements of a pair at a tuple parameter, which the rule does not reach (not traced). Review-queue item 527 answered `true`, which walk gives since R-1211's fix (`Library/FortressLibrary.fsi:2815`). Workaround: write `2.0`.
