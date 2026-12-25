# Rung T of climb batch 45: lines for the record

The detail of each is in `explorations/compile-ladder/rung-numerals-in-joined-tuples/REPORT.md`, in the section that the line names.

## FACTS

**F-380,** two replacements. The sentences from "So does each numeral of the tuples among the results of any join" to "As an argument at a type parameter, such a join keeps its numerals' own types (R-1714)." become:

- So do the numerals of the tuples among the results of any join, a `typecase`'s clauses and a `label`'s exits among them, position by position: the numerals at one position take together the narrowest default that holds them all, so `(a, b) = if c then (1, 2) else (3000000000, 4) end` binds a `ZZ64` and a `ZZ32`; a `throw` or an `exit` among the results counts for nothing, and a call's tuple may stand beside a tuple of numerals (`Functionals.meetingByPosition`). Where the tuples have unlike types all the same, the checker refuses to bind two names to the join: `(n, 7)` beside `(7, n)` for a `ZZ64` `n` (R-1713), `(Disc, 1)` beside `(s, 2)` for an `s` of a trait that `Disc` extends (R-1715), and tuples that hold a `typecase` clause's name of an intersection type (R-559; `compiler_tests/XXXTypecaseNameTupleBranches`). A type parameter takes the numerals of such a join in the same way (F-73).

And its tests gain `compiler_tests/NumeralTupleUnlikeDefaults`. Detail to add: `compile-ladder/rung-numerals-in-joined-tuples/REPORT.md`, "1. What was wrong, what changed, and the text that governs it". If rung U closes R-1715, `(Disc, 1)` beside `(s, 2)` is refused still, since the checker asks for one type.

**F-73,** after "The rule reaches the elements of a tuple argument at a tuple parameter type (the order on pairs of numerals: F-92)," a new sentence:

- It reaches those of each tuple among the results of a join, and the numerals of a tuple that one type parameter takes whole, each at its default, several such tuples position by position: against the one library `Cell((s, 7))` for `object Cell[\T\](x: T)` and a `String` `s` is a `Cell[\(String, ZZ32)\]`, and `pick((1, 2), (3000000000, 4))` for `pick[\T\](a: T, b: T): T` is a `(ZZ64, ZZ32)`, as under walk; also where another argument of the call has to convert, as in `Counted((s, 7), 1)` for a second parameter of type `ZZ64` (`checkApplicableWithCoercion`). The choice a later worker would get wrong: to read `zipWithDomain`'s shorter list as a declaration that does not fit. `f((s, 7))` is `f(s, 7)`, whose two arguments a declaration with the one parameter `x: T` takes as one tuple.

And its tests gain `compiler_tests/NumeralTupleJoinAtTypeParameter` and `one_library_tests/OneLibraryPairWithNumeralInstance`. Detail: the same section.

**F-71,** its sentence on the compiled clause's name. "and their intersection elsewhere and over a selector of a union type (`Misc.met`, ...)" becomes:

- and the clause's again above a selector of a union type where each trait that the union's types all extend lies above the clause's type; two tuple types of one size meet element by element so; elsewhere, an element with two traits included, the name has the intersection of the two whole types, and two names cannot be bound to it (NEW-T-1) (`Misc.met`, `Misc.lower`, `scala_src/typechecker/impls/Misc.scala`)

In its evidence, `XXXTypecaseTupleNameOverUnion` is now `TypecaseTupleNameOverUnion`, with `XXXTypecaseTupleNameTwoTraits` for the refusal.

**F-341** (walk's numerals): `Evaluator.numeralJoin` lists the written tuples among a join's results too, and `Numerals.atJoin` gives each element of a tuple the default of the numerals at its position; a `throw` or an `exit` among the results does not count. The test stays `tests/NumeralJoinNarrowestWalk`.

## The gap ledger

Closed:

- 1701, commit 1681b98b38, test `ProjectFortress/compiler_tests/NumeralTupleUnlikeDefaults.test`.
- 1694, commit 1681b98b38, the same test, "a numeral beside a value of another type". With the row goes its line in `explorations/coordinator/tools/link-check/known.tsv`.
- 1714, commit 594289af8d, test `ProjectFortress/compiler_tests/NumeralTupleJoinAtTypeParameter.test`.
- 1546, commit 594289af8d, the same test, "a method whose one parameter takes two numerals", and `one_library_tests/OneLibraryPairWithNumeralInstance.test` for the one library.
- 1735, commit 594289af8d, test `ProjectFortress/one_library_tests/OneLibraryPairWithNumeralInstance.test`.
- 1718, commit 4a124759ff, test `ProjectFortress/compiler_tests/TypecaseTupleNameOverUnion.test`.

Four new rows. In section "12. The compiled path: constructs, crashes and the switch-over":

| NEW-T-1 | the compiled checker refuses to take apart a `typecase` clause's name bound at a tuple type where an element has two traits, the clause's and one beside it: `(s, n) = q` in `q: (Solid, ZZ32) =>` over `(a, 3)` for `a: Named`, 'Right-hand side has type AND((Solid, ZZ32),(Named, ZZ32))' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/typecase.tex`, "Typecase Expressions" | `ProjectFortress/compiler_tests/XXXTypecaseTupleNameTwoTraits.test` | climb batch 45 rung T | siblings: R-1718, R-559, R-1067, R-1713. So over a conditional of two objects that share a second trait. The element's type is the intersection, for which the run time has no class in a tuple (R-559). So also where the clause's type lies above the one trait that the objects share, as `(Object, ZZ32)`: with that trait the checker accepts, and the program dies, 'IncompatibleClassChangeError', since `CodeGen.clauseNameType` holds the name at the clause's type. `Misc.met` keeps the intersection of the two tuple types, at which a call at either trait runs. Walk runs the test. Workaround: name the elements, `(s: Solid, n: ZZ32) =>`. |

In section "7. Numerals, floats and comparisons":

| NEW-T-2 | the compiled checker refuses a call of an overloaded function whose argument is an `if` of numerals, or of tuples of them: `one(if k = 1 then 1 else 3 end)` for `one(x: ZZ32)` beside `one(x: RR64)`, 'Ambiguous call to function one'; walk runs the `ZZ32` one, as for `one(1)` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/inference.tex`, "A Numeral Whose Conversions Tie" | `ProjectFortress/compiler_tests/XXXNumeralJoinAtOverloadedFunction.test` | climb batch 45 rung T's skeptic | siblings: R-1705, R-1714. Where the conversions of a numeral tie, it reads as its default; `DeclarationChoice` settles such a tie for an argument that is a numeral, not for one whose results are. So on 4b11603bae. A typed binding, a type parameter and one declaration alone take the same `if`. Workaround: bind the argument first. |

| NEW-T-4 | under walk, pairs of numerals at one type parameter do not meet position by position where no one pair holds the widest numeral of each: `former((3000000000, 1), (2, 3000000000))` for `former[\T\](x: T, y: T): T` answers a `ZZ64` and the `ZZ32` 1; compiled, a `ZZ64` 1 | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/inference.tex`, "A Numeral Whose Conversions Tie" | `ProjectFortress/tests/XXXNumeralPairsAtTypeParameterWalk.fss` | climb batch 45 rung T's skeptic | siblings: R-1317, R-1714. `Numerals.meet` (`interpreter/evaluator/values/Numerals.java`) reads a pair as a value of its type at its own defaults, and takes the narrowest of the pairs' types that holds every pair, which here is none; `former((1, 2), (3000000000, 4))` meets. So on 4b11603bae. Workaround: written static arguments. |

In section "2. Types: generics, static parameters, inference and coercion":

| NEW-T-3 | under walk, no element of a pair in a pair converts at the parameter of a generic function: `nested(((k, k), "a"))` for `nested[\S\](p: ((S, ZZ64), String))` and `k: ZZ32`, 'Cannot unify ((ZZ32,ZZ32),String) with ((S, ZZ64), String)'; the compiled path runs it | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/conversions-coercions.tex`, "Coercions for Tuple and Arrow Types" | `ProjectFortress/tests/XXXGenericNestedPairConvertsWalk.fss` | climb batch 45 rung T's skeptic | siblings: R-395. At a pair that is not nested, `p: (S, ZZ64)`, and at declared types alone, `p: ((ZZ64, ZZ64), String)`, walk converts. A numeral in the inner pair fails alike. So on 4b11603bae. Workaround: convert the element first. |

Two changed rows, each its whole new line: the sixth route of 559 is narrower, and 322 is wider.

| 559 | on the compiled path a generic declaration or a tuple at an intersection type dies loading its instance, 'Unable to read serialized data for Intersection⟦⟧', and the checker gives such an instance by six routes | NEGATIVE-VERIFIED | implementation gap (runtime) | `basic/inference.tex`, "The Static Arguments of a Call"; `basic/types-vals-vars.tex`, "Intersection and Union Types" | `ProjectFortress/compiler_tests/XXXCoverageReturnInferred.test` | climb batch 8 rung I, its skeptic | siblings: R-448, R-616, R-1067. No class for one. Route 1, an intersection fixes a bare parameter: `pass[\X\](x: X): X` on `choose(m)`. 2, a bound meets an unrelated expected trait (`XXXInferBoundMeetsExpectedTrait`). 3, an overloaded function passed to `idy[\X\]`. 4, a function expression so typed (`XXXIntersectionClosureResult`). 5, two arrow arguments' meet, `tag2(fa, fb)` (`explorations/reviews/jvm-name-collisions-2026-12-17/probes/ChkMeetOrder.fss`); walk refuses it. 6, a tuple of a `typecase` clause's name, where the clause's type is beside the selector's (`XXXTypecaseNameTupleIntersection`) or above a union of more traits; refused in branches (`XXXTypecaseNameTupleBranches`). |
| 322 | an `atomic do … end` block, a `try … catch` or a `label` block as a call's argument after the first, where the arguments run in order, produces a class that fails verification on the compiled path: `VerifyError`, the stack's size at a branch target | NEGATIVE-VERIFIED | implementation gap (codegen) | `Specification/basic/expressions/atomic.tex`, "Atomic Expressions"; `Specification/basic/expressions/try.tex`, "Try Expressions" | `ProjectFortress/compiler_tests/XXXAtomicBlockLaterArgument.test` | ours | siblings: R-526. `CodeGen.forAtomicBlock`, `forTry` and `forLabel` branch from a handler, which clears the operand stack, to a label reached with the earlier arguments on it, so each is right only on an empty stack. `two(k, atomic do … end)`, `two(k, try boomVal(k) catch e Boom => e.code end)` and `two(k, label out … end out)` fail when the class loads. So does a generic call's first argument, `idt(label … end out)`: the closure stands below it. Not met in an arm of a `do … also`, nor in an argument that forks (`compiler_tests/AtomicEndsArmCompiled`). Walk is right. Workaround: bind the block's value in a statement of its own. full text: history, R-322 |

A note for 1317:

- So with an element of a tuple: `(a, b) = if c then ("one", r) else ("two", 0) end` for `r: RR64` binds the `ZZ32` 0.

A note for 1452:

- So in tuples: `(1, 2)` beside `(1/3, 4)`.

A note for 1472:

- So does, under either library, a tuple that holds a conditional of three objects: `(if … Sq elif … Ci else El end, k)`.

Walk's half of 1701 has no row: it is mended (commit 24c9e55177, `tests/NumeralJoinNarrowestWalk.fss`).

## The specification

`Specification/basic/inference.tex:316-317`, "numerals there take the narrowest default that holds them all", speaks of the branches' numerals as a whole. Where the results are tuples the rule now holds at each position by itself. The sentence that says it, after "of an atomic expression.": "Where the results are tuples, the numerals at each position take together the narrowest default that holds them, each position by itself." The entry `revival-numeral-results` of Appendix I gains it: a variable has one type, so the numerals that it can hold take one default together, and two names bound to a pair are two variables.

## For the gather

- `explorations/compile-ladder/gate/suite-compiled.tsv` does not change.
- `NEW-T-1` to `NEW-T-4` are named in this file, in REPORT.md and in SKEPTIC.md alone; no test names them.
- Test files that are gone: `compiler_tests/XXXNumeralTupleUnlikeDefaults`, `XXXNumeralTupleJoinAtTypeParameter`, `XXXTypecaseTupleNameOverUnion` and `one_library_tests/XXXOneLibraryPairWithNumeralInstance`, each now without its `XXX`, and `one_library_tests/OneLibraryPairWithNumeralInstanceLink.test`, whose link `OneLibraryPairWithNumeralInstance.test` holds.

## Revival change

The change: the section "A Numeral Whose Conversions Tie" is the revival's own text, and it does not say how it reads the numerals of tuples. Both implementations now bind `(a, b) = if c then (1, 2) else (3000000000, 4) end` as a `ZZ64` and a `ZZ32` (`compiler_tests/NumeralTupleUnlikeDefaults`, `tests/NumeralJoinNarrowestWalk`). The Working Draft of February 2011 does not say how such a numeral is read. The reason: a variable has one type, so the numerals that it can hold take one default together, and each name has its own.

Provenance: climb batch 45, rung T; the reading by position is the record's decision 9 of its section 6.
