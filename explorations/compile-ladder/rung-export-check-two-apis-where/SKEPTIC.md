# Rung E, the skeptic: the export check, two apis satisfied by one definition

Verdict: **approved**, with three repairs of code, each with a test that failed on the worker's code `044fa3646e`. Nothing is contested. The programs below were mine, in the tree's `tmp/`; what is worth keeping of them is in the tests.

## What I found, and what I did

**1. The new tests failed in one order of the suite.** `ExportWholeAndPart.test` before `ExportTwoWholes.test`, in one JVM, on the worker's code:

    . compile ProjectFortress/compiler_tests/ExportWholeAndPart  OK (time = 3144ms)
    . compile ProjectFortress/compiler_tests/ExportTwoWholes ProjectFortress/compiler_tests/ExportTwoWholesB.fsi:1:34-51:
        Undefined API in comprises clause: ExportTwoWholesPart
    Tests run: 2,  Failures: 1,  Errors: 0

The worker ran them in the other order; the suite shuffles its files by the clock (`FileTests.java:1274-1295`). The two share the api `ExportTwoWholesPart`. The cause is older than the batch: `IndexBuilder.buildApis` looked for an api's constituents only among the apis that it was making, so an api that comprises one that an earlier compile had kept was refused, on both paths: old code, walk, `Kuse.fss` run, a comment added to its api `Kwol comprises { Knar }`, run again, 'Undefined API in comprises clause: Knar', rc 255. Now it takes such a constituent from the environment; new code, the same steps, 'PASS' both times. Repair: `25bf960fcc`. Test: `ExportKeptWhole.test`, which compiles two components in a fixed order, and `ExportWholeAndPart` then `ExportTwoWholes`, which pass in that order now.

**2. One function that satisfies two declarations was still accepted where a wider function of its name covers it.** The check read only the declarations that no other covers. With `T1 comprises { O1, O3 }` and `T2 comprises { O2, O3 }`, api `DiaA` declares `f(x: T1)` and `f(x: O3)`, api `DiaB` `f(x: T2)` and `f(x: O3)`, and the component each of the three once: rc 0 on the worker's code, 'Multiple declarations: {(DiaA.f,DiaB.f)}' now. `components/intro.tex:41` settles it: the definition `f(x: O3)` matches two declarations. Repair: `22ec28395c`. Test: `over` in `XXXExportOneDefinitionTwice`.

**3. Two functions of one name that serve two apis were refused where one lies below the other.** Api A `size(x: Object)`, api B `size(x: ZZ32)`, the component both: 'does not define all declarations in ...B. Missing declarations: {size(x:ZZ32):ZZ32'. The section names this family as valid, 'where two functions of the component serve them'; its own example has two types that exclude each other. `source-code.tex:356-361` satisfies the declaration by the component's equal one, and the sentence that the check quotes for the refusal, "it is not permitted to export some of them and not others" (`:481-485`), does not apply, since both are exported. The same on the base, so it was no regression. Now a function hides those that it covers only where no exported api declares it. Still refused, as before: an api that declares the narrow function alone while the component keeps the wide one to itself (`CoverNarrow`), and the narrow declaration with the wide function alone (`CoverOne`, `GenOne`). An importer of an api that comprises both prints '2 1 2' compiled and under walk. Repair: `1a5233b462`. Test: `size` in `ExportTwoDefinitionsOneName`.

**4. A second row for one gap.** NEW-E-3, that `fortress api` writes `run`, is R-1227. The row is out, and R-1227 has its whole new line in `record.md`, with the refusal that step 1 adds.

**5. A defect found, older than the batch:** a component cannot export a compound api, or an api and its constituent, where a signature or a header names a type of the api: `held(x: ZZ32): Held` is 'missing' in one of the two, since the check compares the names of the apis. So of the section's valid case "one contains the other", only such programs compile as name none of the api's types; the worker's three tests are of that kind. Row NEW-E-4, test `XXXExportWholeOwnType.test`, an expected failure; with the type taken out of the signature for one run it was red, 'Saw wrong failure'. Its repair is a change of its own: every comparison of a name in the check would need to know the exported apis.

**6. The order of bounds.** Step 3 leaves the constraints of a function's clause in any order, but not the types within one: `where { T extends { M2, M1 } }` for `{ M1, M2 }` compiled on the base and is refused now. A static parameter's own bounds have always been compared so. It is the list compared by place of NEW-E-2, and that row now says so.

The failing run of the three tests, on the worker's build, before my edit was built:

    Expected failure: ExportTwoDefinitionsOneName: 'Missing declarations: {size(x:ZZ32):ZZ32' for ExportTwoDefinitionsOneNameB
    Expected failure: XXXExportOneDefinitionTwice: 'Saw failure, but did not satisfy', the pair of over is not listed and over is missing for B
    Expected failure: ExportKeptWhole: ExportKeptPart compiles, ExportKeptWhole is refused, 'Undefined API in comprises clause: ExportKeptPart'
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skbase ProjectFortress/compiler_tests ExportTwoDefinitionsOneName.test XXXExportOneDefinitionTwice.test ExportKeptWhole.test
    Tests run: 4,  Failures: 3,  Errors: 0

each for the reason given. A first form of `ExportKeptWhole` had a function that answers its api's trait; it met finding 5 on the new code, and has a function over `ZZ32` now. That form failed on the old code too, by the message above.

The passing run, on the built code of `25bf960fcc` with both libraries compiled by it:

    junit.sh skfinal ProjectFortress/compiler_tests <the worker's 51 files, ExportKeptWhole, XXXExportWholeOwnType, CrossComponentDispatchGenericBelow, CrossComponentDispatchOwnGenericBelow>
    OK (68 tests)
    FORTRESS_LIBRARY=one junit.sh skone ProjectFortress/one_library_tests Compiled5.ax.A.test NatExportChecker.test OmittedMethodReturnTypeFromApi.test VarargsReturnFromApi.test
    OK (9 tests)

`MethodSizeJUTest`, run alone: OK (2 tests).

## The questions

**Is it right?** Programs that found nothing, each compiled on the old code and the new:

| program | old | new |
|---|---|---|
| two traits, one in each api, each with `mark(self): ZZ32 = 1` | rc 0 | rc 0 |
| `(a, b): (ZZ32, ZZ32) = (1, 2)`, `a` in one api and `b` in the other; `export { A, A }` | rc 0 | rc 0 |
| `object Leaf(x: ZZ32)` in both apis | refused | refused |
| two apis that comprise each other | 'Undefined API' | the same |
| a coercion with `where { v <= 255 }` in the api, without in the component; with it in both | rc 0, rc 0 | refused, rc 0 |
| a method, a getter, a functional operator and a top-level operator with a clause in both; in the api alone | rc 0, rc 0 | rc 0, refused |
| a getter with an alias alone in its clause, for a field and by a field | rc 0 | rc 0 |
| a function that leaves out its return type, with a clause in both | rc 0 | rc 0 |
| `trait Dd extends { Ba, Bb where { ... } }` met by the clause at `Ba` | rc 0 | refused |
| a variable `third: String -> ZZ32` in one api, `third(x: Object)` in the other | refused | rc 0, with repair 3 |
| the compound api's files compiled again after an edit of each, and from another folder | | accepted, with repair 1 |

Walk makes no such check (R-841), so there is nothing to compare but finding 1.

**Did the test come first?** Yes. The worker's failing runs are of 05:41 and 05:45, his build of 05:54; the lines `Expected failure:` stand in the calls. What changed in `ExportMethodWhereClause` after its failing run is said in the report, with the old code's rc 0.

**Does each test say what the specification says?** Yes; the two files that I widened say it with their new cases.

**Where it belongs, complete, smallest?** The where clauses are compared at each place that compares a header; the bodies and contracts stay out, as the file says. Finding 2 was the incomplete part.

**A loud failure become quiet?** None. Three refusals are gone, each of a valid program: findings 1 and 3, and the trait that two containing apis share.

**Is the record true?** The cited lines are right at `cb1150508b`. Corrected: findings 4 and 6, and what the FACTS entry says after the repairs. The point to report is not reached: a script over the 57 components that export two apis or more finds a name in two of a component's apis only in `Compiled1.i`, this rung's tests, and the programs of the trial and the review.

**The checker's time.** My one run of the count stage, base then `25bf960fcc`'s code, one right after the other at loads 10 and 15: 125 s real, 132 s user; 125 s real, 129 s user. The tables are equal, `#total 0`.

## Left open

The worker's four settled fixes stand as he gives them, the first of them as R-1227's: the api tool; the order of the types in a header (NEW-E-2); an alias in the clause of a method or of an extends entry (NEW-E-1); the rule on one definition, which only a draft note states. A fifth is NEW-E-4.
