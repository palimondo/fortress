<!-- The reading of what came last on probe/together-2: the two places that a varargs declaration has in a dispatch, the last repairs of dispatch, and the two last merges. Each finding with its program and output, the repairs on wip/read-together-2-order with their tests, whether the order is one order, a comparison of random overload sets with the specification, the cost, what stays open, drafts of ledger rows, and the verdict. Read at 417dc979cb, 1 January 2027. -->

# `probe/together-2`, the order of a dispatch with varargs, read

**Verdict: ready with my commits.** Without them, six kinds of programs run a wrong declaration, or take a wrong number of values, without a word (findings 1 to 6), and three stop or die (7 to 9). What changes for a batch:

- **The choice of a varargs declaration at one tuple (`093f4a2720` and what stands on it) must not land without `9ebc5f54ef`.** Before that choice, the calls of finding 1 were refused. After it they run with the wrong number of values.
- **R-1308 is closed for every way of taking the values only with `93cc09a6fc`** (finding 5). `dispatch` lists the row as closed.
- **`f1cc3f3859` makes the checker refuse what it accepted on `takes` and here:** an own `m(x: Any)` beside an inherited `m(x: Any, ys: Any...)`. The start commit and walk refuse it too (finding 2, `Va1`). Where the inherited one is abstract (`Ab2`), walk refuses the object and the start commit runs it, `O, O, O, O, O`, so there the repair takes a program that ran.
- The other commits go with `d8745c59a7`, which they mend.

My branch merges with `wip/read-together-2-last` (`78191dc19b`) and with `probe/together-2` (`aba9dbe556`) without a conflict. I have not built them together.

"Start" is `d1bbbfa4ca`. "Compiled" is linked and run on the one library. The programs are in `programs/order/`, and the first line of each says what it asks.

## By weight

Findings 1 to 6 are quiet, a wrong answer and no message, but for the second program of 2. Findings 7 to 9 are loud.

| | what | seen at `417dc979cb` | state |
|---|---|---|---|
| 1 | The checker finds that a call's values fit a varargs declaration only as one tuple. When they are evaluated they fit it one by one. The call kept the tuple. | `Own`: `k(Red, a)` for `k(x: Any, ys: ZZ32...)` and `a: Any = 3` gives `0` values for `ys`, and `k(p)` for the same pair held at `Any` gives `1` | mended, `9ebc5f54ef` |
| 2 | An own `m(x: Any)` was taken for the same as an inherited `m(x: Any, ys: Any...)`, since an `Any` holds every tuple. So the overloading rules were not asked, and the two paths into the object differ. | `Va1`: `h.m(3, 4)` gives `H` and `O.m(3, 4)` gives `O`. `Ab2`, with the inherited one abstract: `AbstractMethodError` | refused now, `f1cc3f3859` |
| 3 | A generic dotted varargs method had no place for all values as one tuple. The dispatch asked its closure, which takes `self` beside the values. | `Gw`: `h.m("a", "b")` runs the trait's `m(x: Any)`, `O.m("a", "b")` the object's own | mended, `11f6f529ea` |
| 4 | An own `m(x: Any)` beside an inherited varargs one, in a set that is valid, took one value alone in the dispatch. | `Ca1`: `h.m(s, s)` gives `H 0`, `O.m(s, s)` gives `O Any` | mended, `e957f7f3fb` |
| 5 | A call of an own varargs declaration did not reach an imported one that is more specific where the own one takes all as one tuple. | `Oa`: `g(p)` and `k(p)`, for a pair held at `Any`, run the own ones beside the imported `g(x: (Any, String))` and `k(x: Any, y: String)`. On the start commit too. | mended, `93cc09a6fc` |
| 6 | The `()` at methods: an own `u()` beside `u(x: Any, ys: Red...)`, and `(x: Any, ys: Any...)` beside an inherited `(x: Any)`. | `Vp`: `O.u(a)` for `a: Any = ()` gives `Any, Red... 0`, walk `()` | mended, `519add2fe2`, `d67ae4d536` |
| 7 | The order of three declarations could be a circle, and the compile stopped on a program that the checker accepts. | `Cyc`: 'Likely bug in static analysis, apparently malformed overload set not rejected' | mended, `9b317e9715` |
| 8 | An operator that a trait declares with a varargs parameter and with two. The dispatch of the infix one called itself. | `Mf`: `StackOverflowError`. The start commit refuses the program. | mended, `9525c11ad9` |
| 9 | The value `()` handed to a varargs declaration that takes at least one value. The one declaration stood twice among those that the call names. | `Vg`: `k(v)` for `v: ()`, `NoSuchMethodError` | mended, `0119f72513` |

**1 to 6 have one cause.** The order of the dispatch knows that a varargs declaration takes its values in two ways. Six other places that have to know it did not: the code of a call, the table of a type's methods, the arms of a generic method, the arms of a declaration of one parameter, the search for other components' declarations, and the class plan.

**For finding 2 there were two ways,** and I took the refusal. The other would let the own one replace the inherited one, as `override` does. But a varargs declaration is to be read "as though it were (possibly infinitely) many declarations" (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"). So `m(x: Any)` has the parameters of the first of them alone, and beside the one of two parameters neither is more specific. With `override` the own one still takes every call (`Vo1`).

## The commits

Each test failed before its repair, as its message says.

| test | repair | what |
|---|---|---|
| `335ef76a3c`, `OneLibraryVarargsTakesTuple` | `9ebc5f54ef` | `CodeGen.evalVarargs` asks the values at the run, as it does for a pair held at `Any`. Where the static types exclude the parameters' types, it asks nothing. |
| the same | `11f6f529ea` | `OverloadSet.ArmCalls.takesTogether` asks the declaration and not its closure. |
| `ac0c50b602`, `OneLibraryVarargsNoOrder` | `9b317e9715`, `6d930ebed0` | `OverloadingOracle.before`, and the count in `OverloadSet.split` ("Is it one order?"). The second commit asks the count's question only of members with two ways. |
| `1a3fed9ef9`, `OneLibraryVarargsVoid` | `0119f72513`, `519add2fe2` | `DeclarationChoice.attempt`; `ClassPlan.Member.least` |
| `9564d57896`, the same test | `d67ae4d536` | `Signature.takesTogether`: `(x: Any, ys: Any...)` takes `()` as one tuple and not one by one. |
| `03159e570f`, `OneLibraryVarargsOperatorMethod` | `9525c11ad9` | `CodeGen.dispatched` groups by the name as the class plan does, without the fixity. |
| `20f0f9e330`, `OneLibraryVarargsBetweenImported` | `93cc09a6fc` | `STypesUtil.reachedOverloadings`, `mayMeet` |
| `3ebf4cb17e`, `XXXOneLibraryVarargsOneTupleRules` | `f1cc3f3859` | `Members.replaces` |
| `a96517552a`, `OneLibraryVarargsBelowOwnAny` | `e957f7f3fb` | `OverloadSet.ArmCalls.arms` |

## Is it one order?

Not as it stood, and now it is. `before(f, g)` compared the two one by one. Where that gave no order, it took the first order that any two of their ways gave. In `Cyc`, with `RedC` below `Color`:

- `f((Any, Any), ZZ32...)` is before `f(Any, RedC...)`, at one value.
- `f(Any, RedC...)` is before `f(Any, Color)`, at two values.
- These two values have no order one by one between `f(Any, Color)` and the first. So it was asked of the first's whole tuple, and `f(Any, Color)` came before that. The circle was closed.

Now an edge stands for one of two things only:

1. **f is the more specific one by one,** at some number of values. Suppose that such edges make a circle, and take the one that stands at the smallest number of values. Up to that number, the types of each declaration in the circle lie below those of the next one, so all are equal. But this edge is strict. Between two that are equal at every number, the one without varargs comes first, or the one with more plain parameters. Into a declaration without varargs such an edge never leads, so the argument holds with the smallest number among the strict edges.
2. **The two have no order one by one, and f's whole tuple lies strictly below g's parameters one by one,** as `(p: (String, ZZ32), ys: Red...)` below `(a: Object, b: Any)`. Then f's first parameter is a tuple, and its first element lies below g's first parameter. So each such edge leaves one level of tuples behind. No edge of either kind wins one back, since a type above another has no deeper tuples.

That is an argument and not a proof, and it is about declarations without static parameters. `programs/order/circles.py` holds a model of `before` against random sets of three to five of those: as it was, 5 of 300,000 sets hold a circle, and now none of 1,000,000, the same 300,000 among them. For generic declarations I have only the comparison below, which met no circle after the repair.

The edge that is left out is "f lies below g's whole tuple". The sort does not need it: g's turn for the one tuple is put in later, after each declaration that precedes it there (`turns`, `ready`, by `beforeTogether`).

The set of a dispatch method is a different question from its order. A member that comes between the two ways of another has to be in the set of that other, though no edge says so. So `split` counts it without an edge.

**The other questions of the brief:**

- *Does each dispatch method reach the right arm?* For functions and functional methods it did, but for findings 1 and 5. For dotted methods it did not: 3, 4, 6, 8. It does now for everything that I tried, with one exception, which stands under "Open" (R-538).
- *Does a name without varargs pay for anything?* No. The class files of `FortressLibrary`, `FortressBuiltin` and `List` are byte for byte the same before `d8745c59a7`, at `417dc979cb`, and after my last commit: 1666, 124 and 93 classes. At compile time a set of several declarations pays one question for each member, whether it has two ways.

## Random sets against the specification

`programs/order/order_sets.py` writes a program with 24 names of two to four declarations each, and the answer to each call, worked out from the definitions in `basic/overloading.tex` and not by walk. `compare.py` runs it. The sets hold functions, dotted methods of two traits and an object one below the other, and functional methods with `self` first and second, some of them generic. The calls have one to three values, or none, held at their own types, at `Any`, at a trait, as one pair, and in a generic function. With `SPLIT=1` an imported component holds the types, the traits and half of the functions.

- After the last repair: 18 programs, 5565 calls, 7 wrong. All seven are the one exception under "Open".
- Four of these programs on the build of `417dc979cb`: 401 has 24 wrong calls and 408 has 15, then both die of finding 9. 403 dies of finding 6, 'Overloading instanceof match failure'. 405, which holds functional methods alone, is right.
- Findings 4, 5 and the second half of 6 came out of this comparison.
- It does not hold conditional members, operators, constructors, local functions or type assumptions. Those I tried by hand: `Ma`, `Ml`, `Mf`, `As`.

## The repairs of `dispatch` and the merges

- **`e152219521..102a79894f`.** Held: a pair held at `Any` is two values, and one value under `asif Any` and beside `self`; nested pairs; a tuple put together from values that are tuples. Nothing wrong but what stands above.
- **`097a478fa5`.** Both sides are there: every arm goes in by `add`, the one of the whole tuple too.
- **`d301bf167c`.** Both sides are there. The descriptors of the assumed types and the list of the values would lie in the same locals, but no method has both: `membersUnderAssumptions` gives no set where a type is tested and a member does not take the values one by one.
- **`6255c4652c` and `417dc979cb`.** `OverloadingOracle.replaces` is the right question there. It asks `before` and `beforeTogether`, so what I took out of `before` it still gets from the other. A call at an assumed receiver that a varargs method can answer in another's place is refused with its message (`As` holds those that are not refused).

## What was run

On the build of `e957f7f3fb`: 117 test files of `one_library_tests/` (272 runs) and 271 of `compiler_tests/` (440 runs), by name those about varargs, overloads, dispatch, overriding, inherited and dotted methods and operators, and of the one library also those about tuples, conditional methods, other components and `asif`. All as expected. `OverloadingJUTest`, `SignatureJUTest`, `StaticChoiceJUTest`, `DeclarationChoiceJUTest` and `CompiledNameJUTest` pass. Not run: the other tests, and `tests/` under walk. No class under `interpreter/` names a class that I changed.

## Open

1. **A generic varargs declaration that the static call chose keeps the instance of the whole tuple** (`Ge`). `two(a: Any, b: Any): String = k(a, b)` for `k[\T\](x: T, ys: ZZ32...)` gives `0` for a string and a 3, and the same pair held at `Any` gives `1`. Walk gives `1` for both. The checker puts `T` at `(Any, Any)`, and at that instance the two values do not fit one by one. That the static call's instance stays is R-538, which a dispatch does not do any more and a direct call still does. Quiet. I did not build it, since the instance of a direct call is R-538's question and not one of varargs.
2. **An operator between two operands does not reach a declaration with a varargs parameter** (`Mh`). `s BAZ 3` runs `opr BAZ(a: Any, b: Any)` beside the more specific `opr BAZ(x: Any, ys: ZZ32...)`, quietly, and alone that one is 'not defined' (`Mi`). On the start commit too. Walk runs the right one beside the other, and does not find it alone. A draft below.
3. **A varargs function as a value of a function type without varargs dies when it is called** (`Mj`, `Mk`), loudly, on the start commit too. A draft below.
4. **Two inherited generic methods, one of one parameter and one of two, die at a pair** (`Go`), without varargs, loudly, on the start commit too. A draft below.
5. **Known, met again:** a generic function called at `()` dies (R-339). A dispatched call in which some arguments are type assumptions and others are not is refused.
6. **Walk** stops at `alone()` for `alone(x: Any, ys: ZZ32...)`, 'The number of parameters (2) does not match with the number of arguments (0)': the `()` as the one value of R-1723.

## Drafts for the ledger

| # | gap | kind | source | program |
|---|---|---|---|---|
| R-538, a note | with a varargs parameter the instance also decides how many values the declaration takes: `k[\T\](x: T, ys: ZZ32...)` at two values of type `Any`, a string and a 3, takes them as one pair | codegen | `basic/overloading.tex`, "Overloading Resolution" | `Ge` |
| new | on both paths an operator applied to two operands does not find a declaration with a varargs parameter: `s BUZ 3` for `opr BUZ(x: Any, ys: ZZ32...)` is 'Operator BUZ is not defined'. Beside an `opr BUZ(a: Any, b: Any)`, compiled, that one runs though it is less specific; walk runs the right one | checker, and walk | `advanced/operator-definitions.tex`, "Infix Operator Declarations": "The compiler considers all infix and multifix operator declarations for that operator"; the chapter's note says that multifix operators are not yet supported | `Mh`, `Mi` |
| new | compiled, a function with a varargs parameter as a value of a function type without one dies at its call, `ClassCastException`: `f(x: Any, ys: ZZ32...)` handed to `k: (String, ZZ32) -> String` (`Mj`), and to `k: Any -> String` (`Mk`). Walk runs the first and refuses the second | codegen | `basic/functions.tex`, "Function Applications" | `Mj`, `Mk` |
| new | compiled, a call at a pair of two inherited generic methods, `k[\T\](x: T)` beside `k[\T extends Red\](x: T, y: ZZ32)`, dies, `ClassCastException` | codegen | `basic/overloading.tex`, "Overloading Resolution" | `Go` |
