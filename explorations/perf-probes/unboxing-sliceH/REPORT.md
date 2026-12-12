<!-- Slice H of the unboxing plan (explorations/perf-probes/unboxing-plan/PLAN.md, sections 2, 6 and 7), the two together: the code generator's rule applied by the class loader to the library's code expanded at T := RR64 (U), on slice 3's specialised instance (Lv), with slice 2's Z, measured on C4's and C5's compiled step against the floors F0 and F1, W1's store (S), slice 2's text and generator (S+T+G) and slice 3's whole product (N); probed for the curator on 2026-12-12 by a delegated worker on slice 3's tree (branch probe-unboxing-sliceH-2026-12-12 from d4c60f1eb0); a probe of decision B, measuring, recommending no design. Commands: run.sh, checks.sh, session.sh, jfr-session.sh beside this file. -->

# Slice H: the two together, measured

Trees: slice 3's two worktrees at `21e272587a` with the floors' patches, `/home/user/fortress-ub3` (F1) and `/home/user/fortress-ub3-f0` (F0), and slice 2's F1 tree `/home/user/fortress-ub2` for slice 2's own variants; no new worktree, no build. C4 and C5 unhacked, compiled against the one library (`FORTRESS_LIBRARY=one`). No file of the original tree is committed; no record file changed.

The variants (section 3): **F1**, the floor; **S**, W1's store; **Lv**, slice 3's layout (the specialised `PrimitiveArray⟦RR64,n⟧` with a `double[]`, the boxed store's access costs); **U**, this slice's pass over the expanded bytes, by its rules **a** (the generic arithmetic at `RR64` to the `double` helpers), **c** (a method's own cells in slots), **r** (the reads and writes of a library matrix on its `double[]`, behind a type test), the plan's U being a, c and r together; **i** (the counters' `ZZ32` cells in int slots); **p** (a box made and opened apart, removed: section 11); **Z**, slice 2's indices by the code generator (its jar, unchanged); **STG**, slice 2's F1+S+T+G; **N**, slice 3's product as one Java operation; **all**, U on every class of the library at `RR64`; **Uac**, U's a and c on F1's store, without the layout. Labels: `LvUZ` is F1+Lv+U+Z, and so on.

## 1. The numbers

Step and Adam together, the fastest of steps 100 to 300 of a 300-step run, in ms, the median over the rounds [rounds]; C4 and C5 at `FORTRESS_THREADS` 1 and 4. Rounds 1 to 5 ran from 03:00 to 04:00 UTC at loads of 4.2 to 14.6 (section 8); the variants of three rounds were left out of rounds 4 and 5. Every run printed the goldens' losses at steps 1 and 2 (section 4).

| variant | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| F1 (F0, (a), (b), the leaf at 16) | 14.35 [5] | 18.97 [5] | 14.13 [5] | 17.97 [5] |
| F1 + S (W1's store) | 14.88 [5] | 18.42 [5] | 14.10 [5] | 18.11 [5] |
| F1 + Lv (slice 3's layout) | 14.39 [5] | 19.13 [5] | 14.53 [5] | 16.35 [5] |
| F1 + Lv + U's a (the arithmetic) | 13.12 [5] | 16.91 [5] | 13.21 [5] | 16.59 [5] |
| F1 + Lv + U's a, c (and the cells) | 12.56 [5] | 16.65 [5] | 12.57 [5] | 16.81 [5] |
| **F1 + Lv + U** (a, c, r: the plan's U) | **11.75** [5] | **16.64** [5] | **12.10** [5] | **15.73** [5] |
| F1 + Lv + U + i (the counters in int slots) | 14.55 [3] | 18.11 [3] | 15.01 [3] | 17.87 [3] |
| **F1 + Lv + U + Z** | **10.22** [5] | **14.47** [5] | **11.18** [5] | **14.20** [5] |
| F1 + Lv + U + Z + i | 10.92 [3] | 13.62 [3] | 10.72 [3] | 14.25 [3] |
| F1 + Lv + U, table all | 11.25 [3] | 15.56 [3] | 12.02 [3] | 15.17 [3] |
| F1 + U's a, c (no layout) | 13.08 [3] | 19.17 [3] | 13.29 [3] | 18.39 [3] |
| F1 + S + T + G (slice 2) | 13.50 [5] | 16.38 [5] | 13.10 [5] | 17.06 [5] |
| F1 + Lv + N (slice 3) | 4.49 [5] | 5.05 [5] | 5.89 [5] | 6.53 [5] |
| F0 (the four wall fixes; a session of its own, loads 7 to 32) | 23.31 [3] | 42.04 [3] | 17.78 [3] | 32.30 [3] |
| F0 + Lv | 25.35 [3] | 45.23 [3] | 17.39 [3] | 37.03 [2] |
| F0 + Lv + U | 19.08 [3] | 37.57 [3] | 15.11 [3] | 32.60 [3] |

The pairs, each the median over the rounds of (option − base) inside a round, in ms, with the share of the base, the rounds, the range of the differences and whether they keep one sign (`summary.py`):

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| **the combination's own gain: (F1+Lv+U) − (F1+Lv)** | **−2.58 (−17.9 %)** [5; −2.94 to −2.28; all −] | **−2.40 (−12.5 %)** [5; −3.84 to −1.36; all −] | **−2.43 (−16.7 %)** [5; −2.91 to −1.75; all −] | +0.09 (+0.5 %) [5; −2.25 to +2.11; mixed] |
| **against written text: (F1+Lv+U) − (F1+S+T+G)** | **−1.92 (−14.2 %)** [5; −2.43 to −1.28; all −] | −0.18 (−1.1 %) [5; −2.35 to +0.40; mixed] | **−1.17 (−8.9 %)** [5; −1.55 to −0.32; all −] | −1.24 (−7.3 %) [5; −2.96 to +0.56; mixed] |
| **against the natives: (F1+Lv+U) − (F1+Lv+N)** | **+7.22 (+160.8 %)** [5; +6.50 to +7.63; all +] | +11.64 (+230.3 %) [5; all +] | **+5.70 (+96.7 %)** [5; +4.99 to +6.69; all +] | +9.33 (+142.9 %) [5; all +] |
| Z on U: (F1+Lv+U+Z) − (F1+Lv+U) | −1.57 (−13.4 %) [5; −2.67 to −0.78; all −] | −2.32 (−13.9 %) [5; all −] | −0.95 (−7.9 %) [5; −1.46 to −0.66; all −] | −1.10 (−7.0 %) [5; all −] |
| U and Z: (F1+Lv+U+Z) − (F1+Lv) | −4.28 (−29.7 %) [5; all −] | −4.66 (−24.4 %) [5; all −] | −3.39 (−23.3 %) [5; all −] | −0.92 (−5.6 %) [5; all −] |
| U and Z against written text: − (F1+S+T+G) | −3.49 (−25.9 %) [5; all −] | −2.62 (−16.0 %) [5; all −] | −1.92 (−14.6 %) [5; all −] | −2.39 (−14.0 %) [5; all −] |
| U and Z against the natives: − (F1+Lv+N) | +5.65 (+125.8 %) [5; all +] | +9.41 (+186.2 %) [5; all +] | +4.80 (+81.5 %) [5; all +] | +7.67 (+117.5 %) [5; all +] |
| U's part a: (Lv+Ua) − Lv | −1.01 (−7.0 %) [5; −1.31 to −0.63; all −] | −1.64 (−8.6 %) [5; all −] | −0.56 (−3.8 %) [5; −1.36 to −0.21; all −] | +0.08 (+0.5 %) [5; mixed] |
| U's part c: (Lv+Uac) − (Lv+Ua) | −0.67 (−5.1 %) [5; −1.16 to −0.02; all −] | −0.65 (−3.8 %) [5; mixed] | −0.61 (−4.6 %) [5; −2.61 to −0.15; all −] | −1.46 (−8.8 %) [5; mixed] |
| U's part r: (Lv+U) − (Lv+Uac) | −1.11 (−8.8 %) [5; −1.29 to −0.69; all −] | −0.45 (−2.7 %) [5; mixed] | −0.57 (−4.5 %) [5; −1.62 to +0.25; mixed] | −0.57 (−3.4 %) [5; mixed] |
| rule i: (Lv+U+i) − (Lv+U) | +3.49 (+29.7 %) [3; +3.04 to +3.78; all +] | +0.93 (+5.6 %) [3; all +] | +2.91 (+24.1 %) [3; +2.84 to +3.49; all +] | +1.32 (+8.4 %) [3; all +] |
| rule i with Z: (Lv+U+Z+i) − (Lv+U+Z) | +0.97 (+9.5 %) [3; −0.34 to +1.38; mixed] | −1.24 (−8.5 %) [3; mixed] | −0.46 (−4.1 %) [3; −0.60 to −0.05; all −] | −0.51 (−3.6 %) [3; mixed] |
| table all: (Lv+U, all) − (Lv+U) | −0.04 (−0.3 %) [3; −0.72 to +0.12; mixed] | −1.08 (−6.5 %) [3; all −] | −0.08 (−0.6 %) [3; −0.50 to +0.39; mixed] | −1.33 (−8.5 %) [3; mixed] |
| U's a, c without the layout: (F1+Uac) − F1 | −1.93 (−13.4 %) [3; −2.71 to −0.06; all −] | −0.35 (−1.9 %) [3; mixed] | −0.84 (−5.9 %) [3; −0.93 to −0.48; all −] | +0.08 (+0.5 %) [3; mixed] |
| the combination on the floor: (F1+Lv+U) − F1 | −2.51 (−17.5 %) [5; all −] | −2.51 (−13.2 %) [5; all −] | −2.00 (−14.2 %) [5; all −] | −1.48 (−8.2 %) [5; all −] |
| U and Z on the floor: (F1+Lv+U+Z) − F1 | −4.41 (−30.8 %) [5; all −] | −4.96 (−26.2 %) [5; all −] | −2.95 (−20.9 %) [5; all −] | −3.75 (−20.9 %) [5; all −] |
| L on F1: (F1+Lv) − F1 | +0.02 (+0.1 %) [5; mixed] | −0.37 (−1.9 %) [5; mixed] | +0.63 (+4.5 %) [5; mixed] | −2.05 (−11.4 %) [5; all −] |
| S on F1: (F1+S) − F1 | +0.08 (+0.6 %) [5; mixed] | −0.55 (−2.9 %) [5; mixed] | +0.46 (+3.3 %) [5; mixed] | −0.35 (−1.9 %) [5; mixed] |
| decision A, the layout: (F1+Lv) − (F1+S) | −0.49 (−3.3 %) [5; all −] | +1.15 (+6.3 %) [5; mixed] | +0.28 (+2.0 %) [5; mixed] | −2.84 (−15.7 %) [5; mixed] |
| slice 2's option: (F1+S+T+G) − F1 | −0.98 (−6.8 %) [5; all −] | −2.53 (−13.3 %) [5; mixed] | −1.04 (−7.3 %) [5; all −] | −1.21 (−6.7 %) [5; all −] |
| slice 3's N: (F1+Lv+N) − F1 | −9.82 (−68.4 %) [5; all −] | −13.98 (−73.7 %) [5; all −] | −7.80 (−55.2 %) [5; all −] | −11.39 (−63.4 %) [5; all −] |
| F0: the combination's own gain, (F0+Lv+U) − (F0+Lv) | −5.42 (−21.4 %) [3; all −] | −7.65 (−16.9 %) [3; all −] | −3.60 (−20.7 %) [3; all −] | −5.10 (−13.8 %) [2; all −] |
| F0: (F0+Lv+U) − F0 | −4.23 (−18.1 %) [3; mixed] | −3.69 (−8.8 %) [3; mixed] | −2.78 (−15.6 %) [3; all −] | +1.98 (+6.1 %) [3; mixed] |

By the medians of the steps (the same rounds, `summary.py`'s second table) the three comparisons keep their sign where the minima's do: (F1+Lv+U) − (F1+Lv) −2.84, −4.12 (mixed), −3.22, −1.17 (mixed) ms; − (F1+S+T+G) −2.34, −2.28 (mixed), −1.44, −1.32 (mixed); − (F1+Lv+N) +7.43, +12.94, +5.61, +10.87.

In one sentence each:

- **The combination's own gain, (F1+Lv+U) − (F1+Lv): 2.6 ms (18 %) of C4's step and 2.4 ms (17 %) of C5's at one thread, in every one of five rounds**; 2.4 ms (12 %) for C4 at four threads, every round; for C5 at four threads within the spread (+0.09 ms, −2.25 to +2.11). With slice 2's Z for the indices, (F1+Lv+U+Z) − (F1+Lv) is 4.3 ms (30 %) and 3.4 ms (23 %) at one thread, and Z adds to U in every round of all four columns. Against F1, U alone takes 2.0 to 2.5 ms (14 to 18 %) off the step at one thread, U and Z 3.0 to 4.4 ms (21 to 31 %).
- **Against written text, (F1+Lv+U) − (F1+S+T+G): U is faster, by 1.9 ms (14 %) for C4 and 1.2 ms (9 %) for C5 at one thread, every round**, and within the spread at four threads. The plan expected the hot path's code "nearly the same"; it is, where T reaches, but T reaches 5 of C4's 47 products a step and 7 of C5's 23 (slice 2, section 2, item 1), and U the leaf of every product (section 6). Deriving the code at expansion loses nothing that the rounds show.
- **Against the natives, (F1+Lv+U) − (F1+Lv+N): N is faster, by 7.2 ms for C4 and 5.7 ms for C5 at one thread (U's step is 2.6 and 2.0 times N's), every round**; U with Z is still 5.7 and 4.8 ms slower than N. N replaces the product by one Java loop over `double[]`s; U keeps the library's recursion, its leaf and its interface calls, and unboxes inside them.
- **U's parts, each on the one before, at one thread**: the arithmetic (a) 1.0 ms (7 %) of C4's step and 0.6 ms (4 %) of C5's, every round; the cells (c) 0.7 and 0.6 ms (5 %), every round; the reads and writes (r) 1.1 ms (9 %) for C4, every round, and 0.6 ms (5 %) for C5, mixed. Unlike slice 2's G on written text, the arithmetic rule gains alone: the generic operators at `RR64` are dispatching functions that C2 does not inline (section 7).
- **The counters in int slots without their operators (rule i) make the step slower, by 3.5 ms (30 %) and 2.9 ms (24 %) at one thread, every one of three rounds**: each read of a counter from its slot makes a box that C2 does not remove (sections 5 and 6). With Z, whose code already does the counters' arithmetic in ints, i is within the spread for C4 (+0.97, mixed) and 0.5 ms faster for C5 (every round).
- **U on every class of the library at `RR64` (table all) adds nothing that the rounds show at one thread** (−0.04 and −0.08 ms, mixed); at four threads 1.1 and 1.3 ms (C4 every round, C5 mixed).
- **U's arithmetic and cells need no specialised store**: on F1's store, without the layout, they take 1.9 ms (13 %) off C4's step and 0.8 ms (6 %) off C5's at one thread, every one of three rounds; the reads (r) read only a specialised array.
- **On F0**, U's own gain, (F0+Lv+U) − (F0+Lv), is 5.4 ms (21 %) and 3.6 ms (21 %) at one thread, every one of three rounds, against F1's 2.6 and 2.4 ms: larger in ms, about the same share. F0's rounds ran at loads of 7 to 32 (section 8), so their figures are rougher than F1's; on F0 the product reaches its `k = 1` branches, which U rewrites alike.
- **The anchors keep slice 3's and slice 2's readings**: L and S on F1 within the spread at one thread; the layout against W1's store 0.5 ms faster for C4 at one thread (every round) and within the spread elsewhere but for C5 at four threads; slice 2's option 1.0 ms (7 %) at one thread, every round; slice 3's N 9.8 ms (68 %) and 7.8 ms (55 %).
- **Rule p, added after the recordings** (section 11): the boxes that U made and opened apart, which C2 left, removed by the pass. In three rounds of its own it takes 1.0 and 1.4 ms (9 and 12 %) more off the step under U at one thread, every round; U, Z and p take 3.9 and 4.4 ms (28 and 33 %) off the layout's step and 4.5 and 4.0 ms (33 and 30 %) off F1's, and N stays faster by 4.8 and 3.5 ms.

## 2. How the design changed, and why

Slices 2 and 3 found four things that bear on the plan's section 6; each changed a part of U before it was built.

1. **"`getD` and `putD` where the receiver's class is known in the method" reaches no read that matters.** In the expanded leaf at `RR64` every read is `invokeinterface Matrix⟦RR64,r,c⟧.get(ZZ32, ZZ32)` on `self`, `other` or `res`, fields typed by the trait (`javap` of `FortressLibrary$=fn@3152…⟦FRR64,b0,b1,16,16,16⟧`, slice 3's `expanded.jar`); the receiver's class is known only inside `__DefaultMatrix⟦RR64,r,c⟧.get` itself (`invokevirtual PrimitiveArray⟦RR64,n⟧.get`, its field `mem`), where the value leaves the method as a box by `areturn`. And slices 2 and 3 found that no product of either program has two `__DefaultMatrix` operands (slice 3, section 3, item 1; slice 2, section 2, item 1). **Changed:** rule r tests the receiver at the call, as slice 3 widened N: a `__DefaultMatrix` over a specialised array is read in its `double[]` at `i c + j`, a `TransposedMatrix` of one at `j r + i` (the strides exchanged), any other receiver (the programs' views) keeps the call. Unlike N, the views are not gathered: a read through a view stays a call that returns a box, so the reach of r is counted (section 6).
2. **C2 already removes the boxes that stay inside one compiled method** (slice 2, fact 2: G on text written at `RR64` removed nothing more). **Changed:** the pass removes only a box made and opened at once (`FRR64.make` then `getValue`, casts between); a box made and opened further apart inside the method is left to C2's escape analysis. What the pass must do is make the arithmetic reachable to C2 at all: at `T := RR64` the library's `+` and juxtaposition are a static call of the generic dispatching function `FortressLibrary⚙$=+⟦FRR64⟧✉….the_function(AdditiveGroup⟦RR64⟧, RR64)`, an `instanceof` chain over the number types and the array traits that ends in the call of `RR64`'s own operator (`javap` of the expanded classes: 374 bytes for juxtaposition, its `RR64` arm's call at offset 80; 783 bytes for `+`, at offset 306), longer than the 325 bytes of HotSpot's `FreqInlineSize` on this JDK (`java -XX:+PrintFlagsFinal`), so C2 calls it and the box that it returns is made (section 7 shows it); the plan's "reached through the interface of `MultiplicativeRing⟦RR64⟧` or of the object itself" is not the form that the code generator writes. Rule a matches that call.
3. **The sum written to a mutable cell keeps a box per write** (slice 2, section 2, item 3, and its M): in the expanded leaf `s`, `p`, `q` and `r` are `MutableFValue` cells, whose field is `volatile` (`compiler/runtimeValues/MutableFValue.java:19`). **Changed:** "removes each pair of a box made and opened inside the method" is read to include a box written to a cell that the method makes and that never leaves it: rule c puts such a cell of `RR64` in a double slot (and one of another type, but `ZZ32`, in an object slot), and rule i puts one of `ZZ32` (the counters) in an int slot. c and i are measured apart from a, as slice 2 measured M apart from G.
4. **N's gain needs the whole product in Java; a pass keeps the product in the library's Fortress.** Nothing changed for this; it is why the comparison with N (section 1) is set beside the parts of U, not only U whole.

Two variants were added that the plan does not list: U with its classes widened to every class of `FortressLibrary` expanded with `RR64` among its arguments (`LvUall`, the plan's "reach" in time as well as in boxes), and U's rules a and c on the floor's store without the layout (`Uac`, whether U needs L).

## 3. What was built

### The mechanism: the team's optimizer first, then ASM

The plan's step 3 asks to try the team's `compiler/asmbytecodeoptimizer/` on one class's bytes first. `TeamOptHarness.java` (beside this report, compiled into a scratch folder against the tree's build) runs its steps in the order of `ByteCodeOptimizer.optimize` on the expanded leaf at `RR64` (`FortressLibrary$=fn@3152…⟦FRR64,b0,b1,16,16,16⟧`, from slice 3's `expanded.jar`):

    step AddString: ran
    step CalculateLabels: ran
    ClassFormatError:java.io.FileNotFoundException: default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar (No such file or directory)
    step Inlining: java.lang.NullPointerException: Cannot read the array length because "<local4>" is null
    step AbstractInterpretation: java.lang.RuntimeException: pushStack: i = VarInsn:ALOAD opcode = 25 index = 95 newIndex = 0 variable = 9 causes stack overflow
    step DefUseChains: ran
    method apply(…): insns 369 -> 369; values 103, boxed 0, boxed not needed 0; removeUnusedBoxedValues false
    toAsm: java.lang.IllegalArgumentException: Error at instruction 318: Expected an object reference, but found . apply(…)

`Inlining` reads the compiler's prelude jars by a relative path (`Inlining.java:308`, `:310`) and inlines only `fortress/CompilerBuiltin` and `fortress/CompilerLibrary` calls (`Inlining.java:39-45`), none of which the one library's code makes; the abstract interpretation's stack model overflows on the leaf (`AbstractInterpretationContext.java:153`); `DefUseChains.optimize` only marks values, its removal being commented out (`DefUseChains.java:57`, `// changed = removeUnusedBoxedValues(bcmv);`), and called by reflection it removes nothing, since no value was marked boxed; writing the class back through ASM's `CheckClassAdapter` fails. So it does not run on today's class files, after about 20 minutes rather than the half day the plan allows, and **U is written with ASM's tree and analysis jars** (`asm-tree-9.10.1.jar`, `asm-analysis-9.10.1.jar`, on the class path).

### U (`loader-unbox.patch`: `runtimeSystem/RR64Unboxer.java`, 665 lines, 556 of code, 89 of them rule p's, and its call in slice 3's hook)

`RR64Specialiser.afterExpansion` (slice 3's hook in `InstantiatingClassloader.readAndExpandGenericThing`) hands each expanded class, after the layout and N, to `RR64Unboxer.afterExpansion`, which rewrites it with ASM's tree API before `defineClass` when `-Dfortress.ubH.u=<letters>` is given (empty: off). Within each method of a class of its table, the letters' rules, in this order:

- **c and i, the cells.** A local is a cell if its store follows `new MutableFValue; dup; invokespecial <init>` (or `MutableFValue.make`); ASM's `SourceInterpreter` gives each `aload` of the local the stores that reach it. A cell is converted only if every `aload` that it reaches is reached by it alone and is followed at once by `getValue`, or by `swap; setValue` (the code generator's form of a write). Its kind is the cast after its reads: `RR64` a double slot (c), `ZZ32` an int slot (i), anything else an object slot (c). The new slot is set to zero at the method's entry (the verifier of class files of version 50 infers types and needs it set on every path), a read becomes a load and a box (`FRR64.make`), a write an unbox and a store. A cell handed to a closure, a task or a transaction is not touched.
- **r, the reads and writes of a matrix.** At `invokeinterface Matrix⟦RR64,r,c⟧.get(ZZ32, ZZ32)` with numeric `r` and `c` (read from the interface's name), the indices are opened into int locals and the receiver tested: an `RR64Unboxer$Dense` (a `__DefaultMatrix` at `RR64`, which answers the `double[]` of its specialised store, or null) is read at `i c + j`; an `RR64Unboxer$DenseT` (a `TransposedMatrix` at `RR64`, which answers its inner matrix's) at `j r + i`; any other receiver, or a null array, keeps the call with the indices boxed again. The value is then boxed once (`FRR64.make`), for the next rule to open. A `put((i, j), v)` whose pair comes straight from `ConcreteTuple.make` is rewritten alike for a `Dense` receiver, the pair not made on that path. The element access is the layout's own: `RR64Specialiser.getV`/`putV` (volatile, the transaction asked) under Lv.
- **a, the arithmetic.** A static call of `the_function` of `FortressLibrary⚙$=+⟦RR64⟧✉…`, `-⟦RR64⟧✉…` or `juxtaposition⟦RR64⟧✉…` returning `RR64` becomes: both operands cast to `FRR64` and opened, `simpleDoubleArith.doubleAdd`, `doubleSub`, `doubleMul` (or `doubleNeg` for unary `-`), the helpers that `RR64`'s own declarations bind (`Library/FortressLibrary.fss:456-467` on F1), then `FRR64.make`. The operands keep their order; the helpers are the boxed path's own, so no value moves.
- **The pairs.** `FRR64.make` (or `FZZ32.make`) followed at once, casts to the same class aside, by `getValue` is removed.

Its table (`fortress.ubH.table=mul`, the plan's): the closures of `Matrix`'s `mul` at `T := RR64` (a class with the fields `res` and `other` of a `Matrix` type: on F1 the leaf, `mma` and `mm`, `fn@3152`, `fn@3170`, `fn@3198`), `mul`'s own class, the `Matrix` springboard, `__DefaultMatrix` and `__DefaultVector` at `T := RR64`. With `fortress.ubH.table=all`, every class of `FortressLibrary` expanded with `RR64` among its arguments. Nothing crosses a method unboxed: every descriptor keeps `FRR64`.

In a run of each driver (`run.sh steps <prog> 1 20 … LvUlog`), the pass rewrote 27 classes of C5's and 34 of C4's, in C5 / C4: 7 / 9 leaves' cells (one `RR64` cell each, the sum `s`; no other cell is the method's own), 76 / 97 reads, 21 / 27 writes, 49 / 63 arithmetic calls, 42 / 54 pairs (`[ubH] rewrites: cells D 7; cells I 0; cells A 0; gets 76; puts 21; arith 49; pairs 42`). With table all it rewrote 47 and 53 classes: also the element-wise closures of arrays and matrices (`fn@2805` to `fn@2815`, `fn@3140` to `fn@3146` on F1), `SumReduction⟦RR64⟧` and `TransposedMatrix`'s own `get` and `put`, for 9 / 8 more reads, 5 / 5 more writes and 15 / 14 more arithmetic calls.

The leaf's line `if acc then s := res.get(p,q) + s end` after the pass under Lv (`javap -c` of `FortressLibrary$=fn@3152…⟦FRR64,b0,b1,16,16,16⟧` from `-Dfortress.bytecodes.expanded.directory`, C5's run; owners shortened): the read's three paths, then the sum in doubles:

    425: instanceof      RR64Unboxer$Dense
    436: invokeinterface RR64Unboxer$Dense.rr64$d:()[D
    453: invokestatic    RR64Specialiser.getV:([DI)D          // a __DefaultMatrix: element i c + j
    462: instanceof      RR64Unboxer$DenseT
    473: invokeinterface RR64Unboxer$DenseT.rr64$dT:()[D
    490: invokestatic    RR64Specialiser.getV:([DI)D          // a TransposedMatrix of one: element j r + i
    509: invokeinterface FortressLibrary$=Matrix⟦FRR64,16,16⟧.get:(FZZ32;FZZ32;)FRR64   // a view: the call
    514: invokevirtual   FRR64.getValue:()D
    517: invokestatic    FRR64.make:(D)FRR64
    …
    547: invokestatic    simpleDoubleArith.doubleAdd:(DD)D
    550: dstore          14                                    // s, in a double slot (rule c)

### Z (`lib-Z`: slice 2's FortressLibrary jar, unchanged)

The plan's "Z from slice 2, unchanged": slice 2's tree holds the one library compiled with Z alone (`fortress.FortressLibrary.jar` of `/home/user/fortress-ub2/tmp/ub2/lib-Z`, the only jar that differs from slice 2's floor library). It was copied over this tree's floor library as `lib-Z`, and laid over the programs' caches (`run.sh overlay <prog> Z`). The jars of the two trees differ only in the source path that each class names (compared entry by entry in Python: 2539 entries, the 1021 that differ hold `fortress-ub2` and `fortress-ub3` respectively).

### Slice 2's text and generator (`STG`), run in slice 2's tree

F1+S+T+G is slice 2's `lib-STG` and `shadow-STG`, timed through slice 2's `run.sh` in `/home/user/fortress-ub2` (the same floor patches on the same commit: `diff` of the two trees' `git diff` prints nothing), in the same rounds as the rest.

## 4. The values

Every variant was checked before it was timed (`checks.sh <tree> <variant>...`, the loop of `run.sh check` and `run.sh storecheck`):

- **The quick checks, compiled, 7 of 7**, for each of the twelve variants of this slice's shadow on F1 (Lv, LvN, LvUa, LvUac, LvU, LvUi, LvUZ, LvUiZ, LvUall, Uac, LvUp, LvUZp) and F0+Lv+U, both programs, at one and four threads: each `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, rc=0. Lv, LvN, LvUa and LvUac were checked with the shadow before r's indices became ints (decision 8), LvU, LvUi, LvUZ, LvUiZ, LvUall and Uac before rule p was added, and LvUp and LvUZp with the shadow as committed; neither change touches the code of a variant checked before it. F1, F1+S, F0 and F0+Lv are slice 3's runs on the same trees and libraries, F1+S+T+G slice 2's (each report's section 4).
- **Their lines are the floor's, byte for byte**, the times cut: every check line of every variant, the differences from the goldens included (`batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 : diff 4.440892098500626E-16 PASS` in C4's), is the line of the floor's own run at the same threads (`diff` with the `machine:`, `variant`, `[ub…]` and `total` lines and the `(… ms)` cut, against slice 3's `run-<prog>-base-t<n>.txt`): no difference in 48 pairs on F1, nor in 4 on F0.
- **Every timed run** printed the goldens' losses at steps 1 and 2, 3.365966947584851 and 3.4242727838717717, and ended rc=0: 228 runs of F1's five rounds, 84 of rule p's three, 35 of F0's (`table.py`'s last line: '0 not at the goldens or not rc=0'); the 36th of F0's is the run stopped while it waited (section 8), which has no step.
- **`unboxed-store/StoreCheck.fss`** compiled and ran under every variant of the shadow: `compile rc=0 VERDICT: 0 FAIL -- ALL PASS rc=0`. Under walk it is slice 3's run on F1's files, which U does not change.
- **The order of the additions** is kept by construction: rule a calls the helpers that the boxed path ends in, on the same operands in the same order; r reads the same element that `get` reads.


## 5. The allocation a step

One JFR recording per variant and program at one thread (`jfr-session.sh 1000 5s`: 1000 steps, recorded from 5 s; `settings=profile`, execution samples every 2 ms, allocation samples throttled at 2000/s, `jdk.ThreadAllocationStatistics` every second; each thread's first allocation sample dropped). MB a step is the worker thread's exact allocation rate over the recording times the mean step and Adam of steps 300 on, split by the sampled allocation's classes (`perstep.py`); "from start" is the thread's whole allocation over the run's steps, the loading of the weights included. The recordings ran from 04:42 to 05:01 UTC at loads of 11 to 27 (section 8): their windows are 21 to 54 s long, and the loading of the weights is 1.8 to 8.2 % of their samples (`jfr-breakdown.py`'s inclusive share; 8.2 % for N's C4 run, whose steps are the shortest), so the window figure counts a little of the loading. Bytes and shares do not depend on the load. Summaries: `jfr/<prog>-<label>.{breakdown,sites}` beside this report.

    run            steps  MB/step  box %  box MB  RR64 MB  ZZ32 MB  Bool MB tasks MB tuples MB double[] MB Object[] MB   from start
    c4 F1           1000     24.5   75.0    18.4      6.2     10.3      1.9      0.0       2.1        0.00        0.49         42.0
    c4 S            1000     29.4   82.2    24.2     14.0      8.3      1.8      0.0       1.3        0.35        0.24         51.1
    c4 Lv           1000     30.6   81.8    25.1     13.5      9.7      1.9      0.0       1.7        0.31        0.25         56.5
    c4 LvUa         1000     26.9   79.5    21.4     10.4      9.0      2.0      0.0       2.0        0.27        0.19         48.9
    c4 LvUac        1000     24.6   76.6    18.9      7.4      9.5      2.0      0.0       2.1        0.42        0.22         44.8
    c4 LvU          1000     23.5   82.4    19.3      6.1     11.2      2.0      0.0       0.5        0.35        0.21         43.4
    c4 LvUi         1000     33.7   87.3    29.4      7.2     19.8      2.4      0.0       0.8        0.34        0.20         53.2
    c4 LvUZ         1000     20.7   81.9    17.0      6.2      8.6      2.2      0.0       0.6        0.39        0.19         38.8
    c4 LvUiZ        1000     18.2   80.9    14.7      5.6      7.0      2.0      0.0       0.5        0.27        0.18         34.6
    c4 LvUall       1000     26.5   84.6    22.4      6.3     13.7      2.4      0.0       0.7        0.40        0.21         45.4
    c4 Uac          1000     24.1   74.4    17.9      3.9     11.9      2.2      0.0       2.5        0.00        0.51         37.4
    c4 STG          1000     28.6   80.8    23.1     12.6      8.7      1.8      0.0       1.7        0.34        0.20         48.9
    c4 LvN          1000      6.1   60.3     3.7      1.7      1.8      0.2      0.0       0.2        0.24        0.13         16.6
    c5 F1           1000     27.5   76.8    21.1      7.4     10.5      3.2      0.0       2.9        0.00        0.44         43.0
    c5 S            1000     36.2   82.7    30.0     15.7     10.1      4.2      0.0       2.8        0.51        0.18         57.7
    c5 Lv           1000     35.9   82.1    29.5     15.7     10.5      3.2      0.0       3.1        0.36        0.18         56.0
    c5 LvUa         1000     32.9   80.0    26.3     12.8      9.8      3.6      0.0       3.1        0.39        0.20         52.3
    c5 LvUac        1000     25.4   79.0    20.0      8.8      8.1      3.1      0.0       2.2        0.38        0.18         42.4
    c5 LvU          1000     27.6   84.1    23.2      8.4     11.1      3.7      0.0       1.2        0.33        0.17         47.4
    c5 LvUi         1000     34.5   86.9    29.9      8.7     17.3      4.0      0.0       1.2        0.34        0.17         58.0
    c5 LvUZ         1000     23.0   81.9    18.9      8.0      7.2      3.6      0.0       1.1        0.35        0.18         40.4
    c5 LvUiZ        1000     19.7   77.2    15.2      7.2      5.1      2.9      0.0       0.9        0.91        0.18         38.6
    c5 LvUall       1000     26.0   83.5    21.7      7.4     10.7      3.6      0.0       1.1        0.34        0.21         47.7
    c5 Uac          1000     23.1   73.4    17.0      3.9      9.9      3.1      0.0       2.8        0.00        0.49         39.4
    c5 STG          1000     31.8   80.9    25.7     13.4      8.8      3.6      0.0       2.5        0.35        0.22         52.0
    c5 LvN          1000      9.9   68.1     6.8      3.1      2.5      1.2      0.0       0.9        0.26        0.13         21.7

- **U takes the `RR64` boxes back to F1's level, from the layout's double**: C4 6.1 MB a step under F1+Lv+U against 13.5 under F1+Lv and 6.2 under F1; C5 8.4 against 15.7 and 7.4. Each part removes its share: a 3.1 and 2.9 MB (13.5 → 10.4, 15.7 → 12.8), c 3.0 and 4.0 MB more, r 1.3 and 0.4 MB more.
- **The `ZZ32` boxes do not fall under U** (11.2 and 11.1 MB against Lv's 9.7 and 10.5): r opens the indices at the call and boxes them again on the path that keeps the call, two boxes for each read through a view (section 6). With Z they fall to 8.6 and 7.2 MB, with Z and i to 7.0 and 5.1.
- **Rule i doubles the `ZZ32` boxes** (19.8 and 17.3 MB against U's 11.2 and 11.1): the counter's box, made once at each write and read many times out of its cell, is made at each read from the int slot (`FZZ32.make`), and C2 does not remove these boxes (inmul 10.4 MB in C4, section 6).
- **Slice 2's S+T+G keeps the layout's `RR64` boxes** (12.6 and 13.4 MB): its text reaches only the products of two library matrices; N's run allocates 6.1 and 9.9 MB a step in all.


## 6. The boxes left, by site, and the reach of the reads

`sites.py` (slice 3's, with one class added) groups the `RR64` and `ZZ32` allocation samples by their site, the first frame that is not a constructor, a `make` or a method handle's frame, and puts each site in a class: **store**, a read from a store; **arith**, the result of arithmetic (a number type's operator, the arithmetic natives); **cross**, a value crossing into a closure or a call; **generic**, a value at a generic place; **cell**, a mutable variable's cell; **inmul**, new here, the own code of the product's closures (the leaf, `mma`, `mm`), where the floor makes numerals and U makes the boxes it does not remove; **other**. MB a step (thousands of boxes a step); the shares of each type are scaled to section 5's MB a step (bytes over 24 for an `RR64`, over 16 for a `ZZ32`); no class shows generic or cell boxes in any run:

| run | RR64 store | RR64 arith | RR64 inmul | RR64 other | RR64 total | ZZ32 arith | ZZ32 cross | ZZ32 inmul | ZZ32 other | ZZ32 total |
|---|---|---|---|---|---|---|---|---|---|---|
| C4 F1 | – | 6.2 (257) | – | – | 6.2 (258) | 8.3 (518) | 0.1 (4) | 1.5 (96) | 0.4 (27) | 10.3 (644) |
| C4 Lv | 7.5 (310) | 6.0 (251) | – | – | 13.5 (562) | 7.9 (492) | 0.1 (5) | 1.3 (84) | 0.4 (26) | 9.7 (606) |
| C4 LvUa | 4.8 (199) | 1.2 (50) | 4.4 (183) | – | 10.4 (433) | 7.4 (460) | 0.1 (4) | 1.4 (88) | 0.2 (10) | 9.0 (562) |
| C4 LvUac | 4.5 (186) | 1.1 (47) | 1.7 (72) | 0.1 (4) | 7.4 (308) | 7.5 (467) | 0.1 (4) | 1.6 (97) | 0.4 (26) | 9.5 (594) |
| C4 LvU | 2.5 (103) | 1.2 (50) | 2.4 (101) | – | 6.1 (254) | 7.8 (486) | 0.1 (4) | 3.2 (199) | 0.2 (11) | 11.2 (700) |
| C4 LvUi | 2.9 (121) | 1.3 (55) | 2.9 (122) | 0.1 (2) | 7.2 (300) | 9.1 (567) | 0.1 (5) | 10.4 (649) | 0.3 (17) | 19.8 (1238) |
| C4 LvUZ | 2.4 (99) | 1.1 (47) | 2.6 (110) | – | 6.2 (258) | 3.0 (189) | 0.2 (10) | 5.2 (328) | 0.2 (11) | 8.6 (538) |
| C4 LvUiZ | 2.3 (96) | 1.1 (45) | 2.2 (92) | – | 5.6 (233) | 3.4 (213) | 0.1 (4) | 3.3 (207) | 0.2 (14) | 7.0 (438) |
| C4 LvUall | 1.8 (74) | 0.3 (14) | 2.7 (113) | 1.5 (61) | 6.3 (262) | 9.3 (581) | 0.1 (4) | 4.1 (254) | 0.3 (18) | 13.7 (856) |
| C4 Uac | – | 1.3 (54) | 2.6 (107) | – | 3.9 (162) | 9.6 (601) | 0.1 (5) | 1.7 (104) | 0.5 (33) | 11.9 (744) |
| C4 STG | 6.5 (271) | 5.1 (212) | 1.0 (41) | – | 12.6 (525) | 7.2 (452) | 0.1 (5) | 1.2 (75) | 0.2 (11) | 8.7 (544) |
| C4 LvN | 0.9 (38) | 0.8 (32) | – | – | 1.7 (71) | 1.5 (94) | 0.2 (12) | – | 0.1 (6) | 1.8 (112) |
| C5 F1 | – | 7.2 (299) | – | 0.2 (9) | 7.4 (308) | 8.8 (552) | – | 1.4 (88) | 0.2 (15) | 10.5 (656) |
| C5 Lv | 8.6 (358) | 6.9 (289) | – | 0.2 (7) | 15.7 (654) | 8.8 (547) | – | 1.3 (84) | 0.4 (25) | 10.5 (656) |
| C5 LvUa | 6.0 (250) | 2.1 (87) | 4.5 (186) | 0.2 (10) | 12.8 (533) | 8.3 (516) | – | 1.4 (85) | 0.1 (9) | 9.8 (612) |
| C5 LvUac | 5.7 (237) | 1.9 (81) | 0.9 (40) | 0.2 (10) | 8.8 (367) | 7.2 (449) | – | 0.7 (46) | 0.1 (8) | 8.1 (506) |
| C5 LvU | 2.7 (113) | 1.7 (71) | 3.9 (161) | 0.1 (5) | 8.4 (350) | 8.1 (504) | – | 2.9 (179) | 0.1 (10) | 11.1 (694) |
| C5 LvUi | 2.8 (117) | 1.9 (78) | 3.9 (162) | 0.1 (6) | 8.7 (362) | 8.0 (497) | – | 9.1 (569) | 0.2 (13) | 17.3 (1081) |
| C5 LvUZ | 2.5 (102) | 1.8 (76) | 3.6 (150) | 0.1 (5) | 8.0 (333) | 3.0 (185) | – | 4.1 (255) | 0.1 (7) | 7.2 (450) |
| C5 LvUiZ | 2.7 (113) | 1.4 (57) | 2.9 (123) | 0.2 (7) | 7.2 (300) | 3.3 (204) | – | 1.7 (108) | 0.1 (6) | 5.1 (319) |
| C5 LvUall | 1.8 (73) | 0.9 (38) | 3.4 (142) | 1.3 (55) | 7.4 (308) | 7.6 (475) | – | 2.7 (166) | 0.4 (25) | 10.7 (669) |
| C5 Uac | – | 1.8 (74) | 1.9 (80) | 0.2 (8) | 3.9 (162) | 8.2 (513) | – | 1.3 (79) | 0.4 (25) | 9.9 (619) |
| C5 STG | 6.8 (282) | 5.5 (229) | 1.0 (40) | 0.2 (8) | 13.4 (558) | 7.3 (454) | – | 1.2 (72) | 0.4 (23) | 8.8 (550) |
| C5 LvN | 1.6 (68) | 1.4 (59) | – | 0.1 (2) | 3.1 (129) | 2.3 (142) | 0.1 (8) | – | 0.1 (6) | 2.5 (156) |

- **Under the floor and the layout every `RR64` box is a read or an arithmetic result** (Lv: 7.5 MB of reads, 6.0 of arithmetic, C4), as slice 3 found. **U's rule a removes the arithmetic's** (6.0 → 1.2 MB in C4, 6.9 → 2.1 in C5; what stays is arithmetic outside the table's classes: the generic juxtaposition, `+`, `-` and `MAX` at `RR64` called from other library code, and `doubleDiv`). **c and r remove most reads** (7.5 → 2.5 MB in C4, 8.6 → 2.7 in C5): the reads that stay are made by `PrimitiveArray⟦RR64,4192⟧.get` (1.4 MB in C4: the parameters' vector, read through the programs' views and by Adam, as slice 3 found) and by `PrimitiveArray⟦RR64,256⟧.get` (0.7 MB: 16 × 16 matrices read outside the table's classes).
- **What U leaves in the product's own code (inmul, 2.4 MB in C4, 3.9 in C5) is one line**: 99.4 % of the leaf's `RR64` samples are at `FortressLibrary.fss:3161` on F1, `s := s + get(p,r) other.get(r,q)` (`jfr print` of C4's recording, the samples by the leaf's line). There the value of `s` and the first read are boxed (by the cell's read and by r's read) and opened after the second read, whose three paths (a direct read, a transposed read, a call) lie between; C2 does not remove these boxes. Rule p (section 11) removes them in the bytecode.
- **The `ZZ32` boxes U adds are r's slow path** (inmul 1.3 → 3.2 MB in C4): a read through a view keeps its call and gets its indices boxed again, two boxes a read. Rule i's are the counters (inmul 10.4 MB in C4).
- **Table all reaches the arithmetic outside the product** (`RR64` arith 1.2 → 0.3 MB in C4, 1.7 → 0.9 in C5) and some reads (2.5 → 1.8 MB), and moves the `ZZ32` boxes by about the recordings' own spread (13.7 against 11.2 MB in C4, 10.7 against 11.1 in C5); the step does not move at one thread (section 1).

**The reach of r** (`-Dfortress.ubH.log=true`: counters on each of r's paths, a run of each driver of 20 steps), reads a step:

| program | reads a step in the product's closures | a `__DefaultMatrix` over a specialised array | a `TransposedMatrix` of one | through a view's `get` (C4's `PView`, `UnheadsView`, `PlaneView`; C5's `Window`) | writes a step, all to a `__DefaultMatrix` |
|---|---|---|---|---|---|
| C4 | 496,752 | 247,920 (50 %) | 54,784 (11 %) | 194,048 (39 %) | 101,760 |
| C5 | 438,384 | 259,184 (59 %) | 56,064 (13 %) | 123,136 (28 %) | 89,472 |

    C4: [ubH] … paths: get direct 4958400; get transposed 1095680; get by the call 3880960; put direct 2035200; put by the call 0;
    C5: [ubH] … paths: get direct 5183680; get transposed 1121280; get by the call 2462720; put direct 1789440; put by the call 0;

So r reaches 61 and 72 % of the product's reads directly; the rest are the programs' views, whose elements no library code can name (slices 2 and 3, section 2 and section 3 of each). Against slice 2's T, which reaches 5 of 47 and 7 of 23 products a step, U reaches every product's leaf, and the reads of every operand that is a library matrix or its transpose.


## 7. The time's parts, and why the arithmetic rule gains

Execution samples of the worker thread, each put in one part by its leaf frame (`jfr-breakdown.py`, slice 3's rules: store holds the specialised array's helpers, box a payload's construction, mulrec the product's own closures, libclos the library's other closures, libobj its other objects' methods), then the inclusive shares of four operations (a sample counts for each on its stack); one thread, the recordings of section 5 (`parts.py`). For slice 2's S+T+G the product's closures are those of its text and of the generic product (`fn@3134|3152|3179|3278|3296|3324` in its library, whose text moves the generic product's lines).

**C4**: % of the worker's execution samples, one thread

| part | F1 | S | Lv | LvUa | LvUac | LvU | LvUi | LvUZ | LvUiZ | LvUall | Uac | STG | LvN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lookup | 1.8 | 1.8 | 1.8 | 1.6 | 1.9 | 2.6 | 1.5 | 2.9 | 2.7 | 2.4 | 1.8 | 2.0 | 4.0 |
| stm | 1.0 | 1.5 | 0.1 | 0.1 | 0.1 | 0.7 | 0.1 | 0.2 | 0.0 | 0.1 | 0.8 | 2.5 | 0.1 |
| store | 27.7 | 8.0 | 16.4 | 16.7 | 15.5 | 15.2 | 18.4 | 15.0 | 14.9 | 17.1 | 30.0 | 7.5 | 3.4 |
| box | 16.4 | 28.6 | 28.5 | 27.8 | 29.3 | 29.6 | 34.5 | 27.5 | 28.5 | 30.2 | 16.6 | 23.6 | 32.1 |
| types | 2.9 | 2.8 | 2.7 | 2.4 | 2.4 | 2.9 | 2.4 | 2.3 | 3.2 | 2.8 | 2.3 | 2.6 | 5.7 |
| forkjoin | 0.8 | 0.6 | 0.8 | 0.7 | 0.9 | 0.8 | 0.6 | 1.1 | 0.9 | 1.2 | 0.9 | 0.6 | 1.0 |
| numbers | 2.6 | 1.3 | 1.7 | 1.5 | 1.3 | 1.1 | 1.1 | 3.1 | 3.4 | 2.2 | 1.6 | 1.1 | 1.9 |
| mulrec | 16.4 | 17.1 | 18.0 | 20.2 | 17.8 | 17.5 | 19.3 | 19.3 | 17.6 | 18.7 | 14.2 | 18.9 | 0.0 |
| nops | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3.8 |
| libclos | 8.1 | 5.8 | 5.6 | 6.3 | 5.7 | 5.8 | 6.3 | 7.5 | 7.4 | 5.8 | 8.4 | 6.4 | 12.6 |
| libobj | 9.0 | 18.8 | 9.1 | 10.1 | 10.9 | 6.6 | 4.7 | 6.4 | 5.3 | 7.0 | 11.3 | 19.8 | 8.2 |
| program | 1.5 | 1.4 | 2.0 | 1.4 | 2.2 | 2.8 | 2.7 | 2.6 | 3.2 | 1.9 | 1.8 | 1.5 | 3.0 |
| jdk | 8.6 | 9.0 | 9.0 | 7.6 | 8.4 | 10.9 | 5.7 | 9.6 | 9.8 | 8.0 | 7.5 | 9.9 | 19.5 |
| other | 3.3 | 3.2 | 4.4 | 3.7 | 3.6 | 3.3 | 2.6 | 2.4 | 3.0 | 2.7 | 3.0 | 3.5 | 4.6 |
| product, inclusive | 54.6 | 58.5 | 59.2 | 59.3 | 57.2 | 52.5 | 62.4 | 50.2 | 48.6 | 57.4 | 57.7 | 55.9 | 7.0 |
| Adam, inclusive | 10.3 | 10.8 | 9.9 | 11.3 | 11.3 | 11.7 | 10.5 | 13.5 | 14.3 | 10.9 | 10.8 | 11.0 | 25.6 |
| row lift, inclusive | 9.6 | 8.7 | 9.1 | 9.5 | 9.0 | 10.0 | 8.7 | 10.9 | 11.2 | 9.6 | 9.1 | 9.9 | 20.2 |
| subarray, inclusive | 7.7 | 6.2 | 7.2 | 7.6 | 7.1 | 8.2 | 7.1 | 8.8 | 9.4 | 8.0 | 7.1 | 7.7 | 16.8 |
| loader, inclusive | 3.9 | 5.1 | 4.6 | 2.8 | 3.5 | 4.8 | 1.9 | 2.7 | 3.2 | 2.3 | 2.0 | 3.0 | 8.2 |

**C5**: % of the worker's execution samples, one thread

| part | F1 | S | Lv | LvUa | LvUac | LvU | LvUi | LvUZ | LvUiZ | LvUall | Uac | STG | LvN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lookup | 1.8 | 1.6 | 1.5 | 2.1 | 1.8 | 2.0 | 1.4 | 2.1 | 2.0 | 1.9 | 1.6 | 2.2 | 3.4 |
| stm | 0.2 | 3.1 | 0.3 | 0.4 | 0.4 | 0.5 | 0.6 | 0.6 | 0.5 | 0.6 | 0.2 | 3.1 | 0.6 |
| store | 23.0 | 21.0 | 15.0 | 13.5 | 9.4 | 15.8 | 17.2 | 13.0 | 14.1 | 16.0 | 21.4 | 19.8 | 1.7 |
| box | 24.5 | 28.8 | 34.4 | 30.8 | 34.1 | 37.5 | 39.7 | 35.6 | 35.5 | 33.4 | 25.2 | 27.8 | 45.1 |
| types | 2.2 | 2.1 | 2.2 | 2.3 | 2.3 | 2.3 | 2.1 | 2.9 | 2.3 | 1.9 | 2.1 | 1.8 | 3.7 |
| forkjoin | 0.7 | 0.5 | 0.7 | 0.7 | 1.0 | 0.8 | 0.6 | 0.8 | 0.9 | 0.7 | 0.7 | 0.8 | 1.0 |
| numbers | 1.2 | 5.3 | 1.0 | 1.2 | 1.5 | 1.5 | 1.7 | 3.5 | 3.1 | 1.8 | 1.5 | 1.1 | 2.2 |
| mulrec | 16.5 | 12.9 | 17.4 | 17.5 | 19.7 | 13.4 | 13.8 | 13.9 | 12.6 | 13.0 | 15.0 | 17.1 | 0.0 |
| nops | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 2.5 |
| libclos | 9.8 | 5.8 | 6.2 | 6.2 | 6.8 | 7.2 | 6.0 | 7.3 | 8.2 | 6.8 | 9.2 | 6.2 | 12.7 |
| libobj | 8.1 | 6.7 | 8.3 | 11.5 | 8.6 | 4.5 | 5.1 | 5.3 | 6.6 | 11.0 | 10.5 | 3.6 | 6.0 |
| program | 2.0 | 1.8 | 2.5 | 2.3 | 2.9 | 3.0 | 3.9 | 3.0 | 3.3 | 2.4 | 2.4 | 1.8 | 3.4 |
| jdk | 6.9 | 6.6 | 6.3 | 7.4 | 8.0 | 8.4 | 5.7 | 8.7 | 7.4 | 7.3 | 7.0 | 9.4 | 12.4 |
| other | 3.1 | 3.7 | 4.3 | 4.1 | 3.5 | 3.1 | 2.3 | 3.5 | 3.6 | 3.1 | 3.2 | 5.4 | 5.4 |
| product, inclusive | 49.9 | 50.8 | 53.6 | 49.6 | 44.3 | 44.9 | 54.3 | 40.6 | 40.5 | 47.1 | 48.2 | 45.0 | 3.7 |
| Adam, inclusive | 14.4 | 13.7 | 12.7 | 13.3 | 15.1 | 14.5 | 12.3 | 15.8 | 16.6 | 13.9 | 15.0 | 14.6 | 25.6 |
| row lift, inclusive | 5.7 | 6.2 | 5.5 | 6.4 | 7.0 | 6.5 | 6.2 | 7.7 | 8.3 | 6.6 | 6.1 | 6.9 | 12.2 |
| subarray, inclusive | 3.5 | 3.7 | 2.9 | 3.5 | 3.7 | 3.4 | 3.3 | 4.1 | 4.0 | 3.5 | 3.4 | 4.1 | 5.8 |
| loader, inclusive | 2.6 | 2.1 | 1.8 | 3.4 | 2.4 | 2.7 | 2.6 | 3.0 | 2.8 | 3.9 | 3.9 | 3.6 | 5.1 |

- **The box part does not fall under U** (C4 28.5 % under Lv, 29.6 % under U; C5 34.4 and 37.5 %): U removes about half of the step's `RR64` boxes (section 5), but the step is shorter by as much, and the boxes left (the `ZZ32` indices, the reads through views, the line of section 6) keep their share. The store part stays at 15 %: r reads the specialised array through the layout's own volatile access (`RR64Specialiser.getV`).
- **The product's inclusive share falls a little under U** (C4 59.2 → 52.5 %, C5 53.6 → 44.9 %) and further with Z (50.2 and 40.6 %); against N (7.0 and 3.7 %), the product stays the largest part of the step.
- **Why rule a gains alone, where slice 2's G did not.** At `T := RR64` the generic `+` and juxtaposition are `the_function` of `FortressLibrary⚙$=+⟦RR64⟧✉…` (783 bytes of bytecode) and `…juxtaposition⟦RR64⟧✉…` (374 bytes): an `instanceof` chain over the number types and the array traits that ends in `RR64`'s own operator (`javap` of the expanded classes; `RR64`'s arm calls at offsets 306 and 80). HotSpot inlines a hot callee of at most `FreqInlineSize` bytes, 325 on this JDK (`java -XX:+PrintFlagsFinal -version`: `intx FreqInlineSize = 325`), and C2 refuses both (`-XX:+PrintInlining`, a run of C4's driver under Lv, 150 steps):

      @ 8   fortress.FortressLibrary⚙$\=juxtaposition⟦com\|sun\|fortress\|compiler\|runtimeValues\|FRR64⟧✉$\=✚Arrow⟦Tuple⟦fortress\|FortressLibrary\%MultiplicativeRing⟦T⟧,T⟧,T⟧::the_function (374 bytes)   failed to inline: callee is too large
      @ 192   fortress.FortressLibrary⚙$\=+⟦com\|sun\|fortress\|compiler\|runtimeValues\|FRR64⟧✉$\=✚Arrow⟦Tuple⟦fortress\|FortressLibrary\%AdditiveGroup⟦T⟧,T⟧,T⟧::the_function (783 bytes)   failed to inline: callee is too large

  so each result is a box made in a call that C2 does not see into. The same run under U has 60 such refusals against Lv's 170, none of them inside a compile of the leaf (44 under Lv; counted by the compile that each refusal's lines follow, which concurrent compiles can interleave). Slice 2's text at `RR64` called `RR64`'s operators through the component's small static wrappers, which C2 inlines; that is why G found nothing to remove there and rule a finds 1.0 and 0.6 ms here.

## 8. How it was run, the machine, the loads, the limits

### The trees

Slice 3's two worktrees, as slice 3 left them (its section 8): `/home/user/fortress-ub3` (F1: the four wall fixes, `naive-costs/a-opened-size-table.patch`, `naive-costs/b-arm-in-line.patch`, `microgpt-compiled/matrix-leaf.patch` at grain 16; built, its one library compiled with its own code generator) and `/home/user/fortress-ub3-f0` (F0), both at `21e272587a` with the floors' patches uncommitted. This slice's branch `probe-unboxing-sliceH-2026-12-12` was cut in `/home/user/fortress-ub3` from slice 3's head `d4c60f1eb0` (on `main`). Slice 2's F1 tree `/home/user/fortress-ub2` (the same floor patches: `diff <(git -C fortress-ub2 diff) <(git -C fortress-ub3 diff)` prints nothing) serves its `lib-STG`, `shadow-STG` and `lib-Z`. No new worktree; no build of either tree.

### The variants and the runs

`run.sh` beside this report is slice 3's, working in slice 3's folder `<tree>/tmp/ub3` (its library copies and laid-out programs), writing under `<tree>/tmp/ub3/outH`, with this slice's variants (its header). A variant is a library copy, the class-path shadow `shadow-LH` (slice 3's `loader-layout.patch` and `loader-ops.patch`, and `loader-unbox.patch`) and JVM flags:

    H=explorations/perf-probes/unboxing-sliceH; S3=explorations/perf-probes/unboxing-slice3; U=/home/user/fortress-ub3; B=/home/user/fortress-ub2
    $H/run.sh $U shadow LH $S3/loader-layout.patch $S3/loader-ops.patch loader-unbox.patch     # and in /home/user/fortress-ub3-f0
    cp -a $U/tmp/ub3/lib-base $U/tmp/ub3/lib-Z; cp $B/tmp/ub2/lib-Z/bytecode_cache/fortress.FortressLibrary.jar $U/tmp/ub3/lib-Z/bytecode_cache/
    $H/run.sh $U overlay c4 Z; $H/run.sh $U overlay c5 Z
    $H/checks.sh $U LvU LvUa LvUac LvUi LvUZ LvUiZ Lv LvN LvUall Uac; $H/checks.sh /home/user/fortress-ub3-f0 LvU     # section 4
    $H/session.sh 3 300 <out> '1 4' F1=$U:base S=$U:S Lv=$U:Lv LvUa=$U:LvUa LvUac=$U:LvUac LvU=$U:LvU LvUi=$U:LvUi \
        LvUZ=$U:LvUZ LvUiZ=$U:LvUiZ LvUall=$U:LvUall Uac=$U:Uac STG=$B:STG LvN=$U:LvN                    # rounds 1-3
    FIRST_ROUND=4 $H/session.sh 2 300 <out> '1 4' F1=$U:base S=$U:S Lv=$U:Lv LvUa=$U:LvUa LvUac=$U:LvUac \
        LvU=$U:LvU LvUZ=$U:LvUZ STG=$B:STG LvN=$U:LvN                                                     # rounds 4-5
    $H/session.sh 3 300 <out-f0> '1 4' F0=<F0>:base F0Lv=<F0>:Lv F0LvU=<F0>:LvU                          # F0
    $H/summary.py <out> 100; $H/table.py <out> 100 min                                                    # section 1
    $H/jfr-session.sh 1000 5s <jfr> F1=$U:base ... LvN=$U:LvN                                             # one recording each
    $H/perstep.py <jfr> F1 S Lv ...; $H/sites.py <jfr>/jfr-<prog>-<label>.jfr <RR64 MB> <ZZ32 MB>        # sections 5, 6
    $H/session.sh 3 300 <out-p> '1 4' F1=$U:base Lv=$U:Lv LvU=$U:LvU LvUp=$U:LvUp LvUZ=$U:LvUZ LvUZp=$U:LvUZp LvN=$U:LvN   # section 11
    $H/run.sh $U steps <prog> 1 20 reach-<prog>-LvU LvUlog                                                  # section 6, r's paths
    $H/run.sh $U steps <prog> 1 150 inl-<prog>-Lv Lv -XX:+UnlockDiagnosticVMOptions -XX:+PrintCompilation -XX:+PrintInlining   # section 7
    $H/run.sh $U steps c5 1 2 exp-c5-LvU LvU -Dfortress.bytecodes.expanded.directory=<dir>                 # the rewritten classes

`session.sh` runs a label of slice 2's tree through slice 2's `run.sh` there. Each timed run is `java $JAVA_FLAGS [flags] -cp <shadow>:<run_classpath> MainWrapper C4Steps|C5Steps` from the program's folder, at `nice -n 19`, one after another; the drivers are the speed probe's `C4Steps.fss` and `C5Steps.fss` on the unhacked programs.

### The machine

`nproc` 4, `Intel(R) Xeon(R) Processor @ 2.30GHz`, family 6, model 173, `cpu MHz` 2300.000 on all four; boot 2026-12-12 02:08:46 for every run here; JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)`; `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp"` and the environment's `_JAVA_OPTIONS` (`-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`). The same CPU lines as slices 2 and 3, another boot: no figure here is set beside theirs; F1, S, Lv, S+T+G and N were timed again in these rounds.

### The loads

The 1-minute load at the start and end of each run (each run's file gives both), with a climb batch of two agents building and running suites beside this probe at `nice` 0 and 19:

| session | UTC | load |
|---|---|---|
| F1, rounds 1 to 3 (52 runs each) | 03:00 to 03:40 | 4.2 to 9.9 |
| F1, rounds 4 and 5 (36 runs each) | 03:40 to 04:00 | 4.8 to 14.6 |
| F0, rounds 1 to 3 (12 runs each; one run of round 1 lost, below) | 04:01 to 04:42 | 7.3 to 32.0 |
| the recordings | 04:42 to 05:01 | 11.0 to 27.4 |
| rule p, rounds 1 to 3 (28 runs each), and its recordings | 05:16 to 05:39 | 3.8 to 10.1 |

Every compile and run of this probe at `nice -n 19`, one JVM at a time. The plan asks for a load under about 2; the brief accepts rough figures ("we need rough breakdown between parts"), and the pairs are taken inside a round. A first round of 46 runs (02:37 to 02:51) used r's first form (decision 8) and is set aside. In F0's round 1, the run of F0+Lv for C5 at four threads waited 22 minutes behind the batch's microGPT check (`mg-run.sh`, which slice 3's `run.sh` waits for) and was stopped; from then on `run.sh` waits only for another tree's driver (its header), and that pair has two rounds.

## 9. What the slice leaves out

- **Nothing crosses a method unboxed** (the plan's own limit): every descriptor keeps `FRR64`; a value that leaves a method, by a call, a return, a field or a closure, is a box. The boxes left (section 6) are the estimate of the rest, by boundary.
- **A table of classes, not a mark**, and only `RR64` for the arithmetic and the reads (rule i is the one rule at `ZZ32`, and it only moves a cell's value into a slot). The table names the closures of `mul` by their shape (the fields `res` and `other`), not by name; table all takes every class of `FortressLibrary` at `RR64`.
- **Reads through the programs' views keep their call and their box.** Rule r reads only the library's two layouts: a `__DefaultMatrix` over a specialised array and a `TransposedMatrix` of one. C4's `PView`, `UnheadsView` and `PlaneView` and C5's `Window` are read by their own `get`, a box each: 39 % of the reads of the product's closures in C4, 28 % in C5 (section 6). N gathers them once per product; U does not.
- **The pairs of boxes further apart than one instruction are left to C2 in the plan's U** (a, c, r): the pass removes a `make` followed at once by `getValue`; a box made and opened further apart is C2's to remove, and section 6 shows where C2 does not. Rule p (section 11) removes them, in straight code only: a box carried across a loop's back edge or out of the method keeps its `make`.
- **The store's semantics are slice 3's (W1's)**: the reads and writes of r go through the layout's own access (Lv: volatile, the transaction asked), the store takes no part in a transaction, an unwritten element reads 0.0.
- **The programs' own code**: U rewrites library classes only. Adam, the row lift and the programs' element-wise code are the programs' (their `RR64` is not a `T`), and keep their boxes.
- **Walk** runs none of this: the pass changes no file that walk reads.
- **No product forks differently**: U keeps the leaf's grain and the recursion's tasks; at four threads the arms fork as on F1.

## 10. The walls, and the stop rules

### The walls

- **The plan's wall "the expanded bytes of a closure of `mul` cannot be analysed" was not met.** ASM's `Analyzer` with its `SourceInterpreter` analysed every method of every class of the table, and of every class of `FortressLibrary` at `RR64` under table all, without frames (the logs of `LvUlog` and `LvUalllog` hold no `[ubH] no analysis` line); every rewritten class loaded and verified under the type-inferring verifier that class files of version 50 get.
- **The team's optimizer does not run on today's class files** (section 3): not a wall of the slice, since the plan names ASM as the way past it.

### The stop rules (PLAN.md, section 6, "When to stop early")

- **"Slice 3's L did not stand": does not apply.** L stands (slice 3, section 1); U runs on Lv, and `getD`'s role is r's direct read of the specialised array.
- **"A wall" (the analysis): does not fire** (above).
- **"No sign of the gain": does not fire for C4 nor for C5 at one thread; its two conditions hold for C5 at four threads alone.** (F1+Lv+U) − (F1+Lv) is −2.58, −2.40 and −2.43 ms in every one of five rounds for C4 at one and four threads and C5 at one thread; for C5 at four threads it is +0.09 ms, its range −2.25 to +2.11, within the spread. The rule's second condition, the `RR64` boxes a step not below F1's (recorded at one thread only): C4 6.1 MB under U against F1's 6.2, C5 8.4 against 7.4, so it holds for C5. The rule's reading, "the pass removes only what C2 removes", is contradicted for C5 by its one-thread pair (2.4 ms in every round) and by the boxes it removes against the layout (15.7 → 8.4 MB), so the slice went on. In rule p's own rounds (section 11) C5's four-thread pair is −2.90 ms in every round, and under p the `RR64` boxes fall below F1's in both programs (4.6 MB against 6.2 and 7.4).
- **"Slice 2 stopped at its first wall": does not apply**: slice 2 met no wall of the loader's renaming; it stopped G by its own "no sign of the gain".


## 11. Rule p: the boxes made and opened apart

Section 6 found every `RR64` box that U leaves in the product's own code at one line of the leaf, where the value of `s` and the first read are boxed, then opened after the second read's three paths: the pass removed a box only where its `make` and `getValue` were adjacent, and left the rest to C2 (decision 2), which does not remove these. Rule p (`fortress.ubH.u=acrp`, 89 lines of `RR64Unboxer.apart`) removes them in the bytecode: an `FRR64.make` whose box reaches one `getValue` through casts only, the box lying untouched at one depth of the stack on every instruction between (ASM's `SourceInterpreter`: the same source at that depth in every frame, no stack shuffle that reaches it, no jump into or out of the stretch), loses its `make`, its casts and its `getValue`, and the double stays on the stack. In C4's classes it removed 117 such pairs (`[ubH] rewrites: … pairs 54; pairs apart 117`). The values are the floor's (section 4). It was timed in three rounds of its own (05:16 to 05:37 UTC, loads 3.8 to 10.1), with F1, Lv, U, U+Z and N again:

| variant | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| F1 | 13.48 [3] | 19.59 [3] | 13.15 [3] | 17.38 [3] |
| F1 + Lv | 14.02 [3] | 17.00 [3] | 13.61 [3] | 16.45 [3] |
| F1 + Lv + U | 11.77 [3] | 15.33 [3] | 11.69 [3] | 13.55 [3] |
| **F1 + Lv + U + p** | **10.72** [3] | **14.44** [3] | **10.32** [3] | **13.45** [3] |
| F1 + Lv + U + Z | 10.39 [3] | 12.94 [3] | 10.55 [3] | 13.29 [3] |
| **F1 + Lv + U + Z + p** | **9.03** [3] | **12.74** [3] | **9.16** [3] | **12.16** [3] |
| F1 + Lv + N | 4.25 [3] | 4.85 [3] | 5.62 [3] | 6.82 [3] |

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| rule p: (Lv+U+p) − (Lv+U) | −1.03 (−8.7 %) [3; −1.62 to −0.68; all −] | −1.83 (−12.0 %) [3; mixed] | −1.36 (−11.7 %) [3; −1.91 to −0.58; all −] | −0.10 (−0.8 %) [3; mixed] |
| rule p with Z: (Lv+U+Z+p) − (Lv+U+Z) | −0.68 (−6.5 %) [3; all −] | −0.20 (−1.5 %) [3; mixed] | −1.36 (−12.9 %) [3; all −] | −0.78 (−5.9 %) [3; all −] |
| U with p: (F1+Lv+U+p) − (F1+Lv) | −3.59 (−25.6 %) [3; all −] | −2.79 (−16.4 %) [3; all −] | −2.96 (−21.7 %) [3; all −] | −3.00 (−18.2 %) [3; all −] |
| U, Z and p: (F1+Lv+U+Z+p) − (F1+Lv) | −3.90 (−27.8 %) [3; all −] | −4.37 (−25.7 %) [3; all −] | −4.44 (−32.6 %) [3; all −] | −3.59 (−21.8 %) [3; all −] |
| U, Z and p on the floor: − F1 | −4.45 (−33.0 %) [3; all −] | −7.37 (−37.6 %) [3; all −] | −3.99 (−30.3 %) [3; all −] | −5.21 (−30.0 %) [3; all −] |
| U, Z and p against the natives: − (F1+Lv+N) | +4.80 (+113.0 %) [3; all +] | +7.89 (+162.6 %) [3; all +] | +3.50 (+62.3 %) [3; all +] | +6.00 (+88.1 %) [3; all +] |
| the combination's own gain again: (F1+Lv+U) − (F1+Lv) | −1.97 (−14.0 %) [3; all −] | −2.40 (−14.1 %) [3; all −] | −2.08 (−15.3 %) [3; all −] | −2.90 (−17.6 %) [3; all −] |

- **p takes 1.0 ms (9 %) off C4's step and 1.4 ms (12 %) off C5's under U at one thread, every round, and 0.7 and 1.4 ms under U and Z.** With it, the loader's pass and Z take 3.9 and 4.4 ms (28 and 33 %) off the layout's step and 4.5 and 4.0 ms (33 and 30 %) off F1's; N is still faster, by 4.8 and 3.5 ms.
- **The allocation** (one recording each, 05:37 to 05:39 UTC, windows of 20 to 23 s, the loading 0.4 to 0.9 % of the samples): p removes every `RR64` box of the product's own code (inmul 2.4 → 0 MB a step in C4, 3.9 → 0 in C5); the `RR64` boxes a step fall to 4.6 and 4.6 MB (3.6 and 5.1 with Z), below F1's 6.2 and 7.4. What is left is reads through the views and arithmetic outside the table:

| run | RR64 store | RR64 arith | RR64 inmul | RR64 total | ZZ32 arith | ZZ32 inmul | ZZ32 total |
|---|---|---|---|---|---|---|---|
| C4 Lv+U | 2.5 (103) | 1.2 (50) | 2.4 (101) | 6.1 (254) | 7.8 (486) | 3.2 (199) | 11.2 (700) |
| C4 Lv+U+p | 3.1 (129) | 1.5 (61) | – | 4.6 (192) | 11.0 (689) | 4.1 (254) | 15.4 (962) |
| C4 Lv+U+Z+p | 2.4 (101) | 1.1 (48) | – | 3.6 (150) | 4.1 (256) | 5.3 (331) | 9.7 (606) |
| C5 Lv+U | 2.7 (113) | 1.7 (71) | 3.9 (161) | 8.4 (350) | 8.1 (504) | 2.9 (179) | 11.1 (694) |
| C5 Lv+U+p | 2.5 (105) | 2.0 (84) | – | 4.6 (192) | 9.6 (599) | 3.2 (202) | 13.0 (812) |
| C5 Lv+U+Z+p | 2.9 (120) | 2.1 (89) | – | 5.1 (212) | 3.3 (206) | 4.3 (267) | 7.7 (481) |

  The `ZZ32` boxes rise under p (15.4 and 13.0 against 11.2 and 11.1 MB, at the arithmetic's sites); one recording each, and not explained here.
- **Read with section 6**: of the boxes that U leaves to C2 within a method, C2 does not remove those that a branching read lies between (`FortressLibrary.fss:3161`); p removes them, and with them every `RR64` box of the product's own code. The plan's "removes each pair of a box made and opened inside the method" needs the pass to do this itself, which is what the team's `DefUseChains` was written for (its removal is commented out: section 3).

## Decisions

1. **r tests the receiver at the call** (section 2, item 1), as slice 3 widened N: the plan's "where the receiver's class is known in the method" holds only inside `__DefaultMatrix`'s own `get` and `put`, whose value leaves by return. Alternatives: the plan's form (no read of the product's closures reached), or gathering the views as N does (a library table cannot name them; it would also copy each view once per product, which is N's algorithm, not a rewrite of the generic code). No decision of the curator covers it.
2. **Box pairs: the adjacent ones in bytecode, the rest left to C2, in the plan's U** (section 2, item 2), since slice 2 measured that C2 removes such boxes within a compiled method. The recordings then showed where C2 does not (section 6), and **rule p was added and timed in three rounds of its own** (section 11), so both readings have a number. Alternative: a full dataflow pass that unboxes each value at its producer, also across loops (the team's `DefUseChains` design); p covers straight code only.
3. **The cells as part of U** (rule c, and i apart; section 2, item 3). The plan's U "removes each pair of a box made and opened inside the method"; a cell that the method makes and never lets out holds such boxes. Alternatives: cells left as they are (the plan's slice 2 rule for G), or one rule for all cells. Measured apart, so either reading has a number. No decision covers it.
4. **The team's optimizer tried first, then ASM** (section 3), as the plan's step 3 says; the try took about 20 minutes, since the first class failed at three of its five steps and its removal step is commented out.
5. **Z is slice 2's jar, copied, not compiled again.** The two trees' library jars differ only in the source path each class names; the copy keeps Z exactly as slice 2 measured it ("unchanged", the plan says). Alternative: compiling the one library in this tree with slice 2's `unbox.patch` (a build of about 10 minutes beside the batch).
6. **Slice 2's variant timed in slice 2's tree**, by its own `run.sh`, in the same rounds: the plan asks for F1+S+T+G "again in the same rounds"; its library and shadow are there. The two F1 trees have the same floor patches on the same commit; F1 itself is timed in this tree.
7. **Two variants beyond the plan's list**: table all (U on every class of the library expanded at `RR64`: the plan's reach, timed) and `Uac` (U without the layout: whether U needs L). Rule i and `LvUiZ` were timed in three rounds, the plan's variants and U's parts in five.
8. **The indices carried as ints in r** (section 3): r's first form kept the indices as the boxes that it found on the stack and passed them to the call on its slow path; the form timed opens them at the call and boxes them again only on the slow path, so that an index boxed just before the call is opened at once on the fast paths. A round of the first form (02:37 to 02:51 UTC, after which rule i's slowness was first seen) is set aside and not reported.
9. **Waits for the batch's timed runs, then none**: each timed run waited while the gate's `mg-run.sh` or `checker-count` ran (slice 3's `run.sh`); after one run of F0's round 1 had waited 22 minutes, `run.sh` was changed (written anew and renamed over the old file, so that the running session kept its copy) to wait only for another tree's driver, and that run was stopped (section 8). The brief accepts rough figures and names no wait for the gate.
10. **The F0 variants in a session of their own**, three rounds of F0, F0+Lv and F0+Lv+U, after F1's five: the plan builds the first variant of each probe on F0 as well; F0's figures pair only among themselves.


## Defects

None found in the tree. Every variant ran on the floors' code; the failures met were of this probe's own first form of r (decision 8). The team's bytecode optimizer, which does not run on today's class files (section 3), runs only from `bin/BytecodeOptimize`, whose tests are switched off (F-185): not a defect that a run of the tree shows.

## Points to report

The brief names none.

## For FACTS

- **On the compiled path, a pass of the class loader over the library's code expanded at `T := RR64` (U: the generic `+`, `-` and juxtaposition at `RR64` replaced by the `double` helpers that `RR64`'s own declarations bind, the method's own `RR64` cells in double slots, and the reads and writes of a `__DefaultMatrix` over a specialised array, or of a `TransposedMatrix` of one, done on its `double[]` behind a type test) takes 2.6 ms (18 %) off C4's step and 2.4 ms (17 %) off C5's at one thread against slice 3's layout alone, and 2.5 and 2.0 ms (18 and 14 %) against F1, with the quick checks' values unchanged.** Limits: a scratch patch (`loader-unbox.patch`), not in the tree; its classes are a table (the closures of `Matrix.mul`, the `Matrix` springboard, `__DefaultMatrix`, `__DefaultVector` at `RR64`); nothing crosses a method unboxed; reads through the programs' views keep their call and box (28 and 39 % of the product's reads); four threads: 2.4 ms (12 %) for C4, within the spread for C5. With slice 2's Z: 4.3 and 3.4 ms (30 and 23 %) against the layout. The choice that it guards: decision B (P-85), whether the loader can derive the unboxed form of the library's `T`-typed code without written text; it can, and the derived form is faster than slice 2's written text at `RR64` (1.9 and 1.2 ms) and slower than slice 3's whole product in Java (7.2 and 5.7 ms). Evidence: `session.sh`, `summary.py` over five rounds (all of one sign at one thread), on slice 3's F1 tree at `21e272587a` with the floors' patches, boot 2026-12-12 02:08:46, the CPU of section 8, loads 4.2 to 14.6. Detail: sections 1, 3 and 4.
- **At `T := RR64`, the library's generic `+` and juxtaposition compile to dispatching functions (`the_function` of `FortressLibrary⚙$=+⟦RR64⟧✉…`, 783 bytes, and of `…juxtaposition⟦RR64⟧✉…`, 374 bytes) above HotSpot's `FreqInlineSize` of 325 bytes on JDK 25, and C2 does not inline them ("failed to inline: callee is too large", "hot method too big"), so every result of the generic product's arithmetic is a box; replacing the calls by the `double` helpers (U's rule a) takes 1.0 and 0.6 ms (7 and 4 %) off the step at one thread and 3.1 and 2.9 MB of `RR64` boxes a step.** Limits: read with `javap` in the expanded classes and in `-XX:+PrintInlining` of one run of C4's driver; JDK 25.0.5's default flags. The choice that it guards: slice 2's fact 2 ("C2 already removes the boxes of the reads and products") holds for text written at `RR64`, whose operator calls are small static wrappers, and not for the library's generic code at `T := RR64`; a design that relies on C2 for the generic arithmetic keeps its boxes. Evidence: section 7's commands and their output. Detail: sections 2 and 7.
- **The team's bytecode optimizer (`compiler/asmbytecodeoptimizer/`) does not run on today's class files**: on the expanded leaf of `Matrix.mul` at `RR64`, its `Inlining` step reads the compiler's prelude jars by a relative path and stops with a `NullPointerException` (`Inlining.java:308-310`), its `AbstractInterpretation` throws "pushStack: … causes stack overflow" (`AbstractInterpretationContext.java:153`), `DefUseChains` marks no value boxed, its removal step is commented out (`DefUseChains.java:57`), and writing the class back through ASM's `CheckClassAdapter` fails ("Expected an object reference" at instruction 318). Limits: one class, the steps called in `ByteCodeOptimizer.optimize`'s order by `TeamOptHarness.java`; the optimizer runs only from `bin/BytecodeOptimize` and its tests are switched off (F-185). The choice that it guards: building on the team's optimizer for an unboxing pass; the plan's step 3 asked to try it first. Evidence: the harness's output in section 3. Detail: section 3.
- **Putting a mutable local's `ZZ32` cell in an int slot without unboxing the operators that read it makes microGPT's compiled step slower, by 3.5 and 2.9 ms (30 and 24 %) at one thread, and doubles the `ZZ32` boxes a step (19.8 against 11.2 MB in C4)**: each read of the counter from its slot makes a box (`FZZ32.make`) that C2 does not remove, where the cell's one box served every read. With slice 2's Z, whose code does the counters' arithmetic in ints, the same slots are within the spread for C4 and 0.5 ms faster for C5. Limits: U's rule i on the leaf's counters `p`, `q`, `r` (three rounds); C2's inlining as on this JDK. The choice that it guards: a rule that unboxes a variable without its operators moves the box and adds to it (slice 2's fact 4 found the same for Z without the cells). Evidence: sections 1, 5 and 6. Detail: section 6.
- **In microGPT's compiled step at F1, the reads of a matrix inside the library product's closures are, a step: C4 496,752 (50 % of a `__DefaultMatrix`, 11 % of a `TransposedMatrix` of one, 39 % through a program's view); C5 438,384 (59, 13, 28 %); every write is to a `__DefaultMatrix` (101,760 and 89,472).** Limits: counted by U's rule r on its three paths over 20 steps of each driver; the views are C4's `PView`, `UnheadsView`, `PlaneView` and C5's `Window`. The choice that it guards: how much of the product a design reaches that reads only the library's own layouts (61 and 72 %), and what is left to the views (decision not taken 3). Evidence: section 6's log lines. Detail: section 6.
- **Within one method of the library's code expanded at `RR64`, C2 does not remove a box made by `FRR64.make` and opened by `getValue` when a read with branches and calls lies between them (the leaf's `s := s + get(p,r) other.get(r,q)` under U, `FortressLibrary.fss:3161` on F1: 2.4 and 3.9 MB a step, 99.4 % of the leaf's `RR64` samples in C4); removing them in the bytecode (U's rule p) takes 1.0 and 1.4 ms (9 and 12 %) off the step at one thread and every `RR64` box of the product's own code.** Limits: p works on straight code only (no box across a loop's back edge); three rounds at loads 3.8 to 10.1; the `ZZ32` boxes rose under p in the one recording of each (not explained). The choice that it guards: whether an unboxing pass may leave the removal of boxes inside a method to C2 (slice 2's fact 2 says C2 removes them where the text is straight); in the library's generic product it may not. Evidence: section 6's `jfr print` grouping and section 11's rounds and recordings. Detail: sections 6 and 11.


## Draft rows

None. The probe met no gap of the tree; what it measures are scratch patches against the floors.

## Commands

- **What a pass of the loader did, per class and per path**: `-Dfortress.ubH.log=true` with `shadow-LH` prints each rewritten class with its counts (`[ubH] U acr <class>: cells D 1 gets 5 puts 1 arith 4 pairs 3`) and, at exit, the totals and r's paths (`[ubH] rewrites: …; paths: get direct …`); the line of the loader's own copy of the class holds the paths, the system loader's copy the rewrites (slice 3, section 3, item 6).
- **Whether C2 inlines a library function**: `run.sh <tree> steps <prog> 1 150 <label> <variant> -XX:+UnlockDiagnosticVMOptions -XX:+PrintCompilation -XX:+PrintInlining`, then `grep -a 'the_function (' <out>`; a refusal reads `failed to inline: callee is too large` or `hot method too big`.
- **Where in a method the boxes left are made**: `jfr print --events jdk.ObjectAllocationSample --stack-depth 5 <recording>`, the samples of `fortress.FortressLibrary$RR64` grouped by the source line of the first frame of the method (section 6 did it for the leaf).
- **The team's optimizer on one class**: `TeamOptHarness.java` beside this report, compiled into a scratch folder against the tree's build (`javac -cp "$(bin/fortress_classpath | tail -1)" -d <dir> TeamOptHarness.java`) and run as `java -cp <dir>:$(bin/fortress_classpath | tail -1) com.sun.fortress.compiler.asmbytecodeoptimizer.TeamOptHarness <class file> <key>`.
- **A variant of another tree in the same rounds**: `session.sh`'s label `<label>=/home/user/fortress-ub2:<variant>` runs through slice 2's `run.sh` in that tree.

## Rules for the skills

- **A probe's run that waits for the gate's timed runs can wait for 20 minutes or more**: slice 3's `run.sh` waits while `mg-run.sh` or `checker-count` runs, up to 30 minutes a run; a batch's microGPT check (`mg-run.sh … full`) held one run of this probe for 22 minutes (04:04 to 04:26 UTC). A probe beside a batch should say whether it waits for the gate and for how long.
- **A class expanded by the loader keeps the code generator's line-number labels**: a peephole over adjacent instructions must step over a `LabelNode` that no jump, switch or handler names, or it misses pairs that a label of a line number splits (in the leaf under U, 4 of its 13 `getValue` calls of `RR64` follow a `make` with only such a label between: `javap -c` of the expanded class).
- **`jfr-breakdown.py`'s product lines move with a variant's library text**: slice 2's S+T+G puts its own product above `Matrix`, so its generic product's closures are `fn@3278|3296|3324` and `fn@3152` is its text's `mma`; give the breakdown and `sites.py` (`INMUL`) each variant's own lines.

## Questions for the curator

Each is a decision not taken; nothing here recommends one.

1. **Decision B (P-85), where unboxed arithmetic happens: the three ways now measured on one floor in one session.** The class loader's pass over the expanded library code (U, with or without slice 2's Z), the code generator's rule on text written at `RR64` (slice 2's S+T+G), and the whole product as one Java operation (slice 3's N), against F1 and against each other (section 1). The alternatives are those of the plan's section 6: the representation chosen at expansion (U), in the source by written text (G), or by replacing operations (N, B2); or two of them together, as U on the rest of the library beside N for the product.
2. **Where the indices are unboxed** (section 1, the rule i): by the code generator for a local function's parameters and its arithmetic (slice 2's Z), with the counters' cells in int slots after it (U's i), or the counters alone (i), which this probe measures slower. The alternatives: Z and i together; Z alone; a rule that unboxes a variable only with the operators that read it.
3. **How a read through a program's view reaches the elements** (section 6: 39 % of the reads of the product's closures in C4 and 28 % in C5 go through a view's `get` and stay a call and a box): a store protocol that any `Matrix` answers (an api change of the library), the views made library matrices (model lines), the loader's pass applied to the views' own classes (they are expanded at their sizes), or the reads left boxed.
4. **Whether a rule by representation covers a method's own mutable cells** (rule c here, M in slice 2): the plan's slice 2 keeps mutable variables in their cells; this probe reads "a box made and opened inside the method" to include a cell that never leaves it, and measures it apart (section 1).
5. **Whether an unboxing pass removes the boxes inside a method itself or leaves them to C2** (section 11): the plan's U removes adjacent pairs and leaves the rest to C2; rule p removes the pairs apart in straight code and gains 9 to 12 % more; a full dataflow pass (the team's `DefUseChains` design) would also take values across loops. The alternatives differ in size and in what they ask of the loader's analysis.
6. **Where U's table lives, if U is built**: a table of library classes in the loader (this probe: the shape of `mul`'s closures and four class names), a mark that the code generator writes in the template or its translation data, or every class expanded at a number type (table all, measured here: no gain of its own at one thread).

## Files

Beside this report, in `explorations/perf-probes/unboxing-sliceH/`:

- `loader-unbox.patch`: U, `runtimeSystem/RR64Unboxer.java` and its call in `RR64Specialiser.afterExpansion`; on top of slice 3's `loader-layout.patch` and `loader-ops.patch` (`run.sh <tree> shadow LH <the three>`).
- `TeamOptHarness.java`: the team's optimizer's steps on one class (section 3).
- `run.sh` (slice 3's, with this slice's variants), `checks.sh`, `session.sh`, `jfr-session.sh`, `summary.py`, `table.py`, `perstep.py`, `sites.py`, `sitetable.py`, `parts.py`, `jfr-breakdown.py`: the runs and the tables (section 8).
- `jfr/<prog>-<label>.{breakdown,sites}`: each recording's breakdown and boxes by site.
