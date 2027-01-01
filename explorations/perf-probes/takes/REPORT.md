<!-- Report of the probe takes, 31 December 2026: what the branch brings, how a rung takes it, how each test fails before it, what was run and compared, what the last commit on probe/together-2 holds, and what is open. Beside it: DESIGN.md, the design; READER.md, the account of a reader who did not build it, whose repairs are merged in; rows.md, the 32 rows as measured before; record.md, what the record takes over; programs/, the small programs. trial.patch is the design's trial, and the code replaces it. By an Opus worker. -->

# What a declaration takes

The branch is `probe/takes`, from `d1bbbfa4ca`. A reader who did not build it attacked every piece, and mended four things: `READER.md`. Those repairs are in, by the merge `c5c0dd07f4`, and this report names them where they belong.

## What the branch brings

**The compiled checker has one place that says what a declaration takes:** how many values, of which types, for which static arguments, under which condition, and what it returns. It is `Signature` (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/Signature.scala`), an immutable value made from a declaration of the index, or from the arrow that a call holds of it. `readings(n)` says how it takes n values, `at(static arguments)` gives the same at an instance. Java reads it too, and `SignatureJUTest` holds its answers.

| who | what it asks |
|---|---|
| a call of a function or a method (`impls/Functionals`), with and without coercion | `readings` |
| the choice among its candidates (`DeclarationChoice`) | `readings` at the call's number of values |
| the overloading rules (`OverloadingChecker`, `OverloadingOracle`) | `domain`, `readings`, the domain with `self` at the trait's own type, the bounds |
| what an object leaves undefined, and what a type inherits (`AbstractMethodChecker`, `STypesUtil.providedAndOverridden`) | `apart`, the domain beside `self`, or with `self` at one type for all |
| whether a coercion applies (`CoercionOracle`) | the condition |
| every arrow (`STypesUtil.makeArrowFromFunctional`) | the domain, the static parameters with their bounds, the condition |
| the static parameters that a `where` clause gives a compiled declaration (`WhereVariables`, Java) | `variablesAtCall` |

A keyword parameter has its slot, `keywords`, as `Types.extractKeywords` of the team gives it, and nothing fills it (P-198).

**17 rows end**, R-1825 with `members`' commits among them, and the first halves of R-1331 and R-1724 (`record.md`, with their tests). R-1048 does not end on this branch: see "R-1048 waits", below.

**These places still count or compare by themselves:**

- `checkCoercionTuple` holds a tuple type against a tuple type, element by element. That is a relation of two types and no question about a declaration.
- `TypeAnalyzer.pSub` on tuples: the same, subtyping.
- `enoughElementsForType` binds the names of a pattern to a value. No declaration is in it, and what a union of pairs binds is R-1713's, which is contested.
- `mayRun` and `tieType` in `DeclarationChoice` compare the domains of two candidates at every number of values, for a call whose number is not known.
- `STypesUtil.takesAsMany` and `paramsWithoutSelfApart` decide which inherited method a type's own one hides. `members` replaces both, so I left them.
- `OverloadSet`, `ClassPlan` and `evalVarargs` in the code generator. They are `dispatch`'s, which asks `Signature` (its `NEEDS.md`).
- Walk, which has types of its own at run time.

**The checker chooses the reading alone.** On this branch a declaration has at most one reading that is taken at a number of values: the values one by one. The second, all of them as one tuple at a varargs declaration, is in `Signature.readings`, and a call that needs it stays refused until the code generator can be told of it. So no choice is made twice. The last commit, below, brings the second reading together with its place in the tree.

## How a rung takes it

These commits, in this order:

| commit | what |
|---|---|
| `b914c5fbdd`, `c99bc08940` | first rung: the place, and what it replaces. No verdict was meant to change, so there is no test but `SignatureJUTest`, and equal class files are the proof |
| `309488797e`, `15556a66e1` | with the first rung too: a functional method of a generic type as a value. The first rung changed one verdict after all, below |
| `324d32d5b0`, `9d3b9db3bf`, `c923c49223`, `58b87ac592` | R-1764, in the code generator: the tests, the code, and the reader's test and repair for a functional method whose `self` is not first |
| `4036475d43`, `1a31aa36a6`, `163bb929af`, `163cd6891b`, `31eeb13acf`, `296a38b730`, `37d1ebb46c` | second rung, the number of values; the reader's repair of the check of abstract methods; and R-1048's pairs refused again, with the reader's two tests for them |
| `bfae482670`, `1a92433ff5` | with the second rung: an own method of one parameter does not stand for an inherited varargs one. Test, then code |
| `cd12507666`, `f48239fa72` | R-1825, `members`' two commits (`5e9fe1925a`, `c9aba6ece8`). Whoever lands second leaves them out |
| `e2e6902ef8`, `8ff4ca6ef1`, `bf701932ba`, `11950b511c`, `61b8fee5e6`, `0f9d51bbc0` | **one rung:** the fourth, the variables of a `where` clause in compiled code, then the third, the condition, then the reader's repair, by which the overloading rules read those variables |
| `92933c2bc0`, `e2a4589926`, `72b571763f` | with that rung: a functional method is no value where nothing states its `where` clause, whatever the code around calls its static parameter. Tests, then code. Stands on `15556a66e1` of the first rung |
| `5de02ff5d1`, `340a046679`, `410b9d57db`, `ff119b6baf`, `f606e50239` | R-1544, the Return Type Rule at a tuple instance; the reader's repair for walk, where a `where` clause bounds the method; and an expected failure for the one valid pair that the rule costs |

In each pair the tests come alone, then the code with the deletion of what it replaces. A rung needs those above it, with two exceptions: R-1764's needs none of them, and R-1544's needs the first and the second alone. Both I read from the code: I built neither by itself. The fourth stands before the third since the third accepts calls that only the fourth lets run.

**What the first rung lost.** `f: Holder[\Word\] -> String = told`, for a functional method `told(self): String where { T extends Shows }` of `object Holder[\T\]`, compiled on the base, and is refused on this branch, since `b914c5fbdd` as I read it. The base's `makeArrowFromFunctional` made a parameter that a clause bounds anew and forgot that it is the type's (`NF.makeStaticParam`). So the checker took it for the method's own, and found its argument from the arrow type. `Signature` keeps it the type's, and for those the checker did not look there. The reader of `members`' third rung found it. `15556a66e1` looks there for both, so it also ends the base's wider gap: a functional method of a generic type without a clause is refused there as a value, with a bound in the type's header or without, and walk runs it. A size condition is asked at the arguments found. Two tests, `FunctionalMethodAsValueCompiled` and `XXXFunctionalMethodAsValueRefused`. The patch applies to the first rung's own code too, `c99bc08940`; I built it on the whole branch alone. There, at `15556a66e1`: no class file of either library changes against `705681368d`'s, and green are 296 runs of `compiler_tests`, 60 of `one_library_tests` (values, functional methods, `where` clauses, conditions, maps) and the eight unit test classes that read the checker. After that every unit test class ran by itself on `6fd3d8e422`, whose code is the same: 93 classes, 689 tests, green.

**What the second rung broke.** An object's own `m(x: Any)` beside an inherited `m(x: Any, ys: Any...)`. The two have one domain as types, since an `Any` holds every tuple, and `1a31aa36a6` compares by the domain. So the checker took them for the same declaration. It accepted the pair, which the base and walk refuse, and it refused the same with `override`, a valid program that the base's checker accepts, 'does not override any inherited declaration'. The reader of the varargs order found the first half on `probe/together-2`. `1a92433ff5` mends both. Where the inherited one is abstract, `m(xs: Any...): String`, the pair is refused now too, as under walk; the base ran it. Run on `1a92433ff5`: both libraries, 553 tests of `compiler_tests` (varargs, overloads, overrides, methods, abstract ones), 127 of `one_library_tests`, and every unit test class, 93 classes with 689 tests: green.

**What the third rung let through.** `same[\T\](h: Holder[\T\]): String = do f: Holder[\T\] -> String = told; f(h) end`: where the code around has a static parameter with the name of the type's, the checker took the two for one, and no clause was asked. At a type that fails it, the run died or answered without a word. The base refuses it. The reader of the last changes found it, and where it came from, by a build of four states: `11950b511c`, and not the commits on values. Until then the parameter that carried the clause as a bound had lost its mark as the type's, and that hid the hole. For a size condition it is open on the base too. `72b571763f` names the type's parameters apart from those in scope, and so it ends R-1634 as well. It is written on the code of `15556a66e1`. So that commit lands with the first rung and these three with the third, as the table has it. The other order does not go. Run on `72b571763f`: both libraries stand with the class files that they had, 300 tests of `compiler_tests` and 60 of `one_library_tests` of the same kinds as above are green, and every unit test class, 93 classes with 689 tests.

**R-1048 across two rungs.** `37d1ebb46c` stands on R-1544's code. Where the second rung lands before R-1544's, its `OverloadingOracle.meetingInstances` is simply the base's, and `Declared.asOneTuple` comes with R-1544's.

**The fourth and the third land together.** Without `0f9d51bbc0` both let two declarations through that the rules forbid, where each gives the variable a name of its own: a variable of type `String` then held `3`, without an error. The repair and its tests ran only on both.

**Where it meets the two other branches.** Read from `git merge-tree` against `probe/members` at `aae03d4ac0` and `probe/dispatch` at `99c0cf00d6`.

- `members`, `AbstractMethodChecker` and `OverloadingChecker`: theirs stands, and my `domainApart`, `implemented` and `paramsWithoutSelf` go. But what the reader's repair `163cd6891b` says has to stay in it: a functional method is held against the bodies that take as many values, by the domain beside `self`. The merge is built on `probe/together-2`, and its report says what came of it (`../together-2/REPORT.md` there).
- `members`, `STypesUtil.instantiateMethodApart`: theirs in its name and place, mine in its body, which renames the variables of the `where` clause apart too.
- `dispatch`, `OverloadSet`: theirs stands. It finds the static arguments in steps, so my `inferenceOrder` has probably no place there. `one_library_tests/WhereVariableCallCompiled` (`atRunTime`) shows whether it does.
- `dispatch`, `Functionals`: my case for a reference at an opened size, with the field that their `FnRef` and `OpRef` have more. `SExprUtil.withOverloadings` needs that field too, and there Git reports no conflict: the build does.

## How each test fails before it

The messages of the test commits have it for the second, the third and the fourth rung, with the words that the checker or the run gave. In short:

| test | what the commit before says |
|---|---|
| `one_library_tests/OneLibraryVarargsGenericMethod` | links, then `VerifyError`; with the calls of the `XXX` test alone, `ClassCastException` |
| `XXXGenericCallArgumentCountRefused`, `one_library_tests/XXXGenericBoundObjectTupleCompiled`, `XXXAbstractFunctionalTwoByPair` | accepted, "Saw wrong failure" |
| `tests/SeveralArgumentsOneParameter` | 'Index->String is not applicable to an argument of type (S, S)' |
| `tests/InferVarargs` | '[\E\](E...)->List.List[\E\] is not applicable to an argument of type S' |
| `tests/DottedVarargsMethodDispatch` | 'Ambiguous method invocation U.m' |
| `tests/LoneAnyBesideVarargsOwnMeetRefused` | accepted |
| `ConditionBetweenOneArgument` | `StackOverflowError` in the checker |
| `one_library_tests/WhereVariableCallCompiled` | 'Invalid overloading of abstractly in object Defines'; its calls alone, `NoClassDefFoundError` |
| `one_library_tests/XXXWhereVariableWrittenRefused` | accepted |
| `CoercionWhereBoundCondition` | 3 errors, 'Ambiguous coercion in call to function' |
| `XXXCoercionWhereConditionRefused` | 1 error of the 3 |
| `CoercionWhereVariableCondition` | 'Right-hand side has type O, but declared type is Word.' and more |
| `one_library_tests/WhereVariableInParameterType` | 'Tag[\n\]->ZZ32 is not applicable to an argument of type Tag[\m\]' |
| `SizeFixedThroughBound` | '… U extends X[\n\] … is not applicable to an argument of type Tag[\O\]' |
| `FunctionalMethodAsValueCompiled` | 10 errors: 'Right-hand side has type Holder[\T\]->String, but declared type is Holder[\Word\]->String', or the call is not applicable |
| `XXXFunctionalMethodAsValueRefused` | the same refusal for a valid line too, so 3 errors for 2 |
| `one_library_tests/OneLibraryOpenedSizeAsOperand` | '[\n#15\](ZZ32, NatReflect.N[\n#15\])->ZZ32 is not applicable to an argument of type (ZZ32, NatReflect.NatParam)' |
| `XXXExportMethodWhereClause` | "Saw wrong failure": the alias is not compared |
| `tests/CoercionToOpenTypeTrait` | 'X is undefined.', on both paths |
| `tests/CoercionOwnStaticRungK` | under walk, 'Unification error'. Compiled it ran |
| `tests/ReturnRuleDottedTupleInstanceRefused`, `XXXOverloadDottedReturnTupleInstance` | accepted, on both paths |
| the reader's: `AbstractMethodCoveredPairs`, `XXXAbstractFunctionalTwoByPair` with one object more | on `1a31aa36a6`, a valid object refused, and an object accepted whose call dies, `AbstractMethodError` |
| `OneLibraryVarargsGenericMethod` with `self` second and third | `ClassCastException`; `VerifyError` on the base |
| `XXXWhereVariableOverloadRules` | on `11950b511c`, none of six refusals |
| `tests/ReturnRuleDottedWhereBound` | on `340a046679`, refused under walk |

`XXXSizeUnmetThroughBound`, `tests/ReturnRuleDottedTupleInstance` and `WhereVariableOverloads` pass before too: they hold what must not change.

**The generic neighbours.** Each rule is also asked in a generic function, a method of a generic trait and, where the rule has one, a generic varargs declaration, called from inside another generic function with its static parameter as an argument:

| rule | where its neighbours are |
|---|---|
| number of values | `SeveralArgumentsOneParameter` (`Taker`, `indexIn`, `othersIn`), `InferVarargs` (`Counts`, `countAt`), `DottedVarargsMethodDispatch` (`SomeOf`, `inGeneric`), and refused: `XXXGenericCallArgumentCountRefused` |
| variables of a `where` clause | `WhereVariableCallCompiled` (`InTrait`, `Declares`, `counted`, `inGeneric`, `namedAlike`), `WhereVariableInParameterType` (`In`, `all`, `inGeneric`) |
| condition of a coercion | `CoercionWhereBoundCondition` (`Held`, `inGeneric`), `CoercionWhereVariableCondition` (`Of`, `inGeneric`) |
| size through a bound | `SizeFixedThroughBound` (`In`, `inGeneric`) |
| opened size | `OneLibraryOpenedSizeAsOperand` (`inGeneric`) |
| dotted varargs method in compiled code | `OneLibraryVarargsGenericMethod` (`Counts`, `inGeneric`) |
| Return Type Rule at a tuple | `XXXOverloadDottedReturnTupleInstance` (`Two`, `Generic`, `Many`), and the valid pairs with their calls in `tests/ReturnRuleDottedTupleInstance` (`Bounded`, `inGeneric`) |

## R-1048 waits

The pairs of R-1048 are valid: `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, and `twice[\T\](x: T): T` beside `twice(x: Circle, y: Circle): (Circle, Circle)`. The second rung accepted them, and the reader ran them in a generic caller. There compiled code runs `twice[\T\]` for two circles, without an error (R-1310), and `ident` at `(Any, Any)` dies (R-1827). By this probe's own measure no rung accepts what then goes wrong. So `37d1ebb46c` refuses the pairs as the base does, and the last commit on `probe/together-2` accepts them, where `dispatch` has mended the choice.

The rule still reads two circles as one value where a dotted method of two parameters stands beside `m[\U\](x: U): U`. The base compared no such pair, so to refuse it would refuse what runs today (`tests/ReturnRuleDottedTupleInstance`, `pair`). `Declared.asOneTuple` tells this case, and goes with the last commit.

## The return type rule at a tuple instance (R-1544)

Two dotted methods are read by the Return Type Rule as they are read by the other rules: a method whose one parameter has a type parameter's type, at the other's parameters as one tuple. So `m[\U\](x: U): U` beside `m(a: ZZ32, b: ZZ32): ZZ32` is refused, by the checker (`OverloadingChecker.atOneParameter`) and by walk at load (`OverloadedFunction.methodPairValid`, `atOneTuple`). The grounds are the coordinator's: a functional "has a single parameter, which may be a tuple" (`basic/overloading.tex`), so methods get no exception, and the rule holds over every instance of the less specific declaration (`advanced/overloading.tex`, "Declarations with Static Parameters").

**Five gated programs** declared such a pair. One line of each changed: the bound of the lone type parameter. `Object` holds no tuple (`basic/types-vals-vars.tex`), so the pair has nothing in common any more. The four programs of the team have an empty `run`, so what each asks, that the declarations load side by side, stays as it was. None asks for this very pair.

| program | before | after |
|---|---|---|
| `tests/genericMethod4.fss` (the team's) | `g[\T\](t:T):T = t` | `g[\T extends Object\](t:T):T = t` |
| `tests/GenericMethodBesideAbstract1.fss`, `3` (the team's `XXXgenericMethod1`, `3`) | the same | the same |
| `tests/GenericMethodBesideAbstract2.fss` (the team's `XXXgenericMethod2`) | `g[\T\](t:T):T = t (* Overload of generic method ... *)` | `g[\T extends Object\](t:T):T = t (* Overload of generic method ... *)` |
| `tests/GenericMethodOverloadSetWalk.fss`, in `object Statics` | `g[\T\](t: T): T = t` | `g[\T extends Object\](t: T): T = t` |

A search through the libraries and all gated folders, by the parameter lists, found no other program with such a pair.

**It costs one valid pair:** `r[\U\](x: U): U` beside `r[\A extends Object, B extends Object\](a: A, b: B): (A, B)`. The second returns the pair of its arguments' types, which is below every `U` that holds the two. The rule leaves `U` open and cannot show it, so the checker refuses the methods, as it always refused two such functions. It ran on both paths before. No program of the libraries or the gated folders has such a pair. The expected failure is `XXXDottedReturnsItsOwnTuple`, and the last commit on `probe/together-2` is to mend it.

**On one kind of pair the two paths differ now:** `m[\U\](x: U): Bx[\U\]` beside `m[\A, B\](a: A, b: B): Bx[\(A, B)\]`. The checker refuses it, rightly, since at `U = Any` the two results are unrelated. Walk loads and runs it, as it does two such functions (R-1515).

One neighbour stays open, a draft row: beside a varargs declaration, `f[\U\](x: U): U` and `f(xs: ZZ32...): ZZ32`. Both paths load the two functions. Of two such dotted methods, the checker refuses the pair, and walk loads it.

## What the last commit on `probe/together-2` holds

It comes on top of `dispatch`'s third group, when the code generator calls the reading that the checker chose. Until then the checker accepts none of these, so that no program that is refused today is accepted and then goes wrong.

1. **The order of functions at the call's number of values** (R-1510, R-1581). `DeclarationChoice.atCall` reads two dotted methods at the call, and two functions by their declared domains. The condition that says so goes. It needs R-1507, the call of a function's expansion beside another declaration. Today R-1581's program is refused as ambiguous, a wrong message, and R-1510's runs the other body.
2. **All values as one tuple at a varargs declaration** (R-1723; `{ k |-> v }`, R-1331's second half). `Signature.readings` has it, as the second. A call takes it where the first does not fit, and the choice goes into the tree, since `evalVarargs` splits a tuple today without asking. Its test has a conversion among the values, so that a second choice in the code generator would show. Today such a call is refused, 'is not applicable to an argument of type', which is a wrong message by R-1723.
3. **The tie of two readings**: at `f(x: (Any, String), ys: Any...)` neither expansion is below the other for a call of two values, so the call is refused as ambiguous. With 2 it can arise.

4. **R-1048's pairs**: `37d1ebb46c` turned back, with its tests. `XXXGenericBesideTwoObjectsWithin` shows whether the dispatch chooses right (R-1310), and `XXXGenericBesidePairAtWiderPair` needs the cast at a tuple type in the run time (R-1827).
5. **The pair that R-1544 costs**, `XXXDottedReturnsItsOwnTuple`, for functions too: the rule reads `U`, where it is one whole parameter and stands only covariantly in the result, as the tuple of the other's parameter types.

The tests for it exist: `tests/XXXVarargsExpansionTakesPair` for 2, the programs that R-1510 and R-1581 name for 1, and those named in 4 and 5.

## What was run

No gate, no whole suite and no clean build. "Final" is the build of `340a046679`, before the reader's repairs, and "merged" is that of `37d1ebb46c`, with them and with R-1048 refused again. What the reader ran on each repair is in `READER.md`.

| what | on | result |
|---|---|---|
| `compiler_tests/`: 989 of the 1351 `.test` files, each `XXX` among them | merged | OK, 1256 tests |
| `one_library_tests/`: 141 of the 407, each `XXX` among them | merged | OK, 284 tests |
| 51 programs of `tests/` on generic methods and the Return Type Rule, under walk | merged | OK |
| 16 of them and of the rungs' own compiled against the one library and run | merged | each passes, or is refused as its `.test` says, but `GenericReturnRuleHoldsWalk`, which the checker refuses by the positional rule (R-1555, on the base too) |
| `compiler_tests/`: 985 of the 1346 `.test` files, each `XXX` among them | final | OK, 1251 tests, and 97 tests for `AfterTypeChecking.test` |
| `one_library_tests/`: 141 of the 407, each `XXX` among them | final | OK, 284 tests |
| two more of `one_library_tests/`, from the search below | final | OK, 4 tests |
| 212 programs of `tests/` under walk | the build before the last, which differs in checker code that walk does not run | OK |
| 18 more of them, from the search below | final | OK |
| 82 programs of `tests/` compiled against the one library and run | final | each passes, or is refused as its `.test` says |
| 56 more of them, with a type alias, a `where` clause or a `coerce` | the build of the third rung | the same |
| `SignatureJUTest` | final | OK, 5 tests |
| three tests of `library_tests/` and three of `parser_tests/`, from the same search | final | OK |

**Expected failures.** No `XXX` test of the two folders passes now that is still marked as one.

**The search.** I took the programs that hold a changed construct, a `where` clause, a `coerce`, a varargs parameter or a call of `reflect`, by their text: 151 in `compiler_tests/`, 58 in `one_library_tests/`, 123 in `tests/`, and 65 of these that step 7 compiles. All of them ran. `compiler_tests/Compiled17ee`, `Compiled270` and two programs of `other_compiler_tests/`, `CoerceTest2` and `3`, have no `.test` and no importer, so nothing runs them. The generic methods of one lone type parameter, for R-1544, I searched by their parameter lists.

**Not run:** the other `.test` files of the two folders, some 360 and 260, and the rest of `tests/`, on either path. They hold none of these constructs.

## The class files, and the checker's time

**No class file differs,** on the merged code as on the final. Compared with the base build's: the prelude's 24 jars with 502 classes, the one library's 35 jars with 2384 classes.

**The tables are equal.** The count stage gives the same table as the base, 0 errors. The distance stage gives the table of climb batch 46, 0 errors in all 14 components, but for its seconds.

**The checker is not slower.** Processor time of one check of the one library in fresh caches, the two trees in turn, with other workers on the machine (load about 12):

| run | base | final |
|---|---|---|
| first | 137.3 s | 135.2 s |
| second | 140.6 s | 137.3 s |

The base's own two runs differ by as much, so this shows no gain. After the first rung, one check made 99,894 values of `Signature` for 9,007 declarations, in 0.47 s.

## What is open

### R-1716 goes with R-773

`coerce(y: Holder[\T\]) = Box[\T\](y.v.area())` in `object Box[\T\] extends { Sized[\T\] where { T extends Shape } }` is refused, since `T` need not be a `Shape`. It is no decision of its own: it is R-773's question, asked of a coercion. That row's way (d), in the report of `members`, "R-773: what the curator has to decide", answers it. A member that needs the condition states it in its own `where` clause, and a coercion can do the same:

```
coerce(y: Holder[\T\]) where { T extends Shape } = Box[\T\](y.v.area())
coerce(y: Tag[\T\]) = Box[\T\](y.n)
```

**This works on this branch, on both paths.** `programs/CoercionStatesCondition.fss`: the first coercion is checked under its clause, so it can call `area`, and it converts where the clause holds, also in a generic function whose bound gives it. The second converts for `Box[\Plain\]` too, where the condition fails. `programs/CoercionStatesConditionRefused.fss` asks the first one of a `Holder[\Plain\]`, and is refused: 'Right-hand side has type Holder[\Plain\], but declared type is Box[\Plain\].' On `d1bbbfa4ca` it compiled and died, `IncompatibleClassChangeError`. The third rung mends that (R-1752).

So under (d) the program of R-1716 stays refused, and rightly: its coercion lacks the clause. Under way (a) of that report the same holds, since there only a member that redeclares an inherited one gets the condition of itself, and a coercion redeclares nothing.

### Rows of the 32 that stay

R-1510, R-1581 and the halves of R-1331 and R-1723: the last commit. R-1716: it goes with R-773, above. R-1849: what a written number becomes, item 711. R-1852: the checker could take the call, but R-1851 dies at the same place when it runs. The others are in `rows.md` with their reasons: R-682, R-751, R-756, R-1238, R-1369, R-1430, R-1689, R-1742, R-1743, R-1851. For R-756 and R-682 the curator's word is needed.

### Rows that cite these files, whose fault lies in code that changed

- R-1465: stays. Written static arguments of a functional method pass by the trait's own bound, as before (`rewriteOverloading`).
- R-1634: ends with `72b571763f`. A reference that writes a functional method's own static arguments takes the type's from the arrow type.
- R-836: stays, a design limit: the export check compares static parameters by name, because the compiled class does.
- R-1096: no longer so, and not through this branch. On `d1bbbfa4ca` as here, the overloading stage goes through `Format`, `Generator2` and `PureList` without a crash (`check-stages`, each stage). The errors of the three are the same on both, but for two of `Generator2` that go: `<|x|>` of one value of a type parameter (R-1331).
- R-1346: stays. The message comes from the choice among operators whose static parameters are not in scope.
- R-767: stays. Inference still solves no sum of sizes; the new step in `Formula` only solves what a bound brings.
- R-1722: stays. The checker offers an expansion as the third of a meet only without static parameters.
- R-725, R-546: stay. Both ask how `comprises` splits a tuple of parameters, not what the declaration takes.
- R-1085: stays. A spread argument is dropped before anybody counts.

### Smaller things

- **A condition that is not built** counts as met, and `Signature.condition` marks it as unread. No declaration of either library has one, but for `Library/incomplete/advanced/Fortress.PartialTotalOrders.fss`. Two gated programs have one, `parser_tests/WhereWidensOrCoerces` and its refused twin, and walk alone two more, `tests/whereTest.fss` and `tests/conditionalExtension.fss`. A coercion's unread condition is not asked either (`CoercionOracle.whereHolds`).
- **A call that writes its static arguments** is refused where nothing fixes a variable of the `where` clause, as the same call without them is. It ran before. A coercion whose clause has a trait constraint and a variable that nothing fixes converts no more.
- **Not deleted, not used:** `OverloadingOracle.getParamType` and its three siblings, the team's, marked "TODO: REMOVE". `OverloadSet` reads two of them until `dispatch` has turned it.
- **Walk's half** of R-867, R-1753, R-1755 and R-1756 is R-868 and R-1220: it knows no size variable of a `where` clause in a body. At `CoercionWhereBoundCondition` it differs from the checker at one call, `beyondShape[\Sq\](Tag[\Sq\](4))`: walk chooses the coercion by the static argument that the call has at run time, the checker by the parameter `S`. That is the difference that P-59 accepts.

### Rules for the skills

- `tests-running.md` could say that the first run after a build checks the one library again, some four minutes with other work on the machine. A tool that starts several programs at once then does that work several times.
