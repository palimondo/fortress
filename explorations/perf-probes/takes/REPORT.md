<!-- Report of the probe takes, 31 December 2026: what the branch brings, how a rung takes it, how each test fails before it, what was run and compared, what the last commit on probe/together-2 holds, and what is open. Beside it: DESIGN.md, the design; rows.md, the 32 rows as measured before; record.md, what the record takes over; programs/, the small programs. trial.patch is the design's trial, and the code replaces it. By an Opus worker. -->

# What a declaration takes

The branch is `probe/takes`, from `d1bbbfa4ca`.

## What the branch brings

**The compiled checker has one place that says what a declaration takes:** how many values, of which types, for which static arguments, under which condition, and what it returns. It is `Signature` (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/Signature.scala`), an immutable value made from a declaration of the index, or from the arrow that a call holds of it. `readings(n)` says how it takes n values, `at(static arguments)` gives the same at an instance. Java reads it too, and `SignatureJUTest` holds its answers.

| who | what it asks |
|---|---|
| a call of a function or a method (`impls/Functionals`), with and without coercion | `readings` |
| the choice among its candidates (`DeclarationChoice`) | `readings` at the call's number of values |
| the overloading rules (`OverloadingChecker`, `OverloadingOracle`) | `domain`, `readings`, the domain with `self` at the trait's own type, the bounds |
| what an object leaves undefined, and what a type inherits (`AbstractMethodChecker`, `STypesUtil.providedAndOverridden`) | `apart`, `domain` with `self` in its place |
| whether a coercion applies (`CoercionOracle`) | the condition |
| every arrow (`STypesUtil.makeArrowFromFunctional`) | the domain, the static parameters with their bounds, the condition |
| the static parameters that a `where` clause gives a compiled declaration (`WhereVariables`, Java) | `variablesAtCall` |

A keyword parameter has its slot, `keywords`, as `Types.extractKeywords` of the team gives it, and nothing fills it (P-198).

**18 rows end**, and the first halves of R-1331 and R-1724 (`record.md`, with their tests).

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
| `b914c5fbdd`, `c99bc08940` | first rung: the place, and what it replaces. No verdict changes, so there is no test but `SignatureJUTest`, and equal class files are the proof |
| `324d32d5b0`, `9d3b9db3bf` | R-1764, in the code generator: the tests, the code |
| `4036475d43`, `1a31aa36a6` | second rung, the number of values |
| `cd12507666`, `f48239fa72` | R-1825, `members`' two commits (`5e9fe1925a`, `c9aba6ece8`). Whoever lands second leaves them out |
| `e2e6902ef8`, `8ff4ca6ef1` | fourth rung, the variables of a `where` clause in compiled code |
| `bf701932ba`, `11950b511c` | third rung, the condition |
| PIECE | R-1544, the Return Type Rule at a tuple instance |

Each pair is the tests alone, then the code with the deletion of what it replaces. A rung needs those above it, with two exceptions: R-1764's pair needs none of them, and R-1544's needs the first and the second alone. The fourth stands before the third since the third accepts calls that only the fourth lets run.

## How each test fails before it

The messages of the test commits have it for the second, the third and the fourth rung, with the words that the checker or the run gave. In short:

| test | what the commit before says |
|---|---|
| `one_library_tests/OneLibraryVarargsGenericMethod` | links, then `VerifyError`; with the calls of the `XXX` test alone, `ClassCastException` |
| `OverloadReturnTupleDomain` | 'the return type of (Circle, Circle)->(Circle, Circle)' |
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
| `one_library_tests/OneLibraryOpenedSizeAsOperand` | '[\n#15\](ZZ32, NatReflect.N[\n#15\])->ZZ32 is not applicable to an argument of type (ZZ32, NatReflect.NatParam)' |
| `XXXExportMethodWhereClause` | "Saw wrong failure": the alias is not compared |
| `tests/CoercionToOpenTypeTrait` | 'X is undefined.', on both paths |
| `tests/CoercionOwnStaticRungK` | under walk, 'Unification error'. Compiled it ran |
| `tests/ReturnRuleDottedTupleInstanceRefused`, `XXXOverloadDottedReturnTupleInstance` | accepted, on both paths |

`XXXSizeUnmetThroughBound` and `tests/ReturnRuleDottedTupleInstance` pass before too: they hold what must not change.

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

One neighbour stays open, a draft row: beside a varargs declaration, `f[\U\](x: U): U` and `f(xs: ZZ32...): ZZ32`. OPENNEIGHBOUR
