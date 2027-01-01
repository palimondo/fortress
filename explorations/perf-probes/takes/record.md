<!-- What the record takes over from the probe takes, 31 December 2026: the rows that end with their tests, the rows that change, drafts of new rows without numbers, the facts and the sentences of the skills whose text changes, and the team's pieces that go, with where their ideas live on (P-210). REPORT.md beside it says what the branch brings and what is open. -->

# What a declaration takes: what the record takes over

`Signature` is `ProjectFortress/src/com/sun/fortress/scala_src/overloading/Signature.scala`. A test without a folder is in `ProjectFortress/compiler_tests/`. "Before" is `d1bbbfa4ca`. A row ends with the rung that its table names, so a rung that lands alone takes its own table.

## Rows that end

### With the second rung, the number of values

| row | what holds now | test |
|---|---|---|
| R-691 | A call with more or fewer arguments than a generic declaration takes is refused. | `XXXGenericCallArgumentCountRefused` |
| R-805 | A tuple expression goes to one parameter as one value, held against that parameter's own type. | `tests/SeveralArgumentsOneParameter` |
| R-1315 | As R-805, held against a type parameter's bound. | `one_library_tests/XXXGenericBoundObjectTupleCompiled`, was the same without `XXX` |
| R-1553 | Two dotted methods are ordered as the call meets them, a varargs one at its expansion, the receiver first. | `tests/DottedVarargsMethodDispatch` |
| R-1776 | An abstract functional method is held against the bodies that take as many values, `self` left aside. Two bodies that cover its parameter's type through a `comprises` clause define it together. | `XXXAbstractFunctionalTwoByPair`, `AbstractMethodCoveredPairs` |

### With the commits for the dotted varargs method

| row | what holds now | test |
|---|---|---|
| R-1764 | A generic method, dotted or functional, takes its varargs parameter as the array that the call makes, wherever `self` stands. | `one_library_tests/OneLibraryVarargsGenericMethod`, was `XXX…` |

### With the fourth rung, the variables of a `where` clause

| row | what holds now | test |
|---|---|---|
| R-867 | The variables are static parameters of the compiled declaration too, after its own, and the overloading rules read them so. | `one_library_tests/WhereVariableCallCompiled`, was `XXX…` in `compiler_tests/`; `XXXWhereVariableWrittenRefused`; `XXXWhereVariableOverloadRules`, `WhereVariableOverloads` |

### With the third rung, the condition

| row | what holds now | test |
|---|---|---|
| R-1752 | A coercion converts only where the trait constraints of its `where` clause hold, those on its type's static parameters too. | `CoercionWhereBoundCondition`, was `XXX…`; `XXXCoercionWhereConditionRefused` |
| R-1753 | A coercion's `where` variables are inferred and handed over at run time. | `CoercionWhereVariableCondition`, was `XXX…` |
| R-1756 | A function's or method's `where` variable that a parameter type names is inferred, with or without a trait constraint. | `one_library_tests/WhereVariableInParameterType`, was `XXX…` in `compiler_tests/` |
| R-1755 | A size that only a parameter's bound names is found through the type that an argument gives the parameter. | `SizeFixedThroughBound`, was `XXX…`; `XXXSizeUnmetThroughBound` |
| R-1732 | The export check compares the type alias in an abstract method's `where` clause. | `XXXExportMethodWhereClause` |
| R-831 | A trait whose `comprises` clause names a `where` variable can declare a coercion, on both paths. | `tests/CoercionToOpenTypeTrait` |
| R-1370 | A call of a generic function whose static argument is an opened size can be an operand or an argument. A call of an operator or a dotted method at such a size cannot yet: the third draft below. | `one_library_tests/OneLibraryOpenedSizeAsOperand`, was `XXX…` |
| R-1825 | `members` ends it. The two commits are theirs (`5e9fe1925a`, `c9aba6ece8`; here `cd12507666`, `f48239fa72`), so whoever lands second leaves them out. | `ConditionBetweenOneArgument`, was `XXX…` |
| R-1634 | A reference that writes the static arguments of a functional method's own takes those of its type from the arrow type that receives it, and the `where` clause is asked there. | `FunctionalMethodAsValueWrittenCompiled`, new; `XXXFunctionalMethodAsValueWrittenRefused`, `XXXFunctionalMethodAsValueInScope` |
| R-513 | Under walk, a coercion with static parameters of its own converts: to a generic type at the target's static arguments, and to a type without any. | `tests/CoercionOwnStaticRungK`, was `XXX…` |

### With the last piece, the Return Type Rule at a tuple instance

| row | what holds now | test |
|---|---|---|
| R-1544 | A dotted method `m[\U\](x: U): U` beside one with another number of parameters is read at that one's parameters as one tuple by the Return Type Rule too, on both paths. | `tests/ReturnRuleDottedTupleInstanceRefused`, `XXXOverloadDottedReturnTupleInstance`; what stays valid: `tests/ReturnRuleDottedTupleInstance`, `tests/ReturnRuleDottedWhereBound` |

The row's end costs one valid pair, which has a draft below (`XXXDottedReturnsItsOwnTuple`). And on one kind of pair the paths differ now, `m[\U\](x: U): Bx[\U\]` beside `m[\A, B\](a: A, b: B): Bx[\(A, B)\]`: the checker refuses it, rightly, and walk runs it (R-1515, below).

## Rows that change

- **R-1048 stays open** until the last commit on `probe/together-2`. The checker could accept its pairs since the second rung. But the compiled dispatch runs the wrong body for a call of `twice` within a generic function, or at `Any`, without an error (R-1310), and `ident` at `(Any, Any)` dies (R-1827). So the checker refuses them as before, and two expected failures join the row's: `XXXGenericBesideTwoObjectsWithin` and `XXXGenericBesidePairAtWiderPair`. Walk runs all three. A dotted pair of other numbers of parameters, which nothing compared before, is read right: `pair[\U\](x: U): U` beside `pair(a: Circle, b: Circle): (Circle, Circle)` stays accepted (`tests/ReturnRuleDottedTupleInstance`).
- **R-1515** gains: walk loads two such generic dotted methods too (`explorations/perf-probes/takes/programs/reader/Rq03.fss`), which the checker refuses since R-1544's commit.
- **R-1331.** Its first half ends with the second rung: a list display of one value of a type parameter's type (`tests/InferVarargs`). Its second stays: `{ k |-> v }`, one pair at `xs: (Key, Val)...`, waits for the last commit on `probe/together-2`.
- **R-1724.** The checker's half ends with the second rung: an inherited varargs method is not replaced by an own method of one parameter (`tests/LoneAnyBesideVarargsOwnMeetRefused`). The code generator's half stays.
- **R-1510, R-1581.** They stay for the last commit on `probe/together-2`: the code generator does not call a function's expansion beside another declaration yet (R-1507). R-1510's sentence "Walk chooses the same, R-1509" is out of date: walk runs the varargs body, since `f(1, 2)` reaches a varargs expansion by its numerals (F-564, `tests/NumeralReachesVarargsWalk`).
- **R-1723.** The checker's half waits for the same commit. A smaller program for walk's half, of the same rule: `cnt(p)` for `cnt(xs: (ZZ32, ZZ32)...)` and a pair `p` stops, "Closure/Constructor for init param 2 (v:(ZZ32,ZZ32)) got arg 1", where the expansion to one argument takes the pair.
- **R-1716** goes with R-773. With way (d) there, and with (a) too, its program is rightly refused, and the coercion states the condition in a `where` clause of its own, which works on both paths since the third rung: `explorations/perf-probes/takes/programs/CoercionStatesCondition.fss` runs, and `CoercionStatesConditionRefused.fss` is refused.
- **R-1852** stays. The variable of the listed type stands unopened in the type of `self`, and R-1851 dies at run time at the same place. So the checker must not accept it before the code generator can.
- **R-1096** no longer holds, already on `d1bbbfa4ca`: `CheckStages` with `Library/Format.fss Library/Generator2.fss Library/PureList.fss` shows no crash in any stage. The three components have other errors, 14, 38 and 65 in the type check, 13 and 24 in the overloading stage of the first and the last. No test holds it.
- **R-868, R-1220** also hold walk's half of R-867, R-1753, R-1755 and R-1756: walk stops at each of their tests, 'Missing type n'.
- **R-805**: "No gated test can hold it" was wrong. A program of `tests/` is compiled against the one library in step 7 of the gate, and that library has `Index`.

## New rows, drafts

- on both paths a size variable of a `where` clause cannot be used in the body, as a value or as a written static argument, as a size parameter can: `size[\U\](u: U): ZZ32 where [\nat n\]{U extends {X[\n\]}} = n` is refused, 'Variable n is not defined.' | implementation gap (checker) | `basic/trait-parameters.tex`, "Where Clauses" | `explorations/perf-probes/takes/programs/WhereSizeAsValue.fss`; as a static argument, `programs/reader/RwT3.fss` | siblings: R-1238, R-868. The name binding that both paths run refuses it. A function `sizeOfX[\nat k\](x: X[\k\]): ZZ32 = k`, called with a value of the type, gives the size.
- compiled, a dotted method that only its `where` clause bounds is passed over where the call chooses by the run-time type: `p[\U\](u: U, k: Any) where { U extends X }` beside `p(u: Any, k: Any)`, called with an `X` held as an `Any`, runs the second. A function of that form runs the first, and walk runs the first for both | implementation gap (codegen) | `basic/trait-parameters.tex`, "Where Clauses" | `explorations/perf-probes/takes/programs/WhereDottedRunTime.fss` | siblings: R-1389, R-1814.
- compiled, a call of a dotted method, an operator or a varargs declaration at an opened size dies where its value is bound to a variable: `k = B.m(1, reflect(n))` for `m[\nat k\](x: ZZ32, v: N[\k\]): ZZ32`, 'NumberFormatException: For input string: "n#1"'. As an operand the checker refuses it | implementation gap (codegen) | `basic/trait-parameters.tex`, "Nat and Int Parameters" | `explorations/perf-probes/takes/programs/OpenedSizeDotted.fss` | siblings: R-1370, R-1369, R-1689. `CodeGen.openedSizeCall` calls a function at such a size, by its reference, and nothing else.
- compiled, a dotted method of one parameter of a type parameter's type beside one that takes a pair of objects dies as its class loads, `VerifyError`: `name[\T\](x: T)` beside `name(x: (Circle, Circle))` | implementation gap (codegen) | `basic/overloading.tex`, "Applicability to Dotted Method Calls" | `ProjectFortress/compiler_tests/XXXGenericDottedBesidePairCompiled.test` | siblings: R-1505. Beside one with two parameters it runs.
- the checker reports a call that writes fewer static arguments than the declaration has at the wrong place and in the wrong words, 'U is not in the kind env' | implementation gap (checker) | `basic/expressions/function-calls.tex`, "Function Calls" | `explorations/perf-probes/takes/programs/FewerWritten.fss` | siblings: R-1346. Walk names both lists.
- under walk, the call of an inherited generic dotted method stops where a numeral and an argument that is none stand at parameters of a type parameter's type: `K.m(n, 4)` for `m[\A\](a: A, b: A)` of a trait, 'bug! This should have been an environment with a Top Level'. How many static parameters the method has does not matter: with two strings at `m[\A, B\](a: A, b: B)` it runs, and so does the object's own method | implementation gap (walk) | `basic/traits.tex`, "Method Declarations" | `explorations/perf-probes/takes/programs/reader/Rw9.fss`; two static parameters, `programs/WalkInheritedTwoParams.fss` | siblings: R-1271.
- on both paths a function `f[\U\](x: U): U` beside `f(xs: ZZ32...): ZZ32` loads, though the varargs one at two arguments is the more specific at `U = (ZZ32, ZZ32)` and does not return the pair. Compiled, `f(n, n)` then runs the varargs one, and under walk the generic one (R-1505). Walk loads two such dotted methods too, which the checker refuses | implementation gap (checker) | `advanced/overloading.tex`, "Declarations with Static Parameters" | `explorations/perf-probes/takes/programs/ReturnRuleFunctionVarargs.fss` | siblings: R-1544, R-1505. Walk's check across lengths, `OverloadedFunction.refuseExpansionsAcrossLengths`, reads no generic declaration.
- the checker refuses `r[\U\](x: U): U` beside `r[\A extends Object, B extends Object\](a: A, b: B): (A, B)`, a valid pair: for arguments of the types `X` and `Y` the second returns `(X, Y)`, which is below every `U` that holds the two. Two functions it refused before, two dotted methods since R-1544's commit. Walk runs both | implementation gap (checker) | `advanced/overloading.tex`, "Declarations with Static Parameters" | `ProjectFortress/compiler_tests/XXXDottedReturnsItsOwnTuple.test` | siblings: R-1544, R-1310. To be ended by the last commit on `probe/together-2`.

From the reader (`READER.md`). Each shows on `d1bbbfa4ca` too. The programs are in `explorations/perf-probes/takes/programs/reader/`:

- the checker stops with a bug at a generic functional method where its owner and the owner of the method that it overrides have other numbers of static parameters: `object Keeper[\E\]() extends Taker` with `h[\U\](self, x: ZZ32)`, 'bug! Number of args does not equal number of parameters in StaticTypeReplacer'. With as many in another order it refuses a valid pair, 'should correspond position by position'. Walk runs each | implementation gap (checker) | `basic/overloading.tex`, "Applicability to Named Functional Calls" | `RdBugF.fss`, `RdBugH.fss`; the order, `RdBugG.fss` | siblings: none found. `OverloadingOracle.satisfiesPositionalRule` pairs the owners' static parameters by position. It has to read the trait's at the object's `extends` clause. By reading, the mark that tells them from the method's own is lost in `SNodeUtil.alphaRenameTypeSchema`.
- under walk, `f[\T\](self, x: T)` beside `f[\A, B\](self, p: (A, B))`, called with a pair, is refused as an 'Ambiguous coercion'. As two functions they run, and compiled both run | implementation gap (walk) | `basic/overloading.tex`, "Overloading Resolution" | `RdWalkB.fss` | siblings: R-1505.
- compiled, an object's own `z(self, xs: ZZ32...)` beside an inherited `z(self)`: the call `z(O)` runs the inherited one, though the own one takes no further value too, and its `self` is narrower. Walk refuses the object. Beside two inherited ones of `z(self)`, it also hides that these are ambiguous | implementation gap (checker) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | `RdHide.fss`, `RdHideM.fss` | siblings: R-1724.
- the checker accepts a function expression without parameter types as the second of two values at one parameter, and refuses it as the first: `one(fn (y) => y, 3)` for `one[\T\](x: T)`. Walk runs it | implementation gap (checker) | `basic/expressions/function.tex` | `RdDropFnFirst.fss` | siblings: R-805.
- compiled, an override with another number of static parameters of its own dies at the call through the trait, 'NoClassDefFoundError … wrong name': `override f[\U extends Object\](u: U)` over `f[\nat n, U extends X[\n\]\](u: U)`. Over a method with a `where` variable it is the same. Walk refuses the first at load | implementation gap (codegen) | `basic/traits.tex`, "Method Declarations" | `Ro3.fss`; the `where` variable, `Ro4.fss` | siblings: R-1230, R-867.
- the paths differ on `override h[\U extends Object\](u: U)` over `h[\U\](u: U) where { U extends Pl }`: compiled, a call through the trait runs the override, and walk runs the overridden one. Which one is right is not settled | question | `basic/traits.tex`, "Method Declarations" | `Ro2.fss` | siblings: R-1271.

## Facts whose text changes

- **F-75, F-174:** nothing yet. What they say on R-1048 stays true until the last commit on `probe/together-2`.
- **F-73:** its sentence on `zipWithDomain` stays true. New after it: "It asks `Signature.readings`, which says whether the declaration takes so many at all."
- **F-250:** the constraint is a bound in one place, `Signature`, which the arrow, the overloading check, the abstract-method check and a coercion's arrow read. That the overloading rules read the variables too is `0f9d51bbc0`. New: a coercion converts only where the constraints of its `where` clause hold (`CoercionOracle.whereHolds`).
- **F-256:** "If a function's or method's `where` clause has a trait constraint, the clause's `nat` and `int` variables become static parameters of its arrow" gains "or if the type of a parameter names one of them", and the sentence after it, on R-1756, goes. New: a call that writes static arguments writes none for these variables. The checker finds them in the bounds that the written ones have to meet, or in the arguments, and refuses a call where neither fixes them, "Could not infer static argument nat m without context".
- **F-277:** for `exclusionArrows` read `Declared.forExclusion`, the arrow with the self type in it beside the plain one.
- **F-612:** the limit R-1732 goes. An alias counts in an abstract method's clause too. For a function or a concrete method it does not, since only the parameter types have to agree, and there the alias is expanded.
- **F-390, F-636, F-669:** the sentence on R-1764 goes from each.
- **F-278:** "The compiled checker refuses a tuple expression at a function over `Index` (R-805, a gap of the checker)" goes.
- **F-181:** "A function's or method's own clause that introduces a `where`-clause variable compiles, and the compiled call dies (R-867)" becomes "…compiles, and the variable is a static parameter of the compiled declaration". Of its tests, `XXXWhereVariableCallCompiled` with `WhereVariableCallCompiledLink` is `one_library_tests/WhereVariableCallCompiled`.
- **F-547:** of its limits, "a coercion's own `where` clause binds no variable and its trait constraints are not read (R-1752, R-1753)" goes. So does "a written reference to a functional method of a generic trait is refused as a value (R-1634)".
- **F-62:** "before that, the front end refuses such a clause on a trait that declares a coercion (R-831)" goes. The fact's words on the probe's fix past that refusal, in `CoercionLifter`, go too: the third rung repairs it.
- **F-270, F-456:** "the checker refuses such a call as a juxtaposition operand (R-1370)" goes from each. In F-456 the limits gain: a dotted method, an operator or a varargs declaration at an opened size dies, or is refused as an operand (the draft above).
- **F-128:** the exception "a coercion with its own static parameter, unless it is a numeral coercion (R-513)" goes.
- **F-483:** for `withDeclaredReceiver` read `Declared.returned`, the arrow with the declaring type as receiver. From the last piece on, the Return Type Rule reads the pair as it is grouped, beside a type parameter's type as beside `Any`. So "Beside a type parameter's type the rule reads the pair as written …" up to "(R-1544)" goes, and `tests/ReturnRuleDottedTupleInstanceRefused` joins the tests.
- **F-435:** from the last piece on, walk's `methodPairValid` reads a generic method of one parameter of its own type parameter's type beside a method of another number of parameters, at that one's parameters as one tuple (`atOneTuple`), by the Return Type Rule. A bound that keeps the tuple out counts at the parameter and in the method's `where` clause (`withinWhere`, `f606e50239`).
- **F-572:** for `readAt`, `varargsArity` and `expandedAt` read `Declared.at` and `Signature.readings`.
- **F-586:** `CoercionOracle.whereHolds` reads the whole condition of the coercion, trait constraints beside comparisons of sizes.
- **F-615:** `TypeAliasExpander.headerWhereClause` is gone: every `where` clause keeps its aliases, expanded, for the export check. Walk and the checker read none of them.
- **New:** "**One place says what a declaration takes: `Signature`.** It holds a declaration's static parameters with all their bounds, its parameters with `self` in its place, the condition of its `where` clause and its result type, and answers which type its domain is, how it takes n values (`readings`), and both at static arguments (`at`). Java reads it too. A later worker would get wrong: to count a declaration's parameters. A lone parameter takes a tuple, a varargs declaration each number of values, and a dotted method one tuple. The order of two declarations stays with `OverloadingOracle`. Test: `SignatureJUTest`. Detail: `perf-probes/takes/DESIGN.md`, `REPORT.md`."
- **New:** "**A `where` clause's variable is a static parameter of the compiled declaration.** `WhereVariables` puts the variables after the declaration's own static parameters, in the component and the apis, once the checker is done. In a dispatch method they come after the parameters whose bounds name them (`OverloadSet.inferenceOrder`)."

## Sentences of the skills that change

- `references/compiler.md`, "**`where` clauses.**" (the line that names R-867): its last two sentences go, from "A call of a function or method whose own clause introduces" on. In their place: "A variable that such a clause introduces is a static parameter of the compiled declaration."
- `references/compiler.md`, "The checker's gaps":
  - "The Return Type Rule at a tuple of objects": the point stays until the last commit on `probe/together-2` (R-1048).
  - in the point on a `where` clause's constraint: "Without such a constraint, the checker refuses each call …" becomes "So they are where the type of a parameter names one."; and in the list above it, after "of a method, at a dotted call": "of a coercion: it converts only where the constraint holds".
- `references/interpreter.md`, "Varargs", its point on an object's `m(x: Any)`: nothing. In "What walk checks", from the last piece on: "A generic dotted method `m[\U\](x: U): U` beside one with another number of parameters is refused where the other does not return what `m` returns at the tuple of its parameters. With the bound `Object`, written at `U` or in the `where` clause, it is accepted, since no tuple is an `Object`."
- `references/sources.md`: the lines that give the sources of these (`:730`, `:1032`, `:1132`, `:1149`, `:1528`, `:1540`, `:2659`, `:2698`, `:2712` name R-867, R-1048, R-1756 or `boundedStaticParameters`; those of R-1048 alone stay).
- `explorations/coordinator/PLAN.md`: the two entries that name R-1544 with R-1048, and R-1752, R-1753, R-1755 and R-1756.

## The team's pieces that go, and where their ideas live on (P-210)

Checked against the team's last commit, `a874948ac`.

| piece | its idea | where it lives on |
|---|---|---|
| `OverloadingChecker.paramsToType` (2) | a parameter list as one type, `self` in its place | `Signature.domain` |
| their triple `(ArrowType, Option[Int], Option[JavaFunctional])` in `OverloadingChecker` | a declaration's arrow with the place of `self` | `Declared` in the same file, over `Signature` |
| `STypesUtil.zipWithDomain` over iterators, and the body of the one over lists | which type each argument is held against, a lone parameter taking them all, a varargs type repeated | `Signature.readings`; the one over lists stays, for its callers |
| the body of `STypesUtil.makeArgumentType` | a list of parameters as a tuple type | `Signature.domainOf`; the name stays, for its callers |

The other pieces that go are the revival's: `varargsArity`, `readAt`, `expandedAt`, `arityOf`, `withDeclaredReceiver`, `selfTyped`, `declaredReceiverArrow`, `toMethodArrowsWithReceivers`, `forExclusion` (all `OverloadingChecker`), `conditionsOf` (`STypesUtil`), `headerWhereClause` (`TypeAliasExpander`).
