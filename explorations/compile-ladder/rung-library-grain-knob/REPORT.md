# Rung G of climb batch 41: one grain knob for the ranges, the strided ranges and the matrix product (P-186), R-609 and R-522

- problem: the matrix product's recursion to single elements held about two thirds of microGPT's compiled step, and its leaf made walk's step about twice and the compiled step 1.3 to 2.9 times as fast with every value the same; `explorations/perf-probes/microgpt-compiled/REPORT.md:313` (section 8), FACTS F-489 (`explorations/coordinator/FACTS.md:43`).
- spec: for the grain none: `grep -rni 'grain' Specification --include=*.tex` finds only the unit `grain` of `Specification/basic-lib/dimensions.tex:254`, `:300`; the blocked range whose blocks below a size run in sequence is an example, `Specification/advanced/parallelism-locality/defining-generators.tex:62-81`; for R-609 `Specification/basic/expressions/ranges.tex:117-126` (":b:c is treated as l:b:c"); for R-522 `Specification/basic/expressions/ranges.tex:104-111`, a range over `ZZ32`.
- precedent: the scalar range's own grain test `0 <= (hi DOTMINUS lo) < grainSize` (`Library/RangeInternals.fss:1389`); the speed probe's `matrix-leaf.patch` and `strided-grain.patch` (`explorations/perf-probes/microgpt-compiled/matrix-leaf.patch:1`, `strided-grain.patch:1`); the prelude's binding of the same helper, `import java com.sun.fortress.nativeHelpers.{runtime.loopChunk => jLoopChunk}` (`Library/CompilerLibrary.fss:20`); the one library's binding of another `runtime` helper, `printTaskTrace` (`Library/FortressLibrary.fss:4858`); the run time's other knobs, each read from the environment by `FortressExecutable` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressExecutable.java:37-60`).
- deviation: the knob's default is 16, not the 1 of `FortressExecutable.getLoopChunk` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/LoopChunk.java:13`), as fork G2 gives it; the strided grain tests `(0 <= (hi DOTMINUS lo)) AND ((hi DOTMINUS lo) DIV str < grainSize)` where the probe wrote `(hi - lo) DIV str < grainSize` (`Library/RangeInternals.fss:1575`); the leaf's test is per dimension, `i <= matrixGrain AND j <= matrixGrain AND k <= matrixGrain`, where the probe tested `i j k <= matrixGrain` (`Library/FortressLibrary.fss:3174`, fork G1); R-609's completion is in the axis's `narrowToRange`, at ranks 1, 2 and 3, not in `RightScalarRange`'s own members that the section names (`Library/RangeInternals.fss:1136`, `:1233`, `:1321`); R-522's last element and count take no difference of the bounds at all, through each bound's residue and quotient (`Library/RangeInternals.fss:69`, `:1099`).
- historical: `Library/RangeInternals.fss`, `Library/FortressLibrary.fss`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressExecutable.java`, `ProjectFortress/other_compiler_tests/atomic4.fss`, `ProjectFortress/other_compiler_tests/nestedTransactions1.fss`, `ProjectFortress/other_compiler_tests/nestedTransactions2.fss`, `ProjectFortress/tests/RangePrototype.fss`; none else (`ProjectFortress/src/com/sun/fortress/runtimeSystem/LoopChunk.java:1` is new).

One launch worked this rung. Every commit is on `wip/rung-library-grain-knob`; the code's last commit is `cb726a8a86`.

## 1. What changed and why

| commit | change |
|---|---|
| `3f562f008e` | The knob: `runtimeSystem/LoopChunk` reads `FORTRESS_LOOP_CHUNK` once, 16 where unset, a value below 1 read as 1, and makes no task-runner group; `nativeHelpers/runtime.loopChunk()` and `FortressExecutable.loopChunk` read it. Tests `tests/GrainKnobDefaultWalk.fss`, `compiler_tests/GrainKnobDefaultCompiled`. |
| `01999eef00` | The scalar range: `RangeInternals`' `grainSize` is the knob, read once through a private binding `grainKnob` (`Library/RangeInternals.fss:21-23`). `tests/ParRangeGrainWalk.fss` reads the knob through its own binding, so its order checks hold at the knob's value. |
| `627ba1be80` | The strided ranges: each of `StridedFullParScalarRange`'s four `lop` functions runs a block of at most `grainSize` elements as the sequential strided range, from `hi` down for a negative stride (`Library/RangeInternals.fss:1575`, `:1597`, `:1620`, `:1646`). Test `tests/StridedGrainWalk.fss`. |
| `0ec18b6e00` | The matrix product: `private matrixGrain: ZZ32 = matrixGrainKnob()` before `trait Matrix` (`Library/FortressLibrary.fss:3127-3129`), and `mul`'s local `leaf`, run by `mm` and `mma` where every dimension is at most `matrixGrain` (`:3155-3175`, `:3202-3203`). Tests `tests/MatrixProductLeafWalk.fss`, `one_library_tests/OneLibraryRunMatrixProductLeaf`. |
| `284d39a074` | Five compiled tests whose parallel loop ran over at most seventeen elements loop over a longer range (section 6). |
| `80544f8ba2` | R-609: the axis's `narrowToRange` completes an implicit `:b:c` as `l:b:c` through a private `leftCompleted`, at ranks 1, 2 and 3. The promoted `tests/SubscriptImplicitStridedRange.fss`, with cases of rank 2 and 3 added. |
| `063b6ffdc8` | R-609's team test: `tests/RangePrototype.fss`'s loop "nonempty indexed" expects the completed range's bounds error and intersection (section 6). |
| `cb726a8a86` | R-522: `ScalarRange.check` compares the bounds' residues, `FullScalarRange.imposeStride` tests the stride's sign against `r > l` and takes the last element from the residues, `StridedFullScalarRange.size` counts the strides through a private `stridesBetween`. The promoted `tests/StridedSpanWalk.fss`. |

**The knob as made.** `LoopChunk.value` is `FORTRESS_LOOP_CHUNK` parsed once, 16 where the variable is unset, at least 1 (`ProjectFortress/src/com/sun/fortress/runtimeSystem/LoopChunk.java:12-24`). Readers: `nativeHelpers/runtime.loopChunk()` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/runtime.java:29`), which both paths run through a `builtinPrimitive` binding and the prelude through its `import java`; `FortressExecutable.loopChunk` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressExecutable.java:28`), read by nothing else in the tree. The one library reads it in two private top-level variables, `RangeInternals`' `grainSize` (`Library/RangeInternals.fss:21`) and `FortressLibrary`'s `matrixGrain` (`Library/FortressLibrary.fss:3127`), each once, when its component loads under walk and when its class initialises compiled; the prelude's `parloop` reads it at each call (`Library/CompilerLibrary.fss:358`), its text unchanged (P-37). What a run reads, by direct runs of the two tests on `3f562f008e`'s build: unset, 16 under walk and compiled; `FORTRESS_LOOP_CHUNK=4`, 4 on each path; `=0`, 1 on each path.

    cd ProjectFortress; ../bin/fortress tests/GrainKnobDefaultWalk.fss              -> loop chunk 16 / PASS
    FORTRESS_LOOP_CHUNK=4 ../bin/fortress tests/GrainKnobDefaultWalk.fss             -> loop chunk 4 / FAIL: a ZZ32: 4 =/= a ZZ32: 16; ...
    FORTRESS_LOOP_CHUNK=0 ../bin/fortress tests/GrainKnobDefaultWalk.fss             -> loop chunk 1 / FAIL: a ZZ32: 1 =/= a ZZ32: 16; ...
    ../bin/fortress run GrainKnobDefaultCompiled                                     -> loop chunk  16 / PASS
    FORTRESS_LOOP_CHUNK=4 ../bin/fortress run GrainKnobDefaultCompiled               -> loop chunk  4 / FAIL:  4 =/= 16; ...

Walk's read makes no compiled pool. With `-verbose:class`, a walk run of `tests/GrainKnobDefaultWalk.fss` loads, of `runtimeSystem`, only `LoopChunk`; the old code (`old-fortress.sh`) loads `FortressExecutable`, `FortressTaskRunnerGroup`, its thread factory and a `FortressTaskRunner`:

    ## new code, walk: classes loaded under runtimeSystem
    [4.018s][info][class,load] com.sun.fortress.runtimeSystem.LoopChunk
    ## old code, walk
    [3.766s][info][class,load] com.sun.fortress.runtimeSystem.FortressExecutable
    [3.766s][info][class,load] com.sun.fortress.runtimeSystem.FortressTaskRunnerGroup

**The leaf as made.** `mul`'s local `leaf(a,i,b,j,c,k,acc)` computes the block's `i` by `k` results with three nested `while` loops; each result starts from its first product, or from `res.get(p,q) + ` it where `acc` (in `mma`), and adds the block's other products from left to right, as the recursion adds them: the recursion splits `j` in sequence, `mm` over the first part then `mma` over the rest, and each `mma` leaf adds `res.get(a,c) + pr` (`Library/FortressLibrary.fss:3155-3172`). `mm` and `mma` call it first where `i <= matrixGrain AND j <= matrixGrain AND k <= matrixGrain` (fork G1, per dimension); above it the team's recursion is unchanged. At microGPT's sizes, at 16, a product of 16 by 64 by 16 is four leaves, and smaller ones one.

**The strided grain as made.** Each `lop(lo, hi)` of `StridedFullParScalarRange.generate` and `.loop` runs `StridedFullSeqScalarRange(lo,hi,str)`, or `(hi,lo,str)` for a negative stride, where `0 <= hi DOTMINUS lo` and `(hi DOTMINUS lo) DIV str < grainSize` (the stride's absolute value `str'` for a negative stride), that is where the block holds at most `grainSize` elements; the wrapping difference is the scalar range's own form, and a span that leaves `ZZ32` reads negative and splits.

## 2. The tests: each failing run and each passing run

Each `Expected failure:` line below is as the call echoed it; the runs are through the harness, on the base's code, before the edit of the code they test was built or the library source they read was edited.

**On the base** (`3f562f008e`'s parent, the base `76ef521a45`, unchanged code):

    Expected failure: GrainKnobDefaultWalk red on the base: its assert fails, the knob read 1 where 16 is asserted (loop chunk 1)
    Expected failure: SubscriptImplicitStridedRange red on the base: its first assert fails, arr[:3:2] starts at arr[1], 11, not 10
    Expected failure: StridedSpanWalk red on the base: after REACHED, IntegerOverflow at the construction of zMax:zMin:1
    Expected (guards, green on the base): StridedGrainWalk and MatrixProductLeafWalk pass
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-library-grain-knob/h-base ProjectFortress/tests/GrainKnobDefaultWalk.fss ProjectFortress/tests/SubscriptImplicitStridedRange.fss ProjectFortress/tests/StridedSpanWalk.fss ProjectFortress/tests/StridedGrainWalk.fss ProjectFortress/tests/MatrixProductLeafWalk.fss
    . interpret .../MatrixProductLeafWalk / PASS / OK (time = 22090ms)
    . interpret .../StridedSpanWalk / REACHED / UNEXPECTED exception / FortressException: IntegerOverflow
    . interpret .../StridedGrainWalk / PASS / OK (time = 3711ms)
    . interpret .../GrainKnobDefaultWalk / loop chunk 1 / FAIL: a ZZ32: 1 =/= a ZZ32: 16; the grain knob where FORTRESS_LOOP_CHUNK is unset
    . interpret .../SubscriptImplicitStridedRange / FAIL: a ZZ32: 11 =/= a ZZ32: 10; ranges.tex, section "Ranges": the implicit range :3:2 is treated as l:3:2, ...
    Tests run: 5,  Failures: 3,  Errors: 0

    Expected failure: GrainKnobDefaultCompiled red on the base: the run prints 'loop chunk 1' and the prelude's assert fails at 1 against 16, so the run's PASS check is unmet
    Expected (guard, green on the base): OneLibraryRunMatrixProductLeafLink and OneLibraryRunMatrixProductLeaf pass under the one library
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base-prelude ProjectFortress/compiler_tests GrainKnobDefaultCompiled.test
    . run ProjectFortress/compiler_tests/GrainKnobDefaultCompiled (736ms) loop chunk  1
    FAIL:  1 =/= 16; the grain knob where FORTRESS_LOOP_CHUNK is unset
    Failed to satisfy run_out_contains; expected
    Tests run: 2,  Failures: 1,  Errors: 0
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base-one ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunMatrixProductLeafLink.test OneLibraryRunMatrixProductLeaf.test
    . run ProjectFortress/one_library_tests/OneLibraryRunMatrixProductLeaf (4007ms) PASS
    OK (17 tests)

**After each edit:**

    $ harness-one.sh .../h-s1 ProjectFortress/tests/GrainKnobDefaultWalk.fss                       (on 3f562f008e's build)
    loop chunk 16 / PASS / OK (1 test)
    $ junit.sh s1-prelude ProjectFortress/compiler_tests GrainKnobDefaultCompiled.test
    . run ProjectFortress/compiler_tests/GrainKnobDefaultCompiled (627ms) loop chunk  16 / PASS / OK (2 tests)

    $ harness-one.sh .../h-s2 <ParRangeGrainWalk and the 31 other range tests of tests/>              (the scalar grain at the knob)
    OK (32 tests)
    $ harness-one.sh .../h-s2b ProjectFortress/tests/ParRangeGrainWalk.fss; FORTRESS_LOOP_CHUNK=1 and =64 direct runs
    OK (1 test) / ## direct walk ParRangeGrainWalk, FORTRESS_LOOP_CHUNK=1 / PASS / rc=0 / ... =64 / PASS / rc=0

    $ harness-one.sh .../h-s3 ProjectFortress/tests/StridedGrainWalk.fss                              (the strided grain)
    run 1: PASS / OK (1 test)
    Expected failure: StridedGrainWalk red: the concatenation of a negative-stride range of more than one element, as 9:0:-3, differs from the sequential range's
    run 2, StridedFullSeqScalarRange(lo,hi,-str) in place of (hi,lo,str) in the negative generate: FAIL: J8/0: 0 3 6 9 =/= J8/0: 9 6 3 0; 9:0:-3 concatenation / Tests run: 1,  Failures: 1
    run 3, restored: PASS / OK (1 test)

    $ harness-one.sh .../h-s4 ProjectFortress/tests/MatrixProductLeafWalk.fss; junit.sh (one library) OneLibraryComponents.test OneLibraryRunMatrixProductLeafLink.test OneLibraryRunMatrixProductLeaf.test
    run 1, the leaf: PASS / OK (1 test); . run .../OneLibraryRunMatrixProductLeaf (4038ms) PASS / OK (17 tests)
    Expected failure: MatrixProductLeafWalk red under walk and OneLibraryRunMatrixProductLeaf red compiled: elements of the 16 by 64 by 16 and the 20 by 17 by 33 products differ from their sums from left to right
    run 2, each block summed apart then added to what res holds: walk FAIL: a ZZ32: 189 =/= a ZZ32: 0; elements of the 16 by 64 by 16 product other than their sum from left to right
                                                              compiled FAIL: a ZZ32: 189 =/= a ZZ32: 0; ... / Tests run: 17,  Failures: 1
    run 3, restored: PASS / OK (1 test); . run .../OneLibraryRunMatrixProductLeaf (4467ms) PASS / OK (17 tests)

    Expected failure: SubscriptImplicitStridedRange red on the code with the rank-1 completion only: m[:(3,3):(2,2)] starts at m[1,1], 11, not 0
    $ harness-one.sh .../h-s6b ProjectFortress/tests/SubscriptImplicitStridedRange.fss
    FAIL: a ZZ32: 11 =/= a ZZ32: 0; ranges.tex, section "Ranges": :(3,3):(2,2) is treated as (0,0):(3,3):(2,2), so the first element of m[:(3,3):(2,2)] is m[0,0], 0
    $ harness-one.sh .../h-s6c <SubscriptImplicitStridedRange and 13 range and subscript tests>       (ranks 1, 2 and 3)
    OK (14 tests)

    $ harness-one.sh .../h-s7 <StridedSpanWalk and the 34 range tests>                               (R-522, cb726a8a86's code)
    . interpret .../StridedSpanWalk / REACHED / PASS / OK (time = 541ms)
    Tests run: 35,  Failures: 1   -- RangePrototype, R-609's team line (section 6), respelled in 063b6ffdc8:
    $ harness-one.sh .../h-rp ProjectFortress/tests/RangePrototype.fss
    SUCCESS! / OK (1 test)

The tests' last runs on the final code are the whole tracks of section 7.

## 3. Where the fix belongs, and the precedents

The map's ranges row puts the ranges in `Library/RangeInternals.fss` and the product in `Library/FortressLibrary.fss` (`explorations/coordinator/map/spec-to-implementation.md:257`); a native's Java is in `nativeHelpers/`, which both paths call through a `builtinPrimitive` binding (`ProjectFortress/src/com/sun/fortress/interpreter/glue/NativeApp.java:238-244`, `compiler/BuiltinPrimitiveRewriter.java`). The library's way for a grain is the scalar range's (`Library/RangeInternals.fss:1389`, `:1406`), for a private constant a private top-level variable (`private printLimit`, `Library/RangeInternals.fss:16`), for a native a `builtinPrimitive` binding of a `nativeHelpers` method, as `FortressLibrary` binds `runtime.printTaskTrace` (`Library/FortressLibrary.fss:4858`). Precedent counts: the scalar grain test has two sites in its file, `CompactFullParScalarRange.generate` and `.loop`; the strided split has four `lop` sites, all four given the grain; the product's recursion has two functions, `mm` and `mma`, both given the leaf. R-609's mechanism, a subscript narrowed by the axis's `narrowToRange`, has three full-range sites in its file, one per rank (`FullScalarRange`, `FullRange2D`, `FullRange3D`); all three complete the implicit range. R-522's three sites are the row's.


Competing declarations: `grep -rlw NAME ProjectFortress/tests ProjectFortress/*_tests ProjectFortress/src/com/sun/fortress Library ProjectFortress/LibraryBuiltin` for each name added (`LoopChunk`, `grainKnob`, `matrixGrain`, `matrixGrainKnob`, `leftCompleted`, `stridesBetween`, and the seven test components) finds each only where this rung declares or uses it; `grainKnob` is declared twice, privately, in `Library/RangeInternals.fss:23` and `ProjectFortress/tests/ParRangeGrainWalk.fss:8`, two components, neither exported.

## 4. What the specification settles

No sentence gives the library's grain, or says that a split's block runs in sequence; the blocked range of `advanced/parallelism-locality/defining-generators.tex:62-81` is an example of a library's choice ("the library programmer is free to choose the amount of parallelism that is actually exposed"). The order of a reduction's results is the generator's natural order (`:52-58`), which the leaf and the strided blocks keep. `basic/expressions/ranges.tex:117-126` settles R-609: as a subscript, `:b:c` is `l:b:c`. R-522: a range over `ZZ32` whose elements fit is a value of the language; nothing lets its construction raise.

## 5. Programs run old against new

- `tests/GrainKnobDefaultWalk.fss` with `-verbose:class`, walk, new and old: section 1, the classes loaded.
- A probe program of the rung's scratch over the strided range `zMin:zMax:2^30` (four elements), walk, by `bin/fortress` and by `old-fortress.sh`: the new code gives `size 4`, a sequential and a parallel sum of ones 4 and a parallel loop's count 4; the old code stops at construction, `RangeInternals.fss:1072:16: IntegerOverflow` (R-522), so the strided grain's wrapping test splits a span beyond `ZZ32` without overflow.
- The three microGPT quick checks under walk, new by `mg-run.sh`, old through `old-fortress.sh` on the same programs: section 8.

## 6. Points to report reached

Each is reversible, and none holds the push.

1. **The knob as made:** section 1, "The knob as made": its helper `runtime.loopChunk()` over `runtimeSystem/LoopChunk` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/LoopChunk.java:12-24`), its default 16 and floor 1, where each path reads it (`Library/RangeInternals.fss:21`, `Library/FortressLibrary.fss:3127`, `Library/CompilerLibrary.fss:358`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressExecutable.java:28`), and the direct runs: 16 unset, 4 at `=4`, 1 at `=0`, walk and compiled; walk's read loads no task-runner group.
2. **The leaf and the strided grain as made:** `Library/FortressLibrary.fss`, `Matrix.mul`'s local `leaf` and its test in `mma` and `mm` (`:3155-3175`, `:3202-3203`), with `matrixGrain` and its binding `matrixGrainKnob` before `trait Matrix` (`:3127-3129`); `Library/RangeInternals.fss`, `StridedFullParScalarRange.generate` and `.loop`, each sign's `lop` (`:1575`, `:1597`, `:1620`, `:1646`).
3. **Each test, failing on the base and passing after, on each path:** section 2. Walk: `GrainKnobDefaultWalk`, `SubscriptImplicitStridedRange`, `StridedSpanWalk` red on the base, green after; `StridedGrainWalk`, `MatrixProductLeafWalk` green before and after, red on their deliberate changes. Compiled: `GrainKnobDefaultCompiled` (prelude) red on the base, green after; `OneLibraryRunMatrixProductLeaf` (one library) green before and after, red on the blocks summed apart. The walk tests of `tests/` that the compiled list can hold: section 7.
4. **Each test of the compiled prelude that the knob's default reaches** (the prelude's `parloop` now runs at most seventeen elements in sequence where it ran two; each line before and after, and the value kept):
   - `ProjectFortress/compiler_tests/RuntimeOwnOperationsCompiled.fss:41`: `for i <- 0#4 do traceC() end` → `for i <- 0#40 do traceC() end`; kept: a loop body's task chain shows a forked task above the primordial one (`run_out_matches=(?s).*Task: [^\n]*task[0-9]+\nTask: RuntimeOwnOperationsCompiled\n.*PASS.*`). With its line unchanged it was red at the new default: '. run ... (1107ms) Task: RuntimeOwnOperationsCompiled' four times, 'Failed to satisfy run_out_matches'.
   - `ProjectFortress/compiler_tests/MutableTopLevelVarInLoop.fss:38`: `for i <- 1#10 do` → `for i <- 1#40 do`, `:46` `if inLoop = 10 AND ...` → `if inLoop = 40 AND ...`, `:49` `"(expected 10)"` → `"(expected 40)"`; kept: each atomic increment of a parallel loop's bodies counted once, at the loop's length.
   - **Team tests, a reserved point:** `ProjectFortress/other_compiler_tests/atomic4.fss:21` `for i <- 1#10 do` → `for i <- 1#40 do`, `:28` `assert(count = 10)` → `assert(count = 40)`; `nestedTransactions1.fss:20` `for i <- 1 # 5 do` → `for i <- 1 # 20 do`, `:22` `for j <- 1 # 5 do` → `for j <- 1 # 20 do`, `:28` `assert(count = 25)` → `assert(count = 400)`; `nestedTransactions2.fss:19` and `:21` the same two ranges, `:30` `assert(count=25)` → `assert(count=400)`. Kept: the count of atomic increments equals the number of the loop bodies, now over loops whose bodies fork. Each passed `atomicTest.test` and three runs at four threads ('# atomic nestedTransactions2 run3 threads=4 PASS').
   - `ProjectFortress/compiler_tests/NatRtClosure.fss` read, unchanged: its loops of 1 to 3 elements check a size parameter read inside a loop body's closure, which runs in sequence as before; it passed in `ant testQuick`.
   - **A printed value that changes with the knob, compiled (reserved-point kind):** `ProjectFortress/other_compiler_tests/deterministicRandomTest.fss`, unchanged, prints its sums of `drandom` over `for _ <- 1#10`: old code 'Returned : 521.7676945254582 Returned : 21 PASS' at one thread, new code 'Returned : 463.24514346229864 Returned : 15 PASS' at one and four threads (its `.test` checks only PASS): the loop's bodies no longer fork, so each draw takes another place in the pedigree. Command: `old-fortress.sh <base> <priv> compile deterministicRandomTest.fss; ... run deterministicRandomTest` beside `bin/fortress compile` and `run` in this tree, a copy of the program under the rung's scratch.
5. **The three quick checks under walk after the change:** section 8: 7 of 7 each, the 21 difference lines those of the base's code, line for line.
6. **A row that turned out not to be small:** none. R-609's fix reaches past the members the section names (`RightScalarRange`'s own, which define the implicit range's elements as a set and stay): the completion needs the subscripted axis, so it is in the axis's `narrowToRange`, at ranks 1, 2 and 3, the same mechanism at each, within the row's claim; and a team test, `tests/RangePrototype.fss`, needed one loop respelled (item 9). R-522's three sites are the row's.
7. **The count's and the distance's tables after the change:** section 7: count total 0, byte for byte the last landed gate's (`climb-batch-40b/gate/checker-count.txt`); distance total 0, `DISTANCE SAME 0`, no site.
8. **Open rows that cite an edited file, beyond the section's:** section 12.
9. **A team test's lines respelled by R-609's fix:** `ProjectFortress/tests/RangePrototype.fss:617` `jj = j.forward()` → `:617-622`, a comment line and `jc = typecase j of j':RightScalarRange => (i.left.get : j'.right.get) : j'.stride; else => j end` then `jj = jc.forward()`; `:624` `assert(dumpShow(f), dumpShow(i INTERSECTION j),` → `:629` `assert(dumpShow(f), dumpShow(i INTERSECTION jc),`. Kept: every nonempty narrowing equals the intersection with what the subscript means, and raises exactly where that range leaves the axis; changed: for an implicit `:b:c`, what it means is `l:b:c` (the specification's), where the team took the implicit range's own elements. Red with the team's lines on R-609's fix: 'FAIL: a Boolean: true =/= a Boolean: false; Missed IndexOutOfBounds on [0].narrowToRange(...10,7,4,1,-2]) = [0]'.
10. **Sentences of the specification made false:** none (section 9).
11. **A value that a program prints changes with the strides' grain, under walk (reserved kind), measured by the skeptic:** a parallel reduction over a strided range now adds each block of at most the knob from left to right, where the base split it to single elements, so a floating-point sum's last bits can move: `SUM[\RR64\][i <- 0:6:2] g(i)` over 10^16, 1, -10^16, 1 prints `1.0` (the sequential sum's value) on the rung's code and `0.0` on the base's, at one and four threads. The compiled checker refuses a strided range as a generator (R-661), so no compiled program reaches it. The matrix product's printed sums stay the base's: under walk with the knob unset, at 1, 2 and 64, and compiled under the one library with the knob unset and at 1. Detail: `SKEPTIC.md`, "Programs run old against new".
12. **A walk program whose output changes with the knob (reserved kind):** `tests/GrainKnobDefaultWalk.fss` prints 'loop chunk 4' at `FORTRESS_LOOP_CHUNK=4` (section 1); a parallel sum over `0#4` of 10^16, 1, -10^16, 1 prints `1.0` with the variable unset or at 64 and `0.0` at 1 or 2, where the base's code prints `1.0` whatever the variable; a value that is not a number stops every walk program at load ('Wrapped error java.lang.ExceptionInInitializerError' at `Library/FortressLibrary.fss:3127`), where the base's walk never read the variable (decision 2). Detail: `SKEPTIC.md`, "Programs run old against new".

## 7. The whole tracks, the stages, the demos and the compiled list

All on `cb726a8a86`, the code's last commit, built once after the Java edit of `3f562f008e` (no later Java or Scala edit; the library edits need no build). Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.30GHz, family 6 model 173, boot 2026-12-12T02:08Z, OpenJDK 25.0.5.1, at loads of 6 to 30 with other agents' runs beside.

- **`ant testQuick`** (the compiler, othercompiler and library tracks, the prelude's tests that the knob's default reaches among them): 'BUILD SUCCESSFUL', 'Total time: 14 minutes 56 seconds'; `[junit] Tests run: 86, Failures: 0, Errors: 0` (library), `Tests run: 263, Failures: 0, Errors: 0` (othercompiler), `Tests run: 2096, Failures: 0, Errors: 0` (compiler).
- **`ant testOneLibrary`**: 'BUILD SUCCESSFUL', 'Total time: 11 minutes 11 seconds'; `[junit] Tests run: 223, Failures: 0, Errors: 0`.
- **`ant testSystem`**: 'BUILD SUCCESSFUL', 'Total time: 23 minutes 42 seconds'; the four shards `Tests run: 256`, `254`, `263` and `268`, each `Failures: 0, Errors: 0`, 1,041 in all, the last landed gate's 1,038 (`climb-batch-40b/gate/summary.txt`) and the rung's three new programs of `tests/`.
- **The count stage** (`explorations/coordinator/tools/checker-count/run.sh`, started 03:53Z on `cb726a8a86`): '#total 0', '#crash none'; `diff` against `explorations/compile-ladder/climb-batch-40b/gate/checker-count.txt` prints nothing, the table the same byte for byte. The checker is not changed, so its time is not taken.
- **The distance stage** (`explorations/coordinator/tools/distance/run.sh`, started 03:53Z on `cb726a8a86`): '#total 0', every kind 0, '#crash none', '#seconds 164 FortressLibrary 107'; `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-40b/gate/distance.txt <post>` prints 'DISTANCE SAME   0'; `dist-post/errors.tsv` holds its header alone and `explorations/compile-ladder/gate/distance-sites.tsv` none, so no site moved. Its table differs from the gate's in its `#seconds` and `#machine` lines only.
- **The demos** (`bash tmp/run-demos.sh tmp/demos`, the driver of `compile-ladder/rung-team-demos/REPORT.md`, section 13): 'demos: 52 run, 51 reached their end'. The one that stopped is `Generator2Demo`, at random data, R-986's mechanism: its 400 numbers drawn from -5 to 4 held no zero among the last fifty or so, and `PROD` of a suffix (`tails`, after the Array's prefix lines) raised 'IntegerOverflow' at `Library/FortressLibrary.fss:3797` (`PROD`'s join `a b`). Two more runs of it on the same code, from `ProjectFortress/demos`, reached their end, rc=0 with no "fail" in their output. The scalar range's grain, which splits these products, is 16 as on the base; R-986's row named prefixes only, and its whole new line, which adds the suffixes, is in `record.md`.
- **The interpreter's suite on the compiled path, the rung's list** (`explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`, the seven programs of `tests/` that the rung adds or changes, each under both libraries): 'LISTED 14 PASS 4 FAIL 10'. Passing: `tests/GrainKnobDefaultWalk.fss` under the prelude and the one library, `tests/MatrixProductLeafWalk.fss` and `tests/ParRangeGrainWalk.fss` under the one library; the three join `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`. Failing at their compile, each at a wall of its own that the rung does not touch: `StridedGrainWalk` (prelude 4 errors, one 6), `MatrixProductLeafWalk` (prelude 2), `SubscriptImplicitStridedRange` (prelude 12; one `CompilerError`, its array literal), `StridedSpanWalk` (prelude 1, one 3), `ParRangeGrainWalk` (prelude 12), `RangePrototype` (prelude 153, one 11).
- **The atomic runs** of the four respelled atomic programs, three runs each at four threads, all PASS (section 6, item 4). The gate's other atomic programs read no loop of seventeen elements or fewer.

## 8. The microGPT quick checks under walk

On `cb726a8a86`, `explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg g`:

    rc=0 secs=34 MicroGptFlatQuick total=17 step2=2860ms threads=1 load=6.80 jvms-beside=5 | Intel(R) Xeon(R) Processor @ 2.30GHz 2300.000 MHz family 6 model 173 boot 2026-12-12T02:08Z | ... | host differs: no ratio
    rc=0 secs=39 MicroGptAplQuick total=18 step2=3184ms threads=1 load=6.34 jvms-beside=2 | ...
    rc=0 secs=45 MicroGptQuick total=19 step2=3642ms threads=1 load=6.46 jvms-beside=3 | ...
    all 3: secs=118 passed=3 of 3 | under P-30's two minutes

Each 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS'. The base's code ran the same three programs in place, at one thread, through `old-fortress.sh /home/user/fortress-base41 <priv> <program>` (C5's with `mg-run.sh`'s source path), each 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS'. Their difference lines, the milliseconds cut, sorted and compared by `diff`: the same, 7 for each program, 21 in all, line for line; for example 'step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS' and 'batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772: diff 4.440892098500626E-16 PASS'. The leaf and the strided grain change no value under walk. No timing is kept: other agents' builds and suites ran beside, at a load of 6 to 14, on another host than the last landing's.

## 9. Sentences of the specification made false

None. `grep -rn '~609\|~522' Specification --include=*.tex` prints nothing; `grep -rni 'grain' Specification --include=*.tex` prints only the unit `grain` (`Specification/basic-lib/dimensions.tex:254`, `:300`); no Appendix I effect or `\revision` box names the library's grain, the product's recursion, the implicit range's completion or a strided range's overflow (`grep -n 'implicit range\|matrix product\|in sequence' Specification/appendices/changes.tex` prints nothing; `Specification/basic/expressions/ranges.tex` holds two `\revision` boxes, `:51` and `:104`, on inference and on `ZZ32` alone, which stay true).

## 10. Decisions

1. **Where the holder lives:** a class of its own, `runtimeSystem/LoopChunk`, beside `FortressExecutable` which reads it. Ways not taken: a nested class of `nativeHelpers/runtime` (`TaskParent`'s form, `runtime.java:74`), which would make `runtimeSystem` read a helper class for a run-time knob; a nested class of `FortressExecutable`, which keeps the knob beside the other knobs but makes walk load (not initialise) the executable's class for a value. Evidence: the class loads alone under walk (section 1).
2. **A value below 1 read as 1, and a non-numeric value:** below 1 → 1, as fork G2 gives; a non-numeric value raises `NumberFormatException` as the other knobs of `FortressExecutable` do (`getNumThreads`, `getSpawnThreshold`). Way not taken: a fallback to 16, which would hide a typo.
3. **The strided grain's test:** `(0 <= (hi DOTMINUS lo)) AND ((hi DOTMINUS lo) DIV str < grainSize)`, the scalar range's wrapping form (`Library/RangeInternals.fss:1389`), parenthesised because `AND` and `DIV` have no relative precedence (walk refused the unparenthesised form: 'Loose operators AND and DIV have incomparable precedence.'). Ways not taken: the probe's `(hi - lo) DIV str < grainSize`, whose checked `-` raises on a span beyond `ZZ32` where the split would proceed; R-522's `stridesBetween`, which came later in the rung and raises where the count does not fit.
4. **The leaf's meaning:** per dimension, fork G1's default (a). Ways not taken: (b) by work, `i j k <= N`, the speed probe's; (c) by the result block. Evidence: the batch record's fork G1; the speed probe's figures for the whole product as one leaf.
5. **The leaf's binding:** a private top-level `matrixGrain` read once from a private `matrixGrainKnob()` before `trait Matrix`, fork G2's form. Way not taken: a knob declared in the api, which reserves a name in every program.
6. **`ParRangeGrainWalk`'s order checks at the knob's value:** the test reads the knob through its own binding, and checks `0#g`, `9#g` and `(-7)#(5 MIN g)`, the same five checks at the default. Way not taken: the checks left at 16, which fail at `FORTRESS_LOOP_CHUNK=1` by design (a direct run printed 'a sum over 0#16 runs its bodies in index order' failed, the trace 15 down to 0), where the brief asks that the run pass.
7. **The compiled tests' longer ranges:** 0#40, 1#40, and 1 # 20 at both levels of the nested ones, each well above seventeen, so that the prelude's `parloop` forks and its bodies run as tasks. Ways not taken: keeping each count by a filter over a longer range, which contorts the team's programs; leaving the team tests green in sequence, which drops the parallel purpose the brief names; `deterministicRandomTest` left as it is, since it relies on no split and is in no atomic list.
8. **R-609's place:** the axis's `narrowToRange`, ranks 1 to 3, through one helper. Ways not taken: `RightScalarRange`'s `atMost` and `IN`, which define the implicit range's own elements and cannot know the axis; `opr INTERSECTION`, whose set meaning the library and `RangePrototype` rely on; rank 1 alone, which leaves `m[:(3,3):(2,2)]` wrong by the same mechanism ('11 =/= 0').
9. **`RangePrototype`'s loop:** respelled to the specification's meaning of the implicit subscript, every assertion kept. Way not taken: the team's expectation kept, which would hold R-609 open against `Specification/basic/expressions/ranges.tex:125-126`; the specification's text is the team's later word (P-26) and R-609's status records the defect.
10. **R-522's arithmetic:** in `ZZ32` with the checked operators, by residues (`MOD`, the floor remainder, the divisor's sign) and by quotients and remainders (`DIV`, `REM`), with the unit strides counted by a difference directly. Ways not taken: `ZZ64` arithmetic narrowed by `asZZ32`, which leaves `ZZ32`; the wrapping `DOTMINUS` and `NN32`, which leave the checked operators; the row's "split at zero", which needs a case for `MIN`.

## 11. Defects and their homes

- **R-609** (an implicit `:b:c` subscript completed from `b`): home 1, fixed, `tests/SubscriptImplicitStridedRange.fss` (its rank-2 and rank-3 cases measured on the rank-1 fix: 'FAIL: a ZZ32: 11 =/= a ZZ32: 0').
- **R-522** (a strided range raising at construction): home 1, fixed, `tests/StridedSpanWalk.fss`.
- **The knob's default of 1 and its group under walk:** not a ledger defect (P-186 and fork G2 are the decision); home 1, `tests/GrainKnobDefaultWalk.fss`, `compiler_tests/GrainKnobDefaultCompiled`.
- **R-986** (the team demo `Generator2Demo` overflows on some random data): home 3, its row, deferred; met once in the demos' run at a suffix, where the row named only prefixes; its whole new line in `record.md`, linted clean ('ledger.py check: ..., 1 rows, 0 fail the template'), after `ledger.py find --open Generator2Demo suffix` found no other row.
- **NEW-G-1** (a strided range whose elements fit, now built, still raises `IntegerOverflow` in `IN`, `indexOf`, `opr[]` and `indices` where an element's distance from the left end leaves `ZZ32`, and in a parallel `SUM` or `for` at stride `MIN`, by `str' = -str`): measured by the skeptic, not by the worker; home 2, `tests/XXXStridedRangeWideMembersWalk.fss`, and its row in `record.md`. Each raised on the base already at construction (R-522), so R-522's fix uncovers it and makes none of it.
- No other defect measured. Read in the code and not run: the strided split's `midAmt = ((hi BITAND (BITNOT (split DOTMINUS 1))) - 1) - lo` (`Library/RangeInternals.fss:1580`) can leave `ZZ32` for a span beyond it with many elements; no run shows it (the probe's four-element `zMin:zMax:2^30` iterates).

## 12. Open rows that cite the edited files (P-180, fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each edited file:

- `Library/RangeInternals.fss`: R-522 and R-609, closed here; R-416 (walk's overloading check, which cites the file's comparison operators as its example: walk's own check, `interpreter/`), R-659 (a rank-2 or rank-3 range strided both ways has no range kind: a design limit, a range kind to design), R-719 (a comprehension over a long sequential generator overflows walk's stack: `CovariantCollection`'s chain), R-1435 (rung K's, its fix in the code generator). Each its own mechanism, none in a member this rung edits.
- `Library/FortressLibrary.fss`: 66 open rows, none in `mul` or its binding; the matrix rows R-53, R-54, R-56, R-221, R-294 and R-1356 hold a view's type, a matrix's generator, the commented-out pair subscripts, the algebra's carrier and a program's own number type, none the product's recursion or grain; R-661 holds the checker's refusal of `seq(a:b:c)`; the rest as `CLIMB-BATCH-40.md`'s section 5 groups them.
- `nativeHelpers/runtime.java`, `runtimeSystem/FortressExecutable.java`, `compiler_tests/RuntimeOwnOperationsCompiled.fss`, `compiler_tests/MutableTopLevelVarInLoop.fss`, `other_compiler_tests/atomic4.fss`, `nestedTransactions1.fss`, `nestedTransactions2.fss`, `tests/ParRangeGrainWalk.fss`, `tests/RangePrototype.fss`: none open.
