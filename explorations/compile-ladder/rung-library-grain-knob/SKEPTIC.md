# Rung G of climb batch 41: the skeptic's check

Head judged: `6afc21e972`, the worker's last commit on `wip/rung-library-grain-knob`. Head after: the commit of this file. One launch of the skeptic worked this rung. No code of the rung changed: the skeptic's two commits are corrections, a gated expected failure and prose.

## What was checked

1. **The tables.** The worker's runs of `explorations/coordinator/tools/checker-count/run.sh` and `distance/run.sh`, both started at 03:53:32Z (call `dBKWLu`), after the last code commit `cb726a8a86` (03:53:13Z), wrote tables whose lines, without `#seconds`, `#machine`, `#when`, `#date` and `#tree`, each equal `explorations/compile-ladder/climb-batch-40b/gate/checker-count.txt` and `distance.txt` (`diff` prints nothing): '#total 0', '#crash none'. No checker code changed, so no count stage of the skeptic's own.
2. **Test first**, in the worker's transcript (`agent-ab41a25c8a45b3168.jsonl`). Call `Wyfam3` (03:23:16Z) echoed the three `Expected failure:` lines, then ran `harness-one.sh .../h-base` on the five walk tests with no edit made (its `git status` lists only the new and renamed tests): 'loop chunk 1 / FAIL: a ZZ32: 1 =/= a ZZ32: 16', 'FAIL: a ZZ32: 11 =/= a ZZ32: 10', 'StridedSpanWalk / REACHED / UNEXPECTED exception / FortressException: IntegerOverflow', 'Tests run: 5,  Failures: 3'. Call `RV9ZUw` (03:23:57Z) did the same compiled: 'FAIL:  1 =/= 16 ... Failed to satisfy run_out_contains', 'Tests run: 2,  Failures: 1'. The Java edit came at 03:24:44Z (`yHhNny`), its build at 03:25:01Z. The rank-2 and rank-3 cases of `SubscriptImplicitStridedRange` were added after the rank-1 fix and seen red on it (`MN6kB2`, 'FAIL: a ZZ32: 11 =/= a ZZ32: 0') before the ranks 2 and 3 were edited (`qCqL41`). The deliberate reds of `StridedGrainWalk`, `MatrixProductLeafWalk` and `OneLibraryRunMatrixProductLeaf` are as `REPORT.md` section 2 quotes them. Last passing runs, on `cb726a8a86`, read in the worker's logs: `ant testQuick` '[junit] Tests run: 2096, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL', 'Total time: 14 minutes 56 seconds'; `ant testOneLibrary` '[junit] Tests run: 223, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL'; `ant testSystem` four shards of 256, 254, 263 and 268, 'Failures: 0', 'BUILD SUCCESSFUL'.
3. **The diff**, line by line, against the section, P-186, P-175, P-37, P-180 and forks G1, G2 and G3. The holder reads `FORTRESS_LOOP_CHUNK` once, 16 unset, below 1 as 1, and `runtime.loopChunk()` and `FortressExecutable.loopChunk` read it (`LoopChunk.java:12-24`, `runtime.java:29`, `FortressExecutable.java:28`); `Library/CompilerLibrary.fss` is unchanged (P-37). The leaf is the probe's `matrix-leaf.patch` with the test per dimension (fork G1 (a)): its first product, then `res.get(p,q) + ` it under `acc`, then the others from left to right, `get(p,r) other.get(r,q)`, the recursion's operands in the recursion's order (`Library/FortressLibrary.fss:3155-3172`; the recursion splits `j` only in sequence, `mm` then `mma`, `:3216-3218`). The strided grain's `(hi DOTMINUS lo) DIV str < grainSize` holds exactly where the block has at most `grainSize` elements, and the negative branch runs `StridedFullSeqScalarRange(hi,lo,str)`, the order of its joins `red.join(lop(midR,hi), lop(lo,midL))`. R-522's arithmetic: `(l MOD str) =/= (r MOD str)` is `(l-r) MOD str =/= 0`; `r - (((r MOD str) - (l MOD str)) MOD str)` is the last element of `l` by `str` not past `r`, each residue within `str`; `stridesBetween`'s `adj` is `(rr - rl)/str`, which is -1, 0 or 1 since `r - l` is a multiple of `str`. R-609's completion `bounded1Range(axis.forward().left.get, b).imposeStride(c)` is ranges.tex's `l:b:c`. No trim found: each piece is in the form the code around it uses.
4. **Precedents:** the scalar grain test (`Library/RangeInternals.fss:1389`, `:1406`), both strided-split functions' four `lop` sites, both `mm` and `mma`, the three full-range `narrowToRange` sites, the binding form of `printTaskTrace` (`Library/FortressLibrary.fss:4858`). All counted.
5. **The tests** exercise their defects (above); each comment is one line; each specification citation names file and section.
6. **Programs run old against new**: below.
7. **Homes:** R-609 and R-522 home 1. The defect the skeptic measured, NEW-G-1, had no home: now home 2 (below).
8. **Ledger and siblings:** `ledger.py find --open` on strided, `indexOf`, `DIVIDES`, "range IN overflow", "minimum stride": no row holds NEW-G-1. The siblings of R-522's sites in `StridedFullScalarRange` and `StridedFullParScalarRange` are NEW-G-1's. R-986's whole new line: `ledger.py find --open Generator2Demo suffix` printed no row, as the worker ran it.
9. **The report:** each provenance line's citation opened with `sed -n` (all hold but `LoopChunk.java:12-27`, a file of 24 lines, and `runtime.java:73`, where `TaskParent` is at `:74`: corrected). The microGPT difference lines re-read from the worker's outputs of `mg-run.sh` and of the old code: for each program, the lines matching `diff .* PASS`, milliseconds cut and sorted, are the same 7 lines on both codes; 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' in all six. `grep -rn 'counting back\|count back\|LOOP_CHUNK\|single elements' Specification Documentation` prints nothing: no sentence of the specification is made false.
10. **Competing declarations:** `grep -rlw` of `LoopChunk`, `grainKnob`, `matrixGrain`, `matrixGrainKnob`, `leftCompleted`, `stridesBetween`, `loopChunkC` and the seven test names over both test corpora, `Library`, `LibraryBuiltin` and `ProjectFortress/src/com/sun/fortress`: each only where the rung declares or uses it; `grainKnob` twice, privately, in two components.
11. **Failure modes:** R-522's fix turns a loud construction failure into a range, the right one by its size and sequential elements; its other members still fail loudly (NEW-G-1). R-609's fix turns one quiet value into another: `arr[:3:-1]` was `15 14 13` and is now empty, ranges.tex's `0:3:-1`. The knob turns a value below 1 into 1 (fork G2), and a value that is no number from ignored under walk into a stop at load (decision 2, as the team's `getLoopChunk` raised).

## Programs run old against new

The skeptic's own scratch programs, named below, the new code by `bin/fortress` of this tree, the old by `old-fortress.sh /home/user/fortress-base41 <private caches>`; walk at `FORTRESS_THREADS=1` and `=4`, compiled under the one library from a private copy of each tree's `caches-one` (the rung's `RangeInternals.jar` is of 03:38, after the strided grain and before R-609 and R-522; its `FortressLibrary.jar` holds the leaf), and compiled under the prelude from private copies of `caches`.

**The strides' grain and the leaf, values** (`SkGrainValues.fss`, walk; `SkGrainValuesC.fss`, the same without strided ranges, compiled, since the checker refuses a strided generator: 'Could not check call to function __generate ... (Range[\ZZ32\], Reduction[\RR64\], _->_)'):

    $ bin/fortress SkGrainValues.fss                     (new, threads 1 and 4, knob unset)
    strided 0:6:2 par 1.0 seq 1.0
    strided 6:0:-2 par 1.0 seq 1.0
    product 20x17x33 1631.4718138740159
    $ old-fortress.sh ... SkGrainValues.fss              (old, threads 1 and 4)
    strided 0:6:2 par 0.0 seq 1.0
    strided 6:0:-2 par 0.0 seq 1.0
    product 20x17x33 1631.4718138740159

The parallel strided sum of 10^16, 1, -10^16, 1 was `(a+b)+(c+d)`, 0.0; it is now the block's sum from left to right, 1.0, the sequential range's value: a printed value that changes with the strides' grain (a reserved point). Every product (2x3x4, 16x64x16, 20x17x33, 1x40x1, 33x1x2) prints the same sum on both codes, under walk with the knob unset, at 1, 2 and 64, and compiled with the knob unset and at 1, at one and four threads.

**The knob under walk** (the same program, new code, four threads): 'scalar 0#4 par 1.0 seq 1.0' unset and at 64, 'scalar 0#4 par 0.0 seq 1.0' at `FORTRESS_LOOP_CHUNK=1` and `=2`; the old code prints 'scalar 0#4 par 1.0' at `=1`, and compiled the new code prints 'scalar 0#4 par 0.0 seq 1.0' at `=1`. A walk program whose output changes with the knob (a reserved point). `SkKnobRead.fss` at `FORTRESS_LOOP_CHUNK=abc`: new 'Wrapped error java.lang.ExceptionInInitializerError' at `Library/FortressLibrary.fss:3127:29-44`; old 'sum 780'; at `-3` and `' 7'` the new code prints 'sum 780'.

**The prelude's parloop at the new default** (`SkParloopTrace.fss`, `printTaskTrace` in each body of `for` over `0#10`, `0#17`, `0#18`, four threads): lines naming a forked `task<n>`: new 0, 0, 9; old 11, 25, 27. **The team tests, as written and as respelled** (`atomic4.fss`, `nestedTransactions1.fss` from the base and from the head, each compiled and run three times at one and at four threads on each code): as written, 'count = 10' and 'dracula = 55', 'count = 25', in every run on both codes; as respelled, 'count = 40' and 'count = 400' in every run, 'dracula = 820' at one thread and 826, 825, 862 (new) and 827, 853, 820 (old) at four, so the respelled loops' bodies interleave on the new code and the counts the team asserts hold.

**R-609** (`SkImplicitSubscripts.fss`, walk, four threads), new / old: `arr[:3:2]` '10 12' / '11 13'; `arr[:5:3]` '10 13' / '12 15'; `arr[:3:-1]` empty / '15 14 13'; `l[:5:2]` '<|a, c, e|>' / '<|b, d, f|>'; `"abcdef"[:4:3]` 'ad' / 'be'; `arr[1#5][:3:2]` '11 13' / '12 14'; `m[:(3,2):(2,1)]` 'first 0 at (1,2) 22' / 'first 10 at (1,2) 32'. Unchanged on both: `[:3]`, `[::2]`, `[1::2]`, `[#3]`, `[2#3]`, `[:0:2]`, `[:(-1):2]` (empty), `[:7:2]` (IndexOutOfBounds), `"abcdef"[:3]`. Each new answer is ranges.tex's.

**R-522** (`SkStridedSpans.fss`, `SkZeroStride.fss`, walk): twelve ordinary strided ranges of both signs give the same size, elements and parallel and sequential sums on both codes; `0:5:0`, `5:0:0` and `5:5:0` fail alike ('Zero stride', DivisionByZero). `MIN:MAX:3` has size 1431655766 (old IntegerOverflow); `MIN:MAX:2^20` and `MAX:MIN:-2^20`, 4096 elements, sum alike in parallel and in sequence (old IntegerOverflow), so the split's `midAmt` that `REPORT.md` section 11 read in the code does not overflow there.

**NEW-G-1** (`SkWideMembers.fss`, `SkSpanPieces.fss`, walk), new code:

    w built: [-2147483648,-1073741824,0,1073741824]
    q IN w: IntegerOverflow
    w[3]: IntegerOverflow
    zMax IN zMin:zMax:3: IntegerOverflow
    m par sum: IntegerOverflow
    m seq sum: -2147483648

with `w = MIN:MAX:2^30`, `m = 0:MIN:MIN`; also `w.indexOf(q)`, `w.indices` and a parallel `for` over `m` or over `MAX:0:MIN` raise, and `MIN IN m`, `m[1]` and `w`'s parallel sum answer. On the old code every line raises, at construction.

## The fixes

Both are corrections, settled; none contested.

1. **`c0b7ece1de`, the defect NEW-G-1 and its homes.** Finding: `REPORT.md` section 11 said 'No other defect measured', and `record.md` proposed F-133's words 'has the right size and elements, with no overflow, ... strided ones included', while a strided range that R-522's fix builds raises in `IN`, `indexOf`, `opr[]`, `indices` (`Library/RangeInternals.fss:1542`, `:1544`, `:1549`, `:1553`, `:1555`) and in a parallel reduction or loop at stride `MIN` (`:1593`, `:1642`). It is no part of R-522's claim, which is construction, nor of the section's members (fork X3), so it is recorded, not repaired: home 2, the gated `ProjectFortress/tests/XXXStridedRangeWideMembersWalk.fss`, whose answers ranges.tex, "Ranges", and for.tex, "For Loops", settle, and its row NEW-G-1 in `record.md`. Settled by `references/tests-writing.md`, "How a defect is recorded", item 2, and the brief's "a home-2 or home-3 test, a ledger row (NEW-G-n in record.md, in the row template)". Runs:

        Expected failure: XXXStridedRangeWideMembersWalk fails on the base's code under walk: IntegerOverflow at the construction of MIN:MAX:2^30 (R-522), before any assert, a nonzero exit; ...
        $ old-fortress.sh /home/user/fortress-base41 <private caches> XXXStridedRangeWideMembersWalk.fss
        /home/user/fortress-base41/Library/RangeInternals.fss:1072:16:
        IntegerOverflow
        rc=1
        Expected failure: XXXStridedRangeWideMembersWalk on the worker's head: IntegerOverflow at q IN MIN:MAX:2^30 (IN's n - l), so the harness counts the XXX test green
        $ harness-one.sh <scratch>/h-x1 ProjectFortress/tests/XXXStridedRangeWideMembersWalk.fss
        FortressException: IntegerOverflow
         OK Saw expected exception
        OK (1 test)
        changed for one run to zMax 7 and q 4 ($ harness-one.sh .../h-x2 ...), then restored:
        PASS
         Missing expected failure
        Tests run: 1,  Failures: 1,  Errors: 0

2. **`b91bd24e38`, citations and points.** `LoopChunk.java:12-27` read `:12-24` (`wc -l` 24) in `REPORT.md` twice and `record.md` once; `runtime.java:73` read `:74` (`grep -n TaskParent`: '74:    static final class TaskParent {'). `REPORT.md` section 6 gains items 11 and 12, the two reserved points above, which the rung reached without naming; `record.md`'s hand-over for FACTS gives the strided reduction's last bits as a limit. Settled by the brief's reserved points and the file's own length.

No suite ran after them: no code changed.

## Where the skeptic differs from the worker

Only where the corrections say: the worker's decisions stand as written. `RangePrototype.fss:617` gained a comment line with the respelled lines, beside the team's own; it is reported as the worker reports it (section 6, item 9).

## Verdict

Approved: the change is right, its tests failed first and pass, and the record, with the two corrections, is honest. Open for the batch after: NEW-G-1, a settled repair (P-180).
