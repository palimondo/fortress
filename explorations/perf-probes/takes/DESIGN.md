<!-- Design of the probe takes, 31 December 2026: the one place that says what a declaration takes, who asks it, what becomes of each place that decides today, and in which rungs it is built. rows.md beside it holds the rows as measured, trial.patch the trial. -->

# What a declaration takes: the design

## The one place

`Signature`, an immutable value in `scala_src/overloading/`, made from a `Functional` of the index or from an `Overloading`'s arrow. Both give the same value. Java can read it, and it throws nothing. It is made each time that it is asked for, some eleven times for each declaration of the one library, half a second of the check in all. It holds:

- **the static parameters** in order: each with its kind, its origin (own, the trait's, the `where` clause's) and all its bounds in one list, from the header and from `where { T extends U }`;
- **the parameters**: the plain types, `self` in its place among them, the varargs type if there is one, and a slot for keyword parameters (name, type, default), empty today;
- **the condition that is left**: size comparisons, equations, bounds on a trait's parameter. One that it can't read is marked as unread, never left out;
- **the result type**.

It answers three questions:

1. `domain`: the one type of the whole parameter list, varargs kept.
2. `readings(n)`: how it takes n values. A reading gives for each value the type asked of it, and where it goes: a parameter of its own, an element of a lone tuple parameter, the varargs array, or all n as one tuple into one parameter. No reading: it takes no n values. Two readings: a varargs declaration with at most one plain parameter takes n values one by one, and also all of them as one tuple. One by one stands first ("The order of two readings", below).
3. `at(static arguments)`: the same, for some or all of them. It always renames apart, so nobody else has to.

Beside it stands `valuesOf(type)`: how many values an argument hands over. A tuple counts as its elements, also when it is held as one value.

The order of two declarations stays with `OverloadingOracle`. It gets the number of values, and compares the readings there.

## The nine steps

1. **Mathematics.** A declaration's domain is one type under quantifiers, `∃[[X <: M]] T`. A varargs type is the union of its tuples of every length. "At n values" picks from that union.
2. **Today, measured** (`rows.md`). The 32 rows reproduce. The checker puts a declaration together in twelve functions and counts values in ten places. An eleventh was in no list: `DeclarationChoice.numeralAttempt`, the cause of R-1510.
3. **Specification.** A functional has a single parameter, which may be a tuple. With varargs it is applicable "if any one of the expanded declarations is" (`basic/overloading.tex`). The expansion to one parameter takes a whole tuple, hence the second reading.
4. **Library.** Varargs are the aggregates (`<|xs|>`, `{k |-> v}` over pairs), `println`, `format`, `assert`. `where` stands in the lists, the reductions and `NatReflect`.
5. **Java** tries varargs only in its last phase (JLS 15.12.2). Fortress ranks them with the others at each number of values, so the place has no phases.
6. **Peers.** Swift keeps one `GenericSignature` for each declaration, parameters and requirements together. Julia's method signature is one tuple type with `Vararg`, but its order has rules beyond subtyping. Ours is subtyping at n, as the specification says.
7. **Commits.** Four rungs changed `makeArrowFromFunctional`, each for one thing that it had forgotten, and eight changed `checkApplicableWithCoercion`. `zipWithDomain`, where the fourth value is dropped, is still as the team wrote it.
8. **Decisions.** P-151 says which `where` forms count, and that they bound. P-198 asks for the keyword slot, P-210 for the team's idea.
9. **Decision.** The place above.

**What it carries of the team's.** `TypeAnalyzerUtil.disjunctFromTuple`, their union, becomes the only arithmetic on varargs, and `Types.extractKeywords` the way to the keyword slot. They complain in `TypeSchemaAnalyzer` that types and type schemas are not told apart. Here the `Signature` is the schema, and `domain` a type.

## What becomes of each place

Numbers as in `places.md`, "How many values a call hands over".

| today | then |
|---|---|
| 1 `zipWithDomain`, 3 `checkApplicableWithoutInference`, 4 `preDefault`, 6 `checkCoercionTuple` | ask `readings(n)`. The candidate keeps its declared arrow and carries its reading beside it |
| 2 `enoughElementsForType` (binds several names) | asks `valuesOf`: it is about a value, not about a declaration |
| 5 `inVarargs`, `moreSpecificCandidate`, `moreSpecificDeclared`, `numeralAttempt` | give the oracle the call's n |
| 7 `OverloadingChecker`: `varargsArity`, `readAt`, `expandedAt`, `arityOf`, `atOneParameter` and the rest | deleted, `readings(n)` in their stead. Its two identity maps become the place's readings of `self` |
| 8 `domainApart`, 10 `providedAndOverridden` | ask `at` and `readings(n)`, `self` in its place, varargs kept |
| the twelve builders and five renamers | `domain` and `at`. `makeArrowFromFunctional` stays, as the one way to an arrow |
| "a `where` bound is a bound", written four times | once, in the place |
| `TypeAnalyzer.pSub` on tuples | **stays**: subtyping of types |
| `OverloadingOracle.getParamType` and its three siblings ("TODO: REMOVE") | **stay** until `dispatch` has turned `OverloadSet`. Whoever is second deletes them |

## What `dispatch` asked for (its `NEEDS.md`)

1, the domain: `domain`. 2, n values and where each goes: `readings(n)`, also at 0 and 1. 3, static parameters: kind, origin, one list of bounds. 4, the rest of the condition, unread ones marked. 5, the result, over the same names. 6, at static arguments: `at`. The form is as asked.

**One difference.** NEEDS expects one reading at n, and there can be two. The code generator tests them in the same order on the checked arguments, and so finds the checker's.

## The rungs

They are built in the order 1, 2, 4, 3, 5: with the names of rung 4 in place, rung 3 can accept a call whose `where` variable is inferred, and it runs.

1. **Gather.** The place, the builders, the renamers, place 7. A place that answers wrongly today keeps its answer and is named. No verdict changes, so equal class files are the proof. The checker's time is compared here and after each later rung (P-148).
2. **The number of values.** Ends R-691, R-805, R-1315, R-1553, R-1776, and the checker's half of R-1724 and, for a list display of one value, of R-1331.
3. **The condition.** Ends R-1752, R-1825, R-1732, and what was to be tried: R-831, R-1370, R-1755. R-1852 and R-1716 stay (REPORT.md).
4. **`where` variables in class names.** `FnNameInfo` leaves them out, while the call names them. It takes them from the place: R-867, R-1753, R-1756.

5. **R-1544**, a piece of its own ("Settled since", below).
6. **The last commit, on top of `dispatch`'s third group**, on `probe/together-2`: what the checker may accept only once the code generator calls the reading that the checker chose. It holds the order of functions at the call's number of values (R-1510, R-1581), the whole tuple at a varargs declaration (R-1723, `{k |-> v}` of R-1331), the tie of two readings, and the pairs of R-1048, which the compiled dispatch does not run right yet (R-1310, R-1827). The report says it line by line.

No rung accepts a program that then dies when it runs: R-1753 and R-1756 come with rung 3, after the names of rung 4, and the rows of the last commit stay refused, or as they are today, until then.

**Rows that stay**, reasons in `rows.md`: R-682, R-751, R-756, R-1238, R-1369, R-1430, R-1689, R-1742, R-1743, R-1849, R-1851. Walk decides for itself and is not touched.

## The order of two readings

At `xs: Any...` a pair can be two values or one, and the specification says which. A varargs declaration is to be thought of "as though it were (possibly infinitely) many declarations" (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"), and the call runs one "such that no other applicable declaration is more specific than them" ("Overloading Resolution"). `(Any, Any)` is a subtype of `Any`, so the expansion to two parameters is the more specific one. At `f(x: (Any, String), ys: Any...)` neither expansion lies below the other: a tie like any other, and the call is refused.

## Settled since

**R-1544: `g[\T\](t: T): T` beside `g[\T\](a: T, b: T): T`, as methods.** The design left it open, since the team's own `tests/genericMethod4.fss` declares such a pair. The coordinator settled it from the sources: such a pair is refused. A functional "has a single parameter, which may be a tuple" (`basic/overloading.tex`), so methods get no exception, and the Return Type Rule holds over every instance of the less specific declaration (`advanced/overloading.tex`). It is a piece of its own on the branch, after the third rung, and needs the first two alone.

## The trial

`trial.patch`, 75 lines in nine files, gathers nothing: it repairs each fault where it is today. With it both libraries compile, and no class file of theirs differs from the base's (all 59 jars and wrapper classes compared). Eight rows end as their programs show (`rows.md`). The checker also takes `<|x|>`, `{k |-> v}` and R-1723's call. It swaps a candidate's arrow for its reading, and then a plain function at one pair is refused with a wrong message: hence "keeps its declared arrow" above. `Signature` itself, rung 4 and the four rows "to be tried" are not tried. It is not the code to land, and the branch does not hold it applied.
