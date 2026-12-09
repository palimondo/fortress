<!-- Climb batch 39b, rung W: walk's numerals at their places. The declared type passed down the evaluator, one meeting rule for the values present, a join of numerals alone, and walk's halves of R-980 and R-1316; what changed, the runs, the decisions, the defects and the points to report. -->

# Rung W: walk's numerals at their places

- problem: the numerals audit found walk departing at 44 cells, in five kinds ("Walk", `:434-460`), counted in "The count": `explorations/reviews/numeral-places-audit-2026-12-08.md:353-375`
- spec: "Literals", the conversion where a place fixes a type (`Specification/basic/expressions/literals.tex:216-236`), "Array Expressions" (`Specification/basic/expressions/aggregate.tex:129-137`), and "The Static Arguments of a Call", the whole-type rule and the expected type: `Specification/basic/inference.tex:66-197`
- precedent: `Numerals.forInference`, the numerals of a whole-type parameter (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java:643-680` at c065187c33), and `Evaluator.evalAt`, the declared type that a reduction already took at a typed local and a function's return: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:759` at c065187c33
- deviation: varargs and tuple elements whose run-time types have no narrowest type keep their join, where the text gives the bound: `Specification/basic/inference.tex:86-93`
- deviation: an untyped array literal's element type is the narrowest that holds its elements, by fork W1, where the text says the union of their types: `Specification/basic/expressions/aggregate.tex:132`
- deviation: the R-980 refusal sits where a numeral's default is taken, not in `Numerals.radixPoint` as the brief names it: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java:359`
- historical: `interpreter/env/LazilyEvaluatedCell.java`, `interpreter/evaluator/BuildEnvironments.java`, `BuildLetEnvironments.java`, `Evaluator.java`, `EvaluatorBase.java`, `LHSEvaluator.java`, `values/DottedMethodApplication.java`, `values/FunctionClosure.java`, `values/GenericFunctionOrConstructor.java`, `values/MethodClosure.java`, `values/NonPrimitive.java` and, the last, `a874948ac:ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` from `/home/user/fortress-base39b` (exit 0, "seeded ... in 4 s"); the base build stands at ed7fe1a9a3, whose code is c065187c33's (`git diff --name-only ed7fe1a9a3 c065187c33` lists record and skill files only).

## 1. What changed and why

The audit's walk mechanism, built in its two halves (fork W1), then the join of numerals alone. Row by row, each with its commit on `wip/rung-walk-numeral-places`:

| Row | Commit | Fix, by file and member | Test |
|---|---|---|---|
| R-1025 | 00be6b4ecf | `Coercions.coerce` builds an array literal's paste at a place's array type (`arrayAt`) | `ArrayLiteralAssigned` (promoted from `XXXArrayLiteralAssigned`) |
| R-1322 | e8a0abd6dc | `Numerals.hasNumeral` counts a paste, so `Numerals.atReturn` (from `FunctionClosure`, `MethodClosure`) builds it at the return type | `ArrayLiteralReturnDeclaredWalk` |
| R-1323 | 8ce9da153e | none: the `RR64[2]` cell gated | `TypedTupleArrayLiteralWalk` (a cell added) |
| R-1320 | a9be999f48 | `NonPrimitive.buildEnvFromParams`: a varargs argument converts at the element type through `Coercions.coerce` before the put, its numeral's mark kept until then | `NumeralVarargsConvertsWalk` |
| R-1319, R-977 | 2303fd7008 | `Numerals.meet`, the one meeting rule; `Numerals.forInference` groups whole-type, varargs and tuple-element positions and reads each numeral as a stand-in (`DummyValue`) of the met type | `NumeralMeetingRuleWalk` |
| R-511 | 4f9283a95d | `EvaluatorBase.inferWithCoercionOrFail`: a varargs `T...` is a whole type (`addLone`) | `InferVarargs` (promoted from `XXXInferVarargsRungK`) |
| R-1249 | 37b3139414 | `EvaluatorBase.inferWithCoercionOrFail`: a tuple parameter's elements, each at its element type (`wholeTuple`) | `InferTupleMixedWidthsWalk` |
| R-395 | 923585580b | `Coercions.coercionFor` gives a `TupleCoercion`, `Coercions.apply` runs `coerceTuple`; `OverloadedFunction.bestMatchWithCoercion` keeps no choice that converts a tuple holding a numeral | `CoercionTupleOverload` (promoted from `XXXCoercionTupleOverloadRungC`) |
| R-1211 | 89567ccbb9 | none beyond R-395's and the meeting rule | `TupleOrderMixedWalk` (from `TupleOrderMixedRefused`, rewritten) |
| R-510 | e023d2a9f5 | `Evaluator.evalAt` applies a call under its expected type (`expectedCall`, `expecting`, `finishFunctionInvocation`, `invokeMethodAt`, `forOpExpr`, `applyRewriteFnApp`); `EvaluatorBase.expectResult`, `takeExpectedResult`, `inferAtExpected` and the expected type in `inferWithCoercionOrFail`; taken by `GenericFunctionOrConstructor.applyInnerPossiblyGeneric` and `DottedMethodApplication.instanceFor`, dropped by `NonPrimitive.buildEnvFromParams` and `OverloadedFunction.applyInnerPossiblyGeneric`; sources: `BuildLetEnvironments.forLocalVarDecl`, `LazilyEvaluatedCell.getValueNull`, `BuildEnvironments.forVarDecl4`, `Evaluator.forAssignment` with `LHSEvaluator.assignedType`, `FunctionClosure`, `MethodClosure` | `InferExpectedTypeCall` (promoted from `XXXInferExpectedTypeRungK`), `ExpectedTypeFixMethodField` (promoted from `XXXExpectedTypeFixRungT`) |
| R-1321 | 1e42450a30 | none beyond R-510's, R-511's and R-1320's | `NumeralListDisplayDeclaredWalk` |
| R-1316, walk's half | 89e1c5763d | `Evaluator.evalAt` and `quotientAt`, `Numerals.quotientAt` | `FoldedQuotientAtRR64Walk` |
| R-49 | d4dcc1e9b2 | `Numerals.plain` and `pasteDefault` build a paste at its elements' meet; `LHSEvaluator.forLValue` (untyped binding) and `libraryArrayAt`; `Coercions.coerce` (a type the default array fits); `Numerals.pastesAtDefault` in `OverloadedFunction.applyInnerPossiblyGeneric`; `forInference` reads a paste | `ArrayLiteralArgument` (promoted from `XXXArrayLiteralArgRungC`), `ArrayLiteralUntypedWalk` |
| R-980, walk's half | 3fcb0e0577 | `Numerals.atDefault` at `LHSEvaluator.forLValue`, `LazilyEvaluatedCell.getValueNull`, `NonPrimitive.buildEnvFromParams` (a parameter and a varargs element) | `RadixNumeralInfinityRefusedWalk` (`.test`, `load_exception_contains`) |
| R-1296 | 61a4803b56 | `Evaluator.numeralJoin`, `numeralResults` read a join's results; `forIf`, `forCaseExpr`, `forTypecase`, `forLabel`, `forTry` give `Numerals.atJoin`; `Numerals.Site(Site)`, `atDefaultOf` | `NumeralJoinNarrowestWalk` |
| (R-511's keep) | 24d85d95b4 | `inferWithCoercionOrFail`: varargs and tuple-element groups with no narrowest type keep their join (`loneInAggregate`) | `IntMapTest`, `ReflectTest`, `ReflectiveQuickCheckTest` (the system suite) |
| (R-1296's) | 5e2db81f39 | none: `AnyListElementTypeWalk`'s comprehension respelled over typed values | `AnyListElementTypeWalk` |
| (test) | 513eb1c80e | none: `InferTupleMixedWidthsWalk`'s `firstR` made well typed | `InferTupleMixedWidthsWalk` |

Why each: the audit's kinds 2 to 5 are runs where every value is present at the call or the place (`numeral-places-audit-2026-12-08.md:449-460`), so a run-time rule fixes them: the declared type handed to the expression (kinds 3 and 5's typed cells), the mark kept (kind 4's varargs half), and one meeting rule for the values present (kind 2 and kind 5's untyped cells). Kind 1, R-1296 and R-1317, depends on results that did not run; fork W1 takes its numerals-alone half from the tree where the evaluator meets the join, and leaves the typed-value half to P-12.

## 2. The tests: failing on the base, passing after

Every test was written first, and all of them were run once through the harness on the base's code, the seeded base build, at 09:46:57Z, before the first build of an edit (09:47:58Z): `nice -n 19 explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-walk-numeral-places/h1 ProjectFortress/tests/ArrayLiteralAssigned.fss ... ProjectFortress/tests/TypedTupleArrayLiteralWalk.fss` (17 files; the harness's first line: `# harness-one 2026-12-09T09:46:57Z; tree c065187c33; ... cache empty`). The call echoed first:

    Expected failure: ArrayLiteralAssigned red, 'Type mismatch assigning (7,8)' at t := [7 8]
    Expected failure: ArrayLiteralArgument red, 'Failed to find any matching overload' at 3 - [1 2], the paste (1,2): (ZZ32,ZZ32)
    Expected failure: ArrayLiteralReturnDeclaredWalk red, 'Can't infer element type for array construction' at f = fa()
    Expected failure: ArrayLiteralUntypedWalk red, 'Can't infer element type for array construction' at a1 = [1 2 3]
    Expected failure: InferExpectedTypeCall red, 'RHS expression type BoxK[\ZZ32\] is not assignable to LHS type BoxK[\ZZ64\]'
    Expected failure: ExpectedTypeFixMethodField red, a: BoxT[\ZZ64\] = Fac.mk() refused or not a BoxT[\ZZ64\]
    Expected failure: NumeralListDisplayDeclaredWalk red, 'RHS expression type ArrayList[\ZZ32\] is not assignable to LHS type List[\RR64\]'
    Expected failure: NumeralVarargsConvertsWalk red, 'Unification error: ... (v:QQ) got arg 0.5:RR64' at vq(0.5, 1)
    Expected failure: InferVarargs red, FAIL at varK(z, w): got [3 : ZZ32, 4 : ZZ64]
    Expected failure: InferTupleMixedWidthsWalk red, FAIL at tupS((z, w)): got 3 : ZZ32, 4 : ZZ64
    Expected failure: NumeralMeetingRuleWalk red, FAIL at pickb(q, 0.5): got RR64 0.5
    Expected failure: TupleOrderMixedWalk red, 'Failed to find any matching overload, args = ((1,2): (ZZ32,ZZ32),(1,2.5): (ZZ32,RR64))'
    Expected failure: CoercionTupleOverload red, 'Failed to find any matching overload' at h.pair := (NarrowOf(10), 11)
    Expected failure: RadixNumeralInfinityRefusedWalk red, no load exception: the program prints Infinity and exits 0
    Expected failure: FoldedQuotientAtRR64Walk red, 'RHS expression type Ratio is not assignable to LHS type RR64' at a: RR64 = 7/2
    Expected failure: NumeralJoinNarrowestWalk red, FAIL at if.3: got ZZ32 4
    Expected pass (no fix): TypedTupleArrayLiteralWalk green

Its lines, by test (the harness's `tmp/` paths shortened to the test's name):

- ArrayLiteralAssigned: `Type mismatch assigning (7,8): (ZZ32,ZZ32) (type (ZZ32,ZZ32)) to t (type Array1[\ZZ32,0,2\])`.
- ArrayLiteralArgument: `ArrayLiteralArgument.fss:15:9: Failed to find any matching overload, args = (3: ZZ32,(1,2): (ZZ32,ZZ32)), overload = {`.
- ArrayLiteralReturnDeclaredWalk: `ArrayLiteralReturnDeclaredWalk.fss:19:5: Can't infer element type for array construction`.
- ArrayLiteralUntypedWalk: `ArrayLiteralUntypedWalk.fss:13:5: Can't infer element type for array construction`.
- InferExpectedTypeCall: `InferExpectedTypeCall.fss:22:5-20: RHS expression type BoxK[\ZZ32\] is not assignable to LHS type BoxK[\ZZ64\]`.
- ExpectedTypeFixMethodField: `ExpectedTypeFixMethodField.fss:12:3-28: Type mismatch binding BoxT[\Any\] (type BoxT[\Any\]) to $f (type BoxT[\ZZ64\])`, the field, at load.
- NumeralListDisplayDeclaredWalk: `NumeralListDisplayDeclaredWalk.fss:15:5-21: RHS expression type ArrayList[\ZZ32\] is not assignable to LHS type List[\RR64\]`.
- NumeralVarargsConvertsWalk: `Unification error: Closure/Constructor for init param 2 (v:QQ) got arg 0.5:RR64 of type RR64`.
- InferVarargs: `FAIL: J20/0:[3 : ZZ32, 4 : ZZ64] =/= J20/0:[3 : ZZ64, 4 : ZZ64]; answer 8 (POSITIONS 2026-09-26): ...`.
- InferTupleMixedWidthsWalk: `FAIL: J18/0:3 : ZZ32, 4 : ZZ64 =/= J18/0:3 : ZZ64, 4 : ZZ64; a ZZ32 and a ZZ64 through a tuple parameter (T, T)`.
- NumeralMeetingRuleWalk: `FAIL: J8/0:RR64 0.5 =/= J6/0:QQ 1/2; a radix-point numeral beside a QQ value` (its first two cells passed on the base).
- TupleOrderMixedWalk: `TupleOrderMixedWalk.fss:6:12-25: Failed to find any matching overload, args = ((1,2): (ZZ32,ZZ32),(1,2.5): (ZZ32,RR64)), overload = {`.
- CoercionTupleOverload: `CoercionTupleOverload.fss:38:5-39:4: Failed to find any matching overload, args = (NarrowOf,11: ZZ32), overload = {`.
- RadixNumeralInfinityRefusedWalk: `F. interpret .../RadixNumeralInfinityRefusedWalk`, `Infinity`, and `junit.framework.AssertionFailedError: Missing expected refusal at load.`
- FoldedQuotientAtRR64Walk: `FoldedQuotientAtRR64Walk.fss:15:5-12: RHS expression type Ratio is not assignable to LHS type RR64`.
- NumeralJoinNarrowestWalk failed another way: `NumeralJoinNarrowestWalk.fss:40:50: Syntax Error`, its `case` and `typecase` written on one line. The cause settled by writing them on lines, it ran again on the base at 09:47:36Z with `Expected failure: NumeralJoinNarrowestWalk red, FAIL at if.3: got ZZ32 4 (the syntax error of the one-line case and typecase settled by writing them on lines)` echoed, and failed so: `FAIL: J6/0:ZZ32 4 =/= J8/0:RR64 4.0; an if of an integer and a radix-point numeral`.
- The verdict: `There were 16 failures:` ... `Tests run: 17,  Failures: 16,  Errors: 0`; TypedTupleArrayLiteralWalk, with its new `RR64[2]` cell, `OK`.

The first build of an edit ran at 09:47:58Z (`ant compileAll`, `BUILD SUCCESSFUL`, 53 s). Each row's test then passed through the same harness after its fix, as section 1's table orders them; for example `harness-one.sh $PWD/tmp/rung-walk-numeral-places/h1 ProjectFortress/tests/ArrayLiteralAssigned.fss`, at 09:49:18Z on 00be6b4ecf's code, printed ` OK (time = 11802ms)` and `OK (1 test)`. The last change of code is 24d85d95b4; the system suite ran after it, on 5e2db81f39, whose code is the same, and every test of the rung passed there:

    ant testSystem (at 5e2db81f39)
    [junit] Tests run: 247, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 308.341 sec
    [junit] Tests run: 239, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 314.34 sec
    [junit] Tests run: 243, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 320.334 sec
    [junit] Tests run: 236, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 329.517 sec
    BUILD SUCCESSFUL

965 tests. `InferTupleMixedWidthsWalk`, respelled after it (513eb1c80e, a test only), passed through the harness: `OK (1 test)`.

The rung adds no `XXX` test, so no deliberate red run was owed.

An earlier system suite, at 61a4803b56, before 24d85d95b4 and 5e2db81f39, failed five tests: `IntMapTest`, `ReflectTest` and `ReflectiveQuickCheckTest` stopped where a list display of objects of one trait (`<| me, mz, m0, m1, m2 |>`; `<|theType[\ZZ32\](), theType[\Boolean\]()|>`; the library's `ReflectiveQuickCheck.fss:152`) was instantiated at its bound `Any`, as R-511's varargs promotion read it, not at the elements' join (`Unification error: Closure/Constructor for map param 1 (f:Any->IntMap[\ZZ32\]) got arg FnExpr ...`); `AnyListElementTypeWalk` asserted the join `Number` for a comprehension whose `if` of numerals alone R-1296 makes `RR64`; and `XXXAtomicNestedReadsKeptWalk` reported `Expected failure or exception, saw none`, a race that the run did not show, and which showed in a harness run of it at 24d85d95b4's code (`FAIL: x = 105 of 1100 after a nested block that wrote nothing ...`, `Saw expected failure`). The first three are decision 3's; the fourth is a test line changed (section 8).

## 3. Where the fix belongs, and the precedent

`explorations/coordinator/map/` and the skill's interpreter part place a fix of walk's evaluation in `interpreter/evaluator/`, not in the desugarer, and a conversion at dispatch in `OverloadedFunction.bestMatchWithCoercion` with `Coercions`. Every edit is in walk: `interpreter/evaluator/` and `interpreter/env/LazilyEvaluatedCell.java`, which no code of the compiled path reads (`grep -rl LazilyEvaluatedCell ProjectFortress/src/com/sun/fortress` outside `interpreter/` prints only `compiler/NamingCzar.java`, whose line 742 names `interpreter.env.ClosureMaker` in a comment).

The precedents followed:

- The declared type down the evaluator: `Evaluator.evalAt` (`Evaluator.java:759` at c065187c33), which a reduction or a comprehension already took at a typed local binding (`BuildLetEnvironments.java:95-99`) and a function's declared return (`FunctionClosure.java:214-216`), with its hint `BigOperatorHint` consumed by the one instantiation that it names (`EvaluatorBase.java:184` and `:218`, the thread-local `choosing`). The call's expected type follows that shape: a thread-local hint set around one application and taken by its first instantiation, outside the dispatch caches.
- The paste converting at a place: `Coercions.coerceTuple`'s `arrayAt` (`Coercions.java:331` and `:346-353` at c065187c33), which built a literal inside a tuple at its element's array type; `coerce` now does it for a literal standing alone. One other site of the precedent's kind in that file: none.
- The meeting rule: `EvaluatorBase.narrowest` (`EvaluatorBase.java:868-920` at c065187c33) for the candidates and the order, and `Numerals.forInference`'s grouping of a whole-type parameter's numerals.
- The numeral's mark kept to its place: `Numerals.atReturn` and `LHSEvaluator.forLValue`, where the mark reaches the place and `Numerals.plain` strips it only once the place has converted.

The ways that the language and the code offered, and the one taken, are decisions 1 to 6 (section 9).

## 4. What the specification settles

- The expected type fixes a type parameter that the declared return type mentions other than as the whole type, and bounds one that only the return type mentions; the instance must return a subtype of the expected type, else the call is inferred again without it (`Specification/basic/inference.tex:75-77`, `:100-104`, `:183-189`, with its example `a: List[\ZZ64\] = wrap(3)`, `:190-196`). A typed binding, an assignment to a variable of a declared type and a functional's declared return type give a call its expected type (`:130-134`). `b: ZZ64 = id(3)` instantiates `id` at `ZZ32` (`:195-197`), which the rung keeps.
- A type parameter that is the whole type of its arguments takes the narrowest of their types and coercion targets that every one is substitutable for (`:78-90`); P-74 gives the promotion, P-173 the numerals' narrowest default.
- A numeral converts from its exact value where its place fixes a type, and is refused there where it lies outside the type or rounds to an infinity (P-173; `Specification/basic/expressions/literals.tex:216-236`), and a folded constant at a floating-point type is rounded at most once (`Specification/basic/expressions/literals.tex:334-336`).
- A tuple converts element by element (`Specification/basic/conversions-coercions.tex`, "Coercions for Tuple and Arrow Types"; P-76).
- An array literal's type is `Arrayk[\T, 0, n0, ...\]` (`Specification/basic/expressions/aggregate.tex:129-137`); the text's `T`, the union of the element types, is read through fork W1 (decision 4).
- Not settled by the text: open question 1 of the audit, `q: QQ = idg(0.5)`; the rung keeps the text's words (decision 1).

## 5. The audit's cells on the new code

The 63 walk programs of the audit (`explorations/reviews/numeral-places-audit/walk/`), copied to the rung's scratch and run once each on the new code (5e2db81f39's code) with `bin/fortress X.fss`, one at a time under `nice -n 19`. Every program ran to its end but these eight, each at a cell where the audit's walk stopped too: `NpArrNeg` (neg.4, `[1 -1]` at `NN32[2]`, the rule's refusal: 'Closure/Constructor for init param 2 (v:NN32) got arg -1'), `NpAscribe` and `NpAscribeQ` (asc.2 and asc.3, the audit's open question 2: 'The type of expression ZZ32 is not a subtype of RR64.'), `NpGenericNN` and `NpGenericQQ` (gen.17 and gen.16, open question 1, decision 1: 'RHS expression type ZZ32 is not assignable to LHS type NN32'), `NpReturnQQ` (ret.10, the rule's refusal), `NpTupleAssign` and `NpTupleAssignR` (tup.8 and tup.11, R-1318, rung B's: 'Type mismatch assigning 0.5:RR64 (type RR64) to d (type QQ)').

Each cell that the audit gives as "Rule `TYPE` value" (177 cells) set against the new code's line: 175 give the rule's answer; if.11 gives `ZZ32 1`, where the rule gives `ZZ64 1` (R-1317); tup.11 prints nothing, its program stopped at tup.8. Of the audit's 44 walk departures, 40 now give the rule's answer:

- R-49: arr.11 `RR64 1.0`, unt.1 `ZZ32 1`, unt.2 `RR64 1.0`, unt.3 `ZZ64 1`, unt.4 `ZZ32 2`, unt.5 `RR64 2.0`, unt.6 `ZZ32 -1`, unt.7 `ZZ32 5`, mat.5 `RR64 1.0`, mat.6 `ZZ32 1`;
- R-511: va.3 `RR64 1.0`, va.5 `ZZ64 1`, va.6 `ZZ64 7` and `ZZ64 1`, lst.3 `RR64 1.0`, lst.4 `ZZ64 1`, lst.10 `ZZ64 1`, red.4 `RR64 3.5`;
- R-1296: if.3 `RR64 4.0`, if.4 `ZZ64 1`, try.2 `RR64 4.0`;
- R-510: fld.8 `RR64 1.0`, gen.12 `ZZ64 3`; R-1321: lst.1 `RR64 1.0`, lst.2 `QQ 1/2` and `QQ 1`, lst.11 `NN32 1`;
- R-395: tup.5 `RR64 1.0`; R-1249: tup.6 `RR64 1.0`; R-977: gen.9 `QQ 1/2`; R-1319: gen.10 `NN32 1`; R-1320: va.2 `QQ 1/2` and `QQ 1`, va.7 `NN32 5`;
- R-1025: arr.15 `RR64 1.0`; R-1322: arr.10 `RR64 1.0`; R-1323: arr.14 `RR64 1.0`; R-1316: fold.1 `RR64 3.5`;
- R-1317: lbl.3, if.7, case.2 and tc.2 `RR64 4.0`, lst.9 `RR64 1.0`.

The four that still depart: if.11 (R-1317, P-12), gen.14 (R-1017, another rule: `generic`), tup.8 and tup.11 (R-1318, rung B's).

## 6. Sentences of the specification that the change makes false

The brief's grep, `grep -rn '~49\b\|~511\b\|...\|~1317\b' Specification --include=*.tex`, with `~980\b` and `~1316\b` added, prints two lines:

    Specification/appendices/changes.tex:5649:through a tuple or a varargs parameter (rows~395 and~511).
    Specification/basic/inference.tex:509:function, at its bound (row~510), a method that a trait declares among them.

- `Specification/appendices/changes.tex:5646-5649`, false: "It converts a numeral at a parameter of the declaration that a call chooses, at a variable or a field of a declared type and at a declared return type, but not one passed through a tuple or a varargs parameter (rows~395 and~511)." True: "It converts a numeral at a parameter of the declaration that a call chooses, also one passed through a tuple or a varargs parameter, element by element, at a variable or a field of a declared type and at a declared return type."
- `Specification/basic/inference.tex:507-509`, false: "and it instantiates a static parameter of a generic method that only the expected type would fix, as one of a generic function, at its bound (row~510), a method that a trait declares among them." True: "and it instantiates a static parameter that only the expected type would fix, of a generic function or method, a method that a trait declares among them, by that expected type where the call is the whole value of a variable or a field of a declared type, of an assignment to one, or of a functional's declared return type, and that type is an instance of the type that the call's declared return type names; and at its bound elsewhere: at a branch of an \KWD{if}, at an argument (row~705), at a field's setter called from outside its object, at a supertype of that type, and at an overloaded call (row~706)." (Corrected by the skeptic, whose programs measured those four contexts; SKEPTIC.md.)
- `Specification/basic/expressions/aggregate.tex:132`, the normative text, which the change departs from by fork W1: "where \VAR{T} is the union type of the types of the element expressions". The interpreter now builds a literal that no type fixes at the narrowest type that holds its elements (decision 4); the sentence names no implementation, so it is listed for rung A to read with the checker's fork N1, not as a note made false.
- Other notes on the interpreter that the change touches and leaves true: `Specification/basic/expressions/reductions.tex:60-68` (a reduction at a method's return, a field, a top-level variable or an assignment is still built at its elements' join under the interpreter, decision 2); `Specification/appendices/changes.tex:5683-5687` (R-1016) and `:5688-5694` (R-1017), whose expected failures stay green in the suite.

No file of the specification is edited.

## 7. Programs run old against new

Each under walk, the old code through `/home/user/fortress-base39b/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39b <worktree>/tmp/old-caches P.fss`, the new through `bin/fortress P.fss`, each under `timeout -k 5 120`:

- `firstR[\T\](a: T, b: T)` destructuring `a`, called `firstR((z, z), (w, w))` for `z: ZZ32 = 3`, `w: ZZ64 = 4` (R-1211's claim): old `3 : ZZ64, 3 : ZZ64`. The claim's form did not reproduce on the base; the pair order did (section 2).
- A `QQ` binding of a 310-digit radix-point numeral and `(1.5 TIMES 10^400) + d` for `d: RR64 = 1.0`: old and new `q ok true`, `operand: Infinity`. `e: RR64 = -1.5 TIMES 10^400`: old and new `typed: -Infinity`. R-980's notes, not its claim; listed in its new line.
- `m: Maybe[\ZZ32\] = mk()` for `mk[\T\](): Maybe[\T\] = Nothing[\T\]`, and `(1, k) < (1, r)` for `k: ZZ32`, `r: RR64`: new `mk at Maybe[ZZ32]: true`, `typed pair order: true`; old `RHS expression type Nothing[\Any\] is not assignable to LHS type Maybe[\ZZ32\]`.
- `a = [[\RR64\] 1 2 3]`, `a[0]`: new `ZZ32 1`; old `Can't infer element type for array construction` (R-12, section 10).
- The audit's walk programs, all 63 (`explorations/reviews/numeral-places-audit/walk/*.fss`), new only, since the audit holds the old answers (`numeral-places-audit-2026-12-08.md`, "The matrix"): section 5.

## 8. Points to report

- **Each row's fix as made, by file and member:** section 1's table.
- **Each test, failing on the base and passing after; each expected failure promoted:** section 2. Promoted, old name to new: `tests/XXXArrayLiteralAssigned` to `ArrayLiteralAssigned` (with an `RR64[2]` cell); `XXXArrayLiteralArgRungC` to `ArrayLiteralArgument` (with `sumA([1 2 3])` at `RR64[3]`); `XXXInferExpectedTypeRungK` to `InferExpectedTypeCall` (with `bb: BoxK[\RR64\] = BoxK(1)`); `XXXExpectedTypeFixRungT` to `ExpectedTypeFixMethodField`; `XXXInferVarargsRungK` to `InferVarargs` (with the numeral, list display and `SUM` cells); `XXXCoercionTupleOverloadRungC` to `CoercionTupleOverload` (with `ov((1, 2))`); `TupleOrderMixedRefused.fss` and `.test` to `TupleOrderMixedWalk.fss`, rewritten. Each promoted file's pointer comment `(*) explorations/...REPORT.md` became one comment line saying what it checks.
- **Rows that turned out not to be small:** none was widened. R-1211's claim (`firstR`) did not reproduce on the base (section 7); the row closes by the pair order, its test. R-12, outside the section, changed its form: its whole new line is in `record.md`.
- **Each line of a test whose asserted value or pinned message changed:**
  - `tests/TupleOrderMixedRefused.fss` with `.test` key `load_exception_contains=Failed to find any matching overload, args = ((1,2): (ZZ32,ZZ32),(1,2.5): (ZZ32,`, before: `mixed: Boolean = (1,2) < (1,2.5)`, refused at load; after, `tests/TupleOrderMixedWalk.fss`: `assert((1,2) < (1,2.5), "(1,2) < (1,2.5)")` and `assert(NOT ((1,2.5) < (1,2)), "(1,2.5) < (1,2) is false")`, no key file (review-queue item 527, the brief's).
  - `tests/AnyListElementTypeWalk.fss` (the revival's, `24db899faa`), before: `o = <| (if x = 0 then 1 else 2.5 end) | x <- 0#2 |>` asserting `"ZZ32:false Number:true Object:false"`; after: `one: ZZ32 = 1`, `half: RR64 = 2.5`, `o = <| (if x = 0 then one else half end) | x <- 0#2 |>` asserting the same value. The old elements are an `if` of numerals alone, which R-1296 makes `RR64` (the audit's lst.9 gives `RR64` by the rule); the respelled one keeps the assertion's subject, a comprehension at its elements' join.
  - No team line is respelled: `IntMapTest`, `ReflectTest` and `ReflectiveQuickCheckTest` pass unchanged with decision 3.
- **R-1317's cells after R-1296's fix:** the audit's programs on the new code (section 5) give case.2 `RR64 4.0`, tc.2 `RR64 4.0`, lbl.3 `RR64 4.0`, if.7 `RR64 4.0` and lst.9 `RR64 1.0`, the rule's answers, which close; if.11 `y = if c then 1 else k end`, `k: ZZ64`, gives `ZZ32 1`, where the rule gives `ZZ64 1`, and waits for P-12. Its whole new line, narrowed to if.11, is in `record.md`.
- **Each sentence of the specification that the change makes false:** section 6.
- **Each open row that cites a file edited, beyond the section's, and why it stays:** section 12.
- **The files edited, for STAGE_BLIND; a file edited beyond those named:** section 11. Beyond the brief's list: `interpreter/evaluator/BuildEnvironments.java`, `BuildLetEnvironments.java`, `interpreter/env/LazilyEvaluatedCell.java`, `values/DottedMethodApplication.java`, `values/GenericFunctionOrConstructor.java` (the declared type's sources and the hint's takers), and the test `tests/AnyListElementTypeWalk.fss`.
- **Reserved point, a program of the system suite whose asserted value changes, besides the rung's tests:** `TupleOrderMixedRefused` (now `TupleOrderMixedWalk`), from a refusal to `true`, as the brief orders; `AnyListElementTypeWalk`'s asserted value is unchanged, its program respelled. **Reserved point, a model line:** none; microGPT and its helper files are not touched.

## 9. Decisions

1. **A call's expected type fixes what the text says it fixes, no more.** Taken: a type parameter that the declared return type mentions other than as the whole type is fixed by the expected type, one that only the return type mentions is bounded by it, and otherwise the arguments fix it (inference.tex:75-77, :100-104), so `b: ZZ64 = id(3)` still runs `id` at `ZZ32` and converts the result (:195-197), and `q: QQ = idg(0.5)`, the audit's open question 1, stays refused under walk. Not taken: the expected type fixing a whole-type parameter too (the audit's reading (b), which the checker gives), since no decision answers the open question and the text's words and example are reading (a). Evidence: `InferExpectedTypeCall`'s control `i: ZZ64 = idK(3)` answers `3 : ZZ64` by the conversion after the call.
2. **The new sources of a declared type leave a reduction as it was.** Taken: at a top-level variable, a field, an assignment and a method's return, `evalAt` is called only where `Evaluator.unwrittenAtTail` is false, so a reduction or a comprehension that writes no static argument is still built at its elements' join there (R-1008 stays as it is, `Specification/basic/expressions/reductions.tex:60-68` true). Not taken: the declared type there too, which would fix R-1008's walk half, a row beyond the section (fork X3). The typed local binding and the function's return, which `evalAt` already served for a reduction, now serve a call as well.
3. **Varargs and tuple elements with no narrowest type keep their join.** Taken: `inferWithCoercionOrFail` takes the bound only for a whole-type parameter's own arguments (F-141), and keeps the join of a type parameter whose values come through a varargs parameter or a tuple's elements where they have no narrowest type, as walk did for every such value before (24d85d95b4). Not taken: the bound there too, which inference.tex:86-93 gives a type parameter with no narrowest type. Evidence: with the bound, the system suite at 61a4803b56 failed `IntMapTest`, `ReflectTest` and `ReflectiveQuickCheckTest` (section 2): a list display of objects of one trait, whose static types the checker reads as the trait, became a `List[\Any\]`. Walk reads run-time types; until it reads the checker's (P-12), the join is the nearer answer there. No row: the departure is walk's reading of run-time types, not a new gap.
4. **An array literal that no type fixes is built at the narrowest type that holds its elements.** Taken: the one meeting rule (`Numerals.meet`), also for typed values alone, and their join where none is narrowest (fork W1; the audit's mechanism, "Apply one meeting rule to the values that are present: the elements of an untyped array literal"). Not taken: the union of the element types that aggregate.tex:132 states, which walk's library arrays cannot hold as a numeral type; nor the join alone, which would leave `[1 2.5]` at `Number`. Evidence: `ArrayLiteralUntypedWalk`.
5. **A paste stays a paste until a place converts it, as a numeral does.** Taken: `Numerals.hasNumeral` counts a paste, `Coercions.coerce` builds it at a place's array type, and `Numerals.plain` builds it at its default where no type fixes it; an overloaded call builds each argument's paste at its default first. Not taken: building every literal at its default where it is evaluated (`forArrayElements`), which would lose the element type of a typed parameter, a return or an assignment that converts after evaluation; nor passing a parameter's type to the argument before the call, which needs the callee before its arguments. Evidence: `ArrayLiteralArgument`'s `sumA([1 2 3])` at `RR64[3]`.
6. **R-980's refusal sits where the default is taken.** Taken: `Numerals.atDefault` at the places that bind a numeral's default. Not taken: `Numerals.radixPoint`, as the brief names it, which would refuse such a numeral before it reaches a place of `QQ` that takes it exactly (P-173); new and old answer `q ok true` for that binding (section 7).
7. **The join of numerals alone is read from the tree once per join.** Taken: `Evaluator.numeralJoin`, cached by the join's node, through blocks, `do`, `atomic`, nested joins and a label's exits, a join with no `else` read as not all numerals; the taken numeral is given at the widest default, keeping its exact value (`Numerals.atJoin`). Not taken: a pre-pass over the whole tree, which the audit names for kind 1 and which repeats the checker's meeting rule (fork W1's default).
8. **Order of the rows.** R-1320 before R-1321, and R-511 before R-1321, since a list display at `List[\QQ\]` needs both the varargs conversion and the varargs parameter read as a whole type; the meeting rule before R-49, whose untyped literal uses it.
9. **The stages.** None run: the section says so, the edits are walk's (section 11).

## 10. Defects, each with its home

- R-1025, R-1322, R-1320, R-1319, R-977, R-511, R-1249, R-395, R-1211, R-510, R-1321, R-49, R-1296: home 1, repaired, each asserted in its plain gated test (section 1).
- R-980 and R-1316, walk's halves: home 1 (`RadixNumeralInfinityRefusedWalk`, `FoldedQuotientAtRR64Walk`); the checker's halves are rung N's.
- R-1317, cell if.11: home 3, its row narrowed (`record.md`); the rule settles it, but its answer needs a branch that did not run, which walk sees only once it takes the checker's types (P-12); the audit's `NpIf.fss` reproduces it.
- R-12, changed form: an untyped `[[\RR64\] 1 2 3]` is now the `ZZ32` array of its elements' meet, where it stopped; the static arguments are still unread. Home 3, its row's whole new line in `record.md` (no test: the row's reproducer stays `none`, its notes give the program and its output). Not repaired: outside the section (fork X3).
- R-980's notes, `(1.5 TIMES 10^400) + d` and `e: RR64 = -1.5 TIMES 10^400`: `Infinity` and `-Infinity` under walk on the base and on the new code (section 7); kept in the row's new line, not traced.
- An overloaded call drops its expected type (`OverloadedFunction.applyInnerPossiblyGeneric`), so a generic overload at a declared type is instantiated without it: R-706 holds it (`tests/XXXGenericInstanceReturnOnlyWalk.fss`). An `if` between a typed place and a call does not pass the type on: home 2, `tests/XXXExpectedTypeThroughIfWalk.fss`, which the skeptic added with six other siblings that its programs measured (SKEPTIC.md, section 7).

## 11. The stages and STAGE_BLIND

Neither stage was run: the section says "None: your edits are in walk, which neither reads." The files that the rung changes (`git diff --name-only c065187c33 HEAD`), all walk's or tests:

    ProjectFortress/src/com/sun/fortress/interpreter/env/LazilyEvaluatedCell.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildLetEnvironments.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Coercions.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/DottedMethodApplication.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FunctionClosure.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericFunctionOrConstructor.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/MethodClosure.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/NonPrimitive.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java
    ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java
    ProjectFortress/tests/ (the 18 tests of section 2, AnyListElementTypeWalk.fss, the removed XXX and TupleOrderMixedRefused files)
    explorations/compile-ladder/rung-walk-numeral-places/REPORT.md, record.md

One path is outside the brief's stage-blind list, `interpreter/env/LazilyEvaluatedCell.java`: it is walk's, and no code of the compiled path reads it (section 3). The interpreter's suite on the compiled path (step 10) does not apply: the change is not on that path.

`fortress typecheck`, run once on each new or changed test against the one library (`FORTRESS_LIBRARY=one bin/fortress typecheck X.fss`, from `ProjectFortress/tests`), read against the specification:

- accepted: `ArrayLiteralUntypedWalk`, `ExpectedTypeFixMethodField`, `NumeralListDisplayDeclaredWalk`, `NumeralVarargsConvertsWalk`, `NumeralMeetingRuleWalk`, `CoercionTupleOverload`, `RadixNumeralInfinityRefusedWalk` (the checker's half of R-980), `NumeralJoinNarrowestWalk`.
- refused where the numerals' array literal is typed without its expected type, R-1151 (P-173 settles it valid): `ArrayLiteralAssigned` ('Right-hand side has type Array1[\ZZ32,0,2\], but declared type is Array1[\RR64,0,2\].'), `ArrayLiteralArgument`, `ArrayLiteralReturnDeclaredWalk`, `TypedTupleArrayLiteralWalk`.
- refused where numerals meet at a type parameter: `TupleOrderMixedWalk` ('Could not check call to operator <' at `((NaturalNumeral[\1,10,1\], NaturalNumeral[\1,10,2\]), (NaturalNumeral[\1,10,1\], RadixPointNumeral[\2,1,10,25\]))`), rung N's mechanism (R-978, R-1325; P-173 gives `B = RR64`).
- refused at the folded quotient, R-1316's checker half: `FoldedQuotientAtRR64Walk` ('Right-hand side has type QQ, but declared type is RR64.').
- refused in a helper that the tests share with the team's and earlier rungs' tests, not in a case: `InferExpectedTypeCall`, `InferVarargs`, `InferTupleMixedWidthsWalk` ('Any has no getter called asString' in `shownK(v: Any)`'s `typecase v of ZZ32 => v.asString`), and `AnyListElementTypeWalk` at an unchanged line (`|c|` of an `AnyList`).
- One refusal was of the rung's own test and was right: `InferTupleMixedWidthsWalk`'s `firstR` destructured a value of type `T` ('Right-hand side has type T, but left-hand side is a tuple of 2 variables.'); respelled at 513eb1c80e to read the pair at the call site.

## 12. Open rows that cite an edited file, beyond the section's (P-180, fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each edited source file prints, beside the section's rows (49, 395, 511, 980, 1211, 1249, 1317, 1319, 1320, 1322), these, each of which stays:

- Another rung's by the record: R-1151 (the checker's array literal, rung N); R-1359 (walk's coercion tie in `OverloadedFunction.java` and `Coercions.java`, run 3's rung V, as the brief says).
- A changed form, its new line given: R-12 (section 10).
- On another subject than a numeral's place, outside the section (X3): the load checks of overloading, `comprises` and `override` (R-97, R-416, R-539, R-551, R-597, R-598, R-611, R-615, R-665, R-697, R-713, R-754, R-755, R-779, R-785, R-786, R-787, R-788, R-806, R-893, R-999, R-1044, R-1187, R-1214, R-1221, R-1270, R-1271, R-1289, R-1291, R-1314); inference's bounds and generics passed as values (R-384, R-471, R-589, R-591, R-592, R-612, R-1018, R-1021, R-1036, R-1176); the evaluator's other constructs (R-29 multifix, R-50 array comprehensions, R-144 a postfix after a call, R-164 arrow-typed overloads, R-430 the ambiguity message's order, R-458 `ANDCOND`, R-480 the checker's `case`, R-746 a `Maybe` as a condition, R-864 natives, R-919 type assumptions, R-952 `tryatomic`, R-1023 a top-level initializer's order, R-1040, R-1041 and R-1042 exits and labels, R-1085 a spread argument, R-1155 an operator name as an argument, R-1164 a typecase pattern).
- Numerals, by another rule: R-1016 (a numeral beside a value typed `Any`, walk's run-time reading, P-59) and R-104 (an array literal at a run-time-sized array type, `Array[\RR64,ZZ32\]`, whose typed binding the rung does not touch: `forLValue`'s typed branch is unchanged).

## 13. For FACTS, commands, rules for the skills

- For FACTS: the entry in `record.md`, "For FACTS", and the sentences of F-137, F-228, F-128, F-92, F-342 and F-368 that the change makes false, each with the words that make it true.
- Commands worked out: `ledger.py note N TEXT --check`, which writes nothing, was refused by the automatic permission check as an action the brief forbids; each row's line with its note added was built by hand from the ledger's line and linted with `ledger.py check --rows FILE` instead (R-980's passed the limits only as a whole new line).
- Rules for the skills: a test that runs one or more cells on the base should list every cell in an order where the first failure is the case under test, since a walk test stops at its first failing `assert`; the base run then shows only that cell (here `InferTupleMixedWidthsWalk`'s `firstR` cell, which passed on the base, was seen only by a probe). A `case` or `typecase` written on one line with `;` between its clauses is a syntax error (`NumeralJoinNarrowestWalk.fss:40:50: Syntax Error`); write each clause on its own line.
- microGPT, its quick checks and its helper files: not touched, not run (the commit stage runs them).
