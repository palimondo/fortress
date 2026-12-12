<!-- Slice 2 of the unboxing probes (perf-probes/unboxing-plan/PLAN.md, section 3, at 0de612b31d), run 2026-12-11/12 for the curator by a delegated worker: the code generator unboxes by static type (G, with M and Z beside it), on the product written once more at RR64 (T) over the store W1 (S), measured on microGPT's compiled step (C4 and C5 unhacked) on the floors F0 and F1, against the store report's W1 and B1, with the values, the bytes and the boxes left by site; a probe of decision B (P-85) that measures and recommends nothing. Commands: run.sh, libs.sh, checks.sh, jfr.sh, session.sh beside this file. -->

# Slice 2 of the unboxing probes: the code generator unboxes by static type

Trees: main's head `21e272587a` (the code of `f3a61e53ab`), two detached worktrees seeded from `/home/user/fortress-base40b`: **F0** (`/home/user/fortress-ub2-f0`: the four wall fixes of `compile-ladder/plan-41/probes/`) and **F1** (`/home/user/fortress-ub2`: F0 plus `naive-costs/a-opened-size-table.patch`, `naive-costs/b-arm-in-line.patch` and `microgpt-compiled/matrix-leaf.patch` at grain 16), each built and its one library compiled (`OK (14 tests)`); the programs C4 and C5 unhacked, driven by the speed probe's `C4Steps` and `C5Steps`; `FORTRESS_LIBRARY=one`. No file of the original tree is changed.

## 1. The numbers

**The variants** (section 3): **S** the store W1 (`unboxed-store/store.patch`); **B1** the store and the leaf's arithmetic in the store's natives (`arith-f1.patch`, B1 moved into F1's leaf); **T** the product written once more at `RR64` over the stores (`text-f1.patch`, `text-f0.patch`), compiled by today's generator; **G** the code generator's rule within one method (`unbox.patch`); **M** G plus mutable locals that nothing captures in slots (not in the plan, section 2, item 3); **Z** the same rule for `ZZ32` at the parameters of local functions that only their block calls. Labels: `f1STG` is F1+S+T+G, and so on.

**In one sentence each:**

- **G's own gain on the step is not seen, and the plan's stop rule fires.** S+T+G against S+T, the median over five rounds of the paired minima: +0.04 ms (C4, 1 thread), +0.68 (C4, 4 threads), −0.33 (C5, 1), −0.12 (C5, 4), each pair changing sign across the rounds; the `RR64` boxes a step 25.2 → 25.0 MB (C4) and 23.5 → 25.4 MB (C5). The rule's reading: "C2 already removes what G removes: stop G, report, and run Z alone" (PLAN.md, section 3); Z alone was run.
- **Why, measured:** (1) the product written at `RR64` reaches 5 of C4's 47 products a step and 7 of C5's 23, since every other product has an operand that is the program's own view (its weights) (section 2, item 1); T's closures hold 6 to 10 % of the step's samples, the generic product 40 to 64 % (section 5). (2) Where T reaches, C2 already removes the boxes of the reads and products of today's code: under S+T no box of T's reads appears; one box stays per sum written to the leaf's mutable accumulator, and G, as the plan states it, keeps that cell (section 5).
- **On the product alone** (`ProductBench.fss`, the two products' form that T reaches, three rounds, one thread, minima): S+T 0.68 ms → S+T+G 0.56 (G +18 %, every round) → S+T+G+M 0.49 (M +19 %); S+T+G+Z 0.42 (Z +28 % over G); F1 0.75, S 1.10, B1 0.83. A first bench round at a load of 3.4, set aside because two of its four-thread runs overlapped slice 3's, gave G +2 % (0.67 → 0.66 ms) at one thread: G's size on the product depends on the session.
- **T's own part** (S+T against S): +1.07 ms (8 %, C4, 1 thread) and +0.67 ms (5 %, C5, 1 thread), every round; about +1 % and mixed at 4 threads.
- **Against the natives** (S+T+G against B1): −0.21, +0.99, −0.29, −0.28 ms (C4 1 and 4 threads, C5 1 and 4), mostly within the spread; on the product alone S+T+G 0.56 ms against B1 0.83.
- **Z** reaches the generic `mul`'s `leaf`, `mma` and `mm` as well as T's (all are local functions with `ZZ32` parameters that only their block calls), so its gain on the step is mostly the generic product's: on T (S+T+G+Z against S+T+G) +0.74 ms (6 %, C4, 1 thread), +1.96 (15 %, C5, 1), +1.30 (9 %, C5, 4), every round; −0.47 at C4 4 threads, mixed. Z alone against F1: +0.49 (C4, 1), +1.01 (C5, 1), both mixed over three rounds, and −0.29 and −0.06 at 4 threads. Z moves the `ZZ32` boxes from the arithmetic into the leaf's cells: C4 arithmetic 14.8 → 5.2 MB a step, cells 0 → 9.8, all `ZZ32` boxes 17.5 → 17.1 (section 5).
- **The anchors:** S against F1 −1.19 ms (−9 %, C4, 1 thread, every round), −0.11 (C5, 1, mixed); B1 against F1 +0.99 ms (+8 %, C4, 1, every round), +0.64 (C5, 1, mixed). On F0, the option (S+T+G) against the store +1.26 ms (6 %, C4) and +1.48 (9 %, C5) at one thread, every round, against F1's +1.11 (8 %) and +0.62 (5 %): no interaction beyond the spread.
- **The values** never moved: 44 quick checks (eleven variants, both programs, 1 and 4 threads) 7 of 7 with the losses 3.365966947584851 and 3.4242727838717717; all 188 timed runs and 48 bench runs end `rc=0` with the same losses or sum; `StoreCheck.fss` passes compiled under every variant and under walk under every text (section 4).

Machine: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.30GHz` (family 6, model 173), 2300 MHz on all four, boot 2026-12-12 00:43:31 for every timing; JDK 25.0.5.1+2-1-24.04.1-Ubuntu; one run at a time of this probe, at `nice -n 19`; loads at the runs' starts 2.3 to 6.2 (rounds 1 to 3), 7.4 to 12.1 (rounds 4 and 5) and 6.6 to 10.9 (the bench), from other agents' builds (section 7).

### The step (ms of step + Adam over steps 100 to 300 of a 300-step run; the median over the rounds [rounds])

**Minimum** of each run over its steady steps (step >= 100), ms; the median over the rounds [rounds]:

| variant | C4 t1 | C4 t4 | C5 t1 | C5 t4 |
|---|---|---|---|---|
| f0 | 20.75 [3] | 29.07 [3] | 15.76 [3] | 20.18 [3] |
| f0S | 22.30 [3] | 27.22 [3] | 17.15 [3] | 19.29 [3] |
| f0STG | 21.05 [3] | 27.95 [3] | 15.61 [3] | 18.46 [3] |
| f1 | 12.93 [5] | 16.82 [5] | 12.61 [5] | 14.60 [5] |
| f1S | 13.99 [5] | 16.41 [5] | 13.54 [5] | 13.74 [5] |
| f1B1 | 11.93 [5] | 16.77 [5] | 13.09 [5] | 13.80 [5] |
| f1ST | 12.97 [5] | 16.66 [5] | 12.87 [5] | 13.83 [5] |
| f1STG | 12.63 [5] | 15.78 [5] | 13.04 [5] | 14.07 [5] |
| f1STGM | 12.39 [5] | 15.96 [5] | 12.16 [5] | 13.21 [5] |
| f1STGZ | 11.74 [5] | 15.53 [5] | 11.22 [5] | 12.65 [5] |
| f1Z | 12.43 [3] | 17.11 [3] | 12.76 [3] | 15.12 [3] |

**Median** of each run over its steady steps (step >= 100), ms; the median over the rounds [rounds]:

| variant | C4 t1 | C4 t4 | C5 t1 | C5 t4 |
|---|---|---|---|---|
| f0 | 22.77 [3] | 34.08 [3] | 17.45 [3] | 23.66 [3] |
| f0S | 24.70 [3] | 31.37 [3] | 18.74 [3] | 21.97 [3] |
| f0STG | 23.20 [3] | 30.94 [3] | 17.21 [3] | 20.90 [3] |
| f1 | 14.22 [5] | 20.11 [5] | 14.27 [5] | 16.93 [5] |
| f1S | 15.36 [5] | 18.62 [5] | 14.38 [5] | 16.37 [5] |
| f1B1 | 13.30 [5] | 18.16 [5] | 13.89 [5] | 15.71 [5] |
| f1ST | 13.89 [5] | 18.24 [5] | 13.65 [5] | 15.57 [5] |
| f1STG | 13.53 [5] | 17.65 [5] | 13.49 [5] | 16.40 [5] |
| f1STGM | 13.67 [5] | 18.19 [5] | 13.26 [5] | 15.47 [5] |
| f1STGZ | 13.31 [5] | 18.16 [5] | 12.54 [5] | 15.78 [5] |
| f1Z | 13.74 [3] | 19.63 [3] | 13.60 [3] | 16.87 [3] |

**Pairs (min):** the median over the rounds of (a − b) inside each round, ms, and as a share of a; [rounds; whether every round has the same sign]:

| pair | C4 t1 | C4 t4 | C5 t1 | C5 t4 |
|---|---|---|---|---|
| T's part (S+T against S) | +1.07 (+8 %) [5; all +] | +0.14 (+1 %) [5; mixed] | +0.67 (+5 %) [5; all +] | +0.12 (+1 %) [5; mixed] |
| G's own (S+T+G against S+T) | +0.04 (+0 %) [5; mixed] | +0.68 (+4 %) [5; mixed] | -0.33 (-3 %) [5; mixed] | -0.12 (-1 %) [5; mixed] |
| M's own (S+T+G+M against S+T+G) | +0.37 (+3 %) [5; all +] | -0.18 (-1 %) [5; mixed] | +0.48 (+4 %) [5; mixed] | +1.15 (+8 %) [5; mixed] |
| Z on T (S+T+G+Z against S+T+G) | +0.74 (+6 %) [5; all +] | -0.47 (-3 %) [5; mixed] | +1.96 (+15 %) [5; all +] | +1.30 (+9 %) [5; all +] |
| Z alone (Z against F1) | +0.49 (+4 %) [3; mixed] | -0.29 (-2 %) [3; mixed] | +1.01 (+8 %) [3; mixed] | -0.06 (-0 %) [3; mixed] |
| against B1 (S+T+G against B1) | -0.21 (-2 %) [5; mixed] | +0.99 (+6 %) [5; all +] | -0.29 (-2 %) [5; mixed] | -0.28 (-2 %) [5; mixed] |
| the option against the store (S+T+G against S) | +1.11 (+8 %) [5; all +] | +1.70 (+10 %) [5; all +] | +0.62 (+5 %) [5; mixed] | -0.20 (-1 %) [5; mixed] |
| the option against F1 | +0.51 (+4 %) [5; mixed] | +1.04 (+6 %) [5; all +] | -0.07 (-1 %) [5; mixed] | -0.07 (-0 %) [5; mixed] |
| S against F1 | -1.19 (-9 %) [5; all -] | +0.18 (+1 %) [5; mixed] | -0.11 (-1 %) [5; mixed] | +0.61 (+4 %) [5; mixed] |
| B1 against F1 | +0.99 (+8 %) [5; all +] | +0.38 (+2 %) [5; mixed] | +0.64 (+5 %) [5; mixed] | +0.97 (+7 %) [5; mixed] |
| F0: the option against the store | +1.26 (+6 %) [3; all +] | -0.72 (-3 %) [3; all -] | +1.48 (+9 %) [3; all +] | +1.28 (+7 %) [3; mixed] |
| F0: the option against F0 | -0.29 (-1 %) [3; all -] | +1.89 (+6 %) [3; mixed] | +0.15 (+1 %) [3; mixed] | +2.16 (+11 %) [3; mixed] |
| F0: S against F0 | -1.55 (-7 %) [3; all -] | +2.60 (+9 %) [3; all +] | -1.62 (-10 %) [3; all -] | +0.88 (+4 %) [3; all +] |

**Pairs (median):** the median over the rounds of (a − b) inside each round, ms, and as a share of a; [rounds; whether every round has the same sign]:

| pair | C4 t1 | C4 t4 | C5 t1 | C5 t4 |
|---|---|---|---|---|
| T's part (S+T against S) | +1.21 (+8 %) [5; all +] | +1.13 (+6 %) [5; mixed] | +0.76 (+5 %) [5; mixed] | -0.24 (-1 %) [5; mixed] |
| G's own (S+T+G against S+T) | +0.20 (+1 %) [5; mixed] | +0.59 (+3 %) [5; mixed] | -0.13 (-1 %) [5; mixed] | -0.14 (-1 %) [5; mixed] |
| M's own (S+T+G+M against S+T+G) | -0.20 (-1 %) [5; mixed] | -0.79 (-4 %) [5; mixed] | +0.43 (+3 %) [5; mixed] | +0.82 (+5 %) [5; mixed] |
| Z on T (S+T+G+Z against S+T+G) | +0.37 (+3 %) [5; mixed] | -0.16 (-1 %) [5; mixed] | +1.24 (+9 %) [5; all +] | +0.77 (+5 %) [5; all +] |
| Z alone (Z against F1) | +0.20 (+1 %) [3; mixed] | -1.07 (-5 %) [3; mixed] | +0.89 (+6 %) [3; all +] | -0.34 (-2 %) [3; mixed] |
| against B1 (S+T+G against B1) | -0.03 (-0 %) [5; mixed] | +1.09 (+6 %) [5; all +] | -0.13 (-1 %) [5; mixed] | +0.06 (+0 %) [5; mixed] |
| the option against the store (S+T+G against S) | +1.88 (+12 %) [5; all +] | +1.56 (+8 %) [5; mixed] | +0.79 (+5 %) [5; all +] | -0.67 (-4 %) [5; mixed] |
| the option against F1 | +0.68 (+5 %) [5; mixed] | +3.06 (+15 %) [5; all +] | +0.44 (+3 %) [5; all +] | -0.22 (-1 %) [5; mixed] |
| S against F1 | -1.14 (-8 %) [5; all -] | -0.22 (-1 %) [5; mixed] | -0.23 (-2 %) [5; mixed] | +0.45 (+3 %) [5; mixed] |
| B1 against F1 | +0.60 (+4 %) [5; mixed] | +0.24 (+1 %) [5; mixed] | +0.80 (+6 %) [5; mixed] | +0.91 (+5 %) [5; mixed] |
| F0: the option against the store | +1.26 (+5 %) [3; all +] | +0.43 (+1 %) [3; all +] | +1.45 (+8 %) [3; all +] | +1.07 (+5 %) [3; mixed] |
| F0: the option against F0 | -0.16 (-1 %) [3; mixed] | +3.40 (+10 %) [3; all +] | -0.07 (-0 %) [3; mixed] | +2.76 (+12 %) [3; mixed] |
| F0: S against F0 | -2.29 (-10 %) [3; all -] | +3.35 (+10 %) [3; mixed] | -1.52 (-9 %) [3; all -] | +1.68 (+7 %) [3; all +] |

### The product alone (`ProductBench.fss`, F1 variants; ms of the two products over repetitions 1000 to 3000 of 3000; three rounds)

**Minimum** of each run over its steady steps (step >= 1000), ms; the median over the rounds [rounds]:

| variant | PB t1 | PB t4 |
|---|---|---|
| f1 | 0.75 [3] | 0.73 [3] |
| f1S | 1.10 [3] | 1.01 [3] |
| f1B1 | 0.83 [3] | 0.69 [3] |
| f1ST | 0.68 [3] | 0.72 [3] |
| f1STG | 0.56 [3] | 0.56 [3] |
| f1STGM | 0.49 [3] | 0.42 [3] |
| f1STGZ | 0.42 [3] | 0.40 [3] |
| f1Z | 0.61 [3] | 0.65 [3] |

**Median** of each run over its steady steps (step >= 1000), ms; the median over the rounds [rounds]:

| variant | PB t1 | PB t4 |
|---|---|---|
| f1 | 0.85 [3] | 1.51 [3] |
| f1S | 1.28 [3] | 1.92 [3] |
| f1B1 | 0.99 [3] | 1.48 [3] |
| f1ST | 0.79 [3] | 1.37 [3] |
| f1STG | 0.71 [3] | 1.21 [3] |
| f1STGM | 0.62 [3] | 0.97 [3] |
| f1STGZ | 0.53 [3] | 1.08 [3] |
| f1Z | 0.70 [3] | 1.31 [3] |

**Pairs (min):** the median over the rounds of (a − b) inside each round, ms, and as a share of a; [rounds; whether every round has the same sign]:

| pair | PB t1 | PB t4 |
|---|---|---|
| T's part (S+T against S) | +0.42 (+38 %) [3; all +] | +0.31 (+31 %) [3; all +] |
| G's own (S+T+G against S+T) | +0.12 (+18 %) [3; all +] | +0.16 (+22 %) [3; mixed] |
| M's own (S+T+G+M against S+T+G) | +0.11 (+19 %) [3; all +] | +0.14 (+25 %) [3; all +] |
| Z on T (S+T+G+Z against S+T+G) | +0.16 (+28 %) [3; all +] | +0.14 (+25 %) [3; all +] |
| Z alone (Z against F1) | +0.14 (+19 %) [3; all +] | +0.10 (+13 %) [3; all +] |
| against B1 (S+T+G against B1) | +0.26 (+32 %) [3; all +] | +0.11 (+16 %) [3; all +] |
| the option against the store (S+T+G against S) | +0.52 (+47 %) [3; all +] | +0.45 (+44 %) [3; all +] |
| the option against F1 | +0.18 (+23 %) [3; all +] | +0.17 (+23 %) [3; all +] |
| S against F1 | -0.36 (-47 %) [3; all -] | -0.28 (-37 %) [3; all -] |
| B1 against F1 | -0.09 (-12 %) [3; all -] | +0.06 (+8 %) [3; mixed] |

**Pairs (median):** the median over the rounds of (a − b) inside each round, ms, and as a share of a; [rounds; whether every round has the same sign]:

| pair | PB t1 | PB t4 |
|---|---|---|
| T's part (S+T against S) | +0.50 (+39 %) [3; all +] | +0.55 (+29 %) [3; all +] |
| G's own (S+T+G against S+T) | +0.07 (+8 %) [3; mixed] | +0.16 (+12 %) [3; mixed] |
| M's own (S+T+G+M against S+T+G) | +0.08 (+11 %) [3; all +] | +0.24 (+19 %) [3; all +] |
| Z on T (S+T+G+Z against S+T+G) | +0.18 (+25 %) [3; all +] | +0.13 (+11 %) [3; all +] |
| Z alone (Z against F1) | +0.15 (+17 %) [3; all +] | +0.19 (+13 %) [3; mixed] |
| against B1 (S+T+G against B1) | +0.28 (+29 %) [3; all +] | +0.24 (+16 %) [3; all +] |
| the option against the store (S+T+G against S) | +0.48 (+38 %) [3; all +] | +0.71 (+37 %) [3; all +] |
| the option against F1 | +0.14 (+16 %) [3; all +] | +0.29 (+20 %) [3; all +] |
| S against F1 | -0.42 (-50 %) [3; all -] | -0.42 (-28 %) [3; all -] |
| B1 against F1 | -0.14 (-17 %) [3; all -] | +0.03 (+2 %) [3; mixed] |

### The plan's stop rules (PLAN.md, section 3, "When to stop early")

- **A wall: the loader's renaming breaks a template that holds `double` instructions.** Not met. G's double slots ran inside a template: `additiveIdentity[\T\]`'s instance at `RR64` keeps `v: RR64 = 0.0` in a double slot under S+T+G and boxes it at `cast[\T\](v)` (its site, line 3863, is in the recordings); Z's int slots ran in the generic `mul`'s closures at 1 and 4 threads. Another wall was met and passed: a template's class named from a task class (section 2, item 4).
- **A wall: the static type is not on the node.** Not met; two forms needed reading, `TraitSelfType` and the checker's unambiguous name (section 3).
- **No sign of the gain.** Fires: after five rounds S+T+G is within the spread of S+T in all four columns, and the `RR64` boxes a step did not fall (first bullet above). "Stop G, report, and run Z alone": Z alone was run (three rounds); M and G+Z were in the same rounds, set up before the rule could be read.
- **Budget.** `unbox.patch` adds 511 lines for G, M and Z together, under the plan's 800.

## 2. Where the plan met the code differently, and the step taken

1. **No product of the programs has two `__DefaultMatrix` operands.** The plan's T reaches the product "where the result and both operands are `__DefaultMatrix` over `RR64` element stores" (PLAN.md, section 3). In the unhacked programs every library product has a transposed operand or an operand of the program's own: C4 declares `Diag`, `PView` (its weights, views of the flat parameter array), `UnheadsView` and `PlaneView` as objects that extend `Matrix` (`explorations/run-c4/src/FlatArrays.fss:36`, `:53`, `:93`, `:105`); C5 declares `Diag`, `Select` and `Window` (its weights, views of θ) under its trait `ReadOnly`, which extends `Matrix` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:28-47`). The library itself has two: `__DefaultMatrix` and `TransposedMatrix` (`Library/FortressLibrary.fss:3245`, `:3253` on the floor). With T as written first, a C4 run of 3 steps called `isRR64Elements` 0 times, and so did C5 (a counting copy of `arrayOps` first on the class path). A diagnostic library that prints each branch of the device (`text-f0` with a print in each arm, F0 tree, one step):

   | one step | products | both library matrices, left default and right transposed (T taken) | left a program view | right a program view, or its transpose |
   |---|---|---|---|---|
   | C4 | 47 | 5 | 28 (+3 whose transpose is of a view) | 11 |
   | C5 | 23 | 7 | 2 (a transpose of a view) | 14 |

   **The step taken:** T's product takes strided stores: an operand is a `__DefaultMatrix` (element (i,j) at `i s1 + j`) or a `TransposedMatrix` of one (at `i + j s0`), and `mul`'s device has four arms for the four pairs (`text-f1.patch`). It reaches 5 of C4's 47 products a step and 7 of C5's 23. The products of the weights, which are program views, keep the generic body under every variant. No library text can reach them: the library cannot name the programs' types.
2. **B1 does not apply to F1.** `arith.patch` edits `mma`'s and `mm`'s k = 1 leaves, which F1's grain of 16 never reaches (a block of i j k ≤ 16 multiply-adds runs `leaf`). **The step taken:** `arith-f1.patch` is `arith.patch` with its `mul` hunk moved into F1's `leaf`: the store's `mulRR64` for the first product of an element (or `fmaRR64` when `acc`), then `fmaRR64` for each further product, which adds in the leaf's order, so no value moves.
3. **F1's leaf accumulates in a mutable local.** The plan says that under G "the leaf then compiles to two unboxed reads, `dmul`, an unboxed read, `dadd`, an unboxed write", and that "mutable variables stay in their cells". F1's leaf (`matrix-leaf.patch`) sums into `s: T := …` and `s := s + …`, a mutable local, which the code generator always keeps in a `MutableFValue` cell (`VarCodeGen.LocalMutableVar`, "LocalMutableVar's must be MutableFValues"). So under G as the plan states it, each sum is boxed into the cell. **The step taken:** both: G as stated, and **M**, a switch of the same patch that also gives a mutable local of static type `RR64` that no closure, local function, task or `atomic` block names a double slot in place of its cell (`mutableLocalUses`, the analysis that already decides how such a cell is reached). M is not in the plan; it measures the plan's own exclusion.
4. **Z in a template, at four threads.** Z's call first named the closure's class. Inside the generic `mul`, that class is a template (`fn@3324⟦T,b0,b1,s0,s1,s2⟧`), but a forked arm is a task class that the class loader does not expand (`fortress.FortressLibrary$task8`), so the name stayed the template's and the cast failed at four threads, where arms fork (at one thread patch (b) runs them in line, inside the expanded closure): `ClassCastException: class …fn@3324…⟦…FRR64,b0,b1,16,16,16⟧ cannot be cast to class …fn@3324…⟦T,b0,b1,s0,s1,s2⟧` at `FortressLibrary$task8.compute` (`FortressLibrary.fss:3335`). **The step taken:** the unboxed entry is reached through an interface of the component, one for each descriptor (`$ZZ32Entry$<hash>`), which the closure implements and no instantiation renames; a function whose descriptor names a static parameter gets no entry. With it, every check passes at four threads (section 4).
5. **A variant of the code generator alone does not recompile.** Z alone changes no library source: with FortressLibrary's jar deleted, its compile exited 0 in 8 s and wrote no jar, since the analyzed cache entry was up to date (ledger R-757, whose notes hold this form). **The step taken:** `run.sh lib` deletes the jar and the analyzed entry (`analyzed_cache/FortressLibrary-*.tfs`) of a component that it compiles for a generator's variant.
6. **The recordings.** At this machine's speed, 600 steps end before the store probe's 30 s delay (an empty recording). **The step taken:** 1000 steps, recorded from 15 s; the windows hold 1200 to 9200 execution samples.
7. **The machine stopped once.** The container restarted at 00:43:31 UTC, 13 runs into the first timed round; those runs are set aside, and every timing below is of the boot that began then. The recordings and the checks before it are of the earlier boot (same CPU lines); bytes and sampled shares do not depend on the boot.

## 3. The patches

All are scratch patches beside this report, applied to a floor's tree only while `run.sh lib` compiles a variant of the one library, and taken off again (`git status` of both trees shows only the floors' changes). The programs' own jars are the floor's in every variant: no program line changed, and the variants differ in the library's jars and in the class-path shadow of their Java.

- **`unbox.patch` (G, M, Z; F1's `CodeGen.java` and `VarCodeGen.java`, 511 lines added) and `unbox-f0.patch`** (the same lines on F0's `CodeGen.java`, whose context differs by patch (a)'s field). Three switches, read when the library is compiled: `fortress.probe.unbox.g`, `.m`, `.z`; `fortress.probe.unbox.trace` prints each site compiled.
  - **G**, within one compiled method, for static type `RR64`: a float literal (and an integer numeral whose target is `RR64`) is an `ldc` of a double; an immutable local that no closure, local function or task names (`mutableLocalUses`, the analysis that the generator already runs for mutable locals) lives in a double slot (`VarCodeGen.PrimLocalVar`, two slots); an operator call that the checker resolved to one of the library's `RR64` declarations whose body is a `simpleDoubleArith` helper (`+`, `-`, juxtaposition, `DOT`, `TIMES`, `/`, `MIN`, `MAX`, unary `-`) calls the helper itself on doubles, `invokestatic simpleDoubleArith.doubleAdd(DD)D`, where today it calls the component's static wrapper, then `RR64`'s method, then the boxing wrapper under `native.` (`javap` of the floor's `FortressLibrary`: `FortressLibrary.+(FRR64,FRR64)` → `RR64."+?0"` → `"+?0?"` → `native/…/simpleDoubleArith.doubleAdd(FRR64,FRR64)`); a comparison of two such operands calls `doubleLT` and the like and boxes its `Boolean`, as the plan says; `JavaArrayStore`'s `getRR64` and `putRR64` call their `arrayOps` helpers on an `int` and a double. A value is boxed with `FRR64.make` where its consumer needs an object. The table of operators is written in the patch (from `FortressLibrary.fss:386-540`), not read from the library's bodies, which a program's compile does not see.
  - **M** adds: a mutable local of the kind that no closure, local function, task or `atomic` block names lives in a slot, in place of its cell. Not in the plan (section 2, item 3).
  - **Z**: a local function that only its own block calls (every reference to it is the callee of a call) with a parameter of static type `ZZ32` gets a second entry, `apply$ZZ32`, whose `ZZ32` parameters are `int`s and which holds the body; the arrow's `apply` opens the boxes and calls it; the block's calls go to it through a per-descriptor interface (section 2, item 4); inside that body, G's rule holds for `ZZ32` (literals, int slots, `simpleIntArith`'s `intOverflowingAdd`, `Sub`, `Mul`, `Neg`, and the comparisons, `>`, `>=` and `<=` by `intLT` as the library writes them over `<`).
  - Two readings of the checker's tree that a rule by static type needs, read off the trace: an operator call's name is the checker's unambiguous name (`_|Library|FortressLibrary.fsi:339:5-27`, api `FortressLibrary`), and a functional method's `self` parameter has a `TraitSelfType` in the arrow, which the rule unwraps (`CodeGen.withoutSelfType`).
- **`text-f1.patch` (T on F1+S, 189 lines) and `text-f0.patch` (T on F0+S, 167 lines).** `JavaArrayStore` gains `isRR64Elements`, `getRR64` and `putRR64` (`FortressLibrary.fsi`, `.fss`), bound to `arrayOps.isRR64Elements`, `getElementRR64` and `putElementRR64`, over `FortressRR64ElementStore`'s new `getD` and `putD`, which keep `get`'s and `put`'s access costs (volatile, the transaction asked) and make no box; walk answers `isRR64Elements` with false (`ArrayOps`); `NativeArray.fsi` exposes `PrimitiveArray`'s `mem`, as `arith.patch` does. A private function `__mulRR64Store` holds `mul`'s body as the floor has it (F1: the leaf at grain 16 and the recursion; F0: the recursion to k = 1) over three strided stores, and `Matrix.mul` reaches it through the witness `typecase __thrower[\T\] of () -> RR64` and a `typecase` of each operand (section 2, item 1). The function is not generic, so its closures are no templates.
- **`arith-f1.patch` (B1 on F1).** Section 2, item 2.
- **S** is the store probe's `store.patch`, unchanged; it applies to both floors.

## 4. The values

- **The quick checks**, compiled, both programs, at 1 and 4 threads, under every variant (F0: base, S, S+T+G; F1: base, S, B1, S+T, S+T+G, S+T+G+M, S+T+G+Z, Z): 44 runs, each `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, `rc=0`, losses 3.365966947584851 and 3.4242727838717717 at steps 1 and 2 (`checks.sh`). S+T+G+Z's first form failed at 4 threads (section 2, item 4) and is not among them.
- **The timed runs**: all 188 step runs end `rc=0` with the same two losses; all 48 bench runs end `rc=0` with the sum −8557.468131868127 at repetition 3000, the same under every variant.
- **`StoreCheck.fss`** (the store probe's, 18 values at `RR64`, `ZZ32` and `String`, ranks 1 to 3): `VERDICT: 0 FAIL -- ALL PASS`, rc 0, compiled under F1's S, B1, S+T, S+T+G, S+T+G+M, S+T+G+Z and Z and F0's S and S+T+G; under walk with the library text of F1's S, B1 and S+T and F0's S and S+T (G and Z change only the code generator, which walk does not run).
- **Walk** binds the three new natives of T to its own operations (`interpreter/glue/prim/ArrayOps.java`): `isRR64Elements` answers false, so walk never takes T's function.

## 5. The bytes, the boxes left by site, the time's parts, T's reach

### Bytes a step (`perstep.py`, one recording each, 1000 steps at one thread from 15 s)

MB a step is the worker's whole allocation from its start over the run's 1000 steps, warm-up included; the other columns split it by the sampled shares. One recording a variant: equivalent classes move by about ±2 MB between variants that should not differ (C4's `ZZ32`: 13.0 under S+T+G against 17.9 under S+T+G+M, which differ only in an `RR64` local), so read differences under 2 MB as noise.

| run | MB a step | number boxes MB | RR64 MB | ZZ32 MB | Boolean MB | tasks MB | tuples MB | double[] MB |
|---|---|---|---|---|---|---|---|---|
| c4:f0 | 58.9 | 30.4 | 12.4 | 16.0 | 2.0 | 14.8 | 3.1 | 0.00 |
| c4:f0S | 75.0 | 47.2 | 29.2 | 16.8 | 1.2 | 14.0 | 3.8 | 0.75 |
| c4:f0STG | 70.1 | 40.9 | 23.1 | 14.4 | 3.3 | 14.0 | 4.6 | 0.98 |
| c4:f1 | 36.5 | 32.4 | 12.2 | 17.5 | 2.7 | 0.0 | 3.0 | 0.00 |
| c4:f1S | 53.1 | 49.2 | 26.8 | 18.1 | 4.2 | 0.0 | 2.8 | 0.53 |
| c4:f1B1 | 40.4 | 38.7 | 16.5 | 18.9 | 3.3 | 0.0 | 0.4 | 0.73 |
| c4:f1ST | 49.2 | 45.0 | 25.2 | 16.8 | 3.0 | 0.0 | 3.2 | 0.39 |
| c4:f1STG | 47.4 | 43.4 | 25.0 | 13.0 | 5.4 | 0.0 | 3.2 | 0.33 |
| c4:f1STGM | 47.1 | 43.1 | 20.8 | 17.9 | 4.3 | 0.0 | 3.0 | 0.42 |
| c4:f1STGZ | 45.6 | 39.4 | 23.4 | 13.2 | 2.8 | 0.0 | 2.8 | 1.19 |
| c4:f1Z | 40.0 | 33.8 | 10.9 | 17.1 | 5.8 | 0.0 | 4.5 | 0.00 |
| c5:f0 | 49.2 | 29.5 | 12.2 | 14.6 | 2.7 | 13.7 | 4.7 | 0.00 |
| c5:f0S | 64.6 | 46.9 | 29.3 | 14.3 | 3.3 | 11.3 | 4.7 | 1.10 |
| c5:f0STG | 62.8 | 43.8 | 23.8 | 13.8 | 6.2 | 11.4 | 6.5 | 0.44 |
| c5:f1 | 40.2 | 34.9 | 13.1 | 16.6 | 5.2 | 0.0 | 4.1 | 0.00 |
| c5:f1S | 51.5 | 46.7 | 27.2 | 13.9 | 5.5 | 0.0 | 3.3 | 0.62 |
| c5:f1B1 | 44.6 | 41.3 | 17.8 | 16.5 | 7.0 | 0.0 | 2.1 | 0.49 |
| c5:f1ST | 54.5 | 49.4 | 23.5 | 19.0 | 7.0 | 0.0 | 4.3 | 0.27 |
| c5:f1STG | 50.5 | 45.3 | 25.4 | 11.5 | 8.4 | 0.0 | 4.0 | 0.61 |
| c5:f1STGM | 50.4 | 44.2 | 22.9 | 15.9 | 5.4 | 0.0 | 5.3 | 0.45 |
| c5:f1STGZ | 50.3 | 46.6 | 24.2 | 16.5 | 5.8 | 0.0 | 2.7 | 0.55 |
| c5:f1Z | 40.6 | 35.7 | 12.8 | 17.2 | 5.7 | 0.0 | 3.9 | 0.00 |

### The boxes left, by class of site: MB a step (thousands of boxes)

A box's site is the first frame of its allocation sample that is not a `make`, a constructor or `java.lang.invoke`; each site is put in one class by `box-sites.txt`. Classes: **store read** (the store's `get`, or a native's wrapper that boxes an element); **arithmetic** (a `simpleDoubleArith` or `simpleIntArith` wrapper that boxes its result); **crossing** (under Z, an int parameter boxed for a call, a tuple or a forked arm); **generic place** (a size parameter read as a value in a generic class, `CONST.Nat`, and a value given to `cast[\T\]`); **cell** (a value boxed for a mutable local's cell: under G the leaf's sum `s`, under Z the counters `p`, `q`, `r`); **other** (mostly the numeral `1` of the leaf's `+= 1`, boxed at each evaluation by today's generator, and the programs' own closures).

| run | RR64 store read | RR64 arithmetic | RR64 crossing | RR64 generic place | RR64 cell | RR64 other | ZZ32 store read | ZZ32 arithmetic | ZZ32 crossing | ZZ32 generic place | ZZ32 cell | ZZ32 other |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c4:f0 | - | 12.29 (512k) | - | - | - | 0.06 (3k) | - | 15.62 (976k) | - | 0.25 (16k) | - | 0.13 (8k) |
| c4:f0S | 17.53 (730k) | 11.66 (486k) | - | - | - | 0.07 (3k) | - | 15.84 (990k) | - | 0.89 (56k) | - | 0.07 (4k) |
| c4:f0STG | 12.80 (533k) | 10.25 (427k) | - | - | - | 0.06 (2k) | - | 14.10 (881k) | - | 0.22 (14k) | - | 0.10 (6k) |
| c4:f1 | - | 12.14 (506k) | - | - | - | 0.04 (2k) | - | 14.81 (926k) | - | 0.63 (40k) | - | 2.04 (128k) |
| c4:f1S | 15.98 (666k) | 10.82 (451k) | - | - | - | 0.04 (2k) | - | 15.39 (962k) | - | 0.20 (12k) | - | 2.47 (154k) |
| c4:f1B1 | 13.80 (575k) | 2.65 (110k) | - | - | - | 0.05 (2k) | - | 16.64 (1040k) | - | 0.17 (10k) | - | 2.13 (133k) |
| c4:f1ST | 12.10 (504k) | 12.69 (529k) | - | - | - | 0.41 (17k) | - | 14.24 (890k) | - | 0.11 (7k) | - | 2.48 (155k) |
| c4:f1STG | 10.70 (446k) | 12.17 (507k) | - | - | 2.13 (89k) | 0.01 (0k) | - | 10.53 (658k) | - | 0.19 (12k) | - | 2.33 (146k) |
| c4:f1STGM | 12.94 (539k) | 7.80 (325k) | - | - | - | 0.03 (1k) | - | 14.77 (923k) | - | 0.10 (6k) | - | 3.08 (193k) |
| c4:f1STGZ | 12.48 (520k) | 9.70 (404k) | - | - | 1.15 (48k) | 0.04 (2k) | - | 6.35 (397k) | 0.58 (36k) | 0.14 (8k) | 6.06 (379k) | 0.03 (2k) |
| c4:f1Z | - | 10.88 (454k) | - | - | - | 0.05 (2k) | - | 5.16 (322k) | 1.81 (113k) | 0.28 (18k) | 9.82 (614k) | 0.04 (2k) |
| c5:f0 | - | 11.82 (492k) | - | 0.08 (3k) | - | 0.28 (12k) | - | 14.40 (900k) | - | 0.11 (7k) | - | 0.04 (3k) |
| c5:f0S | 15.80 (658k) | 13.30 (554k) | - | 0.06 (2k) | - | 0.18 (7k) | - | 13.37 (836k) | - | 0.85 (53k) | - | 0.04 (3k) |
| c5:f0STG | 14.35 (598k) | 9.19 (383k) | - | 0.04 (2k) | - | 0.24 (10k) | - | 13.30 (831k) | - | 0.42 (26k) | - | 0.03 (2k) |
| c5:f1 | - | 12.71 (530k) | - | 0.07 (3k) | - | 0.30 (12k) | - | 14.23 (889k) | - | 0.27 (17k) | - | 2.12 (133k) |
| c5:f1S | 15.51 (646k) | 11.42 (476k) | - | 0.05 (2k) | - | 0.27 (11k) | - | 12.18 (761k) | - | 0.54 (34k) | - | 1.17 (73k) |
| c5:f1B1 | 14.30 (596k) | 3.19 (133k) | - | 0.07 (3k) | - | 0.24 (10k) | - | 14.44 (902k) | - | 0.45 (28k) | - | 1.58 (99k) |
| c5:f1ST | 13.61 (567k) | 9.64 (402k) | - | 0.05 (2k) | - | 0.21 (9k) | - | 16.30 (1019k) | - | 0.29 (18k) | - | 2.38 (148k) |
| c5:f1STG | 12.30 (512k) | 10.45 (435k) | - | 0.07 (3k) | 1.34 (56k) | 1.25 (52k) | - | 9.45 (591k) | - | 0.34 (22k) | - | 1.73 (108k) |
| c5:f1STGM | 12.66 (527k) | 9.98 (416k) | - | 0.03 (1k) | - | 0.20 (8k) | - | 13.52 (845k) | - | 0.41 (25k) | - | 2.02 (126k) |
| c5:f1STGZ | 13.90 (579k) | 8.50 (354k) | - | 0.09 (4k) | 1.48 (62k) | 0.28 (12k) | - | 3.74 (234k) | 0.39 (24k) | 0.40 (25k) | 12.03 (752k) | 0.01 (1k) |
| c5:f1Z | - | 11.82 (492k) | - | 0.71 (30k) | - | 0.29 (12k) | - | 6.25 (391k) | 1.00 (63k) | 0.17 (11k) | 9.74 (609k) | 0.06 (4k) |

Read across: S adds 16 MB of `RR64` store reads a step (C4), which T's direct reads do not make (C2 removes them; no site at `getElementRR64`'s wrapper under S+T); the reads that stay are the generic product's and the element-wise operations', through `PrimitiveArray.get`. G changes the class of the leaf's sum from arithmetic to cell (C4 2.13 MB, C5 1.34) and removes no class; M removes the cell (C4 `RR64` 25.0 → 20.8 MB). B1 removes the `RR64` arithmetic of the leaves (C4 12.1 → 2.7 MB) but not the reads. Z moves `ZZ32` boxes from arithmetic into the cells of `p`, `q` and `r` and into crossings (C4: Z alone, arithmetic 14.8 → 5.2, cells 9.8, crossings 1.8). The boundaries that the full option would still have to cross, by these tables: the reads of the generic product and of the element-wise operations (11 to 16 MB `RR64` a step under S and its descendants), the `RR64` arithmetic of the generic body (8 to 12 MB), the mutable locals' cells (both kinds), and the index arithmetic of the generic body (9 to 17 MB `ZZ32` a step without Z).

### The time's parts (`jfr-breakdown.py`: % of the worker's execution samples by the leaf frame; the product inclusive)

**C4**: % of the worker's execution samples, by the leaf frame; the product inclusive; the samples

| part | f0 | f0S | f0STG | f1 | f1S | f1B1 | f1ST | f1STG | f1STGM | f1STGZ | f1Z |
|---|---|---|---|---|---|---|---|---|---|---|---|
| store | 17.4 | 9.5 | 4.2 | 31.0 | 9.3 | 16.3 | 10.4 | 10.4 | 9.7 | 9.2 | 27.6 |
| box | 11.3 | 14.5 | 14.6 | 19.6 | 32.7 | 24.4 | 27.3 | 29.4 | 28.4 | 26.1 | 18.9 |
| stm | 1.3 | 4.1 | 3.9 | 1.0 | 2.4 | 4.3 | 2.0 | 2.1 | 3.3 | 1.5 | 0.9 |
| cell | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| numbers | 0.6 | 0.2 | 0.2 | 0.9 | 0.6 | 1.6 | 0.7 | 0.2 | 0.6 | 1.7 | 2.2 |
| mulrec | 28.1 | 30.0 | 32.2 | 21.6 | 19.3 | 26.4 | 23.3 | 21.7 | 21.4 | 22.5 | 24.0 |
| forkjoin | 7.7 | 9.3 | 10.0 | 1.0 | 1.0 | 0.7 | 1.0 | 1.1 | 0.9 | 1.2 | 1.2 |
| lookup | 19.4 | 17.2 | 20.9 | 0.2 | 0.2 | 0.2 | 0.1 | 0.1 | 0.4 | 0.1 | 0.1 |
| libclos | 5.6 | 3.8 | 3.9 | 8.6 | 5.6 | 6.4 | 5.9 | 5.1 | 5.9 | 6.9 | 9.7 |
| libobj | 5.2 | 7.5 | 6.8 | 8.9 | 23.1 | 14.2 | 22.5 | 24.1 | 24.0 | 23.8 | 8.9 |
| program | 0.6 | 1.0 | 0.4 | 1.9 | 1.1 | 1.4 | 1.6 | 0.7 | 0.8 | 1.2 | 1.1 |
| types | 2.2 | 2.1 | 2.1 | 2.8 | 2.3 | 2.6 | 2.7 | 2.6 | 2.5 | 2.7 | 2.4 |
| jdk | 0.1 | 0.2 | 0.1 | 0.6 | 0.3 | 0.2 | 0.4 | 0.2 | 0.3 | 0.2 | 0.2 |
| other | 0.5 | 0.6 | 0.8 | 1.9 | 2.2 | 1.3 | 2.2 | 2.2 | 2.0 | 2.9 | 2.8 |
| product, inclusive | 58.3 | 64.7 | 60.6 | 62.0 | 70.9 | 69.4 | 67.7 | 70.0 | 69.9 | 66.9 | 66.4 |
| samples | 6638 | 9163 | 5998 | 6518 | 2976 | 2995 | 3941 | 1559 | 1372 | 1627 | 1219 |
**C5**: % of the worker's execution samples, by the leaf frame; the product inclusive; the samples

| part | f0 | f0S | f0STG | f1 | f1S | f1B1 | f1ST | f1STG | f1STGM | f1STGZ | f1Z |
|---|---|---|---|---|---|---|---|---|---|---|---|
| store | 18.5 | 9.3 | 6.9 | 28.9 | 15.0 | 20.7 | 22.2 | 22.6 | 23.8 | 20.2 | 30.5 |
| box | 15.5 | 18.1 | 22.9 | 24.3 | 31.0 | 29.2 | 31.8 | 32.4 | 31.3 | 32.1 | 23.6 |
| stm | 1.2 | 3.4 | 4.6 | 0.2 | 1.8 | 2.1 | 3.4 | 3.5 | 4.3 | 4.0 | 0.4 |
| cell | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| numbers | 0.2 | 0.1 | 0.9 | 1.2 | 0.2 | 1.2 | 0.2 | 0.5 | 0.2 | 1.4 | 2.3 |
| mulrec | 34.1 | 42.8 | 37.3 | 20.4 | 26.9 | 24.9 | 19.9 | 21.0 | 20.2 | 21.1 | 20.3 |
| forkjoin | 12.1 | 11.3 | 13.3 | 0.7 | 0.8 | 1.0 | 1.4 | 1.0 | 1.0 | 1.1 | 1.1 |
| lookup | 1.3 | 1.0 | 1.2 | 0.1 | 0.2 | 0.2 | 0.3 | 0.1 | 0.1 | 0.2 | 0.2 |
| libclos | 8.0 | 4.5 | 5.5 | 10.6 | 6.8 | 6.3 | 6.2 | 6.5 | 7.2 | 8.8 | 8.3 |
| libobj | 4.6 | 4.3 | 1.7 | 8.1 | 11.0 | 9.2 | 4.9 | 3.2 | 5.0 | 2.2 | 6.5 |
| program | 0.9 | 1.5 | 1.6 | 1.3 | 1.8 | 1.0 | 2.6 | 2.5 | 1.7 | 1.8 | 2.2 |
| types | 2.5 | 2.2 | 2.5 | 1.7 | 1.9 | 2.1 | 1.9 | 2.7 | 2.0 | 2.2 | 2.0 |
| jdk | 0.1 | 0.2 | 0.2 | 0.2 | 0.3 | 0.2 | 0.4 | 0.3 | 0.2 | 0.0 | 0.2 |
| other | 1.0 | 1.3 | 1.6 | 2.1 | 2.4 | 1.8 | 4.8 | 3.7 | 3.2 | 5.0 | 2.4 |
| product, inclusive | 64.1 | 67.3 | 63.7 | 56.1 | 54.2 | 55.9 | 54.3 | 52.3 | 52.7 | 48.8 | 56.4 |
| samples | 5046 | 3973 | 3031 | 4412 | 5162 | 3698 | 1304 | 1217 | 1730 | 555 | 1132 |

The product's own closures (`mulrec`) are given by their lines in each variant (`jfr.sh`'s argument). The windows hold 555 to 9163 samples (the last row), so a share moves by a few points between recordings.

### T's reach (`tshare.py`: % of the worker's samples whose stack holds a closure of T's product, or of the generic one)

    jfr-c4-ST-t1.jfr: 3941 samples; T's product 9.6%, the generic product 58.0%
    jfr-c4-STG-t1.jfr: 1559 samples; T's product 8.0%, the generic product 62.0%
    jfr-c4-STGM-t1.jfr: 1372 samples; T's product 6.0%, the generic product 63.8%
    jfr-c4-STGZ-t1.jfr: 1627 samples; T's product 6.8%, the generic product 60.1%
    jfr-c5-ST-t1.jfr: 1304 samples; T's product 9.7%, the generic product 44.6%
    jfr-c5-STG-t1.jfr: 1217 samples; T's product 9.8%, the generic product 42.5%
    jfr-c5-STGM-t1.jfr: 1730 samples; T's product 7.3%, the generic product 45.4%
    jfr-c5-STGZ-t1.jfr: 555 samples; T's product 8.3%, the generic product 40.5%

So an 18 % gain on T's product, the bench's, is about 1.5 % of the step: inside the rounds' spread.

## 6. What it leaves out

- **T reaches only the products of library matrices** (section 2, item 1); the weights' products keep the generic body in every variant. A number for G on the weights' products would need their text at `RR64`, which the library cannot write for the programs' views.
- **The plan's other exclusions hold**: no `double` in any descriptor (a value that crosses a call, a field, a tuple or a closure is boxed; Z's one entry excepted); only `RR64`, and `ZZ32` at Z's boundary; `atomic` untouched (M takes no local that an `atomic` block names); the store is W1's, with its three dropped semantics.
- **The programs' own jars are the floor's** (decision 5): G does not reach Adam, C5's `Blocks` product or the views' `get`.
- **G's literals**: a float numeral at an `RR64` operand that the checker made a coercion site (`1.5` in a test) compiles as today, a box opened at once; the product holds no such numeral.

## 7. How it was run, the machine, the loads, the limits

### The trees

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-ub2 - 21e272587a
    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-ub2-f0 - 21e272587a
    # both: git apply plan-41/probes/r1435/fix.patch, r1436/r1436-fix.patch, apl-compiled/r1063.patch, apl-compiled/r1441.patch (F0)
    # fortress-ub2 also: naive-costs/a-opened-size-table.patch, naive-costs/b-arm-in-line.patch,
    #                    git apply -p0 microgpt-compiled/matrix-leaf.patch (F1, grain 16)
    nice -n 19 ant compileAll                     # each: BUILD SUCCESSFUL, 1 min 51 s; both caches folders started again
    FORTRESS_LIBRARY=one ONE_JVM=1 nice -n 19 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib \
        ProjectFortress/one_library_tests OneLibraryComponents.test    # each: OK (14 tests), EXIT=0

Every floor patch applied without repair. Main's head `21e272587a` has the code of `f3a61e53ab`, the tree of the store, naive-costs and plan-41 reports (`git diff --stat f3a61e53ab 21e272587a -- ProjectFortress/src ProjectFortress/src-one Library ProjectFortress/LibraryBuiltin ProjectFortress/astgen build.xml explorations/run-c4 explorations/run-c5` prints nothing).

### The variants, the values, the timings, the recordings

    H=explorations/perf-probes/unboxing-slice2; F0=/home/user/fortress-ub2-f0; F1=/home/user/fortress-ub2
    $H/run.sh <tree> lib base; $H/run.sh <tree> build c4; $H/run.sh <tree> build c5; $H/run.sh $F1 build pb
    $H/libs.sh $F1 f1 STG ST STGZ Z STGM S B1; $H/libs.sh $F0 f0 STG S      # each variant's one library
    $H/checks.sh <tree> <variant>...            # both quick checks at 1 and 4 threads
    WALKSRC=<the variant's library files> $H/run.sh <tree> storecheck <variant>   # StoreCheck, compiled and walk
    SC_NOWALK=1 $H/run.sh $F1 storecheck <STG|STGM|STGZ|Z>                         # compiled only
    UB2_WAIT=0 $H/jfr.sh $F1/tmp/ub2/jfrs <label>=<tree>:<variant>:<product lines> ...
    $H/perstep.py $F1/tmp/ub2/jfrs c4:f0 ... c5:f1Z ; $H/tshare.py <recordings of the T variants>
    $H/session.sh 3 300 $F1/tmp/ub2/time f0=$F0:base f0S=$F0:S f0STG=$F0:STG f1=$F1:base f1S=$F1:S f1B1=$F1:B1 \
        f1ST=$F1:ST f1STG=$F1:STG f1STGM=$F1:STGM f1STGZ=$F1:STGZ f1Z=$F1:Z
    PROGS=pb $H/session.sh 3 3000 $F1/tmp/ub2/time-pb f1=$F1:base ... f1Z=$F1:Z
    $H/table.py $F1/tmp/ub2/time 100 min all f1 ; $H/table.py $F1/tmp/ub2/time 100 median all f1
    $H/table.py $F1/tmp/ub2/time-pb 1000 min all f1 ; ... median

`run.sh` is the store probe's, extended (its header); the drivers, `steps.py` and the hacks are the speed probe's, read from the tree's HEAD. Each timed run first waits, at most 15 minutes, while another tree's driver (`MainWrapper C4Steps|C5Steps`) runs, so that this probe's and slice 3's timed runs take turns; a run that waited or that met another's says so in its file (`waited Ns`, `WARNING`). Every compile and run is at `nice -n 19`.

### The machine

`nproc` 4, `Intel(R) Xeon(R) Processor @ 2.30GHz`, family 6, model 173, `cpu MHz` 2300.000 on all four; JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)`; `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp"` and the environment's `_JAVA_OPTIONS` (`-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`). Two boots: 2026-12-11 23:22:34 (the builds, the libraries, the checks, the recordings) and 2026-12-12 00:43:31 (every timing), after the container restarted; the same CPU lines. This CPU is not the one of the store, speed and naive-costs reports (2.10 GHz, model 207), so no figure here is set beside theirs; the anchors S and B1 were timed again in these rounds, as the plan asks.

### The loads

The 1-minute load at the start of each timed run, which each run's file gives with the load at its end: round 1 2.6 to 6.2, round 2 2.5 to 4.5, round 3 2.3 to 3.7 (00:46 to 01:10 UTC); rounds 4 and 5 7.4 to 12.1 (01:46 to 02:00); the bench 6.6 to 10.9 (01:38 to 01:46). The higher loads were other agents' builds at `nice 0` (worktrees `fortress-compiled-arms-in-line`, `fortress-library-prelude-designs`); this probe's runs were at `nice -n 19`. Slice 3 (`fortress-ub3`, `fortress-ub3-f0`) timed from about 01:10 to 01:37; this probe's rounds 1 to 3 ended before it began, and its bench and rounds 4 and 5 waited for a pause of 90 s in slice 3's runs (1350 s). Four bench runs logged a wait (45 s, 60 s) or ended while one of slice 3's runs was live; no step run did.

### Limits

- **Rough timings, as the brief allows.** One machine shared with other agents; the minimum and the median of each run, paired within rounds; many pairs change sign over the rounds (the tables say which). Rounds 4 and 5 ran at twice the load of rounds 1 to 3.
- **One recording a variant** for the bytes and the boxes: classes move by about ±2 MB between recordings (section 5). The windows are 3 to 29 s long.
- **The bench** is two products of one form; its G figure differs between sessions (+18 % against +2 %, section 1).
- **T over strided stores** is the nearest step, not the plan's T (section 2, item 1); its reach is 5 and 7 products a step.
- **Not run**: the gate, any suite (no edit of the original tree); walk's microGPT checks; the four-thread atomic runs (the stores refuse a transaction; the programs open none).

## Decisions

1. **T over strided stores** (section 2, item 1). The plan's T reaches no product of either program; the nearest form that still measures G on the product's text takes the one operand form the programs have, a `TransposedMatrix` of a `__DefaultMatrix`, by strides. The alternatives: T as written (measures nothing: T never runs), or the programs changed so that their weights are library matrices (model lines, outside a probe of the code generator). No decision of the curator covers it.
2. **M, measured beside G** (section 2, item 3). The plan's description of the leaf under G and its rule that mutable variables keep their cells conflict on F1's leaf; G is built as the rule says, and M is a switch beside it, so that both readings have a number. No decision covers it.
3. **B1 moved into F1's leaf** (section 2, item 2), as the plan allows for a patch that does not apply.
4. **Z's entry through a per-descriptor interface** (section 2, item 4), the nearest form that keeps Z in a generic method; the alternative, Z outside templates only, would have left F1+Z alone (the generic `mul`) unmeasured.
5. **Programs' jars from the floor.** The rule compiles the library's components only (FortressLibrary, NativeArray), so that G's and Z's gains are the library product's; the programs' own `RR64` code (Adam, C5's `Blocks` product, the views' `get`) keeps the floor's generator, as the plan's "what it leaves out" has it. The alternative, the programs compiled with G too, would add their own code's reach.
6. **The operator table is written in the patch** (G's `ubOp`), from the library's `RR64` and `ZZ32` declarations, since a program's compile sees the library's api, not its bodies; it names the same helpers that the library's bodies bind, so the two paths call the same operations (P-180).
7. **Rounds 4 and 5** were run for F1's variants that the stop rule on G and the pairs around it read, not for F0's or Z alone.
8. **A bench of the product alone** (`ProductBench.fss`), not in the plan: on the step, T's reach (6 to 10 % of the samples) hides G's effect where it applies, and the bench measures G on the code it compiles. The alternative was the step only.
9. **Turns with slice 3 by session**: this probe's queue stopped while slice 3 timed and resumed after a pause of 90 s in its runs; each timed run also waits for another tree's run, at most 15 minutes. The first bench round, two of whose runs overlapped slice 3's, is set aside and run again.
10. **The second boot's timings only.** The 13 runs of round 1 before the container restarted are set aside, since a timing pairs only within one boot.

## Defects

- **None new in the original tree.** The form of R-757 met here (a component recompiled with its jar deleted and its analysis cached writes no jar and exits 0) is already in R-757's notes.
- Not defects of the tree, but of this prototype, met and repaired in it: Z's call named a template class from a task class that the loader does not expand (section 2, item 4); my first `run.sh` edits while runs read it (a check run hit the edited tail; its verdict had been written before: "line 185: FS: unbound variable").

## Points to report

None named by the brief beyond the report's own items. No file of the original tree is changed: the patches were applied only while a variant's library compiled, and the trees' `git status` shows only the floors' changes.

## Draft rows

None. The run that shows a compile writing no jar is R-757's form; the other walls met are the prototype's.

## For FACTS

1. **In microGPT's unhacked compiled programs no library matrix product has two `__DefaultMatrix` operands: every product has a `TransposedMatrix` operand or one of the program's own matrix views, and the weights are such views.** C4's views are `PView` (its weights, over the flat parameter array), `UnheadsView`, `PlaneView` and `Diag` (`explorations/run-c4/src/FlatArrays.fss:36-105`); C5's are `Window` (its weights, over θ), `Diag` and `Select` under its trait `ReadOnly` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:28-47`). A step has 47 products in C4 and 23 in C5; of them 5 and 7 are a `__DefaultMatrix` by the transpose of a `__DefaultMatrix`, and no other pair of library matrices occurs. Limits: counted at one step of each program, on F0's code with T's diagnostic device (`text-f0` with a print in each arm), on the compiled path. The choice it guards: a design that specialises the product by the operands' library classes (W2, W3, T, B1 by the operands' stores) reaches only those products; a product of weights needs the program's views to expose a store, or the views to be library matrices. Evidence: section 2, item 1 (commands and counts). Detail: section 2.
2. **On the compiled path, where the product's text is written at `RR64` (reads by direct natives, `RR64` operators), C2 already removes the boxes of the reads and of the products; what stays is one box per write of the mutable sum's cell, and the code generator's rule within one method (G) removes nothing more.** Under S+T no box of T's reads appears in the recordings (no site at `arrayOps.getElementRR64`'s wrapper), and G moves the sum's box from the `doubleAdd` wrapper to the cell (C4 2.13 MB, C5 1.34 MB a step, class "cell"); RR64 boxes a step: C4 25.2 → 25.0 MB, C5 23.5 → 25.4 MB (one recording each, ±2 MB between recordings). This measures F-11's claim (escape analysis removes every temporary box within C2's inline depth; one box stays per assignment to a mutable variable) on microGPT's product. Limits: the product written at `RR64` reaches 5 and 7 products a step (fact 1); one thread; boot of section 7. Evidence: `perstep.py` on `jfr-c[45]-f1ST*.breakdown` (section 5); the bench and the step timings (section 1). Detail: sections 1 and 5.
3. **On the product written at `RR64` alone, keeping its sum in a double slot (M) and its indices in ints (Z) speeds it beyond G, and G's own gain there depends on the session.** `ProductBench.fss` (a 16×16 matrix by the transpose of a 64×16, a 16×64 by the transpose of a 16×64, the form of the programs' products that T reaches), one thread, minima of repetitions 1000 to 3000, median of three rounds: S+T 0.68 ms, S+T+G 0.56 (G +18 %, every round), S+T+G+M 0.49 (+19 % over G), S+T+G+Z 0.42 (+28 % over G); F1 0.75, S 1.10, B1 0.83. A first round at a load of 3.4, set aside for two overlapped runs at four threads, had G at +2 % at one thread (0.67 → 0.66). Limits: two products of one form; loads 6.6 to 10.9; boot 2026-12-12 00:43:31. The choice it guards: judging G by the step alone, where T's reach (6 to 10 % of the samples) hides it. Evidence: `session.sh` over `pb`, `summary.py` (section 1). Detail: section 1.
4. **Z (the parameters of `mul`'s local functions in ints, the generic ones included) moves the `ZZ32` boxes of the product's indices from arithmetic into the cells of the leaf's mutable counters (`p`, `q`, `r`); the `ZZ32` boxes a step do not fall, though the step gains** (S+T+G+Z against S+T+G: +6 % C4 and +15 % C5 at one thread, every round of five) (C4 F1 17.5 → Z 17.1 MB; arithmetic 14.8 → 5.2, cells 0 → 9.8, calls 0 → 1.8). Limits: one recording each; F1's leaf. The choice it guards: a rule that unboxes parameters but not the mutable locals that they feed moves the box, as G does for `RR64`'s sum. Evidence: section 5's table. Detail: section 5.
5. **A forked arm inside a generic method's closure is a task class that the class loader does not expand, so a template's class name written in its code stays the template's**: a cast in it to the closure's class `…fn@3324…⟦T,b0,b1,s0,s1,s2⟧` fails against the instance `…⟦FRR64,b0,b1,16,16,16⟧` (`ClassCastException` at `FortressLibrary$task8.compute`, `FortressLibrary.fss:3335`, under S+T+G+Z's first form at four threads). Today's generated code reaches a closure from an arm only through its arrow interface, which no instantiation renames, so nothing in the tree as it stands meets it. Limits: seen with this probe's Z only; read in the trace, not in the code generator's source. The choice it guards: an unboxed entry, or any specialised method that an arm calls, must be reached through a non-generic interface or from expanded code. Evidence: the four-thread quick checks of S+T+G+Z's first form (the failure quoted in section 2, item 4); the interface form passes every check (section 4). Detail: section 2, item 4.
6. **A code-generator rule by static type meets two forms in the checker's tree**: an operator call's `FunctionalRef` names the checker's unambiguous declaration (`_|Library|FortressLibrary.fsi:339:5-27`, api `FortressLibrary`; its original name is `+`), and a functional method's `self` parameter is a `TraitSelfType` in the call's arrow (`CodeGen.withoutSelfType` unwraps it). An `RR64` operator call today goes through the component's static wrapper, `RR64`'s method and the boxing wrapper under `native.` (`javap` of `FortressLibrary`'s jar: `FortressLibrary.+(FRR64,FRR64)` → `RR64."+?0"` → `"+?0?"` → `native/…/simpleDoubleArith.doubleAdd(FRR64,FRR64)`). Evidence: the trace of `unbox.patch` (`UNBOX-NO … names [_|Library|FortressLibrary.fsi:343:5-344:27] … TraitSelfType`), and `javap`. No choice is known that it guards beyond the next writer of such a rule. Detail: section 3.

## Commands

- **A code generator's variant of the one library, without a build** (`run.sh lib <v> <patches> [<components>]` with `UBPROPS`): the patched `CodeGen.java` compiled into the shadow, first on the class path of `Shell compile`, the switches as `-D` properties; a component that no patch changes needs its jar and its analyzed entry (`analyzed_cache/<Name>-*.tfs`) deleted, or the compile writes nothing (R-757).
- **Which branch of a library device runs**: a diagnostic variant with a `println` in each arm, compiled as a variant (`run.sh lib DBG2 …`), one step of each program (`run.sh steps <p> 1 1 …`); or a counting copy of a helper class first on the class path (a shutdown hook prints the counts).
- **What each site of the generator's rule compiled**: `-Dfortress.probe.unbox.trace=true` on the compile.

## Rules for the skills

- Replace a script that a detached run executes by writing a new file and renaming it over the old (`mv`): an edit in place (as Python's `open(p, 'w')`) changes the file that the running bash reads from, and a run in flight here read the edited tail ("line 185: FS: unbound variable"); a rename leaves the running bash its old file. (`references/session.md` warns against editing; the rename is the way to change it anyway.)
- With JFR's `delay`, check that the run outlives it: here 600 steps ended before 30 s and the recording was empty (0 bytes), so `jfr-breakdown.py` printed 0 samples without an error.
- A probe that patches a tree while it compiles must not rewrite a patch file between the apply and the take-off: the take-off reverses the file as it is then (`git apply -R`).

## Questions for the curator

Each is a decision not taken; nothing here recommends one.

1. **Decision B (P-85): where unboxed arithmetic happens.** Measured here: G (the code generator, within a method) beside B1 (the store's natives at the leaf) and beside the product written at `RR64` compiled by today's generator; with M and Z as the parts that differ (section 1). Slice 3's N and slice H's U are not measured here.
2. **How the product reaches the programs' weights, which are the programs' own matrix views** (fact 1): the views made library matrices (model lines), a store protocol that any `Matrix` may answer (a library api change), or the class loader at the views' instances (slice H). No text at `RR64` in the library reaches them.
3. **Whether a rule by static type covers mutable locals that nothing captures** (M): the plan excludes them ("mutable variables stay in their cells"); without them, G removes nothing that C2 does not on this product (fact 2).
4. **Whether Z goes with the mutable counters that its parameters feed**: alone, it moves the boxes into the cells (fact 4).

## Files

Beside this report (`explorations/perf-probes/unboxing-slice2/`):

- `unbox.patch` (G, M, Z on F1's code generator), `unbox-f0.patch` (the same on F0's), `text-f1.patch` and `text-f0.patch` (T, each on its floor with S), `arith-f1.patch` (B1 on F1), `device-diag-f0.patch` (T's device with a print in each arm, on F0 with S: the counts of section 2, item 1). S is `perf-probes/unboxed-store/store.patch`, unchanged.
- `run.sh` (the store probe's, extended), `libs.sh` (each variant's patches and switches), `checks.sh`, `jfr.sh`, `session.sh`, `ProductBench.fss` (the bench).
- `jfr-breakdown.py` (the store probe's, with the boxes by site), `box-sites.txt` (the classes of the sites), `perstep.py`, `tshare.py`, `table.py` (the naive-costs probe's, with the plan's pairs), `summary.py` (section 1's tables).
- `jfr-<prog>-<label>.txt`: each recording's breakdown, for C4 and C5 under the eleven variants. Their class column of the boxes by site is the rules' when each was made; `perstep.py` classifies the sites again by `box-sites.txt` as it stands (section 5).
