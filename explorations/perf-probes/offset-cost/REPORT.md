<!-- The offset-cost probe: why the library's rank-2 bounds check (`offset`) costs about 15 ns a call in microGPT's compiled step, and what cheaper checks that keep the library's error at every subscript are worth, measured on C4's and C5's step at one thread on two floors, slice 3's N and slice H's Fortress leaf with plain access and int counters (LpUZpi); probed for the curator on 2026-12-12 by a delegated worker in /home/user/fortress-offcost (branch probe-offset-cost-2026-12-12 from main at 252f8cb54e), its runs on the sized-bounds probe's built tree /home/user/fortress-ub3 (db23063daa with the floor F1's patches, uncommitted); a probe, measuring and recommending, bound by P-190. Commands: run.sh, libs.sh, checks.sh, session.sh, walk.sh, summary.py, lctree.py, lcfold.py, lcsum.py, jfralloc.py beside this file. -->

# The offset cost: why the rank-2 bounds check costs, and a check that keeps its error for less

The tree measured: `/home/user/fortress-ub3`, the sized-bounds probe's floor F1 (db23063daa and the seven patches of `perf-probes/unboxing-plan/PLAN.md`, section 2, uncommitted, built), with copies of that probe's libraries, shadow and programs (`lib-base`, `lib-O`, `lib-Z`, `shadow-LH`, `c4`, `c5`). C4 and C5 unchanged, compiled against the one library. No file of the original tree is committed; the three patches here are scratch, and each also applies to main at 252f8cb54e (`git apply --check`), whose original tree has moved 113 files since db23063daa.

## 1. The answer

1. **`offset` is not refused: C2 inlines it at every compiled subscript site** (41 of 43 calls of a rank-1 or rank-2 `offset` in C5's C2 compiles; the two others are the generic `opr[]` compiled alone, where the receiver is unknown). The cost is what the inlined check does to C2's budgets. Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes answering a `Boolean` box, and `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:884`), so one chain is five Boolean-valued calls (`<`, `NOT`, `<`, `AND`, the outer `NOT`), each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`). Inlined, one rank-2 `offset` brings 358 inlined calls into C2's tree with its test and 76 without, and two things follow:
   - **the node budget**: at C5's block product, `ArrayAlgebra.fss:61`, whose closure holds two rank-2 subscripts (43 % of all calls of `offset`), the two checks push the compile past C2's node cutoff (`NodeCountInliningCutoff`), so the rest of the closure stays as calls: the store's `get`, the product, the sum, the transaction test and the result's tuple (13 calls not inlined; 0 without the test). Its compiled code is then too big (4,568 bytes) to be inlined into its loop, where without the test (2,640 bytes) it is;
   - **the inlining depth**: a rank-2 `offset` sits six calls below its site (the index goes from two values to a tuple and back twice), so the constructors of the two `<=`'s Booleans sit 20 frames down, where C2 stops at `MaxInlineLevel`, and stay calls: two Booleans allocated a rank-2 check at every rank-2 site, none at a rank-1 site, whose `offset` sits four calls below its site.
   
   So the step allocates 19.4 MB with the check against 14.7 MB without (C5 on N; Booleans 2.76 against 0.38 MB, tuples 1.83 against 0.55, `RR64` boxes 7.58 against 5.88). The "15 ns a call" is not a cost of each call's instructions: most of it is one site's lost inlining and the escaped boxes.
2. **A cheaper check that keeps the error: L, the three `offset`s written with plain `<` tests** (`offset-plain.patch`: `if a0 < b0 then oops(...) end; if c0 < s0 then () else oops(...) end` per index, no chain, no `<=`, `NOT` or `AND`, no literal). Same error, same order of dimensions, same `IntegerOverflow` where the subtraction overflows. **It keeps all of O's gain on both floors in C5**: on N, −0.88 ms (−15.6 %) against O's −0.58 ms (−10.2 %), 7 of 7 rounds each, L − O −0.29 ms mixed; on the leaf, −1.45 ms (−20.3 %) against O's −1.27 ms (−17.8 %), 7 of 7 each, L − O +0.06 ms mixed. C2 then inlines the whole closure at line 61 (0 calls refused) and no `<=` box is cut by the depth anywhere.
3. **The general code-generator rule, C** (`codegen-cmp.patch`: every comparison `<`, `<=`, `>`, `>=`, `=` of two `ZZ32` operands compiled as the JVM's int comparison, its Boolean made from the result), keeps part of it: on the leaf the check still costs +0.58 ms under C, every round (C keeps about 55 % of O's gain); on N the check under C is inside the spread. C removes the comparisons' calls but keeps their Booleans, `AND` and `NOT`, so line 61 still meets the node cutoff.
4. **The cause also points at the Boolean factory: B** (`boolean-canon.patch`: `FBoolean.make` answers one of two Booleans made once, a runtime rule for every Boolean) makes the check's remaining cost fall inside the spread on both floors, and gains more than the check alone (C5 on N, B − N −0.73 ms, every round), since it reaches every Boolean of the step. **L and B together**: −1.27 ms (−22.6 %) on N, every round.
5. **C4 shows nothing**, as in the sized-bounds probe: O itself is inside the spread on both floors (−0.06 and −0.12 ms), so no share is defined there.
6. **O is not an upper bound.** L beat O on N (step alone −0.31 ms, 6 of 7 rounds; L and B against B without the check −0.46 ms, every round): without its test, line 61's closure is small enough to be inlined into its loop, and that larger compile meets the node cutoff in turn (27 calls refused there). The check's cost lives in C2's fixed budgets, so its measured worth moves with the size of the code around a site.

**Recommendation: L**, the library's three `offset`s with plain `<` tests: library code, P-190 not reached, the error kept at every subscript, about half a rung; it answers the review's L1-a and the array review's 8l (section 6). B is a general rule with a gain of its own beyond the check and belongs with the unboxing work (question 2). Not C for this purpose.

## 2. Why the rank-2 check costs: the evidence, by kind

### 2.1 The bytecode (read; `bytecode.txt`)

`javap -c -p` of the floor's one library (`fortress.FortressLibrary.jar`, the templates' `DefaultTraitMethods`) and of C5's `ArrayAlgebra.jar`:

- **Rank 2** (`Array2`'s `offset`, `FortressLibrary.fss:2946-2953`): 198 bytes in the template, 214 in an instance (the JIT log). It makes a tuple of its two parameters (a tuple parameter is one JVM parameter an element, F-378) and takes it apart (`e1`, `e2`), subtracts through the dispatching `-` (`intOverflowingSub` and a box), makes the literal `0` twice (`FZZ32.make(0)`), and for each index calls `"\^="` (`<=`), `"\^"` (`<`), `AND`, `"prefix NOT"`, each on boxes answering `FBoolean`, then `getValue`, `ifeq`; it ends with a new tuple. Rank 1 (`:2633-2637`): 78 bytes in the template, 86 in an instance, one chain.
- **The comparisons are library calls on boxes**: `ZZ32`'s `<` is the helper `intLT`, its `<=` is `NOT (b < self)` (`:880-884`); `NOT` and `AND` are Fortress functions on `Boolean` (`:5011`, `:5014`). Every Boolean result is made by `FBoolean.make`, which calls the library's `Boolean` class's `make` through a `MethodHandle` (`FBoolean.java:20-22`); `FZZ32.make` does the same for `ZZ32`.
- **The site** (`ArrayAlgebra.fss:61`, `fn@61`'s `apply`, the body of `for l ← seq(0#c)` in the block product): two `invokeinterface Matrix."\=_{_}"(FZZ32,FZZ32)`, `DIV`, `juxtaposition`, `+` on boxes, and the transaction test of the cell `s` before its read and write. From there the rank-2 subscript runs through `Matrix."\=_{_}"` (makes the index tuple), `ReadableArray`'s `opr[i:I]:E = get(offset(i))` (`:2393`), `Matrix`'s `offset` (takes the tuple apart) and `Array2`'s `offset` (makes it again): six calls before the check's own.

### 2.2 C2's decisions (`-XX:+LogCompilation`, one run of 100 steps a variant, C5; `jit/`)

`lcsum.py` gives one line a C2 compile; on N:

    $ lcsum.py lc-c5-LvN.log '^ArrayAlgebra'      (jit/c5-LvN-sites.txt)
    ArrayAlgebra$=fn@61!30-43⟦16,4,4,16⟧ apply [compile 3748, nmethod 4568 B]: inlined 919, offset 6, makes {'ConcreteTuple': 8, 'FZZ32': 24, 'FBoolean': 26}; not inlined: 13: 4x <init> (inlining too deep); 2x FBoolean::make (NodeCountInliningCutoff); 2x castTo (NodeCountInliningCutoff); 1x ConcreteTuple::make (NodeCountInliningCutoff); 1x get (...); 1x juxtaposition (...); 1x + (...); 1x inATransaction (...)
    $ lcsum.py lc-c5-LvNO.log '^ArrayAlgebra'     (jit/c5-LvNO-sites.txt)
    ArrayAlgebra$=fn@61!30-43⟦16,4,4,16⟧ apply [compile 3723, nmethod 2640 B]: inlined 550, offset 6, makes {'ConcreteTuple': 12, 'FZZ32': 19}; not inlined: 0

- **`offset` inlined**: 41 of the 43 calls of a rank-1 or rank-2 `offset` in C5's C2 compiles are inlined ("inline (hot)"); the two others are virtual calls inside `ReadableArray`'s generic `opr[]` compiled alone (`lctree.py … --calls`). The sized-bounds probe's inference that `offset` with its test is too large to inline is wrong; its other inference, that without the test the tuple goes, holds (the tuples' makes are all inlined under O).
- **The size**: under one inlined rank-2 `offset`, C2 inlined 358 calls with the test, 76 without, 216 under L, 278 under C, 192 under B (14, 0, 4, 10 and 14 Boolean factories; `jit/c5-*-fn61-tree.txt`, the box factories' method-handle frames folded).
- **The node cutoff** at line 61 (the 13 calls above), C2's fixed limit on the nodes of one compile (`NodeCountInliningCutoff`, not among `-XX:+PrintFlagsFinal`'s flags in this product JDK, so not settable; its value is not shown by a run). The same closure's compile under L and B refuses nothing; under C it refuses `juxtaposition`, `+` and `inATransaction`.
- **The depth**: `FValue::<init>`, the constructor at the bottom of each `<=`'s Boolean, "inlining too deep" at 20 frames below the site (`jit/c5-LvN-fn61-tree.txt`), twice a rank-2 check, at every rank-2 site (`fn@61`, `fn@87`, `fn@91`, `fn@96`, `fn@17`, `fn@62`, `fn@65`, `Select.get`), at no rank-1 site (`fn@16`, `fn@20`, `fn@81`), and nowhere under O, L, B or C.
- **The loop**: `fn@60` (the `for l` driver) refuses `fn@61` as "already compiled into a big method" with the test, and inlines it under O.
- **The leaf floor** (LpUZpi) shows the same: `fn@61` refuses 11 calls with the test (4 by the depth, 7 by the cutoff), none under O, L or B, one under C (`jit/c5-LpUZpi*-sites.txt`).

### 2.3 Allocation (JFR, `jdk.ObjectAllocationSample`; `alloc-c5.txt`)

Two runs a variant, 100 and 300 steps, the difference of the samples' weights over the 200 steps (`jfralloc.py`; JFR's estimates):

    $ jfralloc.py jfr-c5-LvN-100.jfr jfr-c5-LvN-300.jfr 200        $ … LvNO …
    total 19.39 MB a step                                         total 14.73 MB a step
       2.755 MB  fortress/FortressBuiltin$Boolean                    0.377 MB  fortress/FortressBuiltin$Boolean
       1.829 MB  \=ConcreteTuple⟦FZZ32,FZZ32⟧                        0.545 MB  \=ConcreteTuple⟦FZZ32,FZZ32⟧

| C5, MB a step | total | Boolean | index tuples | `RR64` | `ZZ32` |
|---|---|---|---|---|---|
| N | 19.4 | 2.76 | 1.83 | 7.58 | 5.85 |
| N, O | 14.7 | 0.38 | 0.55 | 5.88 | 6.84 |
| N, L | 13.3 | 0.37 | 0.23 | 5.79 | 5.44 |
| N, C | 14.7 | under 0.13 | 0.37 | 7.58 | 5.31 |
| N, B | 12.6 | under 0.11 | 0.15 | 5.45 | 5.70 |
| leaf | 24.7 | 3.94 | 2.24 | 8.50 | 8.74 |
| leaf, O | 19.5 | 2.22 | 0.62 | 6.33 | 9.02 |
| leaf, L | 18.1 | 2.63 | 0.39 | 6.22 | 7.50 |

So **the index tuple is allocated and kept only where the cutoff stops inlining** (line 61), and two Booleans a rank-2 check escape by the depth (2.4 MB a step, about 150,000 Booleans of 16 bytes against about 68,000 rank-2 calls a step; the object size is inferred). Under C the `RR64` boxes of line 61's product and sum stay, as the cutoff there predicts.

### 2.4 What the 15 ns are

Inferred from 2.2 and 2.3, not timed apart: the check's own comparisons cost little once inlined; its cost is (i) at line 61, where 49,000 of the step's 68,000 rank-2 calls are, the store's read, the arithmetic and the transaction test left as calls with their boxes, and the closure called from its loop; and (ii) at every rank-2 site, two Booleans allocated. Dividing the step's difference by the calls gives a figure a call, but the cost is not spread evenly over the calls. Nothing else measured costs: the subtraction and the tuples are inlined and removed once the site fits C2's budgets.

## 3. The variants

| | what | patch | paths changed | P-190 |
|---|---|---|---|---|
| O | the probe's upper bound: the test's lines not made | `sized-bounds/offset-unchecked.patch` | both (library) | — |
| L | the three `offset`s with plain `<` tests: `if a < b then oops(…) end` for the lower bound (`a < b` is `c < 0` once `c = a − b` has not overflowed), `if c < s then () else oops(…) end` for the upper | `offset-plain.patch` (library, 22 lines) | both | not reached: library code |
| C | the code generator compiles `<`, `<=`, `>`, `>=`, `=` of two `ZZ32` operands (static types, the operator `FortressLibrary`'s) as `getValue`, `if_icmp`, `FBoolean.make`; operands that would fork keep the call; on by `-Dfortress.probe.cmp.z=true` | `codegen-cmp.patch` (`CodeGen.java`, 70 lines) | compiled | the brief's own example of a rule for every expression of a kind; it encodes `ZZ32`'s comparison bodies (section 6) |
| B | `FBoolean.make` answers one of two Booleans made once | `boolean-canon.patch` (`src-one/…/FBoolean.java`) | compiled | not reached: a runtime rule for every Boolean |
| LB | L and B | both | both | as its parts |

- C was compiled into the library only (86 comparisons, the twelve of the three `offset`s among them: the trace `CMPZ`), as slice 2's Z was; on the leaf it is placed after slice 2's rule, which keeps its own sites (72). The programs' own code is compiled as before.
- B is a class of the runtime, put first on the class path in the shadow `LHB` (the sized-bounds probe's `LH` and the patched `FBoolean`).
- Each library was compiled again from the floor's tree with its patches applied for the compile (`run.sh lib`, `libs.sh`): L, C, CO (C with O), and on the leaf floor, with slice 2's `unbox.patch` and Z on, ZO, ZL, ZC, ZCO. B needs no library compile.

## 4. The numbers

The fastest steady step and Adam together (steps 100 to 300 of a 300-step run), the median over 7 rounds of the paired differences inside a round, at one thread (`summary.py`, `times-summary.txt`); in brackets the range and whether the 7 differences have one sign. "The check under V" is V less V with the check removed (CO, BO); "share" is 1 − (the check under V) ÷ (O's gain), and for L, 1 − (L − O) ÷ (O's gain).

**C5** (the floors: N 5.61 ms, leaf 7.14 ms)

| on N | V − N | V − O | the check under V | share of O's gain |
|---|---|---|---|---|
| O | **−0.58 (−10.2 %)** [−1.44 to −0.13; all −] | | | |
| L | **−0.88 (−15.6 %)** [−1.50 to −0.73; all −] | −0.29 [mixed] | (L − O) −0.29 [mixed] | 151 % |
| C | −0.70 (−12.4 %) [mixed] | −0.20 [mixed] | (C − CO) −0.04 [mixed] | 107 % |
| B | **−0.73 (−13.1 %)** [all −] | −0.21 [mixed] | −0.18 [mixed] | 132 % |
| L and B | **−1.27 (−22.6 %)** [−1.71 to −0.35; all −] | −0.39 [mixed] | (LB − BO) −0.46 [mixed] | 180 % |

| on the leaf | V − leaf | V − O | the check under V | share of O's gain |
|---|---|---|---|---|
| O | **−1.27 (−17.8 %)** [−2.51 to −0.05; all −] | | | |
| L | **−1.45 (−20.3 %)** [−1.94 to −0.45; all −] | +0.06 [mixed] | (L − O) +0.06 [mixed] | 95 % |
| C | −0.60 (−8.4 %) [mixed] | +0.50 [mixed] | **+0.58 [+0.11 to +1.51; all +]** | 55 % |
| B | **−1.08 (−15.1 %)** [all −] | +0.23 [mixed] | −0.41 [mixed] | 132 % |
| L and B | −0.95 (−13.2 %) [mixed] | +0.48 [mixed] | (LB − BO) −0.28 [mixed] | 122 % |

By the step alone (the check is in the step, not in Adam), the same pairs, C5: on N, O −0.63, L −0.94, C −0.72, B −0.97, LB −1.24 ms, all but C every round; L − O −0.31 (6 of 7), the check under C +0.18, under B −0.21, under LB −0.46 (every round). On the leaf, O −1.25, L −1.37, C −0.73, B −1.23, LB −1.21 ms, every round; L − O +0.01, the check under C **+0.48 every round**, under B −0.36, under LB −0.29. Shares by the step alone: L 149 % and 99 %, C 71 % and 62 %, B 133 % and 129 %, LB 173 % and 123 %. Adam alone moves by less than the spread under every variant (`times-summary.txt`, "min of Adam alone").

**C4** (the floors: N 4.40 ms, leaf 7.05 ms): every pair mixed, within ±0.3 ms: O −0.06 and −0.12, L −0.10 and +0.05, C +0.03 and −0.30, B −0.09 and +0.05, LB −0.13 and +0.12. O's own gain is inside the spread, so no share is defined.

A share above 100 % is real only where its difference keeps one sign (L and B against B without the check on N by the step alone); the others are within the spread of 100 %. The figures of this boot are not comparable with the sized-bounds probe's (another boot, section 7); O was measured again here.

## 5. The values and the error

- **The quick checks, compiled, at one and four threads, every timed entry**: C4 and C5 under N, O, L, C, CO, B, BO, LB on N and the same on the leaf, 64 runs, each `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, rc=0, **their lines the floor's byte for byte** (`checks.sh`, as the sized-bounds probe's; `checks.txt`).
- **Every timed run** printed the goldens' losses at steps 1 and 2 and ended rc=0: `summary.py`'s last line, '224 runs read; 0 not at the goldens or not rc=0; 0 ended beside a process of the batch'.
- **The error** (`OffsetErrorCheck.fss`, 26 cases: a rank-1 array, a vector, a rank-2 array, a matrix, a rank-3 array; one below and one past the range at each dimension, read and written; two dimensions out at once; and reads in range), each case comparing the `FailCalled` message with the library's text:

      $ run.sh <tree> prog <V> OffsetErrorCheck.fss      (errcheck.txt)
      LvN  … LvNL … LvNC … LvNB … LvNLB … LpUZpi … LpUZpiL … LpUZpiC … LpUZpiB … LpUZpiLB:  compile rc=0 VERDICT: 0 FAIL -- ALL PASS rc=0
      LvNO, LpUZpiO (the control):  Caused by: java.lang.ArrayIndexOutOfBoundsException: Index -1 out of bounds for length 4   rc=1
      $ walk.sh                                           floor: VERDICT: 0 FAIL -- ALL PASS rc=0      L: VERDICT: 0 FAIL -- ALL PASS rc=0

  L changes code that walk runs, so it ran on both paths; C and B change only the compiled path. O, the control, ends at the first wrong index with the JVM's exception, which the program does not catch: the check is what the program tests.

## 6. What each would cost to build, and the recommendation

- **L: about half a rung.** The three methods in `Library/FortressLibrary.fss`; a test of the error at each dimension on both paths (`OffsetErrorCheck.fss` as a walk test in `ProjectFortress/tests/` and a compiled one in `one_library_tests/`); the gate. No compiler work; P-190 not reached. It does not change the specification's text (the library's `fail` stays where `binary.tex:244-247` names `IndexOutOfBounds`, as today). Its risk is its nature: the gain rests on C2's fixed budgets at a site, so a larger vocabulary closure or a deeper call chain can lose it again; the leaf floor, the array review's direction, keeps it.
- **B: half a rung to a rung.** `FBoolean.make` in `src-one` (and the prelude's copy in `src`, which `compiler.md` asks to keep alike, until the switch-over), with a compiled test that Booleans compare, print and dispatch as before; walk does not run it. A value object's identity is not visible (P-168: `SEQV` compares a boolean by value). It reaches every Boolean of every program, so its gain is the unboxing work's more than the check's.
- **C: one to two rungs, not recommended for the check.** The rule in `CodeGen.forOpExpr` with tests of each operator, numeral operands and forked operands on the compiled path. As built it encodes that `ZZ32`'s `<=`, `>` and `>=` are written over `<`; built for real it should take them from the representation table and the bindings, as the review's general form of rule G does, and that is fork 2's 2d work. It keeps about 55 to 62 % of O's gain on the leaf, every round.
- **L and B: about a rung**, the most measured on N (−1.27 ms, every round).

The array review's 8l ("a bounds check that C2 can inline … at rank 2 no tuple made, and its two comparisons in fewer bytes") is answered with a correction: `offset` is already inlined, the tuple already goes once the site fits, and L's rank-2 `offset` has more bytes (216 against 198). What makes it cheap is fewer and shallower Boolean-valued calls: plain `<` tests, no chained comparison, no `<=`, `NOT` or `AND`. Its estimate of 1 rung with the measurement stands at about half a rung now that the measurement is made.

## 7. How it was run, the machine, the loads

- **The scratch** (`/home/user/fortress-offcost/tmp/oc`): copies of the sized-bounds probe's `tmp/sb` parts named above; the libraries of section 3 (`libs.sh`; lib C and lib ZC were first compiled without naming the component, which compiled nothing, and were compiled again naming it); the shadow `LHB`.
- **The diagnostic runs** (LogCompilation, JFR, the values, the error) ran beside the library compiles or alone, never beside a timed run.
- **The timed runs**: `session.sh`, 7 rounds, 300 steps, one thread, each round C4 then C5, the 16 entries one after another (N, O, L, C, CO, B, BO, LB on N; the same on the leaf), 14:57 to 15:36 UTC, every run at `nice -n 19`, one JVM at a time, nothing else of this probe running; each waited until no process of `/home/user/fortress` was seen twice 3 s apart, and none ended beside one.
- **The machine**: 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.30GHz' (cpu family 6, model 173, cpu MHz 2300.000), boot 2026-12-12 14:25:05; about 15 GB, no swap; OpenJDK 25.0.5.1+2-1-24.04.1-Ubuntu; `FORTRESS_THREADS` 1. The loads at the runs' starts: 1.0 to 2.7, median 1.7. The CPU lines are the sized-bounds probe's, the boot is not (theirs 02:08:46), so no timing here is set beside theirs.

## 8. What the probe leaves out

- **The JIT evidence is one run a variant**, C5 only, on N and the leaf; C4's sites (mostly rank 1) were not read.
- **The node cutoff's value** is the HotSpot source's, not a run's; the flag is not settable here, so no run raised it.
- **The time a cause** (the cutoff at line 61 against the two escaped Booleans a rank-2 check) is not separated; section 2.4 is inferred.
- **Walk's time** on the quick checks under L was not measured (the error check ran under walk).
- **Four threads** were not timed (the brief asked one).
- **Main's code** was not measured: the floor is db23063daa with F1; the patches apply to main.
- The gate was not run; nothing is in the tree.

## Decisions

1. **The floor's tree is the sized-bounds probe's built worktree** (`/home/user/fortress-ub3`, as the brief allowed), with copies of its scratch in this probe's own `tmp/`, and the commits in this probe's own worktree. Alternative: a new floor built at main (the build, the one library and F1's seven patches again); not taken, since F1 is uncommitted there and both floors were already built. The library compiles applied their patches to that tree for the compile and took them off, its dates kept (`git diff --stat` afterwards: F1's 435 and 39 lines only).
2. **The evidence for the cause is HotSpot's own log** (`-XX:+LogCompilation`, read by `lctree.py` and `lcsum.py`) rather than `-XX:+PrintInlining`, whose lines the compiler threads interleave in this JDK (a first run's output mixed two compiles' trees); allocation by JFR's samples, two step counts differenced.
3. **L's lower test is `a < b0`, after the subtraction**, so that no literal `0` is made and an index whose subtraction overflows still raises `IntegerOverflow` first, as the floor does. Alternative `c < 0`: one more box a test.
4. **C is in value form** (the Boolean made from the comparison), not compiled as jumps in an `if`'s test: the chain's desugared `do` block between `NOT` and the conjunction would need its own case; and it was compiled into the library only, as slice 2's Z was.
5. **B and LB were added** beyond the brief's minimum, because the evidence points at the Boolean factory: they need no library compile.
6. **The share** is taken against the check's cost under each variant (V less V without the check), since C and B change more than the check; for L, which changes only the check, against O.
7. **Seven rounds**, as the sized-bounds probe used on N; one thread only.

## Defects

None measured in the tree. Read, not a defect of behaviour: `ZZ32`'s `<=`, `>` and `>=` are written over `<` (`Library/FortressLibrary.fss:882-884`), so on the compiled path each costs a call more and a Boolean more than `<`; and `FBoolean.make` allocates every Boolean through a method handle (`FBoolean.java:20-22`). Both are design, measured here as costs.

## Sentences of the specification made false

None: no file of the tree changes.

## Points to report

- **The sized-bounds probe's inference was half right**: `offset` is not too large to inline (it is inlined everywhere); its tuple does go once the site fits. Its O is not an upper bound: L is faster than O on C5's N floor.
- **The array review's 8l, as written, asks for the wrong thing** (no tuple, fewer bytes); the cheap check is plain `<` tests (section 6).
- **O's gain on C5's N floor in this boot is −0.58 ms (−10 %)**, against the sized-bounds probe's −0.98 ms in its boot; the two are not comparable, and the brief's "about 15 ns a call" is about 9 ns here on N and about 19 ns on the leaf (O's gain over 67,600 rank-2 calls), a per-call figure that section 2.4 says is not spread over the calls.
- No model line, no vocabulary line and no file of the original tree changed.

## For FACTS

1. **On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by its inlined size and depth: at `ArrayAlgebra.fss:61` its two checks push the closure past C2's node cutoff, and at every rank-2 site the two `<=` Booleans escape C2's inlining depth.** Limits: C5 on slice 3's N and on slice H's leaf (LpUZpi), JDK 25.0.5, one `-XX:+LogCompilation` run a variant; C4 not read; the cutoff's value from the HotSpot source. The choice it guards: a cheaper check must make the inlined comparisons fewer and shallower, not `offset` smaller in bytes or free of its tuple. Numbers: under one rank-2 `offset`, 358 calls inlined with the test against 76 without; at line 61, 13 calls refused (0 without); 19.4 against 14.7 MB allocated a step, Booleans 2.76 against 0.38 MB. Evidence: measured, `-XX:+LogCompilation` read by `lcsum.py`, JFR by `jfralloc.py`, on db23063daa with F1, the machine of section 7. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs".
2. **The library's three `offset`s written with plain `<` tests (no chained comparison, `<=`, `NOT` or `AND`) keep the library's error at every subscript and take as much off C5's compiled step as removing the test: −0.88 ms (−15.6 %) on N and −1.45 ms (−20.3 %) on the leaf, against O's −0.58 and −1.27 ms, every round each; C4 within the spread.** Limits: 7 rounds, one thread, scratch patch (`offset-plain.patch`), db23063daa with F1; walk's time not measured. The choice it guards: 8l is a half-rung library edit, no compiler rule. Evidence: measured, `session.sh`, 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-12 14:25:05, JDK 25.0.5, loads 1.0 to 2.7; the quick checks' lines the floor's; the error on both paths. Detail: the same report, "4. The numbers" and "5. The values and the error".
3. **A code-generator rule that compiles comparisons of two `ZZ32` values as JVM int comparisons keeps about 55 to 62 % of the check's cost removal on the leaf floor (the check still costs +0.5 to +0.6 ms there, every round), and two canonical Booleans in the runtime make the check's cost fall within the spread while taking 0.7 to 1.2 ms off C5's step by themselves.** Limits: as 2; C compiled into the library only. The choice it guards: neither is needed for the check once L is in; B is a general gain of the unboxing work. Evidence and detail: as 2, "3. The variants", "4. The numbers".
4. **Removing the bounds test's lines (the sized-bounds probe's O) is not an upper bound on what the check costs: L was faster than O on C5's N floor (−0.29 to −0.31 ms, 6 of 7 rounds; with B, −0.46 ms every round by the step alone), because without the test line 61's closure is inlined into its loop, whose compile then meets the node cutoff.** Evidence: measured, as 2, and `jit/c5-LvNO-sites.txt` (`fn@60`: 27 calls refused). Detail: section 1, item 6.

## Commands

- `java … -XX:+UnlockDiagnosticVMOptions -XX:+LogCompilation -XX:LogFile=<log>` (through `run.sh <tree> steps c5 1 100 <label> <variant> <flags>` with `NOWAIT=1`), then `lcsum.py <log> '^ArrayAlgebra'` (one line a C2 compile: calls inlined, box factories, calls refused with C2's reason, nmethod size), `lctree.py <log> <method-regex> [--calls REGEX]` (the inlining tree, or the chain to each call), `lcfold.py` (the tree with the box factories' method-handle frames folded).
- `run.sh … steps … "-XX:StartFlightRecording:filename=<f>.jfr,settings=profile,jdk.ObjectAllocationSample#throttle=4000/s"` at 100 and 300 steps, then `jfralloc.py <short.jfr> <long.jfr> 200`: the allocation a step by class.
- `run.sh <tree> prog <variant> <file.fss>`: a program of one's own compiled against a variant's library and run under its shadow and flags.

## Rules for the skills

- `run.sh`'s `lib` mode (this probe's and the sized-bounds probe's) compiles only the components that a patch touches or that its third argument names: a patch of Java alone compiles nothing and still ends rc=0. Name `Library/FortressLibrary` for a code-generator patch. Evidence: this probe's first lib C and lib ZC (4 s, no compile line).
- To read C2's inlining decisions on this JDK, use `-XX:+LogCompilation`; `-XX:+PrintInlining`'s lines from concurrent compiler threads interleave. Evidence: this probe's first run (`callee changed to` lines merged across two compiles).

## Questions for the curator

1. **Whether to build L now.** Sources: this probe (L keeps O's gain on both floors in C5, the error kept on both paths); the array review's recommendation that 8l come after 2d's rules inside a method; the sized-bounds review's L1-a. (a) Now, as a half-rung library edit with its tests: the gain shows on today's floors. (b) With 8l's rung after 2d, as the review planned: 2d's rules may change what C2 meets at line 61. (c) Not at all. **(c) keeps the current behaviour.**
2. **Whether the runtime's Booleans become two canonical objects (B)**, a rule for every Boolean of every program, outside the check's question but measured here (C5's step −0.7 to −1.2 ms alone). (a) As part of the unboxing work (fork 2). (b) As its own half rung now. (c) Not. **(c) keeps the current behaviour.**

## Files

- `REPORT.md`; scripts `run.sh` (a copy of the sized-bounds probe's, with its scratch in `$OCR`, the variants of section 3 and the mode `prog`), `libs.sh`, `checks.sh`, `session.sh`, `walk.sh` (copies or new); readers `summary.py`, `lctree.py`, `lcfold.py`, `lcsum.py`, `jfralloc.py`.
- Patches: `offset-plain.patch` (L), `codegen-cmp.patch` (C), `boolean-canon.patch` (B).
- The program `OffsetErrorCheck.fss`.
- Data: `times-summary.txt`, `alloc-c5.txt`, `checks.txt`, `errcheck.txt`, `bytecode.txt`, `jit/` (each variant's C2 compiles of C5's vocabulary sites, and line 61's folded inlining tree).
