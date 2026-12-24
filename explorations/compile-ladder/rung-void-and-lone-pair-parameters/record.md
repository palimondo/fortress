# Rung V: the lines for the record

## FACTS

**New entry,** section "Landed semantics":

**What the code generator keeps of an expression's types goes by the node itself, since the equality of nodes leaves out an expression's type.** Two expressions of one text are equal nodes at any types: `ExprInfo.equals` compares nothing (`ProjectFortress/src/com/sun/fortress/nodes/ExprInfo.java`). `FreeVarTypes`, which gives the class of a function expression, a local function or a task its static parameters, keeps its answers in an `IdentityHashMap`; by equality the function in `ImmutableArray1`'s `fill` got the parameters of the one of the same text in `Vector`'s. The choice that a later worker would get wrong: a `HashMap` or `HashSet` over expression nodes holds only what their text decides, as the names in `FreeVariables`. Limits: a type's `opr` and `bool` parameters are not collected (NEW-V-2). Test: `compiler_tests/EqualTextClosuresCompiled.test`. Detail: `compile-ladder/rung-void-and-lone-pair-parameters/REPORT.md`, "2. Step 5: the row's cause was not the cause".

**F-378, changed.** Its limits lose "an object's one pair value parameter (R-1055); and". After "A compiled method passes a parameter ..." add: "A constructor binds its value parameters by the same method, `CodeGen.addParams`: one of a tuple type is the tuple's elements, and one of type `()` takes no JVM parameter and is a local variable that holds the void value (`compiler_tests/ObjectTupleValueParameterCompiled.test`, `ObjectVoidValueParameterCompiled.test`, `VoidParameterReadCompiled.test`). The elements have no name in the body's scope (`compiler_tests/PairParameterElementNameCompiled.test`)."

**F-561, changed.** The sentence on the callee's binding says that the dispatch's element arm "also takes a lone `()` or varargs parameter" and "keeps its own test of a lone tuple-shaped type, since moving it changes a `()` or varargs parameter's dispatch". It becomes: "the dispatch's element arm (`OverloadSet.java:1642`), which also takes a lone varargs parameter, keeps its own test of a lone tuple-shaped type, since moving it changes a varargs parameter's dispatch. Where the dispatch method takes one value, a member over `()` goes with the tuple arms: the arm tests the value as `()` and passes nothing, since `()` has no element whose test could keep another value out (`compiler_tests/VoidParameterDispatchCompiled.test`)."

**F-636, changed.** Its limits lose "a parameter of type `()` cannot be read in the body (R-1706), nor be an object's one value parameter (R-1709) or the one parameter of a method with static parameters of its own (R-1710)": all three run.

**PLAN,** the item "The code generator: R-1055 and R-1056; ...", loses R-1055.

## Rows that close

| row | commit | test |
|---|---|---|
| R-1706 | `40ea1ef219` | `ProjectFortress/compiler_tests/VoidParameterReadCompiled.test` |
| R-1709 | `4d9295818d` | `ProjectFortress/compiler_tests/ObjectVoidValueParameterCompiled.test` |
| R-1055 | `4d9295818d` | `ProjectFortress/compiler_tests/ObjectTupleValueParameterCompiled.test` |
| R-1710 | `5da1b5b7ff` | `ProjectFortress/compiler_tests/GenericMethodVoidParameterCompiled.test` |
| R-1707 | `84f1db418b` | `ProjectFortress/compiler_tests/ThrowInTupleCompiled.test` |
| R-1720 | `502ee2b235` | `ProjectFortress/one_library_tests/OneLibraryRunImmutableArrayFill.test` |

R-1720's notes name `CodeGen.getFreeVars` as the cause. It was the map of `FreeVarTypes`, kept by the equality of nodes.

## New rows, section "12. The compiled path: constructs, crashes and the switch-over"

| NEW-V-1 | on both paths, an object with a `var` field or `var` value parameter of type `()` does not load, since its getter and its setter take the same parameters: `object Cell(var v: (), n: ZZ32)`, compiled 'ClassFormatError: Duplicate method name "v"' | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/traits.tex`, "Abstract Field Declarations"; `basic/objects.tex`, "Field Declarations" | `ProjectFortress/compiler_tests/XXXVoidVarFieldCompiled.test` | climb batch 45 rung V | siblings: R-1360, R-1647, R-1704. The desugaring of getters and setters (`compiler/desugarer/DesugaringVisitor.java`) gives the field `v` the methods `v()` and `v(param_v: ())`. Compiled, a lone parameter `()` takes no JVM parameter, so both have one descriptor, and the class load stops before `run()`. Under walk the load refuses the pair: 'Overloading of v(param_v:()):() ... and v():() ... fails because their parameter lists have the same types'. Workaround: an immutable field, or a `var` field of type `Any`. |
| NEW-V-2 | compiled, a function expression that captures a variable whose type names an `opr` static parameter dies when it is made, `NoSuchMethodError` at the closure's constructor: `later[\opr OPA\](x: Tagged[\OPA\]): () -> ZZ32 = fn () => x.k` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/function.tex`, "Function Expressions"; `basic/trait-parameters.tex`, "Operator Parameters" | `ProjectFortress/compiler_tests/XXXOprParameterCapturedCompiled.test` | climb batch 45 rung V | siblings: R-763, R-1720. The closure's class is a template over the type variables and sizes that `FreeVarTypes` collects (`compiler/codegen/FreeVarTypes.java`), and an operator in a type is none of them, so `OPA` stays in the constructor's descriptor. `CodeGen.templateOverFreeTypes` writes every parameter's kind as a type, while the class loader puts an `opr` argument in by its kind, so the template must learn the kinds. By reading, a `bool` parameter is left out in the same way; its values do not run yet (R-763). Walk stops at the call of `later` (R-1367). Workaround: bind `x.k` in a local and capture that. |
| NEW-V-3 | compiled against the one library, a call of a dotted method that has static parameters of its own and a varargs parameter dies, `ClassCastException`: `Counter.count[\String\](4)` for `count[\T\](xs: ZZ32...): ZZ32` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/functions.tex`, "Function Applications"; `basic/expressions/method-invocation.tex`, "Dotted Method Invocations" | `ProjectFortress/one_library_tests/XXXOneLibraryVarargsGenericMethod.test` | climb batch 45 rung V, its skeptic | siblings: R-1086, R-1710. 'class fortress.FortressLibrary$ZZ32 cannot be cast to class ... ImmutableArray': the call of the method's closure passes the arguments as the call writes them, boxed as one tuple or alone, or the `()` of a call without arguments, where the closure takes the varargs array (`compiler/codegen/CodeGen.java:8992`). The same on the base, and for a method that an object inherits from a trait. A function with a static parameter and a varargs parameter runs, and so does a dotted method without the static parameter. Walk runs it. Workaround: a function, or no static parameter of the method's own. |

## Notes

R-1647: "An inherited `m(x: ())` alike." (`ledger.py note 1647 ... --check`: it fits.) Program: `ho(x: Any)` in `object Ho extends Lo` beside `ho(x: ())` in `trait Lo` loads under walk, and `Ho.ho(())` runs the first; the checker refuses the pair, 'Invalid overloading of ho in object Ho'.

R-1367: "Its call alone stops: 'Unification error'." (`ledger.py note 1367 ... --check`: it fits.) Program: `f[\opr OPA\](x: Tagged[\OPA\]): ZZ32 = x.k` called as `f[\+\](Tagged[\+\](9))` or `f(Tagged[\+\](9))`, for `object Tagged[\opr OPA\](k: ZZ32) end`; compiled it answers 9.

## Revival change

Revival change: none. The specification gives each of these programs its meaning, and the compiled path now follows it; no source of the team says otherwise.
