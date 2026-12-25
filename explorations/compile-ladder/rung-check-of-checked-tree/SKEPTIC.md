<!-- The skeptic of rung J of climb batch 46: four programs that the change broke, each mended with a test: two lost casts, a coerced case that stopped the compile, and an opened type that the check of the tree refused. Approved. -->

# Skeptic's report on rung J, `rung-check-of-checked-tree`

**Verdict: approved, with four repairs of the code.** The design is right. The worker's head `0944bb98d3` still broke four kinds of valid programs that ran on the base, or compiled and ran up to one call. All four are mended, each with a test that failed on that head. They run on rung C's tree too, with all the pieces, where this rung's side of the one conflict goes. Paths without a folder are under `ProjectFortress/src/com/sun/fortress/`.

## What I attacked, and how

**Random programs.** Three generators nested the constructs that pass a value on: `atomic`, `do`, a local declaration, a local function, `if`, `typecase`, `try`, `label` with `exit`, `case`, a function expression called on the spot, names with and without a type, a `var`, a pair taken apart, a call's argument. At the leaves stood values, ascribed values, and calls of ascribed, generic and plain functions.

1. Pairs, objects and functions, in plain functions.
2. `self`, the type parameter `T` and a second parameter below it, in the methods of a self-typed trait and of a trait that lists its type.
3. `ZZ32`, `ZZ64`, numerals and a number type of the program's own, which convert into one another, also in pairs and as functions.

Each program checks its values against those that the generator computed. A program that failed ran on the base build too, cut into single functions.

| Code | Functions | Fail here and not on the base |
|---|---|---|
| the worker's head, prelude, generator 1 | 600 | 2: findings 2 and 3 |
| mended, prelude, 1 to 3 | 360, 390 and 200 | none |
| mended, the one library, 1 to 3 | 160, 120 and 60 | none for 1 and 2. For 3, three functions of finding `NEW-J-3` and one refused clause, not run on the base |
| rung C's tree with this rung's head merged in, prelude | 200, 180 and 60 | none that does not fail on this tree too |

**Written programs**, some sixty, each a construct at a rare shape: assignments through a setter, a subscript, a field of a generic object, a tuple; opened types and sizes; bounds of several types; sizes with arithmetic; `throws`; an api with its component and a user of both; overloaded and generic functions as values; coercions of unions, pairs and functions; `self` in traits that list a type, a generic type or a sized type; arrays, lists, big operators and `if x <- m` against the one library. Those that did not run ended alike on the base.

**The library's other components and the demos**, 139 files, compiled against the one library: the check stops `Library/SetClosure.fss` alone, as the report says.

## Findings and repairs

1. **A union's cast was lost** (`compiler/codegen/CodeGen.java`, `heldAboveDeclared`). The patch dropped the branch for a union, since a typecase has the join of its clauses' types now. The join can be a union: of a clause's name, met with the selector's type parameter, and a value of a parameter below that one. `typecase x of y: Marked => y; else => u end` at `X`, with `u: U`, `U extends X`, ran on the base. On the worker's head: 'VerifyError: Bad return type ... Type Marked is not assignable to Num', and so for an `if`. Repair: `d4ab90f2fe` puts the branch back, and `18dbe67e95` moves it, so that it merges with rung A's line. Test: `TypecaseNameBesideParameterRun`.
2. **A clause that ends in a call of an ascribed function lost its cast** (`CodeGen.castResult`). `String => (pairOf typed (ZZ32 -> (Shape, Any)))(3)` ran on the base, and died: 'IncompatibleClassChangeError: Class ...ConcreteTuple...Disc...FZZ32 does not implement the requested interface ...Tuple...Shape...Any'. It is the worker's own finding at a place that he did not try: the call leaves its value at the function's range. Repair: `d90ae55312`, `CodeGen.leftAt`. It also cures the same call as a function's body, which the base has wrong. Test: two cases in `TypecaseArmAscribed`.
3. **A coerced `case` stops the compile** (`compiler/desugarer/CaseExprDesugarer.java:51`). `case n of 3 => typecase o of String => n; else => n end; else => wide end` at `ZZ64` ran on the base. On the worker's head: 'java.lang.Error: Desugarer found no case clauses in a case expression, please report.' `forCaseClauses` empties the node's own list, and the coercion of a union holds the node once for each type of the union. On the base the plain form stopped so already, `case n of 3 => n; else => wide end`. A clause that is a typecase escaped, since its type was a union of one type. Repair: `78a8df9efd`, a copy of the list. Test: `CaseCoercedCompiled`, whose plain case fails on the base too.
4. **The check refused an opened type at an operator and a method** (`compiler/TreeCheck.java`, `OPEN`). The list had `FnRef.argument` for a type that the checker opens, as `E#22`, since `List` could not compile otherwise. A program's own operator or method in the place of the function was refused: 'OpRef.argument has a static argument of which there is no class: E#25'. On the base such a component compiles and runs up to that call (R-1430). Repair: `12b7fac644`, the two kinds beside the first. Test: `OpenTypeCallsCompiled`, which passes on the base.
5. **Not this rung's.** A `case` in a generic function stops the compile on the prelude too: R-1480 gets a new line, and its first test, `XXXCaseOfTypeParameters` (`c4aa1a0ee8`). A numeral in a pair that a label's only `exit` gives keeps its own type: `NEW-J-5`, with `programs/ExitNumeralInTupleAlone.fss`. Rung C's tree runs it, so there is no expected failure for it (`f2406d5e75`).
6. **The report and the record** said what findings 1, 2 and 4 made untrue, and the record lacked the calls of R-1430. Corrected in `836b07e1bb`.

None is contested: `typecase.tex`, "Typecase Expressions", and `type-annotation.tex`, "Type Ascription", make the programs valid, the base runs them, and the worker argued for none of the four.

**The failing run**, on `0944bb98d3`, with the failures written down before it:

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh red1 ProjectFortress/compiler_tests TypecaseArmAscribed.test TypecaseNameBesideParameterRun.test CaseCoercedCompiled.test OpenTypeCallsCompiled.test
    Tests run: 8,  Failures: 6

The two links that passed are those of the first two, which die when they run.

**The passing run**, on the code of `18dbe67e95`, the last commit that changes code:

    ONE_JVM=1 .../junit.sh green ProjectFortress/compiler_tests <every .test file of the rung, the four programs of climb batch 45, XXXApiContractApplied, and seven more of a typecase, a case and self>
    OK (46 tests)
    ant testOnly -DtestPattern=TreeCheckJUTest
    Tests run: 19, Failures: 0, Errors: 0

The four tests pass under walk too.

## The questions

- **Is it right?** With the repairs, by the above.
- **Did the test come first?** Yes. The transcript holds the worker's foreseen failures before the run of the patch's tests on the base (16:26:09), and the logs of the failing runs of the two tests of the mend before the edit of `CodeGen.java` (17:01 and 17:04).
- **Does each test say what the specification says?** I read the cases of `TypecaseArmAscribed`, `AscriptionPassedOn` and the three expected failures against the texts that they cite. They hold. `type-annotation.tex` also says that an ascription does not affect the dynamic type of the value: the cast converts a pair to the class of the ascribed type, and a program sees no difference.
- **Is it where it belongs, and complete?** The rules of `TreeCheck` stand in one place, and I found no kind that a valid program breaks beside those in `OPEN`. The mend of `castResult` knew one of two shapes (finding 2).
- **The smallest change, and no needless cost?** Yes. For P-212: `TreeCheck.functional` looks at the type of every candidate that a reference holds, so its work grows with the declarations of one name. It is two look-ups by identity for each candidate, twice in a compile, and no subtype question.
- **Has a loud failure become a quiet value?** No. The refused kinds stop the compile. With finding 4 a call that no class can serve dies when it runs, loudly, as on the base.
- **Is the record true?** Yes, with the corrections. I opened the places that it cites in `Library/FortressLibrary.fss`, `typecase.tex` and `type-annotation.tex`. The 14 classes that differ from the base's in the two libraries are still those 14 with my repairs (`byte-oracle/jarcmp.py`).
- **The branch holds the patch and nothing else unexplained**: `git diff cf672c4f42 0944bb98d3 -- ProjectFortress Library` shows the worker's mend and tests alone.

No count, no distance and no timing ran, as the section says. The checker's Scala is the worker's: I changed no line of it.

## For the gather

- The head merges with E, P, M, A, R, S and F without a conflict, as they stand now (`git merge-tree --merge-base=cf672c4f42`). With C there is the one conflict in `CodeGen.java`. **C's side stands**: `passedOn`, `leftAt` and the branch for a union in `heldAboveDeclared` go, with the import of `LetExpr`. The file is then C's own.
- I built that tree in a scratch folder. The tests of this rung passed there: `AscriptionPassedOn`, `TypecaseArmAscribed`, `TypecaseNameBesideParameterRun`, `CaseCoercedCompiled` and `OpenTypeCallsCompiled`, and the expected failures `XXXCaseInCase`, `XXXAscriptionInAscription`, `XXXArrowResultsCoerced` and `XXXCaseOfTypeParameters` fail as they expect.
- If C lands, `NEW-J-4` and `NEW-J-5` go into no ledger.
