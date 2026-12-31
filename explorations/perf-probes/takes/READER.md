<!-- The account of the reader of the probe `takes`, who did not build it: what was attacked, with which programs, what was found, what was mended on wip/read-takes, and what stays open. The programs are in programs/reader/. -->

# The reader's account of `takes`

Read without the worker's report, which did not exist yet: the commits, `DESIGN.md`, `rows.md` and the tests. "Base" is `d1bbbfa4ca`. "Compiled" is compiled and linked on the one library. Every program ran under walk, compiled on this branch, and compiled on the base, unless a line says otherwise. A fault that is called older shows on the base too.

## Rungs 1 and 2, and R-1764

### Mended

**A. A program that ran was refused, and a refusal became a crash.** The check that an object defines its inherited abstract methods compared domains with `self` in its place at `Any` (`1a31aa36a6`). Two bodies of one parameter that cover the abstract one through a `comprises` clause no longer did so where the methods have static parameters of their own:

    trait T   abstract k[\U\](self, x: S[\U\]): String   end        (* S comprises { A, B } *)
    object O extends T
      k[\U\](self, x: A[\U\]): String = "kA"
      k[\U\](self, x: B[\U\]): String = "kB"
    end
    walk: kA    base: kA
    this branch: The inherited abstract method k[\U\](self:T,x:S[\U\]):String from the trait T has no concrete implementation in the object O

And `z(self, xs: ZZ32...)` passed for a definition of `z(self)`, since `Any` holds every tuple. Walk and the base refuse the object. Here it compiled, and `z(O)` died with `AbstractMethodError`.

- Tests `163bb929af`: `AbstractMethodCoveredPairs`, `XXXAbstractFunctionalTwoByPair`, both seen to fail.
- Repair `163cd6891b`: a functional method is held against the bodies that take as many values, and the domains are compared beside `self`. `Signature.domainAtAnySelf` is now `domainAtOneSelf`, at `Object`.
- After it: 57 `.test` files of `compiler_tests/` and 40 of `one_library_tests/` around it are green; the two tests of R-1724 are still refused by the checker.
- Programs: `RdCover3`, `RdCover5`, `RdCover6`.

**B. R-1764 held for functional methods only where `self` is first.** `selfSecond[\T\](e: E, self, xs: T...)` died with `ClassCastException`: the method's stub looked for the closure at a type without the array. The base dies there too, `VerifyError`.

- Test `OneLibraryVarargsGenericMethod`, seen to fail; repair `58b87ac592`, one line in `CodeGen.functionalMethodWrapper`. 53 tests around it are green.
- Programs: `RdMid`, `RdNest`.

### Open, and it decides the order of landing

**C. The pairs of R-1048 are accepted now, and compiled code does not run them right everywhere.** The base refused both. The specification asks that they be accepted, so I left them, with two gated expected failures (`31eeb13acf`), each right under walk:

| Test | Call | Compiled | Cause |
|---|---|---|---|
| `XXXGenericBesideTwoObjectsWithin` | `twice(s, s)` and `twice(p)` in a generic function, `twice(a, a)` at `Any`, beside `twice(x: Circle, y: Circle)` | runs the generic one, no error | R-1310 |
| `XXXGenericBesidePairAtWiderPair` | `ident(p)` at `(Any, Any)`, beside `ident(x: (Circle, Circle))` | runs the right one, then `ClassCastException` | R-1827: `CHECKCAST` where `castTo` is wanted |

The first is a refusal that became a wrong answer without an error. The base gives the same wrong answer already for pairs that its Return Type Rule accepts (`RdDispatch2`), and the third group of `dispatch` repairs it. **So the part of rung 2 for R-1048 should not land before that group.** By `DESIGN.md`'s own measure, that no rung accepts a program that then dies, it belongs into the last commit. The second needs a repair in the runtime that no probe has taken.

### Open, older than this probe, and in no ledger row that I found

1. **The compiler stops with a bug at a generic functional method whose owner and whose overridden method's owner have different numbers of static parameters.** `object Keeper[\E\]() extends Taker` with `h[\U\](self, x: ZZ32)` defining `Taker`'s (`RdBugF`), or `object Keeper extends Taker[\ZZ32\]` (`RdBugH`): "bug! Number of args does not equal number of parameters in StaticTypeReplacer". With as many, but in another order, a valid pair is refused (`RdBugG`: "should correspond position by position"). Walk runs all three. The stack ends in `OverloadingOracle.satisfiesPositionalRule`. By reading: `SNodeUtil.alphaRenameTypeSchema` makes the parameters anew through `NodeFactory.makeStaticParam`, which drops `isLifted`, so the rule pairs the owners' parameters by position too. Not mended: with the mark kept, `E` of the object and `E` of the trait would have no relation, and pairs that pass today would be refused. The rule has to read the trait's parameters at the object's `extends` clause.
2. **Walk: a generic dotted method with a varargs parameter of its type parameter's type, at a `ZZ32` and a numeral**, stops with "bug! This should have been an environment with a Top Level": `Ob.first(n, 4)` for `first[\T\](d: T, xs: T...)` (`RdWTop4`). A top-level function runs.
3. **Walk: `f[\T\](self, x: T)` beside `f[\A, B\](self, p: (A, B))`**, called with a pair, is an "Ambiguous coercion". As top-level functions they run, and compiled both do (`RdWalkB`).
4. **An own `z(self, xs: ZZ32...)` beside an inherited `z(self)`:** compiled, `z(O)` runs the inherited one, though the own one takes no further value too and its `self` is narrower. Walk refuses the object. With two inherited `z(self)`, the varargs one also hides that they are ambiguous (`RdHide`, `RdHideM`).
5. A function expression without parameter types is accepted as the second of two values at one parameter, and refused as the first: `one(fn (y) => y, 3)` for `one[\T\](x: T)` (`RdDropFnFirst`). Walk runs it. No value is dropped (`RdDropFn3`, `RdWhole2`).

### Attacked, and held

- Too few and too many arguments at functions, dotted and functional methods and constructors: refused (`RdBad1` to `RdBad6`). The base ran three of them.
- 31 sets of calls over six families of one, two and three parameters, generic and plain, as functions, dotted methods and functional methods: compiled, each runs what walk runs (`RdOrdF`, `RdOrdM`, `RdOrdS`; walk stops in the last at point 3).
- Declarations of another component, through its api: one parameter at a pair, `Any`, varargs with none, one and two values, constructors, dotted and functional methods of a generic trait, each also from a generic function (`RdCross`, `RdLibX`).
- R-1764 inherited, overridden, behind plain parameters, with a bound, called on `self`, with elements that are pairs or functions, and from generic functions (`RdVm1`, `RdVm3`).
- Generic calls as the arguments of generic calls (`RdNest`). No parameters and `()` (`RdZero`). A tie of numerals beside a declaration of one parameter, where the choice indexes by position (`RdIdx3`).
- Rung 1 by reading: `Declared`, `atOneParameter` and the varargs loops of `OverloadingChecker` say what the triples and their two identity maps said. I found no changed verdict.

Known gaps that these programs met again, unchanged: R-339 (a call without an argument at a type parameter), R-1708 (a function over `Any` as a function of two), R-1310 among dotted methods (`RdDotted2`), R-29, R-1723. A type parameter that stands for a pair at a varargs parameter counts one value compiled and two under walk (`RdVarargsAtTuple`), on the base too.

Places that still count parameters by themselves, all with the base's answers: `DeclarationChoice.atOneType` and `numeralAttempt.open`, by which a numeral as the second value at one parameter gets another type than under walk (`RdNumeralWhole`; what a numeral becomes is R-1705 and R-1558); `STypesUtil.takesAsMany`; `CoercionOracle`'s test of a tuple.
