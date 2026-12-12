<!-- The planner's composition probe for climb batch 41, 2026-12-11 and 12: the base's three walls run again on the batch's base, then the four wall fixes of today's probes applied together, then with them every other code change the batch plans (the naive-costs probe's fixes (a) and (b), the matrix product's leaf at a grain of 16 a dimension, the strided ranges' grain), each tree built, its fourteen one-library jars compiled, and microGPT's quick checks, full checks and C5's check beside C4 compiled and run on the one library, no program hack. Nothing lands; the trees are scratch. -->

# The batch's changes together, on its base

## 1. Where and how

- **The base build:** `/home/user/fortress-base41`, detached at `734c73269f` (`main`'s head when the planning began: climb batch 40b's landing `f0dc7e8ab3` with record commits only after it), built as the manual's "Before the launch", step 2, gives it: `ant compileAll` ('BUILD SUCCESSFUL', 41 s), the library order (five jars), `OneLibraryComponents.test` with `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh` ('OK (14 tests)', 186 s), `bin/fortress ProjectFortress/tests/BooleanOps.fss`, `git status --porcelain` empty.
- **The code is the probes' own.** `git diff --stat f3a61e53ab 734c73269f -- ProjectFortress Library` prints nothing: the R-1435, R-1436, APL and naive-costs probes ran on code equal to the base's.
- **Two probe trees,** each seeded from the base build with `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base41 <tree> - 734c73269f…` (4 to 7 s):
  - `/home/user/fortress-probe41`: the base, then the four wall fixes, `git apply` of `plan-41/probes/r1435/fix.patch` and `tests.patch`, `r1436/r1436-fix.patch`, `apl-compiled/r1063.patch` and `r1441.patch`, which all applied;
  - `/home/user/fortress-probe41b`: the same four, then `perf-probes/naive-costs/a-opened-size-table.patch` and `b-arm-in-line.patch`, and `git apply -p0` of `perf-probes/microgpt-compiled/matrix-leaf.patch` and `strided-grain.patch`, all of which applied, and the leaf's test `i j k <= matrixGrain` changed by `sed` to `i <= matrixGrain AND j <= matrixGrain AND k <= matrixGrain`, the per-dimension reading of P-186 (the record's fork G1), `matrixGrain` 16.
- **Each tree:** `ant compileAll`, `OneLibraryComponents.test` ('OK (14 tests)'), then `run3.sh <tree> <label>` beside these notes: the three quick checks laid out each in its own folder with a private copy of the tree's `caches-one`, `FORTRESS_LIBRARY=one`, `FORTRESS_THREADS=1`: C4 linked and run, the APL program linked and run with no hack, C5's `ArrayAlgebra`, `MicroGptData` and `MicroGpt` compiled, then `MicroGptQuick` linked and run. `FULL=1 run3.sh` runs the full checks in their place, and C5's `MicroGptAgainstC4`.
- **The machine:** 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.30GHz', cpu family 6, model 173, `cpu MHz` 2300.000, booted 2026-12-11 23:22:34; OpenJDK 25.0.5.1. The load rose from 4 to 16 while other agents' unboxing probes and builds ran beside these runs, so no time here is a measurement; the `secs` figures below are wall times of link and run together.

## 2. The base, and the four wall fixes together

On the base (`run3.sh /home/user/fortress-probe41 base`, before any patch), each program stops at its wall, as F-491 gives them:

    ## c4   FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])          (R-1435)
    ## apl  java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null   (R-1063)
    ## c5   java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?…   (R-1436)

With the four wall fixes together (`run3.sh /home/user/fortress-probe41 walls`), no program hack, each quick check passes:

    ## c4   batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (59 ms): diff 4.440892098500626E-16 PASS
            VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS      rc=0 secs=48
    ## apl  batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (68 ms): diff 4.440892098500626E-16 PASS
            VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS      rc=0 secs=52
    ## c5   batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (105 ms): diff 4.440892098500626E-16 PASS
            VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS      rc=0 secs=28

So the APL program needs no `assign` line past R-1435 once R-1435's fix is in: the APL probe's third wall was R-1435 (its section 4), and its hack is not needed. The three probes had each run its own fix alone; this is the first run of the four together, and of the APL program with no hack.

## 3. The full checks and C5's check beside C4, on the same tree

`FULL=1 run3.sh /home/user/fortress-probe41 walls-full`:

- **C5's `MicroGptAgainstC4`:** compiled, linked and run, 'VERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS', C5 and C4 on the same inputs giving the same losses and gradients to the bit ('step 2 loss 3.4242727838717717 vs C4's 3.4242727838717717 … diff 0.0 PASS').
- **C4's `MicroGptFlatCheck` and the APL program's `MicroGptAplCheck`:** the compiled checker refuses one line of each check, `if s = 0 then g0.assign(fn (i: ZZ32): RR64 => g[i]) end` (`explorations/run-c4/src/MicroGptFlatCheck.fss:71`, `explorations/apl/mg/MicroGptAplCheck.fss:73`):

      MicroGptFlatCheck.fss:71:9-62:
          An 'if' clause without corresponding 'else' has type Array1[\RR64,0,4192\] instead of type ().
      File MicroGptFlatCheck.fss has 1 error.

  The rule is the specification's: "If there is no else clause in an if expression, then every clause must have type ()" (`Specification/basic/expressions/if.tex`, "If Expressions"). Walk checks no static types and runs the line. With the line written `if s = 0 then ignore(g0.assign(fn (i: ZZ32): RR64 => g[i])) end` in the laid-out copies (`fullfix.sh`, a scratch script of the probe tree, a `sed` of that one line), each full check links and runs compiled: 'VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS' for both, in 90 s and 64 s of link and run. The line is a check's, not a model line, and the respelling keeps every checked value: `assign`'s array was discarded before as after. Draft row D-4 holds it; the record gives it to rung K.

## 4. Every planned code change together

`/home/user/fortress-probe41b`, with the four wall fixes, the naive-costs probe's (a) and (b), the leaf at 16 a dimension and the strided ranges' grain: the build, the fourteen jars ('OK (14 tests)'), then `run3.sh /home/user/fortress-probe41b all`:

    ## c4   VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS      rc=0 secs=43
    ## apl  VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS      rc=0 secs=57
    ## c5   VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS      rc=0 secs=46

The 21 lines of differences that the three programs print, with each step's milliseconds cut, are the same as on the walls-only tree, line for line (`diff` of the two sorted sets prints nothing): the leaf keeps the order of the additions, and (a) and (b) change no value. The walk check on this tree: section 5.

Not built here, and so not shown together: rung C's R-1458, rung A's R-290 and R-1177, rung K's R-1455 and the generic half of R-1457, rung T's numeral sites shared between an arm's two compilations, rung P's whole work (CONVERSE, `drandom` and walk's pedigree) and rung G's knob itself (the probe's leaf and strides read a constant 16). No timing was taken: other agents' timed unboxing probes ran on the machine (`fortress-ub2`, `fortress-ub3`), and a timing beside them would measure neither.

## 5. The walk check with the leaf

The tree's own `explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg all` on `/home/user/fortress-probe41b`, whose library holds the leaf at 16 a dimension and the strided grain, each program at one thread from an empty private cache:

    VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS      (each of the three)
    all 3: secs=142 passed=3 of 3

The 21 difference lines that walk printed are the same, line for line, as those of the compiled runs of section 2 (`diff` of the two sorted sets, the `rc=` lines aside, prints nothing): the leaf changes no value under walk either. The run had three or four other JVMs beside it at a load of 10 to 14, on another host than the last landing's, so its seconds are no measurement and none is recorded here.

## 6. Findings, decisions, rows

- **The four wall fixes compose:** with them, and no program hack, C4's, the APL program's and C5's quick checks pass 7 of 7 compiled on the one library at one thread, on the batch's base code, and C5's check beside C4 passes 14 of 14 (sections 2 and 3). This is the forecast of the record's section 2, "The measures", by a run.
- **The full checks need one line each** (section 3; draft row D-4), and then pass 40 of 40 compiled.
- **The patches apply together** in the order of section 1, `CodeGen.java`'s hunks of (a), R-1435's fix and (b) among them, and `STypesUtil.scala`'s of R-1436's and R-1063's fixes: so rungs K and T, and C and A, edit different declarations of one file, as the record's section 4 rule asks.
- **Decisions:** the trees seeded from the base build, not built clean (the brief); the patches applied as committed, the leaf's one condition changed to the per-dimension reading that the record builds; no timing, for the load above.
- **Defects:** draft row D-4 (`plan-41/rows-to-file.md`). No other.
