<!-- Probe of R-1435 on climb batch 40b's merged and repaired tree (f3a61e53ab), for the curator's plan 41: why two ranges of one shape compare unequal on the compiled path, a test-first fix of the code generator, and C4's quick check compiled with it. Nothing here is landed: the fix and its tests are fix.patch and tests.patch beside this file. -->

# R-1435: two ranges of one shape compare unequal compiled, and a fix

Tree: `f3a61e53ab`, seeded from `/home/user/fortress-base40b` into `/home/user/fortress-p1435`, branch `probe-r1435-2026-12-11`.

## 1. The answer

- **The cause is in the code generator, not the library.** A compiled trait's or object's class extends the class of its **first** supertrait only (`CodeGen.java:5970` for an object, `:7017` for a trait's class, at f3a61e53ab). Where a trait overloads an inherited method more specifically, its own class holds the dispatch method between the two (`dumpOverloadedMethodChaining`, `:1772`). But a type writes such a dispatch method only for a name that it declares itself: `nameToFSets` is filled from the type's own declarations (`:1850-1867`). So an object that reaches the narrower overload through a **later** supertrait inherits no dispatch at all. A call that arrives at the wider declaration's JVM method runs the wider body.
- **In the library**, `CompactFullRange2D` and `CompactFullRange3D` extend `{ CompactFullRange[\…\], FullRange2D }` and `{ …, FullRange3D }` (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`). `Range2D`'s `opr =(self, other: Range2D)` (`:248`) therefore comes through the later supertrait. The subarray assignment's `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) is a call in `FortressLibrary`, whose own dispatch method holds only `FortressLibrary`'s `=` declarations. It reaches the range through `Range[\I\]`'s functional method and runs `Range`'s body, `false` (`:4344`). Walk dispatches on the run-time types over every declaration and runs `Range2D`'s. The scalar ranges are unaffected, because `CompactFullScalarRange` lists `FullScalarRange` first (`:1300`).
- **The gap is general**, not specific to ranges. It holds for functional and dotted methods, on either library (section 3). Within one component it is hidden for a functional method, because there the caller's own dispatch method holds the narrower declaration. R-1307 is a different gap, on the call's side.
- **The fix**: one file, `CodeGen.java`, +69 −0 lines (49 of code). For a name that the type does not declare, it writes the dispatch method anyway, by `dumpOverloadedMethodChaining`'s own loop with no declaration of the type's own. It does so where the type inherits two declarations of the name, one strictly more specific, that do not both come through its first supertrait. It leaves out declarations with static parameters of their own, parametric operators, and domains that name a static parameter, as `narrowingBridges` does.
- **Test first, through the harness** (section 5). Two tests failed on f3a61e53ab and pass with the fix:
  - `compiler_tests/OverloadThroughLaterSupertrait`, new;
  - `one_library_tests/OneLibraryRunMatrixBoundsEquality`, promoted from `XXXOneLibraryRunMatrixBoundsEquality`, with the rank-3 case added.
- **C4's quick check, compiled with no vocabulary hack: 7 PASS of 7** (section 6). On f3a61e53ab it stops at R-1435, as the speed probe found on 8f138278c7. No next wall shows in the quick check.
- **Size of the change in the compiled library**: of the 19 library jars, only `RangeInternals.jar` changes. It gains 22 dispatch methods (`=`, `INTERSECTION` and `FORWARD_CMP` in the 2-D and 3-D ranges) and loses none (section 7). On 2-D ranges, walk and the fixed compiled path agree for `=`, `INTERSECTION`, `CMP`, `FORWARD_CMP` and subscripting.
- **Rows**:
  - closes R-1435;
  - leaves half of a new row open: the general gap, whose generic half the fix does not cover (`probes/ExpGenMain.fss`, section 8);
  - R-1307 is unchanged: `XXXCrossComponentDispatchMethod` still fails as expected.
- **Decisions for the curator**: one decision not taken, the generic half (section 11).

## 2. Reproduction on f3a61e53ab

All compiled runs below use `FORTRESS_LIBRARY=one` with a private copy of the tree's `caches-one`, filled by `OneLibraryComponents.test`, unless they name the prelude.

`probes/ExpRangeEq.fss` compares range bounds by `=`. The commands were `FORTRESS_LIBRARY=one FORTRESS_CACHES=<copy> bin/fortress compile ExpRangeEq.fss`, then `bin/fortress run ExpRangeEq`:

    matrix bounds false
    matrix bounds self false
    scalar 0#k = 0#k true
    vector bounds true
    array3 bounds false
    pair ranges false

The 2-D and 3-D ranges compare unequal even to themselves (`mb = mb`). Rank-1 ranges compare equal.

C4's quick check on f3a61e53ab (`run-c4-quick.sh <tree> before`, section 6) stops where the speed probe stopped on 8f138278c7:

    loader: max |P - P0| over 4192: diff 0.0 PASS
    corpus: max |row - golden| over documents 0..15: diff 0.0 PASS
    FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])
     to differently-sized subarray ([0,1,2,3,... 15] BY [0,1,2,3,... 15])
    rc=1

## 3. The cause, traced

**The classes.** `javap -p -c` on `RangeInternals.jar` (the tree's `caches-one`, before the fix) shows these classes:

- `RangeInternals$CompactFullRange2D` extends `FortressLibrary$\=CompactFullRange⟦Tuple⟦FZZ32,FZZ32⟧⟧$DefaultTraitMethods`. Its first supertrait's class holds no `=` method at `Range`'s descriptor except `Range`'s own.
- `RangeInternals$Range2D$DefaultTraitMethods` holds a method `=☞0(Range⟦Tuple⟦FZZ32,FZZ32⟧⟧)`. It tests `instanceof Range2D`, and then calls `=☞0(Range2D)`, else `=☞0♙`, the wider body. The object does not inherit this method, because the class of `FullRange2D`, its second supertrait, is not its superclass.
- No class in the jar that extends `CompactFullRange`'s class has the method. `FullScalarRange$DefaultTraitMethods` has the scalar one, and `CompactFullScalarRange`'s class extends it.

**The general form.** `probes/ExpOrdA.fs?` declares `trait R[\I\]` with `opr =(self, b: R[\I\]) = false`, `trait Q[\I\] extends R[\I\]`, and the callers `eqz` (at `R[\ZZ32\]`) and `eqq[\I\]`. `probes/ExpOrdB.fs?` declares `trait R2 extends R[\ZZ32\]` with `opr =(self, other: R2)`, `object First extends { R2, Q[\ZZ32\] }` and `object Second extends { Q[\ZZ32\], R2 }`. `probes/ExpOrdMain.fss` calls them. The commands were `bin/fortress ExpOrdMain.fss` (walk), then `FORTRESS_LIBRARY=one … bin/fortress link ExpOrdMain.fss` and `run ExpOrdMain`:

    walk:     first: direct true, at R true, generic true
              second: direct true, at R true, generic true
    compiled: first: direct true, at R true, generic true
              second: direct true, at R false, generic false

Two things decide it: the supertrait's place, and the caller's component. `probes/ExpTraitOrder.fss` puts the same declarations in one component, and its compiled run prints `true` for all six. There, the component's own dispatch method of `=` holds `R2`'s functional method, so the call never relies on the object's class. The javap of its `Second` class shows no `=` method at `R⟦ZZ32⟧`'s descriptor all the same.

**Dotted methods.** The new test's print variant (`probes/OverloadLaterPrint.fss`) shows the same gap for a dotted method. It ran under walk, then compiled against the prelude with `bin/fortress link`, then `run`:

    walk:            functional method, Narrow a later supertrait: narrow
                     dotted method, Narrow a later supertrait: narrow
    compiled (base): functional method, Narrow a later supertrait: wide
                     dotted method, Narrow a later supertrait: wide
                     functional method, Narrow the first supertrait: narrow

**Walk's answer is the rule.** `Specification/basic/overloading.tex`, section "Overloading Resolution", says that a call dispatches to the most specific declaration applicable at run time. Section "Applicability to Dotted Method Calls" says the same for a dotted call, with the receiver's dynamic type. The order of an `extends` clause plays no part.

**Not the call's side (R-1307).** `STypesUtil.reachedOverloadings` adds no functional or dotted method to a call's dispatch set (`scala_src/useful/STypesUtil.scala:1226-1229`). That is R-1307's limit, and it would not reach `Range2D`'s `=` here either, because `Range2D` does not lie below `CompactFullRange[\I\]` at the call's static type. The receiver's class is the place that sees the run-time type, and it is the class that lacked the dispatch.

## 4. The fix

`fix.patch` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` only):

- **A new private method, `laterSupertraitOverloadNames`.** It returns the names that the current type inherits two declarations of, where all of these hold:
  - the two have the same `self` position;
  - one domain at the type's instance lies strictly below the other;
  - the two do not both come through the first supertrait. The first supertrait's declarations are `firstSupertraitMethods`, the set that `dumpMethodChaining` uses. A payload object's class extends no supertrait's class, so for a payload object no declaration counts as coming through the first.

  It skips a name where a declaration has static parameters of its own or is a `ParametricOperator`, or where a domain names a static parameter (`mentionsTypeVariable`), as `narrowingBridges` does.
- **Five lines in `dumpOverloadedMethodChaining`.** Each such name that the type does not declare is entered in `nameToFSets` with no declaration of its own. The method's existing loop then gathers the inherited declarations that no override hides, and `generateTopLevelOverloads` writes the dispatch method in the type's class. The dispatch is written as a bridge (`CodeGenClassWriter`), ahead of `dumpMethodChaining`'s forwarders. So it takes the wider declaration's name and descriptor, and the forwarders keep the others.

Size: +69 −0 lines: 49 of code, 19 of comment, 1 blank. No other file changes.

After all the runs, I restored two lines of `CodeGen.java` that my edit had left without their trailing whitespace, so that the patch has no removed line. `ant compileAll` then wrote the implementation stamp `5d2b629571330cca6bea7e3a8d48898a16c56768`. That is the stamp of the build under which every run after the fix ran, as the caches that those runs filled record it. The build on the base had `f8c490c4944d6862947aabd946a368bb4ed177e7`. So the tested implementation is byte for byte the patch's. `ProjectFortress/src-one` holds no copy of `CodeGen.java`. Both patches apply to f3a61e53ab (`git apply --check` on an export of the base).

## 5. Tests: failing, then passing

`tests.patch` holds the tests, and copies are in `tests/`:

- **`compiler_tests/OverloadThroughLaterSupertrait.fss`, `.test` (link, run), with its helper `OverloadLaterWide.fsi`, `.fss`.** The helper declares `trait Wide`, with the functional method `pairKind(self, other: Wide)` and the dotted method `dottedKind(other: Wide)`, and `trait Plain extends Wide`. It also declares `pairKindAtWide` and `dottedKindAtWide`, which call them at `Wide`'s type. The test declares `trait Narrow extends Wide`, with both methods at `Narrow`, and `object NarrowFirst extends { Narrow, Plain }` and `object NarrowLater extends { Plain, Narrow }`. It asserts `"narrow"` five times. The test compiles against the prelude: the gap is the code generator's, on either library.
- **`one_library_tests/OneLibraryRunMatrixBoundsEquality.fss`, `.test` (link, run).** It is promoted from `XXXOneLibraryRunMatrixBoundsEquality` (renamed with `git mv`), with its `OneLibraryRunMatrixBoundsEqualityLink.test` renamed inside. It asserts the matrix case as before, and adds the rank-3 case (`array3[\RR64,2,2,2\]`, `t.bounds = u.bounds`, `t[:] := u`), the form that C4's vocabulary uses. Its `println("REACHED")` is gone; it prints `PASS` last.

**Before the fix**, on f3a61e53ab's build, with nothing of the fix built:

    $ echo "Expected failure: junit.sh reports FAILURES!!! with 1 failure of 2 tests: OneLibraryRunMatrixBoundsEqualityLink links (green), and the run of OneLibraryRunMatrixBoundsEquality fails at its first assertion, 'two 2 by 2 matrices have equal bounds' (the compiled m.bounds = n.bounds is false), red"
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh before ProjectFortress/one_library_tests OneLibraryRunMatrixBoundsEqualityLink.test OneLibraryRunMatrixBoundsEquality.test
    FAIL: two 2 by 2 matrices have equal bounds
    Failed to satisfy run_out_contains; expected
    FAILURES!!!
    Tests run: 3,  Failures: 1,  Errors: 0

The count is 3, not the 2 that the echo said, because the run test's own `link` is a JUnit case too. The failure is the one expected.

    $ echo "Expected failure: junit.sh reports FAILURES!!! with 1 failure of 2 tests: OverloadThroughLaterSupertrait links (green), and its run fails at the second assertion, 'functional method, Narrow a later supertrait' (the call through Wide runs Wide's pairKind, \"wide\"), red"
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh before ProjectFortress/compiler_tests OverloadThroughLaterSupertrait.test
    . link ProjectFortress/compiler_tests/OverloadThroughLaterSupertrait  OK (time = 24816ms)
    FAIL:  wide =/= narrow; functional method, Narrow a later supertrait
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

**After the fix**, after `ant compileAll`, which started both caches folders again:

    $ FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh after ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunMatrixBoundsEqualityLink.test OneLibraryRunMatrixBoundsEquality.test
    . run ProjectFortress/one_library_tests/OneLibraryRunMatrixBoundsEquality (11464ms) PASS
    OK (17 tests)

The fourteen components of the one library compile with the fix, and the promoted test passes. Then came the library order (five jars), and:

    $ ONE_JVM=1 …/junit.sh after ProjectFortress/compiler_tests OverloadThroughLaterSupertrait.test
    . run ProjectFortress/compiler_tests/OverloadThroughLaterSupertrait (2094ms) PASS
    OK (2 tests)

**Neighbouring tests**, run once with the fix. These are the tests of the later-supertrait bridges (F-455), of R-1307, and of the one library's 2-D ranges and matrices:

    $ FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh siblings ProjectFortress/one_library_tests OneLibraryOpenRangeSubscript.test OneLibraryRunOpenRangeSubscript.test OneLibraryRangeTwoDimensionSubscriptLink.test OneLibraryRangeTwoDimensionSubscript.test OneLibraryRunMatrixElements.test OneLibraryRunMatrixRead.test OneLibraryRunMatrixSizes.test OneLibraryRunRangeAtMostLink.test OneLibraryRunRangeAtMost.test OneLibraryRunRangeEveryLink.test OneLibraryRunRangeEvery.test OneLibraryRunViewBelowMatrix.test OneLibraryRunWholeVectorAssign.test OneLibraryRunStringIndicesThroughIndexed.test OneLibraryRunArrayMapThroughArray.test OneLibraryRangeReduction.test
    OK (27 tests)
    $ ONE_JVM=1 …/junit.sh siblings ProjectFortress/compiler_tests GenericNarrowThroughLaterSupertrait.test TupleBridgeThroughLaterSupertrait.test OverrideBridgeInheritedTarget.test InheritedGenericMethodCalledByName.test CrossComponentDispatchMethodLink.test XXXCrossComponentDispatchMethod.test TraitTableApiTraitCompiled.test
    . run ProjectFortress/compiler_tests/XXXCrossComponentDispatchMethod (1325ms) REACHED
    Saw expected failure (Exit code != 0)
    OK (13 tests)

The whole tracks were not run: after an edit of the code generator they are left to the gate.

## 6. C4's quick check, compiled, no vocabulary hack

`run-c4-quick.sh <tree> <label>` is decision D's `compiled` mode (`plan-40/decision-d/run.sh`) for the quick check only. It lays out `explorations/run-c4/src`, the same seven files as decision D's folder (compared byte for byte). It copies `caches-one` privately, then runs `FORTRESS_LIBRARY=one bin/fortress link MicroGptFlatQuick.fss` and `bin/fortress run MicroGptFlatQuick` at `FORTRESS_THREADS=1`. With the fix, run as `run-c4-quick.sh /home/user/fortress-p1435 after`:

    batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (12113 ms): diff 0.0 PASS
    step 0 batch 1: max |P after Adam - golden| over 4192: diff 2.7755575615628914E-16 PASS
    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (675 ms): diff 4.440892098500626E-16 PASS
    total 29 s
    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS

No next wall shows in the quick check. The five-step program `MicroGptFlat` was not run, since the brief asks for the quick check. The step times are from a machine at a load of about 20 on 4 CPUs and are no measurement.

## 7. What else the fix changes

`jar-methods.py` lists each class's methods from the class files. I compared the 14 one-library jars before the fix (a copy taken after `OneLibraryComponents.test` on the base build) with the same jars after it, and did the same for the prelude's 5 jars. Only `RangeInternals.jar` changed: +22 methods, −0. All 22 are dispatch methods at a wider declaration's descriptor:

- `=☞0(Range⟦…⟧)` in `CompactFullRange2D`, `CompactFullRange3D`, `ExtentRange2D`, `ExtentRange3D`, `LeftRange2D`, `LeftRange3D`, `RightRange2D`, `RightRange3D`, `OpenRange2D`, `OpenRange3D`, `StridedFullRange2D` and `StridedFullRange3D`, and in the classes of `FullRange2D` and `FullRange3D`;
- `CAP☞0(Range⟦…⟧)` at `BoundedRange`'s return type, and `FORWARD_CMP☞0(Range⟦…⟧)`, in `CompactFullRange2D`, `CompactFullRange3D`, `StridedFullRange2D` and `StridedFullRange3D`.

`FortressLibrary.jar` and the other 17 jars keep the same methods.

`INTERSECTION` and `FORWARD_CMP` now dispatch too, so their compiled answers can change. `probes/ExpRange2D.fss` calls each at `Range[\(ZZ32,ZZ32)\]`'s type, and subscripts a matrix by a 2-D range. Walk and the fixed compiled path print the same lines:

    eq a c true, eq a b false, eq a d true
    cap a b ([1,2] BY [1,2]), cap b a ([1,2] BY [1,2])
    cmp a b GreaterThan, cmp b a LessThan, cmp a c EqualTo
    fcmp a b GreaterThan, fcmp a c EqualTo
    sub ([0,1] BY [0,1]) 2.0
    3d eq true

This program was not run on the base, so it shows no change, only agreement. With the fix, `ExpRangeEq` prints `true` on all seven lines, and `ExpOrdMain` and `ExpTraitOrder` print `true` on all six (rerun with the commands of section 3).

## 8. What the fix leaves

**Generic declarations.** `probes/ExpGenA.fs?` and `probes/ExpGenMain.fss` have the shape of `ExpOrd`, with a generic `trait R2[\I\]` and generic objects `First[\I\]` and `Later[\I\]`. With the fix, walk and then compiled:

    walk:     generic object, R2 first: true    generic object, R2 later: true
    compiled: generic object, R2 first: true    generic object, R2 later: false

The fix skips such a name, where the domain `R2⟦I⟧` names a static parameter. It skips the same at a method with static parameters of its own, and at a parametric operator. Neither the one library nor C4 reaches this case: the jar comparison shows that `FortressLibrary`'s generic types gained nothing, and C4's quick check passes. The draft row in section 10 holds the gap.

## Decisions

1. **The fix goes in the code generator, not the library.** The alternatives were:
   - put `FullRange2D` and `FullRange3D` first in the two objects' `extends` clauses (two lines of `RangeInternals.fss`);
   - redeclare `=` at `Range[\…\]`'s parameter type in `Range2D` and `Range3D` with a `typecase`;
   - give `Range`'s `=` a structural body.

   Each of these works around one instance. The defect is the code generator's departure from `overloading.tex`, "Overloading Resolution". It reaches programs' own types on either library and dotted methods (section 3), and both paths are to agree (P-180). The library's declarations are valid and walk runs them. No decision of the curator covers the choice; I acted on the reading that a gap is fixed where it is, not by a workaround in the code that meets it.
2. **The scope** leaves out declarations with static parameters of their own, parametric operators, and domains that name a static parameter. `narrowingBridges` and `laterSupertraitBridges` leave out the same, and a dispatch among generic members meets the code generator's open generic-dispatch rows (R-1354, R-1437). The generic half stays open (section 8; question 1).
3. **Where the tests go.** The mechanism's test is in `compiler_tests`, against the prelude, because the gap is not the one library's. R-1435's own `XXX` test is promoted in `one_library_tests`, as R-1435's row names it, and it gains the rank-3 case, a case of the same kind, so that each case is asserted in one test.
4. **No whole track was run.** I ran the 13 neighbouring tests instead (section 5). A rung that takes the fix runs the gate.

## Defects

- **R-1435**, repaired by `fix.patch`: compiled against the one library, 2-D and 3-D ranges' `=` is `false`, even `r = r`. The test is `one_library_tests/OneLibraryRunMatrixBoundsEquality`, a plain gated test once the fix lands.
- **The general gap** (a draft new row, section 10): an object that reaches a trait's more specific overload through a later supertrait runs the wider body at a call through the wider declaration. It holds for functional and dotted methods, on either library. The non-generic half is repaired by `fix.patch`, with the test `compiler_tests/OverloadThroughLaterSupertrait`. The generic half is not repaired: `probes/ExpGenMain.fss` shows it, and it needs a row and, when a rung works there, an `XXX` test, since `overloading.tex` settles it.
- No defect was read in the code without a run.

## Sentences of the specification made false

None. `grep -rni 'first supertrait\|later supertrait'` over `Specification/` finds nothing, and the fix changes no rule.

## For FACTS

1. **A compiled trait's or object's class dispatches among the overloads of a method that it inherits only where the type declares the name itself or reaches every overload through its first supertrait.** Compiled path, f3a61e53ab. The class extends its first supertrait's class only (`CodeGen.java:5970`, `:7017`). `dumpOverloadedMethodChaining` writes a dispatch only for the type's own names (`:1850-1867`).
   - **So:** where a more specific overload comes through a later supertrait, a call that reaches the object at the wider declaration's descriptor runs the wider body; walk runs the narrower. Such calls are a dotted call through the wider trait, or a functional call from a component whose own dispatch lacks the narrower declaration.
   - **Limits:** a functional call within the component that declares both is dispatched by the caller's own dispatch method and is right. A same-parameter-type narrowing through a later supertrait is bridged (F-455); this fact is about different parameter types.
   - **The choice it guards:** a worker who reads F-455 ("a call through any supertrait finds the declaration that the type provides") would expect overloads to be dispatched too, and that the order of an `extends` clause plays no part. They are not, and it does, until `fix.patch` lands.
   - **Defects:** the draft new row (section 10), and R-1435 as its instance in the one library.
   - **Evidence:** `probes/ExpOrdMain.fss` and `probes/OverloadLaterPrint.fss`, run with their outputs in section 3; the javap of `CompactFullRange2D` and `Range2D$DefaultTraitMethods`, also section 3.
   - **Detail:** sections 3 and 4.
2. **Compiled against the one library, `=` between two rank-2 or two rank-3 ranges at `Range`'s type answers `Range`'s body, `false`, even for a range and itself, while rank-1 ranges compare correctly.** f3a61e53ab.
   - **Cause:** `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` first; the other 2-D and 3-D range objects lacked the dispatch too (section 7). `CompactFullScalarRange` lists `FullScalarRange` first (`RangeInternals.fss:1300`).
   - **So:** C4's quick check stops at `FlatArrays.fss:123` ('Can't assign indexed with bounds …'), and so does every `m[:] := n` between such arrays.
   - **Defect:** R-1435.
   - **Evidence:** `probes/ExpRangeEq.fss` (section 2), `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality`.
   - **Detail:** sections 2 and 3.
3. **With `fix.patch` on f3a61e53ab, C4's quick check passes 7 of 7 compiled against the one library at one thread, with no vocabulary hack, and only `RangeInternals.jar` among the 19 library jars changes (+22 dispatch methods, −0).**
   - **The number:** 7 of 7 checks of `MicroGptFlatQuick`. The 22 methods are listed in section 7.
   - **Limits:**
     - a probe tree, not landed;
     - `MicroGptFlat`'s five steps, four threads and C5 were not run;
     - the whole tracks were not run.
   - **The choice it guards:** the next batch can take R-1435's fix in place of the vocabulary hack (`c4-r1435-hack.patch`), with no model or vocabulary line changed.
   - **Defect left:** the generic half of the draft row.
   - **Evidence:** `run-c4-quick.sh`, with its output in section 6; `jar-methods.py`, section 7.
   - **Detail:** sections 6 and 7.

## Draft rows

A rewrite of R-1435, with its cause traced. It stays `NEGATIVE-VERIFIED` until a fix lands. When the new row below is added, add its number to the siblings:

    | 1435 | compiled against the one library, the bounds of two matrices of one shape compare unequal, so `m[:] := n` fails, 'Can't assign indexed with bounds ([0,1] BY [0,1]) to differently-sized subarray ([0,1] BY [0,1])'; walk compares them equal and assigns | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Overloading Resolution" | `ProjectFortress/one_library_tests/XXXOneLibraryRunMatrixBoundsEquality.test` | climb batch 40b rung D | siblings: R-1300, R-481. `CompactFullRange2D` and `CompactFullRange3D` reach `Range2D`'s and `Range3D`'s `=` through a supertrait not their first (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`); their classes extend `CompactFullRange`'s class only and write no dispatch among `=`'s overloads (`CodeGen.java:5970`, `:1850-1867` at f3a61e53ab), so `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) runs `Range`'s `=`, `false` (`:4344`). Scalar ranges list `FullScalarRange` first (`RangeInternals.fss:1300`) and compare equal. Fix and test: `explorations/compile-ladder/plan-41/probes/r1435/`. |

A new row, for section 5, "Overloading on the compiled path: checker and dispatch":

    | ? | on the compiled path an object that reaches a trait's more specific overload of an inherited method through a supertrait not its first runs the wider body where a call reaches it at the wider declaration from another component: `pairKind(self, other: Narrow)` loses to `pairKind(self, other: Wide)` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Overloading Resolution" | `explorations/compile-ladder/plan-41/probes/r1435/probes/ExpOrdMain.fss` | plan 41 probe r1435 | siblings: R-1435, R-1307. An object's or trait's class extends its first supertrait's class only (`CodeGen.java:5970`, `:7017` at f3a61e53ab) and writes a dispatch among a method's overloads only for a name it declares itself (`dumpOverloadedMethodChaining`, `:1850-1867`). Functional and dotted methods, on either library; within one component the caller's own dispatch hides it for a functional method. The probe's fix covers declarations without static parameters; a domain that names a static parameter, as in a generic object, stays (`probes/ExpGenMain.fss`). Walk runs the narrower one. |

Both lines pass `ledger.py`'s template check. That check ran on scratch copies of the ledger: `rewrite 1435` with `--root /home/user/fortress`, where the `XXX` test still exists, and `add --section '5. Overloading on the compiled path: checker and dispatch'`. When `fix.patch` lands:

- close R-1435 with the test `OneLibraryRunMatrixBoundsEquality`;
- note on the new row that its non-generic half is fixed by the same commit, with the test `OverloadThroughLaterSupertrait`;
- change the new row's reproducer to an `XXX` test of the generic half, written from `probes/ExpGenMain.fss`.

## Commands

- `run-c4-quick.sh <tree> <label>`: C4's quick check, compiled against the one library, with no hack (section 6).
- `python3 -I jar-methods.py <jar>`: one line per method of each class in a jar. It reads the class files with no JVM. Compare two `sort`ed lists with `comm` to see what a code-generator change adds to the library's classes.
- `javap -p -c '<Class>.class'` on a jar unzipped from `caches-one/bytecode_cache/` shows a class's superclass and dispatch methods. Unzip warns about backslashes in the names, which is harmless.
- `ledger.py rewrite N FILE --root <tree> --ledger <copy> --history <copy>` and `ledger.py add FILE --section TITLE --ledger <copy> --history <copy>` check a draft row against the template without touching the record. Use `--root` to name a tree where the reproducer exists.
- Probes, compiled: `FORTRESS_LIBRARY=one FORTRESS_CACHES=<copy of caches-one> bin/fortress link P.fss`, then `bin/fortress run P`, from the probe's folder. Walk: `FORTRESS_CACHES=<private folder> bin/fortress P.fss`.

## Rules for the skills

- **A compiled class extends only its first supertrait's class.** When a compiled run of an object disagrees with walk at a method that a later supertrait declares, compare the object's class with its later supertraits' classes by `javap` first. A dispatch or bridge that one of them holds may be missing in the object's (sections 3 and 7).
- **A one-library check after a build that started the caches again** needs `OneLibraryComponents.test` first. Under a load of about 20 it took 12.5 minutes, of which `FortressLibrary` took 450 s against `build-and-caches.md`'s 135 to 160 s. Plan for it in a seeded worktree whose base build is at another commit, where the first build always starts both folders again.

- **Whether a tested build still holds.** An edit of a Java source that changes no code, such as whitespace, still makes `ant compileAll` start both caches folders again, because the sources' hash changed. Compare `ProjectFortress/build/implementation.stamp` with the `implementation.stamp` of a caches folder that the tested runs filled: equal stamps mean that the implementation is the tested one, byte for byte (section 4).

## Questions for the curator

1. **Decision not taken: the generic half of the gap.**
   - (a) A rung takes `fix.patch` as it is, closes R-1435, and records the generic half in the new row with an `XXX` test.
   - (b) The rung also extends the fix to declarations whose domains name a static parameter. That is a dispatch among generic instances, in the area of R-1354 and R-1437.

   Evidence: `probes/ExpGenMain.fss` prints `false` compiled with the fix and `true` under walk (section 8). No library jar and no part of C4's quick check reaches the case (sections 6 and 7). I would take (a), since (b) is not needed for microGPT. The choice of scope is yours.
