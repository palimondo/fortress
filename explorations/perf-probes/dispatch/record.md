<!-- What the record takes over from the probe dispatch, 31 December 2026: the rows that end with their tests, the rows that change, drafts of new rows without numbers, the facts and the sentences of the skills whose text changes, and the team's pieces that go, with where their ideas live on (P-210). REPORT.md beside it says what the branch brings and what is open. -->

# May this declaration run: what the record takes over

`Arm` is `ProjectFortress/src/com/sun/fortress/compiler/codegen/Arm.java`. A test without a folder is in `ProjectFortress/compiler_tests/`, and programs without one are in `explorations/perf-probes/dispatch/programs/`. "Before" is `d1bbbfa4ca`. A row ends with the rung that its table names, so a rung that lands alone takes its own table.

## Rows that end

### With the first rung, the static arguments

| row | what holds now | test |
|---|---|---|
| R-1257 | A call that writes static arguments runs a declaration that takes them, at them: a function, a functional method and a dotted one, across components too, and a reference as a value. | `StaticArgsPlainBesideGenericCompiled`, `DottedStaticArgsPlainBesideGenericCompiled`, `StaticArgBeyondNarrowedBound`, all three were `XXX…`; `StaticArgsWrittenImported`, `StaticArgsWrittenFunctionalMethodCompiled` |
| R-1437 | Two values at one type parameter have to lie below its bounds, not to have one run-time type. | `DispatchGenericArgumentsOfTwoTypes`, was `XXX…`; `DispatchInvariantArguments` |
| R-1568 | An operator parameter is found in the names of the value's types. | `OprArmDispatch`, was `XXX…` |
| R-699 | A type parameter that only the result type names takes what the call's static type asks of it. | `GenericInstanceReturnOnly`, was `XXX…` |
| R-499 | A value that fixes a parameter wins over the call's argument at its place. | `GenericPositionalBox`, `GenericPositionalFixed`, both were `XXX…` |
| R-1486 | One declaration that two types inherit at one instance of an `opr`-parameterised trait has one branch and one method. | `OprParamTwoObjectsOneInstance`, `OprParamThroughSubtrait`, both were `XXX…` |
| R-1749 | A bound at an operator argument compiles in a set. | `OprBoundInSet`, was `XXX…` |
| R-1815 | The component writes the dispatch of two functional methods that an instance makes alike under the name that the call has. | `FunctionalMethodMeetsNarrowerResult`, was `XXX…` |
| R-1822 | An arm whose static arguments hold an operator finds it. | `OperatorParameterMethodRedeclared`, was `XXX…` |
| R-1824 | A bound that names the trait's static parameter is read after the receiver has given it. | `GenericMethodBoundedByItsTraitParameter`, was `XXX…` |
| R-1845 | A `bool` static argument is tested as a size is. | `BoolStaticArgDispatch`, was `XXX…` |

### With the second rung, the condition

| row | what holds now | test |
|---|---|---|
| R-1587 | A declaration runs only where its size condition holds, at another component's and at written static arguments too. | `SizeConditionDispatchCompiled`, was `XXX…`; `ConditionInDispatchImported` |
| R-1821 | So a method's condition on its type's static parameter. | `MethodConditionInDispatch`, was `XXX…` |
| R-406 | Two instances of a trait at `true` and at `false` exclude each other. | `XXXBoolExtendsTwice`, which asks for the refusal now; `BoolInstancesExcludeCompiled` |

### With the third rung, the number of values

| row | what holds now | test |
|---|---|---|
| R-1308 | A call reaches another component's plain declaration from a varargs one. | `one_library_tests/OneLibraryCrossComponentVarargsReach`, was `XXX…` |
| R-1310, its note too | A dispatch chooses among declarations of every number of parameters. Where a call names a varargs declaration, one value of the static type `Any` that is a tuple or `()` hands over its elements, as far as the declaration's parameters take them. | `CrossComponentDispatchTupleParam`, `PairAtAnyTwoParameters`, `OverloadedFnValueTupleBesideElements`, all three were `XXX…`; the note, `one_library_tests/OneLibraryVarargsOneArgument`, `OneLibraryVarargsTakesWhole` |
| R-1507, R-1810 | A varargs declaration stands among the others at each number of values. | `one_library_tests/OneLibraryVarargsBesidePlain`, new |
| R-1726 | So do two varargs declarations. | `one_library_tests/OneLibraryVarargsPairChoice`, was `XXX…` |
| R-1086 | A varargs method compiles beside another that some arguments can fit too. | `one_library_tests/OneLibraryVarargsMethodOverlap`, was `XXX…` |
| R-1228 | A varargs function with static parameters compiles beside others. | `one_library_tests/OneLibraryVarargsGenericOverloaded`, was `XXX…` |
| R-1792 | A generic method compiles beside a varargs one. | `one_library_tests/OneLibraryVarargsMethodBesideGeneric`, was `XXX…` |
| R-1724, the code generator's half | An object's own `m(x: ZZ32)` compiles beside an inherited varargs one. The checker's half ends with `takes`. | `one_library_tests/OneLibraryOwnMethodBesideVarargs`, was `XXX…` |
| R-1725 | An override can have another shape of parameters than the method that it overrides. | `one_library_tests/OneLibraryVarargsOverridden`, was `XXX…` |
| R-1764 | `takes` ends it too, by other code. Whoever lands second leaves the row and its test out. | `one_library_tests/OneLibraryVarargsGenericMethod`, was `XXX…` |
| R-1086, a trait's varargs method below an inherited one with as many parameters | The receiver decides at the number that both take: `Some`'s `m(xs: ZZ32...)` runs at two arguments, not the `m(x: ZZ32, y: ZZ32)` of `Pair` above it, also where the call is made through `Pair`. Before, that one ran. R-1553, the checker's refusal of such a call at `Some`, stays with `takes`. | `one_library_tests/OneLibraryVarargsBelowInheritedPair`, new |
| R-1848 | A function dispatches beside its own component's constructor. | `ConstructorBesideFunctions`, new |
| R-1814 | Three functional methods in a chain, two alike at an instance, run. | `FunctionalMethodChainMeetsAtInstance`, was `XXX…` |

R-1814's test failed until the end of the branch, where every expected failure ran again. Which rung mended it I did not measure.

## Rows that change

- **R-851** ends for a type parameter (`ArrowDomainInferenceCompiled`, was `XXX…`) and for a generic type, at a function on the type itself, on one that it extends, on `Object` or `Any` (`ArrowDomainAboveCompiled`, new). Left, new text: "a compiled dispatch passes over `pair[\T\](f: (T, T) -> ZZ32)` for a function on `Any`, quietly, and `sized[\nat n\](f: Sized[\n\] -> ZZ32)` too; walk runs the first". Test: `XXXArrowOverAnyAtPairInDispatchCompiled`. The first waits for R-1708: the declaration would run and die at the cast of the function, so the quiet answer would become a death. In the second no value tells `n`, which is R-446's question; walk runs the declaration.
- **R-1212** ends for functions (`GenericBoundsSharedNameCompiled`, was `XXX…`). Left: two generic methods of one trait, dotted or functional, whose static parameters have one name, `h[\S extends Object\](x: S)` beside `h[\S extends Shape\](x: S)`, 'ZipException: duplicate entry' (`reader/RdMethodsOneParameterName.fss`; walk, `Shape Object`). The row needs a test for it. By reading: a function's own template is told apart by its place (`NamingCzar.OverloadNames.apart`), and a method's has the name of its finder, which each type that inherits it has to find by the method's header alone (`ClassPlan`).
- **R-559** gets one more route. Where nothing but two bounds without a least one gives a type parameter its argument, a dispatch runs the declaration at their intersection, and stops with this row's message where its parameters or its body name the type parameter (`XXXIntersectionInstanceInDispatch`, with `IntersectionInstanceInDispatchLink`). Before, a less specific declaration ran, silently, as under walk (R-591).
- **R-1723** gets a program for its compiled half, `OneValueAnotherTakes.fss`: for `w: Any = ("a", "b")`, `two(w)` runs `two(x: Any, xs: ZZ32...)` compiled and `two(a: String, b: String)` under walk. So too `m1(x: Any, xs: ZZ32...)` beside `m1(p: (Any, Any))` at `(3, "b")` held as an `Any`. And under walk, for `w` beside `numbers(x: Any, xs: ZZ32...)` alone, 'Unification error' (`one_library_tests/OneLibraryVarargsTakesWhole.fss`, green compiled).
- **R-538** keeps its second half alone. A declaration that a dispatch reaches runs at the bound under the call's static type now (`GenericInstanceUnfixed`, was `XXX…`; `GenericInstanceBounds`, `GenericPositionalBox`). The declaration that the static call chose still runs at the checker's instance: `explorations/compile-ladder/rung-spec-triage-export/probes/ProbeDispatchInstanceStatic.fss`. The text gives its bound there too (`basic/overloading.tex`, "Overloading Resolution"), so this is an open defect and no decision. The row needs a test of its own, since the old one passes.
- **R-446.** The compiled half of its note changes: the run stops with 'A call runs ev (SizeNotGivenCompiled, 7:1-30), and neither its arguments nor its type give the static argument n', no longer with a Java exception (`SizeNotGivenCompiled`). It does so also where the body does not read the size, which ran before (`SizeNotGivenUnread.fss`). Whether such a call is to be refused at compile time waits for item 35 of the review queue. Walk is as it was.
- **R-1389** keeps its second half: `h[\X\](x: X, y: Any)` beside `h[\X\](x: X, y: E)` in a trait `G[\E\]` (`XXXGenericMethodAtTraitParameter`, with `GenericMethodAtTraitParameterLink`). Its first, two methods that only their `where` bounds tell apart, ends with the second rung (`WhereBoundMethodOverloadCompiled`, was `XXX…`). The cause of the second: the name of a finder has each static parameter at its bound, the trait's too (`FnNameInfo.normalizedSchema`). New to the row: two such functional methods, called at an instance that makes them alike, stop the compiler, 'bug! Number of args does not equal number of parameters in StaticTypeReplacer' (`FunctionalGenericAlike.fss`). `CodeGen.overloadedValue` does not put the type's static arguments before the method's own. With that put right the program meets the duplicate field, so the two belong together.
- **R-1538:** the compiled dispatch decides a condition on a `bool` parameter (`BoolConditionDispatchCompiled`), and so do both paths the operator `IMPLIES`, which neither knew (`SizeConditionComparisonsCompiled`, `tests/SizeConditionComparisonsWalk`). The checker at a call and walk do not decide a lone one yet.
- **R-504**, a closed row, its note: with a written static argument the paths are alike now. `op[\ZZ64\](z, w)` runs the generic declaration on both, and `InferO2Z64` asserts that.
- **R-509:** its sentence on an argument typed `Any` goes. Compiled, `op[\T extends Number\](a: T, b: T)` runs for two numbers of two types now, as under walk. The instance still differs.
- **R-1290** is walk's alone now. Compiled, the call runs the generic method (`StaticArgsWrittenFunctionalMethodCompiled`). So its test asserts that and is an expected failure of walk: `tests/XXXFunctionalMethodStaticArgsWalk.fss`, was `FunctionalMethodStaticArgsWalk.fss`, which asserted today's 'plain'. The last sentence of its note, on R-724, no longer holds.
- **R-1048** gets what it waits for: the dispatch chooses right between `twice[\T\](x: T)` and a declaration at a pair. R-1827 still stands in its way.
- **R-1420, R-1574** stay: they are about a value that no arrow type receives, whose one closure has to answer at every instance. **R-339** stays: its fault is that a name writes `☃` for no parameter and for `()` alike, also where nothing dispatches.
- **R-307:** the names of its tests stay. Beside it, new: a program can hold a value of a type at a boolean in a variable of type `Any` and dispatch on it.

## New rows, drafts

- the checker stops, 'U is not in the kind env', where two generic functions with other numbers of type parameters take as many values: `two[\T extends Shape\](a: T, b: T)` beside `two[\T extends Object, U extends Object\](a: T, b: U)`; walk runs it | implementation gap (checker) | `advanced/overloading.tex`, "Declarations with Static Parameters" | `TwoNumbersOfTypeParameters.fss` | siblings: none found.
- the checker refuses a type parameter bounded by a trait at itself beside an unbounded one by the Return Type Rule, though both return a `String`: `which[\T extends Same[\T\]\](a: T)` beside `which[\T\](a: T)`; walk runs it | implementation gap (checker) | the same section | `BoundNamesItself.fss` | siblings: R-1048.
- the checker stops, 'T is not in the kind env', at a call of a functional method whose `where` clause names one of its trait's two static parameters. Walk runs a declaration whose condition is false there | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `XXXFunctionalMethodTypeConditionCompiled` | siblings: R-1821.
- a method whose `where` clause is false at an instance still hides the inherited method of the same parameter type there, on both paths: `K[\String\]().kind(1)` for `kind(x: Object) where { T extends Shape }` in `K[\T\]` over `Base`'s `kind(x: Object)` runs `K`'s. By the text a type inherits no method for which it has one of the same parameter type (`basic/traits.tex`, "Method Declarations"), and a condition that is false leaves a method out (`basic/trait-parameters.tex`) | question | both sections | `FalseConditionHides.fss` | siblings: R-1821. The checker decides it, and which of the two sentences wins is not settled.
- a `where` clause that asks two `bool` parameters to be equal, `where { b = c }`, is read by neither path. Beside another declaration of its name the compiler refuses it, 'Can't compile a declaration with this where clause among others of its name yet.' | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `BoolsEqual.fss` | siblings: R-1538. No declaration of the libraries or of a gated program has one.
- under walk, instances of a trait at different booleans or sizes do not exclude each other: an object can extend `Vec[\2\]` and `Vec[\3\]`, and two functions at `Flag[\true\]` and `Flag[\false\]` are refused at load | implementation gap (walk) | `basic/types-vals-vars.tex`, "Trait Types" | `TwoSizesOfOneTrait.fss`; the booleans, `BoolInstancesExcludeCompiled.fss` under walk | siblings: R-406.
- under walk, a generic varargs declaration runs beside another component's more specific plain one: `e(o, o)` for `e[\T extends Object\](xs: T...)` beside `e(a: ZZ32, b: ZZ32)`, 'generic varargs 2 =/= two ZZ32' | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | `one_library_tests/OneLibraryCrossComponentVarargsReach.fss` under walk | siblings: R-1505.
- walk's choice between a generic varargs functional method and a plain one changes from run to run: `tally(One, 1, 2)` gives 'generic 2' in two of six runs, else 'two ZZ32' | implementation gap (walk) | the same section | `WalkChoiceVaries.fss` | siblings: R-1505.
- under walk, `f[\X extends Object\](x: X, y: X)` runs beside the more specific `f(p: (V, V))` at two values of `V`; compiled, the pair runs | implementation gap (walk) | `basic/overloading.tex`, "Overloading Resolution" | `TupleBesideGeneric.fss` | siblings: R-1505.
- walk refuses at load a functional method with a varargs parameter beside one that its trait inherits, though its receiver makes it the more specific: `f(self, xs: ZZ32...)` in `Some extends Pair` over `Pair`'s `f(self, x: ZZ32, y: ZZ32)`, 'fails because of ambiguity in overlapping rest (...) parameters'. Compiled, `f(p, n, n)` runs `Some`'s | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | `VarargsFunctionalMethodBelowPair.fss` | siblings: R-1525, which was the same for dotted methods.
- the checker refuses `override` on a generic method that repeats the header of the one that it overrides | implementation gap (checker) | `basic/traits.tex`, "Method Declarations" | `OverrideOfSameHeader.fss` | siblings: R-1727, which has walk's half.
- compiled, a call that writes a static argument dies at a generic override of another shape that does not take the call's values at it: `t.generic[\ZZ32\](n, n)`, where `O` has `override generic[\Y\](x: Y)` over `generic[\X extends Object\](a: X, b: X)`, 'Overloading instanceof match failure'. Walk runs the overridden one | question | `basic/overloading.tex`, "Applicability to Dotted Method Calls" | `OverrideAtWrittenArgument.fss` | siblings: R-1725. At `Y = ZZ32` the override takes no pair, and it hides the other. Before, 'ClassCastException'.
- compiled, `CVSingleton(a: Any)` of `Library/CovariantCollection.fss` makes a `Singleton[\Any\]`, whatever its value is, where walk makes one at the value's type | question | `basic/overloading.tex`, "Overloading Resolution" | none; read in the code | siblings: R-538. It is P-48's rule. Its one user, `tests/CovCollTest`, runs under walk alone.

- under walk, the parameter type of a function does not fix a static parameter through a trait that the declaration's type extends: `box[\T\](f: Box[\T\] -> ZZ32)` beside `box(x: Any)` is passed over for a function on `Shelf[\Circle\]`, where `Box[\T\]` extends `Shelf[\T\]`; nor do two parameters of one such type, `twice(f: Box[\T\] -> ZZ32, g: Box[\T\] -> ZZ32)` at two functions on `Box[\Circle\]`. Compiled, both run | implementation gap (walk) | `basic/types-vals-vars.tex`, "Arrow Types" | `compiler_tests/ArrowDomainAboveCompiled.fss` under walk | siblings: R-851, R-591.
- under walk, a generic dotted method that a trait's instance gives is passed over for a plain one at `Any`: `look[\T\](x: Two[\K, T\])` in `Holder[\K\]` beside `look(x: Any)`, at `Numbers extends Holder[\ZZ32\]` and a `Two[\ZZ32, String\]`; compiled, `two` | implementation gap (walk) | `basic/overloading.tex`, "Overloading Resolution" | `InstanceMethodBesideAny.fss` | siblings: R-1367.

These are older than the probe: `d1bbbfa4ca` answers each in the same way. The reader of the branch found them (`READER.md`), and their programs are in `reader/`.

- two functions alone place two bounds without a least one on a type parameter, and the generic declaration is passed over, quietly, on both paths: `on[\T extends Shape\](f: T -> ZZ32, g: T -> ZZ32)` beside `on(x: Any, y: Any)` at a function on `Round` and one on `Red`, where `Ball` is both | implementation gap (codegen; walk) | `basic/overloading.tex`, "Overloading Resolution" | `RdArrowsAbove.fss` | siblings: R-591, R-559. A run does not know whether two types exclude each other, and where they do the generic declaration does not apply.
- the compile stops, 'Number of args does not equal number of parameters in StaticTypeReplacer', at a call that writes the static argument of a functional method of a generic trait that has two declarations which take it: `op[\Shape\](Leaf[\ZZ32\], Circle)`; walk, 'Failed to find any matching overload' | implementation gap (codegen; walk) | `basic/trait-parameters.tex` | `RdWrittenAtTraitsMethods.fss` | siblings: R-1389, whose draft above has the message and the place.
- the checker stops, 'T is not in the kind env', where an overloaded name with one generic declaration is an argument beside another: `app(tag, "s")` for `tag(x: Any)` and `tag[\T\](x: Pair[\T\])`; walk, `any` | implementation gap (checker) | `basic/inference.tex`, "The Static Arguments of a Call" | `RdOverloadedArgument.fss` | siblings: R-1674, the same call with the message 'Unbound type: T', and R-1009. It may be R-1674's own second form.
- the checker stops, 'K is not in the kind env', where a generic method's bound is its trait's static parameter, beside another method of the name, and the call stands in a generic function: `h.look(x, 1)` for `look[\T extends K\](x: T, y: ZZ32)` in `Holder[\K\]`; walk, 'Missing type K' | implementation gap (checker) | `basic/traits.tex`, "Method Declarations" | `RdMethodBoundNamesTraits.fss` | siblings: R-762, which is walk's half, R-1824.
- a reference that writes one static argument is refused where another declaration of its name takes two, 'FnRef has static arguments that a declaration of its name does not take': `f[\Object\]` as a value for `f[\T\](x: T)` beside `f[\T, U\](x: Box[\T\])`; walk, `Object` | implementation gap (checker) | `basic/trait-parameters.tex` | `RdReferenceWritten.fss` | siblings: R-1009.
- a `where` clause that asks two sizes to be equal, `where { n = m }`, is read by neither path: `sq(x: Mat[\n, m\])` runs for a 3 by 4 matrix. Beside other declarations of its name the compiler refuses it | implementation gap (checker; walk) | `basic/trait-parameters.tex`, "Where Clauses" | `RdSizesEqual.fss` | siblings: the draft above on two `bool` parameters, which can be one row with this.

## Facts whose text changes

With the first rung:

- **F-136**, title and text: "A generic arm of a compiled dispatch runs at static arguments that the values, the call's static type and the bounds give it, in that order. `Arm` finds them at compile time: from the static types of the call where they tell every one, and then the arm calls its declaration directly; else it says which run-time types to compare. Only a call that writes its static arguments hands them on by position." The limits on kinds, on numbers of static parameters and on R-499 go.
- **F-273**: "The compiled path's departure is an open defect: …" becomes "The compiled path gives this instance to each declaration that only the dispatch reaches. The declaration that the static call selected still runs at the checker's instance (R-538)."
- **F-376**: the limits on R-699, R-538 and R-1568 go, and the sentence on an arm's own `bool` or `opr` parameter: an `opr` one runs (`OprArmDispatch`).
- **F-433**: the departure of the compiled run time, "(R-1257 …)", goes. New: a call's written static arguments reach the run time by a mark on the name of what it calls (`Naming.WRITTEN_TAG`), and the class loader looks for the marked dispatch. The syntax tree says whether they are written (`staticArgsWritten` in `astgen/Fortress.ast`).
- **F-444**, F-473: R-1257's limit goes from each.
- **F-453**: "where a type parameter types both elements, it applies only to elements of one run-time type (R-1437)" goes, in **F-603** and **F-622** too. In F-603 also `OverloadSet.callersPrincipal`, `boundsHold`, the sentence "In a component's own set a generic arm runs at the template's static parameters only where they meet the arm's bounds", and the limit R-1749; R-1212's is one of methods alone.
- **F-39**: "On neither path does code read the operator at run time" becomes "A compiled dispatch reads it in the names of a value's descriptors, where an arm has an operator parameter (`RTHelpers.argumentsOf`)."
- **F-36**: "and a call dispatched over a parameter type with a `bool` argument stops the code generator (R-1845)" goes.
- **F-614**: "two types of a component that take one instance's operator stop the compile or the load (R-1486)" goes. **F-409**: R-1814 and R-1815 go. **F-455**: R-1821, R-1310, R-1086 and R-1725 go from its defects, and R-1389's part is the finders of a trait's generic methods alone.
- **F-50, F-174, F-250, F-277**: the clause on R-1212 speaks of methods alone in each, and from F-250 the one on R-1389.
- **F-69**: "and the compiled run dies reading the size (R-446)" becomes "and the compiled run stops with a message that names the declaration and the size (R-446)", with `SizeNotGivenCompiled` for its test.
- **F-585**: its counts. With the first rung most generic arms take static arguments that are known at compile time, and call their declaration directly. In the jar of `FortressLibrary`, of the methods that looked an arm up on `d1bbbfa4ca`, 121 by the same count, 65 look nothing up now. The same 121 had a median of 218 bytes, and have 132. Over the limit were 34, and are 26. The cause stays in part: which types to compare is decided in `Arm`, and the comparisons stand in the dispatch method as before. The count is the last commit's, not the first rung's
- **F-592**: "(R-538)" at "takes its instance from the value" goes: the instance is the bound now, unless the value fixes it.

With the second rung:

- **F-444, F-547**: a compiled dispatch tests the condition of a `where` clause, a size's, a `bool`'s and a trait constraint, on a method's type's static parameters too. The clauses on R-1587 go. In F-547, "a constraint on a `bool` parameter is decided by neither path" is true of a call alone.
- **F-48, F-67, F-167**: two boolean arguments exclude each other as two sizes do. R-406 goes from each.

With the third rung:

- **F-390**: from "A call reaches the declaration by the specification's expansion rule (`OverloadSet.VarargsExpansion`), but not always …" to "(R-1810)", the sentences on R-1086, R-1724, R-1792, R-1764 and R-1228 go. In their place: "One dispatch method for a name chooses among its declarations at every number of values. It takes the values as they come, one value that may be a tuple or `()`, or the array of a varargs parameter, whose length it reads (`Arm.Listed`). Where a call names a varargs declaration and its one argument's static type can hold a tuple, `Any` or a type parameter, the call asks at the run whether the value is one that the parameters take element by element (`CodeGen.evalOneOrItsElements`), but not of one under a type assumption, whose type is the assumed one at the run too. Beside `self` a tuple is one value."
- **F-443**: the items on R-1726, R-1810 and R-1310 go.
- **F-444**: "A call reaches only the members with as many parameters as the chosen declaration …" and the varargs call among the "three kinds of call" go, and "A declaration with a varargs parameter is never added to a set".
- **F-473**: "or one declaration takes a tuple and another as many parameters as the tuple has elements (R-1310 …)" goes. **F-636**: "a call never reaches a declaration of another number of parameters …" goes.
- **F-675**: `armCallsVarargsDeclaration` is gone.

New:

- "**One place says whether a declaration runs with the values of a compiled dispatch, and at which static arguments: `Arm`.** It is made at compile time and writes no bytecode. It holds the test of each value, what gives each static argument, what is left of the condition, and whether the static types say *never*. `OverloadSet.generateCall` writes the branch from it. The order of two declarations is `OverloadingOracle.before` alone, for functions, methods and the class plan, at each number of values. `StaticChoiceJUTest` shows how a compiler that chooses statically reads it (C3): it takes the first arm that always applies, if each before it never does. A later worker would get wrong: to take a type parameter that a call leaves open from the call's argument at its place, or from the join of the values; it is its bound (P-48; `basic/overloading.tex`, "Overloading Resolution"). Detail: `perf-probes/dispatch/DESIGN.md`, `REPORT.md`."

## Decisions

- **P-48**: "R-538: a compiled dispatcher that carries the static type …" is built for the dispatch. The declaration that the static call selected is left.
- **P-45**: its positional rule says which two declarations may stand together, not at which types one of them runs. The compiled path needs it now only for a call that writes static arguments. The box in `advanced/overloading.tex`, "Declarations with Static Parameters", says that the restriction goes "when the compiled dispatcher instantiates a declaration that way", and the dispatcher does now. Whether it goes is item 60 of the review queue. This branch leaves the rule and the text as they are.

## Sentences of the skills that change

- `references/compiler.md`, "What the compiled path cannot compile yet": of the point on a varargs parameter, all from "But there it refuses these two beside another declaration …" on goes, with both sub-points (R-1086, R-1228); and the point "An `override`, if one of the two methods has a varargs parameter …" (R-1725).
- The same file, "Traps of the compiled path": the point "The compiled dispatch, `OverloadSet`, ignores contravariance …" goes, but for a declaration whose arrow takes a pair, at a function on `Any` (R-851, R-1708). The switch `fortress.disable.contravariance` is gone.
- The same file, the point "Dispatch: walk searches at run time …": "The compiled path calls a dispatch method that `OverloadSet` generates" gains "from an `Arm` for each declaration".
- `references/sources.md`, the lines that give the sources of these (`:380`, `:1627`, `:1637`, `:2697`, `:2711`, `:2749` and those that name R-406, R-499 or R-1212).
- `explorations/coordinator/PLAN.md`: the entries that name the ended rows, and G5 of `reviews/architecture-debt-2026-12-22/evidence/codegen.md`, whose finding "It is a third inference beside the checker's and walk's" has its answer here: the decision is data now, and the bytecode of it stands in the dispatch method as before.

## The team's pieces that go, and where their ideas live on (P-210)

Checked against the team's last commit, `a874948ac`.

| piece | its idea | where it lives on |
|---|---|---|
| the inference in `OverloadSet.generateCall`, with `joinStackNoUnion` | a generic arm finds its static arguments in the values' run-time types, by lower and upper bounds | `Arm.infer`, which says what to compare, and `generateCall`, which writes it. The join of two values' types goes: P-48 asks for the bound |
| `return_type_structures` there, built and never read | the arm's result type takes part in the choice of its instance | `Arm`'s `match` of the result type against the call's |
| `ProjectProperties.DISABLE_CONTRAVARIANCE`, `fortress.disable.contravariance` | a way back from David Chase's half-built contravariance, "Preliminary disabling of contravariance" (`c35aac139`) | nothing: an arrow's parameter type is read contravariantly |
| `CodeGen.partitionByArgCount` | declarations of other numbers of parameters stand in sets of their own | one set for a name; its dispatch reads each declaration at each number of values (`OverloadSet`, `Signature.readings`) |
| `OverloadingOracle.getParamType`, `getDomainType`, `TypeSchemaAnalyzer.makeParamFromDomain` | one parameter's type, and the domain, of a declaration | `Signature.parameterTypes`, `domain` |
| `OverloadSet.tweakedSubtypeTest` | which of two arms comes first, their `self` types read as the types that they name | `OverloadingOracle.before` |

The other pieces that go are the revival's: `VarargsExpansion`, `callersPrincipal`, `boundsHold`, `atTemplateParams`, `armCallsVarargsDeclaration`, `hasPrincipalMember` (all `OverloadSet`), `forwardToMember`, `forwardToPrincipal`, `varargsCallDispatches`, `checkOverrideCompilable` (`CodeGen`), `varargsBesideAnother` and its helpers (`ClassPlan`).
