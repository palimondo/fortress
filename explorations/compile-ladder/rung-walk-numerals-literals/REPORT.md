# Rung W2: walk's numerals, sizes and literals

problem: the rows of climb batch 39's runs, the plan-40 probes and run 1 of this batch that the record sends to walk's numerals and literals: R-1361 (`explorations/run-c5/fable/probes/FableExtendsSize.fss:14`), R-1433 (`explorations/compile-ladder/plan-40/decision-d/apl/probes/WitOprOther.fss:4`), R-1376, R-1399, R-1384, R-1400, R-1412, R-1413, R-1431 (`ProjectFortress/tests/CovariantCollectionArmsWalk.fss:88` at the base), and P-185's walk half (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1051` at the base).
spec: `Specification/basic/expressions/literals.tex`, "Literals" (a numeral converts where it stands, is refused where it rounds to an infinity); `Specification/basic/inference.tex:365-548`, "A Numeral Whose Conversions Tie"; `Specification/basic/expressions/aggregate.tex:117-201`, "Array Expressions" (an untyped literal's type, its pasting); `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters" (sizes computed from sizes); the grammar `Specification/basic/expressions/aggregate.tex:27` gives a literal's static arguments no meaning, P-185 does.
precedent: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/NonPrimitive.java:282` (a parameter binds a numeral by `Numerals.atDefault`); `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java:150-200` at the base (a numeral is a subclass of its default's value class that carries its site); `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/SingleFcn.java:173` (walk's symbolic size); `ProjectFortress/scala_src/typechecker/impls/Misc.scala:880-897` (the team's checker reads a literal's whole list).
deviation: R-1376's fix is in `MethodClosure.applyInnerPossiblyGeneric` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java:141`) and `Evaluator.receiver` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:608`), which call the existing `Numerals.atDefault`, where the brief named Numerals.java; MethodClosure.java is a file beyond those named.
deviation: R-1399's fix makes a folded quotient a numeral (`Numerals.quotient`, `Numerals.java:330`; `Evaluator.forOpExpr`, `Evaluator.java:1188`), where the brief named `NonPrimitive.buildEnvFromParams`, which converts it unchanged (`NonPrimitive.java:266-267`).
deviation: R-1412's fix is in `Numerals.pasteElements` (`Numerals.java:390`), so that `pasteDefault` no longer keeps the paste; the untyped binding's refusal (`LHSEvaluator.java:276` now) is unchanged.
deviation: the tests are named by topic (`ExtendsClauseSizeArithWalk`, `OprReturnSizeArithWalk`), not by the probes' names; P-185's plain test has no `.test` file, which a plain walk test does not need, and a third refusal, of a list of the wrong length, has a test of its own (`ArrayLiteralWholeStaticArgsCountWalk`); R-1376 has four refusal tests, the brief's operand, the row's negated binding, a receiver and a numeral as written at an operand.
historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvalType.java:467`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:608`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:195`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java:141`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FunctionClosure.java:214`.

Branch `wip/rung-walk-numerals-literals`, cut from the base 0f595ad34f, seeded from `/home/user/fortress-base40b` (the seeding script exited 0). One launch of this role worked the rung.

## 1. What changed and why

One row at a time, each with its test first and its own commit:

| Row | Commit | Fix, by file and member | Test |
|---|---|---|---|
| R-1361, R-1433 | 8ef1a94401 | `EvalType.forIntArg`'s `forIntBinaryOp` (`EvalType.java:467-474`): where an operand is a stand-in's symbolic size, it returns `EvalType.symbolicSize` (`:518`), one `SymbolicNat` for each operator and operands, in place of refusing it at `longify` | `ExtendsClauseSizeArithWalk`, `OprReturnSizeArithWalk` (new) |
| R-1376 | dc5cadeca6 | `MethodClosure.applyInnerPossiblyGeneric` (`MethodClosure.java:141`) binds a functional method's `self` through `Numerals.atDefault`, as `NonPrimitive.buildEnvFromParams` binds another parameter; `Evaluator.receiver` (`Evaluator.java:608`) does the same for a dotted call's receiver, at its four sites (`:586`, `:621`, `:1543`, `:1555`) | `NumeralFoldedInfinityAtOperandWalk`, `NumeralFoldedInfinityNegatedWalk`, `NumeralFoldedInfinityAtReceiverWalk`, `NumeralPointInfinityAtOperandWalk` (new, each with a `.test`) |
| R-1399 | 8f9f54517e | `Evaluator.forOpExpr` (`Evaluator.java:1188`) gives a quotient of two integer numerals that the fold left (`quotientNumbers`, `:980`) the value `Numerals.quotient` makes (`Numerals.java:330`): a `QuotientNumeral` (`:223`), the `Ratio` at its default with its exact value as a static numeral's site (`Site(BigInteger, int)`, `:130`), which the existing coercion converts at a float parameter, an array's `init` parameter among them; `defaultRank` gives `QQ` a rank between `ZZ` and `RR64` (`:883`), and `meet` types numerals alone at a quotient's default at the trait `QQ` (`defaultType`, `:893`) | `FoldedQuotientAtParameterWalk` (promoted from `XXXFoldedQuotientAtParameterWalk`, with the row's two `init` cases) |
| R-1384 | 7c2576c12c | `FunctionClosure.applyInnerPossiblyGeneric` (`FunctionClosure.java:212-214`) reads a function expression's declared return type as it reads a function's: the body is evaluated at it and a numeral converts there | `NumeralAtFnExprReturnWalk` (promoted from `XXXNumeralAtFnExprReturnWalk`, with a program type's numeral coercion) |
| R-1400 | 130a789461 | `Evaluator.numeralResults` (`Evaluator.java:831`) takes a folded quotient as a numeral result, and `Numerals.atJoin` (`Numerals.java:457`) ranks it at its default, `QQ`; `atDefaultOf` (`:476`) makes a `QuotientNumeral` for an integer numeral read at `QQ` | `NumeralJoinQuotientWalk` (promoted from `XXXNumeralJoinQuotientWalk`, with a radix-point case) |
| R-1412 | 5a45b6c92d | `Numerals.pasteElements` (`Numerals.java:390`) reads an element that is an array by a stand-in of its element type (`Glue.typeFromGeneric` at `Array1`..`Array3`'s `T`), so `pasteDefault` builds the literal, pasting the arrays | `ArrayPasteUntypedWalk` (promoted from `XXXArrayPasteUntypedWalk`, with arrays that write their element type) |
| R-1413 | 43e362cc89 | `Numerals.meet` (`Numerals.java:916`, `:961-972`): where the narrowest types that hold every value tie and the numerals' default is one of them, they meet there, as a tie that a numeral makes reads it at its default | `ArrayLiteralUntypedWalk` (the case `[k 2.5]` added) |
| P-185's walk half (NEW-W2-1) | ba019dcc3d | `Evaluator.forArrayElements` (`Evaluator.java:1066-1096`) takes one argument as the element type, as before, or `1 + 2 rank` arguments as the whole list, each axis's lower bound and size read by `staticSize` (`:1106`) and checked against 0 and `LHSEvaluator.literalSizes` (`LHSEvaluator.java:195`), which `libraryArrayAt` now shares; any other count is refused | `ArrayLiteralWholeStaticArgsWalk`, `ArrayLiteralWholeStaticArgsSizeWalk`, `ArrayLiteralWholeStaticArgsLowerWalk`, `ArrayLiteralWholeStaticArgsCountWalk` (new) |
| R-1431 | 64cdc68266 | none: `tests/CovariantCollectionArmsWalk.fss:88` respelled through a `typecase` | `CovariantCollectionArmsWalk` |

Why each:

- **R-1361, R-1433.** Walk checks a generic declaration's overloads through its instance at symbolic static arguments (`FGenericFunction.getSymbolic`, `BuildEnvironments.symbolicInstance`). A size computed from such an argument, `p r` in `Blocks[\nat p, nat r\]() extends Sized[\p r\]` or `a b` in `opr juxtaposition[\nat a, nat b\](x: N[\a\], y: N[\b\]): N[\a b\]`, reached `longify`, which refused the symbolic `p` (`EvalType.java:444` at the base). The symbolic result unifies with a size parameter as a symbolic size does (`SymbolicNat.unifyStaticArg`), so `Sized[\n\]` beside `Blocks[\p, r\]` orders as before. One `SymbolicNat` per operator and operands keeps two sizes of one written form one size (P-55). R-1433 was run once after R-1361's fix, as the brief asks: its test passed with no further change, so it closes with R-1361's commit. The same fix makes R-1337's probe pass (section 12).
- **R-1376.** The fold writes `1.5 TIMES 10^400` as one radix-point numeral, and `-1.5 TIMES 10^400` as prefix minus on it (`IntegerLiteralFoldingVisitor.java:236-244`). At `(1.5 TIMES 10^400) + d` and at that prefix minus, the numeral is `self` of `RR64`'s operator: the dispatch chose the declaration at the numeral's default, and `MethodClosure.applyInnerPossiblyGeneric` bound the numeral as `self` with no check, so the native added `Infinity` (traced on the base code by a stack print at `MethodClosure.java:138`, then removed). A numeral as written at an operand did the same (`NumeralPointInfinityAtOperandWalk`), and so did a receiver, `(1.5 TIMES 10^400).asString` (`NumeralFoldedInfinityAtReceiverWalk`). P-173: the receiver is a place that takes the default, and a numeral that rounds to an infinity there is refused.
- **R-1399.** A folded quotient reached a parameter as a plain `Ratio`, which nothing told apart from a `QQ` computed at run time, and no coercion takes a `QQ` into `RR64`. P-173 makes the quotient one exact constant that "converts as a numeral does at a number type, or takes its default"; carried as a numeral of kind `STATIC` with its numerator over its denominator (`denomBase` the denominator, `denomPower` 1), it reaches the existing machinery: `Coercions.coerce` converts it by `RR64`'s coercion from `NaturalNumeral`, and `Numerals.exactAt` rounds `num/den` once (`numeralToDouble(mag, den, 1)`, the same call as `Numerals.quotientAt`). A binding keeps its default alone (`plain`, the `Ratio`), so `c = 7/2; g(c)` is still refused.
- **R-1384.** `FunctionClosure` read a declared return type only for a `FnDecl`, so a `FnExpr`'s body took its default.
- **R-1400.** `numeralResults` read only literals, so an `if` of `1` and `7/2` was no join of numerals; with the quotient a numeral of rank `QQ`, the taken `1` is read at `QQ`.
- **R-1412.** `pasteDefault` kept the paste where an element was an array, and the untyped binding refused it; the typed path already pastes (`IUOTuple.copyTo`).
- **R-1413.** For `[k 2.5]`, `k: ZZ32`, `meet` admitted `QQ` and `RR64` and found neither narrower, so it returned null and `pasteDefault` took the join, `Number`.
- **P-185.** The base read one argument only; the curator's rule accepts the array type's whole list where it matches the literal.

## 2. The tests: failing on the base, passing after

Each failing run is the harness on the base's code before the edit it tests was first built (`H1=explorations/compile-ladder/rung-inference-walk/harness-one.sh`, from the tree's root).

R-1361 and R-1433, before any edit:

    Expected failure: ExtendsClauseSizeArithWalk red at load, 'IntExpr p evaluated to p (instead of IntNat)'; OprReturnSizeArithWalk red, 'IntExpr a evaluated to a (instead of IntNat)'
    $H1 $PWD/tmp/h1 ProjectFortress/tests/ExtendsClauseSizeArithWalk.fss ProjectFortress/tests/OprReturnSizeArithWalk.fss
    tmp/h1/tests/OprReturnSizeArithWalk.fss:6:61-62:
    IntExpr a evaluated to a (instead of IntNat)
    tmp/h1/tests/ExtendsClauseSizeArithWalk.fss:8:48-49:
    IntExpr p evaluated to p (instead of IntNat)
    Tests run: 2,  Failures: 2,  Errors: 0

The other rows, in one run before any edit (`$H1 $PWD/tmp/h2` over the ten tests and their `.test` files):

    Expected failure: NumeralFoldedInfinityAtOperandWalk red, loads and prints Infinity, its key 'rounds to an infinity at RR64' unmet
    Expected failure: NumeralFoldedInfinityNegatedWalk red, loads and prints -Infinity, its key unmet
    Expected failure: FoldedQuotientAtParameterWalk red, 'Unification error: Closure/Constructor for g param 1 (x:RR64) got arg QQ of type QQ'
    Expected failure: NumeralAtFnExprReturnWalk red, FAIL, kind(c(0)) is ZZ32 where RR64 is asserted
    Expected failure: NumeralJoinQuotientWalk red, FAIL, 'ZZ32 1 =/= QQ 1'
    Expected failure: ArrayPasteUntypedWalk red, 'Can't infer element type for array construction'
    Expected failure: ArrayLiteralUntypedWalk red, FAIL at a8, 'ZZ32 1' where 'RR64 1.0' is asserted
    Expected failure: ArrayLiteralWholeStaticArgsWalk red, 'An array literal's static argument is its element type alone, not [RR64, 0, 3]'
    Expected failure: ArrayLiteralWholeStaticArgsSizeWalk and ArrayLiteralWholeStaticArgsLowerWalk red, refused with the base's message 'element type alone', which their keys do not match

    . interpret tmp/h2/tests/NumeralAtFnExprReturnWalk
    FAIL: J4/0:ZZ32 =/= J4/0:RR64; literals.tex, section "Literals": the numeral 8 at a function expression's declared return type RR64 is an RR64
    F. interpret tmp/h2/tests/ArrayLiteralUntypedWalk
    FAIL: J6/0:ZZ32 1 =/= J8/0:RR64 1.0; a ZZ32 value beside a radix-point numeral meets at RR64
    F. interpret tmp/h2/tests/NumeralFoldedInfinityNegatedWalk
    -Infinity
     Missing expected refusal at load
    F. interpret tmp/h2/tests/ArrayLiteralWholeStaticArgsSizeWalk
     Refused at load, but did not satisfy load_exception_contains; expected
    An array literal's static argument is its element type alone, not [FortressLibrary.RR64,0,4]
    F. interpret tmp/h2/tests/NumeralFoldedInfinityAtOperandWalk
    Infinity
     Missing expected refusal at load
    F. interpret tmp/h2/tests/ArrayLiteralWholeStaticArgsLowerWalk
    An array literal's static argument is its element type alone, not [FortressLibrary.RR64,1,3]
    F. interpret tmp/h2/tests/NumeralJoinQuotientWalk
    FAIL: J6/0:ZZ32 1 =/= J4/0:QQ 1; an if of an integer numeral and the quotient 7/2
    F. interpret tmp/h2/tests/FoldedQuotientAtParameterWalk
    Unification error: Closure/Constructor for g param 1 (x:RR64) got arg QQ of type QQ
    F. interpret tmp/h2/tests/ArrayPasteUntypedWalk
    Can't infer element type for array construction
    F. interpret tmp/h2/tests/ArrayLiteralWholeStaticArgsWalk
    An array literal's static argument is its element type alone, not [FortressLibrary.RR64,0,3]
    Tests run: 10,  Failures: 10,  Errors: 0

The receiver's test, written after the operand's fix and run before the receiver's edit was built (the receiver's code then the base's):

    Expected failure: NumeralFoldedInfinityAtReceiverWalk red, loads and prints Infinity, its key unmet (the receiver's code as the base's: this build holds only the EvalType and MethodClosure edits)
    . interpret tmp/h3/tests/NumeralFoldedInfinityAtReceiverWalk
    Infinity
     Missing expected refusal at load
    Tests run: 1,  Failures: 1,  Errors: 0

and on the old code, `old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches NumeralFoldedInfinityAtReceiverWalk.fss`: `Infinity`, `rc=0`. The written numeral's test, written after the fix, failed on the old code only: `Expected failure (old code, walk): prints Infinity, exit 0, so the harness would see no refusal at load` / `Infinity` / `rc=0`.

The count test, before the P-185 edit:

    Expected failure: ArrayLiteralWholeStaticArgsCountWalk red, refused with the base's message 'is its element type alone, not', which its key does not match (forArrayElements as the base's: not edited yet)
    An array literal's static argument is its element type alone, not [FortressLibrary.RR64,0]
    Tests run: 1,  Failures: 1,  Errors: 0

R-1399's `init` cases were not reached in the failing run, which stops at `g(7/2)`; by hand on the base code (`bin/fortress` before the first build): `Unification error: Closure/Constructor for init param 2 (v:RR64) got arg QQ of type QQ` for `c = [[\RR64\] 1/2 1]` and for `b: RR64[2] = [1/2 1]`. R-1400's radix-point case and R-1384's program-type case were added after their fixes and run on the old code: `FAIL: J6/0:ZZ32 1 =/= J4/0:QQ 1` (the test's first case, which stops it) and, for `fn (u: ZZ32): Digit => 7`, `Cannot find definition for method d given receiver 7: ZZ32`.

Passing: every test above passed in its row's run after its fix (`OK (2 tests)`, `OK (6 tests)` with R-1376's siblings, `OK (1 test)`, ...), and all of them, in `ProjectFortress/tests/`, passed in `ant testSystem` on 64cdc68266, after the last change of code (section 11). The last run of all the rung's tests together, after the last change of code: section 11.

Promoted, old name to new: `XXXFoldedQuotientAtParameterWalk.fss` to `FoldedQuotientAtParameterWalk.fss`, `XXXNumeralAtFnExprReturnWalk.fss` to `NumeralAtFnExprReturnWalk.fss`, `XXXNumeralJoinQuotientWalk.fss` to `NumeralJoinQuotientWalk.fss`, `XXXArrayPasteUntypedWalk.fss` to `ArrayPasteUntypedWalk.fss`.

## 3. Where the fix belongs, and the precedent

All edits are walk's, under `interpreter/evaluator/` (`explorations/coordinator/map/modules-and-phases.md`: walk evaluates the nodes after the shared phases; a fix there changes walk only).

- R-1361: `EvalType.forIntArg` is where walk evaluates a size; the symbolic size is walk's own stand-in (`SingleFcn.java:173`, `BuildEnvironments.java:1048`). Other sites in `EvalType.java` that refuse a symbolic size: one, `longify(Type)` (`:546`), reached only from `nonEmpty` (`:541`), which nothing calls.
- R-1376: R-980's fix put `Numerals.atDefault` at the untyped binding, the top-level cell and a parameter (`compile-ladder/rung-walk-numeral-places/REPORT.md`, "1. What changed and why"); `self` and a receiver were the two places that bind a numeral and lacked it.
- R-1399, R-1400: the numeral classes of `Numerals.java` (a subclass of the default's value class with its site) are the precedent for `QuotientNumeral`; `Numerals.number` (`Site(BigInteger)`) for a static site made from no literal node.
- R-1412, R-1413: `metAt`'s `DummyValue` stand-in of a met type; the dispatch's tie, which reads a numeral at its default (`OverloadedFunction.bestMatchForNumerals`), for the tie in `meet`.
- P-185: the team's checker case reads the whole list (`scala_src/typechecker/impls/Misc.scala:880-897`); `libraryArrayAt`'s extents give the literal's sizes.

## 4. What the specification settles

- A size computed from sizes is a size (`basic/trait-parameters.tex`, "Nat and Int Parameters"); sizes compare by written form (P-55).
- A numeral, and a folded constant, converts where it stands, and is refused where it rounds to an infinity; a receiver and an operand fix its default where the declaration that runs fixes nothing else (`basic/expressions/literals.tex`, "Literals"; P-173).
- A folded quotient that is not whole defaults to `QQ` and converts at a number type from its exact value (P-173); a join of numerals takes the narrowest default (`basic/inference.tex`, "A Numeral Whose Conversions Tie").
- An untyped literal's elements that are arrays are pasted (`aggregate.tex:180-201`), and its elements meet as a type parameter's arguments do (`:136-146`), a tie that a numeral makes read at its default (`inference.tex:389-421`; fork W2).
- A literal's written static arguments: the grammar only (`aggregate.tex:27`); P-185 decides.

## 5. Programs run old against new

Each under walk, the old code through `old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches`, or by `bin/fortress` before the first build, the new by `bin/fortress`, each under `timeout -k 5 120`:

- `FableExtendsSize.fss` (R-1361's probe): old 'IntExpr p evaluated to p (instead of IntNat)'; new rc=0.
- `WitOpr.fss`, `WitOprOther.fss` (R-1433's probes): new `PASS`, `PASS`.
- `ShpMethodSize.fss` (R-1337's probe): old 'IntExpr m evaluated to m (instead of IntNat)' (`ShpMethodSize.fss:8:53-54`); new `PASS`.
- `(1.5 TIMES 10^400) + d`, `e: RR64 = -1.5 TIMES 10^400` in a block: old `operand: Infinity`, `typed: -Infinity`; new 'The numeral 1500…0 with 1 digits after its radix point rounds to an infinity at RR64, its default'. A 401-digit radix-point numeral as written `+ d`: old `written operand: Infinity`; new refused alike. `f: RR64 = 1.5 TIMES 10^400` in a block: old and new refused, 'RHS expression type RR64 is not assignable to LHS type RR64'.
- `fn (u: ZZ32): Digit => 7` for a program's `Digit` with a numeral coercion: old 'Cannot find definition for method d given receiver 7: ZZ32'; new `digit 7`.
- `ProbeArrayLiteralElementType.fss` (R-1413's probe): new `a ZZ32 beside a numeral with a radix point: RR64[2]`, `PASS`.
- `[[\RR64\] 11 12 13; 21 22 23]` (the element type alone at rank 2): old `23.0 RR64`, so that case of `ArrayLiteralWholeStaticArgsWalk` is green on the base too. P-185's whole lists on the base, for record.md: `[[\RR64, 0, 3\] 1 2 3]`, `[[\RR64, 0, 4\] 1 2 3]`, `[[\RR64, 1, 3\] 1 2 3]` and `[[\RR64, 0\] 1 2 3]` are each refused, 'An array literal's static argument is its element type alone, not [FortressLibrary.RR64,0,3]' and so on (section 2). New: a rank-3 whole list `[[\ZZ32, 0, 2, 0, 2, 0, 2\] 1 2; 3 4;; 5 6; 7 8]` reads `8` at `[1,1,1]`, and `[[\ZZ32, 0, 3, 0, 2\] 11 12 13; 21 22 23]` is refused, 'give axis 0 the size 3, where the literal has 2'.

## 6. Sentences of the specification that the change makes false

`grep -rn '~1361\b\|~1433\b\|~1376\b\|~1399\b\|~1400\b\|~1431\b' Specification --include=*.tex` prints nothing; for the other rows:

- `Specification/appendices/changes.tex:5787-5791` (row~1384): "the interpreter leaves a numeral that is the body of a function expression with a declared return type at its default, so fn (u: ZZ32): RR64 => 8 answers the ZZ32 8, where the compiled path answers the RR64 (row~1384); and both leave an expression of numerals alone …". False. True form: "… (row~1408); and both leave an expression of numerals alone …", the clause on the function expression dropped.
- `Specification/appendices/changes.tex:7222-7226` (row~1413): "The interpreter builds an array expression of a typed value beside a numeral that does not convert into the value's type at the join of their types, as [k 2.5] for k: ZZ32 at Number, where the text gives RR64 (row~1413), and one of values none of whose types is narrowest at the join …". False in its first half. True form: "The interpreter builds an array expression of values none of whose types is narrowest at the join of their types, where the text gives their union, since its arrays are instantiated at a named type (row~1414)."
- `Specification/appendices/changes.tex:7227-7230` (row~1412): "It stops on an array expression without a declared type whose elements are arrays, which the text pastes, ``Can't infer element type for array construction'' (row~1412)." False for a literal whose elements are arrays along a row, as `[u v]`, which walk now builds. True form (skeptic's correction): "It builds an array expression whose rows are one-dimensional arrays, as [u; v], as one vector, with or without a declared type, where the text pastes them as rows (row NEW-W2-4's number)." The stop it names remains for `[u 5; v 6]`, whose typed form also fails (NEW-W2-4's notes).

No other sentence: no Appendix I entry or note says how the interpreter treats a folded quotient at a parameter, a numeral at a receiver, a size computed in an `extends` clause, or a literal's whole list (`grep -n -i 'quotient\|infinit\|whole list\|element type alone' Specification/appendices/changes.tex`, read line by line). Rung D edits the specification in this run; these are for the batch after.

## 7. Points to report reached

- Each row's fix, by file and member: section 1.
- Each test failing on the base and passing after, and each promotion: section 2.
- Each line of a test whose asserted value or spelling changed: `tests/CovariantCollectionArmsWalk.fss:88`, before `assert(ms[1][3,2], 2.0, "the comprehension's second matrix, of the other size, in its place")`, after `:88-92`, `second = typecase ms[1] of m43s: Matrix[\RR64,4,3\] => m43s[3,2] else => 0.0 end` and `assert(second, 2.0, …)`, the value 2.0 and the message kept; `tests/NumeralJoinQuotientWalk.fss:1`, the comment line widened to the radix-point case. Lines added and none changed: `FoldedQuotientAtParameterWalk.fss:15-18`, `NumeralAtFnExprReturnWalk.fss:12-14`, `:21-22`, `NumeralJoinQuotientWalk.fss:8`, `:18-19`, `ArrayPasteUntypedWalk.fss:10-11`, `ArrayLiteralUntypedWalk.fss:25-27`.
- A row not small: none.
- A program of the library, of microGPT or of the walk suites that walk refuses after the change: none (section 11).
- Open rows that cite an edited file beyond the section: section 12.
- Sentences of the specification made false: section 6.
- Files edited, for STAGE_BLIND: section 10; a file beyond those named: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java:138-141` (R-1376's `self`).

## 8. Decisions

1. **R-1361: one memoized symbolic size for each operator and operands.** Ways not taken: a fresh `SymbolicNat` at each evaluation, which makes two `Sized[\p r\]` two instances of one type; leaving such a declaration unchecked, as walk does where a stand-in raises (`interpreter.md`'s "makes no stand-in"), which drops the overload check; the unused stubs `SumNat` and `ProdNat`, which have no unification. Evidence: `FType.equals` is identity (`FType.java:332`), and `FTypeGeneric` memoizes an instance by its arguments.
2. **R-1376: the numeral's default at `self` and at a receiver.** Ways not taken: `Numerals.plain` refusing an infinite numeral, which the dispatch computes for every numeral call (`OverloadedFunction.java:2697`) and would refuse `h(1.5 TIMES 10^400)` at a `QQ` parameter; a refusal in the dispatch, `OverloadedFunction.java`, rung W1's file. Evidence: the trace in section 1; P-173's "a receiver" takes the default.
3. **R-1399: the folded quotient a numeral.** Ways not taken: a side table of the `Ratio` objects that folded quotients make, read in `buildEnvFromParams`, whose mark a binding keeps unless every place copies; converting call arguments by the chosen declaration's types in the evaluator, which needs the dispatch's choice. Evidence: P-173, "Any other result is one exact constant that converts as a numeral does"; the existing conversion path works on the numeral unchanged.
4. **R-1384: read a `FnExpr`'s declared return type in `FunctionClosure`.** Way not taken: a desugaring that wraps the body, a phase both paths run.
5. **R-1412: an array element read by its element type.** Ways not taken: reading every element's value, the same type at the cost of the elements; building at the untyped binding alone, which leaves an overloaded call's argument a paste.
6. **R-1413: a tie that a numeral makes, at the numeral's default.** Way not taken: a union, which walk cannot instantiate an array at (R-1414). Evidence: `inference.tex:389-421`; fork W2; the row's notes ("2.5's tie reads RR64").
7. **P-185: the whole list checked against the literal's counted sizes, by axis.** Ways not taken: building at the list's sizes and letting the copy fail, whose message names no axis; accepting a list and ignoring its bounds, which the rule refuses. The order of the list's sizes is the array type's, rows first (`LHSEvaluator.literalSizes`), pinned by a two-by-three literal in the test.
8. **Test names by topic,** not the probes' names, as `tests-writing.md` asks ("Names, comments, citations"); the brief's "under its own name" read so.
9. **R-1337 left open** although its probe passes (fork X3; section 12).
10. **NEW-W2-3 filed with no compiled test.** Ways not taken: an expected-failure pair in `one_library_tests/`, whose plain link test turns red the moment the checker refuses the program, possibly by rung N's change in this same run; a fix in the checker, rung N's files. Evidence: the brief's "Files", "Not: … the checker, C's and N's".

## 9. Defects, each with its home

- R-1361, R-1433, R-1376, R-1399, R-1384, R-1400, R-1412, R-1413: home 1, each repaired, asserted in the gated tests of section 1.
- A numeral as written with a radix point at an operand, `100…0.0 + d`, was `Infinity` (R-980's sibling at an operand): home 1, `NumeralPointInfinityAtOperandWalk`; no row (R-980 is closed, and R-1376 names folded constants).
- A folded constant at a dotted call's receiver was `Infinity`: home 1, `NumeralFoldedInfinityAtReceiverWalk`, within R-1376's claim ("a constant that the numeral fold makes … is that infinity").
- P-185's walk half, every whole list refused on the base: home 1, NEW-W2-1 in record.md for the gather to add and close.
- R-1431: home 1, the test respelled.
- Every program that imports `List.{...}` and `Map.{...}` is refused by the compiled checker under the one library, `singleton`'s Return Type Rule: home 3, NEW-W2-2 (reproducer none, the command and output in its notes). It shows on `CovariantCollectionArmsWalk.fss` once :88 no longer stops the checker first.
- The compiled checker accepts a radix-point numeral, written or folded, that rounds to an infinity at `RR64` as an operand of `RR64`'s `+` or prefix `-` (section 11): home 2 by P-173, which settles it, but its gated expected failure is a compiled test of the checker's behaviour, rung N's area, which rung N's numeral rows (R-1375's prefix minus among them) may change in this run, so that a test written here could turn the gate red on the merged tree; NEW-W2-3 in record.md, its test left to the checker's rung (a settled fix for the batch after).
- R-1337's case passes on the rung's code: no new home; its row stays open (section 12).

## 10. The stages and STAGE_BLIND

Every path the rung adds or changes is under `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/`, `ProjectFortress/tests/` or `explorations/` (`git diff --name-only 0f595ad34f1f61ac2b75a033b1f8ba7a3a92cc2b`): neither the count stage nor the distance stage can move, and neither was run. STAGE_BLIND files: `interpreter/evaluator/EvalType.java`, `interpreter/evaluator/Evaluator.java`, `interpreter/evaluator/LHSEvaluator.java`, `interpreter/evaluator/values/Numerals.java`, `interpreter/evaluator/values/MethodClosure.java`, `interpreter/evaluator/values/FunctionClosure.java`, and the tests of section 1. The change is not on the compiled path, so step 10's suite list is not run.

## 11. Suites, microGPT, demos

On the final code (the last code commit ba019dcc3d; 64cdc68266 changes a test only):

    ant testSystem   (64cdc68266)
    Tests run: 261, Failures: 0 / 242, 0 / 264, 0 / 253, 0  (four shards, 1020)
    BUILD SUCCESSFUL
    Total time: 5 minutes 10 seconds

    ant testQuick    (64cdc68266)
    compiler: Tests run: 2082, Failures: 0, Errors: 0
    othercompiler: Tests run: 263, Failures: 0, Errors: 0
    library: Tests run: 86, Failures: 0, Errors: 0
    BUILD SUCCESSFUL
    Total time: 8 minutes 53 seconds

    explorations/coordinator/tools/mg-run.sh /home/user/fortress-walk-numerals-literals/tmp/mg w2
    rc=0 secs=27 MicroGptFlatQuick total=17 ...
    rc=0 secs=36 MicroGptAplQuick total=17 ...
    rc=0 secs=23 MicroGptQuick total=14 ...
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS   (each of the three)

    bash tmp/run-demos.sh tmp/demos   (the driver of rung-team-demos/REPORT.md, "Commands worked out"; 64cdc68266)
    demos: 52 run, 52 reached their end

All the rung's tests together, after the last change of code:

    $H1 $PWD/tmp/h6 <the sixteen tests of section 1 and their .test files>   (d23c856bd4)
    OK (16 tests)

The checker's reading of the new plain tests (step 10: the change is walk's, but the tests assert what the checker also judges), `FORTRESS_LIBRARY=one bin/fortress typecheck ProjectFortress/tests/<name>.fss` once each on 64cdc68266's build, each refusal read against the rules:

- Accepted (rc=0): `ExtendsClauseSizeArithWalk`, `OprReturnSizeArithWalk`, `NumeralAtFnExprReturnWalk`, `NumeralJoinQuotientWalk`, `ArrayLiteralUntypedWalk`.
- `FoldedQuotientAtParameterWalk`: ':14:12-16: Could not check call to function g - RR64->String is not applicable to an argument of type QQ.' (R-1374), ':15:19-23: Right-hand side has type Array1[\OR(QQ,RR64),0,2\], but declared type is Array1[\RR64,0,2\].' (R-1416), ':17:19-23: Explicit static arguments do not match the required arguments for Array1' (R-1410): each a checker row of rung N's; P-173 and P-185 give walk's answer.
- `ArrayPasteUntypedWalk`: ':10:19-21' and ':10:34-36', 'Explicit static arguments do not match …' (R-1410); the untyped paste of arrays, `:9`, is accepted.
- `ArrayLiteralWholeStaticArgsWalk`, `…SizeWalk`, `…LowerWalk`: 'Type checker generated.:0:0: Array elements must be a subtype of explicitly declared type RR64.': the checker's half of P-185 (R-1410, rung N's), which reads the whole list but converts no numeral into its element type, and names no place; `…CountWalk`: ':6:22-26: Explicit static arguments do not match …', a refusal the rule gives too.
- `NumeralFoldedInfinityAtReceiverWalk`: ':5:17-18: The numeral (150…0.0) rounds to infinity in RR64.', as walk.
- `NumeralFoldedInfinityAtOperandWalk`, `NumeralFoldedInfinityNegatedWalk`, `NumeralPointInfinityAtOperandWalk`: accepted (rc=0), where P-173 refuses them statically: a checker gap, NEW-W2-3 (section 9).

## 12. Open rows that cite an edited file, beyond the section's (P-180, fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each edited file; each row below stays open by fork X3 ("the rung fixes no row beyond its section's"), with the reason it is not this rung's:

- `EvalType.java`: R-24 (a `T^n` parameter type accepts no library array: walk's types, rung W1's area); R-26 (dimensions and units, not built: a design limit); R-675 (the compiled class loader's sizes: the run time); **R-1337** (a generic object's generic method whose declared type computes a size): its probe `ShpMethodSize.fss` prints `PASS` since 8ef1a94401, where it stopped 'IntExpr m evaluated to m (instead of IntNat)' on the base, because `forIntBinaryOp` now makes a symbolic size of `m k`; no test written for it, by fork X3; its whole new line is in record.md, and its close with a walk test from its probe is a settled fix for the batch after.
- `MethodClosure.java`: R-864 (a native's binding in a generic type's dotted method checked only at an instance).
- `Evaluator.java`: R-144 (a postfix operator after a call: a design limit of the specification); R-29 (multifix dispatch); R-919 (a type assumption that outlives its call); R-1318 (a tuple assignment converts no numeral: a numeral row of walk, outside the section's rows); R-50 (array comprehensions); R-480 (the checker's `case`); R-1164 (a `typecase` clause naming two `_`); R-1085 (a spread argument).
- `Numerals.java`: R-1414 (a literal of values none of whose types is narrowest built at their join: the brief gives it to walk's use of the checker's types, not this rung).
- `FunctionClosure.java`: R-164 (an untyped lambda between two arrow-typed overloads: walk's overloading); R-430 (the ambiguity message's order).
- `LHSEvaluator.java`: R-1318 (above); R-104 (a literal assigned at a run-time-sized array type).

## 13. For FACTS, commands, rules for the skills

For FACTS: record.md holds the entry the rung earns and the sentences of F-341 and F-368 that the change makes false. Commands: none worked out beyond the skill and the brief. Rules for the skills:

- `references/interpreter.md`, "How walk evaluates a program", the departures from "Numbers": "A numeral body converts, except in a function expression: `fn (u: ZZ32): RR64 => 8` answers the `ZZ32` 8 (ledger R-1384)" is false since 7c2576c12c; a function expression's declared return type converts its numeral body (`tests/NumeralAtFnExprReturnWalk.fss`).
- Set a scratch variable in every Bash call that names it: one call of this rung copied `MethodClosure.java` to `$W/MethodClosure.java.orig` without the setup line that sets `W`, so the copy went to `/MethodClosure.java.orig`, in the container's root, outside every tree (8744 bytes). The removal was refused by the session's safety check and is left to a person.

## 14. Names added, and their competitors

Grepped in `ProjectFortress/src/com/sun/fortress/` whole and in both test corpora (`ProjectFortress/tests`, `ProjectFortress/*_tests`): the Java members `EvalType.symbolicSize`, `isSize`, `symbolicSizes`; `Evaluator.receiver`, `quotientNumbers`, `opExprValue`, `staticSize`; `LHSEvaluator.literalSizes`; `Numerals.QuotientNumeral`, `knownQuotient`, `quotient`, `QUOTIENT_RANK`, `defaultType` are each declared once; `quotient(` also names private methods of `parser_util/precedence_resolver/TypeResolver.java` and `compiler/desugarer/IntegerLiteralFoldingVisitor.java`, other classes, so no competitor. Each new test's component name occurs in its own file only. The tests' own declarations (`Sized`, `Blocks`, `Padded`, `kind`, `Digit`, `second`, `m43s`) are local to their components.
