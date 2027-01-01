<!-- The 22 open rows that let a compiled program run the wrong declaration, or the wrong clause, without an error: which of them the probes of 31 December end, and the eleven that are left, for the planner of climb batch 47. With the drafts of the probes that have the same symptom and have no row yet. Made on 1 January 2027 from the probes' records on probe/together-2 (6e3a9ba056) and the gap ledger; no program was run for it. -->

# The rows that run the wrong declaration without an error

The list of 22 is from `explorations/coordinator/process-engineering/ledger-origins-2026-12-28/evidence/chains/what-the-debt-costs.md`, section 3. The unboxing's rung C3 builds the one choice of a declaration where these rows lie. "Ends" is what the probes' `record.md` files say, each with its test. They hold only once the probes have landed.

## Eleven end with the probes

- **With `members`, its first two rungs:** R-694.
- **With `dispatch`:** R-1257, R-1437, R-1568, R-1587, R-1821, R-1308, R-1310, R-1726, R-1810. R-1308 needs `93cc09a6fc` too, for a declaration that lies between the two ways in which a varargs declaration takes its values.
- **With the last commits of `together-2`:** R-1510.

## Two end in part

- **R-538:** a declaration that only the dispatch reaches runs at the right instance. Left: the one that the static call chose still runs at the checker's instance, where the text gives its bound. An open defect and no decision (`dispatch`'s `REPORT.md`, "The declaration that the static call chose").
- **R-851:** left are `pair[\T\](f: (T, T) -> ZZ32)` at a function on `Any`, which waits for R-1708, and a size in such a type, `sized[\nat n\](f: Sized[\n\] -> ZZ32)`. Test: `XXXArrowOverAnyAtPairInDispatchCompiled`.

## Nine are left whole

The probes' records do not name them as ended. R-1705, R-1809, R-1831 and R-1843 have an expected failure in `compiler_tests/`, which stands on `probe/together-2` and was as expected in the run of every test there. The other five have no test in a suite, and nobody tried them on the joined tree: a rung that takes one runs its program first.

- **R-400 and R-1390, a size that the call cannot fix.** The checker passes over the sized declaration and runs another, where P-40 has the call refused. Their sibling R-446 is the run-time side, review-queue item 35. No test.
- **R-1705 and R-1843, numerals in a pair, or given by an `if` or a `do`.** The declaration over `Any` runs in place of the more specific one. `DeclarationChoice.numeralAttempt` looks for an argument that is a numeral, not for one that holds or gives one. What a written number becomes is review-queue item 711, to be prepared for the batch after this one. Look whether these two need its answer.
- **R-480, a `case` without a comparison operator** picks `=` where the specification gives ∈, for a guard typed by a type variable. The row names the function and a repair. No test.
- **R-1622, a `typecase` clause at a static parameter stamped at a tuple type** matches only a tuple of exactly these element types. In the run time's stamping. No test in a suite.
- **R-1809, a method that no api declares** is replaced by a method of its name in another component's object, on both paths.
- **R-1831, an object made at a union type** is not of the type that the union is equal to. The row's siblings R-559 and R-1472 have the same cause, how a union's name is spelled.
- **R-1853, a tuple of indices is no `Index` at run time.** The checker and walk know the rule by the library's name, and no class of the run time does. No test.

## The same symptom, found by the probes, and no row yet

They are drafts in the probes' `record.md` files and get their rows with the landing. Each is so on `main` too.

- An overload whose `where` clause fails runs at an instance where it has the parameter types of another one: `XXXWhereBoundOverloadSameAtInstanceCompiled`.
- A dotted call with an argument under `asif`, where the object has an overload that the receiver's static type does not show: `XXXAsIfArgumentBelowReceiverCompiled`.
- Two declarations that share calls and have no order are accepted, and one of them runs: `p[\T\](x: Object, y: T, z: T)` beside `p(a: Any, b: String, c: ZZ32)`. The cause is known, `Formula.reduceOnce`. One program of this kind, `together-2/programs/check/B5.fss`, died on `main` with a `VerifyError` and now runs one of the two without a word. That was left so on purpose.
- Two functions place two bounds without a least one on a type parameter, and the generic declaration is passed over: `dispatch/reader/RdArrowsAbove.fss`, on both paths.
- A reference handed to a function that is overloaded at `Any` and at an arrow type runs the one at `Any`: `together-2/programs/reader-last/FvOver.fss`.
- Functions that take any number of values: six open faults with a wrong value, in `explorations/perf-probes/varargs/NOTES.md` on `probe/session`. They wait for the consolidation of varargs declarations, in the batch after this one.
