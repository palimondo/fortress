# Rung E: the export check, two apis satisfied by one definition, one api's errors in another's, and where clauses

All four steps are in, each a commit of its own; the code is `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala` alone, at `cb1150508b`, which the lines below cite. `SKEPTIC.md` has what came after: three repairs, one of them in `IndexBuilder.scala`. No component of the library, no test of the team's and no program of microGPT is refused by any of them.

| step | row | commit |
|---|---|---|
| 1, one definition for two apis | R-1605 | `e61312ba0d` |
| 2, one api's errors in another's | R-1606 | `cb2a5ca938` |
| 3, a method's where clause | R-1656 | `f260cc272e` |
| 4, an extends entry's where clause | R-1657 | `cb1150508b` |
| a defect found, its expected failure | R-1733 | `32d172669a` |

## Step 1: one definition that satisfies two declarations

**Wrong.** `checkExports` recorded an exported name only inside the test that it is recorded already, so never, but for types. **The passage:** `Specification/basic/components/intro.tex:41`, in a draft note: "A definition in a component must not match more than one declaration in exported APIs."

**Changed.** `satisfies` (`ExportChecker.scala:139`) takes a definition of the component and the declaration that it satisfies, and keeps for each definition the declarations seen so far, each with its api and known by its place in the source. A second one is the error, in the team's words. A function is its own key (`:246`, and `:207` for an api's variable of an arrow type); a variable, a type, a dimension and a unit go by kind and name, since a component has one of each. The six blocks are gone. The block for `opr` parameters goes without a successor, as the section says.

This starts from the trial's patch, `perf-probes/batch-44-trials/patches/E1-2-code.patch`, and departs from it at one point. The trial kept the team's exception, "related via containment". An api that comprises two others is exported together with both (`scala_src/linker/ExportExpander.scala`), and the exports are read in the order of their names. So where the containing api came first by name, it hid the two behind it: `WholeTrait` comprising `WholeTraitA` and `WholeTraitB`, each with `trait Held`, was accepted, for the trait too, on the base. Three things replace the exception:

- a declaration is the same one where its place is the same, which covers an api and its part, and two apis that share a part;
- the apis that comprise others are read last, so that the message names the two apis that declare;
- an api's constituents count with their own constituents (`withConstituents`, `:119`), where `ExportExpander` adds one level.

A trait that the component lacks is no longer also listed as satisfied twice.

**Tests**, in `ProjectFortress/compiler_tests/`. Refused: `XXXExportOneDefinitionTwice` (a function, a variable, a function for a variable of an arrow type, a type alias) and `XXXExportWholeOfTwo` (two apis inside one inside the exported one). Accepted: `ExportTwoDefinitionsOneName` (two functions `area`; two traits with `opr OP`), `ExportTwoWholes`, `ExportWholeAndPart`.

## Step 2: each api's own errors

The lists of missing, multiple and wrong declarations are made inside the loop over the apis (`:130`). The specification is silent on the message; what decides is that the error names the api whose declarations it lists. Test: `XXXExportErrorsOfEachApi`, with an error in each of the three lists and a third api that has none: 4 errors, where the base gave 7.

## Steps 3 and 4: the where clauses

**The passage:** `Specification/basic/components/source-code.tex:392-405`: a trait or object declaration is satisfied by "a declaration that has the same header", and an exported abstract method by "a method declaration with the same header, apart from the modifier abstract". A function and a concrete method are satisfied by "a set of" declarations "the union of whose parameter types is the parameter type of the exported declaration" (`:356-361`, `:432-437`). A condition on a static parameter narrows the parameter type, so a function without its api's clause does not satisfy it.

**Changed.** `equalFnHeaders` compares the two clauses, and so does `equalTraitTypeWheres`, both by `equalOptWhereClauses`, which climb batch 42d wrote for a trait's own clause. `equalFnHeaders` serves functions and methods alike, so a function's clause is compared too; R-1656 names only the method's. Three places beside it read a getter or a setter and skipped its clause: a field stands for a getter, or a getter and a setter for a field, only without one (`:1199`, `:1246`, `:1260`).

**The order of the constraints.** For a function, and for a method that the api does not declare abstract, the constraints may stand in any order. For an abstract method and a trait's header they may not, as the check of 42d has it.

**Tests.** `XXXExportMethodWhereClause`: an abstract method without the clause, a concrete one that adds it, a field for a getter with a clause, a getter and a setter with a clause for a field, a function without it, a function at another size condition; and with the same clause a trait, and in another order a function, not refused. `XXXExportTraitWhereClause` has a trait without, an object with, and a trait with the same clause of an extends entry.

## The failing run

On the base's build, before any edit of the code:

    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests XXXExportOneDefinitionTwice.test XXXExportWholeOfTwo.test ExportTwoWholes.test ExportTwoDefinitionsOneName.test ExportWholeAndPart.test XXXExportErrorsOfEachApi.test XXXExportMethodWhereClause.test XXXExportTraitWhereClause.test

    Expected failure: XXXExportOneDefinitionTwice: wrong failure, only (A.Num,B.Num) listed; half, level, third not
    Expected failure: ExportTwoWholes: refused for Held; ExportTwoDefinitionsOneName and ExportWholeAndPart pass
    Expected failure: XXXExportErrorsOfEachApi: 8 errors, not 4, secondOnly's error lists firstOnly too
    Expected failure: XXXExportMethodWhereClause: 'Saw wrong failure', the component compiles
    Expected failure: XXXExportTraitWhereClause: Lab and Tag alone are listed, not Cond and Leaf

    1) ExportOneDefinitionTwice ... Saw wrong failure. compile
    3) ExportTwoWholes ... Must satisfy FAIL or fail should not appear in output compile
    4) ExportErrorsOfEachApi ... Saw wrong failure. compile
    5) ExportMethodWhereClause ... Saw wrong failure. compile
    6) ExportTraitWhereClause ... Saw wrong failure. compile
    Tests run: 8,  Failures: 6,  Errors: 0

Each failed as said, but for a count: the base gave 7 errors, since it prints two equal ones once. The sixth, `ExportWholeOfTwo`, failed for another cause than the one expected. Its two apis declared one function `half(x: ZZ32)`, and an api that contains two equal functions is refused by itself: 'There are multiple declarations of half with the same parameter type: ZZ32'. The test now has a trait, a variable and a variable of an arrow type, and failed on the base as expected:

    Expected failure: XXXExportWholeOfTwo: 'Saw wrong failure', the component compiles
    1) ExportWholeOfTwo ... Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

After that run two things of `ExportMethodWhereClause` changed: the function `equal` states its two constraints in the other order, and the pattern allows the space in `wider[\nat n\]`, over which the first run on the new code had failed. The changed component, on the base's code, still compiles with rc 0 (`old-fortress.sh <base> <caches> compile ExportMethodWhereClause.fss`).

## The passing run

On `cb1150508b`'s code, built, with both libraries compiled by it (`library-build.sh`):

    junit.sh final ProjectFortress/compiler_tests <the tests above, every other test there of a component that exports an api of its own, SizeConditionsCompiled>
    OK (61 tests)
    FORTRESS_LIBRARY=one junit.sh final-one ProjectFortress/one_library_tests Compiled5.ax.A.test NatExportChecker.test OmittedMethodReturnTypeFromApi.test VarargsReturnFromApi.test
    OK (9 tests)

`CrossComponentDispatchGenericBelow` and `CrossComponentDispatchOwnGenericBelow`, whose api has a function with a where clause, pass in a third run.

`XXXExportHeaderOrder`, the one new test of a defect, prints 'Saw expected failure' in the run above; with the types in the api's order, for one run, it is red: 'Saw wrong failure. compile'.

## The points to report

**A component of the library or a test of the team's that 1, 3 or 4 refuses: none.**

- The prelude's five components and the one library's fourteen compile under the new check, and the count stage reaches `FortressLibrary`'s own export check with `#total 0`.
- The tree has 57 components that export two apis or more. 42 of them, microGPT's programs among them, export one api and `Executable`, and none of those apis declares `run`; the ones outside the test folders were read and not compiled. The other 15 are `Compiled1.i`, the team's test of the refusal, green as before, the 9 programs of the trial and the review, and 5 tests of this rung.
- The components whose own or whose api's text has a `where` clause outside a comment: `FortressLibrary` (`atMost`, the same in both), `List` and `PureList` (an extends entry, the same), `NatReflect` (a comprises clause), `CrossDispGenBelow`, `SizeConditionsApi`, `UserZZ128`, the same each.

## The checker's time (P-148)

One run of the count stage each, one right after the other: `explorations/coordinator/tools/checker-count/run.sh`.

| | real | user |
|---|---|---|
| base, `04d3f8648b` | 161.5 s | 170.7 s |
| change, `cb1150508b` | 118.2 s | 155.0 s |

Machine: 4 processors, Intel Xeon at 2.10 GHz, family 6, model 207, up since 2026-12-23 14:38:23, load 15 at both starts; JDK 25, `FORTRESS_THREADS=1`. The change is not slower, so there is nothing to mend. The two tables are equal, and so are the two `run.txt` once each tree's path is one word. The rung keeps no answer and adds no state that outlives one component.

## Decisions

- **A declaration is known by its place, and the exception by containment goes.** Not taken: the trial's form, which keeps the exception and accepts `ExportWholeOfTwo` by the order of the names. The team's sentence decides: two declarations are matched there.
- **The nested constituents are added in the check.** Not taken: `ExportExpander` adds them for every phase, which would change what a component is taken to export; no such need was seen.
- **A function's where clause is compared like a method's.** Not taken: the method's alone, in the row's words. The text's parameter type decides.
- **The constraints of a function or a concrete method in any order.** Not taken: the trait's strict order for all, which would refuse valid programs that compile today; and no order for the trait, which would change what 42d decided for the header.
- **A type alias in a method's clause is not compared** (R-1732). Not taken: keeping the alias in the tree, as 42d does for a trait's own clause. More than twenty places read a function's clause, and a conditional extension is known by a clause that holds only `extends` constraints (`staticenv/KindEnv.scala:256`), so it is a change of its own.

## Defects found

- R-1732: a type alias in the where clause of a method or of an extends entry is not compared. No gated test can hold a refusal that is missing; the probe is in the row.
- R-1733: a header whose extends, excludes or comprises clause lists its types in another order is refused, which the footnote at `source-code.tex:394-399` allows. Test: `compiler_tests/XXXExportHeaderOrder.test`.
- R-1227, a row since 2 December (first written here as a new row, NEW-E-3): `fortress api` writes the definitions that another exported api declares, as `run`, into the api. Step 1 now refuses such a component, which compiled before. The Working Draft's text left them out: "that are not declared in other APIs exported by C" (`Specification-1.0-frozen/preliminaries/overview.tex:449-452`). The revised text describes the tool as it was. The tool is what is wrong; its repair is in `ApiMaker.java`, with the sentence of `Specification/preliminaries/overview.tex`, "Automatic Generation of APIs", and the entry `revival-environment` of Appendix I.

## Sentences of the specification made false

None. `grep -rn '1605\|1606\|1656\|1657' Specification --include=*.tex` prints nothing, and no revision or note speaks of the where clauses of a method or of one definition for two apis but `intro.tex:41`, which holds. That sentence stands only in a draft note, so a release build does not state the rule that the checker now applies to functions and variables.

## For FACTS, the ledger, the revival's changes

F-612 and the entry on one definition for two apis in FACTS; the rows R-1732, R-1733 and R-1734.
