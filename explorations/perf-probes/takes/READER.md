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
2. **Walk: an inherited generic dotted method, called with a numeral beside an argument that is none, both at a type parameter's type**, stops with "bug! This should have been an environment with a Top Level": `K.m(n, 4)` for `m[\A\](a: A, b: A)` (`Rw9`), `K.m(1, "s")` for `m[\A, B\](a: A, b: B)` (`Rw1`), `Ob.first(n, 4)` with a varargs parameter (`RdWTop4`). Two strings at `A` and `B` run (`Rw7`), and so does an own method of the object. The base stops too.
3. **Walk: `f[\T\](self, x: T)` beside `f[\A, B\](self, p: (A, B))`**, called with a pair, is an "Ambiguous coercion". As top-level functions they run, and compiled both do (`RdWalkB`).
4. **An own `z(self, xs: ZZ32...)` beside an inherited `z(self)`:** compiled, `z(O)` runs the inherited one, though the own one takes no further value too and its `self` is narrower. Walk refuses the object. With two inherited `z(self)`, the varargs one also hides that they are ambiguous (`RdHide`, `RdHideM`).
5. A function expression without parameter types is accepted as the second of two values at one parameter, and refused as the first: `one(fn (y) => y, 3)` for `one[\T\](x: T)` (`RdDropFnFirst`). Walk runs it. No value is dropped (`RdDropFn3`, `RdWhole2`).

### Attacked, and held

- Too few and too many arguments at functions, dotted and functional methods and constructors: refused (`RdBad1` to `RdBad6`). The base ran three of them.
- 172 calls over six families of declarations of one, two and three parameters, generic and plain, as functions, dotted methods and functional methods: compiled, each runs what walk runs (`RdOrdF`, `RdOrdM`, `RdOrdS`; walk stops in the last at point 3).
- Declarations of another component, through its api: one parameter at a pair, `Any`, varargs with none, one and two values, constructors, dotted and functional methods of a generic trait, each also from a generic function (`RdCross`, `RdLibX`).
- R-1764 inherited, overridden, behind plain parameters, with a bound, called on `self`, with elements that are pairs or functions, and from generic functions (`RdVm1`, `RdVm3`).
- Generic calls as the arguments of generic calls (`RdNest`). No parameters and `()` (`RdZero`). A tie of numerals beside a declaration of one parameter, where the choice indexes by position (`RdIdx3`).
- Rung 1 by reading: `Declared`, `atOneParameter` and the varargs loops of `OverloadingChecker` say what the triples and their two identity maps said. I found no changed verdict.

Known gaps that these programs met again, unchanged: R-339 (a call without an argument at a type parameter), R-1708 (a function over `Any` as a function of two), R-1310 among dotted methods (`RdDotted2`), R-29, R-1723. A type parameter that stands for a pair at a varargs parameter counts one value compiled and two under walk (`RdVarargsAtTuple`), on the base too.

Places that still count parameters by themselves, all with the base's answers: `DeclarationChoice.atOneType` and `numeralAttempt.open`, by which a numeral as the second value at one parameter gets another type than under walk (`RdNumeralWhole`; what a numeral becomes is R-1705 and R-1558); `STypesUtil.takesAsMany`; `CoercionOracle`'s test of a tuple.

## Rungs 4 and 3, and R-1544

Read at `340a046679`, merged into this branch (`0ea2d51287`), and judged before I read `REPORT.md` and `record.md`.

### Mended

**F. A method whose `where` variable has another name than the overridden one's escaped the Return Type Rule.** Rung 4 made the variable a static parameter of the compiled declaration, but the overloading rules still read it as a free name (`OverloadingChecker.boundedStaticParameters` gave `s.own`). So two declarations were compared only if both wrote the same name:

    trait Up       f(x: Tg[\n\]): String where [\nat n\] = "tag"   end
    object Ob extends Up   f(x: Tg[\k\]): ZZ32 where [\nat k\] = 3   end
    s: String = u.f(Tg[\3\](1))      (* u: Up = Ob *)
    this branch: ClassCastException      with n for k: refused, the Return Type Rule

- As two functions or two functional methods, a variable of type `String` then held `3`, without an error (`Rr9`, `Rr10`). Two duplicates reached the code generator, "Likely bug in static analysis" (`Rr2`, `Rr11`). A variable in another position than the override's static parameter died with `NumberFormatException` (`RwOrd`, `RwOrd3`, `RwOver`).
- The base refused each such call, or died at it (`RwOrd3`). So these are new with rungs 4 and 3.
- Test `61b8fee5e6`: `XXXWhereVariableOverloadRules`, seen to fail, and `WhereVariableOverloads`, what stays valid. Repair `0f9d51bbc0`: `s.ownAndVariables`.
- After it, green: 98 tests of `compiler_tests/` (`*Where*`, `*Override*`, `*OwnStatic*`) and 46 of `one_library_tests/`.

**G. Walk refused valid pairs of dotted methods where a `where` clause bounds the lone type parameter.** `m[\U\](x: U): String where {U extends Tt}` beside `m(a: ZZ32, b: ZZ32): ZZ32` has no instance in common, as with the bound written at `U`. `atOneTuple` did not ask the clause (`Rp39`, `Rp40`, `Rp43`). The base's walk, the checker, and walk itself for two functions accept them.

- Test `ff119b6baf`, `tests/ReturnRuleDottedWhereBound`, seen to fail. Repair `f606e50239`, in `OverloadedFunction`: `withinWhere` reads a generic method too, at `getEvalEnv`, since a trait's member environment encloses no scope (`Rt1`, `Rt3`).
- After it, green under walk: 90 tests of `tests/` on methods, `where` clauses and the Return Type Rule, and 109 on coercions, varargs and numerals.

### Open

**H. R-1544's check refuses one valid pair, which ran on both paths.** `r[\U\](x: U): U` beside `r[\A extends Object, B extends Object\](a: A, b: B): (A, B)` (`Rq22`). For arguments of types `X` and `Y`, the second returns `(X, Y)`, which is below every `U` that holds them, so the rule holds (`advanced/overloading.tex`, "Declarations with Static Parameters"). `OverloadingOracle.returnTypeRuleHolds` leaves `U` open and cannot show `(A, B)` below it. The checker always refused the two functions (`Rq22f`), so methods have come down to the functions' limit. Walk runs it.

- Expected failure `410b9d57db`, `XXXDottedReturnsItsOwnTuple`. No file of the libraries or the gated folders has such a pair.
- Not built: read `U`, where it is one whole parameter and stands only covariantly in the result, as the tuple of fresh parameters below the other's parameter types. That would accept the two functions as well, and they answer wrongly in a generic caller until `dispatch`'s third group (R-1310). So it belongs with the last commit.

**I. The two paths differ on `m[\U\](x: U): Bx[\U\]` beside `m[\A, B\](a: A, b: B): Bx[\(A, B)\]`** (`Rq03`, `Rp03`, `Rp04`). The checker now refuses it, rightly: at `U = Any` the results are unrelated. Walk loads and runs it, as it does functions (R-1515). Walk also loads the pairs `Rp07`, `Rp08`, `Rp35`, `Rp42`, which the checker refused before too, and those with a varargs parameter (`Rp30`, `Rp32`), which `record.md` drafts.

### The five gated programs that R-1544's commit changes

Each still asks what it asked. Their declarations load side by side, and only the bound `Object` was added to the lone parameter. I searched every `.fss` and `.fsi` for further pairs that the rule refuses now, and found none.

### Attacked, and held

- `where` variables with the name of the trait's or the caller's parameters (`RwA`); in closures, loops, recursion and `typecase` (`RwB`); in parameter types of overloaded, abstract and overriding declarations, and as a value (`RwC`); in operators, with conditions, varargs and written static arguments (`RwD`); from another component through its api, overridden there in both forms (`RwLib`, `RwUse`).
- Conditions of coercions at functions, varargs, tuples, methods, operators and assignments, each as under walk (`RcA`, `RcC`); an ambiguity, refused on both paths (`RcB`); aliases in `where` clauses (`RcD`); opened sizes (`RcE`); sizes through bounds (`RcF`).
- 24 further pairs for R-1544 have one verdict on both paths (`Rp01` to `Rp41b`, without those named above).

### Older than this probe, and in no ledger row that I found

6. **Compiled, an override with another number of static parameters of its own dies at the call through the trait**, `NoClassDefFoundError … wrong name`: `override f[\U extends Object\](u: U)` over `f[\nat n, U extends X[\n\]\](u: U)` (`Ro3`), or over one with a `where` variable (`Ro4`). Walk refuses `Ro3` at load.
7. **The paths differ on `override h[\U extends Object\](u: U)` over `h[\U\](u: U) where {U extends Pl}`:** compiled, `t.h(O1)` runs the override, `S`; walk runs the overridden one, `T` (`Ro2`).
8. A `where` size variable cannot be written as a static argument in the body either, "n is undefined" (`RwT3`, both paths). `record.md`'s draft speaks only of a value.

## `REPORT.md` and `record.md`, held against the code

At `2b124a2c77`. What I ran agrees with the rows, except here:

| Entry | What the code does |
|---|---|
| R-1764, ends | Only for dotted methods, and for functional ones with `self` first. The rest needs `58b87ac592`. |
| R-1776, ends | As built it refused valid objects and let `z(self, xs...)` define `z(self)`. It needs `163cd6891b`. |
| R-1048, ends | The checker accepts the pairs. Compiled, they answer wrongly in a generic caller, or die (C). The row should stay open until `dispatch`'s third group, or name the two tests of `31eeb13acf`. |
| R-1544, ends | It needs `f606e50239`. The row and the report name neither H nor I. |
| R-1370, ends | For a function. An operator at an opened size is still refused, as the third draft says. |
| New fact on `where` variables; F-250 | True of the overloading rules only with `0f9d51bbc0`. |
| F-435, and the sentence for `interpreter.md` | "With the bound `Object`" holds for a bound in the `where` clause only with `f606e50239`. |
| F-297 | It does not name R-1732. Only F-612 does. |
| Draft on walk's "Top Level" | Two static parameters are not the cause: `Rw7` has two and runs, `Rw9` has one and stops. The cause to name is in point 2 above. |

**Ten facts keep a sentence that these rungs make false, and `record.md` does not list them:** F-278 (R-805), F-174 (R-1048), F-636 and F-669 (R-1764), F-181 (R-867), F-547 (R-1752, R-1753), F-62 (R-831), F-270 and F-456 (R-1370), F-128 (R-513).

Run by me and right: the seven programs behind the drafts give the outputs that the drafts state; R-1096, no crash, and 14, 38, 65, 13 and 24 errors; R-868 and R-1220, "Missing type"; R-1723; the first half of R-1331; the pieces that go are gone.

`REPORT.md` calls the method `domainAtAnySelf`; it is `domainAtOneSelf` since `163cd6891b`.

**The merge with `members`** (`2952e78c6f`, by `git merge-tree`, not built): `boundedStaticParameters` merges by itself and keeps repair F. `AbstractMethodChecker` conflicts exactly where repair A stands, and the report says that `members`' version replaces it. Whoever merges has to run `AbstractMethodCoveredPairs`, `XXXAbstractFunctionalTwoByPair` and `XXXWhereVariableOverloadRules` on the result.

## Drafts for the ledger

- the checker refuses `r[\U\](x: U): U` beside `r[\A extends Object, B extends Object\](a: A, b: B): (A, B)`, a valid pair, as dotted methods and as functions; walk runs it | implementation gap (checker) | `advanced/overloading.tex`, "Declarations with Static Parameters" | `compiler_tests/XXXDottedReturnsItsOwnTuple.test` | siblings: R-1544, R-1310.
- point 6 | implementation gap (codegen) | `programs/reader/Ro3.fss`, `Ro4.fss` | siblings: R-1230, R-867.
- point 7 | the paths differ; which one is right I did not settle | `programs/reader/Ro2.fss`.
- R-1515 gains: so do two generic dotted methods, `programs/reader/Rq03.fss`, which the checker refuses since R-1544's commit.
- points 1, 3, 4 and 5 of the first part, with their programs.

## Verdicts

| Rung | Verdict | Needs |
|---|---|---|
| 1, the gathering | ready | nothing |
| R-1764 | ready with `c923c49223`, `58b87ac592` | nothing |
| 2, how many values | ready with `163bb929af`, `163cd6891b`, but for its part on R-1048, which waits for `dispatch`'s third group | rung 1 |
| 4, `where` variables | ready with `61b8fee5e6`, `0f9d51bbc0`, not without | rungs 1 and 2 as it stands |
| 3, conditions | ready with the same two | rung 4 |
| R-1544 | ready with `ff119b6baf`, `f606e50239`, `410b9d57db`; it costs the pair H | rungs 1 and 2 |

Rungs 4 and 3 should land together: I ran the repair of F and its tests only on both. I built no rung by itself; the last column is from the code and from `REPORT.md`. No whole suite and no gate ran on this branch.
