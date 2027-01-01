<!-- For the probe that consolidates functions with a varargs parameter: why it is wanted (the curator's word of 1 January 2027), the nine places of the compiler that each know how such a declaration takes its values, what the spread has cost so far, the rules that are settled, the open faults with their programs, and where a probe starts. By the probe session, from the accounts of the probes of 31 December 2026 and their readers. -->

# Functions that take any number of values: the ground for a consolidation

The curator, 1 January 2027: "Functions that take any number of values are no longer mended piece by piece: write down the seven places and the open faults for a consolidation with its own probe."

A function with a varargs parameter, `f(x: Any, ys: ZZ32...)`, takes the values of a call in two ways: one by one, or all of them as one tuple where its first parameter can hold that. Another declaration can stand between the two ways in the order of specificity. Each part of the compiler that handles a call has to know this, and each knows it by itself.

Everything below speaks of `probe/together-2`, where the probes `takes`, `members` and `dispatch` stand together, unless it says otherwise. I ran none of the programs for this note. What `main` does is as the accounts and the ledger say it.

## What the spread has cost

- On 1 January one reader found nine faults at varargs declarations, six of them wrong without an error. Its account says of the first six: "1 to 6 have one cause. The order of the dispatch knows that a varargs declaration takes its values in two ways. Six other places that have to know it did not" (`../together-2/READER-ORDER.md`).
- Four of its programs went wrong on `probe/dispatch` too, which every test had passed.
- The repair there showed that the overloading check let ambiguous sets through: 143 of 6,400 random ones. Its repair changed some hundred lines in three files, and its reader found two more cases (`a6996e94e9`, `58b88bbbfd`).
- Each round ended with the same kind of fault at another place. That is why this is a consolidation and not a repair.

## The places

The curator's seven are the order of the dispatch and the six other places that the reader of it named: the code of a call, the table of a type's methods, the arms of a generic method, the arms of a declaration of one parameter, the search for other components' declarations, and the class plan. The list below goes by file, so two of these are one line in it (8). New against the reader's count are the overloading check (3) and the choice of a call (2), and the place that should answer for all stands first. That makes nine:

| | file | what asks there |
|---|---|---|
| 1 | `scala_src/overloading/Signature.scala` | `readings`, `takesTogether`, `takesAsMany`: what a declaration takes at n values. It is the one place that `takes` made, and should answer for all |
| 2 | `scala_src/typechecker/DeclarationChoice.scala` | `attempt`, with `STypesUtil.asOneArgument`: which way the checker chooses for a call |
| 3 | `scala_src/typechecker/OverloadingChecker.scala` | `Declared.at`, `ofOneTuple`, three loops over the numbers of values, `declarationsAt`, `atOneParameter`: whether a set is valid at each number |
| 4 | `scala_src/overloading/OverloadingOracle.scala` | `before`, `beforeTogether`, `replaces`: the order of two declarations |
| 5 | `scala_src/typechecker/Members.scala` | `replaces`: whether an own method stands for an inherited one |
| 6 | `scala_src/useful/STypesUtil.scala` | `reachedOverloadings`, `mayMeet`: which declarations of other components a call can reach |
| 7 | `compiler/codegen/ClassPlan.java` | `least`, `moreSpecific`: the table of a type's methods |
| 8 | `compiler/OverloadSet.java` | `turns`, `arms`, the count in `split`: when the dispatch tries which declaration |
| 9 | `compiler/codegen/CodeGen.java` | `evalVarargs`, `evalOneOrItsElements`, `AssumedMethod.isBelow`: how the values of a call are handed over |

The last reader counts eight that had the fault at least once, by method and with the fault of each, and lists which of them ask `Signature` and which work a part of it out again (`../together-2/READER-CHECK.md`, "The places"). Its largest is the overloading check, which has in `tupleParamSpread` a third form of its own: a dotted method's one tuple parameter read as its elements. A function, a dotted and a functional method differ in whether one tuple is one value, and each place tells them apart by itself.

More code has to know the two ways, without a fault seen there so far: `Functionals.asRead`, `STypesUtil.zipWithDomain`, the constructor of `Arm.java`, `OverloadSet.membersUnderAssumptions`, `AbstractMethodChecker.checkImplemented`.

Walk has its own code for all of this and was not changed.

## What is settled

- **One by one comes before one tuple.** The expansion to the number of values is more specific than the one to one parameter (`Specification/basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters").
- **A pair held at `Any` is its two elements** at a call that names a varargs declaration, since a call goes by the type that its argument has "when evaluated" (`basic/overloading.tex`, "Overloading Resolution"); not under `asif Any`. One reader reads `basic/functions.tex`, "Function Applications", the other way (`../dispatch/READER.md`, "Close R-1310, but not its note"). `PROBE-STATUS.md`, "Settled by the sources", has the reasons for what stands.
- **A varargs declaration stands for one of each number of parameters,** also where a type replaces an inherited method. So an own `m(x: Any)` without `override` beside an inherited `m(x: Any, ys: Any...)` is refused.

## The open faults

**Compiled, a wrong value without an error**

1. A declaration with one type parameter at two places, `xs: T...` among them, beside types that exclude each other. The check takes the two for exclusive, and the run picks one. `../dispatch/programs/TypeParameterAtTwoPlaces.fss`; `../together-2/programs/check/B1.fss`, `B3.fss`. On `main` too. All sets that the random runs still let through have it. **The cause is known:** `Formula.reduceOnce` (`scala_src/typechecker/Formula.scala`, lines 388 to 390) keeps the meet of the types that a variable must not exclude, and the meet of two that exclude each other is Bottom (`../together-2/READER-CHECK.md`, "The older hole"). A trial of a few lines worked on its four programs and was not tried on the libraries. One form, `B5.fss`, a dotted method, dies on `main` with a `VerifyError` and answers without an error on the joined branch.
2. An operator between two operands does not reach a varargs declaration, and a less specific one of two parameters runs. `../together-2/programs/order/Mh.fss`; alone it is 'not defined', `order/Mi.fss`, under walk too. On `main` too.
3. A generic varargs declaration that the static call chose keeps the instance of the whole tuple, and takes two values as one: `k[\T\](x: T, ys: ZZ32...)`. `order/Ge.fss`; a note to R-538. `main` refuses the call (R-1723).
4. An own `z(self, xs: ZZ32...)` beside an inherited `z(self)`: `z(O)` runs the inherited one. `../takes/programs/reader/RdHide.fss`, `RdHideM.fss`. On `main` too.
5. A spread argument `f(1, ys...)` is dropped. R-1085, `tests/XXXVarargsSpreadArgument`. On both paths, on `main` too.
6. A map display with one entry whose key and value are pairs is read as two entries. `../together-2/programs/MapTwoPairs.fss`. On both paths, on `main` too.

**Compiled, refused or dies**

7. A varargs function or functional method as a value of a function type without varargs dies at its call. `order/Mj.fss`, `order/Mk.fss`, `reader-last/FvVar.fss`, `FnVar.fss`. On `main` too.
8. An overloaded name as a value that no arrow type receives is refused where a declaration has varargs. R-1420, `one_library_tests/XXXOneLibraryOverloadedFnValueVarargs`. On `main` too.
9. A varargs declaration's expansion does not serve as the third of a meet beside a generic one: the set is accepted, and the call refused as ambiguous. R-1722, `tests/XXXVarargsMeetBesideGenericWalk`. On `main` too; walk refuses it at load.
10. A numeral alone at `xs: T...` dies where the function reads it, `<|7|>`. R-1669, on `main`; no probe looked at it again.
11. An `if` of pairs with a numeral to convert, at `xs: ZZ64...`, is refused. R-1849, on `main` too; it waits for the design of numerals.
12. A varargs declaration at an opened size dies. `../takes/programs/OpenedSizeDotted.fss`. `main` refuses it as an operand (R-1370); nobody has said whether it dies there otherwise.
13. Type assumptions: a call at an assumed receiver where a varargs method can take the arguments together (`one_library_tests/XXXOneLibraryAsIfVarargsMethod`); an assumed argument that a varargs parameter or a tuple can take (`compiler_tests/XXXAsIfTupleOverloadCompiled`); one assumed argument beside one that is not (`../together-2/programs/AsifTuple2.fss`, R-818). `main` runs the first two wrongly without an error, and refuses the third.
14. An inherited generic `m[\T\](x: T)` beside an own generic varargs one dies at a pair: the draft row of `order/Go.fss`, its second program. On `main` too.

15. A valid set is refused where a declaration's own two ways have no order, though its one tuple decides every call: `check/Ti.fss`. On `main` too.
16. `override` on an own varargs method in the place of an inherited `p(x: Any)`, or of a generic one of one parameter, is refused: `check/Ov.fss`. On `main` too.

**Walk,** all on `main`; no probe changed walk here

17. It never takes several values as one tuple: R-1723, `tests/XXXVarargsExpansionTakesPair`, `TwoWhole.fss`, `AsifTuple.fss`; `alone()` for `(x: Any, ys: ZZ32...)`. One pair at `xs: (Key, Val)...` is taken apart, `../takes/programs/reader/RdVarargsAtTuple.fss`. Its check at load does not read that way either, so three invalid sets load.
18. A generic declaration runs in place of the more specific varargs expansion, R-1505, and the reverse across components, `one_library_tests/OneLibraryCrossComponentVarargsReach` under walk.
19. Its choice between a generic varargs functional method and a plain one changes from run to run: `../dispatch/programs/WalkChoiceVaries.fss`.
20. Refused at load though valid: R-1672; a functional varargs method below an inherited one, `../dispatch/programs/VarargsFunctionalMethodBelowPair.fss`; the set of 9.
21. Loads though invalid: `f[\U\](x: U): U` beside `f(xs: ZZ32...): ZZ32`, `../takes/programs/ReturnRuleFunctionVarargs.fss`. A failure of the Meet Rule between expansions is a Java exception, R-1503.

## Where a probe starts

- **From `probe/together-2`, or `main` after it has landed.** On today's `main` the places look different, and `Signature` is not there.
- **The question for its design:** can `Signature` give each asker one list of a declaration's ways of taking n values, in their order, so that 2 to 9 walk over the list and none knows the two ways by itself? That is my reading, and not tried.
- **Its measure stands ready.** `../dispatch/trial/tuple_sets.py` makes random sets of overloads with tuples and works out from the specification which are valid and what each call runs. `../together-2/programs/order/order_sets.py` with `compare.py` does it for calls, methods, imported declarations and `()`. `../together-2/programs/check/rule_sets.py` is a second model of the check, with two levels of traits, `where` clauses, return types and two components. None holds operators, constructors or type assumptions.
- **Beside it:** open fault 1 belongs to the exclusion test and not to varargs; 10 and 11 belong to numerals.
