<!-- Climb batch 41, rung K: the code generator's dispatch through a later supertrait (R-1435, R-1457, both halves), a static table at each call at an opened size (R-1460), an RTTI at a size computed from the object's sizes (R-1455), and the two full checks' one line (R-1463). -->

# Rung K: the compiled dispatch through a later supertrait, and a table at each call at an opened size

- problem: C4's compiled quick check stopped at `FlatArrays.fss:123`, 'Can't assign indexed with bounds ... to differently-sized subarray' (`explorations/compile-ladder/plan-41/probes/r1435/REPORT.md:24`), and its step spent 21 % in a fresh instance table at each call at an opened size (`explorations/perf-probes/naive-costs/REPORT.md:23`)
- spec: `Specification/basic/overloading.tex:291` ("Overloading Resolution"); for R-1455, `Specification/basic/trait-parameters.tex:82` ("Nat and Int Parameters"); for R-1463, `Specification/basic/expressions/if.tex:12`
- precedent: the dispatch that `dumpOverloadedMethodChaining`'s own loop writes for a type's declared names (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1909` at the base), applied by the r1435 probe's `fix.patch`; the per-site static value of `genericNumeralPlace` (`CodeGen.java:9559`) for the table; the class loader's size arithmetic, `Naming.foldSize` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1253`), for the RTTI's size
- deviation: the generic half compares domains that name the type's own static parameters, with those parameters inserted in their scope (`CodeGen.java:1784-1789`), where `narrowingBridges` leaves every such domain out (`CodeGen.java:1694`); the RTTI writer folds a computed size when the RTTI class's `lazyInit` runs (`CodeGen.java:7863`), where the class loader folds the same spelling when it names a class
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1`

Worktree `/home/user/fortress-compiled-later-supertrait-dispatch`, branch `wip/rung-compiled-later-supertrait-dispatch`, from the base `76ef521a45`, seeded from `/home/user/fortress-base41` (exit 0). One launch worked the rung.

## 1. What changed and why, row by row

Each row has its own commit, its test first. All code is in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`.

1. **R-1435 and R-1457's plain half** (`d0787a8688`). A compiled trait's or object's class extends its first supertrait's class only, and `dumpOverloadedMethodChaining` wrote a dispatch among a method's overloads only for a name that its type declares (`nameToFSets`). So an object reaching a more specific overload through a later supertrait ran the wider body at the wider declaration's descriptor; walk runs the more specific one, as "Overloading Resolution" asks. The fix is the probe's `fix.patch`, unchanged: `laterSupertraitOverloadNames` (`CodeGen.java:1760`) names each inherited name with two declarations, one strictly more specific, that do not both come through the first supertrait, and five lines in `dumpOverloadedMethodChaining` (`CodeGen.java:1943-1947`) enter each such name with no declaration of its own, so the method's own loop writes the dispatch in the type's class.
2. **R-1457's generic half** (`5ee23fb9ab` the expected-failure test, `f6ff1bdc93` the fix and the promotion). The plain half left out every name whose domain names a static parameter, so a generic object still ran the wider body. Now it leaves out only a domain that names a static parameter other than the type's own (`mentionsTypeVariableOtherThan`, `CodeGen.java:9649`), and compares the domains with the type's own static parameters inserted (`STypesUtil.insertStaticParams`), as `dumpOverloadedMethodChaining` compares a generic type's own declarations with `better_super_params`. 16 lines. Declarations with static parameters of their own, and parametric operators, stay left out.
3. **R-1460** (`acff324061`). `openedSizeCall` made a new `BAlongTree` at each call, so every call took `RTHelpers.loadClosureClass`'s miss path. The fix is the naive-costs probe's `a-opened-size-table.patch`, unchanged: `openedSizeTable()` (`CodeGen.java:10007`) pushes one table per call site, a public static field of the class that holds the call, made at its first run by a synchronized static method beside it, numbered by `openedSizeTables` (`CodeGen.java:310`); a site in an interface keeps the fresh table.
4. **R-1455** (`0820a3710a`). The RTTI writer's static arguments (`generateTypeReference`) emitted a size only as the type's own size parameter or a literal, and stopped on `Sized[\p r\]` or `Sized[\p + 2\]`: 'CompilerError: Only emitting RTTI for types right now'. A sum, difference, product or power of numerals and the type's size parameters is now emitted by `computedSizeReference` (`CodeGen.java:7863`): its spelling as `NamingCzar` writes it, each parameter mapped to its descriptor's text read from the RTTI class's field, folded by `Naming.foldSize` and made a descriptor by `RTTIsize.of`. 53 lines with the import. Small: one branch and three static helpers.
5. **R-1463** (`36bc0e594e`). `explorations/run-c4/src/MicroGptFlatCheck.fss:71` and `explorations/apl/mg/MicroGptAplCheck.fss:73`, each `if s = 0 then g0.assign(fn (i: ZZ32): RR64 => g[i]) end`, are written `if s = 0 then ignore(g0.assign(fn (i: ZZ32): RR64 => g[i])) end`. The compiled checker refused the line, an `if` without `else` whose clause is not of type `()` (`Specification/basic/expressions/if.tex`, "If Expressions"). It is a check's line, not a model line (P-87): `assign`'s array was discarded before as after, and no checked value changes.

## 2. The tests: failing on the base, passing after

Every failing run below ran on the base's code generator, before my first build of an edit (the harness's runs of rows 1, 2 and 4 on the seeded base build; row 3's JUnit test in the build that added only the test class). The JVM's verifier is on: neither `bin/fortress` nor `bin/run` passes a flag that turns it off, and the shell's `_JAVA_OPTIONS` holds only `-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=...`.

**Row 1, `compiler_tests/OverloadThroughLaterSupertrait`** (new, with its helper `OverloadLaterWide.fsi`, `.fss`, from the probe's `tests.patch`).

    Expected failure: junit.sh reports FAILURES!!! with 1 failure of 2 tests: OverloadThroughLaterSupertrait links (green), and its run fails at the assertion 'functional method, Narrow a later supertrait' (the call through Wide runs Wide's pairKind, "wide"), red
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh before ProjectFortress/compiler_tests OverloadThroughLaterSupertrait.test
    FAIL:  wide =/= narrow; functional method, Narrow a later supertrait
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

**Row 1, `one_library_tests/OneLibraryRunMatrixBoundsEquality`**, promoted from `XXXOneLibraryRunMatrixBoundsEquality` with `git mv` (`.fss`, `.test`; `OneLibraryRunMatrixBoundsEqualityLink.test` renamed inside), its rank-3 case added (`array3[\RR64,2,2,2\]`, `t.bounds = u.bounds`, `t[:] := u`):

    Expected failure: junit.sh reports FAILURES!!! with 1 failure of 3 cases: OneLibraryRunMatrixBoundsEqualityLink links (green), the run test's own link green, and the run of OneLibraryRunMatrixBoundsEquality fails at its first assertion, 'two 2 by 2 matrices have equal bounds' (the compiled m.bounds = n.bounds is false), red
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh before ProjectFortress/one_library_tests OneLibraryRunMatrixBoundsEqualityLink.test OneLibraryRunMatrixBoundsEquality.test
    FAIL: two 2 by 2 matrices have equal bounds
    FAILURES!!!
    Tests run: 3,  Failures: 1,  Errors: 0

After the fix (`ant compileAll`, the library order, then the fourteen components in the same call):

    $ ONE_JVM=1 .../junit.sh after ProjectFortress/compiler_tests OverloadThroughLaterSupertrait.test GenericNarrowThroughLaterSupertrait.test TupleBridgeThroughLaterSupertrait.test OverrideBridgeInheritedTarget.test InheritedGenericMethodCalledByName.test CrossComponentDispatchMethodLink.test XXXCrossComponentDispatchMethod.test TraitTableApiTraitCompiled.test OverloadThroughLaterSupertraitGenericLink.test XXXOverloadThroughLaterSupertraitGeneric.test
    . run ProjectFortress/compiler_tests/OverloadThroughLaterSupertrait (502ms) PASS
    . run ProjectFortress/compiler_tests/XXXCrossComponentDispatchMethod (755ms) REACHED
    Saw expected failure (Exit code != 0)
    OK (17 tests)
    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh after ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunMatrixBoundsEqualityLink.test OneLibraryRunMatrixBoundsEquality.test [the probe's 16 neighbouring one-library tests]
    . run ProjectFortress/one_library_tests/OneLibraryRunMatrixBoundsEquality (3673ms) PASS
    OK (44 tests)

The neighbours are the probe's section 5: `XXXCrossComponentDispatchMethod` stays an expected failure (R-1307, another gap), and the generic half's test, then still `XXX`, stayed an expected failure under the plain half.

**Row 2, `compiler_tests/XXXOverloadThroughLaterSupertraitGeneric`** (with its link test `OverloadThroughLaterSupertraitGenericLink.test` and its helper `OverloadLaterWideGeneric.fsi`, `.fss`; written from the probe's `ExpGenA.fs?` and `ExpGenMain.fss` against the prelude, with a dotted method beside the functional one, as the plain test has):

    Expected failure: junit.sh reports OK (2 tests): OverloadThroughLaterSupertraitGenericLink links (green), and the run of XXXOverloadThroughLaterSupertraitGeneric prints REACHED and then fails at 'functional method, NarrowG a later supertrait' (wide =/= narrow), which the harness reports as 'Saw expected failure', green
    $ ONE_JVM=1 .../junit.sh before ProjectFortress/compiler_tests OverloadThroughLaterSupertraitGenericLink.test XXXOverloadThroughLaterSupertraitGeneric.test
    . run ProjectFortress/compiler_tests/XXXOverloadThroughLaterSupertraitGeneric (703ms) REACHED
    FAIL:  wide =/= narrow; functional method, NarrowG a later supertrait
    Saw expected failure (Exit code != 0)
    OK (2 tests)

It is the first `XXX` test of the rung, so it ran once more with its two later-supertrait assertions removed, then restored (`diff` of the copy against the file printed nothing after):

    Expected failure: with the two asserts through the later supertrait removed for this one run, the XXX run passes, which the harness reports red: FAILURES!!! with 1 failure of 2 tests
    . run ProjectFortress/compiler_tests/XXXOverloadThroughLaterSupertraitGeneric (562ms) REACHED
    PASS
    Did not see expected failure
    Tests run: 2,  Failures: 1,  Errors: 0

The fix being small, the test was promoted with `git mv` to `OverloadThroughLaterSupertraitGeneric` (`link`, `run`, `run_out_contains=PASS`, its `REACHED` line gone, its link test and helper renamed inside), and the plain-named test seen failing on the old code:

    Expected failure: on the old code, fortress junit reports FAILURES!!! with 1 failure of 3 cases: OverloadThroughLaterSupertraitGenericLink and the run test's link green, and the run of OverloadThroughLaterSupertraitGeneric fails at 'functional method, NarrowG a later supertrait' (wide =/= narrow), red
    $ explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base41 <tree>/tmp/rung-compiled-later-supertrait-dispatch/old-caches junit <tree>/ProjectFortress/compiler_tests/OverloadThroughLaterSupertraitGenericLink.test <tree>/ProjectFortress/compiler_tests/OverloadThroughLaterSupertraitGeneric.test
    FAIL:  wide =/= narrow; functional method, NarrowG a later supertrait
    FAILURES!!!
    Tests run: 3,  Failures: 1,  Errors: 0

After the fix:

    $ ONE_JVM=1 .../junit.sh after ProjectFortress/compiler_tests OverloadThroughLaterSupertraitGenericLink.test OverloadThroughLaterSupertraitGeneric.test OverloadThroughLaterSupertrait.test [the seven neighbours above]
    . run ProjectFortress/compiler_tests/OverloadThroughLaterSupertraitGeneric (499ms) PASS
    OK (18 tests)

**Row 3, `compiler/codegen/OpenedSizeTableJUTest`** (the probe's `a-test-OpenedSizeTableJUTest.patch`, in `ForkByWorkJUTest`'s form, its comments cut to its one line):

    Expected failure: ant testOnly -DtestPattern=OpenedSizeTableJUTest reports 'Tests run: 2, Failures: 2' and BUILD FAILED: the method opened makes one BAlongTree (NEW) where the test expects 0, and reads none from a static field where it expects 1
    $ ant testOnly -DtestPattern=OpenedSizeTableJUTest
    [junit] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 11.458 sec
    [junit] tables that the call of size makes, each time it runs expected:<0> but was:<1>
    [junit] tables that the call of size reads from a static field expected:<1> but was:<0>
    BUILD FAILED

After the fix: `[junit] Tests run: 2, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`. Then `compiler_tests/NatOpenRun` ('. run ProjectFortress/compiler_tests/NatOpenRun (894ms) PASS', `OK (2 tests)`) and, under the one library, `OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow` and `OneLibraryRunMatrixBoundsEquality` (`OK (21 tests)` with the fourteen components). No program can observe the fix; the bytecode test is its test, and the probe's counting run its measure (`explorations/perf-probes/naive-costs/REPORT.md`, section 2: 'misses 9628' on the base against 'misses 24' with the patch, C4h's step 26.9 to 21.1 ms at one thread). I did not time it again.

**Row 4, `compiler_tests/ExtendsClauseSizeArithCompiled`** (new; `link`, `run`, `run_out_contains=PASS`): the row's two objects made, each size read by `size()` and by a dispatch through `Any` to a generic `sizeAt[\nat n\](x: Sized[\n\])`, which reads the size off the value's RTTI, so the test sees the descriptor that the fix writes. Under walk it prints PASS (a run on the base, `bin/fortress ExtendsClauseSizeArithCompiled.fss`, rc 0).

    Expected failure: junit.sh reports FAILURES!!! for ExtendsClauseSizeArithCompiled: its link stops in the code generator, 'CompilerError: Only emitting RTTI for types right now', red, and its run finds no program, red
    $ ONE_JVM=1 .../junit.sh before ProjectFortress/compiler_tests ExtendsClauseSizeArithCompiled.test
    com.sun.fortress.exceptions.CompilerError: Only emitting RTTI for types right now
    FAILURES!!!
    Tests run: 2,  Failures: 2,  Errors: 0

After the fix:

    $ ONE_JVM=1 .../junit.sh after ProjectFortress/compiler_tests ExtendsClauseSizeArithCompiled.test NatArithClass.test NatArithSize.test NatArithBeyondRun.test NatOpenRun.test
    . run ProjectFortress/compiler_tests/ExtendsClauseSizeArithCompiled (864ms) PASS
    OK (12 tests)

**The last runs after the last change of code** (`0820a3710a`, R-1455's; the commit after it changes two check programs only). The whole tracks below hold every compiled test of the rung: in `ant testQuick`'s compiler track, `OverloadThroughLaterSupertrait`, `OverloadThroughLaterSupertraitGeneric`, `ExtendsClauseSizeArithCompiled` and `NatOpenRun` each 'Passed'; in `ant testOneLibrary`, `OneLibraryRunMatrixBoundsEquality` and `OneLibraryRunArrayRunTimeSize` 'Passed'. The JUnit test, last:

    Expected on the final code: ant testOnly -DtestPattern=OpenedSizeTableJUTest reports 'Tests run: 2, Failures: 0' and BUILD SUCCESSFUL
    $ ant testOnly -DtestPattern=OpenedSizeTableJUTest
    [junit] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 4.28 sec
    BUILD SUCCESSFUL

## 3. Where the fixes belong, and the precedents

`explorations/coordinator/map/modules-and-phases.md` puts dispatch methods, RTTI classes and calls in the code generator (CODEGEN), after the checker; walk does not run it. Each defect is the code generator's, on either library, so each fix is there, not in the library or the checker.

- **R-1435 and R-1457.** Ways: (a) the dispatch method in the type's class for the inherited name, by `dumpOverloadedMethodChaining`'s own loop (the probe's fix, fork K1's default); (b) the library's `extends` clauses reordered, `FullRange2D` and `FullRange3D` first (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`), which works round one instance and leaves the gap for programs' own types (the way fork K1 names not taken); (c) `Range2D`'s `=` redeclared at `Range`'s parameter type with a `typecase`; (d) a dispatch on the call's side (`STypesUtil.reachedOverloadings`), which cannot see the receiver's run-time type at the call's static type (R-1307's limit; the probe's section 3). Chosen (a). The site: `nameToFSets` is filled at one place (`CodeGen.java:1927-1941`), and no other site of the file writes a dispatch among inherited overloads; `narrowingBridges` and `laterSupertraitBridges` bridge a narrowing at the same parameter types, another case (F-455).
- **R-1457's generic half.** Ways: (a) the same loop over names whose domains name the type's own static parameters, compared with those parameters in scope (taken: 16 lines, no library jar changes); (b) leave it with its `XXX` test and the row's line at the generic half (the probe's question 1, way (a)); (c) a dispatch among generic instances by the class loader's descriptors, the area of R-1354 and R-1437 (not needed: the template class names the type's own parameters, which the loader rewrites at each instance). Chosen (a), since the test passes and no library jar or listed program changes.
- **R-1460.** The team keeps every instance table in a static field (`CodeGen.java:3023-3059`, the component's tables, "to avoid always invoking the classloader"; `generateGenericMethodClosureFinder`, `CodeGen.java:3886-3896`). Ways: (a) one static table per call site, made at the site's first run (the probe's patch, fork K1's default), as `genericNumeralPlace` keeps its value per instantiation in a template class; (b) one table per callee in the callee's component, which a call site in a template class cannot name without a field of another class; (c) a table in `RTHelpers` keyed by the callee's name too, a shared map under a lock. Chosen (a). Of the four sites of the file that make a `BAlongTree` after the fix (`CodeGen.java:3056`, `:3893`, `:10010`, `:10027`), the first two fill static fields at class initialisation, and the other two are `openedSizeTable`'s; none other made one at a call.
- **R-1455.** Ways: (a) the RTTI class computes the size when its `lazyInit` runs, from its fields, by the class loader's own arithmetic (`Naming.foldSize`), taken; (b) a helper in `RTHelpers` or `RTTIsize` that takes two descriptors and an operator, which edits a file of the run time beyond the section's files; (c) the size written into the RTTI class's name, which the RTTI class, one class for all instances with a field per static parameter, does not have. Chosen (a). Only the `IntArg` branch of `generateTypeReference` emits a size (`CodeGen.java:7808-7820`); a size inside a type argument reaches it through `generateTraitTypeReference`, which calls it again.
- **R-1463.** Ways: (a) `ignore(...)` round the call, the composition probe's respelling (taken); (b) an `else ()` clause, which still types the `then` clause as an array, so the union is no `()` and the line stays ill-typed against "If Expressions"; (c) `_ = g0.assign(...)` in a block, two lines where one does. `ignore` is the library's own way to discard a value (`Library/FortressLibrary.fsi:30`).

## 4. What the specification settles

"Overloading Resolution" (`Specification/basic/overloading.tex:291-414`): a call dispatches to the most specific applicable declaration at run time, and nothing there reads the order of an `extends` clause; walk runs it so. "Nat and Int Parameters" and "Static Expressions" allow a sum, a difference, a product and a power of sizes in a static argument. "If Expressions" (`Specification/basic/expressions/if.tex:12-76`): "If there is no else clause in an if expression, then every clause must have type ()". No question remained open for the curator.

## 5. Programs run old against new

- C4's quick check compiled on the one library, `explorations/compile-ladder/plan-41/probes/r1435/run-c4-quick.sh <tree> k`, after row 1 (`d0787a8688`): 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', `rc=0`. The base's result is the record's (F-491: it stops at `FlatArrays.fss:123`); I did not run the base again. On the final code, the three quick checks, `explorations/compile-ladder/plan-41/probes/composition/run3.sh <tree> kquick`:

      ## c4
      batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (139 ms): diff 4.440892098500626E-16 PASS
      VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
      rc=0 secs=80
      ## apl
      Exception in thread "main" java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
      rc=1 secs=26
      ## c5
      java.lang.Error: java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?, [cut]
      rc=1 secs=41

  The APL program's quick check stops at `fortress link`, at R-1063, before anything of mine is reached; C5's at R-1436.
- The full checks and C5's check compiled, `FULL=1 explorations/compile-ladder/plan-41/probes/composition/run3.sh <tree> kfull`, on the final code (`36bc0e594e`):

      ## c4
      batch 1 step 5 loss 3.2208830897506235 vs 3.2208830897506235 (115 ms): diff 0.0 PASS
      VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
      rc=0 secs=65
      ## apl
      Exception in thread "main" java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
      ## c5
      java.lang.Error: java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?,ArrayAlgebra\%Blocks?B?H? ,n,c??,ArrayAlgebra\%Blocks?B?H? ,n,c??, recommend you delete the Fortress bytecode cache and relink

  C4's full check runs 40 of 40 compiled. The APL program's `fortress link MicroGptAplCheck.fss` stops at its first wall, the checker's walk of its grammar's api (R-1063, rung A's), and C5's `MicroGptAgainstC4` passes its two loader checks and dies at the template that no jar holds (R-1436, rung C's). The APL program's quick check stops at the same wall (above).
- The full checks under walk, `explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg-full k full`, on `36bc0e594e`: each 40 of 40, and C5's Fable form 7 of 7:

      VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
      VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS
      VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
      rc=0 secs=712 MicroGptFlatCheck total=688 step2=6890ms threads=1 load=7.13 jvms-beside=4
      rc=0 secs=770 MicroGptAplCheck total=722 step2=5855ms threads=1 load=12.44 jvms-beside=6
      all 3: secs=1556 passed=3 of 3

  The lines are the full checks' `VERDICT:` lines (`MicroGptFlatCheck`, `MicroGptAplCheck`) and `MicroGptQuick`'s, in the script's order, and the script's lines; walk ran the respelled line as it ran the old one. The seconds are no timing: the load rose from 7 to 24 with other agents' runs.
- The library jars, by `python3 -I explorations/compile-ladder/plan-41/probes/r1435/jar-methods.py`, the base's from `/home/user/fortress-base41/default_repository/caches-one` and `caches` (read only) against my tree's after each fix: after row 1, only `RangeInternals.jar` changed, +22 methods, −0, the probe's 22 dispatch methods (`=☞0`, `CAP☞0` and `FORWARD_CMP☞0` at `Range⟦…⟧`'s descriptor in `CompactFullRange2D`, `CompactFullRange3D`, `StridedFullRange2D` and `StridedFullRange3D`, and `=☞0` in `ExtentRange2D`, `ExtentRange3D`, `LeftRange2D`, `LeftRange3D`, `OpenRange2D`, `OpenRange3D`, `RightRange2D`, `RightRange3D` and the classes of `FullRange2D` and `FullRange3D`); after row 2, the same 22, no other change; after row 3, `fortress.FortressLibrary.jar` +14, −0, the methods `\=openedSize\%table\%init\%0` to `%13` of the fourteen call sites at an opened size (in `Array1⟦⟧`, `Array2⟦⟧`, `Array3⟦⟧` and `ImmutableArray1⟦⟧`'s `DefaultTraitMethods` and the closures of `array`, `immutableArray`, `primitiveArray` and `primitiveImmutableArray`); on the final code the same: 'base->final one RangeInternals.jar.txt +22 -0', 'base->final one fortress.FortressLibrary.jar.txt +14 -0'. The prelude's five jars keep their methods throughout.

## 6. The listed programs and the rung's own list

**The gate's step 7 list on the final code** (`36bc0e594e`), before the skeptic, as the gate will run it:

    $ explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv - tmp/rung-compiled-later-supertrait-dispatch/listed tmp/rung-compiled-later-supertrait-dispatch/listed-out
    LISTED	405	PASS 404	FAIL 1	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    MISSING	one	tests/ExtendsClauseSizeArithWalk.fss	no result: its driver stopped

The list held 404 programs at the base (`git show 76ef521a45:explorations/compile-ladder/gate/suite-compiled.tsv | grep -vc '^#'` prints 404), and all 404 pass: `verdicts.tsv` holds 404 `PASS` lines and the one `MISSING`. The `MISSING` line is my own doing: while the run went on, I added `tests/ExtendsClauseSizeArithWalk.fss` to the list (below), after the run had built its programs from the list as it stood, so the judge, reading the list at the end, found the new line without a result. No listed program fails, and none leaves the list.

**Step 10, the rung's own list.** The programs of `ProjectFortress/tests/` that the list does not hold and that the fixes can reach, each under both libraries: `ExtendsClauseSizeArithWalk` (R-1455's objects under walk), and ten programs over 2-D and 3-D arrays and ranges or several supertraits that stopped at link or run under the one library in the count of 2026-11-24 or are newer than it (`ArrayOperatorsBesideLibrary`, `ArrayScalarExtension`, `CovariantCollectionArmsWalk`, `IndexValuePairsDefault`, `InferTwoCommonParentsWalk`, `VectorMatrixCastsWalk`, `SizedScalarExtensionWalk`, `XXXMatrixScalarOwnNumberType`, `InferLoneBoundMentionsParamWalk`, `transactionalFork`). The work folder's two caches were seeded from the listed run's pristine caches, made by the same script on the same code, which saves the one library's 764 s:

    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-compiled-later-supertrait-dispatch/own-list.tsv - tmp/rung-compiled-later-supertrait-dispatch/suite tmp/rung-compiled-later-supertrait-dispatch/suite-out
    LISTED	22	PASS 2	FAIL 20	LEAVES 0	GONE 0
    $ grep PASS tmp/rung-compiled-later-supertrait-dispatch/suite-out/verdicts.tsv
    tests/ExtendsClauseSizeArithWalk.fss	prelude	listed	PASS
    tests/ExtendsClauseSizeArithWalk.fss	one	listed	PASS

`tests/ExtendsClauseSizeArithWalk.fss` passes under both libraries and joins `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`. The other ten fail under both, each for a cause of its own outside the rung's rows: under the prelude, the checker's errors (each 'File ... has N errors.', the prelude lacking the one library's names), and under the one library `java.lang.NoSuchMethodError` at run (`ArrayOperatorsBesideLibrary`, `ArrayScalarExtension`, `IndexValuePairsDefault`, `VectorMatrixCastsWalk`, `transactionalFork`), the checker's errors (`CovariantCollectionArmsWalk`, `SizedScalarExtensionWalk`), an inferred instance at `BoxU[Any]` where walk gives a named supertype (`InferTwoCommonParentsWalk`, `InferLoneBoundMentionsParamWalk`), and 'Cast error' (`XXXMatrixScalarOwnNumberType`). I did not run them on the base nor trace them: none is listed, and none of the failures names a member that the rung changed; they are no row of this rung.

## 7. Whole tracks

Both on the final code (`36bc0e594e`; no change of code followed), each once:

    $ ant testQuick
    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 543.904 sec      (library)
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 763.286 sec     (othercompiler)
    [junit] Tests run: 2101, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,934.021 sec  (compiler)
    BUILD SUCCESSFUL
    Total time: 32 minutes 25 seconds
    $ ant testOneLibrary
    [junit] Tests run: 221, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 561.087 sec
    BUILD SUCCESSFUL
    Total time: 9 minutes 26 seconds

The track names are those of `ProjectFortress/TEST-RESULTS/fast-<track>/`. The times are of a machine at a load of 13 to 27 with other agents' runs. The misc track, which holds `OpenedSizeTableJUTest`, is the gate's; the test itself ran last (section 2).

## 8. The stages

None ran, as the section says: every edit is in the code generator, its tests, and two check programs of `explorations/`. STAGE_BLIND files: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/OpenedSizeTableJUTest.java`, `ProjectFortress/compiler_tests/OverloadLaterWide.fsi`, `OverloadLaterWide.fss`, `OverloadThroughLaterSupertrait.fss`, `.test`, `OverloadLaterWideGeneric.fsi`, `OverloadLaterWideGeneric.fss`, `OverloadThroughLaterSupertraitGeneric.fss`, `.test`, `OverloadThroughLaterSupertraitGenericLink.test`, `ExtendsClauseSizeArithCompiled.fss`, `.test`, `ProjectFortress/one_library_tests/OneLibraryRunMatrixBoundsEquality.fss`, `.test`, `OneLibraryRunMatrixBoundsEqualityLink.test`, `explorations/run-c4/src/MicroGptFlatCheck.fss`, `explorations/apl/mg/MicroGptAplCheck.fss`; and the gate's list, `explorations/compile-ladder/gate/suite-compiled.tsv`, one line, as step 10 asks. No file beyond the section's.

## 9. Sentences of the specification made false

None. `grep -rni 'first supertrait\|later supertrait' Specification/` prints nothing; `grep -rn '~1435'`, `'~1457'`, `'~1460'`, `'~1455'` and `'~1463'` over `Specification --include=*.tex` print nothing. Read and not made false: `Specification/appendices/changes.tex:1748-1751` ("a compiled call that opens a value of the trait to its size instantiates the called function when the call runs, at the size read off that value"), which the table keeps true; `Specification/basic/expressions/constant.tex:18-19` ("the compiled path computes a size when it names a class"), still true, and now incomplete: the compiled path also computes a size in an RTTI class's descriptor of a supertype (R-1455).

## 10. Points to report

- Each row's fix, by file and member: `CodeGen.java`, `laterSupertraitOverloadNames` (new) and five lines of `dumpOverloadedMethodChaining` (R-1435, R-1457's plain half); `laterSupertraitOverloadNames` and `mentionsTypeVariableOtherThan` (new) (R-1457's generic half); `openedSizeCall`, `openedSizeTable` (new) and the field `openedSizeTables`, set in both constructors (R-1460); `generateTypeReference`'s `IntArg` branch, `namesOnlySizeParameters`, `sizeParameterNames` and `computedSizeReference` (new), and the import of `IntBinaryOp` (R-1455).
- A program of the compiled tracks that changes its verdict, besides the rung's tests (reserved point): `tests/ExtendsClauseSizeArithWalk.fss` now passes compiled under both libraries and joins the gate's step 7 list under `one` (section 6). Every listed program passes (section 6), and the whole tracks are green (section 7). Reversible; it holds nothing.
- Each test, failing on the base and passing after: section 2. Promoted: `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality` to `OneLibraryRunMatrixBoundsEquality`; `compiler_tests/XXXOverloadThroughLaterSupertraitGeneric` (added by this rung) to `OverloadThroughLaterSupertraitGeneric`.
- The library jars whose methods change: `RangeInternals.jar`, the probe's 22 dispatch methods exactly; `fortress.FortressLibrary.jar`, the fourteen table methods of R-1460 (section 5). Reserved point reached: `fortress.FortressLibrary.jar` gains methods other than dispatch methods, the fourteen `openedSize` table methods that R-1460's fix writes; reversible, it holds nothing.
- The generic half of R-1457: fixed, its test promoted (section 2).
- C4's quick check compiled: 7 of 7, first failure none. C4's full check compiled: 40 of 40. The APL program's quick and full checks stop at R-1063's crash at link; C5's check against C4 at R-1436 (section 5).
- The two full checks' line, before and after, by file: section 1, row 5. The walk check of both: section 5.
- No row turned out not to be small.
- Open rows that cite a file I edited: section 12.
- STAGE_BLIND files: section 8.

## 11. Decisions

1. **R-1435 and R-1457: the probe's fix in the code generator**, not the library's `extends` clauses reordered (the way fork K1 names not taken), nor a typecase in `Range2D`'s `=`, nor a dispatch on the call's side. Evidence: the probe's sections 1 and 3; the gap holds for programs' own types (`OverloadThroughLaterSupertrait` against the prelude). Fork K1's default.
2. **R-1457's generic half: fixed in the same method** rather than left as an expected failure. Evidence: 16 lines; the test passes; the jars of both libraries keep the same methods as under the plain half; the neighbouring tests stay green. Fork K1's "where small".
3. **The generic test is the plain test's shape made generic**: in `compiler_tests`, against the prelude, with the named functional method `pairKind` and the dotted method `dottedKind` in place of the probe's `=`, since the gap is the code generator's on either library and the plain test asserts both kinds of method. Way not taken: a one-library test from `ExpGenMain.fss` as written, `=` alone.
4. **R-1460: the probe's static table per call site** (fork K1's default), not a table per callee nor one in `RTHelpers` (section 3).
5. **R-1455: the size folded in the RTTI class by `Naming.foldSize`**, all in `CodeGen.java`, not a new helper in the run time (a file beyond the section's) nor a name (section 3). The test reads the size through a dispatch as well as `size()`, so that it sees the descriptor that the fix writes: `size()` alone runs through the class that the loader names, and would pass whatever the RTTI held. Way not taken: the brief's sizes alone.
6. **R-1463: `ignore(...)`** (fork K1's default), not `else ()` nor a block (section 3).
7. **Failing runs first, all of them, on the base's build**, before my first build of any edit; the generic test's plain-named form on the old code, through `old-fortress.sh junit`, after the fix was written but before the tree's build of it. Way not taken: each row's test written after the previous row's build, which would have needed the old code for each.

## 12. Defects and their homes

- R-1435: home 1, repaired; `one_library_tests/OneLibraryRunMatrixBoundsEquality`.
- R-1457, both halves: home 1, repaired; `compiler_tests/OverloadThroughLaterSupertrait` and `OverloadThroughLaterSupertraitGeneric`.
- R-1460: home 1, repaired; `compiler/codegen/OpenedSizeTableJUTest`.
- R-1455: home 1, repaired; `compiler_tests/ExtendsClauseSizeArithCompiled`.
- R-1463: home 1, repaired; C4's full check compiled 40 of 40 (`run3.sh`); the APL program's full check compiled waits on R-1063 and R-1441.
- R-1307 (`XXXCrossComponentDispatchMethod`), seen still an expected failure: unchanged, another gap.
- No new defect was measured.

**Open rows that cite a file I edited (P-180; fork X3).** `python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE`: for `CodeGen.java`, R-1255, R-406, R-320, R-375, R-594, R-1212, R-1257, R-1310, R-1389, R-1420, R-1422, R-352, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1344, R-1345 and R-1461 stay: each is a gap of another member of the file (another construct, another phase or rung T's `genParallelExprs`, R-1461), beyond this section's rows (fork X3: the rung fixes no row beyond its section's). R-1457, R-1455 and R-1460 are this rung's and close. For `MicroGptFlatCheck.fss`, R-342 stays (walk's cache and the overload check, not this line); R-1463 closes.

## 13. Rules for the skills

- The skill's `references/compiler.md`, "What the two paths share", the "Dispatch" bullet ("But the class gets a dispatch method only for a name that its own type declares. If a later supertrait brings a more specific overload of an inherited name, the compiled path runs the less specific body. Walk runs the more specific one (F-490, ledger R-1457).") and "Traps of the compiled path", its last line ("The compiled path dispatches no overload that comes through a later supertrait"), are false on this tree: for the skill writer.
- A one-library compile of the fourteen components took 764 s in the listed run at a load of 20, against the skill's 135 to 160 s for `FortressLibrary`.

## 14. Commands

- `python3 -I explorations/compile-ladder/plan-41/probes/r1435/jar-methods.py <jar> | sort`, over each jar of the base build's `caches-one` and `caches` (read only) and of the tree's after a fix, then `comm -13` and `comm -23` of the two lists: what a fix adds to and removes from the library's classes.
