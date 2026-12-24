<!-- What rung P of climb batch 44b hands to the project's record: a FACTS entry, the rows that it closes, changes and adds, and the entries that its change makes stale. -->

# Rung P, a tuple or the void value at a parameter of type Any: for the record

## FACTS

A new entry, beside F-378 in "Landed semantics":

- **A compiled call puts its argument on the stack in the form that the parameter's type gives it, not the argument's.** `CodeGen.evalArg` asks the parameter's type, from which `NamingCzar.jvmSignatureFor` also makes the callee's descriptor. At `()` the argument is nothing, and a value of type `()` is evaluated and dropped. At a tuple type it is the tuple's elements, one JVM value each. At any other type, as `Any` or the one library's `Index`, it is one value, a tuple or `()` too. This holds at a function, a function value, a constructor, a dotted method, also of a type variable's bound, and a native binding, under both libraries. Limits: a call never reaches a declaration of another number of parameters, so a pair held at `(Any, Any)` runs `f(x: Any)` beside `f(a: ZZ32, b: ZZ32)` (R-1310); a parameter of type `()` cannot be read in the body (NEW-P-3); a type parameter at `()` (R-339); an object's one pair value parameter (R-1055); a generic operator applied to a pair (R-1056). The choice a later worker would get wrong: to spread a tuple because the argument has a tuple type. Tests: `compiler_tests/PairCallAtAnyCompiled`, `TupleArgumentAtAnyCompiled`, `VoidArgumentAtAnyCompiled`, `one_library_tests/OneLibraryPrintPairArgument`, `OneLibraryTryIgnorePair`. Detail: `compile-ladder/rung-tuple-at-any-parameter/REPORT.md`, "What changed, and where".

Entries that the change makes stale:

- **F-443,** "Against the one library, a program on the compiled path can die at run time ...": its first list ends "and a generic function whose body is `cast[\T\](())`, whose class fails the JVM's verification as it loads (R-1459)". That runs now (`compiler_tests/VoidArgumentAtAnyCompiled`). The part goes, and the citation of R-1459 at the entry's end.
- **F-378,** "A compiled method passes a parameter of a declared tuple type as the tuple's elements ...": "a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter" is still so, and a parameter of type `Any` now takes it boxed too. A pointer to the new entry says it.

## Ledger rows

Closed by this rung's commit, each with its test:

| row | test |
|---|---|
| R-1166 | `ProjectFortress/compiler_tests/PairCallAtAnyCompiled.test` (and `one_library_tests/OneLibraryTryIgnorePair.test`, `OneLibraryPrintPairArgument.test`) |
| R-1080 | `ProjectFortress/compiler_tests/TupleArgumentAtAnyCompiled.test` |
| R-1679 | `ProjectFortress/compiler_tests/VoidArgumentAtAnyCompiled.test` |
| R-917 | `ProjectFortress/compiler_tests/AnyNativesIntrinsicCompiled.test`, 'a pair's type name, the call an operand' |
| R-1459 | `ProjectFortress/compiler_tests/VoidArgumentAtAnyCompiled.test`, 'at a generic function with a written static argument' |

R-1558, its whole new line. It stays a row of walk, and its last sentence, the code generator's stop, is no longer so. The compiled checker's half is NEW-P-2.

| 1558 | under walk two numerals do not reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`: `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))`, and `h(1, 2)` runs `h(p: Any)` beside `h(a: NN32, b: NN32)` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/conversions-coercions.tex`, "Coercion Resolution" | explorations/compile-ladder/rung-walk-choice-varargs-numerals/probes/NumeralPairBesideAnyParam.fss | climb batch 42 rung W2's skeptic | siblings: 1508, 1509, NEW-P-2. By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one that its default fits, and a tuple coerces element by element; `(NN32, NN32)` lies strictly below `Any`. Walk's `belowByNumerals` seeks only overloads whose normalized domain has as many types as the one that fits at the default (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3023` at a72e2d6a8d). The probe printed `g(p: Any)` and `h(p: Any)` on 2350a5d511 and on a72e2d6a8d. The compiled checker chooses the same: NEW-P-2. |

New, in section 3, "Traits, objects and components", beside R-1360:

| NEW-P-1 | under walk, an assignment of `()` to an object's field from outside the object changes nothing: after `c.x := ()` for `object Cell(var x: Any)`, `c.x` holds its old value; so too where the `()` is a variable's or a call's value | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/expressions/bindings.tex`, "Assignments" | `ProjectFortress/tests/XXXFieldAssignedVoidWalk.fss` | climb batch 44b rung P | siblings: 1360, 1647. An assignment to a field calls its setter with the value. After the getter and setter desugaring a field `x` has the methods `x()` and `x(v)`, which walk cannot tell apart at an argument `()`, as rows 1360 and 1647 say; that the call runs the getter is read, not traced. An assignment inside the object, `x := ()`, stores the value. Compiled, `c.x` holds `()`. Workaround: a method of the object that assigns the field. |

New, in section 5, "Overloading on the compiled path: checker and dispatch", beside R-1510:

| NEW-P-2 | the compiled checker does not let two numerals reach a declaration of one pair parameter, or of two parameters, beside one of a single parameter of type `Any`: `g(1, 2)` runs `g(p: Any)` beside `g(p: (NN32, NN32))`, and `h(1, 2)` runs `h(p: Any)` beside `h(a: NN32, b: NN32)` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/conversions-coercions.tex`, "Coercion Resolution" | `ProjectFortress/compiler_tests/XXXNumeralPairBesideAnyCompiled.test` | climb batch 44b rung P | siblings: 1558, 1510. By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one that its default fits, and a tuple coerces element by element; `(NN32, NN32)` lies strictly below `Any`. Until a compiled call could pass a tuple at a parameter of type `Any`, the code generator stopped at such a call and hid the choice. Under both libraries. Walk chooses the same, R-1558. Workaround: a typed value, `a: NN32 = 1`. |

New, in section 12, "The compiled path: constructs, crashes and the switch-over":

| NEW-P-3 | compiled, a parameter of type `()` that its body reads dies when the body runs, 'NoClassDefFoundError: Component$x', in a function and in a function expression: `same(x: ()): Any = x` called as `same(())` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/types-vals-vars.tex`, "Special Types" | `ProjectFortress/compiler_tests/XXXVoidParameterReadCompiled.test` | climb batch 44b rung P | siblings: 339. Under both libraries, also on 04d3f8648b. `CodeGen.addParams` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4363`) binds no variable for a lone parameter `()`, which takes no JVM parameter, so the name is read as a top-level variable's class. So dies `tests/singleArgInference.fss`, a list comprehension over a generator of `()`. By reading, a local variable of that name set to the void value mends it. Walk is right. Workaround: write `()` in the body. |
| NEW-P-4 | a `throw` expression as an element of a tuple stops the compile, 'subtypeCompareTo(class ...BottomType class ...BottomType) is not implemented!': `t: Any = (throw Stop, k)` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/types-vals-vars.tex`, "Special Types" | `ProjectFortress/compiler_tests/XXXThrowInTupleCompiled.test` | climb batch 44b rung P | siblings: 761. `BottomType` is a subtype of every type, so the tuple expression is valid and throws. Under both libraries, also on 04d3f8648b. `NodeComparator` (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeComparator.java`) has no comparison of two `BottomType`s, and `CodeGen.conditionallyCastParameter` asks for one at the element, whose type and whose place in the tuple are both `BottomType` (the Java trace). Walk throws. Workaround: `throw` in a statement of its own. |

## Revival change

Revival change: none. The specification gives the behaviour, a tuple type and `()` lie below `Any`, and the interpreter had it. The compiled path now follows both.
