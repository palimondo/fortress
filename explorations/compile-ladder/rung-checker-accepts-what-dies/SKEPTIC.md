# The skeptic's record of rung A, climb batch 44, run 2

Judged head: 85381a4edb. No earlier launch. Verdict: **approved**, with the repairs below. No finding needs the judge.

## What I attacked

My programs are in `programs/`, each name beginning `Sk`. Each ran under the interpreter, compiled on the rung, and compiled on the base (`old-fortress.sh`). They hold no shared state, so I ran them at one thread; the test harness runs at four.

| program | what it tries | interpreter | the rung | the base |
|---|---|---|---|---|
| `SkJoins` | step 2: nested tuples, triples, floats, 3000000000, a try with two catches and a finally, a join inside a tuple, labels in labels, a label with exits alone, a typecase that a label ends in, a type parameter's clause | 12 lines | the same 12 lines, either library | 11 errors, 'Right-hand side has type OR((NaturalNumeral…' |
| `SkLit` | step 2: a call's tuple beside a written one, with strings, booleans, a nested triple, a variable | 10 lines | the same, either library | refused |
| `SkClauseVarA` | step 6: a clause at the selector's type, below it, at a generic type, at a type parameter, on `self`, passed on, converted into ZZ64 | `boxed 11`, `both 42`, `closed 15 26`, … | the same | refused, 'No such method AND(T,T).nm' among others |
| `SkFinally` | step 3: ten numerals out of range in a try with a finally (nested, in a pair, in a typecase, with forbid, a field, an assignment, an argument, RR32), and a numeral as the finally's own value | stops as it runs | each of the eleven refused | seven of them missed, three of the four others with an internal message |
| `SkOwnCrate`, `SkCrateApi` | step 1 where the program itself declares the plain `Crate` | refuses the second call | refused, 'is not applicable' | compiles and prints 1 for a crate of strings |
| `SkVarAlias` | step 4: the modifier on a type alias's parameter | 4 | 4 | 4 |
| `SkAbove`, `SkBeside` | step 2 with a clause's name whose type is an intersection | 3; 4 and 4 | **compiled and died** at 85381a4edb; now refused | refused |
| `SkSubTup` | a pair out of an if with a narrower element type in one branch | runs | dies | dies |

Also tried, with no finding: a numeral in range in a try with a finally (the same values on all three), top-level and field bindings, tuples of numerals at declared types, at overloads and at Any, a pattern's names in a tuple, a catch clause's name, several modifiers on one object, an object's modifier in an api beside a sound trait of the same api, and `CovObject.fss`.

## Findings and repairs

**1. A defect of the change: a program that the checker refused with a message now compiled and died.** `(e, f) = typecase d of m: Shape => (m, 2) else => (d, 3) end` for `d: Disc`, `object Disc extends Shape`, and the same with a clause at a trait beside the selector's. At 85381a4edb:

    java.lang.Error: Unable to read serialized data for Intersection??   (SkAbove, SkBeside)

The clause's name has the type `AND(Shape,Disc)`, which step 6 leaves there, and step 2 took the tuples for tuples of one type. The base says 'Right-hand side has type OR((Disc, …), (AND(Shape,Disc), …)), but left-hand side is a tuple of 2 variables.' The section settles it: a program that is refused with a message must not come to compile and die ("If 6 has to leave the branch, 2 leaves with it").
Repair, 4dfca505c0: `Functionals.tupleJoin` gives no type to tuples of a type that holds an intersection, since the compiled path has no tuple of one (R-559). The message is back. An `if` of such tuples compiled and died on the base too, and is refused now.
Tests: `XXXTypecaseNameTupleBranches` and `XXXTypecaseNameAboveTupleBranches`, expected failures, since the interpreter runs both programs. The two were first one test, which on the worker's code compiled:

    Expected failure: XXXTypecaseNameTupleBranches compiles on the worker's code, so its test reports a wrong failure (red)
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh worker ProjectFortress/compiler_tests XXXTypecaseNameTupleBranches.test XXXNumeralTupleJoinAtTypeParameter.test
    1) ProjectFortress/compiler_tests/XXXTypecaseNameTupleBranches … Saw wrong failure. compile
    Tests run: 2,  Failures: 1,  Errors: 0

After the repair: `junit.sh split …` with both, "OK (5 tests)". On the base's code `XXXTypecaseNameTupleBranches` is red, since the `if` is accepted there.
The entry `revival-numeral-results` of Appendix I names the departure.

**2. A crash that step 4 left: a size parameter with the modifier.** The parser takes `covariant` and `contravariant` at a `nat`, `int` and `bool` parameter. Where two instances of such a type have unlike sizes, or one's is inferred, the checker crashed, before step 4's refusal could come and on the base alike:

    ClassCastException: class com.sun.fortress.nodes.IntArg cannot be cast to class com.sun.fortress.nodes.TypeArg

It is `TypeAnalyzer.pSubInner`, the case of two instances that step 1 edits: it read each argument of a parameter with the modifier as a type. Settled by the team's restart: one instance is a subtype of another "if the argument instantiating each covariant parameter in the first instantiation is a subtype of the corresponding argument in the second" (`Documentation/Specification/Prose/Language/types.tick:330-338`); a size has no subtype but itself, so the two must be the same.
Repair, 989cd03506: the modifier is read at type arguments alone, `scala_src/types/TypeAnalyzer.scala:272-277`. An object's use at another size is now refused, 'is not applicable', and its declaration, where the use is right, by step 4's message; a trait's covariant size is compared as any size.
Tests: `VarianceSizeParameter`, which runs, and `XXXVarianceSizeParameterDiffers`, a refusal. `XXXObjectParameterVariance` has a size parameter too.

    Expected failure: VarianceSizeParameter does not link and VarianceSizeParameterDiffers gives a wrong failure: the checker crashes, 'IntArg cannot be cast to class com.sun.fortress.nodes.TypeArg'; XXXObjectParameterVariance passes
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh sizes ProjectFortress/compiler_tests VarianceSizeParameter.test XXXVarianceSizeParameterDiffers.test XXXObjectParameterVariance.test
    Tests run: 4,  Failures: 3,  Errors: 0

**3. A sibling of step 2 that stays, the same on the base (R-1714).** An argument whose results are tuples of numerals, at a type parameter, keeps the numerals' own types: `first(if k = 1 then (1, 2) else (3, 4) end)` for `first[\S, T\](p: (S, T)): S` stops the code generator, 'Error trying to close method scope'. The place is `Functionals.preDefault`, not the join. Row and `XXXNumeralTupleJoinAtTypeParameter.test` (de4ad2782f).

**4. A defect met beside step 2, the same on the base (R-1715).** `(a, n) = if k = 1 then (Disc, k) else (s, k) end` for `s: Shape` compiles and dies, 'IncompatibleClassChangeError': a `ConcreteTuple⟦Disc,…⟧` is no `Tuple⟦Shape,…⟧` at run time. With numerals in the place of `k` the checker refuses the binding, on the base too, and that stays: with one of the pairs a call's, it would die alike. Row, `XXXTupleBranchesWiderElement.test` and its link test (de4ad2782f).

**5. Corrections of the record** (de4ad2782f, 8ec1f935a4). R-1712: the checker takes the modifier on a type alias's parameter too, and `FnVariance.fss` holds it. The line of R-559 and the text on F-380 say what finding 1 changes. The promoted test `TupleClauseSpreadRungG` pointed to a record and to a row; it now says what it checks.

## The questions

- **Is it right?** With repairs 1 and 2, yes. The kept answers of a call's choice need no new place in their key: `Functionals.shapeOf` gives no shape to an argument that is a join (`mayDefault`), so such a call is decided anew each time.
- **Did the test come first?** Yes, by the worker's transcript: the first run is of 03:13 UTC, "Tests run: 10, Failures: 9", with its `Expected failure:` lines echoed in the same call, before the first edit of code at 03:13:46; the last run, after the last edit, is of 04:17, "OK (24 tests)". The case of a call's pair was seen to fail on the base's code at 03:26, "Tests run: 2, Failures: 2".
- **Does each test say what the specification says?** Yes. `XXXNumeralTupleUnlikeDefaults` reads the sentence position by position, which its reason in Appendix I gives: a variable has one type, so the numerals that it can hold take one default.
- **Is it where it belongs, and complete?** Step 1's lookup by bare text had no other caller; the other comparisons by text in `TypeAnalyzer.scala` (`:308`, `:918`, `:955`) decide no subtype test wrongly by my reading; no run shows one. Step 3's function is the only one that read a try with its finally. Step 4 left a crash at an object's or a trait's size parameter with the modifier: finding 2. An `opr` parameter with it is a syntax error.
- **Is it the smallest change, and is it fast?** `tupleJoin` lost fifty lines. It converts a tuple twice at each level of tuples nested in joins, so 14 levels double the work 14 times: about two seconds, measured with a program of that depth. No real program has it; left.
- **Has a loud failure become a quiet value?** No. One became a later and worse one: finding 1.
- **Is the record true?** The cited lines of the specification, of `Papers/Variance/lang.tex` and of `types.tick` say what the report says. R-1713 is rightly contested.
- **The count stage,** base then the worker's commit, one after the other: 163.1 s and 165.3 s of CPU, total 0 on both, the tables equal but for `#shadow`, the two outputs equal but for the trees' paths. The tables are those of the worker's commit; after my repairs I ran it no more. Both libraries were compiled again with repair 1 (`library-build.sh`), and `fortress typecheck` of `MicroGptFlat`, `MicroGptApl`, `MicroGpt` and `MicroGptData` exits 0 under the one library.

After repair 1: every test of `compiler_tests/` with Tuple, Typecase, Numeral, Label, Untyped, Variance or Namesake in its name, "OK (231 tests)"; of `one_library_tests/` with Tuple, Typecase, Numeral, Label, Branch or Pair, "OK (123 tests)". After repair 2, with both libraries compiled once more: every test of `compiler_tests/` with Varian, Generic, Covari, Size, Nat, Namesake or StaticParam in its name, with a dozen of the first list, 341 tests; the one failure was a run test that I had listed without its link test, and the two together pass, "OK (12 tests)" with ten others. The specification builds, with 0 wrong references.

## For the gather

**One line of `Misc.met`, once rungs A and G stand on one tree.** Rung G's report asks for it too (its R-1718). A clause above the selector's type gives its name the selector's type, by the same property as step 6 ("If S <: T then S & T = S"). Rung G stores the name at that type; without G's `clauseNameType` the class fails verification, so the line can stand on neither branch alone:

    private def met(clause: Type, selector: Type): Type =
      normalize(if (isSubtype(clause, selector)) clause
                else if (isSubtype(selector, clause)) selector
                else NF.makeIntersectionType(clause, selector))

Tried: this line and G's commit 3ead019691 compiled into a scratch folder before this tree's build. `SkAbove` prints 3, `AboveSelectorTuple` 4, `XXXTypecaseNameAboveTupleBranches` and G's `XXXTypecaseTupleNameAboveSelector` PASS, and of the 168 tests of `compiler_tests/` whose program has a `typecase`, only two change: `XXXTypecaseNameAboveTupleBranches` and `XXXTypecaseClauseNameAboveSelector`, both because the program now runs. A selector of a union type under a clause above it crashes with the line and without it (R-367, 'not yet implemented', and a ClassCastException in the code generator).
With the line, `XXXTypecaseNameAboveTupleBranches` and `XXXTypecaseTupleNameAboveSelector` lose their `XXX` and get `link`, `run` and `run_out_contains=PASS`; R-1718 closes in its first half; and R-559's sixth route is left at a clause beside the selector's type.

**The other points of REPORT.md, section 6, stand:** the count stage's copy of `StaticChecker.java`, and the numbers of the new rows, now R-1701 and R-1711, R-1712, R-1713, R-1714, R-1715.
