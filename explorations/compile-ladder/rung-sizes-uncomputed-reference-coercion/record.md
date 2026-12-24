# Rung Z of climb batch 44, run 2: lines for the record

## FACTS

No new entry: two entries hold these subjects, and the sentences below stop being true.

**F-547** (size conditions), four replacements:

- "A reference decides its declarations' conditions where it is made, its static arguments written or fixed by the arrow type that receives it, also where it is passed as a value (`Functionals.unmetAtReference`)": add "a reference with written static arguments to an overloaded name is to the declarations that meet their conditions at them, and the others leave its type and its overloadings: with `pick[\nat n\](): ZZ32 where { n > 1 }` beside `pick[\nat n\](x: ZZ32): ZZ32`, a parameter `f: () -> ZZ32` refuses `pick[\0\]` and a parameter `f: ZZ32 -> ZZ32` takes it. The applicand of a call, in a loose juxtaposition too, keeps every declaration (`Functionals.checkApplicand`), so that the call's refusal names each condition. Where two or more declarations stay, the reference dies compiled where it is passed as a value (NEW-Z-2), and the declaration that runs can be one whose condition is false (R-1587)".
- "An object's coercion is checked under the object's `where` clause, as its methods are (`Decls.liftedCoercionOwnerWhere`)": now "An object's coercion is checked under the object's `where` clause, its body and the types that it writes, by one function, `STypesUtil.whereInside`, which `Decls` and `TypeWellFormedChecker` call; the conditions of the object's conditional extensions do not hold there (NEW-Z-1)".
- In the limits, delete "a written reference to an overloaded name is refused only where no declaration of the name meets its condition, so one that only a failing declaration fits compiles and dies (R-1632)" and "the well-formedness check reads an object's coercion under the coercion's own clause alone, so a trait constraint of the object's clause does not hold there (R-1633)".
- Delete "the loader's stamp shows an uncomputed size by its postfix spelling". The stamp meets no uncomputed size now.
- The choice that a later worker would get wrong: putting the object's clause into the lifted coercion's own header (`CoercionLifter`). That header decides where the coercion applies (`CoercionOracle.whereHolds`), so an open size condition of the object's would refuse a coercion that is valid, as `w: Word[\k\] = o` in `SizeConditionsCompiled`'s `widen`.
- Tests to add: `compiler_tests/IntPowerUncomputedInstanceRun`, `tests/WhereBoundCoercionWalk`.

**F-140** (a size outside its kind), three replacements:

- "the class loader refuses to make a class at a numeral size outside its parameter's kind (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`)": now "the class loader refuses to make a class at a size outside its parameter's kind, or at one that is not computed (`Naming.refusedInstance`; `compiler_tests/NatArithBeyondRun`, `IntPowerUncomputedInstanceRun`): 'X: the static argument 2^-1 is out of range for an int parameter, ...'. A size that still reads a name whose size the loader does not know is passed over".
- "in the loader's stamp (`runtimeSystem/MethodInstantiater.java:222-246`), which refuses one that `sizeOp` leaves uncomputed with a `java.lang.Error` in the words for a size of no kind (`compiler_tests/IntPowerNegativeExponentRun`)": now "in the loader's stamp (`runtimeSystem/MethodInstantiater.java`), which reads a numeral only, since an instance at an uncomputed size is refused before its code is read (`compiler_tests/IntPowerNegativeExponentRun`)".
- Delete "the loader makes an instance whose own size is uncomputed where nothing reads it as a value (R-1631)".

## The skill's sentence made false

`references/compiler.md`, "The runtime", first bullet: "It also refuses an instance whose code uses as a value a size that cannot be computed, such as a power at a negative exponent." Now: "It also refuses an instance at a size that cannot be computed, such as a power at a negative exponent."

## The gap ledger

Closed, each by its commit:

- 1631, commit a462bc6707, test `ProjectFortress/compiler_tests/IntPowerUncomputedInstanceRun.test`.
- 1632, commit f61d589656, test `ProjectFortress/compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled.test` (the case that is valid: `SizeConditionsCompiled.test`).
- 1633, commit 3dbeb1dae8, test `ProjectFortress/tests/WhereBoundCoercionWalk.fss`, which the gate's step 7 compiles.

A new row, section "2. Types: generics, static parameters, inference and coercion":

| NEW-Z-1 | the compiled checker checks an object's coercion without its conditional extensions' conditions: `coerce(y: Holder[\T\]) = Box[\T\](y.v.area())` in `object Box[\T extends Object\](a: ZZ32) extends { Sized[\T\] where { T extends Shape } }` is refused, 'No such method T.area.'; walk runs it | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/compiler_tests/XXXCondExtendCoercionCompiled.test` | climb batch 44 run 2 rung Z | siblings: 773, 1633. A method with the same body compiles: the type's members are checked under `KindEnv.withExtendsConditions` (`scala_src/typechecker/impls/Decls.scala`, the trait's and the object's case), a lifted coercion under its own and its type's `where` clause alone (`STypesUtil.whereInside`). Climb batch 42d's rung Z4 left the conditions out, since a coercion checked under them would still apply where they fail, as R-773's member stays callable. The repair is one line in `whereInside`, best with 773's. Workaround: state the constraint in the object's own `where` clause. |

A second one, in the same section:

| NEW-Z-2 | compiled, a reference with written static arguments to a name of several generic declarations dies where it is passed at a parameter of an arrow type: `at5(pick[\2\])` for `pick[\nat n\](): ZZ32` beside `pick[\nat n\](x: ZZ32): ZZ32` and `at5(f: ZZ32 -> ZZ32)`; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/functions.tex`, "Function Applications" | `ProjectFortress/compiler_tests/XXXWrittenReferenceOverloadedGeneric.test` | climb batch 44 run 2 rung Z | siblings: 559, 1009, 1489, 1632. The run dies, 'Unable to read serialized data for ... Intersection'. `CodeGen.forFnRef` names a generic reference's template by its overloading schema, here the intersection of the declarations' arrows; the branch without static arguments takes the declaration that the parameter's arrow type takes (`declarationReceivedAt`), this one does not. Where size conditions leave one declaration, it runs (R-1632). Bound to a variable, R-1489. Workaround: pass a function expression, `fn (x: ZZ32): ZZ32 => pick[\2\](x)`. |

A changed row, its whole new line:

| 1587 | on the compiled path a call among overloads runs a declaration whose size condition is false at the call's static arguments, though the checker types the call by another: `pk(Vec[\3\](0))` for `pk[\nat n\](x: Vec[\n\]): ZZ32 where { n > 5 } = 1` beside `pk(x: Any): ZZ32 = 2` prints 1; walk prints 2 | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/trait-parameters.tex`, "Where Clauses" | `ProjectFortress/compiler_tests/XXXSizeConditionDispatchCompiled.test` | climb batch 42c rung Z3 | siblings: 1588. The checker reads the declaration as not applicable. The dispatch method tests the arguments' types and a type parameter's bounds only; a condition in dispatch is Step 4 of `explorations/reviews/size-conditions-design-2026-12-18.md`, parked. Also across components: beside the caller's `ws(x: Any)`, an api's `ws[\nat n\](x: Nn[\n\]) where { n <= 4 }` runs at an `Nn[\7\]`. Also at written static arguments: `pk[\3\](0)` for `pk[\nat n\](x: ZZ32): ZZ32 where { n > 5 } = 1` beside `pk[\nat n\](x: Object): ZZ32 = 2` prints 1, and so does the reference passed as a value, `via(pk[\3\], 0)` for `via(f: Object -> ZZ32, x: Object)`, where the run died before (R-1632). |

A note to row 1588:

A written reference stops too: `g = pick[\1\]` for `pick[\nat n\]() where { n > 1 }` beside `pick[\nat n\](x: ZZ32)`; compiled, `g(6)` runs the second.

## Revival change

Revival change: none. The three steps carry out the rule of the entry `revival-size-conditions` of Appendix I, and depart from no source of the team's that the entry does not hold. Two sentences of its Effect are false now (REPORT.md, "Sentences of the specification made false", gives the words that make them true).
