<!-- The lines that rung G of climb batch 44b hands to the project's record: rows closed, one narrowed, four new, short notes; the FACTS entries changed and two new facts; no revival change. -->

# For the record: rung G, six kinds of valid programs that died compiled

## Ledger: rows closed

| Row | Test | Commit on the branch |
|---|---|---|
| R-1602 | `ProjectFortress/tests/ZZOneGetterWalk.fss` (step 7) | `ca99aac901` |
| R-1678 | `ProjectFortress/tests/ArrayElementAlgebra.fss` (step 7) | `ca99aac901` |
| R-1603 | `ProjectFortress/compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `ProjectFortress/one_library_tests/OneLibraryRunArrayMapThroughArray.test` | `c6bd5d7801` |
| R-1686 | `ProjectFortress/compiler_tests/GenericNarrowThroughLaterSupertrait.test` | `f5a0574927` |
| R-1067 | `ProjectFortress/compiler_tests/TypecaseClauseNameAboveSelector.test` | `3ead019691` |
| R-1637 | `ProjectFortress/compiler_tests/ArrowVariableAssignedSubtype.test` | `274a125d65` |
| R-1645 | `ProjectFortress/one_library_tests/OprParamImportedInstance.test` | `ce65c29385` |

`XXXTypecaseClauseNameAboveSelector` is renamed `TypecaseClauseNameAboveSelector`, which holds its assertions.

## Ledger: the row narrowed, whole, and the new rows

Section 2, "Types: generics, static parameters, inference and coercion" (R-764); NEW-G-1, NEW-G-2 and NEW-G-3 in section 12, "The compiled path"; NEW-G-4 in the section of walk's other rows on fields and methods.

| 764 | compiled, a method's own `bool` parameter written at the call, `O.unflag[\true\](Flag[\true\](7))`, and a receiver's, `f.isOn()` for `f: Flag[\true\]`, stop when the program runs, 'NoClassDefFoundError: true$RTTIc' | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/trait-parameters.tex`, "Bool Parameters" | `ProjectFortress/compiler_tests/XXXBoolStaticArgMethodWritten.test` | climb batch 17 rung W | siblings: R-307, R-761, R-763. The checker's half is repaired: `FnNameInfo.boundsFor` lets a `bool` parameter stand for itself, so both calls are checked and compiled (`BoolStaticArgMethodWrittenLink.test`). What is left is R-763's cause, a value's type that has a `bool` argument. The receiver's case: `explorations/compile-ladder/plan-42/probes/type-aliases/AliasBoolParam.fss`, on the one library. Walk runs both. |

| NEW-G-1 | the compiled checker refuses to take apart a `typecase` clause's name bound at a tuple type above its selector's, or at the selector's own: `(s, r) = q` for `q: (Shape, Any) =>` over `p: (Sq, Any)`, 'Right-hand side has type AND((Shape, Any),(Sq, Any)), but left-hand side is a tuple of 2 variables' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/typecase.tex`, "Typecase Expressions" | `ProjectFortress/compiler_tests/XXXTypecaseTupleNameAboveSelector.test` | climb batch 44b rung G | siblings: R-340, R-559, R-1067, R-1072. `getTypeAndIdTyList` (`scala_src/typechecker/impls/Misc.scala`) leaves the intersection of two types as it is where one lies below the other. So also: such a name passed to a function of a tuple, 'Error trying to close method scope'; the name of a nested pattern passed, as `q: (x: Shape, m: ZZ32)`, 'Unable to read serialized data for Intersection'; `typecase self of x: Q => take(x)` at a type that `Q` comprises, a VerifyError; a method of an object on a name of `self`, 'No such method AND(Shape,Me).own'. Walk runs the test. Workaround: name the elements, `(s: Shape, r: Any) =>`. |
| NEW-G-2 | compiled, a function's result whose type is a strict subtype of its declared arrow or tuple type dies where the caller uses it, 'IncompatibleClassChangeError': `narrow(f: Any -> ZZ32): ZZ32 -> ZZ32 = f`, then `narrow(g)(1)`; `shapes(p: (Sq, ZZ32)): (Shape, ZZ32) = p`, then the tuple taken apart | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/types-vals-vars.tex`, "Arrow Types" | `ProjectFortress/compiler_tests/XXXResultAtSubtypeArrowReturned.test` | climb batch 44b rung G | siblings: R-1422, R-1637. A closure and a boxed tuple implement the interface of their own type alone. An argument, a declaration's first value and an assignment are cast to the place's type (`CodeGen.conditionallyCastParameter`), a body's value is not. Also an `if` whose arm has the narrower arrow type. A name of a function returned directly runs, since its closure is made at the declared type. The same on the base, at 04d3f8648b. Walk runs the test. Workaround: bind the value first, `r: ZZ32 -> ZZ32 = f`, and answer `r`. |
| NEW-G-3 | compiled against the one library, `fill` on an immutable array of a static size dies, `NoSuchMethodError` at a closure's constructor: `immutableArray1[\ZZ32,2\]().fill(7)`; so `tests/VectorMatrixCastsWalk.fss` dies there | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/function.tex`, "Function Expressions" | `ProjectFortress/one_library_tests/XXXOneLibraryRunImmutableArrayFill.test` | climb batch 44b rung G | siblings: R-1602. The class of the function in `fill`'s loop (`Library/FortressLibrary.fss:2830`) is a template over `T` and `s0` alone, where its field `self` has the type `ImmutableArray1[\T,b0,s0\]`, so `b0` stays in the constructor's descriptor. `CodeGen.getFreeVars` adds a captured variable's type to the template's parameters only where that type is itself a type variable. The functions at :2948 and :2952 have the same two parameters, not run. A program's own trait of this shape ran. The same on the base, at 04d3f8648b. Walk runs the test. Workaround: `tabulate(fn (i) => v)`. |
| NEW-G-4 | under walk, a function that a field of an object's body holds cannot be applied in the object's methods: `g(3)` for `g: ZZ32 -> ZZ32 = fn (x: ZZ32): ZZ32 => x + 1`, 'Unexpected method value ... when invoking method'; one that a value parameter holds is applied | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/expressions/function-calls.tex`, "Function Calls" | `ProjectFortress/tests/XXXBodyFieldOfArrowTypeAppliedWalk.fss` | climb batch 44b rung G | siblings: R-91, R-1176. Walk reads the call as the method `g` of `self` and finds the field's value, no method (`interpreter/evaluator/values/DottedMethodApplication.java:114`). Compiled, the test's program runs. Workaround: bind the field first, `h = g`, then `h(3)`. |

## Ledger: short notes

- R-763: "`FnNameInfo.boundsFor` gives a `bool` parameter itself since `f5a0574927`; the stop at run time stays." The row's clause "the code generator gives a `bool` static parameter a type argument (`FnNameInfo.boundsFor`)" goes.
- R-818: "Also at a receiver of a type variable whose bound overloads the method, `p.m(s asif Object)`, which ran the wrong declaration without a word until `ca99aac901`."
- R-1294: its case "the value returned at a type parameter instantiated at an object, a VerifyError (R-1067)" is repaired (`TypecaseClauseNameAboveSelector`, `marked`).
- R-1422: "NEW-G-2 has the same at any value of a strict subtype."
- R-1570, R-764's sibling: nothing changes; the program of R-1570 is an error of the program.

## FACTS: new entries

- **A compiled `typecase` clause's name is held at its selector's type where the clause's type lies above it, and at the clause's type elsewhere.** Where the clause's type is a trait beside a selector of a type variable, the variable is taken too. A tuple's type is made element by element, nested patterns included. The JVM's verifier takes a value of any class at a trait's interface, but an object's or a type variable's only at its own class, so the narrower one must be held. `CodeGen.clauseNameType`, called by `forTypecase` alone. A `catch` clause's name is at the clause's type. Limit: the checker leaves the intersection of two tuple types as it is, so a name at a whole tuple type is no tuple (NEW-G-1), and a value whose type holds an intersection inside a tuple dies as it loads (R-559). The choice that a later worker would get wrong: to cast at each use of the name. Test: `compiler_tests/TypecaseClauseNameAboveSelector`. Detail: `compile-ladder/rung-compiled-dying-programs/REPORT.md`, "3. Step 4: the name of a `typecase` clause".
- **What stores a compiled function or tuple casts it to the arrow or tuple type of its place, and a cell's read relies on it.** A closure implements the interface of its own arrow type alone. An argument, a declaration's first value (`conditionallyCastParameter`), an assignment to a variable of an arrow type (`forAssignment`) and an element that a tuple binding hands to a local or a field (`castTupleElement`) are cast; a read of a cell then checks the class (`VarCodeGen.castCellValue`, the one cast of every kind of cell). Code that writes a cell in a new way must cast a function first, or the read raises `ClassCastException`. Limit: a function's result is not cast (NEW-G-2, R-1422). Test: `compiler_tests/ArrowVariableAssignedSubtype`. Detail: the same report, "4. Step 5: a function assigned to a variable".

## FACTS: sentences that change

- F-36: the title and its first sentences. `FnNameInfo.boundsFor` gives every static parameter that is no type itself as its static argument, a size, a `bool`, an `opr`, a `dim` and a `unit`; only a type parameter gives a type argument, its bound. An `opr` is shown by `compiler_tests/GenericNarrowThroughLaterSupertrait`, a `bool` by `BoolStaticArgMethodWrittenLink`; `dim` and `unit` are read only. A value whose type has a `bool` argument still stops at run time (R-763, R-764). The checker's stop at a method's `bool` argument is gone.
- F-57: "Compiled at each other built-in number type tried, the program dies at the getter (R-1602)" becomes: compiled they give a `T` at every built-in number type, since a dotted call on a type variable goes to the variable's bound that has the method (`CodeGen.typeVariableMethodOwner`; `tests/ZZOneGetterWalk.fss`; every number type in `perf-probes/dying-programs/programs/ReceiverEveryNumber.fss`).
- F-117: "no compiled test declares a mutable variable of arrow type" and the limit at R-1637 go. `compiler_tests/ArrowVariableAssignedSubtype` has a local, a captured local, a top-level variable and a field.
- F-134: "A `typecase` clause's name bound at a trait above its selector's object type ... fails the JVM's verification at a method call on it (R-1067)" goes; the new entry above has the rule. So does the pointer to R-1067's report.
- F-417: "a call on a binder typed above its element's type can fail the JVM's verification at run (R-1067), observed in runs" goes.
- F-575: "The read's cast stays each class's: ... The two casts differ at an arrow type (R-1637, ...); at a union both emit nothing" becomes: every kind of cell reads through one cast, `VarCodeGen.castCellValue`.
- F-614: "a call of the operator that an instance takes from the trait runs on neither path: the code generator crashes on it (R-1645), and walk stops at it" becomes: such a call runs compiled (`one_library_tests/OprParamImportedInstance`), and walk stops at it (R-1519).

## The specification

`Specification/appendices/changes.tex:7791-7792`, the clause "and the code generator crashes on a call of the operator that an instance of an imported API's trait passes (row~1645)" is false now and goes. The "and" moves to the clause before it, on row~1570.

## Revival change

Revival change: none. Each of the six programs is valid by the team's text, and the compiled path now runs it as that text says; what the implementation did was a defect.
