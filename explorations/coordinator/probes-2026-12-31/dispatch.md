<!-- Brief of a probe for the probe session, 31 December 2026: when the running program may run a function, asked once by the compiled dispatch, the root of 24 open rows, 11 of them wrong without an error; with what the unboxing's rung C3 takes from it. Read README.md in this folder first. -->

# When may the running program run a function?

Branch `probe/dispatch`. Root 3 in `../../reviews/roots-2026-12-31/REPORT.md`, and the run-time half of roots 1 and 4. All three meet in one method, `OverloadSet.generateCall`, so they are one probe.

## What goes wrong

Four calls, compiled on the one library. None gives an error. The interpreter gets the first three right, and the fourth wrong in the same way (R-1367). The programs are `Arity47`, `Arm47`, `Where47` and `Kind47` in `../../reviews/roots-2026-12-31/evidence/programs/`.

    g(x: Object, y: Object) = "two objects"
    g(p: (ZZ32, ZZ32))      = "a pair of numbers"
    g(a, b), two numbers held as Object                  runs "two objects"

    both[\T extends Object\](a: T, b: T) = "the generic one"
    both(a: Any, b: Any)                 = "anything"
    both(n, s), a number and a string held as Any        runs "anything"

    pk[\nat n\](x: Vec[\n\]) where { n > 5 } = "a long one"
    pk(x: Any)                               = "anything"
    pk(Vec[\3\](0))                                      runs "a long one"

    pick[\opr ODOT\](x: OpBox[\ODOT\]) = "a box of an operator"
    pick(x: Shape)                     = "a shape"
    pick(a), an OpBox[\+\] held as Shape                 runs "a shape"

## Why it matters

These are 11 of the 43 rows in which a compiled program is wrong and says nothing, the largest group with one root. And the unboxing's rung C3 is to take its choice of a function from this very method. It chooses at compile time what the dispatch would choose, and "no chooser is built beside them" (`../../representation-design/00-rungs.md`, C3). What is wrong or missing here goes into every call that C3 makes direct.

## Where it is decided today

- `../../reviews/roots-2026-12-31/evidence/places.md`: "How many values a call hands over", 9 and 11 to 16; "At which static arguments a generic declaration runs"; "What a static argument is", its lines on `OverloadSet`.
- Which of two declarations is more specific, and whether a parameter that becomes a tuple is one value: `../../reviews/batch-46-review.md`, section 4, 2 and 3. PLAN wants both settled before the unboxing.

**The rows,** in bold those without an error. How many values: R-1086, R-1228, **R-1308**, **R-1310**, R-1507, R-1724, R-1725, **R-1726**, R-1792, **R-1810**. Which static arguments: R-446, **R-538**, R-699, **R-851**, **R-1257**, **R-1437**, R-1815, R-1824. Arguments that are no types: R-1486, **R-1568**, R-1749, R-1845. Conditions: **R-1587**, **R-1821**.

The cases to hold it against are there already, with what each should answer: `../../reviews/dispatch-edge-suite-2026-12-17.md`, section 4, A2 to A5, V4, V5, V12 to V15, G5, O4 and O5.

## What the team meant

- `Papers/Dispatch/body.tick`, "Extension to Parametrically Polymorphic Functions and Methods". Their example is `both`, and to choose it one need not name the types for its parameters, "but only to prove their existence". The same file, `:241-250`: the choice at compile time "serves purely as a performance optimization".
- `Papers/Implementation/MethodMapping.tex`, "Overloaded function dispatch including generic functions": the three tasks of the written code, and "the code generator needs to be sure that no constraint is overlooked".
- `Papers/Variance/resolve.tex` and `rules.tex`, their last word, of 2019: at which instance the chosen function runs. `Specification/basic/overloading.tex`, "Overloading Resolution", states it. `Specification/advanced/overloading.tex`, the end of "Declarations with Static Parameters", names a restriction that falls when the dispatch does this.
- In the code: `generateCall` builds the structure of each result type and never reads it. They switched off the case of R-851 in `c35aac139`.

## What is decided

- P-181: a call looks at every visible declaration that its values can reach. P-48: the instance at which the chosen one runs, bounded by the static type of the call. P-46: which one runs. P-209: both paths answer alike.
- A condition is asked at run time, where every size is a number. That is a repair and needs no word of the curator's (`../../reviews/items-685-689-690-2026-12-20.md`, section 2).
- C3's design: `../../representation-design/01-table-and-codegen.md`, 4.4 and 4.5. What a covariant type asks of it: `../../representation-design/05-variance.md`, 5.4 and the row C3 in section 7.
- P-190: no function by its name.

## What the probe has to show

1. The compiled program has one answer to "may this declaration run with these values, and at which static arguments", for a tuple held as one value or as several, any number of values, `()`, every kind of static argument, a condition, and the static type of the call. Functions, methods of both kinds and functions used as values all ask it, across components too.
2. Which of two declarations comes first is decided once, for a class's methods and for the dispatch.
3. C3 can read from it what its choice needs: for each declaration the types that it asks for and its result type. A small reader shows it, which chooses as the running program does on the cases above. C3 itself is not built.
4. For each row: ended, or what it still lacks, seen by its program on both paths.
5. A call that needs none of this pays nothing: its dispatch method's class file is the same as before, or the report says what each new instruction is for.

The interpreter's own rows on this question are not yours. Its answers are your comparison, and where it is the one that is wrong, the report says so.

## What would make the rung short

It is probably two or three rungs, and the riskiest of the four probes, since another function can run. If you cannot finish all of it, finish the rows in bold first, each group whole. What every probe hands over stands in the README.
