# Rung A of climb batch 44, run 2: what the checker accepts and the program then dies of

Base 04d3f8648b, branch wip/rung-checker-accepts-what-dies. Six steps, a commit each, then three expected failures, the specification, and the gate's list.

| step | row | commit | what is right now |
|---|---|---|---|
| 2 | R-1608 | c2844c5580 | tuples of numerals out of a `typecase` or a `label` are accepted |
| 6 | R-340, a route of R-559 | e6b21a9f75 | a tuple of a `typecase` clause's variable runs |
| 1 | R-1604 | ffb6283df8 | `Crate[\String\]` is no `Crate[\ZZ32\]`, whatever another interface declares |
| 3 | R-1609 | 2c8c944bed | a numeral out of range in a `try` with a `finally` is refused |
| 4 | R-1620 | ae7852b78a | `covariant` and `contravariant` on an object's parameter are refused, in a component and in an api |
| 5 | none | a40327c6ec | the check after a refusal is repeated only where the checker is debugged |

## 1. What was wrong, what changed, and the text that governs it

Paths below `ProjectFortress/src/com/sun/fortress/`.

**Step 1.** `TypeAnalyzer.pSubInner` compares two instances of one trait. Its guard finds the trait by its name with its api. The body then looked the static parameters up by the bare text, over every loaded api, in a set in identity-hash order. A trait of that text without static parameters left nothing to compare, so any two instances were equal. The body now asks the guard's own question, `typeCons(traitId_1)` (`scala_src/types/TypeAnalyzer.scala:266-269`). The text: "Static parameters are invariant: `C[\S\]` is a subtype of `C[\T\]` only if `S` and `T` are the same type" (`Specification/basic/trait-parameters.tex:511-513`, "Where Clauses").
The lookup by text (`TraitTable.declaredTypeCons`, `findDeclared`, and its memory) had no other caller. The revival wrote it in ee6bfcb8d4 out of the team's inline search. It is deleted. Its idea, to find the static parameters of the trait, is the line that takes its place.

**Step 2.** `Functionals.tupleJoin` had a list of forms of its own, without a `typecase` and a `label`. The patch of the trial (`explorations/perf-probes/batch-44-trials/patches/A3-1-tests.patch`, `A3-2-code.patch`) is applied as filed: `resultLeaves` gives the results, `joinInto` converts them. One thing differs from it: the patch asked that every result be written as a tuple. Now one is enough, so a call's pair may stand beside a pair of numerals. An `if` of the two compiled on the base, and a `typecase` of the two did not (section 2, `besideTyped`). Tuples that hold a `typecase` clause's name of an intersection type stay refused, by the skeptic's repair (4dfca505c0): there the program compiled and died of R-559. The text is section 4.

**Step 3.** `NumeralConversion.outOfRangeAt` took a `try` only without a `finally`. It now takes both, as `resultLeaves` does (`scala_src/typechecker/CoercionOracle.scala:769-772`). The text: "It is a static error if the numeral's value lies outside the range of that type, or rounds to an infinity there" (`Specification/basic/expressions/literals.tex:230-231`), and "The type of a `try` expression is the union of the type of the `try` block and the types of all the right-hand sides of the `catch` clauses" (`Specification/basic/expressions/try.tex:103-105`).

**Step 4.** `VarianceChecker` passed over each declaration that is no trait. `verifyObject` (`scala_src/typechecker/VarianceChecker.scala:104-116`) now refuses each static parameter of an object that has a modifier, at the parameter. The checker of apis runs it too (`compiler/StaticChecker.java:308-309`), since a client of an api reads the mark there. A trait's own places are checked in a component only, as before. The text: "an object trait type cannot be extended. Thus, an object trait type excludes any type that is not its supertype" (`Specification/basic/types-vals-vars.tex:285-288`); "its type parameters do not have variance annotations because they are always invariant" (`Papers/Variance/lang.tex:113-115`); the restart gives `covariant` to a trait's parameter (`Documentation/Specification/Prose/Language/types.tick:322-323`).

**Step 5.** The two checks stay as the team wrote them, under `Debug.isOnFor(1, Debug.Type.CHECKER)` (`scala_src/typechecker/STypeChecker.scala:570-576`). `CHECKER` is a new value beside the team's `COMPILER` and `CODEGEN`: `fortress compile -debug checker P.fss`. The usage text lists the types by itself.

**Step 6.** The patches `explorations/coordinator/evidence/climb-batch-44-run-2-patches/A/` are applied as filed. The text: "Subsumption: If S <: T then S & T = S" (`Specification/basic/types-vals-vars.tex:688`).

**Refused programs.** No program of the library, of the tests or of microGPT is hit by steps 1, 3 and 4. Both libraries compile (`library-build.sh`), and `fortress typecheck` of `MicroGptFlat`, `MicroGptApl`, `MicroGpt` and the three quick checks exits 0 under the one library. Nothing was respelled.

## 2. The tests, failing before and passing after

All six code steps were run against tests written first. In the harness on the base's code, before any edit:

    Expected failure: NumeralTupleBranchesUntypedCompiled does not link, 'Right-hand side has type OR((NaturalNumeral...'; TypecaseNarrowsVariable links and its run dies, 'Unable to read serialized data for Intersection'; TupleClauseSpreadRungG does not link, 'Error trying to close method scope'
    Expected failure: XXXNumeralJoinBeyondRange has a wrong failure: the lines 37 and 38 of its program are not among the refusals
    Expected failure: XXXNamesakeTraitInstance, XXXObjectParameterVariance and XXXObjectParameterVarianceImported compile, so each reports a wrong failure
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests NumeralTupleBranchesUntypedCompiled.test TypecaseNarrowsVariable.test TupleClauseSpreadRungG.test XXXNumeralJoinBeyondRange.test XXXNamesakeTraitInstance.test XXXObjectParameterVariance.test XXXObjectParameterVarianceImported.test

    NumeralTupleBranchesUntypedCompiled.fss:34:5-38:8: Right-hand side has type OR((NaturalNumeral[\1,10,1\], NaturalNumeral[\1,10,2\]), ...
    java.lang.Error: Unable to read serialized data for Intersection??   (TypecaseNarrowsVariable)
    TupleClauseSpreadRungG.fss:7:30-13:2: Error trying to close method scope.
    4) NamesakeTraitInstance ... Saw wrong failure. compile   (the same for 3, 5 and 6)
    Tests run: 10,  Failures: 9,  Errors: 0

The one that passes is the link of `TypecaseNarrowsVariable`. The case of a call's pair beside numerals came later, and was seen to fail on the base's code through `old-fortress.sh ... junit` (`NumeralTupleBranchesUntypedCompiled.fss:18:5-21:8`, 'Right-hand side has type OR((NaturalNumeral[\1,10,1\], NaturalNumeral[\1,10,2\]),(ZZ32, ZZ32))').

After the last edit of code, the same tests with the three new expected failures and the two older tests of variance, in one JVM: `junit.sh last ...`, "OK (24 tests)". In the first run after the change `XXXNamesakeTraitInstance` was red by a slip in its key, which lacked the api's name before the type; the refusal was right.

**Program 1 varies with the store,** so it was compiled with both interfaces compiled before and without, on both libraries. The base accepts it four times out of four (exit 0), and the change refuses it four times out of four ('has 1 error').

**Step 5 has no test,** since it changes no answer. What shows it is time: `programs/Nested10.fss`, eleven refusals one inside the other, was cut on the base after 110 s and takes 4.7 s with the change, 'has 11 errors'. With `-debug checker` it is as slow as before.

**Neighbours,** on the final code: every test of `compiler_tests/`, `library_tests/` and `other_compiler_tests/` whose program has a `typecase`, a `label`, a `try` with a clause, a modifier of variance or a tuple in a branch, 464 pass of 464; of `one_library_tests/`, 161 of 161. Unit tests: `TraitTableMemoJUTest` (2, one rewritten for the lookup that is gone), `MethodSizeJUTest` (2), `TypeAnalyzerJUTest` (4), `ReductionMemoJUTest` (3), `AnswersMemoJUTest` (5), `ExclusionMemoJUTest` (4), `DeclarationChoiceJUTest` (4), `KeptChoiceJUTest` (7), all without a failure.

**The checker's time** (P-148). The count stage, base then change, one after the other on the same machine under other rungs' load (4 CPUs, Xeon 2.10 GHz, family 6 model 207, booted 2026-12-23 14:38 UTC): 128.8 s and 130.4 s of CPU, 92 and 115 s of wall time. The two tables are equal, total 0, but for the line `#shadow` (section 6). No second pass. No new memory: nothing that a call's choice newly reads. The 563 refusal tests give the same messages with `-Dfortress.analyzer.answers.cache=false`, but for the number in a made-up name in one.

## 3. Points to report

**What step 5 changes in the messages: the number in a made-up name, and nothing else.** All 563 `XXX` tests of the prelude's four folders that compile or type check, and the 20 of `one_library_tests/`, were run on one build with the repeat (`junit -debug checker`) and without, and the texts compared test by test. One differs: `XXXOpenTypeEscapeChecker` says `Box[\E#7\]`, where the repeat made it `Box[\E#15\]`. No message is signalled by the repeat. The same tests on the base's code give the same texts as the change, but for that one, the two new lines of `NumeralJoinBeyondRange`, and the order of two files in `Compiled7.e`, which goes by the tree's path.

**The refusal of `(n, 7)` beside `(7, n)` for a `ZZ64` n breaks no sentence.** The sentence on branches speaks of numerals: "numerals there take the narrowest default that holds them all" (`Specification/basic/inference.tex:389-391` on the base). By it each 7 is a `ZZ32`, so the branches are a `(ZZ64, ZZ32)` and a `(ZZ32, ZZ64)`. The type of an `if` is the union of the two (`Specification/basic/expressions/if.tex:66-67`), and no sentence says how two names bind to a union of tuple types. Two typed pairs of those types are refused in the same way, with no numeral in sight (`programs/TypedTuplesUnlike.fss`). That the single `if c then n else 7 end` is a `ZZ64` is the checker's rule for a join, which no sentence states either. The interpreter runs both, so the difference between the paths is recorded as R-1713, contested.

**But the refusal of `(1, 2)` beside `(3000000000, 4)` breaks that sentence:** all four are numerals. It is new, R-1701, with `XXXNumeralTupleUnlikeDefaults.test`.

## 4. The specification

The sentence of `inference.tex` names every form now, with the entry `revival-numeral-results` in Appendix I, a box, and `decision-record.md` beside this file. Both paths read each form so for a numeral that is itself the result: `programs/JoinForms.fss` prints `ZZ64` for each under the interpreter, `JoinFormsCompiled.fss` compiled. The specification builds with no wrong reference (`./ant genSource && ./ant tex`, twice BUILD SUCCESSFUL, the count of warnings 0).

Sentences that the change makes false: none. `grep` of the closed rows in `Specification/` finds only the new entry's own citation of R-1608. The entry `revival-inference` says that the rule gives an intersection "by two routes" (`changes.tex:2541`); that is still true of inference, the clause's variable is no inference.

## 5. Decisions

1. **Step 2 takes a tuple that is a call's value beside a tuple of numerals.** Not taken: the patch as filed, which asks that every result be written as a tuple. Decided by the sentence that this rung writes: the numerals of `(1, 2)` are at their defaults, so both results are a `(ZZ32, ZZ32)`.
2. **Step 2 does not let unlike defaults meet position by position.** Not taken: `numeralDefault` for each position. The section keeps `(n, 7)` out, and a general meeting would let a pair with an `RR64` and a numeral through, which dies (R-1694). R-1701 records what stays.
3. **Step 4 refuses the mark in an api too.** Not taken: the component alone, which leaves a client to compile until the component of the api is compiled.
4. **Step 4 leaves a function's and a method's own parameter alone.** The mark does nothing there. R-1712 records it.
5. **Step 6 leaves the intersection where the clause's type lies above the selector's.** By the same property the variable's type is the selector's there. Rung G works on that clause's name (R-1067) from the type that the checker gives today, and the record says that this step does not change it. R-559 says what is left.
6. **R-340 closes, and its one shape that still crashes becomes R-1711.** I ran the shapes that the row names and nobody had run since: an `if` at an overloaded method's parameter, a size in a clause at `ZZ32`, and a `ZZ32` function's `try` with a numeral in its `catch` run. A size in a clause at a declared `ZZ64` crashes. The cause is another one, the coercion of a union, and it takes a new clause form with an `else` in the desugarer: not this rung's.

## 6. For the gather and the gate

- The count stage's tool keeps a copy of `StaticChecker.java`, and this rung changes the tracked file: the table's last line says `#shadow STALE`. The count itself is right, since the copy compiles and checks as before. To refresh it: in `explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java:327-328` write `if (Shell.getCompiledExprDesugaring()) {` and `VarianceChecker.run((CompilationUnit) result.ast())`, and set `STOCK_SHA` of `run.sh:79` to the merged file's.
- Test files that are gone: `compiler_tests/XXXTupleClauseSpreadRungG.fss` and `.test`; `TupleClauseSpreadRungG.test` holds their assertion.
- `explorations/compile-ladder/gate/suite-compiled.tsv` gains four programs of `ProjectFortress/tests/`: `MethodStaticArgCases`, `StringMembersPromisedWalk`, `TypecaseUndefinedArmWalk`, `TypecaseUndefinedNameInArmTypeWalk`. I tried the 58 unlisted programs with a `typecase` or a `label` under the one library. These four pass, and they pass on the base too, so no change of this rung is behind them.
- The numbers R-1701 and R-1711, R-1712, R-1713, R-1714, R-1715: `Specification/appendices/changes.tex` cites R-1701 in the entry `revival-numeral-results`, R-1713's row cites R-1701 and R-1711, and R-1715's row cites R-1713. No test names one.

## 7. Defects found

- R-1701, `XXXNumeralTupleUnlikeDefaults.test`.
- R-1711, `XXXTypecaseClauseCoercedCompiled.test`.
- R-1712, `programs/FnVariance.fss`, which holds the modifier on a type alias's parameter too. The design of variance has this refusal in its piece V1 (`explorations/representation-design/05-variance.md`, section 6).
- R-1713, `programs/TypedTuplesUnlike.fss`.
- R-1714, `XXXNumeralTupleJoinAtTypeParameter.test`, and R-1715, `XXXTupleBranchesWiderElement.test` with `TupleBranchesWiderElementLink.test`: both the skeptic's, both the same on the base.
- The rest of R-559's sixth route: `XXXTypecaseNameTupleIntersection.test` with `TypecaseNameTupleIntersectionLink.test`, and `programs/AboveSelectorTuple.fss` for a clause above the selector's type.

The first of the new expected failures was shown to work: as it is, "Saw expected failure"; with the names' types declared for one run, red, "Saw wrong failure. compile".

Other open rows cite the files that this rung edits, among them R-1621 in `VarianceChecker.scala` and R-1624, R-1627 and R-1699 in the numerals' code. They stay: the batch gives this rung six steps, and none of these rows is one.
