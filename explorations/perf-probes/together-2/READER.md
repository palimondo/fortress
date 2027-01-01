<!-- The reading of probe/together-2, where the probes takes, members and dispatch stand together: what its maker could not see, with the program and the output for each finding, the repairs on wip/read-together-2 with their tests, what was attacked and held, the cost counted, what stays open, drafts of ledger rows, and the verdict. Read at 29792204f1, 8525138d31 and a6813556da, 31 December 2026. -->

# `probe/together-2`, read

**Verdict: ready with my commits.** Where each repair belongs in a batch:

- `26b3192a7e` with the last commits of `takes`, and not after them. Without it the checker lets through two kinds of pairs that break the Return Type Rule. One of them dies at the call, and the other gives a number where the program declares a `String`, without an error.
- `3afdeff9a0` with the third group of `dispatch`, whose `RTHelpers.tuple` it mends.
- `308b5c1e3b` with any of them. The fault is older than the probes, and no ledger row has it.

Each comes with its test, the commit before it in the table below.

**R-1048's part can land, together with `26b3192a7e`.** I found no call of its pairs that runs a wrong body ("What I attacked", 1). What was wrong beside it was not the pair of R-1048, but the same generic declaration with a varargs parameter.

"Base" is `d1bbbfa4ca`. "Compiled" is linked and run on the one library. The programs are in `programs/reader/`, and the first line of each says what it asks. The programs that run ran under walk too; for those about the overloading rules I read the checker alone. The account goes by `a6813556da`, and every program was run again there, compiled.

## By weight

| | what | seen | state |
|---|---|---|---|
| 1 | A method that takes an `Index` beside one of two numbers with another result. The checker takes a tuple of numbers at an `Index` now (`takes`, R-805), but it did not hold the two methods against each other. A call held at `Index` then gives a number for a `String`. | `TpIndexRun`: `heldAt((n, n))`, declared `String`, prints `3`. Walk refuses the pair at load. | mended, `26b3192a7e` |
| 2 | `first[\T\](xs: T...): T` beside `first(a: ZZ32, b: ZZ32): (ZZ32, ZZ32)`. The base refuses the pair, rightly: at two values the generic one returns a `ZZ32`. The branch accepted it. | `TpGenericReturns`: `ClassCastException` at a call in a generic function | mended, `26b3192a7e` |
| 3 | A valid set that the base accepts was refused: the meet of two declarations is declared by a varargs one, where that takes the values as one tuple. | `TpRules`, `TpRulesM`: 'Invalid overloading' for `metByVarargs`, in the test below | mended, `26b3192a7e` |
| 4 | A dispatch that puts a call's values together as one tuple died where one of the values is a tuple or a function itself. | `TpNested`, `TpArms`, `TpMet`: 'IllegalArgumentException: argument type mismatch' | mended, `3afdeff9a0` |
| 5 | A name that overloads another component's generic function, called at a pair of the caller's type parameters, stopped the compile. Older: the base stops too. | `TpHere`, `TpHere3`: 'Can't find the declarations of the overloaded name at its type node = within[\(S, T)\]' | mended, `308b5c1e3b` |

**1 to 3 are one question asked in several places, of which not all learned the new answer.** What can hold a tuple is said in `Signature.canHoldTuple`. But `OverloadingChecker.takesOneTuple` had a list of its own, a type parameter and `Any`, and the library's `Index` was not in it. That a varargs declaration also takes its values as one tuple was known to the loop that pairs it, and not to the Meet Rule's search for a third declaration. And the loop over the numbers of values left the Return Type Rule out wherever two signatures are ordered, "since the loop above checked their return types". The loop above had checked them for one tuple, and not for two values.

## The commits

| test, seen to fail | repair | what |
|---|---|---|
| `ca9a7ca9a0`: `XXXOneLibraryVarargsOneTupleRules` has two more refusals, `several` and `index`, and the valid sets `metByVarargs`, as functions and as methods, `Q.index` and `Q.pair` | `26b3192a7e` | `takesOneTuple` asks `Signature.canHoldTuple`. The Meet Rule is offered a varargs declaration's one-tuple expansion too. The Return Type Rule is read at each number of values, except for a pair that is refused already. Edits the team's `OverloadingChecker`. |
| `6924f5092a`: `OneLibraryVarargsTakesTuple`, `together` and `togetherAt` | `3afdeff9a0` | `RTHelpers.tuple` makes a tuple whose class takes any element. It took the class from the run-time types of the values, and the class of a tuple is not of its type's name. |
| `50f252b36f`: `CrossComponentDispatchTupleParam`, `qWithin` | `308b5c1e3b` | `CodeGen.overloadedValue` compares a signature in the form too in which a pair parameter is spread, as the schemas have it. |

Two merges bring the branch's later commits, `8525138d31` (no conflict) and `a6813556da`. The second has one conflict, in `RTHelpers`, where both sides wrote above `tuple(Object[])`. Both stand.

**A choice of mine in `3afdeff9a0`:** the tuple could also keep the types of its elements, with the right name for the type of an element that is a tuple. Its type is read from its elements whatever its class is, so one class for each number of elements is enough.

## What I attacked

**1. The pairs that the checker accepts now.** Each of these ran the right body compiled. Walk agrees where it runs them.

- `ident` and `twice` of R-1048 as functional methods with `self` first and second, as dotted methods and as inherited ones, each from a generic function, held at `Any` and at a wider pair type (`TpKinds`).
- Results in which the type parameter stands in a tuple, a function type, three places and a nested pair, and bounded generics (`TpResults`). Elements of a generic object's type and three elements (`TpHolds`).
- The pairs as values of an arrow type, and handed to a generic function (`TpValues`).
- From another component, with an object of this one below its trait (`TpAcross`, `TpLib`). Own declarations beside imported ones (`TpHere`, `TpHere2` to `TpHere5`).
- With the bounds in a `where` clause, and with a condition that keeps a declaration from a tuple (`TpWhere`).

**2. A varargs declaration at its one-tuple expansion:** constructors, operators, functional and inherited methods, local functions, closures, `()`, nested tuples, conversions and numerals (`TpVar`), written static arguments, generic traits, a parallel loop (`TpWritten`, four threads too, three times the same), and across components (`TpOne`, `TpAcross`). Values held at `Any` and at a type parameter that hold pairs, nested pairs and functions, after the last merge (`TpHeld`, `TpCount`).

**3. The overloading rules** at every number of values: 76 small sets among functions and methods, each named for whether it is valid (`TpRules`, `TpRulesM`, `TpRules2`), and some more with `Index` and with bounded generics (`TpGenericReturns2`, `TpIndexNo`, `TpIndex`). After `26b3192a7e` none that breaks a rule passes, and one that is valid is refused, on the base too: `okNested`, under "Open".

**4. Members with a condition.** Each of these ran the right body compiled.

- Getters, a setter, functional methods with `self` first and second, varargs, generic ones, one of a wider parameter with `override`, operators, `|self|`, subscripting, a narrower result, a size condition, object expressions, calls from inside the type and by `asif` (`TwShapes`, `TwShapesW`, `TwMore`, `TwMore2`).
- Three traits one below the other, each with a condition (`TwMore`).
- Traits of another component, at objects there and here (`TwAcross`, `TwLib`).
- Two unrelated conditions on one inherited member, and an object that leaves an abstract member undefined at some instances, are refused by the checker (`TwTwo`, `TwAbstract`).

**5. The maker's own commits and the merges,** by reading: `1c0bca72ef`, `0e8db79d6e`, `8b549f6073`, and the conflicts of `07a473a50c`, `db67089802`, `79defb6310`, `d83a00d355` and `3ac6eaf003`. I found nothing that a side lost. `ClassPlan.replacesAtSome` does not compare names itself, and each of its callers asks it within one name.

## The cost

Counted over the one library's 14 components, compiled from nothing with a copy of the two classes that counts. No timing.

| | count |
|---|---|
| sets of two or more declarations that the checker reads | 2628 |
| pairs in them | 15,259 |
| of these with a varargs declaration, `deny` and `assert` alone | 12 |
| more pairs, read at a number of values (`takes`, `dispatch`, mine) | 0 |
| more pairs, read as one tuple | 0 |
| class plans, with 29,944 declarations | 696 |
| of these with an inherited member kept beside one with a condition | 0 |

- **The check costs the library nothing.** A program pays for its own sets with a varargs declaration: a pair is read once for each number of values up to one more than the most parameters in the set.
- **The class plan costs a class without a condition nothing.** The one library's class files are byte for byte the same with `replacesAtSome` answering false.
- A small object with two conditional members of three has as many methods as without the conditions, 11, and its class has 1841 bytes for 1362: the two dispatch methods. The third member's code is the same.

## What was run

On the build of `a6813556da` with my commits: 46 and 2 tests of `one_library_tests/` (120 runs) and 94 of `compiler_tests/` (156 runs), those that name varargs, tuples, dispatch across components, a generic declaration beside another, the Return Type Rule and the Meet Rule. All as expected. The same lists were green before the merge. `OverloadingJUTest`, `SignatureJUTest`, `DeclarationChoiceJUTest`, `StaticChoiceJUTest` and `CompiledNameJUTest` pass. Not run: the other tests, and `tests/` under walk. My commits touch no code that walk runs.

## Open

**Left to others, as the brief says:** the third rung of `members`. Its reader found that two overloads of which one is more specific only under its clause run the wrong one on this branch too, silently (`wip/read-members-where`, its finding 1). So the branch needs that reader's repairs and patch as well. The maker has begun to bring them, `fcc32bcaa5`. My branch merges with that commit without a conflict; I have not built the two together.

**A valid pair that the checker still refuses, on the base too, loudly** (`TpRules2`):

- `okNested`. A result with a nested pair whose inner element is a type parameter: `nested[\U\](x: U): U` beside `nested[\A extends Object, B extends Object\](a: A, b: (Circle, B)): (A, (Circle, B))`. `OverloadingOracle.openedTuples` opens one level of the tuple.
- No fault, but easily taken for one: `half[\U\](x: U): U` beside `half[\A extends Object\](a: A, b: ZZ32): (A, ZZ32)` is refused by the positional rule, 'should correspond position by position', which is there for calls that write their static arguments.

**Under walk alone.** Both paths should agree, and these do not. None is new on this branch.

- A generic method whose size condition fails stops the call, though the inherited one is there (`TwWalkSize`). It is mended on `wip/read-members-where`, `04e9d2c4af`.
- The same for a generic functional method of a trait and a type condition (`TwWalkFgen`): a draft below.
- `after("a", "b")` for `after(x: Any, ys: ZZ32...)` is R-1723. So is `all(x)` for `all(xs: E...)` at a pair type `E`, which walk takes apart (`TpCount`). The pair of results `() -> U` in `TpResults` is R-1767.

**Compiled alone, known:** a generic function called at `()` dies, R-339. A tuple of indices is no `Index` at run time, R-1853, so `TpIndex` is accepted and dies.

## Draft of a row

| # | gap | kind | source | test |
|---|---|---|---|---|
| new | under walk, a generic functional method of a trait whose `where` clause constrains the trait's static parameter stops the program at an instance where the clause fails, though an inherited one is there: `fgen[\U\](self, u: U): String where { T extends Shows }` in `Mid[\T\] extends Base[\T\]`, called on an object that extends `Mid[\Plain\]`: 'Plain must subtype Shows'. Compiled it runs `Base`'s | implementation gap (walk) | `basic/trait-parameters.tex`, "Where Clauses" | none; `programs/reader/TwWalkFgen.fss` |

Siblings: R-1393, R-1313. In an object of its own, not inherited from a trait, the same method runs right.
