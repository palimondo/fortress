<!-- Brief of a probe for the probe session, 31 December 2026: what a function takes, asked once in the checker, the root of 32 open rows. Read README.md in this folder first. -->

# What does a function take?

Branch `probe/takes`. The checker's half of roots 1 and 4 in `../../reviews/roots-2026-12-31/REPORT.md`.

## What goes wrong

The programs are in `programs/`, run on 31 December, compiled on the one library. `n` is a `ZZ32`.

    three[\T\](a: T, b: T, c: T) = "three values"
    three(n, n, n, n)                                    compiled: "three values"

The fourth value is dropped, without an error. The interpreter refuses the call. (`TakesTooMany`)

    take(xs: ZZ64...)     = "numbers"
    take(a: ZZ64, b: Any) = "a number and anything"
    take(n, n)                                           compiled: refused as ambiguous

At two values the first asks for two `ZZ64`, so it is the more specific one, and the interpreter runs it. (`TakesPairOrMany`)

    coerce[\U\](x: Tag[\U\]) where { U extends Shape }   (in the object Word)
    v: Word = Tag[\Octet\](Octet)                        compiled: converts

`Octet` is no `Shape`. The interpreter refuses. (`TakesFalseCondition`)

`TakesSizeOfBound` and `TakesWhereVariable` are good calls that the checker refuses, since it does not find the size that a bound or a `where` clause names.

## Why it matters

Whoever reads a declaration has to know the same few things: how many values it takes, of which types, for which static arguments, under which condition. The checker puts them together anew at each place, and each place forgets another one. The code generator and the run time ask it too, the unboxing will ask it for every parameter, and the interpreter gets this checker one day. What is wrong here would then be wrong everywhere.

## Where it is decided today

- By file and line: `../../reviews/roots-2026-12-31/evidence/places.md`, "How many values a call hands over", 1 to 10, and "Whether a condition holds", its part on the checker.
- The twelve functions that rebuild a declaration's header, the five that rename its variables, and the two maps beside it: `../../reviews/architecture-debt-2026-12-22/evidence/checker.md`, finding 5. That study also proposes a cure. It was read and not tried, and it did not know most of these rows.

**The rows.** The number of values: R-691, R-805, R-1048, R-1315, R-1331, **R-1510**, R-1544, R-1553, R-1581, R-1776, R-1849. The condition and the variables of a `where` clause: R-682, R-751, R-756, R-831, R-1238, R-1370, R-1716, R-1732, R-1752, R-1753, R-1755, R-1756, R-1825, R-1852. And in compiled code, where a static argument that the checker found, or did not find, is missing: R-867, R-1369, R-1430, R-1689, R-1742, R-1743, R-1851. R-1510 is wrong without an error.

## What the team meant

- `Specification/basic/overloading.tex`, "Applicability to Named Functional Calls": a functional has a single parameter, which may be a tuple. "Applicability for Functionals with Varargs and Keyword Parameters": a declaration is as if there were one for each number of arguments, and "we do not expect a real implementation to actually expand these declarations at compile time".
- `Specification/basic/functions.tex`, "Function Applications": case by case, what `()`, one value and a tuple may be given to.
- `Specification/basic/trait-parameters.tex`, "Where Clauses", and their calculus with such clauses, `Specification/appendices/calculi/where/`.
- Their own complaint in the code, at the head of `scala_src/types/TypeSchemaAnalyzer.scala`: types and type schemas are not told apart, and "if we were to rewrite the front end fixing this would be a high priority".

## What is decided

- P-45, P-152, P-157: how declarations with static parameters are compared, and when they exclude each other. P-46, P-48: conversions, and a type parameter that nothing fixes. P-181: no order of lines decides.
- P-151: which forms of `where` are built. P-55: sizes are compared as they are written. That the rules of overloading themselves read a size condition is parked (`../../reviews/items-685-689-690-2026-12-20.md`, section 2).
- What a written number becomes is not yours. It waits for item 711. Where a row meets a number (R-1510, R-1581, R-1849), only the number of values is asked here.

## What the probe has to show

1. The checker asks one place what a declaration takes, for functions, for methods of both kinds, for constructors and for coercions. Each reader that still answers by itself is named, with its reason.
2. That place has room for what the team specified and nobody has built, the keyword parameters (P-198). They are not built here.
3. The code generator can read from it what a declaration takes at n values. The probe `dispatch.md` needs that: README, "Where two probes meet".
4. For each row above: ended, or what it still lacks, seen by its program on both paths.
5. No other verdict changes. The count and distance tables and the class files of both libraries stay as they are, but for what a named row explains.
6. The checker has not become slow (P-148, P-212).

## What would make the rung short

It is probably more than one rung. Then the first changes no verdict at all, so that comparing the class files is its whole proof, and the later ones each end the rows that they name. What every probe hands over stands in the README.
