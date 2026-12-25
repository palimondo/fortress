# The skeptic on rung U, results at their declared types

Judged: `9b6d850453`. Verdict: **approved**, with three repairs, one new row and one line for the gather.

## What I attacked

Some forty programs of my own, each under walk and compiled on the prelude, on the rung's build and on the old code
(`old-fortress.sh`), and 24 of them on the one library too. What each asks, and what it gave on the worker's commit; SkInherit,
SkMore1, SkApi and SkSize first ran after the repairs:

| construct | programs | worker's commit | old code |
|---|---|---|---|
| a method, a getter, a field and a trait's default that a subtype declares with a narrower arrow or tuple result, called at the supertype | SkOverrideMethod, SkOverrideDefault, SkFieldGetter, SkGetterOverride | pass | pass: the bridge casts |
| overloads whose arms come from two supertraits, dotted and functional, in both orders of the `extends` clause | SkInherit | pass | IncompatibleClassChangeError |
| generic overloads whose static parameters have other names than the chosen one's; a plain one beside a generic one | SkOverGeneric | pass | pass |
| overloaded methods of a generic object and of an object at one instance of its trait | SkOverGenMethod | pass | IncompatibleClassChangeError |
| `self` in a pair, in a self-typed trait and in one that comprises objects | SkGenSelf, SkComprised | pass | pass |
| `case`, `elif`, nested `if`, a pair in a pair, triples | SkCase | pass | dies |
| functions out of an `if`, a function of two parameters and of none, a function that gives a pair | SkJoinArrow | pass | dies |
| a type alias, a subscript, a size parameter, recursion, a loop that assigns such a result 20 times, functions of functions, top-level variables | SkMore1 | pass | dies |
| results that take their type from the api, across two components | SkApi | pass | stops |
| an arm that throws beside a pair or a function | SkBot3 | pass | dies |
| calls of such functions in arguments that fork | SkFork2 | pass | stops |
| a variable and a field of a tuple type assigned a narrower one | SkTupleAssign | pass | pass |
| the coercion of a union at an argument, an assignment, a field, a method's argument, a function expression; from a user's traits, a tuple, a type parameter, numerals, a size | SkUnionPlaces, SkUserCoerce, SkUnionTuple, SkNumeralUnion, SkSize | pass | stops; SkSize not run |
| the same, a `typecase` in a clause of another, and in a tuple | SkNest | **the compile stops** | the same |
| the same, beside a clause that throws or exits | SkThrArm, SkThrArm2, SkThrArm3, SkUnionB | **the compile stops** | stops, another way |
| an `if` of pairs with one numeral | SkNumTup1, 2, 3 | **dies** | runs in one place, dies in the others |
| a throw of a type parameter's value, a `typecase`, a `label` | SkThr1, SkThr2, SkThr3 | pass, pass, **VerifyError** | VerifyError, pass, VerifyError |
| a throw in a tuple; a clause's name of an intersection type in a tuple | SkBot1; SkInt1 to 4, SkIntArm | dies | the same: R-1707 (rung V's), R-559 |

Where both paths ran, they printed the same lines. Walk stops at four: SkUserCoerce, SkUnionTuple and SkUnionB do not run to their end there, since it does not
convert a user's type at a declared result (R-387), and it refuses SkOverGeneric at load (NEW-U-3, below).

## The repairs

1. **`400483e158`, a throw of a label's, a try's or an atomic expression's value.** `forThrow` evaluated the value over the
   unfinished `FException` on the operand stack, which the handler of such a block clears: 'VerifyError: ... Current frame's
   stack size doesn't match stackmap'. The section names the place and the rule, that the subexpression need only have a
   subtype of Exception. The value now comes first, as in the code of a forbidden exception. Test: `ThrowTraitValue`, five cases.
2. **`494959d476`, the coercion of a union.** A `typecase` as a clause of another, and one as an element of a tuple at declared
   types: 'MatchError: UnionCoercionInvocation' in `SExprUtil.copyCoercion`, which had no case for it. A clause that throws
   beside clauses that convert: 'subtypeCompareTo(class ...BottomType class ...BottomType) is not implemented!', at the name
   that the rung's own form binds. It is R-1711's claim at a program that anyone writes,
   `typecase x of s: String => k; b: Boolean => w; else => throw ... end`. The union's constituents are now taken flat, without
   Bottom. Settled by `typecase.tex`, "Typecase Expressions", and "Special Types" of `types-vals-vars.tex`. Test:
   `TypecaseClauseCoercedCompiled`, ten cases.
3. **`dc34c8e0d8`, a regression of the rung.** For `any(x: Any)`, `any(if k = 2 then (Disc, 1) else (s, 1) end)` printed `disc1`
   on the old code and died on the worker's: 'ClassCastException: class ...ZZ32 cannot be cast to class ...NaturalNumeral'. The
   type of that `if` is `(Shape, NaturalNumeral[\1,10,1\])`, and no value has the class of a numeral's type. `needsCastTo` now says
   no there. Test: `TupleBranchesWiderElement`, two cases.

The failing run, on the worker's code:

    Expected failure: TypecaseClauseCoercedCompiled's link stops, 'MatchError: UnionCoercionInvocation'; TupleBranchesWiderElement dies with ClassCastException at NaturalNumeral, ThrowTraitValue with VerifyError as its class loads
    scala.MatchError: UnionCoercionInvocation at ProjectFortress/compiler_tests/TypecaseClauseCoercedCompiled.fss:39.54
    Exception in thread "main" java.lang.VerifyError: Instruction type does not match stack map
    Tests run: 6,  Failures: 5,  Errors: 0

`TupleBranchesWiderElement` stopped there at a mistake of mine, a helper named `at`, which is a reserved word. Mended, it failed
as expected: 'Caused by: java.lang.ClassCastException: class fortress.CompilerBuiltin$ZZ32 cannot be cast to class
fortress.CompilerBuiltin$NaturalNumeral...', `Tests run: 2,  Failures: 1`. The clause that throws was seen failing by its own program,
SkThrArm, since the MatchError hides it in the test.

The passing run, after the last edit of code: the rung's six tests, its two new expected failures and
`XXXNumeralTupleJoinAtTypeParameter`: `Tests run: 15,  Failures: 1`, the last one, which rung T has made a plain test. The tests whose
program holds a `throw`, a `label` or an `exit`: `compiler_tests` `OK (71 tests)`, `library_tests` `OK (18 tests)`, `one_library_tests`
`OK (29 tests)`. The seven of my programs that had failed for these causes pass on both libraries where I ran both.

## The questions

- **Is it right?** With the repairs, yes: the table above.
- **Did the test come first?** Yes. The transcript has the line `Expected failure:` and the failing `junit.sh u1` before the first
  edit of code, and the seven failures on the old code later; the passing run `u4` is after the last edit.
- **Do the tests say what the specification says?** Yes. I opened each cited line; they hold what the report quotes.
- **Is it where it belongs, and complete?** One function decides the cast at every place. The bridges of overridden methods cast
  already. The clauses of a `typecase` are left, since the section forbids `forTypecase` (NEW-U-1). `(a: Shape, n: ZZ32) = typecase ...`
  stops as NEW-U-1's row says.
- **Is it the smallest change, and does it slow anything?** Yes. The one cast in a loop of the library, in
  `RelationalPredicateCondition.cond`, is what correctness asks. The two JVM names are compared when a program is compiled only.
- **Has a loud failure become a quiet value?** No. The `else` of a union's coercion casts its value, so a value of no
  constituent raises. A union with a numeral's own type, as an `if` of `(Disc, 1)` and `(Sq, 1)` at a parameter `(Shape, ZZ32)`, stopped
  the compile and now dies at its run, until rung T's checker gives those numerals a type.
- **Is the record true?** With my corrections: the line numbers, the two repairs in F-640 and the new entry, NEW-U-2's second half.
- **Numbers.** The rung changes no checker. The points' tables are those of the worker's last commit of code, `e17ff3ab68`.

## A defect outside the rung

Walk refuses at load a valid pair of generic declarations whose results are function types that name the type parameter: NEW-U-3,
`tests/XXXReturnRuleArrowOfParameterWalk.fss`. `harness-one.sh` says 'OK Saw expected exception'; with `Object` in the results for one run,
'Missing expected failure', red.

## For the gather

I compiled rung T's `Functionals.scala` and `Misc.scala`, at `1b96e80a37`, against this branch's classes, and ran programs with the two together.

1. **One line of T's checker ends NEW-U-2.** `Functionals.oneType`, which exists on T's branch alone, asks that all types be one:
   `types.headOption.filter(t => types.forall(sameType(_, t)))`. With

       /** The one of the types that holds them all; None where none does. */
       private def oneType(types: List[Type]): Option[Type] = types.find(t => types.forall(isSubtype(_, t)))

   `XXXTupleBranchesWiderBesideNumeral` prints PASS on both libraries, and so does `programs/PairSameNumeralHeld.fss`; T's three compiled tests
   and its one-library test still print PASS, and so do `TupleBranchesWiderElement` and `TypecaseClauseCoercedCompiled`. Settled by `if.tex`, "If
   Expressions": the union of `(Disc, ZZ32)` and `(Shape, ZZ32)` is the second. It needs this rung's cast of each arm, so neither branch
   can hold it alone. Then the test becomes plain, and NEW-U-2 closes. Without the line, both stay as the record has them.
2. **`programs/PairsOfNumeralsDeclared.fss`** (U, T): here it dies with ClassCastException; with T's checker it prints `disc1`, `sq2`, `1234`,
   `1233000000000`, `PASS`.
3. **`programs/ThrowInPairOfBranch.fss`** (U, V): here 'subtypeCompareTo(... BottomType ...) is not implemented!', R-1707; with V's `NodeComparator` it
   has to print `sq` and `PASS`.
4. **`XXXNumeralTupleJoinAtTypeParameter`** reads red on this branch alone, as the report says; with T's checker its program prints PASS.

`git merge-tree` of this branch with each of the twelve others, as they stood, names no conflict.
