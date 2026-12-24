<!-- The repair on climb batch 44b's merged tree that the review's judge ruled: the code generator reads a type's members, a generic method's body and the dispatch among a type's declarations with the bounds that the type's own clauses give. With what the ruling left out and a run showed (the comparison of declarations, MemberOracle), the one library class that changes and why it is right, the tests on the old code and the new, and two older defects recorded. -->

# Climb batch 44b: the repair for the review

The ruling is `JUDGE-review.md`. Its nine instructions are carried out; one was not enough by itself, and one comparison came out other than it expected. The code is `f54c946765`, the two expected failures and their rows `6a6a4717b7`.

## What changed

- **One analyzer for a type's members** (instruction 3). `STypesUtil.analyzerInside` takes a trait's or object's header too, and gives the analyzer extended by the static parameters and by `KindEnv.withExtendsConditions`. `CodeGen.java` asks it at the four places that the ruling names.
- **A generic method's body** (instruction 4) extends the analyzer around it by the closure's added first parameter and the method's own static parameters, with the method's own `where` clause (`GenericMethodBodyMakerFnDecl.ownParams`). A function's and a lifted coercion's stay as they were.
- **The comparison of declarations,** which the ruling did not foresee: `MemberOracle` (`OverloadingOracle.scala`), below.
- **No fallback** in `typeVariableMethodOwner` or `intersectionMethodOwner`.
- `tools/distance/shadow-patch.py` follows the changed line; `stages-fit.sh` prints `FITS` for both stages.

## Why the analyzer alone was not enough

With instructions 3 and 4 done, `CondParentOverload` still died, and a program that ran before the repair died too.

    . run ProjectFortress/compiler_tests/CondParentOverload
    java.lang.StackOverflowError
    Failed to satisfy run_out_contains; expected PASS

The class of `Seq[\E\]` tested `low`'s arms in the wrong order, `Object` before `String`, and its last arm called itself. A dispatch method's arms are ordered by `OverloadingOracle.lteq`, which reads each declaration as a schema: 'for some `E`, `(Seq[\E\], String)`'. The schema lists `E` at its header's bound, `Object`, and `TypeSchemaAnalyzer.subtypeEDGeneric` puts that beside the scope's `E` under a fresh name. So the condition in scope never reached the comparison, and `Seq`'s `low` did not count as the more specific one. That is also why the old code overflowed.

The analyzer now lets a type inherit from its conditional parent. So this comparison was asked in more programs than before. In `CondNarrow`, `trait Par` has `me(): Par` and `trait Seq[\E extends Object\] extends { Par where { E extends Shape } }` has `me(): Seq[\E\]`. It ran on the base and overflowed with instructions 3 and 4 alone.

`MemberOracle` is the oracle for the declarations that one type holds: it reads a static parameter that is in scope, by its name and its place in the source, at the bounds that it has there (`STypesUtil.atBoundsInScope`). `CodeGen.dumpOverloadedMethodChaining` and `OverloadSet.ForTraitOrObject` use it. The checker does the same with a type's functional methods, `staticParamsInScope` in `OverloadingChecker.checkProvider`. Where a type has no clause, both bounds are one, and nothing changes. The checker's own oracle is untouched, so no answer that it keeps changes, and P-148 asks for no timing.

What each code gives, compiled against the prelude; walk gives the last column too:

| Program | base `04d3f8648b` | instructions 3 and 4 alone | landed |
|---|---|---|---|
| `low(o: String)` over the conditional parent's `low(o: Object)` | StackOverflowError | StackOverflowError | right |
| the same as a functional method | StackOverflowError | StackOverflowError | right |
| `own(o: Seq[\E\])` over `own(o: Par)` | `Par`'s body, without an error | StackOverflowError | right |
| `me(): Seq[\E\]` over `me(): Par` | right | StackOverflowError | right |
| `cat(o: Lst[\E\])` over `cat(o: AnyLst)`, `AnyLst comprises { Lst[\E\] } where [\E\]`, with a conditional parent | `AnyLst`'s body, without an error | not run | right |

All five are cases of `compiler_tests/CondParentOverload`, which keeps the ruling's text and adds the last four.

## The one library class that differs

    library prelude: 583 class files compared, 0 differ
    LIBRARY DIFFERS	one	List	List$List⟦⟧$DefaultTraitMethods.class
    library one: 3497 class files compared, 1 differ

`library-same.py`, the gate's libraries made from nothing against this tree's. With instructions 3 and 4 alone nothing differed, as the ruling expected.

The class has one method more, and no other changes but in the numbers of its constants: `List[\E\]`'s dispatch method for `opr ||(self, f: AnyList)`. It runs `List`'s own `||` where the argument is a `List[\E\]`, and `AnyList`'s body otherwise. It is right, since `List[\E\]` declares `opr ||(self, other: List[\E\])`, which is more specific, and the most specific declaration that applies runs (`Specification/basic/overloading.tex`, "Overloading Resolution"). It was missing because `AnyList comprises { List[\E\] } where [\E\]`: at some `E` an `AnyList` is a `List[\E\]`, so the two parameter types counted as equal, and `List`'s method as one that shadows. `List`'s conditional parent bounds `E`, and at that bound they are not equal. The last row of the table above has `List`'s shape and gives walk's answer now. A call of `||` itself gives what it gave, since the operator's top-level dispatch asks for two lists first: `x || y` for two `List[\ZZ32\]` typed `AnyList` is a `List[\ZZ32\]` on the base, on this tree and under walk, and two lists of unlike elements die as R-1430 says, on both.

## The tests

On this tree's code before the repair, `ONE_JVM=1 junit.sh red ProjectFortress/compiler_tests ...`:

    Expected failure: TypeClauseBoundMemberCall's link reports 'Can't find the owner of area among the conjuncts of AND(Object)' and its run finds no class; CondParentOverload links, its run dies with StackOverflowError; the pair LaterSupertraitConditionalParentLink and XXX passes as an expected failure
    ProjectFortress/compiler_tests/TypeClauseBoundMemberCall.fss:26:26-32:
        Can't find the owner of area among the conjuncts of AND(Object)
    . run ProjectFortress/compiler_tests/CondParentOverload
    java.lang.StackOverflowError
    Tests run: 6,  Failures: 3,  Errors: 0

After it:

- `junit.sh` over 89 `.test` files of `compiler_tests/`, those that the ruling names, every test whose program has a `where` clause, and those of a later supertrait: 'OK (121 tests)'. The two new tests pass.
- `FORTRESS_LIBRARY=one`, 19 files of `one_library_tests/`, `CondExtendInheritedMember`, the tests with a `where` clause and those that import `List`: 'OK (31 tests)'. `CondExtendInheritedMember` is unchanged: the gate's first red line.
- `tests/WhereBoundCoercionWalk` compiles against the one library and runs, exit 0. So do the other programs of step 7's list with a `where` clause, but for `TypeAliasImported`, which step 7 links, and `XXXWhereVariableObjectWalk`, the gate's second red line. The ruling does not touch that line, and the repair does not mend it: 'ClassCastException', as before.

The first expected failure was shown to work: as it stands, 'Saw expected failure'; with `One` changed to extend `Seq[\E\]` alone, for one run, 'Did not see expected failure', one failure.

## Two older defects, recorded and not repaired

- **R-1740,** the ruling's `JLater`: `compiler_tests/XXXLaterSupertraitConditionalParent`.
- **R-1741,** found here: the last row of the table without the conditional parent. Compiled, `x.cat(y)` through `trait AnyBox comprises { Box[\E\] } where [\E\]` runs `AnyBox`'s body for two values of `Box[\ZZ32\]`, on the base and on this tree, under both libraries; walk runs `Box`'s. `compiler_tests/XXXComprisesWhereDottedOverload`. By reading, the mend is to take a type's own static parameters out of the schemas inside the type, since they are in scope there. That changes how every generic type's class is compared, with or without a clause, so it is the next batch's.

## Decisions

- **`MemberOracle` beside instruction 3, not without it and not in place of it.** Leaving steps 3 and 4 out would leave the gate's red line and refuse valid programs. Step 3 for the bodies alone would leave the overflow that the ruling wants gone. What settled it: the ruling's own test, and the checker's reading.
- **At the bounds in scope, not without the quantifier** (R-1741's mend). The wider change is right by reading, but it reaches types that this repair has no reason to touch.
- **The library's difference is kept,** as instruction 6 allows, with the method named and shown right.
- No whole suite, no count and no distance: the whole gate runs next.
