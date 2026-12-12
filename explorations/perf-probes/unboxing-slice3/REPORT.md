<!-- Slice 3 of the unboxing plan (explorations/perf-probes/unboxing-plan/PLAN.md, section 4, at 0de612b31d), the class loader's specialised instance, probed for the curator on 2026-12-11/12 by a delegated worker on main's head 21e272587a: the layout L of PrimitiveArray at RR64 in two forms (Lv, Lp) and the product as one Java operation N, built as scratch patches of the loader and measured on C4's and C5's compiled step against the floors F0 and F1 and the store report's anchors S (W1) and B1; a probe of decision A, measuring, recommending no design. Commands: run.sh, session.sh, gated.sh, jfr-session.sh beside this file. -->

# Slice 3: the class loader's specialised instance, measured

Tree: `21e272587a` (main's head), two worktrees seeded from `/home/user/fortress-base40b`: `/home/user/fortress-ub3` (F1, branch `probe-unboxing-slice3-2026-12-11`) and `/home/user/fortress-ub3-f0` (F0, detached), each built and given its own one library. C4 and C5 unhacked, compiled against the one library (`FORTRESS_LIBRARY=one`). No file of the original tree is committed; no record file changed.

## 1. The numbers

Step and Adam together, the fastest of steps 100 to 300 of a 300-step run, in ms, the median of rounds 3 to 5 (the second boot, section 8); C4 and C5 unhacked, compiled against the one library, at `FORTRESS_THREADS` 1 and 4. Every run printed the goldens' losses at steps 1 and 2.

| variant | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| F0 (the four wall fixes) | 21.90 | 29.00 | 15.13 | 19.51 |
| F0 + Lv | 22.23 | 26.57 | 16.31 | 17.86 |
| F1 (F0, (a), (b), the leaf at 16) | 12.73 | 17.53 | 12.86 | 14.39 |
| F1 + S (W1's store) | 13.93 | 15.74 | 13.92 | 14.54 |
| **F1 + Lv** (the layout, the store's access costs) | 14.06 | 15.63 | 13.09 | 13.34 |
| **F1 + Lp** (the layout, plain access) | 12.02 | 14.55 | 11.28 | 11.74 |
| **F1 + Lv + N** (the product as one Java operation) | **4.36** | **5.21** | **5.30** | **6.00** |
| F1 + Lv + N, with the element-wise operations | 4.25 | 4.61 | 5.51 | 6.04 |
| F1 at `whole` (the product as one Fortress leaf) | 10.61 | 12.82 | 10.05 | 11.73 |
| F1 + B1 (the store's natives at the leaf) | 12.57 | 14.89 | 12.57 | 14.26 |

The pairs, each the median of the five rounds' differences inside a round (rounds 1 and 2 on the first boot, 3 to 5 on the second), in ms, with the share of the second of the pair and the five rounds' range:

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| **decision A, the layout's own speed:** (F1+Lv) − (F1+S) | −0.06 (−0.5 %; −0.19 to +0.44) | −0.32 (−2.0 %; −1.75 to +0.12) | −0.45 (−3.4 %; −0.95 to +0.74) | −1.16 (−8.0 %; −2.08 to −0.05) |
| **the store's semantics:** (F1+Lp) − (F1+Lv) | −1.97 (−14.4 %; −2.22 to −1.38) | −1.21 (−7.7 %; −2.43 to +0.04) | −1.45 (−11.0 %; −1.93 to −1.18) | −0.23 (−1.7 %; −1.89 to +2.23) |
| **decision B, N apart from the algorithm:** (F1+Lv+N) − (F1 at `whole`) | −6.03 (−56.8 %) | −7.61 (−59.4 %) | −4.79 (−47.6 %) | −5.08 (−44.4 %) |
| N against the natives at the leaf: (F1+Lv+N) − (F1+B1) | −8.38 (−66.7 %) | −9.68 (−65.0 %) | −7.27 (−58.4 %) | −7.89 (−55.3 %) |
| N on the floor: (F1+Lv+N) − F1 | −9.07 (−68.2 %) | −12.32 (−73.4 %) | −7.13 (−55.4 %) | −8.39 (−58.3 %) |
| L on F1: (F1+Lv) − F1 | +0.75 (+5.7 %; −0.54 to +1.64) | −1.90 (−11.3 %; −2.40 to +0.21) | +0.32 (+2.5 %; −2.19 to +0.90) | −0.76 (−5.3 %; −2.36 to +0.08) |
| L on F0: (F0+Lv) − F0 | +0.58 (+2.7 %; −0.22 to +1.44) | −2.43 (−8.4 %; −5.59 to −0.08) | +0.53 (+3.5 %; +0.43 to +1.91) | −1.66 (−8.5 %; −6.20 to +0.20) |
| S on F1: (F1+S) − F1 | +0.62 (+4.7 %; −0.40 to +1.46) | −1.38 (−8.2 %; −2.52 to +1.81) | +0.16 (+1.2 %; −2.44 to +1.67) | −0.23 (−1.6 %; −0.71 to +1.60) |
| the leaf at `whole`: (F1 at `whole`) − F1 | −2.65 (−19.9 %) | −4.65 (−27.7 %) | −2.74 (−21.3 %) | −2.97 (−20.6 %) |
| B1 on F1: (F1+B1) − F1 | −0.73 (−5.5 %; −1.28 to +1.00) | −2.38 (−14.2 %) | −0.41 (−3.2 %; −2.95 to +0.57) | −0.29 (−2.0 %; −0.73 to +2.44) |
| the element-wise operations: (N with them) − N, rounds 3 to 5 | −0.12 (−0.33 to +0.04) | −0.65 (−0.67 to −0.53) | +0.21 (−0.50 to +0.24) | +0.05 (−0.34 to +0.80) |
| the floors: F1 − F0 | −8.60 (−40.7 %) | −12.50 (−43.1 %) | −2.53 (−16.7 %) | −5.86 (−30.0 %) |

By the medians of the steps (the same rounds, `table.py … median`) the pairs keep their sign where the minima's range does not cross zero: N − `whole` −6.53, −7.52, −5.42, −6.44 ms; Lp − Lv −1.60, −0.85, −2.11, −0.87 ms; Lv − S +0.13, −0.87, −0.81, −0.51 ms.

- **Decision A: the layout has no speed of its own against W1's store, on three of the four.** (F1+Lv) − (F1+S) changes sign over the five rounds for C4 at both thread counts and for C5 at one thread; for C5 at four threads Lv is faster in all five, by 0.05 to 2.08 ms (median 1.16 ms, 8 %). **The plan's stop rule "No sign of the gain" fires** for three of the four: L is not refined (section 7).
- **The store's semantics cost 11 to 14 % of the step at one thread** (1.45 and 1.97 ms): plain access (Lp) against the boxed store's volatile access and the transaction asked at each access (Lv), the same boxes, every one of the ten pairs of the same sign. At four threads C4 keeps the sign in four of five rounds (7.7 %); C5's range crosses zero.
- **N, the product as one Java operation over the `double[]`s, takes 55 to 73 % off F1's step**, and 44 to 59 % off the same product as one Fortress leaf (F1 at `whole`): one leaf in both, boxed Fortress against `double`s in Java. Every one of the 20 pairs has the same sign. Against B1's natives at the leaf, 55 to 67 %. **The stop rule "N beside the leaf" does not fire**; the element-wise operations that it lets follow gain only for C4 at four threads (0.53 to 0.67 ms in three rounds), and the others' ranges cross zero.
- **The boxes left** (sections 5 and 6): the layout makes as many `RR64` boxes as W1's store (26.1 and 25.6 MB a step against S's 25.7 and 24.3, F1's 10.4 and 10.3), each at a read. Under N they fall to 3.8 and 4.2 MB a step (about 160,000 and 175,000 boxes), and the `ZZ32` boxes from 14.3 and 16.0 to 3.5 and 4.5 MB; half the `RR64` boxes left are reads from a store (the parameters' vectors, read by Adam and by N's gathering of the programs' views), half arithmetic outside the product (Adam, the row lift, the programs' element-wise code). No box is made at a generic place or a cell in any variant: today a box is made where a value is produced.
- **The interaction of L with the floor**: L's figure has the same sign on F0 and on F1 at each thread count, slower at one thread (+0.58 and +0.53 ms on F0, +0.75 and +0.32 on F1) and faster at four (−2.43 and −1.66 on F0, −1.90 and −0.76 on F1), each range but C5's on F0 at one thread crossing zero; no interaction stands out of the spread. Against S, it was timed on F1 only.
- **No wall.** The rewritten class verifies and passes every type test that the template's class passes; the fall-back (the replaced `arrayOps.make` call) was not needed.

## 2. What was built

### The hook (`loader-layout.patch`, kept for slice H)

Two calls in `InstantiatingClassloader.readAndExpandGenericThing` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:471-495` at `21e272587a`), the one method through which every generic class and generic function's closure is expanded from its template:

    templateClassData = RR64Specialiser.beforeExpansion(dename, xlation, templateClassData);   // before the Instantiater renames
    ...
    classData = RR64Specialiser.afterExpansion(dename, xlation, classData);                    // before defineClass

`dename` is the instance's demangled name and `xlation` maps the template's static parameters to the instance's arguments. Both calls return their bytes unchanged unless `-Dfortress.ub3.layout=v` or `=p` is given, so one shadow serves every variant. At `RR64` the argument reads `T=com/sun/fortress/compiler/runtimeValues/FRR64` (logged with `-Dfortress.ub3.log=true`: `[ub3] expand NativeArray$PrimitiveArray⟦…FRR64,4192⟧ {T=com/sun/fortress/compiler/runtimeValues/FRR64, s0=4192}`). The team's stub (`InstantiatingClassloader.java:168-172`, `if (false) { // Here will go all the magic expando-stuff. }`) is in `getClass`, which reads a class's bytes from the jar; the expansion is not there, so the hook is put where the expansion is, and the stub is left as it is.

### L, the layout (`loader-layout.patch`: the hook and `runtimeSystem/RR64Specialiser.java`, 266 lines)

After the expansion of `NativeArray$PrimitiveArray⟦T,s0⟧` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`) with `T` at `RR64`, the specialiser rewrites the expanded class with ASM's tree API, before `defineClass`:

- a field `rr64$elements: double[]`; the constructor's `makeJavaArrayStore(n)` becomes `new double[n]`, stored there; the template's field `mem` (the `JavaArrayStore`) stays null, and the body of its getter throws;
- the three methods whose code calls the store's `get`, `put` or `init` (the bodies of `get`, `put` and `init00`; the wrappers of the same names call them) read and write the `double[]`: `get` answers `FRR64.make(e[i])`, `put` and `init00` store the box's `double`, `init00` answers `true`;
- two more methods, `getD(int): double` and `putD(int, double)`, and the interface `RR64Specialiser$Elements`, which names them and `rr64$elements()`.

The class keeps its name, superclass, interfaces (one added), `RTTI` field and every method, so every type test and dispatch arm that tests `PrimitiveArray⟦RR64,n⟧` sees the same type. Seven instances are specialised in C5's quick check (n = 5, 16, 27, 256, 432, 1024, 4192), each with 5 methods rewritten (`[ub3] layout v NativeArray$PrimitiveArray⟦…FRR64,256⟧: 5 methods rewritten`).

The two forms of the access, as the plan asks:

- **Lv** mirrors the boxed store's costs: each access goes through `RR64Specialiser.getV`/`putV`, which ask for the current transaction (`Thread.currentThread() instanceof FortressTaskRunner ? BaseTask.getCurrentTransaction() : null`, as `FortressArrayStore.transaction()` does) and read or write with a `VarHandle`'s volatile access, as W1's `FortressRR64ElementStore` does.
- **Lp** is plain: `daload` and `dastore` in the method itself.

The store's semantics are W1's (plan, section 4, "What it leaves out"): an access inside a transaction is refused (Lv) or not seen (Lp), an initialisation always writes and answers `true`, and an element never written reads `0.0`.

It is the plan's L, not its fall-back: the rewrite is derived from the expanded template, it verifies (the classes are version 50, the rewrite drops the frames and computes the maxima), and every check passes (section 4). Its Java is 266 lines, under the plan's 500.

### N, the product as one Java operation (`loader-ops.patch`: `runtimeSystem/RR64Ops.java`, 252 lines, and the specialiser's two calls of it)

Under `-Dfortress.ub3.ops=true`, with the layout:

- **The table names `Matrix`'s `mul`, but `mul` is not a method of the springboard.** `mul[\ nat s2 \]` has a static parameter of its own, so the code generator compiles it as a generic function's closure class, `fortress/FortressLibrary⚙$Matrix☝mul⟦☝,s2,T,s0,s1⟧✉$…`, whose static `the_function(self, other)` holds the body (read in the jar: `javap` of the template in `fortress.FortressLibrary.jar`). The springboard `Matrix⟦…⟧$DefaultTraitMethods` holds only a table and a finder for it. So N's hook takes that template, before its expansion: `the_function` is renamed `the_function$kept`, and a new `the_function` makes the result as the kept body does (the template's own `getstatic` of `matrix[\T,s0,s2\]`'s closure and its `apply`, copied), fills it with `RR64Ops.mul(self, other, res, s0, s1, s2)` (the sizes by the template's own `CONST` calls, copied, which the expansion then renames), and calls the kept body where `mul` declines.
- After their expansion at `RR64`, `__DefaultMatrix` implements `RR64Ops$DefaultRR64` (`rr64$mem()`, its field `mem`) and `TransposedMatrix` implements `RR64Ops$TransposedRR64` (`rr64$inner()`, the matrix that it transposes).
- `RR64Ops.mul` adds each result element's products from left to right over the inner index, the first product added to nothing, as the leaf and the recursion do (`microgpt-compiled/REPORT.md`, section 8), so no value moves; it reads and writes the `double[]`s plainly, asks for the transaction once per product in the form v, and ends with a full fence. It runs in the calling task and forks nothing, as the leaf at `whole` does.

## 3. Where the plan met the code differently

1. **N's test reaches no product of either program.** The plan's N runs its Java operation only where "the result and the operands are `__DefaultMatrix` over specialised `PrimitiveArray`s" (section 4). In both programs, every library product has a `TransposedMatrix` or a view of the program's own vocabulary as an operand. Logged with N's first form, whose `RR64Ops.canMul` held only where both operands were `__DefaultMatrix` objects over specialised arrays (`-Dfortress.ub3.log=true`, the quick checks at one thread):

       C5: [ub3] mul: 0 products in Java, 46 by the kept body
           [ub3] mul kept for …__DefaultMatrix⟦FRR64,16,16⟧ by …TransposedMatrix⟦FRR64,16,16⟧
           [ub3] mul kept for …__DefaultMatrix⟦FRR64,16,27⟧ by ArrayAlgebra$Window⟦27,16⟧
       C4: [ub3] mul: 0 products in Java, 94 by the kept body
           [ub3] mul kept for FlatArrays$PlaneView⟦4,16,4⟧ by FlatArrays$PlaneView⟦4,4,16⟧
           [ub3] mul kept for FlatArrays$UnheadsView⟦16,16⟧ by …TransposedMatrix⟦FRR64,16,16⟧

   The transposes are the programs' `^T` (`explorations/run-c5/fable/src/MicroGpt.fss:43-48`, as `x1 wq^T`, `q k^T`, `dL^T x4`); the views are `ArrayAlgebra`'s `Window` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:47`) and `FlatArrays`' `PView`, `UnheadsView` and `PlaneView` (`explorations/run-c4/src/FlatArrays.fss:53`, `:93`, `:105`), objects that extend `Matrix[\RR64,r,c\]` over another array. So the plan's N measures nothing: F1+Lv+N would be F1+Lv with a type test.

   **The nearest step that still measures N**: the operation reads each operand by the first of three that fits: a `__DefaultMatrix` over a specialised array, its `double[]`; a `TransposedMatrix` over one, the same `double[]` with the strides exchanged; any other matrix, its elements gathered once into a new `double[]` through its own `get(i, j)` (each read a box, as the kept body's reads are). The result is the `__DefaultMatrix` that the body makes. Every product then runs in Java:

       C5: [ub3] mul: 46 products in Java, 0 by the kept body; operands 46 direct, 14 transposed, 32 gathered
       C4: [ub3] mul: 94 products in Java, 0 by the kept body; operands 36 direct, 12 transposed, 140 gathered

   This is the form timed as F1+Lv+N. The gathering is B2's, not the plan's: a library table cannot name the programs' views, so their elements cross as boxes once per product instead of once per multiply-add. The boxes it leaves are in section 6.
2. **`mul` is a generic function's closure class, not a method of the `Matrix` springboard** (section 2): N rewrites that class's template before its expansion, not the springboard after.
3. **B1's leaves are not reached on F1.** `arith.patch` puts the store's natives at `mma`'s and `mm`'s `k = 1` branches; under the leaf at grain 16 every block of at most 16 multiply-adds goes to `leaf`, and a `k = 1` branch is reached only where `i j k <= 16` already holds, so never (`Library/FortressLibrary.fss:3170-3176` on F1). Repaired in the worktree: `b1-leaf.patch` is `arith.patch` with its `mul` hunks moved into `leaf`, which hands each product to the result store's `mulRR64` (the first) or `fmaRR64` (the rest, and the first where `acc`) in the leaf's order, so the sums keep their order and rounding. Its other hunks are `arith.patch`'s, unchanged.
4. **The plan's tree.** The brief names main's head, `21e272587a`, not the plan's `f3a61e53ab`. All seven floor patches applied to it as they are (`git apply --check`, each in order); `matrix-leaf.patch` needs `-p0`, since its paths carry no `a/` and `b/`.
5. **The base build is older than the tree.** `/home/user/fortress-base40b` is at `eaf3b4ebc5`; between it and `21e272587a` the code generator, `OverloadSet` and the checker changed, so the seeding script warned and both worktrees were built (`ant compileAll`) and given the one library's jars (`OneLibraryComponents.test`, 'OK (14 tests)' in each).
6. **The specialiser's classes are loaded twice.** `InstantiatingClassloader` loads every `com.sun.fortress` class that its `ClassLoadChecker` does not send to the system loader (`InstantiatingClassloader.java:2969-2991`), so the generated code's calls of `RR64Specialiser` and `RR64Ops`, and the interfaces that the specialised classes implement, resolve to the loader's own copies, while the rewrite runs in the system loader's copies. The two copies agree, since every class that a specialised class names resolves through one loader, but they keep separate statics: the log's counters print once per copy (the second line, all zeros, is the system loader's).

## 4. The values

Every variant was checked before it was timed (`run.sh <tree> check <prog> <variant> <threads>`; the loop is in section 8):

- **The quick checks, compiled, 7 of 7**, for each of the nine variants, both programs, at one and at four threads: 36 runs, each 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0.
- **Their lines are the floor's, byte for byte**, the times cut: every check line of every variant, the differences from the goldens included (as `step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS` and `batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 … diff 4.440892098500626E-16 PASS` in C4's), is the line of F1's own run at the same threads (`diff` of the outputs with the `machine:`, `variant`, `total` lines and the `(… ms)` cut: no difference in 28 pairs); F0's lines are F1's.
- **Every timed run** printed the goldens' losses at steps 1 and 2, 3.365966947584851 and 3.4242727838717717, and ended rc=0 (`table.py`'s last lines: '0 not at the goldens or not rc=0').
- **`unboxed-store/StoreCheck.fss`** (18 values of `RR64`, `ZZ32` and `String` arrays of ranks 1 to 3) compiled and ran under F1, F1+S, F1+B1, F1+Lv, F1+Lp and F1+Lv+N: 'VERDICT: 0 FAIL -- ALL PASS', compile rc=0, rc=0, six times.
- **N's element-wise extension** (section 7) passes the same checks at one thread, its lines the floor's.

## 5. The allocation a step

One JFR recording per variant and program at one thread (`jfr-session.sh 600 7s`; N's two variants again at `1000 5s`, since a 600-step run of theirs ended before the 7-second delay and their first windows held the loading of the weights): `settings=profile`, execution samples every 2 ms, allocation samples throttled at 2000/s, `jdk.ThreadAllocationStatistics` every second; each thread's first allocation sample dropped. MB a step is the worker thread's exact allocation rate over the recording times the mean step and Adam of steps 300 on (the steady steps that the window covers), split by the sampled allocation's classes (`perstep.py`); "from start" is the store report's figure, the thread's whole allocation over the run's steps, the loading of the weights included. The recordings ran at a load of 3.8 to 9.9; bytes and shares do not depend on it. Summaries: `jfr/<prog>-<label>.txt` beside this report.

    run           MB/step  box %  box MB  RR64 MB  ZZ32 MB  Bool MB  tasks MB  tuples MB  double[] MB  Object[] MB  from start
    c4 F0            49.4   50.3    24.9     10.2     13.9      0.7      12.4        3.1         0.00         1.14        62.3
    c4 F0Lv          55.8   58.4    32.6     19.5     11.6      1.4      10.8        2.7         0.56         0.45        78.5
    c4 F1            30.7   88.1    27.0     10.4     14.3      2.4       0.0        2.4         0.00         0.71        42.2
    c4 F1S           45.5   93.8    42.7     25.7     13.5      3.5       0.0        1.6         0.68         0.00        53.5
    c4 F1Lv          44.9   95.0    42.7     26.1     13.3      3.3       0.0        1.5         0.36         0.00        54.0
    c4 F1Lp          48.0   92.1    44.2     23.9     17.8      2.5       0.0        2.6         0.82         0.00        54.5
    c4 F1LvN          9.4   82.2     7.8      3.8      3.5      0.5       0.0        0.4         0.59         0.00        16.2
    c4 F1LvNe         8.3   83.7     6.9      3.2      3.4      0.4       0.0        0.4         0.46         0.01        15.6
    c4 F1w           26.2   93.6    24.6     10.4     11.6      2.6       0.0        0.8         0.00         0.31        35.8
    c4 F1B1          36.7   95.4    35.0     14.4     16.8      3.8       0.0        0.4         0.66         0.00        45.0
    c5 F0            43.2   60.5    26.1     10.7     12.7      2.8      11.9        3.8         0.00         0.52        49.5
    c5 F0Lv          61.5   67.4    41.5     26.1     11.9      3.4      12.8        5.6         0.74         0.00        67.5
    c5 F1            37.6   83.8    31.5     10.3     16.0      5.2       0.0        4.8         0.00         0.75        45.5
    c5 F1S           45.6   93.3    42.6     24.3     12.5      5.7       0.0        2.0         0.55         0.00        56.5
    c5 F1Lv          52.2   88.5    46.2     25.6     15.7      4.9       0.0        4.3         0.78         0.00        60.2
    c5 F1Lp          45.7   85.1    38.9     20.6     14.3      3.9       0.0        4.8         1.10         0.00        53.0
    c5 F1LvN         13.4   75.8    10.2      4.2      4.5      1.5       0.0        1.5         0.35         0.07        23.5
    c5 F1LvNe        14.8   80.8    12.0      5.7      4.3      1.9       0.0        1.5         0.77         0.00        20.9
    c5 F1w           21.6   88.9    19.2      8.4      8.0      2.9       0.0        1.6         0.00         0.35        35.2
    c5 F1B1          37.6   91.6    34.5     14.4     14.3      6.3       0.0        2.1         0.56         0.00        46.3

- **The layout keeps W1's boxes**: `RR64` boxes 26.1 and 25.6 MB a step under Lv against 25.7 and 24.3 under S and 10.4 and 10.3 on F1; the field of the instance does not change where a box is made, since `get` keeps `T`'s descriptor. Lp makes as many.
- **N takes the `RR64` boxes to 3.8 and 4.2 MB a step and the `ZZ32` boxes to 3.5 and 4.5**, from 10.4 and 10.3, and 14.3 and 16.0, on F1: the product's reads, its arithmetic and its indices leave the Fortress code.
- **F1 has no task objects** ((b) runs every arm in line at one thread) and fewer tuples than F0; on F1 the number boxes are 84 to 95 % of the bytes.

## 6. The boxes left, by site

`sites.py` groups the `RR64` and `ZZ32` allocation samples by their site, the first frame that is not a constructor, a `make` or a method handle's frame, and puts each site in one of the plan's classes; the shares are scaled to section 5's MB a step (bytes over 24 for an `RR64` box, over 16 for a `ZZ32`). Each summary also lists the sites of 1 % or more and the code that made the boxes (the first frame above the site that is not a native's wrapper, a number type's own method or a top-level operator).

`RR64` boxes a step, MB (thousands of boxes):

| class | C4 F1 | C4 F1+S | C4 F1+Lv | C4 F1+Lp | C4 F1+Lv+N | C4 F1+B1 | C5 F1 | C5 F1+S | C5 F1+Lv | C5 F1+Lp | C5 F1+Lv+N | C5 F1+B1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a read from a store | 0 | 14.0 (584) | 13.2 (552) | 13.5 (561) | 2.0 (84) | 12.1 (504) | 0 | 13.1 (544) | 13.8 (573) | 10.6 (441) | 2.1 (88) | 11.8 (490) |
| the result of arithmetic | 10.3 (429) | 11.7 (486) | 12.8 (534) | 10.4 (434) | 1.8 (73) | 2.3 (94) | 10.0 (417) | 11.0 (460) | 11.6 (484) | 9.8 (410) | 2.0 (85) | 2.4 (98) |
| other | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 | 0.3 | 0.2 | 0.2 | 0.2 | 0.1 | 0.3 |

`ZZ32` boxes a step, MB (thousands of boxes):

| class | C4 F1 | C4 F1+Lv | C4 F1+Lv+N | C5 F1 | C5 F1+Lv | C5 F1+Lv+N |
|---|---|---|---|---|---|---|
| the result of arithmetic | 12.2 (761) | 11.2 (701) | 2.7 (171) | 14.2 (889) | 12.8 (800) | 4.1 (258) |
| crossing into a closure or a call | 0.1 (6) | 0.1 (4) | 0.5 (33) | 0.0 (1) | 0.0 (1) | 0.2 (15) |
| other (literals made in a method's code) | 2.0 (127) | 2.0 (127) | 0.2 (15) | 1.8 (110) | 2.9 (180) | 0.1 (9) |

- **No box is made at a generic place or in a mutable variable's cell, in any variant.** Today every number is a box from the moment that it is made, so a box is made where a value is produced: by a native's arithmetic, a store's read or a literal. A value that crosses into `T`, `Any`, a closure, a task or a cell crosses as the box it already is. The plan's boundary classes show only where a producer sits at the boundary: the ranges' indices handed to loop bodies (`RangeInternals`), and, under N, the indices that the gathering hands to a view's `get` (`RR64Ops.view`). The boundaries at which an unboxed design would box again are therefore not in this table; they are the producers' consumers, which a sample's stack does not name.
- **On F1 the `RR64` boxes are the product's arithmetic**: `doubleMul` 54 and 50 %, `doubleAdd` 40 and 42 % of them, made by the library's generic `juxtaposition⟦RR64⟧` and `+⟦RR64⟧` (the code that made them, C5: 44 % and 39 %), called from the leaf.
- **S and L move nothing**: the `double[]` makes a box at each read (`PrimitiveArray⟦RR64,n⟧.get`, n = 256, 4192, 1024, 432: the products' 16×16 and 16×64 operands, the parameters' vector, the attention's blocks), and the arithmetic still makes its own; 26 MB a step in place of 10.
- **B1 trades the arithmetic's boxes for the reads'**: its natives take the operands as boxes read from the store and do the multiply-add in `double`, so the arithmetic's `RR64` boxes fall to 2.3 MB and the reads' stay at 12.
- **Under N, what is left** (`jfr/c4-F1LvN.txt`, `jfr/c5-F1LvN.txt`): `RR64`, half reads from a store, of which the 4192-element vectors of the parameters are the largest site (31 % in C4, 21 % in C5), read by Adam and, through the programs' views of the weights, by N's gathering, and half arithmetic outside the product (`juxtaposition` and `+` at `RR64`, Adam's and the program's element-wise code); `ZZ32`, index arithmetic in the library's `toIndex`, `offset` and range loops, and the gathering's indices (10 % in C4, where 140 of 188 operands are views).

## 7. The time's parts, the stop rules, and N's element-wise operations

### The time's parts

Execution samples of the worker thread, each put in one part by its leaf frame (`jfr-breakdown.py`, the speed probe's rules, with N's Java product as `nops` and the specialiser's helpers in `store`); then the inclusive shares of four operations (a sample counts for each on its stack). One thread, the recordings of section 5.

    C4        F0     F0+Lv  F1     F1+S   F1+Lv  F1+Lp  +Lv+N  +ew    whole  F1+B1
    store     11.1   2.9    29.7   9.5    14.8   2.0    4.2    4.9    26.6   14.8
    stm       2.3    0.7    0.9    1.7    0      0      0.1    0.2    0.7    3.0
    box       10.8   14.9   19.3   33.9   32.9   37.5   41.2   43.3   25.7   25.5
    mulrec    29.5   33.0   23.4   21.6   26.4   29.5   0      0      15.3   25.3
    nops      0      0      0      0      0      0      4.9    5.1    0      0
    forkjoin  10.2   9.2    1.1    0.7    0.7    1.3    1.3    1.0    0.2    1.0
    lookup    19.1   22.0   0.2    0.2    0.2    0.1    0.5    0.5    0.3    0.2
    libclos   5.3    3.4    7.6    5.8    6.5    11.0   18.3   17.4   10.3   6.1
    libobj    6.6    5.5    9.5    20.4   10.4   9.2    11.9   10.0   11.0   13.7
    the product, inclusive   57.6  55.6  66.2  68.6  67.5  70.5  9.2  10.6  57.5  65.2
    Adam, inclusive          7.4   6.5   13.0  13.0  13.1  10.7  34.2  35.1  17.3  14.0
    the row lift, inclusive  22.9  24.3  7.5   7.9   8.1   8.9   27.9  26.3  10.2  9.6
    C5        F0     F0+Lv  F1     F1+S   F1+Lv  F1+Lp  +Lv+N  +ew    whole  F1+B1
    store     14.2   0.6    23.3   15.6   15.8   2.1    1.9    2.9    20.9   10.7
    stm       0.9    1.0    0.2    1.9    0.3    0.4    0.6    0.9    0.3    5.4
    box       16.4   26.0   29.1   30.6   39.0   40.8   52.6   55.3   32.8   33.8
    mulrec    32.5   42.4   18.5   17.2   19.5   26.1   0      0      14.7   23.9
    nops      0      0      0      0      0      0      2.9    3.1    0      0
    forkjoin  12.0   10.4   0.8    0.6    0.4    1.2    0.8    0.9    0.5    0.6
    lookup    1.3    1.4    0.1    0.2    0.2    0.1    1.5    0.6    0.1    0.1
    libclos   8.5    5.3    11.6   7.2    6.5    12.7   14.9   14.7   11.4   7.5
    libobj    8.7    7.0    9.1    9.3    9.0    8.2    6.2    6.2    10.6   10.4
    the product, inclusive   62.1  67.1  54.7  53.5  60.6  58.7  3.9   4.3   46.2  52.0
    Adam, inclusive          14.2  11.1  17.2  15.6  13.8  13.0  31.2  33.2  20.0  16.6
    the row lift, inclusive  3.9   4.4   5.1   6.4   4.4   5.8   13.9  15.4  6.8   6.2

- **The store's own part falls from the boxed store's 23 to 30 % (F1) to 15 to 16 % with the layout's volatile access and transaction check (Lv) and to 2 % with plain access (Lp)**, and the box part grows by as much: the time of a read moves from the store to the box that it makes. The JIT inlines the specialiser's helpers more or less depending on the caller (F0+Lv shows under 3 % store), so the split between store and box is the leaf frames' and not exact.
- **Under N the product is 4 to 9 % of the step**, its Java loop 3 to 5 % (`nops`); Adam (31 to 34 %), the row lift (14 to 28 %) and C4's subarray assignments (20 %) are what is left, all boxed Fortress over `T`.
- **F1 removes F0's lookup (19 % in C4) and its tasks (10 to 12 %)**, the naive-costs fixes (a) and (b); its product is the leaf's.

### The stop rules

- **A wall: none.** The specialised class verifies and passes every type test and dispatch arm that the template's passes (section 4); the fall-back was not needed.
- **No sign of the gain: fires for three of four.** After five rounds (F1+Lv) − (F1+S) lies within the rounds' spread for C4 at one and four threads and for C5 at one thread; only C5 at four threads keeps a sign (−1.16 ms, all five rounds). So the layout has no measured speed of its own there, and L was not refined. N ran, as the rule says.
- **N beside the leaf: does not fire.** (F1+Lv+N) is faster than F1 at `whole` in all 20 pairs, so the element-wise operations followed.
- **Budget: kept.** L is 266 lines of scratch Java (the plan's limit is about 500); N 252, and its element-wise operations 139 lines of patch.

### N's element-wise operations (`loader-ops-ew.patch`)

After the expansion of the springboard `Matrix⟦RR64,s0,s1⟧$DefaultTraitMethods`, the static bodies of `+`, `-`, `pmul` and `scale` (`+☞0`, `-☞0`, `pmul`, `scale`, `self` first) are kept under `name$kept`, and each new body asks `RR64Ops` for the result: where both operands (`self` alone, for `scale`) are `__DefaultMatrix` objects over specialised arrays of one length, a new object of `self`'s class (its public constructor, as `replica` makes at `RR64`) is filled element by element (`e + v.get(i)`, `e - v.get(i)`, `e v.get(i)`, `t1 e`), else the kept body runs. In the quick checks, C5 took 18 of 20 such calls in Java, C4 18 of 18 (the other two have an operand that is not a `__DefaultMatrix`). The values are the floor's (section 4). The gain is under the rounds' spread for three of four (section 1: C4 at four threads −0.53 to −0.67 ms in three rounds; the others cross zero), and the `RR64` boxes a step move by less than the recordings' own spread (C4 3.8 → 3.2 MB, C5 4.2 → 5.7 MB). The operations that remain after N (Adam over vectors, the row lift, the programs' own element-wise code) are not `Matrix`'s.

## 8. How it was run, the machine, the loads, the limits

### The trees

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-ub3 - 21e272587a      # F1
    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-ub3-f0 - 21e272587a   # F0
    # both: git apply r1435/fix.patch r1436/r1436-fix.patch apl-compiled/r1063.patch apl-compiled/r1441.patch
    # F1 also: git apply naive-costs/a-opened-size-table.patch naive-costs/b-arm-in-line.patch; git apply -p0 microgpt-compiled/matrix-leaf.patch
    nice -n 19 ant compileAll                                                     # each: BUILD SUCCESSFUL (90 s and 39 s)
    FORTRESS_LIBRARY=one ONE_JVM=1 nice -n 19 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib \
        ProjectFortress/one_library_tests OneLibraryComponents.test           # each: OK (14 tests)

The seeding script warned that the copied build was the base's (`eaf3b4ebc5`), since the code generator, `OverloadSet` and the checker changed after it; the builds emptied both caches folders, and the one library's fourteen jars were compiled in each tree with its own code generator, so F1's library jars carry (a), (b) and the leaf. The branch `probe-unboxing-slice3-2026-12-11` was made in the F1 worktree; the floors' patches stay uncommitted there, and only this folder is committed.

### The variants and the runs

`run.sh` beside this report (a copy of `unboxed-store/run.sh`, extended) holds every variant as a library copy, a class-path shadow and JVM flags, so that all of one floor's variants run from one tree:

    R=explorations/perf-probes/unboxing-slice3/run.sh; F1=/home/user/fortress-ub3; F0=/home/user/fortress-ub3-f0
    $R $F1 lib base; $R $F0 lib base
    $R $F1 lib S $F1/explorations/perf-probes/unboxed-store/store.patch      # NativeArray into lib-S, the store's Java into shadow-S
    $R $F1 lib whole whole.patch                                              # FortressLibrary at matrixGrain = 1048576 into lib-whole
    $R $F1 lib B1 b1-leaf.patch                                               # FortressLibrary and NativeArray into lib-B1, shadow-B1
    $R <tree> shadow L loader-layout.patch loader-ops.patch                   # each tree: the loader and the specialiser, shadow-L
    $R $F1 shadow L2 loader-layout.patch loader-ops.patch loader-ops-ew.patch # N's element-wise operations, shadow-L2
    $R <tree> build c4; $R <tree> build c5                                    # lay out, link, quick check
    $R $F1 overlay <prog> S|whole|B1
    $R <tree> check <prog> <variant> 1|4; $R $F1 storecheck <variant>         # section 4
    P=explorations/perf-probes/unboxing-slice3
    $P/session.sh 3 300 <out> '1 4' F0=$F0:base F0Lv=$F0:Lv F1=$F1:base F1S=$F1:S \
        F1Lv=$F1:Lv F1Lp=$F1:Lp F1LvN=$F1:LvN F1w=$F1:whole F1B1=$F1:B1          # rounds 1, 2 (a third cut by the restart)
    FIRST_ROUND=3 $P/gated.sh $P/session.sh 3 300 <out2> '1 4' <the same, and F1LvNe=$F1:LvNe>   # rounds 3-5
    $P/table.py <dir of rounds 1-5> 100 min|median                                      # section 1
    $P/jfr-session.sh 600 7s <out> F0=$F0:base ... F1B1=$F1:B1                         # one recording each, one thread
    $P/jfr-session.sh 1000 5s <out> F1LvN=$F1:LvN F1LvNe=$F1:LvNe                       # N's again (section 5)
    $P/perstep.py <out> F0 F0Lv F1 F1S F1Lv F1Lp F1LvN F1LvNe F1w F1B1                  # section 5
    $P/sites.py <out>/jfr-<prog>-<label>.jfr <RR64 MB> <ZZ32 MB>                       # section 6, perstep's two columns

The drivers are the speed probe's `C4Steps.fss` and `C5Steps.fss` (`explorations/perf-probes/microgpt-compiled/`), on the unhacked programs. Each timed run is `java $JAVA_FLAGS [flags] -cp <shadow>:<run_classpath> MainWrapper C4Steps` from the program's folder, at `nice -n 19`, after waiting while another tree's `C4Steps` or `C5Steps` driver, `checker-count` or `mg-run.sh` was live.

### The checks

    for N in 1 4; do for p in c4 c5; do
      for v in base S B1 whole Lv Lp LvN; do $R $F1 check $p $v $N; done
      for v in base Lv; do $R $F0 check $p $v $N; done; done; done
    for v in base S B1 Lv Lp LvN; do $R $F1 storecheck $v; done
    # StoreCheck under walk, once, on F1's files (FORTRESS_LIBRARY unset, a private caches folder):
    java $JAVA_FLAGS -Dfortress.caches=<c> -cp $(bin/fortress_classpath | tail -1) com.sun.fortress.Shell StoreCheck.fss   # VERDICT: 0 FAIL -- ALL PASS, rc=0

### The restart and the turns

The container restarted at 00:43:31 UTC, in round 3, after the first six runs of C4 at one thread; nothing on disk was lost (`git status` in both worktrees as before). Both shadows L were compiled again then from the committed patches (`loader-ops.patch` had gained a corrected class comment since rounds 1 and 2, no code). Round 3 was run again whole on the new boot, behind `gated.sh`, which waited 660 s while slice 2's session ran. The recordings' summaries (`jfr print` over each recording) and the walk run of StoreCheck, which are not timed, ran from 01:41 to 01:50 UTC while slice 2's timed runs were live: its runs of those minutes had them beside them.

### The machine

`nproc` 4, `Intel(R) Xeon(R) Processor @ 2.30GHz`, family 6, model 173, `cpu MHz` 2300.000 on all four; JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)`; `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp"` and the environment's `_JAVA_OPTIONS` (`-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`). Two boots of the same CPU model: the first at 2026-12-11 23:22:34 (rounds 1 and 2, and the checks of section 4), the second at 2026-12-12 00:43 after a restart of the container (rounds 3 to 5, the recordings). Not the CPU of the store report, the speed probe or the naive-costs probe (2.10 GHz, model 207): no figure here is set beside theirs.

### The loads

The 1-minute load at the start and end of each timed run (each run's file gives both): rounds 1 and 2 (00:13 to 00:35 UTC) 3.8 to 11.4, beside slice 2's and the planner's builds; rounds 3 to 5 (01:11 to 01:31) 2.3 to 4.8, with no other tree's driver running (the gate). Every compile and run at `nice -n 19`. The plan asks for a load under about 2 before a timed session; the machine did not fall under 2.2 while other agents worked, and the brief accepts rough timings.

### Limits

- **Only `PrimitiveArray` at `RR64`**, and N's table: `Matrix`'s `mul` (and `+`, `-`, `pmul`, `scale` in the extension). Every other `T`-typed operation keeps its boxes; section 6 names them.
- **No mark from the code generator**: the classes to specialise are names in the specialiser (the plan's own limit).
- **The store's three semantics** (W1's): a transaction over an element is refused (Lv) or not seen (Lp, N); the once-only initialisation and the error at an unwritten element are dropped. The programs open no transaction.
- **N gathers the programs' views through their `get`** (section 3): a design that reaches them needs a way for a view to give its elements, or the gathering.
- **N does not fork.** At four threads the whole product runs in one task, as the leaf at `whole` does; F1's product at grain 16 forks above its leaves.
- **Walk** runs none of this: L and N change no file that walk reads, so walk's arrays and products are the floor's. StoreCheck under walk ran on F1's files only.
- **Rough timings**: two boots, loads of 2.3 to 11.4, `nice -n 19`, the minima and medians of single runs paired inside rounds.

## Decisions

1. **The hook is in `readAndExpandGenericThing`, not in the team's stub.** The stub (`InstantiatingClassloader.java:168-172`) is in `getClass`, which reads a class's bytes; expansion happens in `loadClassHoldingLock`'s branches, which all reach `readAndExpandGenericThing` (`:471-495`). Alternatives: the stub, which sees no instance's arguments; a rewrite inside the `Instantiater`'s visitor, which renames one instruction at a time. The plan names the method (section 4, "L"); no decision of the curator covers it.
2. **L rewrites the expanded class with ASM's tree API, finding the store's methods by what they call**, not by their names: a body that calls `FJavaArrayStore.get`, `put` or `init` is replaced, one that only reads `mem` throws, the constructor's two instructions are replaced. Alternative: the method names, which carry the code generator's marks for a body and its wrapper; the calls are what the template's source fixes (`NativeArray.fss:15-25`).
3. **N's operands are read three ways** (section 3, item 1): the plan's test reaches no product, so the nearest step that still measures N widens it. Alternatives: time N as the plan states it, which would time F1+Lv with a type test; or read the programs' views, which a library table cannot name. Chosen: the library's own layouts read directly, any other matrix gathered through its `get`. No decision of the curator covers it.
4. **N rewrites `mul`'s closure template before its expansion**, since the springboard holds no body of `mul` (section 3, item 2); copying the template's own `matrix` and `CONST` instructions lets the expansion rename them, so N's code names no instance.
5. **N's product neither forks nor reads through a volatile access**: it is one Java loop per product, as the whole leaf is one Fortress loop, with one transaction check and a full fence. Alternatives: fork the Java product (a grain), or read through `getD` (the form Lv). The plan compares N with the whole leaf, "one leaf in both" (section 4).
6. **B1 is repaired onto the leaf** (section 3, item 3), keeping the order of the additions; the brief and the plan ask for F1+B1 as an anchor, and `arith.patch`'s own leaves are not reached on F1.
7. **The element-wise operations were built** (`loader-ops-ew.patch`), since F1+Lv+N is faster than F1 at `whole` (section 1), which the plan's stop rule makes the condition for going on; only where both operands (or `self`, for `scale`) are `__DefaultMatrix` objects over specialised arrays, the result made by that class's own constructor, which is what `replica` makes at `RR64` (`__builtinFactory2` → `array2` → `matrix[\RR64,s0,s1\]()`, `Library/FortressLibrary.fss:3015-3016`, `:3273-3293` on F1); `-(self)` is left out, as the plan lists `+`, `-`, `scale` and `pmul`.
8. **Two worktrees**, one per floor, since F0 and F1 differ in the code generator ((a), (b)) and the library (the leaf), each with its own build and library jars; every other variant is a library copy, a shadow or a flag in one of them.
9. **Rounds of one boot are reported apart.** The container restarted at 00:43 UTC during round 3; rounds 1 and 2 ran on the first boot (23:22:34) and rounds 3 to 5 on the second (00:43), on the same CPU model; round 3 was run again whole on the second boot. Pairs are only taken inside a round.
10. **Turns with slice 2.** Each timed run waits while another tree's driver runs; after the restart the session waited behind a gate until no other tree's driver had run for 60 s, so that it ran whole rather than in the other probe's gaps.

## Defects

None found in the tree. The walls of the plan's two floors are passed by the four wall fixes, which applied to `21e272587a` unchanged; no run here failed on the tree's code.

## Points to report

The brief names none.

## For FACTS

- **On the compiled path, the class loader can give `NativeArray`'s `PrimitiveArray⟦RR64,n⟧` a `double[]` field of the instance: a rewrite of the expanded class inside `InstantiatingClassloader.readAndExpandGenericThing`, before `defineClass`, loads, verifies and keeps every value of C4's and C5's compiled quick checks.** Limits: a scratch patch (`loader-layout.patch`, 266 lines of Java), not in the tree; `PrimitiveArray` at `RR64` only; W1's three semantics dropped (a transaction over an element refused, the once-only initialisation and the error at an unwritten element); the class keeps `T`'s boxed descriptors, so every read still makes a box (`RR64` boxes 26.1 and 25.6 MB a step against F1's 10.4 and 10.3). The choice that it guards: F-18 says that such a loader (way A4 of decision A) "does not exist and is unmeasured"; it is now prototyped and measured, so F-18's sentence is out of date (evidence below). Evidence: 7 of 7 at one and four threads with the floor's lines byte for byte, `StoreCheck.fss` 'ALL PASS', at `21e272587a` with the floors' patches, the machine of section 8. Detail: sections 2 and 4.
- **Decision A's layout figure: on F1, the specialised instance's field with the boxed store's access costs (Lv) against W1's store behind the trait (S), at the same boxes, differs by less than five rounds' spread for C4 at one and four threads and for C5 at one thread; C5 at four threads is 1.16 ms (8 %) faster in all five.** Number: the median of five paired differences of the fastest steady step: −0.06, −0.32, −0.45, −1.16 ms. Limits: two boots of one CPU model, loads 2.3 to 11.4, `nice -n 19`; F1 only for the five rounds (F0+Lv against F0 is in section 1). The choice that it guards: taking A4 for speed over W1, or the reverse; the figure says neither is faster on three of four. Evidence: `session.sh`, `table.py` over rounds 1 to 5, at `21e272587a` with the floors' patches, the machine of section 8. Detail: section 1.
- **The boxed store's semantics (a volatile access and the current transaction asked at each element access) cost 11 to 14 % of microGPT's compiled step at one thread, against plain access with the same boxes** (Lp against Lv: 1.97 ms of C4's, 1.45 ms of C5's, each of the ten pairs of one sign); at four threads 7.7 % for C4 (four of five rounds) and within the spread for C5. Limits: as above; the store takes no part in a transaction in either form (the programs open none). The choice that it guards: what keeping the semantics on the hot path costs (the store report's question 3). Detail: section 1.
- **In microGPT's two compiled programs, no library matrix product has two `__DefaultMatrix` operands**: every one has a `TransposedMatrix` (the programs' `^T`) or a view of the program's own vocabulary (C5's `ArrayAlgebra.Window`; C4's `FlatArrays.PView`, `UnheadsView`, `PlaneView`) as an operand: 46 of 46 products in C5's quick check, 94 of 94 in C4's. A whole operation that the library chooses by the default layout of both operands reaches none of them; read with the views gathered, C5's 92 operands are 46 direct, 14 transposes of a default matrix and 32 views, C4's 188 are 36, 12 and 140. The choice that it guards: a design of decision B by whole operations (B2) that names only the library's storing objects. Evidence: the quick checks under `-Dfortress.ub3.log=true` with N's first form and with the committed one (section 3, item 1).
- **The library matrix product as one Java operation over `double[]`s, put in by the class loader (N), takes 55 to 73 % off F1's compiled step and 44 to 59 % off the same product as one Fortress leaf (F1 at `whole`), with the quick checks' values unchanged.** Numbers (fastest steady step, median of five paired differences): against F1 −9.07, −12.32, −7.13, −8.39 ms (C4 at 1 and 4 threads, C5 at 1 and 4); against `whole` −6.03, −7.61, −4.79, −5.08 ms; all 20 pairs of one sign. After it the product is 4 to 9 % of the step, Adam 31 to 34 %, the row lift 14 to 28 %; `RR64` boxes 3.8 and 4.2 MB a step, `ZZ32` 3.5 and 4.5. Limits: the programs' views are gathered through their `get` once per product; the product forks nothing; the store's semantics are W1's. The choice that it guards: whether B2's whole product is worth its reach (decision B). Detail: sections 1, 5 to 7.
- **`Matrix.mul`, a generic method with a static parameter of its own (`s2`), compiles as a generic function's closure class, `FortressLibrary⚙$Matrix☝mul⟦☝,s2,T,s0,s1⟧✉$…`, whose static `the_function(self, other)` holds the body; the `Matrix` springboard holds only a table and a finder for it.** Limits: read in the one library's jar (`javap` of the template) and in the expanded classes of a run (`fortress.bytecodes.expanded.directory`); the other methods of the springboard (`+`, `-`, `pmul`, `scale`) are static bodies in the springboard itself. The choice that it guards: where a loader's table or a code generator's mark for `mul` must point. Detail: section 2, "N".
- **On F1, `arith.patch`'s natives at `mma`'s and `mm`'s `k = 1` branches are never reached, since the grain-16 leaf takes every block of at most 16 multiply-adds first; B1 moved into the leaf (`b1-leaf.patch`) gains 0.29 to 2.38 ms (2 to 14 %) of F1's step, its five rounds' range crossing zero for all but C4 at four threads.** Limits: read in the code for the first half (`Library/FortressLibrary.fss:3170-3176` on F1; a `k = 1` branch needs `i = j = 1`, where `i j k <= 16` already holds); measured for the second. Detail: sections 1 and 3, item 3.

## Draft rows

None. The probe met no gap of the tree (section "Defects"); what it measures are the costs of scratch patches against the floors.

## Commands

- **All of one floor's variants from one tree**: a variant is a library copy (`run.sh lib <l> <patch>`, the patch applied to the tree only while its components compile), a class-path shadow (`run.sh shadow <s> <patch>...`, the patches applied to copies of the files, never to the tree) and JVM flags; `run.sh steps` and `check` put the shadow first on `bin/run_classpath`'s path and name the variant's caches (section 8).
- **What the class loader expanded**: `-Dfortress.bytecodes.expanded.directory=<dir>` on the run's JVM writes every expanded class into `<dir>/expanded.jar` (`InstantiatingClassloader.java:44-49`); `javap -p -c` on an entry copied out of it under a plain name (`javap` cannot open the names with `⟦`).
- **A hook's view of an expansion**: `dename` and `xlation` at `readAndExpandGenericThing`; at `RR64`, `T=com/sun/fortress/compiler/runtimeValues/FRR64` (`-Dfortress.ub3.log=true` with the shadow).
- **A timed session that runs whole beside another probe's**: `gated.sh <command>` waits until no other tree's `C4Steps` or `C5Steps` driver, `checker-count` or `mg-run.sh` has run for 60 s in a row, then runs the command.

## Rules for the skills

- **A JFR recording's delay must fall inside the steady steps of the slowest and the fastest variant alike.** At `600 7s`, N's C4 run ended before the delay ran out (0.8 s of samples), and at `600 3s` its window held the loading of the weights (16.8 % of the samples under 'the loader of the weights'); `1000 5s` held 0.4 %. Check that share and the window's length in each breakdown before using it.
- **A per-step allocation that divides the thread's whole allocation by the steps counts the loading of the weights**: 16.2 against 9.4 MB a step for N's C4 run (the window's rate times the steady step). Use the window's rate for a fast variant.
- **A per-run wait for another probe's timed runs only enters their gaps**: a session whose runs each wait while another tree's driver is live advanced one run in several minutes while slice 2's session ran; gating the whole session on a quiet minute ran it in 20 minutes.
- **After a restart of the container the boot changes**: rounds of two boots are reported apart, and pairs are taken only inside a round.

## Files

Beside this report, in `explorations/perf-probes/unboxing-slice3/`:

- `loader-layout.patch`: the loader's hook (two calls in `InstantiatingClassloader.readAndExpandGenericThing`) and `runtimeSystem/RR64Specialiser.java`, L in its two forms; the patch that slice H can take.
- `loader-ops.patch`: N, `runtimeSystem/RR64Ops.java` and the specialiser's two calls of it; on top of the first.
- `loader-ops-ew.patch`: N's element-wise operations; on top of both.
- `b1-leaf.patch`: `unboxed-store/arith.patch` with its product's natives moved into F1's leaf (B1 on F1).
- `whole.patch`: F1's leaf at `whole` (`matrixGrain` 1048576).
- `run.sh`, `session.sh`, `gated.sh`, `jfr-session.sh`, `table.py`, `perstep.py`, `sites.py`, `jfr-breakdown.py`, `mkpatches.sh`: the runs and the tables (section 8).
- `jfr/<prog>-<label>.txt`: each recording's run lines, `steps.py`, `jfr-breakdown.py` and `sites.py`.

## Questions for the curator

Each is a decision not taken; nothing here recommends one.

1. **Decision A, the layout's own speed** (plan, section 7): (F1+Lv) against (F1+S), the specialised instance's field against W1's store behind the trait, the same boxes at the same reads. The figure is in section 1; the alternatives are those of the store report's question 1 (W1 to W7), W6 now prototyped.
2. **What the store's semantics cost**: (F1+Lp) against (F1+Lv), the volatile access and the transaction asked at each access against plain access (section 1). The alternatives for each semantic are the store report's question 3: keep it (a transactional `double[]` slot), drop it, or keep it only off the hot path.
3. **Decision B, N's gain**: the product as one Java operation over the `double[]`s against the same product as one Fortress leaf (F1 at `whole`) and against B1 (section 1). Its reach depends on reading operands that a library table cannot name, the programs' views (section 3, item 1): gather them through their `get` (this probe), give views a way to expose a `double[]` and strides, or leave such products to the kept body.
4. **Where N's table lives**: a table of library names in the loader (this probe), a mark that the code generator writes in the template or its `xlation` (plan, section 4, "If built for real"), or slice H's rewrite, which derives the operation instead of naming it.
