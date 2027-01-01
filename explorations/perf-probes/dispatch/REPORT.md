<!-- Report of the probe dispatch, 31 December 2026: what the branch brings, how a rung takes it, how each test fails before it, what was run and compared, and what is open. Beside it: DESIGN.md, the design as built; NEEDS.md, what it asks of the probe takes; READER.md, the reading of the branch by another worker, with its programs in reader/; record.md, what the record takes over; programs/, the small programs of the draft rows; trial/, the programs behind the choice of an instance, with the census's patch and the maker of random overload sets. By an Opus worker. -->

# When a compiled program may run a declaration

The branch is `probe/dispatch`, from `d1bbbfa4ca`, with the first rung of `probe/takes`, `b914c5fbdd`, merged in, and the repairs of its reader (`9edb588a81`, `READER.md`). "Before" is `d1bbbfa4ca`, and the last change of the code is `7859bf8b46`.

## What the branch brings

**The compiled program has one answer to "may this declaration run with these values, and at which static arguments".** It is `Arm` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/Arm.java`), made at compile time for one declaration and one dispatch method. It holds the test of each value, what gives each static argument, what is left of the condition, and whether the static types say *never*. It writes no bytecode. The number of values, the types and the condition it reads from `Signature`, the place of `takes`.

| who | what it asks |
|---|---|
| the dispatch method of functions and functional methods, a class's own and an imported one (`OverloadSet.generateCall`) | one `Arm` for each declaration, at each number of values, and writes the bytecode from it |
| the dispatch method of dotted methods, which the plan of a class places (`ClassPlan`, `CodeGen`) | the same |
| an overloaded name as a value | the dispatch method of its set, which is the value |
| a compiler that chooses statically, as C3 will | `Arm` and the order. `StaticChoiceJUTest` is a small reader that does it |

**The order of two declarations is decided once:** `OverloadingOracle.before`, for the dispatch, for the plan of a class and for the checker's list of what a call can reach (`STypesUtil.reachedOverloadings`), at the number of values that the question is about.

**Of the 24 rows of the brief, 20 end**, 9 of the 11 without an error among them. R-538 and R-1724 end in half, R-851 but for two forms, and R-446 gets a message that says what is wrong. Six rows beside them end too: R-406, R-499, R-1764, R-1814, R-1822, R-1848, and R-1212 ends for functions. `record.md` has each with its test.

The four calls of the brief run "a pair of numbers", "the generic one", "anything" and "a box of an operator".

**These places still decide by themselves:**

- `CodeGen.declarationReceivedAt` names one declaration for the arrow type that receives an overloaded name. A value that no arrow type receives stays refused where a declaration has static parameters or a varargs one (R-1420, R-1574): one closure would have to answer at every instance.
- Whether a method *overrides* another is another question (`ClassPlan.sameParameters`, `replaces`) and stays there.
- The class loader evaluates a condition on sizes for a class's own members (`Naming.readPostfix`), on the descriptors. The dispatch holds the same condition against the arguments that it found.
- The checker's list of the declarations that a call can reach holds functions, functional methods and varargs ones, and no dotted methods. Those come through the plan of the class.

## How a rung takes it

The branch can be taken whole, and that is what ran. To take it in rungs: these commits, in this order. In each pair the tests come alone, then the code with the deletion of what it replaces. A rung needs all above it, and the later repairs that the table gives it. The first needs nothing and can land alone.

| commit | what |
|---|---|
| `aa71164946`, `0445ff38f4` | **the place.** Today's decisions move into `Arm`. No answer changes, so there is no test, and equal class files are the proof |
| `2c086fcbcc`, `4211c3cd73`, `a4db634410`; `b25516492b`, `54410b1640` | **first rung, the static arguments.** Three commits of tests, two of code, which land together |
| `c94d78b217` | the merge of `takes`' first rung. Not needed where that has landed |
| `1e3fbed23e`, `0c6387fe35` | the first rung's `bool` static parameters |
| `ae4383b115`, `0b50f0b812`; `4de6068172`, `0edd4f18cf` | **second rung, the condition,** and R-406 in the checker |
| `99c0cf00d6`, `1f1cd5d225`; `dc77d19c1b` | **third rung, the number of values** |
| `086dfbe060`, `39db2a7e1a`; `a08f142e21`, `3fd122d36c`; `9365ed95fc`, `2417119359`; `f5bbf2eb3f`, `5692e80f02` | **fourth rung, the type that a call leaves open is its bound.** The repair of the library stands before the rule that needs it |
| `650a7f95cf`, `6faf6544e7` | the message where nothing gives a size (R-446) |
| `6fd77143a9`; `a323114552`, `47a648910b` | what the third rung lacked: `()` assigned to a field at `Any` ran the field's getter. Lands with the third rung |
| `ebd8ade970`; `5b327f676a` | what the third rung lacked: a trait's varargs method below an inherited one of the same values. Lands with the third rung |
| `76df363955`, `6cad1c8ea9`; `8d3cb41fb0`, `e854bd24c5`; `c3668182f1`, `ede938a173` | the reader's, each with its test: a `VerifyError` at a generic declaration of one parameter; a pair or `()` held at `Any` in a dispatch with a varargs declaration; varargs elements of tuple and arrow types. Land with the third rung |
| `3360dc2874`, `0fc7adcb4b` | one value held at `Any` at a call that names a varargs declaration hands over its elements (R-1310's note). Lands with the third rung |
| `ded904dd7e`, `551964eea6`; `386ea92674`, `89a8cba135` | what the third rung broke: one value beside `self` was taken apart; two declarations without an order between them, one with a varargs parameter, stopped the compiler. Land with the third rung |
| `26c60c0689`, `564692a1d6`; `83a737fd13`, `102a79894f` | a tuple made of a call's values where one of them is a tuple or a function, the repair taken from `probe/together-2` (`3afdeff9a0`); a pair that the call assumes to be an `Any`, and a pair beside `self`, are one value. Land with the third rung |
| `04a6350857`, `bf7cec834e`; `d686d6e70d`, `49153d5de2`, `ee763e2656`, `5e0a65c4b6` | from the readers of `probe/together-2`: an operator's varargs method beside one of two parameters; `()` at methods; an own method of one parameter beside an inherited varargs one, in the dispatch and in the checker. Land with the third rung |
| `a8d79aa17b`, `0f0f52bb92`; `5f2e50f1e8`, `cb3bc68f8c`; `26164a0db9`, `7859bf8b46` | **a varargs declaration that takes all the values as one tuple,** in the dispatch, and the overloading rules for it, which refuse a set where the dispatch would have to pick. The third rung may not land without them |
| `b11eba22c5`, `fb11173340` | a dispatch whose parameter type holds `Any` within a pair in a pair died, `NoSuchFieldError`, on the base too. Needs no other commit by its subject; I built it only here |
| `3976ee3505`, `37b08d9ab8` | the reader's: a dispatch runs a declaration at the intersection of two unrelated bounds, which takes back a part of `5692e80f02`; each of an open number of values has a say in the instance. Lands with the fourth rung |
| `f9a88b7e70`; `2ae03bc465`, `1044e0082d` | a gated program that asked for the wrong answer; a function whose parameter type lies above the one that is asked (R-851). Land with the first rung, the second pair on the reader's code |
| `43058de2ff` | the run time names no class of the compiler any more (`RunTimeAloneJUTest`). Lands with the third rung |
| `ee7d93bf2e`, `1faa72284a`; `776f8cce1c`; `65f6155f7f`; `2b4a9e06d7` | the reader for C3, with the *never* that it needs; R-1814's test; what nobody calls any more; R-1290's test, which asserts the right answer now and is an expected failure of walk |

**This branch had made these faults, and its own tests did not show them.** Each is mended, with a test:

| fault | found by |
|---|---|
| `()` assigned to a field ran its getter (`47a648910b`) | the comparison of the class files of single programs |
| the run time named a class of the compiler (`43058de2ff`) | `RunTimeAloneJUTest` on `probe/together-2` |
| a varargs method below an inherited one, `AbstractMethodError` (`5b327f676a`) | the interpreter's programs on the compiled path |
| one value beside `self` taken apart (`551964eea6`) | the worker of `takes`, on `probe/together-2` |
| no order between two declarations, `OptionUnwrapException` in the compiler (`89a8cba135`) | the worker of `takes`, on `probe/together-2` |
| `twice(f: Box[\T\] -> ZZ32, g: Box[\T\] -> ZZ32)` passed over for two functions on `Box[\Circle\]` (`1044e0082d`) | the new test of the same commit |
| varargs elements of tuple and arrow types, and a generic declaration of one parameter beside others: two deaths (`ede938a173`, `6cad1c8ea9`) | the reader of this branch |
| a tuple made of a call's values, 'argument type mismatch' (`83a737fd13`) | the reader of `probe/together-2`. Its program needs that branch, but `put[\T\](p: (T, String))` beside `put(xs: Any...)` dies here alone |
| `f(p asif Any)` took the pair `p` apart (`102a79894f`) | a comparison with walk |
| two values beside `self` were read as the pair that a functional method takes (`102a79894f`) | a comparison with walk |
| an operator's varargs method beside one of two parameters, `StackOverflowError` (`bf7cec834e`); an abstract varargs method beside an own one of one parameter, `AbstractMethodError` at the run (`5e0a65c4b6`); `()` and a pair held at `Any` at a dotted method ran the less specific one (`49153d5de2`, `ee763e2656`) | the last reader of `probe/together-2` |
| a pair held at `Any` ran `two(x: Any, xs: ZZ32...)` beside the more specific `two(a: String, b: String)`, where the base is right for functions (`0f0f52bb92`) | the same reader |
| sets in which two declarations take a tuple as one value and neither is the more specific were accepted, and the dispatch picked one (`0f0f52bb92`, `cb3bc68f8c`, `7859bf8b46`) | the coordinator's question; then random sets |

All but one are in the third rung, so look at that one with care.

**What two declarations do that both take a call and have no order.** The dispatch has no stop of its own, neither at the compile nor at the run: it runs the first of its arms. So the overloading check has to refuse each such set, and for one tuple of several values it did not. The base was no better: compiled, it ran `(String, Any), ZZ32... 0` where this branch then ran `Any, String`, both without a word. So it does with a tuple of five values as the value of a plain parameter or of a varargs one, for functions; two varargs methods of as many parameters it refused to compile. Now the compile stops, 'Invalid overloading of …', 'There are multiple declarations of … with the same parameter type' or 'For …, the return type of …', for functions, dotted and functional methods, an own declaration beside an imported one, and two imported apis (`XXXOneLibraryVarargsOneTupleRules`, `XXXOneLibraryVarargsTupleElementRules`). Walk picks without a word. One declaration whose own two ways have no order, `f(x: Any, ys: Any...)` at a pair, is not refused here. The dispatch takes the values one by one then. Its refusal goes with the static choice, on `probe/together-2`.

**Random sets of declarations, held against the specification** (`trial/tuple_sets.py`). A model of the rule makes two to four declarations whose plain and varargs parameters hold tuples of two to six elements, tries each call at which the choice can differ, and says whether one most specific declaration exists. The checker reads each set. An odd seed adds declarations until one call at most is without an answer, so that no other refusal hides that one.

| checker | sets | accepted and right | refused and right | accepted, no most specific one | refused, though valid |
|---|---|---|---|---|---|
| `0f0f52bb92` | 6,400, seeds 41 to 56 | not kept | not kept | 143, and 20 with `T...` | 3 |
| `7859bf8b46` | 24,000, seeds 41 to 100 | 11,120 | 12,862 | 0, and 16 with `T...` | 0, and 2 refused for a declaration's own two ways |

- The 16 have one cause, which is older than the probe and needs no varargs parameter: a declaration with a type parameter at two places counts as excluding one whose types there exclude each other (`programs/TypeParameterAtTwoPlaces.fss`, below and a draft row).
- I ran accepted sets that have a declaration of one `Any`, compiled, each call with its values held there. On `7859bf8b46` up to 40 sets of each of ten seeds: 5,823 calls, none wrong. On earlier states of these repairs, 13 seeds more: 7,861 calls, one of them wrong, in one of the 16 sets.
- `probe/together-2` at `51892dd9a1`, whose worker wrote the same repairs on other signatures: its checker gives the same counts as this one for seeds 41 to 56: 2,988 sets accepted and 3,408 refused, all rightly, and 4 accepted with `T...`.

**Shorter sets, compiled beside walk.** I compared 31 programs of random overload sets, compiled and under walk: 372 names, each with two or three declarations, one of them at least with a varargs parameter, as functions, dotted and functional methods, at numbers, strings and pairs held at `Any` (`trial/random_sets.py`). In 27 of them both paths ran and gave one answer at each call. In one, two calls were wrong as `programs/OneValueAnotherTakes.fss` was, and are right since `0f0f52bb92`. In three, walk stops at a varargs declaration whose parameters do not take a pair's elements (R-1723), and the compiled path does not. On `0f0f52bb92` once more, seeds 1 to 3: 687 calls, no wrong compiled answer, and 12 where walk stops or differs for that reason. The reader's `order_sets.py`, seeds 11 to 25, with its `compare.py`: 3,383 calls, none wrong.

**What shows that the first move changes no class file:** I compiled 241 programs, those that declare something generic beside others, with `d1bbbfa4ca` and with `0445ff38f4`, and compared the jars entry by entry (`explorations/coordinator/tools/byte-oracle/jarcmp.py`): 193 jars, 6,198 classes, none different. The message of `aa71164946` says 239 programs, which is wrong. The reader could not check this without a build of that commit.

I built the branch only as a whole at each commit. That the fourth rung stands without the third I have not tried.

**Where it meets `takes`:**

- R-1764 ends on both branches, by different code. Whoever lands second leaves it out: there `324d32d5b0` and `9d3b9db3bf`, here `OneLibraryVarargsGenericMethod` of `1f1cd5d225`, whose code cannot be taken out of `dc77d19c1b`. So this branch's code stands.
- `OverloadSet`: this branch's stands. Their `inferenceOrder` has no place there, since `Arm` finds the arguments in steps. Of the three rows that they draft for a dotted call, two end here: `WhereDottedRunTime` prints 'dotted bounded', and the program of `XXXGenericDottedBesidePairCompiled` passes. `OpenedSizeDotted` stays, 'For input string: "n#1"': its method has no other of its name, so no dispatch is asked.
- `Functionals` and `SExprUtil.withOverloadings`: a reference has one field more here, `staticArgsWritten`. Git reports no conflict in the second, the build does.
- Their rung 4 gives the variables of a `where` clause to a call. This branch reads them in the dispatch (`WhereVariableDispatchCompiled`).

## At which instance

This is settled by the text, and no decision of this branch. A declaration that a dispatch reaches runs "at the instance in which each type parameter is the intersection of the upper bounds placed on it" (`Specification/basic/overloading.tex`, "Overloading Resolution"), as P-48 has it and the team's last paper (`Papers/Variance/resolve.tex`, Solve-Step), which gives up the join of the values on purpose.

| case | runs at | shown by |
|---|---|---|
| a type parameter that a value fixes, as `T` by a `Box[\T\]` | that type | `GenericPositionalBox` |
| one that is a parameter's whole type | its bound under the static type of the call, not at the value's type, and not at the call's argument in the same place | `GenericInstanceUnfixed` |
| one that only the bounds of others touch, as `T` of the library's `opr APPCOV[\T, A extends T, B extends T\]` | its bound, `Any` | `GenericInstanceUnfixed`, `trial/AppAny.fss` |
| two bounds without a least one, `T extends {A, B}` | their intersection. Where the values of `T` have one type below both, that type stands for it. An intersection has no descriptor (R-559), so a declaration that names `T` in its parameters or its body stops there with a message | `GenericInstanceBounds`, `XXXIntersectionInstanceInDispatch` |
| any, where the call writes its static arguments | those, by position | `StaticArgsWritten…` |
| a size, `bool` or operator that nothing gives | none: the run stops with a message | `SizeNotGivenCompiled` |

P-45 lines two declarations up by position to say which may stand together. It does not say at which instance one of them runs. The box in `Specification/advanced/overloading.tex`, "Declarations with Static Parameters", calls that matching a restriction of the compiled implementation "that is not a rule of the language". Now only a call that writes its static arguments needs it.

**The library changed for the third line** (`Library/CovariantCollection.fss`, `3fd122d36c`). With `T` at `Any`, a list comprehension of five elements died with a `CastError`, and one of one element ran. `CVReduction[\T\]` knows its `T`, so its `join` asks for the result at `T` now. The team's two declarations of `APPCOV` stand as they were. `one_library_tests/OneLibraryRunCovariantAppend` runs list comprehensions of five elements, of elements of one type and of two, and in a generic function; `tests/CovariantCollectionArmsWalk` holds walk to the same. A set and a map comprehension of five elements ran under walk alone, since the checker refuses a program that imports `Set` and `Map`.

## How each test fails before it

Each quoted on the commit before its code. For the first three rungs that is what the base says too.

| test | what the commit before says |
|---|---|
| `ArrowDomainInferenceCompiled` | '2 =/= 1; a Shape -> ZZ32 beside a Box[Circle]' |
| `StaticArgsPlainBesideGenericCompiled`, `Dotted…` | 'plain =/= generic' |
| `StaticArgBeyondNarrowedBound` | 'narrow =/= wide; a function, the static argument written' |
| `StaticArgsWrittenImported`, `GenericBoundsSharedNameCompiled`, `OprParamThroughSubtrait` | `ZipException`, 'duplicate entry' |
| `StaticArgsWrittenFunctionalMethodCompiled` | 'plain =/= generic; m[\ZZ32\](Ob, n)' |
| `DispatchGenericArgumentsOfTwoTypes` | 'any =/= generic' |
| `DispatchInvariantArguments`, `GenericInstanceReturnOnly`, `OperatorParameterMethodRedeclared` | `ClassCastException` |
| `OprArmDispatch` | '1 =/= 2' |
| `OprBoundInSet` | 'Expecting a TypeArg when checking genericity' |
| `OprParamTwoObjectsOneInstance` | 'Two arms of a dispatch method that their order cannot tell apart' |
| `OperatorParameterMethods` | 'Shown =/= Own; …at Object' |
| `FunctionalMethodMeetsNarrowerResult` | `NoSuchMethodError` |
| `GenericMethodBoundedByItsTraitParameter` | 'Bad Scoping of static parameters found during runtime inference codegen' |
| `BoolStaticArgDispatch` | 'Only handling some static args of generic types' |
| `GenericPositionalBox`, `GenericPositionalFixed` | 'any =/= box'; 'tag =/= fixed' |
| `GenericInstanceBounds`, `GenericInstanceUnfixed` | 'Box[Sub] =/= Box[Base]'; 'Box[ZZ32] =/= Box[Number]' |
| `OverridePlainByGenericCompiled` | 'C.h C.h =/= A.h A.h' |
| second rung, and `BoolStaticArgDispatch`'s methods | in the messages of `ae4383b115`, `4de6068172`, `1e3fbed23e` |
| `PairAtAnyTwoParameters` | 'one value =/= two values; a pair at Any' |
| `CrossComponentDispatchTupleParam` | 'two Objects =/= tuple of ZZ32' |
| `OverloadedFnValueTupleBesideElements` | refused, 'one declaration takes a tuple and another its elements' |
| `OneLibraryCrossComponentVarargsReach` | 'varargs =/= ZZ32; f(o: Object = 3)' |
| `OneLibraryVarargsPairChoice` | 'ZZ32, Any, Any... =/= ZZ32...; three arguments' |
| `OneLibraryVarargsBesidePlain` | the compiler stops, 'Index 0 out of bounds for length 0' |
| `OneLibraryVarargsGenericOverloaded`, `…MethodOverlap`, `…MethodBesideGeneric`, `…Overridden`, `OneLibraryOwnMethodBesideVarargs` | refused, 'Can't compile a varargs ... yet' |
| `OneLibraryVarargsGenericMethod` | `ClassCastException` |
| `ConstructorBesideFunctions` | 'Unimplemented arm of jvm signature Foo($x:ZZ32)' |
| `OverrideByOneGenericParameterCompiled` | 'VerifyError: Bad local variable type' |
| `FunctionalMethodChainMeetsAtInstance` | `StackOverflowError` |
| `GenericInstanceUnfixed`, fourth rung | 'Box[Circle] =/= Box[Shape]; a parameter that nothing names', then 'Box[Number] =/= Box[Any]; a parameter that bounds two others' |
| `GenericInstanceBounds`, fourth rung | a small program with the same call prints 'any' where it printed 'generic' before the branch |
| `OneLibraryRunCovariantAppend`, `CovariantCollectionArmsWalk` | 'ZZ32 2 =/= Number 2; of pieces at a narrower type', on both paths; 'NonEmpty ZZ32 =/= NonEmpty Number' |
| `SizeNotGivenCompiled`, `NatKnownSizeArm` | `NumberFormatException`, 'For input string: "n"' |
| `VarFieldAssignedSubtypeRun`, new lines | on `65f6155f7f`, `ClassCastException`. It stored `()` on the base |
| `RunTimeAloneJUTest`, not new | red from `dc77d19c1b` on: '1 uses: com.sun.fortress.runtimeSystem.RTHelpers$2 uses com.sun.fortress.compiler.WellKnownNames' |
| `OneLibraryVarargsBelowInheritedPair` | 'Pair =/= Some; two arguments, through the trait of the pair', as on the base. At one or three arguments an `AbstractMethodError`, where the base ran `Some`'s |
| `PairAtAnyTwoParameters`, the reader's line | 'VerifyError: Bad type on operand stack in arraylength' |
| `OneLibraryVarargsPairChoice`, the reader's lines | 'at Shape =/= at Circle'; `NoSuchFieldError`; 'Unable to read serialized data for Abstract\=Arrow...' |
| `OneLibraryVarargsOneArgument`, its four steps | 'Any... 1 =/= ZZ32... 1'; '1 =/= 2; a pair held at Any, one declaration'; 'ZZ32... 1 =/= Any... 1' beside `self`; '2 =/= 1; a pair assumed to be an Any' |
| `OneLibraryVarargsPairChoice`, its last lines | 'argument type mismatch' at `put`; `IncompatibleClassChangeError` at `beside`, and a small program with `besideAt` prints '(T, String)' for 'Any... 2' |
| `OneLibraryVarargsTakesWhole` | green before too: it holds that a value whose elements the parameters do not take stays one value |
| `OneLibraryVarargsNoOrder`, its first cases | the compiler stops, `OptionUnwrapException`. The base compiles and runs it |
| `XXXIntersectionInstanceInDispatch` | 'any =/= both', where the run has to stop now |
| `ArrowDomainAboveCompiled` | 'any =/= twice; two functions on Box[\Circle\]'. The base fails at 'any =/= box; a function on Any' |
| `XXXArrowOverAnyAtPairInDispatchCompiled` | an expected failure, before and after: 'any =/= pair' |
| `XXXFunctionalMethodStaticArgsWalk` | asked for 'plain' before, as walk still answers, and as the base did compiled |
| `OneLibraryVarargsOperatorMethod` | `StackOverflowError`. The base refuses it at the compile |
| `OneLibraryVarargsVoid` | 'Any =/= Any, Any... 0'; the `()` held at `Any` runs the varargs method beside one without parameters. The base stops in `ClassPlan.joined` |
| `OneLibraryVarargsBelowOwnAny` | a pair held at `Any` runs the trait's varargs method, and not the object's own |
| `XXXOneLibraryVarargsOneTupleRules` | 2 of its 8 errors |
| `OneLibraryVarargsTakesTuple`, `OneLibraryVarargsNoOrder`, `OneLibraryVarargsBetweenImported` | 'Any, ZZ32... =/= String, String; two strings held at Any'; 'Any, Red... 0 =/= Any, Color; held at Any, a blue'; 'Any, ZZ32... 0 =/= Any, Any; a pair held at Any' |
| `XXXOneLibraryVarargsTupleElementRules` | 1 of its 7 sets is refused; on `cb3bc68f8c` 6 |
| `OneLibraryVarargsMethodsMeetAtPair` | refused, 'Invalid overloading of m in object O', as on the base. Walk refuses it at load |
| `GenericMethodAnyInNestedType` | 'NoSuchFieldError: Class fortress.AnyType$Any does not have member field … RTTI', as on the base. Walk runs it |
| `StaticChoiceJUTest` | says 'open' where the program runs 'g a' |

`FunctionalMethodAtInstanceOfItself` passes before too: it holds what an earlier form of this code broke. Six tests asked for the wrong answer before, and changed: `CrossComponentDispatchGenericCover`, `InheritedGenericTwoStaticParameters`, `OperatorParameterMethods`, `OverridePlainByGenericCompiled`, `InferO2Z64` and `XXXFunctionalMethodStaticArgsWalk`. The last two asked that a call which writes a static argument run the plain declaration.

**The generic neighbours.** Each rule is also asked at generic declarations, called from inside another generic function with its static parameter as an argument. In the tests these callers are named `…Generic` or `…Within`:

| rule | where its neighbours are |
|---|---|
| the values' types against the bounds | `DispatchGenericArgumentsOfTwoTypes`, `DispatchInvariantArguments`, `GenericInstanceBounds`, `ArrowDomainInferenceCompiled` |
| the instance | `GenericInstanceUnfixed`, `GenericInstanceReturnOnly`, `GenericPositionalBox`, `GenericPositionalFixed` (`viaT`), `GenericMethodBoundedByItsTraitParameter` |
| written static arguments | `StaticArgsPlainBesideGenericCompiled`, `BoolStaticArgDispatch` (`writtenGeneric`) |
| `bool` and operator parameters | `BoolStaticArgDispatch`, `OprArmDispatch`, `OprBoundInSet`, `BoolInstancesExcludeCompiled` |
| the condition | `SizeConditionDispatchCompiled`, `MethodConditionInDispatch`, `ConditionInDispatchImported`, `WhereVariableDispatchCompiled`, `WhereBoundMethodOverloadCompiled`, `BoolConditionDispatchCompiled` |
| the number of values | `PairAtAnyTwoParameters`, `CrossComponentDispatchTupleParam`, `OverloadedFnValueTupleBesideElements`, `OverrideByOneGenericParameterCompiled`, and each `OneLibraryVarargs…` test |

## The class files

**A dispatch method of plain declarations is the same as before**, but where a tuple or `()` held as one value can reach a declaration of another number of values, and in a few the order of two tests that exclude each other.

**The prelude's classes:** 12 of about 500 differ, 6 of them only by the mark `☆` on the name of a call that writes its static arguments. 9 are new, each the dispatch at such a call. In code differ:

| what | before | after | why |
|---|---|---|---|
| `CompilerBuiltin`: 7 tables of closures | there | gone | nothing read them |
| `CompilerBuiltin.str(Any)`, instructions | 16 | 75 | its other declarations take two, three and four values, so a tuple held as `Any` reaches them, and `()` too |
| `CompilerLibrary.debugString(Any)` | 16 | 165 | the same, with up to six values |
| 4 templates of `nest` | 137 | 129 | two tests gone that the type before them had answered |

**The one library's:** 297 classes differ, 170 of them only by the mark. In the other 127, methods:

| methods | instructions before and after | why |
|---|---|---|
| 95 shorter | 14,286 to 9,962 | static arguments that the call's types tell are not looked up any more: 166 lookups of a closure and 280 of a descriptor are gone |
| 60 gone, 8 new | | tables of closures that nothing read, and those of the changed `join` and of written static arguments |
| 7 longer | 82 to 126 each | a test for `()`: `array1(T)`, `array2`, `array3` beside `array1()` and the others, `print`, `println`, `errorPrint`, `errorPrintln` at `Any` beside `println()` |
| 14 longer | 1,647 to 1,799 together | `+`, `-`, `MAX`, `MIN` of an array and a number, `=`, `NE`, two internals of arrays: the declaration's `T` is held equal to the dispatch method's. `distribute` tests its `where` clause, 83 to 91. `CVReduction.join`, 5 to 11, is the library's change |
| 22 of equal length | | the hash of a changed name, the order of two tests, a line number in a name |
| 2 initializers | 1,046 to 830 | the tables that are gone |

**More dispatch methods are small enough for HotSpot to inline.** In the jar of `FortressLibrary`, 121 methods looked an arm up at run time (`loadClosureClass`). The same 121 are now 132 bytes in the median, from 218, and 26 of them are over the limit of 325 bytes, from 34. 65 look nothing up any more. I timed no program.

These counts are of `65f6155f7f`. No later commit changes a class of either library, 492 of the prelude and 2,374 of the one library. The last comparison is of `7859bf8b46` with `102a79894f`.

**The reader compared too,** from the old code to `1faa72284a`: MicroGptFlatQuick, MicroGpt and ArrayAlgebra differ only in names. Of the methods of `FortressLibrary`, 14,528 are the same and 360 differ, mostly in names or by fewer tests. More tests stand only in the generic arms of `+ - MIN MAX = CMP NE`, and one each in `array1`, `array2`, `array3` and `print`. The path of a scalar `+` in a `SUM` is unchanged. This stands here in place of a timing, which nobody made.

**Of the gated programs,** I compiled with both compilers the 241 that the first commit was compared on, chosen because they declare something generic beside others. 184 have a jar on both sides under one name. 47 jars are equal and 10 differ by the mark alone. In the others 221 classes differ in code: 100 are shorter, 11,584 lines of `javap` from 13,195, and 81 are as long as before. 40 are longer, 4,483 from 3,820, for these reasons:

- a static argument that is invariant is tested in both directions, `NatRtDisp` and its like. Before, `Vec[\ZZ32\]` could pass for `Vec[\Object\]`'s arm (`DispatchInvariantArguments`);
- a dispatch at written static arguments has a table of its own (`GenericTraitFunctionalMethodOverride`);
- a value that can be a tuple or `()` is read as one (`VarargsBesideGenericOneParameter`);
- the arm's instance is found in the value where the method's own static argument was taken unasked (`GenericTiesDeclaredCompiled`).

**Two things can be slower.** A call of a varargs declaration makes its array in each case now, also where a plain declaration then answers. And a call that names a varargs declaration and has one argument of the static type `Any`, or of a type parameter that can hold a tuple, asks at the run whether that value is a tuple. No other call pays for that.

## What a static choice reads from it

`StaticChoiceJUTest` is a reader of a few lines. It takes the first arm that the static types say always applies, if each before it never does, and else leaves the call open. It asks this at 32 calls on the prelude and 45 on the one library, the cases of the brief among them, runs the program, and compares. No choice differs from what ran. For this `Arm` had to say *never* also where a static argument that the values' types fix breaks a bound (`1faa72284a`).

## What was run

No gate, no whole suite, no clean build.

On `7859bf8b46`, the last change of the code:

| what | result |
|---|---|
| every unit test class, as below | 94 classes, 690 tests, 0 failures |
| every expected failure of `one_library_tests/` and of `compiler_tests/`, each with its compile half | 36 and 667 tests, all fail as they say |
| the nearest tests, on the one library and on the prelude | 273 and 112 tests, all pass |
| the 18 programs of the gate's list for the compiled path that have a varargs parameter (`suite-compiled/run.sh`) | all pass |
| the classes of both libraries against `102a79894f` | 492 and 2,374, none differs |

The changes since `102a79894f` are about varargs declarations and one test of a descriptor, so the wider search below ran there and not again. On `102a79894f`:

| what | result |
|---|---|
| every unit test class, by the gate's track for them (`fastTrack` with `id="misc"` in `build.xml`) | 94 classes, 690 tests, 0 failures. `StaticChoiceJUTest`, `SignatureJUTest`, `RunTimeAloneJUTest` and `ComponentStoreJUTest` are among them. `StaticChoiceJUTest` ran once more on the one library, green |
| every expected failure of `one_library_tests/` and of `compiler_tests/`, each with its compile half | 36 and 667 tests, all still fail as they say. Those that pass since the branch are promoted |
| the nearest tests, on the one library and on the prelude | 259 and 110 tests, all pass |
| every other test of the two folders that holds a changed construct | 430 and 213 on the one library, 581 and 647 on the prelude, all pass |
| the interpreter's programs on the compiled path that hold one, by the gate's tool (`suite-compiled/run.sh`) | 450 programs, all pass by their own verdict |
| eight of the new programs on one thread | `PairAtAnyTwoParameters`, `GenericInstanceBounds`, `GenericInstanceUnfixed`, `ArrowDomainAboveCompiled`, `OneLibraryVarargsOneArgument`, `…PairChoice`, `…NoOrder`, `OneLibraryRunCovariantAppend`: PASS |

**The search** for the gated programs that hold a changed construct: a name declared twice; a varargs, `bool` or operator parameter; a `where` clause; a comprehension. Read from the text by a script, and for `compiler_tests/` and `one_library_tests/` also by what each test's compile writes. Each test found there ran on the final code, and so did the 450 programs of `tests/` that the gate's list runs on the compiled path and that the script found. `not-run.txt` lists the 257 that it did not find and that no run on the branch covered: 53 of `compiler_tests/`, 65 of `one_library_tests/` and 139 of `tests/`. The gate runs them.

## The interpreter on the same programs

Walk ran every new or changed test program, 68 on `102a79894f` and the 11 that came or changed after it on `7859bf8b46`. Of the 68, 35 run as they should, but for `BoolExtendsTwice`, which has to be refused and which only a check of types refuses. `XXXFunctionalMethodTypeConditionCompiled` fails on both paths, and the other 32 are these. The compiled answer is the specification's in each, where it does not stop (R-559, R-446):

| test | walk | row |
|---|---|---|
| `GenericInstanceUnfixed`, `GenericInstanceReturnOnly` | takes the type of the values | R-509 |
| `StaticArgsWrittenFunctionalMethodCompiled`, `StaticArgsWrittenImported`, `XXXFunctionalMethodStaticArgsWalk` | 'plain =/= generic' | R-1290 |
| `OprParamTwoObjectsOneInstance`, `OprParamThroughSubtrait` | fails | R-1519 |
| `FunctionalMethodMeetsNarrowerResult`, `FunctionalMethodChainMeetsAtInstance` | refused at load | R-1811 |
| `OprArmDispatch` | fails | R-1367 |
| `SizeNotGivenCompiled` | 'undefined variable [n]' | R-446 |
| `WhereVariableDispatchCompiled` | 'Missing type n' | R-868 |
| `BoolConditionDispatchCompiled` | 'off =/= any; NOT' | R-1538 |
| `ConditionInDispatchImported`, `MethodConditionInDispatch` | 'shape =/= any' | R-1821's cause, on walk |
| `SizeConditionDispatchCompiled` | stops at the written `wr[\3\]` | R-1588 |
| `WhereBoundMethodOverloadCompiled` | 'A =/= B' | R-1313 |
| `OverrideByOneGenericParameterCompiled` | 'T =/= two; a generic method of two parameters' | R-1291 |
| `OneLibraryVarargsGenericOverloaded` | refused at load | R-1228 |
| `InheritedGenericTwoStaticParameters`, `OverridePlainByGenericCompiled`, `OperatorParameterMethods` | refused at load, 'at least one pair of parameters must have excluding types' | R-1289 |
| `OperatorParameterMethodRedeclared` | 'Failed to find any matching overload' | R-1519 |
| `OneLibraryVarargsMethodBesideGeneric` | 'generic =/= varargs 1; a number' | R-1505 |
| `OneLibraryVarargsBelowInheritedPair` | refused at load for its functional method; without that and the generic methods it passes | draft row |
| `CrossComponentDispatchGenericCover` | 'generic =/= tuple' | draft row |
| `OneLibraryCrossComponentVarargsReach` | 'generic varargs 2 =/= two ZZ32' | draft row |
| `ArrowDomainAboveCompiled` | 'any =/= twice; two functions on Box[\Circle\]' | draft row |
| `OneLibraryVarargsTakesWhole` | refused at load for its generic functions; without these `numbers(w)` stops, 'Unification error' | R-1228; R-1723 |
| `VarFieldAssignedSubtypeRun` | an assignment of `()` to a field changes nothing | R-1704 |
| `XXXIntersectionInstanceInDispatch` | 'any =/= both', an expected failure on both paths | R-591 |
| `BoolInstancesExcludeCompiled` | refused at load | draft row |

Of the 11, `GenericMethodAnyInNestedType` runs as it should. The others:

| test | walk | row |
|---|---|---|
| `OneLibraryVarargsTakesTuple`, `…NoOrder`, `…PairChoice`, `…BetweenImported` | 'Failed to find any matching overload' where a varargs declaration takes the values as one tuple alone | R-1723 |
| `OneLibraryVarargsBelowOwnAny` | 'U =/= Any, ZZ32, ZZ32... 1' | R-1505 |
| `OneLibraryVarargsVoid` | refused at load, 'at least one pair of parameters must have excluding types' | R-1289 |
| `OneLibraryVarargsOperatorMethod` | an operator between three operands does not find its varargs declaration | R-29 |
| `OneLibraryVarargsMethodsMeetAtPair` | refused at load, though a third declaration takes what the two have in common | R-1780 |
| `XXXOneLibraryVarargsTupleElementRules`, `XXXOneLibraryVarargsOneTupleRules` | refused at load as they should be, the first by a Java exception, 'Index 2 out of bounds for length 1'. By themselves three of its sets load and run: walk's check does not read a varargs declaration as one tuple | R-1503; R-1723 |

## What is open

### A size that nothing gives (R-446)

Item 35 of the review queue holds it: refuse the call at compile time, or a run-time error of Fortress. This branch does not settle it. The run stops with a message:

```
A call runs ev (SizeNotGivenCompiled, 7:1-30), and neither its arguments nor its type give the static argument n
```

**One kind of program that ran before, and ran right, dies now.** `programs/SizeNotGivenUnread.fss`: `ee[\nat n\](x: ZZ32): ZZ32 = 1` beside `ee(x: Any): ZZ32 = 2`, called with 5 held as `Any`. Its body never reads `n`. It printed 1 on the base, and does so under walk. So do a dotted method, a functional method, and a function with an operator parameter. I found no library component and no gated program that has it.

### The declaration that the static call chose (R-538)

It still runs at the instance that the checker inferred, `wrapAny(3)` at `ZZ32`. The same passage gives it its bound. This is an open defect and no decision. It is not built here.

### Two bounds without a least one (R-559)

`both[\T extends {A, B}\](x: T, y: T)` beside `both(x: Any, y: Any)`, at two objects that are both an `A` and a `B` and have no other type in common: the generic declaration applies, at the intersection, and the run stops, 'Unable to read serialized data for Intersection'. **Before, it printed the answer of the less specific declaration,** and walk does so still (R-591). So this is a second kind of program that ran and dies now, but its answer was wrong. R-559 is the repair, and it is no small one.

Two functions alone can place such bounds too, `on[\T extends Shape\](f: T -> ZZ32, g: T -> ZZ32)` at one on `Round` and one on `Red`. There the declaration is passed over, quietly, as on the base and under walk: the run does not know whether the two types exclude each other (`reader/RdArrowsAbove.fss`, a draft row).

### A function at an arrow type of two values (R-851's rest)

`pair[\T\](f: (T, T) -> ZZ32)` beside `pair(f: Any)`, at a function on `Any`, runs the second, quietly; walk runs the first. `Arm` could choose the first. But then the value dies at the cast, since no arrow class holds a function of one parameter as one of two (R-1708). So the two belong together: `XXXArrowOverAnyAtPairInDispatchCompiled`. A size in such a type, `sized[\nat n\](f: Sized[\n\] -> ZZ32)` at a function on `Any`, is passed over as well. There nothing gives `n`, which is item 35's question again.

### What goes with a later step

`probe/together-2` has steps for the landing, and the branch stands without the fourth of them, **the static choice.** At a call the checker chooses a varargs declaration at its expansion to the call's number of values alone. Its expansion to one parameter, all the values as one tuple, needs `DeclarationChoice` and `STypesUtil.asOneArgument`, the code for the chosen way in `CodeGen`, and the cast at a tuple type in the class loader (R-1827). Without these:

- a call whose values only that expansion takes is refused, R-1723's case, as on the base: `f("a", "b")` for `f(x: Any, ys: ZZ32...)`, and `t.m(("1", "2"))` for a method `m(ps: (Any, Any)...)`. Nothing runs wrong;
- a declaration whose own two ways have no order is accepted, and takes the values one by one;
- R-1510, R-1581 and R-1048's pairs stay, and R-1331's second half.

Of the 20 rows that end here, none waits for a later step. R-1308 is closed for every way in which a declaration takes its values: an imported declaration that only the one tuple reaches is found too (`OneLibraryVarargsBetweenImported`).

**Already here of that step:** the dispatch's part of `093f4a2720`, and the overloading rules at one tuple, `db31aa5669`, `8493097898`, `26b3192a7e`, `d8745c59a7`, with their tests, cut to the calls that this checker takes; of its readers' commits `9525c11ad9`, `519add2fe2`, `e957f7f3fb`, `f1cc3f3859`, `11f6f529ea`, `9b317e9715`, `6d930ebed0`, `d67ae4d536`, `93cc09a6fc`. The table in `together-2`'s `REPORT.md` says under which commit each stands.

**Where a merge with `probe/together-2` is not easy:** `OverloadingChecker` and `STypesUtil`. There the signatures are `Declared` and the replacements are in `Members`, here they are the arrows of the team's checker and `providedAndOverridden`. The rules are the same and the text is not, so the text there stands. In `OverloadSet`, `loadDescriptor` of `fb11173340` is not needed there, and its text stands too. Of `OneLibraryVarargsTakesTuple.fss` the file there is the longer one and stands. All else merges by itself, by `git merge-tree`.

`1044e0082d` changes `OverloadSet.ArmCalls`: `arm(…)` has one more argument, `ways`, and an arm is put into the list by `add(arms, …)`. An edit of `probe/together-2` in these lines will conflict.

### What the overloading check still lets through

`p[\T\](x: Object, y: T, z: T)` beside `p(a: Any, b: String, c: ZZ32)`: both take `("s", "t", 3)`, the first at `T = Any`, and neither is more specific (`programs/TypeParameterAtTwoPlaces.fss`). The checker takes the two for excluding each other, since `String` and `ZZ32` do (`OverloadingOracle.excludes`). It did so before the probe. But with three values held at `Any` the base ran a declaration of one `Any`, since it reached no other number of parameters, and this branch runs the second of the two, without a word. Walk refuses the set at load. I have not looked for the cause within that test. It is a test that the whole overloading check rests on, and its repair needs a comparison over both libraries. A draft row.

### Rows that stay, whose code this branch edits

- **R-1389's second half:** two generic methods of a trait that differ only in the trait's own parameter, 'ClassFormatError: Duplicate field name' (`XXXGenericMethodAtTraitParameter`). The name of a finder holds every static parameter at its bound (`FnNameInfo.normalizedSchema`). A repair renames the finders of all generic traits across both libraries, so it is a rung of its own. For functional methods the compiler stops before that, in `CodeGen.overloadedValue` (`programs/FunctionalGenericAlike.fss`). I had a repair of that and took it back: behind it stands the duplicate field, so no test can see it.
- **R-1212 for methods:** two generic methods of one trait with one parameter name and other bounds, 'ZipException: duplicate entry' (`reader/RdMethodsOneParameterName.fss`), as before. By reading: their templates have the name of a finder, and each type that inherits them finds them by it. So it belongs to the same rung as R-1389's second half.
- **R-1420, R-1574:** an overloaded name that no arrow type receives, above. **R-339:** a name writes `☃` for no parameter and for `()` alike.
- **R-307's other half,** the inference of a `bool` static argument at a call, is the checker's.
- **The positional rule** (P-45, F-75) could be narrowed to declarations that a call with written static arguments can reach. Item 60 of the review queue has that question. New for it: the dispatcher's own need of the rule is gone.

### Smaller things

- **Three deaths that `d1bbbfa4ca` has too,** each loud, where the static call names a generic declaration whose one parameter takes the two values as a tuple. An inherited generic method beside an own varargs one dies with a `ClassCastException` (`programs/InheritedGenericAtTwoTypeVariables.fss`). For an imported generic function beside an own one of two parameters the compile stops, 'Can't find the declarations of the overloaded name at its type' (`programs/ImportedGenericAtTwoValues.fss`); beside an own varargs one the base compiled that, and ran the generic one where the own one is more specific. Both programs run right on `probe/together-2`, so I left them to it, and their draft rows are for the time until then. The third dies there too: an inherited generic method beside an own generic varargs one, at a pair. It belongs to the draft row `Go` of that branch's reader.

- **Two imported generic declarations whose templates share one name** take the plain dispatch where a call writes its static arguments. An element read `a[\T\][i]` carries no mark for them either.
- **An unread condition** refuses its declaration among others of its name: 'Can't compile a declaration with this where clause among others of its name yet.' No declaration of the libraries and no gated program that runs has one. `where { b = c }` between two `bool` parameters is one (`programs/BoolsEqual.fss`).
- **`CVSingleton(a: Any)`** makes a `Singleton[\Any\]` compiled, whatever its value, by the rule above. So a `CVReduction[\ZZ32\]` over such pieces would stop with a `CastError`. This I read. Its one user runs under walk alone.
- **Kept though nothing calls it:** `OverloadingOracle.getNoSelfDomainType`, the team's, uncalled before too. Its idea lives in `Signature.domainWithoutSelf`.
