<!-- The reading of the overloading check for declarations with a varargs parameter, on probe/together-2 (51892dd9a1) and probe/dispatch (7859bf8b46): whether it lets an ambiguous set through, whether it refuses a valid one, whether the two branches agree; two repairs on wip/read-together-2-check with their tests; the cause of the older hole at a type parameter that stands twice; the places in the code that have to know in which two ways a varargs declaration takes its values; what stays open, with draft rows. Read on 1 January 2027. -->

# The overloading check for varargs, read

**Verdict: ready with my commits.** The check holds, but for two holes that the branches open. Both are mended on the text of `probe/together-2`:

1. A set in which a method that takes pairs meets an own method of type `Any` was accepted. One value on one object then ran two bodies, without a word. **`probe/dispatch` needs this repair too, and my commit does not merge there.**
2. An own varargs method in the place of an inherited one could widen the return type. The program died. Only `probe/together-2` has this.

"Start" is the start commit `d1bbbfa4ca`. The programs are in `programs/check/`, and the first line of each says what it asks. By the curator's word of this morning I mended only what a branch makes worse than the start commit. All else is written down under "Open", and the places for the consolidation under "The places".

## What I mended

| | program | start | `probe/dispatch` | `probe/together-2` at `51892dd9a1` | now |
|---|---|---|---|---|---|
| 1 | `H1`, `H1b`: `m(ps: (Any, String)...)` in a trait, and `m(x: Any)` in the object, with others for every other number of pairs | refused, 'Can't compile a varargs method beside another of its name with as many parameters yet' | `H1b` runs: `O Any`. The calls through the trait in `H1` are refused | `H1` prints `T (Any, String)... 1, O Any, T (Any, String)... 1`: two bodies for one pair on one object | refused, 'Invalid overloading of m' |
| 2 | `A1`: `m(x: Any, ys: ZZ32...): Shape` in the object, `m(x: Any): Circle` in the trait | refused, 'the return type of …' | refused, the same | accepted, and dies with a `ClassCastException` | refused, as on the start commit |

Both are of the kind "refused there, and now runs wrongly or dies". Walk refuses both programs at load.

| test | repair | what | does `probe/dispatch` need it? |
|---|---|---|---|
| `d211b25fe4`, `XXXOneLibraryVarargsPairBesideOwnAny` | `a6996e94e9` | `OverloadingChecker.checkOverloading`, its third `for`, which holds a declaration whose one parameter takes any tuple beside a varargs one | **yes.** The same `for` there has `(d - 1 to past).filter(_ != arityOf(p._1))`. Its text differs, so the repair has to be written there again; I have not done that |
| `d211b25fe4`, `XXXOneLibraryVarargsOwnReturnType` | `58b88bbbfd` | `OverloadingChecker.checkOverridingReturnType` | **no.** There the own method does not replace the inherited one, and the check refuses the program |

**Why 1 was missed.** At one pair, the signature of a dotted `m(ps: (Any, String)...)` has the pair's two elements as its parameters. So it seemed to differ from `m(x: Any)` in the number of parameters, and the loop over the numbers left the two out. The next loop left out the same number, because "the loop above reads it". Now it reads that number too where the sizes differ.

**Why 2 was possible.** On `probe/together-2` a method with a varargs parameter can replace an inherited one without. Its return type was compared at one further argument, where the inherited one has no call. Now it is compared at the inherited one's number of parameters.

No program that the start commit runs is refused by either repair, as far as I can see: the start commit refuses each such set, when it compiles it (1) or when it checks it (2).

## The three questions

**1. Does it still let an ambiguous set through?** After the two repairs I know one way that matters, and it is older than the probes: a type parameter that stands at two places ("Open", 1). Another old one shows only at an instance ("Open", 6).

*The argument at `past`* says that the numbers of values up to `past` stand for all numbers. I hold it for right. `past` is one more than the longest signature and the longest tuple that an expansion takes whole. From there on, the last two values of each declaration go to its varargs parameter, so a larger number only repeats the last place. A declaration that takes the values whole there has a type that holds tuples of every size. Finding 1 was not a fault of this argument. It lay in the numbers that one loop leaves to another.

**2. Does it refuse a valid program that the start commit accepts?** I found none. It refuses two kinds of valid sets, and the start commit refuses them too ("Open", 2 and 3).

**3. Do the two branches say the same?** Yes, where both have the construct. 4,000 random sets got the same verdict on both: functions and methods of every kind, with return types, and generic ones. Of 250 more, with the trait's type parameter in the parameters of their methods, 18 differ, for two reasons:

- Finding 1, which I mended here and not there: one set.
- **A `where` clause,** in all of the other 17 that I looked at. `probe/together-2` reads the clause's bound when it asks whether two declarations exclude each other, and `probe/dispatch` does not, as the start commit. So there `m(x: X, y: Object) where { X extends Shape }` beside `m(x: (Any, String), y: Shape)` is refused (`W1`), though it is valid. This has nothing to do with varargs.

## What I built on

**The worker's model** (`dispatch/trial/tuple_sets.py`). I read it and found no error in it. It has the meets of the expansions, the order by the receiver, and the two ways of one declaration. It holds sets of an object and one trait, with one generic declaration form. It has no conditions, no imports, no return types, no second trait, and no functional method beside a function. It did not show finding 1.

**So I wrote a second one,** `programs/check/rule_sets.py`, from the definitions in `basic/overloading.tex` and not from the worker's. It has functions, dotted methods through two levels of traits and through a diamond, functional methods with `self` first and second, functions beside functional methods, `where` clauses, type parameters of the trait, return types, generic declarations, also at the varargs type, and sets split over two components.

On the text with both repairs, 250 sets a seed. A "hole" is a set that is accepted though a call has no answer. "Lost" is a valid set that is refused.

| sets | seeds | accepted | refused | hole | lost |
|---|---|---|---|---|---|
| plain | 501–504 | 560 | 439 | 0 | 1, `B2` |
| with return types | 505–508 | 327 | 672 | 0 | 1, `B2` |
| half of them generic | 511–516 | 803 | 693 | 2, a type parameter at two places | 0 |
| split over two components | 521–526 | 743 | 754 | 0 | 2, see below |
| split, with return types | 531–533 | 229 | 521 | 0 | 0 |
| split and generic | 541–543 | 367 | 381 | 1, the same | 0 |

- Before the repairs, 40 seeds of plain sets and 20 with return types gave no other hole than finding 2. Finding 1 I found by reading.
- The two lost ones in the split sets are refused rightly: the api by itself lacks the third declaration, which only the importing component has.
- Under a type parameter of the trait (`where { X extends Shape }` and `X` in the parameters) the model tries ten instances. Of 46 sets that the checker refuses and the model does not, I looked at some, and there the checker was right. I have not looked at all.
- Ties, where a declaration's own two ways have no order (`Ti`), are counted apart: 4 in the table's runs.

## The older hole: a type parameter at two places

Not mended, as the coordinator said. The cause is known.

`three[\T\](x: Object, y: T, z: T)` and `three(a: Any, b: String, c: ZZ32)` exclude each other if no `T` lets them share a call. `OverloadingOracle.excludes` asks that through `TypeSchemaAnalyzer.emptyED`, and gets the two conditions "`T` does not exclude `String`" and "`T` does not exclude `ZZ32`". `Any` meets both. Then `Formula.reduceOnce` (`tSimplify`) shortens the list of such conditions with `minTypes`, which takes the **meet** of the types (`scala_src/typechecker/Formula.scala`, line 390). The meet of `String` and `ZZ32` is Bottom. So the two conditions become "`T` does not exclude Bottom", which nothing meets, and the next reduction answers False.

The meet is right for upper bounds, where the same function is used. It is wrong for the two negative lists, "does not exclude" (`ne`) and "is not above" (`nl`, line 388). There each condition stands by itself, and only a type that lies above another one of the list may go.

Before the coordinator's message I had built that as a trial: the least types of the list in the place of their meet, in both lists. It refused the three sets of `TypeParameterTwoPlacesThree`, and still accepted and ran `TypeParameterAtTwoPlacesMeet`, where a third declaration covers the meet or a bound or a box excludes. I took it out again, and have not tried it on the libraries or the gated programs.

**With varargs it needs no type parameter written twice,** since `T...` stands for several places. All three holes in my table, and the worker's 16, are this one.

| program | start | both branches |
|---|---|---|
| `B1`, no varargs | two calls with the same three values run two bodies | the same |
| `B3`, `f[\T\](x: Object, ys: T...)` beside `f(a: Any, b: String, c: ZZ32)` | `generic 2` | `generic 2` |
| **`B5`, `B3` as dotted methods** | **dies, `VerifyError`** | **`generic 2`, without a word** |

By the curator's rule `B5` counts as worse than `main`, a program that died and now runs on. It is the one such case that I know and have not mended. **Whether the trial's few lines go in for it is for the coordinator to decide.** They touch a test on which the whole overloading check rests.

## The places

These have to know that a varargs declaration takes its values in two ways, one by one or all as one tuple. My `READER-ORDER.md` counted six beside the order of the dispatch. **The overloading check is one more, and it is the largest.** So there are eight that had the fault at least once, in files under `ProjectFortress/src/com/sun/fortress/` of `probe/together-2`:

| | place | file and method | the fault it had |
|---|---|---|---|
| 1 | the order of a dispatch | `scala_src/overloading/OverloadingOracle.scala`: `before`, `beforeTogether`, `replaces` | `READER-ORDER.md`, 7 |
| 2 | the code of a call | `compiler/codegen/CodeGen.java`: `evalVarargs`, `mayFitOneByOne` | there, 1 |
| 3 | the table of a type's methods: which one replaces which | `scala_src/typechecker/Members.scala`: `replaces`, `takesAsMany` | there, 2; here, 2 |
| 4 | the arms of a generic method | `compiler/OverloadSet.java`: `ArmCalls.takesTogether` | there, 3 |
| 5 | the arms of a declaration of one parameter | `compiler/OverloadSet.java`: `ArmCalls.arms`, `oneCanBeMore` | there, 4 |
| 6 | the search for other components' declarations | `scala_src/useful/STypesUtil.scala`: `reachedOverloadings`, with `atOrBelow` and `mayMeet` | there, 5 |
| 7 | the class plan | `compiler/codegen/ClassPlan.java`: `Member.least`, `Member.meets`, `replaces`, `moreSpecific` | there, 6 |
| 8 | **the overloading check** | `scala_src/typechecker/OverloadingChecker.scala`: `checkOverloading` with its three loops and `past`; `Declared.at`, `oneByOne`, `ofOneTuple`, `spread`; `declarationsAt`, `atOneParameter`, `takesOneTuple`; `checkOverridingReturnType` | here, 1 and 2 |

Others have to know it too. In these I did not see such a fault, and I have not attacked each:

- **The static choice of a declaration:** `scala_src/typechecker/DeclarationChoice.scala`, `attempt`, `ofOneTuple`, `takesOneTuple`, `atCall`, `inVarargs`.
- **Which argument goes to which parameter:** `Functionals.asRead` (`scala_src/typechecker/impls/`), `STypesUtil.zipWithDomain`.
- **The set of a dispatch and the turns in it:** `OverloadSet.split`, `canRunFor`, `ArmCalls.turns`, `ready`. And the types of one arm: the constructor of `compiler/codegen/Arm.java`.
- **Calls at type assumptions:** `OverloadSet.membersUnderAssumptions`, which refuses the whole tuple, and `isBelow` of `CodeGen`'s `AssumedMethod`.
- **Abstract methods:** `AbstractMethodChecker.checkImplemented`. It reads the values one by one only.
- **Walk:** `OverloadedFunction.methodPairValid`, `atOneTuple`, `takesOneTuple` for the check at load, and `EvaluatorBase.wholeTuple`. Its dispatch does not know the second way (R-1723).

**For the consolidation.** The rule itself stands in one place, `scala_src/overloading/Signature.scala`: `readings(n)`, `takesTogether`, `expansionToOne`, `takesAsMany`. Places 1 and 4 ask it. Places 3, 6, 7 and 8 ask it for a part, and 6 and 7 also ask place 1. Places 2, 5, 6 (`mayMeet`), 7 (`least`) and 8 work a part of it out again, from `canHoldTuple` or `toOneParameter` and the number of elements. Place 8 has in `tupleParamSpread` a third form of its own, a dotted method's one tuple parameter read as its elements, and finding 1 came from there. A dotted method, a functional method and a function differ in whether one tuple is one value, and each place above tells them apart by itself.

## Open

Nothing here is mended. Each is as it is on the start commit, but for `B5`.

1. **A type parameter at two places** (`B1`, `B3`, `B5`), above. Quiet.
2. **A valid set is refused where a declaration's own two ways have no order** (`Ti`): an own `m(x: (Any, (Any, String)), ys: Any...)` beside an inherited `m(x: Any, y: (Any, String))`. At two values its whole tuple decides every call, but one by one it ties with the inherited one, and the check asks each pair of expansions. Place: the first loop of `checkOverloading`. Loud.
3. **A valid set of a function beside two functional methods is refused** (`B2`), where the second method is the meet. `OverloadingChecker.meetRule` looks for a third one only where both declarations have `self` at the same place (`fsp == gsp`). No varargs. Loud; walk runs it. Near R-545 and R-1446.
4. **`override` on an own varargs method** (`Ov`): `override m[\U\](x: U, ys: ZZ32...)` over `m[\U\](x: U)`, and `override p(x: Any, ys: Any...)` over `p(x: Any)`, 'has the modifier override and does not override any inherited declaration'. `override k(x: Any, ys: ZZ32...)` over `k(x: E)` is accepted. Place: `Members.replaces`. Loud.
5. **The functions of a block are held against no overloading rule** (`Lp`). The checker accepts two that tie. Quiet in the checker, but the code generator refuses every block with two functions of one name (R-1203). So it becomes a hole on the day when R-1203 is closed. No varargs.
6. **At an instance where a trait's type parameter is `Any`, two methods with `X` and `Any` at one place are the same.** No varargs. Draft 1 of `READER-LAST.md` is the same question.
7. What `READER-ORDER.md` has under "Open" stands as it is there.

## Drafts for the ledger

| gap | kind | source | program |
|---|---|---|---|
| The checker accepts two declarations that share calls and have no order, where a type parameter stands at two places, or at the values of `T...`, and the other declaration has types there that exclude each other: `p[\T\](x: Object, y: T, z: T)` beside `p(a: Any, b: String, c: ZZ32)`. `Formula.reduceOnce` keeps the meet of the types that a variable does not exclude, and the meet of two that exclude each other is Bottom. Compiled, one of the two runs without a word; walk refuses most of these sets at load. This takes the place of the worker's draft, which has no cause | implementation gap (checker) | `advanced/overloading.tex`, "Meet Rule", "Declarations with Static Parameters" | `TypeParameterTwoPlacesThree`, `B1`, `B3`, `B5`; to be accepted also after a repair: `TypeParameterAtTwoPlacesMeet` |
| The checker refuses a valid set in which a varargs declaration's expansion one by one ties with another declaration and its whole tuple decides the calls | implementation gap (checker) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | `Ti` |
| The checker refuses a function beside two functional methods of which one is the meet, `f(x: Object, y: String)` beside `f(self, y: Object)` and `f(self, y: String)`. Walk runs it | implementation gap (checker) | `advanced/overloading.tex`, "Meet Rule" | `B2` |
| The checker refuses an own varargs method with `override` in the place of a generic inherited one of one parameter, and `(x: Any, ys: Any...)` in the place of `(x: Any)` | implementation gap (checker) | `basic/overloading.tex`, the same section | `Ov` |
| R-1203, a note: the checker does not hold the functions of a block against the overloading rules | checker | `basic/functions.tex`, "Local Function Declarations" | `Lp` |

## What was run

On the build of `58b88bbbfd`, with both libraries compiled by it:

- 118 test files of `one_library_tests/` (270 runs) and 362 of `compiler_tests/` (598 runs): those with a varargs parameter in their text, and by name those about varargs, tuples, overloads, overriding, inheritance, members, return types, dispatch, conditions and `where`. All as expected.
- `OverloadingJUTest`, `SignatureJUTest`, `DeclarationChoiceJUTest`, `StaticChoiceJUTest` and `FormulaJUTest` pass.
- By hand, beyond the sets: two apis with one name on demand, by name and renamed; operators and subscripts; object expressions; abstract inherited ones. All were refused or accepted as they should be.
- I read `OverloadSet.loadDescriptor` (`fb11173340`) and `STypesUtil.providedAndOverridden` on `probe/dispatch` only, and found nothing. On `probe/together-2` other code stands in their place.

Not run: the other tests, `tests/` under walk, and anything on `probe/dispatch` with a repair of mine.
