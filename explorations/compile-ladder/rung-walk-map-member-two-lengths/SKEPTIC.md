# W4, rung-walk-map-member-two-lengths: the skeptic's check

Verdict: **approved**, with one defect of the change fixed, one trim, and the tests, rows and corrections below; no fix is contested. Head judged: `8ce165ab35`; the worker's last code state is `73a542793e`. My commits: `2a2caa7d9d` (fix), `85e625dc40` (trim), `5cf8d7520e`, `7761417e8e` (tests), `02ca28f03d`, `2e0d0b16c6` (report and record). Two launches of the worker worked the rung, as its report says; one launch of this role did.

## 1. What I checked

- **The stages.** The report's tables are the worker's files: `#total 0`, `#locations 0`, `#crash none` for the count, `#total 0` for the distance. The checker changed, so I ran the count stage on the base build and on the worker's head in one session (`time explorations/coordinator/tools/checker-count/run.sh`, 2026-12-22T11:07Z, `nproc` 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, 2100.000 MHz, booted 2026-12-22 10:35:46, load 2.75 at the start of the base's run and 19.64 at the change's, JDK 25.0.5.1, `FORTRESS_THREADS=1`):

      base    real 7m11.837s   user 5m26.716s
      change  real 6m22.874s   user 4m18.739s

  The two tables are equal, and equal to the worker's and to the last gate's; the two `run.txt` files, tree paths replaced, are equal, and equal to the worker's. The order of the times is the worker's (574 s, 512 s). The report's tables are those of the worker's head: I ran no stage after my fix.
- **The tests first.** In the first launch's transcript each `Expected failure:` line is echoed in the call that first runs its test, on `e95e207f4e`, before any build of an edit: walk at 22:46:02Z (call `cgoHD2`), 'Tests run: 4,  Failures: 4'; the rewritten `MapMemberPairKey` at 23:13:15Z (`gzsu8U`) with `Library` at the base, 'FAIL: ... member of a pair key absent from an empty map is Nothing'; the compiled half at 22:47:37Z (`cVBL5Y`) and 23:49:05Z (`mxTU6h`), when no Scala had changed, 'compiled, not refused as its .test names' and 'refused at compile, not as its .test names'; step 5 was applied at 00:08:38Z. Each passes at `73a542793e` (`ant testSystem`; `suite-compiled/run.sh`), as quoted in the report.
- **The diff,** against the section: step 2 removes the member from the three maps and respells the callers, no more; step 4's code is the exact reverse of `3de4d1a663` (a sorted `diff` of the two patches differs in comment lines only); step 3 types the stand-in's methods by the function that the trait's check and an object's build use. The report's cited lines that I opened hold.
- **The specification.** `advanced/overloading.tex`, "Subtype Rule" and "Meet Rule"; `basic/overloading.tex`, "Applicability to Dotted Method Calls"; `basic/traits.tex`, "Method Declarations". No sentence of `Specification/` is made false.
- **Whole suites.** `ant testSystem`, `testSpecData` and `testQuick` ran on `73a542793e`, green, as their logs say. `ant testOneLibrary`, which the skill asks after a change of the checker, no launch ran; I ran it (section 5).

## 2. My programs, the old code beside the new

Under walk and `fortress typecheck` (compiled and run where a line says so), the old code by `old-fortress.sh` on the base build. No mutable state is in the diff; `RunDiamond` ran at one and at four threads.

| program | base | worker's head | after my fix |
|---|---|---|---|
| `Diamond`: `O extends { C, B }`, `C` below `B`, `B.m(ZZ32, ZZ32)`, `C.m(Any)`, `C.m(ZZ32, ZZ32)` | both paths accept; walk `C.m(ZZ32, ZZ32)`, `C.m(Any)` | walk the same; **checker 'Invalid overloading of m in object O'** | both accept |
| `DiamondNone` (`m()` for the pair), `DiamondTwo` (`A.m(Any)`, `B`'s pair, `C` below both with the pair) | accept | walk accepts; **checker refuses** | accept |
| `VarargsAny`: `A.m(Any)`, `B.m(ZZ32, ZZ32)`, `C extends { A, B }` with `m(xs: ZZ32...)` | accept; walk `C.m(ZZ32...)`, `A.m(Any)` | walk 'fails the Meet Rule'; **checker refuses** | checker accepts; walk refuses (R-1514) |
| `RunDiamond`, compiled and run | `C.m(ZZ32, ZZ32)`, `C.m(Any)`, `C.k()`, `C.k(Any)`, `D.m(ZZ32, ZZ32)`, `A.m(Any)` | does not compile | as on the base, and as walk |
| `OwnAnyInheritedTwo`: `O.m(Any)` over `B.m(ZZ32, ZZ32)` | walk runs `O.m(Any)` for a pair; the checker calls `O.m(1, 2)` ambiguous | both refuse by the Meet Rule, as they should | the same |
| `OwnAnyInheritedNone`: `O.m(Any)` over `B.m()` | walk runs `B.m()` or `O.m(Any)` for `O.m()`, from run to run; the checker calls it ambiguous | walk the same (NEW-W4-2); the checker refuses | the same |
| `CoverComprises`: `T.m(Sh, Sh)`, `O.m(Any)`, `O.m(C1, Sh)`, `O.m(C2, Sh)`, `Sh comprises { C1, C2 }` | both accept | both refuse | the same |
| `CoverComprisesOne`, the same at one parameter | both refuse | both refuse | the same |
| `GenericTwoBesideAny`, `GenericOneBesideAny`, `GenericTraitAny`, `OverridePair`, `LeftOutImplements`, `OmittedReturn` | accept | accept, the same values | accept |
| `GenericTwoBesideAnyBad` (`m[\T\](a: T, b: T): T` beside `m(x: Any): String`), `BadGenericTrait` | the checker accepts | the checker refuses, 'the return type of [\T\](O, (T, T))->T ... should be a subtype' | the same |
| `StandInGeneric`: `tag(x)` implementing `Tagged[\Readable\]`'s and `Tagged[\R\]`'s `tag(x: R)` | walk refuses `H1` | `1`, `written`, `2`, `written` | the same |
| `StandInBad`: the implemented type is `String` beside `tag(y: T)`, `T` unbounded | refused at `Any->ZZ32` | refused at `String->ZZ32`, as it should be | the same |
| `TraitLevel`, `ObjExpr` (a trait's and an object expression's pair) | load | refused by walk | the same |
| `OverrideAny`: `override m(x: Any)` over `m(ZZ32, ZZ32)` | walk refuses the override; the checker accepts; the code generator dies | the same | the same (NEW-W4-5, NEW-W4-7) |
| `VarargsTwoPlain`: `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32` | both load | both load | the same (NEW-W4-6) |

- `CoverComprises` is no finding. The base loaded it because it read no pair of two lengths; read, it is judged as its twin of one parameter is, which both paths refuse on the base: the Meet Rule for Dotted Methods asks one declaration at the meet, and a cover nested below a listed trait is the known gap of `tests/XXXComprisesCoverNestedWalk.fss`.
- **`compiler_tests/` under walk, old against new.** The programs that declare a dotted name at one parameter and at another number, or leave out a parameter type in a generic object (27, by a scan of the folder), and the first of the wider list by name: 27 pairs in each of two runs, every output the same.
- **The reserved points.** The load of 46 library apis (the worker's `LibProbe.fss`) prints `loaded` on both. A scan of both libraries for a dotted method whose lone parameter is `Any` finds, beside another length, only the ranges' `every`, `atMost`, `imposeStride`, `truncL` and `truncR`, in components that the count and the distance check. The demo `BirdCount2a`, whose map's keys are pairs: 1,073 lines, equal on both, `rc=0`.

## 3. The fixes

**F1, a defect, `2a2caa7d9d`, settled.** Step 5 handed `validOverloading` the grouped pair and the set's declarations ungrouped (`OverloadingChecker.scala:944-945` at `73a542793e`), so `meetRule` compared a pair at one parameter with thirds at two and found none: the checker refused valid sets that the base accepts and walk runs. Settled by `Specification/advanced/overloading.tex:417-429`, the Meet Rule for Dotted Methods: two dotted declarations of which neither is a subtype of the other are a valid overloading where the type provides a declaration at the meet of their parameter types whose receiver lies below both receivers; `C.m(ZZ32, ZZ32)` is it. For a varargs third, `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters", as R-1504's repair reads it, which the rung lost beside `Any`. The ways: (a) offer the thirds at the other's number of parameters, grouped as the pair is, where the pair is grouped (taken: `atOneParameter` keeps the grouping, `declarationsAt` the expansions); (b) offer grouped forms at every pair, a cost for every set; (c) no Meet Rule beside a lone `Any`, which loses the refusal of `OwnAnyInheritedTwo`.

Tests, cases in their families' homes, `echo "Expected failure: on the worker's head (8ce165ab35's build) OverloadedMethodTupleParameterCompiled's link reports 'Invalid overloading of count in object BothProvided' twice, ...; VarargsExpansionMeetThird's typecheck reports 'Invalid overloading of m in trait AtEachCount', ..."`, then `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh s-head ProjectFortress/compiler_tests OverloadedMethodTupleParameterCompiledLink.test OverloadedMethodTupleParameterCompiled.test VarargsExpansionMeetThird.test` (11:32:22Z, 8ce165ab35):

        Invalid overloading of count in object BothProvided:
         (AnyBesideTwoOrNone, Any)->ZZ32 ... and (TwoOrNone, ZZ32, ZZ32)->ZZ32 ...
        Invalid overloading of m in trait AtEachCount:
    Tests run: 4,  Failures: 4,  Errors: 0

After the fix, the same command with `NullaryBelowUnitParameterCompiled`, `XXXMeetRuleDottedTupleParamRefused` and `XXXTypeParameterBesideTupleDomain` (11:52:01Z): 'OK (8 tests)'.

**T1, a trim, `85e625dc40`.** `Constructor.checkGenericObjectDottedMethods` counted the names in one map and grouped the same methods again in another. The base's grouping stands again, and the supertraits are read at the first name with two methods, so the worker's sixth decision holds. `MethodTypesFromImplementedWalk` passes after it, and `ant testSystem`.

**C1, a test the rung owed, `7761417e8e`, settled.** The reading also refuses by the Meet Rule, which no test held. `tests/DottedMethodMeetOwnAnyBesideTwoParamsWalk.fss` and `.test`, in the family's form (`advanced/overloading.tex`, "Meet Rule"). `Expected failure: on the base's code the program loads and runs under walk, printing 'O.m(x: Any)', exit 0, and the base's checker accepts it, exit 0`: seen so by `old-fortress.sh`, walk and `typecheck`. On the head: 'OK Saw expected refusal at load' (`harness-one.sh`, 12:01:06Z); the checker, 'Invalid overloading of m in object O'.

**C2, three gaps recorded, `5cf8d7520e`.** `tests/XXXOverrideAnyBesideTwoParamsWalk.fss` (NEW-W4-5), `tests/XXXReturnRuleDottedAnyBesideVarargsRefused.fss` and `.test` (NEW-W4-6), `compiler_tests/XXXOverrideAnyBesideTwoParamsCompiled.fss` and `.test` (NEW-W4-7), each green as an expected failure; the first, on a copy whose inherited method has one parameter, is red, 'Missing expected failure'. Each gap is on the base too; none is the rung's to repair here: an override's reach is another rule than the Subtype Rule, the varargs loop is F-572's, the third is the code generator's.

**C3, corrections, `02ca28f03d`, `2e0d0b16c6`.** `REPORT.md`: `atOneParameter`'s results; the lines' commit; the third copy of the two members, `CompilerLibrary/Map.fsi:33-35`, off the source path; the two places the drift search found; the suite not run; step 4's reversal, in its code. `record.md`: the same, a second sentence of F-483 made false, F-435's limits, a note to R-1514 (its gap now shows across lengths too), rows NEW-W4-5 to NEW-W4-7, a sentence to NEW-W4-2, and the Meet Rule in the Revival change.

## 4. The rows

`ledger.py check --rows` on the seven drafts fails each only on its number. NEW-W4-4 duplicates no open row (`find --open --all Map`, `CMP`), and two answers do remain for it: a fork. No row is filed CONTESTED.

## The drift check

The sites that the diff adds or widens, each a choice of which declarations may stand beside each other, so of the declaration that a call runs:

1. *Two dotted methods across lengths under walk*: `OverloadedFunction.acrossLengths`, called by `validOnDeclaredDomains` and `methodPairValid`. A search of `interpreter/evaluator` for a comparison of two domains' sizes finds one other place that decides whether a method of one length takes another's calls: `Constructor.overriddenBy`, which reads an override of another length as overriding nothing. Its move edits a declaration outside the section: reported, NEW-W4-5.
2. *The same in the checker*: `OverloadingChecker.atOneParameter`, one caller. `checkOverloading`'s loop over varargs expansions decides at which numbers of arguments a varargs method meets a plain one, and leaves a lone `Any` at one: NEW-W4-6.
3. *Which declarations the Meet Rule is offered*: `declarationsAt`; my fix calls it, and adds no second list.
4. *A left-out parameter's type under walk*: `Constructor.typedFromImplemented`, three callers; no other place types one.
5. *Which lone type may hold a tuple*: walk's `mayHoldTuples` and the checker's `lone`, one a path.

No representation, boxing, mangled name, class loader rewrite or binding is touched.

## The curator's three criteria

- **Speed.** Walk: `acrossLengths` is constant work a pair, and the stand-in reads supertraits only where a name has two methods. The checker: my count runs show no slowdown; the fix reads the set's declarations once more for each grouped pair, which `meetRule` reads once a pair already, and a grouped pair is a lone `Any` or type parameter beside another length.
- **Size.** After the trim, the walk change is the base's code with one reading inserted at the stand-in and W3's form at `methodPairValid`; the checker's is within `atOneParameter` and its caller.
- **Correct.** With F1, yes, within the limits recorded: walk's nullary pair (NEW-W4-2, NEW-W4-3), a varargs third (R-1514) and a varargs method of two plain parameters (NEW-W4-6).

**The failure mode.** The rung turns accepted programs into refusals, not the reverse. `m.member(p)` for an absent pair key turns from a wrong value, the default's type's, into `Nothing`; where the map's keys do not compare with it, into a loud stop (NEW-W4-4). Where walk cannot read a generic object's supertraits at the symbolic arguments, a left-out type stays `Any`, which can refuse a valid object, loudly.

## 5. The whole suites on my last code

Each once, after my last change of code (`85e625dc40`; the commits after it add tests and text), one after the other from 11:53Z, beside other rungs' work. The two `XXX` tests of `tests/` were in the tree for `testSystem`, the one of `compiler_tests/` for `testQuick`; `DottedMethodMeetOwnAnyBesideTwoParamsWalk` came after `testSystem` had listed its files and ran through `harness-one.sh` on the same code.

    ant testSystem      Tests run: 262, 288, 285, 276 (1,111), each Failures: 0, Errors: 0; BUILD SUCCESSFUL; 38 minutes 6 seconds
    ant testSpecData    Tests run: 130, Failures: 0, Errors: 0; BUILD SUCCESSFUL; 3 minutes 25 seconds
    ant testQuick       Tests run: 105, 69, 1698, each Failures: 0, Errors: 0; BUILD SUCCESSFUL; 34 minutes 24 seconds
    ant testOneLibrary  Tests run: 892, Failures: 0, Errors: 0; BUILD SUCCESSFUL; 51 minutes 42 seconds

The 52 demos ran to their end on `73a542793e` (the worker's `summary.tsv`: 52 lines, each `END rc=0 clean`); I did not run them again after the trim, which changes no behaviour, and the gather runs them.

## 6. Where I differ from the worker, and what stays open

- Its summary says that the first launch's steps were verified. Step 5's Meet Rule was not run on a set that a third method makes valid; that is F1.
- Points to report beyond its list: tests in `compiler_tests/`, a folder that the section's files do not name; the override across lengths and the varargs pair, which the drift check found.
- Open: NEW-W4-2 to NEW-W4-7, as `record.md` gives them. NEW-W4-4 is a fork; the others are settled fixes for the batch after.
