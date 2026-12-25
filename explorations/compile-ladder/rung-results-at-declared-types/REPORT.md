# Results at their declared types: four places where compiled code hands a value on at a wider type

## What was wrong, and what changed

A compiled closure and a boxed tuple implement the interface of their own type alone. So whatever hands one on at a
wider arrow or tuple type has to cast it to that type's interface (`InstantiatingClassloader.generalizedCastTo`, the
team's). Arguments, bindings and assignments did. Results did not.

1. **A function's result** (R-1719, R-1422). `CodeGen.generateActualMethodCode` and the `apply` of a function
   expression's and a local function's closure compiled the body and called `castToTypeBelow`, which passes over arrows
   and tuples. All three now call `castResult` (`CodeGen.java:9708`): `castToTypeBelow`, unchanged, then `castTupleElement`.
2. **An arm** (R-1715). `forIf`'s two calls after an arm go through `castResult` too, at the type of the whole
   expression. So do `forTry`'s, for the block and each `catch` clause, and the body of `forLabel`, which had no call; an
   exit's value was cast already.
3. **The coercion of a union** (R-1711). `CoercionDesugarer.desugarUnionCoercion` wrote a `typecase` whose clauses were
   patterns of one name and which had no `else`. It now writes `u = e; typecase u of x: A => ...; x: B => ...; else => x: C = (u asif C); ... end`,
   the clause form that a program writes, with the last constituent as the `else`. A union among the constituents, as of a
   `typecase` that is a clause of another, gives its own constituents in its place, and Bottom, a clause that throws or
   exits, is left out, since it gives no value; one constituent that is left has no `typecase`. A union's coercion stands
   as an element of a tuple too (`SExprUtil.copyCoercion`).
4. **`throw`** (R-1542). `forThrow` casts the value to `FValue`, which `FException`'s constructor takes, as the caught
   value's way back has a cast. It evaluates the value before it makes the `FException`: a label, a `try` or an atomic
   block there needs an empty operand stack.
5. **An overloaded name's result,** met beside step 1. `hh(x: ZZ32): Any -> ZZ32` beside `hh(x: Any): ZZ32 -> ZZ32` died at
   `(hh(x))(1)` alike: the dispatch method answers at the type of the declaration that the checker chose, and the arm
   that runs declares a subtype. `OverloadSet.castArmResultToRange` is the place that casts an arm's result there; its
   test, `armResultIsCastToRange`, now says yes for such an arrow or tuple type.

**The test for the cast** is one function, `CodeGen.needsCastTo` (`CodeGen.java:9727`), for `castTupleElement`, `castResult`
and the dispatch method. `castTupleElement` compared the two types as nodes. With that test, every `MINMAX` of the number
types would have copied its pair, since `self` in `(self, other)` has the type of self, which is another node and the
same class; the class files of the first build showed it. The JVM's names of the two types decide now. `()` and a value
of type `BottomType` need no cast. Nothing is cast to a type that names a numeral's own type, as `(Shape, NaturalNumeral[\1,10,1\])`,
the type of an `if` of `(Disc, 1)` beside `(s, 1)`: no value has that class (`CodeGen.mentionsNumeralType`).

**Whose way.** The cast after a value, by the static type of its place, is the team's `conditionallyCastParameter`; the
typecase for a union is the team's, in a form that their code generator compiles.

No code of the team's was deleted. The union's typecase replaces the one that no program could reach without a crash.

## The specification

- `Specification/basic/types-vals-vars.tex:456-459`: "Arrow types are covariant in their return type and exception types
  and contravariant in their parameter type"; `:330-334`: "Tuple types are covariant: a tuple type X is a subtype of tuple
  type Y if and only if they have the same number of element types and each element type of X is a subtype of the
  corresponding element type of Y."
- `Specification/basic/expressions/if.tex:66`: "The type of an if expression is the union of the types of the" blocks;
  `label.tex:67`, `try.tex:103` and `typecase.tex:127` say so of theirs.
- `Specification/basic/expressions/throw.tex:20`: "The type of the subexpression must be a subtype of the type Exception".
- `Specification/advanced/overloading.tex:555-559`, the Return Type Rule, for step 5.

No sentence of the specification became false.

## The tests

All but the last in `ProjectFortress/compiler_tests/`. Walk ran each program right before the change.

| test | was | holds |
|---|---|---|
| `ResultAtSubtypeArrowReturned` | expected failure | a function's result, a generic function's, a method's, a getter's, a functional method's, a trait's method's, a function expression's, a local function's; the arms of an `if`, a `label`, a `try`, a `typecase`, and an `atomic` expression as a result; tuples, a function in a tuple and a tuple in a tuple |
| `OverloadedFnValueReturned` | expected failure | an overloaded name returned |
| `OverloadedResultAtSubtype` | new | step 5: a function, a method, a functional method, a generic function |
| `TupleBranchesWiderElement` | expected failure | pairs out of an `if`, a `label` and a `try`, bound to two names; an `if` of pairs with one numeral, at a parameter of type `Any` |
| `TypecaseClauseCoercedCompiled` | expected failure | a `typecase`, a `label`, a `try`; three types with the one that needs no conversion first, in the middle and last; a `typecase` as a clause of another and as an element of a tuple; a clause that throws, beside two types and beside one; an `if` of two unlike pairs at declared types (`UnlikeDeclared.fss`) |
| `ThrowTraitValue` | new, R-1542's program | a call of a declared trait, a parameter, an `if` of two exceptions, a `label`, a `try`, an atomic expression |
| `XXXTypecaseTupleClauseTakenApart`, `XXXTupleBranchesWiderBesideNumeral` | new, expected failures | the first two defects below |
| `tests/XXXReturnRuleArrowOfParameterWalk` | new, expected failure of walk | the third |

The companions `ResultAtSubtypeArrowReturnedLink.test`, `OverloadedFnValueReturnedLink.test` and
`TupleBranchesWiderElementLink.test` are gone: the plain tests link.

**The failing run,** on the base's code through `old-fortress.sh ... junit` with the seven `.test` files:

    Expected failure: ResultAtSubtypeArrowReturned, OverloadedFnValueReturned, OverloadedResultAtSubtype and TupleBranchesWiderElement die with IncompatibleClassChangeError, ThrowTraitValue with VerifyError, TypecaseClauseCoercedCompiled's link stops with 'Error trying to close method scope'; XXXTypecaseTupleClauseTakenApart is an expected failure
    Caused by: java.lang.IncompatibleClassChangeError: Class ResultAtSubtypeArrowReturned$wide... does not implement the requested interface \=Arrow...
    Caused by: java.lang.IncompatibleClassChangeError: Class \=ConcreteTuple...TupleBranchesWiderElement\%Disc,... does not implement the requested interface \=Tuple...
    Exception in thread "main" java.lang.VerifyError: Bad type on operand stack
    .../TypecaseClauseCoercedCompiled.fss:5:40-8:4: Error trying to close method scope.
    Tests run: 13,  Failures: 7,  Errors: 0

The five tests of the section failed so through `junit.sh` before the first edit of the code too. In that first run
`ThrowTraitValue` failed another way, 'Non-last expression in a block has type ZZ32', a mistake of the test, mended before
its next run failed as expected.

**The passing run,** after the last edit of the code:
`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh u4 ProjectFortress/compiler_tests <the seven>`: `OK (13 tests)`.
The six plain ones also compile and run against the one library, each printing PASS, and so do the four programs that the
rows named (`LabelWide`, `TryWide`, `UnlikeDeclared`, `SkThrowTraitValue`) under either library.

After the skeptic's repairs, `junit.sh s3` with the six, the two new expected failures and T's test: `Tests run: 15,  Failures: 1`,
the one of T's test. How its cases failed before is in `SKEPTIC.md`.

**The first of the new expected failures, shown at work.** As it is, `junit.sh` says 'Saw expected failure'; with the `typecase`
replaced by one pair for one run, `Saw wrong failure. compile`, `Tests run: 1,  Failures: 1`. The two together: `OK (2 tests)`.

**The programs that hold the construct.** Searched: the programs of the four compiled folders and of the gate's last
step, for a declared result of an arrow or a tuple type and for a branch that is a tuple, 68 programs, the seven
library components among them; and those whose name speaks of a throw, a try, a label, a clause's name or a coercion.

- `compiler_tests`: 134 tests, one failure, `XXXNumeralTupleJoinAtTypeParameter` (below). `other_compiler_tests`: `OK (18 tests)`.
  `one_library_tests`: `OK (74 tests)`.
- `tools/suite-compiled/run.sh` on a list of 19 listed programs of `tests/` and 52 that are off the gate's list and hold a
  throw, a try, a label or such a result: the 19 pass, and of the 52 `tests/tupleInfer.fss`. It passes on the base too, and
  joins `gate/suite-compiled.tsv`. Of the others, 50 do not compile, by the checker's refusal or at a wall, and
  `TopLevelTupleBindingOnceWalk` fails its assertion on the base alike.
- After the skeptic's repair of `forThrow`, the tests whose program holds a `throw`, a `label` or an `exit`: `compiler_tests`
  `OK (71 tests)`, `library_tests` `OK (18 tests)`, `one_library_tests` `OK (29 tests)`.
- Left to the gate: the rest of the programs with a `try` or a `typecase` and no such result, and those of the gate's last
  step that throw.
- microGPT's three quick checks, compiled (`tools/mg-compiled.sh`): passed 3 of 3.
- `tools/link-check/link-check.sh` on both libraries' caches: `new: none`.

**One expected failure of another rung changes here.** `XXXNumeralTupleJoinAtTypeParameter` (R-1714) pins 'Error trying to
close method scope', which came from the coercion of a union. On this branch the program compiles and its run dies,
'ClassCastException: ... ZZ32 cannot be cast to class ... NaturalNumeral', so the test reads 'Saw wrong failure'. Rung T
repairs R-1714 and has renamed the test into a plain one on its branch, so this branch leaves the file as it is: an edit
here would only make a conflict. If T's step stays out of the batch, the test needs a link test beside it and
`run` with `run_err_contains=ClassCastException`.

## Decisions

1. **One function for the test, on the JVM's names of the types.** Not taken: `castTupleElement` as it stood, which copies
   a pair at each `MINMAX`; a second test beside it. Decided by the class files, and P-204.
2. **`forTry` and `forLabel` beside `forIf`.** The section names `forIf`, and says that the others have the same call. Not
   taken: rows for them. `PLabelPair` and `PTryPair`, now cases of `TupleBranchesWiderElement`, died on the base alike.
3. **The dispatch method (step 5) is repaired,** though the section does not name it: it is the claim of R-1719 at an
   overloaded name, the place for the cast stood there, and one condition mends it. Not taken: an expected failure and a
   row. `OverloadSet.java` is shared with N and O, at other methods.
4. **The last constituent is taken by a type assumption,** `u asif C`, whose code is a cast to `C`. Not taken: a plain
   binding `x: C = u`, which the evaluator of a local's value does not cast, and that code is another session's (tried:
   `VerifyError` in `left`); a last clause with an `else` that throws, for which the prelude declares no `MatchFailure`.
5. **`forThrow` casts always.** Not taken: a cast only at a trait's type. A cast to a superclass costs nothing, and a throw
   is no hot place.
6. **Steps 1, 2 and 5 are one commit,** since they share the function; 3 and 4 have their own.

## Points to report

The tables are those of the worker's last commit of code, `e17ff3ab68`. The skeptic's repairs add no cast; every throw
makes its `FException` after its value.

**Each function of the one library that gains a cast,** from the class files, base against that tree (the prelude: 8
functions, each before a throw). In the one library 76 functions differ.

- Before a throw alone, a cast to `FValue`: 65 functions, such as `fail`, `cast`, `asNN32` of `ZZ32`, `get` of `Nothing`,
  the subscripts of `String` and of a range. It runs only when the throw does.
- A function made at a narrower arrow type, now wrapped, once for each condition or comprehension that is built, in no loop:
  `opr ANDCOND`, `opr ORCOND`, `andCondCombine`, `andRelCond`, `__resolveBottomArgumentType` (which also has a throw).
- **In a loop of the library:** the function expression in `RelationalPredicateCondition.cond`
  (`Library/FortressLibrary.fss:5548`), `(true, Just[\E\](v), Just[\E\](v))` at `(Boolean, Maybe[\E\], Maybe[\E\])`. The generator
  calls it once for each element; each call makes the triple twice. It handed on a triple of the wrong class before.
- `opr MINMAX` of `StandardTotalOrder`, whose branches are `(other, self)` and `(self, other)` at `(T, T)`. No loop of the
  library calls it.
- The dispatch methods of the generic `DIVREM`, `DIVMOD` and `MINMAX`, `(I, I)` and `(T, T)`, a cast in each arm that
  declares its own pair, `(ZZ32, ZZ32)`. The class of the pair is the same at each instance, but the template cannot say
  so, so a call through the generic declaration makes the pair twice. A call at `ZZ32` itself runs `ZZ32`'s own
  declaration, without it. No loop of the library calls them: `MIN` and `MAX` of `StandardMinMax`, which call `MINMAX`, are
  replaced in every type of the library that has them.

**A line of microGPT whose compiled code now casts in a loop: none.** The components of the three programs were compiled
with the base's compiler and with this tree's and compared method by method. The flat and the APL program's own classes do
not differ. In the third, one method does: `num` of `MicroGptData`, whose `typecase` has no `else`, casts before the throw
that stands for it.

## Defects

- **A `typecase` whose clauses are pairs of which one type lies below the other cannot be taken apart:** NEW-U-1,
  `XXXTypecaseTupleClauseTakenApart`. The checker gives a `typecase` the raw union of its clauses' types.
- **An `if` of `(Disc, 1)` beside `(s, 2)` cannot be bound to two names:** NEW-U-2, `XXXTupleBranchesWiderBesideNumeral`. The row of
  R-1715 held it in its notes, and that row closes. With one numeral in both, `(Disc, 1)` beside `(s, 1)`, the program compiles,
  and dies where the pair is taken apart or a local holds it (`programs/PairSameNumeralHeld.fss`). Rung T's checker leaves
  the refusal and the local. One line of it, on the merged tree, ends both: `SKEPTIC.md`, "For the gather". The gather of climb batch 45
  has made that edit, so the test is `TupleBranchesWiderBesideNumeral` now, and passes.
- **Walk refuses a valid pair of generic declarations whose results are function types that name the type parameter:**
  NEW-U-3, `tests/XXXReturnRuleArrowOfParameterWalk`. The skeptic met it; walk's code is as on the base.
- **For the patches of J, which write that type as the join:** then `CodeGen.forTypecase` has to call `castResult` after each
  clause and the `else`, as `forIf` does. Today a `typecase` as a function's result is cast because its raw union differs
  from the declared type. With the join and no cast, the cases "the value of a typecase's clause" of
  `ResultAtSubtypeArrowReturned` die. That is how the test will show it. This rung may not touch `forTypecase`.
- `GenericPairTupleReturnWalk` stops, compiled, on a duplicate jar entry, on the base alike: R-1212.
- A cast of a tuple makes a new tuple also where the value is of the wanted class already
  (`InstantiatingClassloader`, the tuple's `castTo`), where a function's `castTo` tests first. That is no wrong answer; it is
  what the points above cost.
