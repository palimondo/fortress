<!-- The lines of rung A of climb batch 46 for the project's record: FACTS, the ledger, the revival change. -->

# The record's lines of rung A

## FACTS

### New entry

- **One evaluator leaves the arguments of every compiled call, asked with what the called method's JVM parameters take: `CodeGen.evalArguments(x, args, at)`.** `at` is a `Taken` (`compiler/codegen/Taken.java`): one type for each JVM parameter, and the domain from which `NamingCzar.jvmSignatureFor` makes the descriptor. `Taken.at(domain)` is nothing at `()`, a tuple's elements at a tuple type and one value at any other type; `Taken.whole(type)` is one value also at a tuple type or `()`, as a generic operator or method takes it whose one declared parameter has a type parameter's type. The evaluator answers with a `Taken`, what it left, and the call names the method from that: the two differ only for a varargs declaration, where the number of arguments decides which method the call reaches (`evalVarargs`). It serves the argument of a function, a closure, a dotted method, a call at an opened size and one under a type assumption, and an operator's operands. Its parts serve every other place where a declared type takes a value: `evalFor` (one expression for one type, `pushFor` and then `castFor`) an assignment, a native operation's arguments and the result of a function, a method, a local function and a function expression; `evalBeside` (expressions that run beside each other, forked by `forkBeside` or in order) a tuple's elements, the first values of variables and fields, and the arms of a parallel `do`. So an overloaded function's name is the declaration that the declared arrow type takes at each of these places, also in a tuple expression (`madeAt`), and an operator's operands fork where `ParallelismAnalyzer` says so, also those of an operator with a varargs parameter, as the list display's, so their effects come in any order, as under walk. The choices a later worker would get wrong: to evaluate or cast at a new place by code of its own, in place of `evalFor`; and to keep in a field what one method left for the next. Limits: a tuple with an overloaded name that is the last expression of a block or of a branch does not get the declared type and dies at run time (NEW-A-2); an arm of an `if`, a `try`, a `typecase` or a `label` is still cast by `castResult`; `Taken` is made from the call's domain, of an operator with static arguments with a look at its schema (`takenBy`), and not from `Entry`. Tests: `compiler_tests/OverloadedFnValueOperand`, `OverloadedFnValueVariable`, `OverloadedFnValueTuple`, `OverloadedFnValueReturned`, `EnclosingOperatorTupleParameter`, `GenericOperatorTupleOperandCompiled`, `one_library_tests/OneLibraryOverloadedFnValueDeclared`, `OneLibraryVarargsOverloadedFunction`, `OneLibraryVarargsOperandsFork`. Detail: `perf-probes/one-evaluator/REPORT.md`, "2. The evaluator"; what landed, `compile-ladder/rung-one-evaluator-of-arguments/REPORT.md`.

If rung C lands, its `Conversion.convert` takes the place of `castFor` and `castResult`, and the first two limits go: C's own lines stand where they and this entry differ.

### Corrections

| Entry | What is false now | What to write |
|---|---|---|
| F-291 | "`()` fails whatever the bound (R-339), and so does a generic operator whose one parameter has the type parameter's type, applied to a tuple (R-1056)." | "`()` fails at a function or an object whatever the bound (R-339); a generic operator whose one parameter has the type parameter's type takes a tuple and `()` (`compiler_tests/GenericOperatorTupleOperandCompiled`)." |
| F-350 | "(for a function call and a dotted method call, the argument tuple: `CodeGen.evalArg`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.genParallelExprs`, which asks" | "(for a function call and a dotted method call, the argument tuple: `CodeGen.evalArguments`; an operator with a varargs parameter as any other: `one_library_tests/OneLibraryVarargsOperandsFork`), and every group, a `do`'s arms among them, goes through one method, `CodeGen.evalBeside`, whose forked half `forkBeside` asks" |
| F-378 | "Limit: a generic operator applied to a pair (R-1056)." | leave it out |
| F-390 | "(`CodeGen.evalVarargsArgs`, `emitVarargsArray`)" | "(`CodeGen.evalVarargs`, `emitVarargsArray`)" |
| F-473, in the text that rung E's record gives | "Where no call's parameter receives the name (`f = hh`, `g: ZZ32 -> ZZ32 = hh`, a parameter of type `Any`)"; "Refused with a message, where no call's parameter receives the name"; "The declared type of a variable, `g` above, does not choose the declaration." Its title says "where a call's parameter of arrow type receives it" | "Where no arrow type receives the name (`f = hh`, a parameter of type `Any`)"; "Refused with a message, where no arrow type receives the name"; the third sentence goes. In the title "where a declared arrow type receives it", and after "A parameter of an arrow type": "or a variable's, a field's, a tuple element's or a result's declared arrow type (`CodeGen.pushFor`; `one_library_tests/OneLibraryOverloadedFnValueDeclared`)". If rung E does not land, the entry as it stands gets the same changes, `forFnRef` is `pushFnRef`, and `genParallelExprs` is `forkBeside` |
| F-474 | "`forFunctionalRef` and `forFnRef` prepend" | "`callNamed` and `pushFnRef` prepend" |
| F-507 | "`CodeGen.genParallelExprs` asks" | "`CodeGen.forkBeside` asks" |
| F-561 | "the call's spread of a tuple-typed argument (`evalArg`)"; "An operator's one operand goes through `evalArg` where the operator's domain is `()` or a tuple type (`forOpExpr`; F-636)." | "the call's spread of a tuple-typed argument (`Taken.at`, `evalApart`)"; "An operator's operands go through `evalArguments` as a call's argument does (`forOpExpr`; F-636)." |
| F-613 | "(`CodeGen.genParallelExprs`)" | "(`CodeGen.forkBeside`)" |
| F-636 | "`CodeGen.evalArg` asks the parameter's type"; "an operator of one operand" | "`CodeGen.evalArguments` asks the parameter's type"; "an operator", and after the sentence: "Two or more operands of an operator with one parameter, as `<\| a, b \|>` for `opr <\| x: Any \|>`, are one value, their tuple (`evalTogether`; `compiler_tests/EnclosingOperatorTupleParameter`)." |
| F-640 | "an argument and a declaration's first value (`CodeGen.conditionallyCastParameter`); an assignment to a variable of an arrow type (`forAssignment`);" and "the value of a body, of an arm of an `if` or a `try`, and of a `label` (`castResult`)"; "since a cast of a tuple makes a new tuple" | "an argument, an operand, a tuple's element, a declaration's first value, an assignment and the value of a body (`CodeGen.evalFor`, whose one rule is `castFor`);" and "the value of an arm of an `if` or a `try`, and of a `label` (`castResult`)"; "since a cast of a tuple to another tuple type makes a new tuple (one of the type already is its own cast: the class loader's `castTo`)". Rungs J and C correct this entry too: where C lands, its text stands |

`coordinator/map/spec-to-implementation.md` names `genParallelExprs`, `forExprsParallel`, `forDoParallel`, `forFunctionalRef` and `forOpRef` in four rows of its table: now `evalBeside`, `evalBeside`, `forDo`, `callNamed` and `forOpExpr`.

## The ledger

### Rows closed

Commit: this rung's, as it lands.

| Row | Test |
|---|---|
| R-1056 | `ProjectFortress/compiler_tests/GenericOperatorTupleOperandCompiled.test` |

`tools/link-check/known.tsv` has no line for it.

### Rows changed, each a whole new line

R-1420 names what is still refused after rungs E and A. Its two expected failures come with rung E (`00c8bd76b0`), and both fail on this tree as they ask. If E does not land, they have to come along.

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| 1420 | compiled, an overloaded name as a value that no arrow type receives is refused where one of its declarations has static parameters or varargs: `g = sg` for `sg(x: RR64)` beside `sg[\nat n\](v: Vector[\RR64,n\])`; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/functions.tex`, "Function Applications" | `ProjectFortress/one_library_tests/XXXOneLibraryOverloadedFnValueGeneric.test` | climb batch 40 rung F | siblings: R-448, R-1009, R-1574. "Can't compile this reference to an overloaded function yet: no parameter of an arrow type receives it, and a declaration has static parameters or varargs", by `CodeGen.overloadedValue`: no one closure takes a call at every instance. The varargs form, `XXXOneLibraryOverloadedFnValueVarargs`. At a declared arrow type, as `g: RR64 -> String = sg`, a field's, an operand's or a result's too, it runs (`OneLibraryOverloadedFnValueDeclared`). So do declarations of different numbers of arguments (`compiler_tests/OverloadedFnValueArities`), and generic ones with written static arguments (`OverloadedGenericFnValue`). Workaround: declare the variable's type. |
| 1475 | compiled, a later arm of a parallel group nested inside another later arm is compiled again, with a new task class, for each copy of the enclosing arm: at nesting depth d, 2^d copies and 2^(d-1) task classes; at one thread the task trace names the copy's class | NEGATIVE-BOUNDED | design limit (codegen) | silent | none | climb batch 41 rung T skeptic | `CodeGen.forkBeside` compiles a later arm in its task class (`delegate`) and in line (`runArmInLine`); the enclosing arm's second copy compiles the nested group again, and `delegate` names a new task class each time. At 182e188f7e, a later arm holding `do c := n + 2 also do printTaskTrace(); d := n + 3 end`: the jar holds `$task0` to `$task2` (base: `$task0`, `$task1`) and four copies of the inner arm (base: one); at `FORTRESS_THREADS=1` the trace prints `Task: P$task2` where the base prints `P$task1`. Numeral places stay one (`CodeGen.placeOf`). Not tried: one task class for each arm node. |

### New rows

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| NEW-A-1 | compiled, a function expression without a declared result whose body is a tuple of which one element throws dies where its closure is made, `NoClassDefFoundError: java/lang/Object$RTTIc`: `pairing = fn (n: ZZ32) => (n, throw Stop)`; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/types-vals-vars.tex`, "Special Types" | `ProjectFortress/compiler_tests/XXXThrowInFunctionResultTuple.test` | climb batch 46 rung A | siblings: R-408, R-559. The result's type is `(ZZ32, BottomType)`. `NamingCzar` writes `BottomType` as `java/lang/Object`, so the static initializer of `AbstractArrow⟦FZZ32,Tuple⟦FZZ32,Object⟧⟧`, which the class loader makes, asks for a run-time type class that no class is. Linked by `ThrowInFunctionResultTupleLink.test`. A tuple with a throw that stands in the code around it runs (`ThrowInTupleCompiled`). Workaround: declare the result, as `fn (n: ZZ32): (ZZ32, ZZ32) => (n, throw Stop)`. |

**Only if rung C does not land.** C closes this one (`compiler_tests/OverloadedFnValueInBranch`), and then it needs no row.

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| NEW-A-2 | compiled, an overloaded function's name in a tuple at the end of a block or a branch dies at run time, 'Unable to read serialized data for Intersection': `fns(a: ZZ32): (ZZ32 -> ZZ32, ZZ32) = do b = a + 1; (h, b) end` for `h(x: ZZ32)` beside `h(x: Any)`; walk prints 1 | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/functions.tex`, "Function Applications" | explorations/perf-probes/one-evaluator/NameInBlockTuple.fss | the probe one-evaluator | siblings: R-1421, R-559. The declared type reaches the function's body (`CodeGen.evalFor`) and not the body's last expression, so the tuple is made at the name's own type, an intersection of arrows, which no class names. As the whole body, `= (h, 5)`, it runs (`compiler_tests/OverloadedFnValueReturned`). Workaround: bind the tuple to a variable of the declared type first. |

R-1546 needs no addition. The probe's fifth draft, `{// n, 5 //}` for `opr {// a: T, b: T //}`, runs here, since climb batch 45 closed the row.

## Revival change

Revival change: none. The change repairs the compiled path where it departed from the team's own rules: the specification has an operator's operands run in parallel, and walk runs them so, passes the tuple of several operands to one parameter, and takes an overloaded name by its declared type.
