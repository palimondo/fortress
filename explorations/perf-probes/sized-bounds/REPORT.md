<!-- The sized-bounds probe: whether the arrays' static sizes can remove the two bounds checks on microGPT's compiled hot path (the library's offset, and the JVM's range check), built on slice 3's product as one Java operation (N) and looked at on slice H's Fortress leaf, measured on C4's and C5's step on the floor F1; probed for the curator on 2026-12-12 by a delegated worker in /home/user/fortress-ub3 (branch probe-sized-bounds-2026-12-12 from db23063daa, the floor's edits uncommitted); a probe, measuring, recommending no design. Commands: run.sh, checks.sh, session.sh, ktime.sh, summary.py, kernel-time.py, sites.py, disasm.py, mkpatch.sh beside this file. -->

# The sized bounds: what the static sizes are worth against the two bounds checks

The tree: `/home/user/fortress-ub3`, main's code at `db23063daa` (the same original tree as `21e272587a`: `git diff --stat 21e272587a origin/main -- ProjectFortress Library bin build.xml` prints nothing) with the seven patches of the floor F1 (`perf-probes/unboxing-plan/PLAN.md`, section 2), uncommitted, and built. C4 and C5 unhacked, compiled against the one library (`FORTRESS_LIBRARY=one`). No file of the original tree is committed; no record file changed.

## 1. The answers

1. **The library's check is not on the product's path at all.** `Matrix.mul`'s leaf, its recursion and the library's element-wise closures read by `get`, the "0-based non-bounds-checked indexing" (`Library/FortressLibrary.fss:2405-2407`, the leaf at `:3152-3169`, the closures at `:3140-3146`). Every call of `offset` in a step comes from the programs' own vocabularies, where they write `a[i]` and `m[i,j]`: 114,489 calls a step in C5 (`explorations/run-c5/fable/lib/ArrayAlgebra.fss`) and 39,785 in C4 (`explorations/run-c4/src/FlatArrays.fss`), against the product's 438,384 and 496,752 unchecked reads (F-499). So "two checks per element read" holds for a subscript, and one check, the JVM's, for a read of the product.
2. **Layer 1, the library's check.** The static sizes prove 55 % of C5's calls of `offset` in range and 77 % of C4's, by two rules (section 3). With those sites reading by `get`, **C5's step is 1.12 ms shorter on N (19 % of 5.80 ms; every one of 7 rounds), and C4's is within the spread** (−0.12 ms, −2.7 %, mixed). The upper bound, `offset` with no check anywhere, gives the same: −0.98 ms (−16.9 %, every round) and −0.10 ms (mixed). On the floor itself both are inside the spread of a 14 ms step. The gain is all in the rank-2 `offset` (a tuple, two chained comparisons); the rank-1 sites, all of Adam's, show nothing.
3. **Layer 2, the JVM's check.** HotSpot's own machine code shows it: **with the sizes stamped into each instance of `mul` as constants, C2 leaves no range check in the product's inner loop** and unrolls it four times; with the same loops and the sizes passed as values, it keeps the check of every read whose stride is a size; in slice 3's N as built it keeps both checks at every multiply-add. The `double[]` is already exactly the size (slice 3's layout), but C2 makes nothing of that: a test of the exact lengths changes no check. **Worth: the kernels' own time halves** (0.77 → 0.43 ns a multiply-add in C4, 0.93 → 0.42 in C5; every round), of which the elimination itself is 0.11 to 0.14 ns; **on the step that is 0.07 to 0.09 ms, about 1.5 %, below what the step's timing resolves** (−0.07 ms and −0.24 ms, mixed), because under N the product is 0.16 ms of a 4.5 to 5.8 ms step.
4. **On the Fortress leaf** (slice H's pass, the product still Fortress) C2 removes no check as slice H built it. It does remove them, in the instances whose operands have one layout, once the counters are `int`s (rule i with Z) **and** the store's access is plain; those two changes are worth far more than the checks: plain access −1.2 to −1.9 ms, the int counters −0.5 to −0.7 ms, while turning C2's eliminations off moves the step by less than the spread.
5. **Which design to build on: N.** It is the fastest by 1.6 to 2.7 ms at one thread over the best Fortress leaf measured here (section 2), and its loop is the one where the sizes' constants reach HotSpot whole. The sizes pay there in the kernel and not in the step; what pays in the step, once N is in, is layer 1 on C5.

Figures: the fastest steady step and Adam together (steps 100 to 300 of a 300-step run), the median over the rounds of the paired differences, `summary.py`; one thread unless said.

| | C4, 1 thread | C5, 1 thread |
|---|---|---|
| layer 1 on N, the proven sites by `get` | −0.12 ms (−2.7 %), mixed | **−1.12 ms (−19.4 %)**, 7 of 7 |
| layer 1 on N, the upper bound | −0.10 ms (−2.1 %), mixed | **−0.98 ms (−16.9 %)**, 7 of 7 |
| layer 2 on N, the sizes stamped: the step | −0.07 ms (−1.6 %), mixed | −0.24 ms (−4.2 %), mixed |
| layer 2 on N: the kernels alone | **−43 %**, 3 of 3 (0.158 → 0.087 ms a step) | **−50 %**, 3 of 3 (0.166 → 0.074 ms a step) |

## 2. The base, and why N

The two candidates, timed again here on one floor (rounds 1 to 3):

| entry | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| F1, the floor | 13.90 | 19.94 | 13.73 | 15.23 |
| F1 + Lv + U + Z + p (slice H's best) | 9.95 | 15.55 | 9.79 | 12.43 |
| F1 + Lp + U + Z + p + i (the same leaf, plain access, int counters) | 7.19 | 12.30 | 7.70 | 12.61 |
| F1 + Lv + N (slice 3) | 4.54 | 5.77 | 5.80 | 7.06 |

- N is 67.8 and 55.8 % off the floor at one thread, every round (F-500 has 68 and 55); slice H's best is 28.3 and 30.1 % off (F-500: 33 and 30).
- The Fortress leaf with the brief's own recipe for layer 2 (plain `int` counters, plain access, the sizes as constants in rule r's index arithmetic) reaches 49.7 and 43.9 % off the floor. N with stamped kernels is still 2.65 and 1.56 ms faster than it, every round.
- In N the product is one loop nest in `int`s over `double[]`s, so what stands between HotSpot and the elimination is only what the sizes can give. In the leaf, three other things stand there first (section 5).

So both layers are measured on N, each against N on the same floor; layer 1 also on the floor alone; and the leaf is looked at for HotSpot's verdict and the cost of what it needs.

## 3. Layer 1: the library's check

### Where `offset` runs

`run.sh … <variant>cnt` counts each call at the entry of every trait's `offset` (the springboards' static `offset`, through the hook after the expansion) and samples the callers' frames one call in 97; `sites.py` gives the calls a step, the long run less the short one (`offset-sites-c5.txt`, `offset-sites-c4.txt`):

    c5: offset: 114489 calls a step            c4: offset: 39785 calls a step
       49140  42.9 %  ArrayAlgebra:61  read  rank 2      12174  30.6 %  FlatArrays:25   read  rank 1
       17843  15.6 %  ArrayAlgebra:16  read  rank 1       8381  21.1 %  FlatArrays:24   read  rank 1
       11441  10.0 %  ArrayAlgebra:41  read  rank 1       4195  10.5 %  FlatArrays:30   read  rank 1
        8390   7.3 %  ArrayAlgebra:20  read  rank 1       4190  10.5 %  FlatArrays:173  write rank 1
        5786   5.1 %  ArrayAlgebra:87  read  rank 2       4190  10.5 %  FlatArrays:173  read  rank 2

Over 99 % of the calls are at lines of the two vocabularies; no site is a line of the library or a model line. Under N, C5 makes 104,169 calls a step (`offset-sites-c5-LvN.txt`).

### What the sizes prove, and how a compiler would prove it

Read at each site (not built):

| class | the index | example | C5's calls | C4's calls |
|---|---|---|---|---|
| A, a range written with the size | bound by `for i ← 0#n`, the array a `Vector⟦T,n⟧` or `Matrix⟦T,r,c⟧` with `n`, `r`, `c` the same sizes in written form (P-55) | `for j ← 0#c do out[i,j] := y[j]` (`ArrayAlgebra.fss:91`, `:96`) | 7 % | 0 |
| B, a tabulator's index | the parameter of a function given to `tabulatedVector⟦T,n⟧`, `tabulatedMatrix⟦T,r,c⟧`, `tabulate` or `ivmap` | `tabulatedVector⟦RR64,n⟧(fn i ⇒ a[i] / b[i])` (`ArrayAlgebra.fss:20`, `FlatArrays.fss:24`) | 48 % (21 of the 48 need A as well: `m[i,l]` at `:61`) | 77 % |
| C, arithmetic on indices | a sum, product, quotient or remainder of indices and sizes; a counter | `b.m[(i ÷ r) c + l, j]` (`ArrayAlgebra.fss:61`), `out[off + i nc + j]` (`FlatArrays.fss:173`) | 29 % | 11 % |
| D, an index read from data, or a parameter | | `k[i]` in `Select.get` (`ArrayAlgebra.fss:41`), `m[i,j]` in `row(m, i)` (`:87`), `m[i,j]` of an unsized `Array⟦RR64,(ZZ32,ZZ32)⟧` (`FlatArrays.fss:173`) | 16 % | 12 % |

- **The proof belongs in the checker.** Only there are the array's static type and the sizes' written forms known. A `for` loop reaches the checker already desugared to `exp.loop(fn x ⇒ body)` (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:366`, the comment at `PreDisambiguationDesugaringVisitor.java:425-431`), so classes A and B are one rule there: a function literal given to an operation that applies it only to the indices of a range it names (`(lo#n).loop`, the tabulators) has a parameter known to lie in `lo#n`. The checker types the subscript at `scala_src/typechecker/impls/Functionals.scala:2209`, with the receiver's type in hand: where the receiver is a `ReadableArray1⟦T,b0,s0⟧` or `Array2⟦T,b0,s0,b1,s1⟧` and each subscript is such a parameter with `lo = b` and `n = s` in written form, it marks the node.
- **The emission belongs in the subscript's desugarer**, after the checker (`compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:75`): a marked subscript becomes `a.get(i - b0)` or `a.put(…)` in place of the call of `opr[]`. The code generator sees no subscript (`compiler/codegen/CodeGen.java:7088`, "Should not be a subscriptExpr here in codegen!").
- **The loader's pass cannot prove it**: in the expanded bytecode the index is an `FZZ32` argument of a closure's `apply`, and nothing says what range called it. It can only use sizes (layer 2).
- **For class A the rule is self-contained**: `0#n` is in the source. **For class B it needs a promise of the library**: that `tabulatedVector⟦T,n⟧` applies its function inside `0#n`. Nothing in the tree states one; a table in the checker, or a type for the function's parameter, would. That is a design choice (question 2).
- Walk does not run the checker (P-12), so walk keeps every check; a proven check never fires, so the two paths agree.
- **The product's leaf "over sizes that the matrices' types fix"**: the library makes no check there today. Its indices are the recursion's block bounds, values of the run (`mm(0,s0,0,s1,0,s2)` and its partitions, `FortressLibrary.fss:3170` on), in range by an invariant of the recursion that no written-form rule reaches. Under N the loops run over `0#s0`, `0#s1`, `0#s2` themselves, and the proof is HotSpot's (section 4).

### What was built to measure it

- **O, the upper bound** (`offset-unchecked.patch`): the six check lines of the three `offset`s (`FortressLibrary.fss:2635`, `:2950-2951`, `:3433-3435`) not made; the call, the subtraction and the tuple stay. The one library compiled again with it.
- **G, the proven sites** (`proven-c5.patch`, `proven-c4.patch`, on scratch copies of the two vocabularies, laid out as the programs `c5g` and `c4g`): each site of classes A and B reads by `get` or writes by `put`, 9 lines of `ArrayAlgebra.fss` and 11 of `FlatArrays.fss`, as the checker's rule and the desugarer would compile them. `offset` keeps its check. The calls left: 51,209 a step in C5 (55 % fewer) and 9,017 in C4 (77 % fewer) (`offset-sites-c5g.txt`, `offset-sites-c4g.txt`).

### The numbers

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| on the floor, the upper bound: (F1, O) − F1 | +0.31 (+2.2 %) [3; +0.25 to +1.05; all +] | −1.18 (−5.9 %) [3; all −] | −0.06 (−0.4 %) [3; −2.22 to +0.21; mixed] | +1.52 (+10.0 %) [3; mixed] |
| on the floor, the proven sites: (F1, G) − F1 | +1.04 (+7.5 %) [3; +0.12 to +1.90; all +] | −1.35 (−6.8 %) [3; all −] | −0.44 (−3.2 %) [3; −0.92 to −0.19; all −] | +0.16 (+1.0 %) [3; mixed] |
| **on N, the upper bound: (N, O) − N** | −0.10 (−2.1 %) [7; −0.41 to +0.10; mixed] | −0.42 (−7.2 %) [7; mixed] | **−0.98 (−16.9 %)** [7; −1.78 to −0.20; all −] | −0.64 (−9.0 %) [7; mixed] |
| **on N, the proven sites: (N, G) − N** | −0.12 (−2.7 %) [7; −0.55 to +0.05; mixed] | −0.55 (−9.5 %) [7; mixed] | **−1.12 (−19.4 %)** [7; −1.64 to −0.46; all −] | −1.05 (−14.9 %) [7; mixed] |
| on N with the stamped kernels: (N, k, G) − (N, k) | +0.00 [7; mixed] | −0.18 (−3.5 %) [7; mixed] | −0.90 (−16.0 %) [7; −1.54 to +1.33; mixed] | −0.65 (−9.3 %) [7; all −] |

- **The gain is in the step, not in Adam.** By the step alone, C5 on N: −0.90 ms (O) and −1.03 ms (G), every round, 24 and 28 % of a 3.7 ms step; by Adam alone −0.02 and +0.10 ms, mixed (`times-summary.txt`). Adam's sites are rank 1 (`:16`, `:20`, 26,000 calls a step, all of class B, all gone under G), and they cost nothing measurable.
- So the cost is the rank-2 `offset`: about 67,600 calls a step in C5 and about 7,200 in C4, which is why C4 shows nothing. One millisecond over 67,600 calls is about 15 ns a call. O and G gain alike though G removes only half of the rank-2 calls; the cause was not looked for (no inlining log taken): section 8.
- On the floor the same millisecond is 7 % of the step and inside the rounds' spread; C4's +1.04 ms under G (three rounds, one sign) has no explanation here and is not repeated on N.

## 4. Layer 2: the JVM's check, on N

### What was built (`sized-kernels.patch`: `runtimeSystem/SizedBounds.java`, 332 lines, and one line of slice 3's hook)

- **The `double[]` at exactly the size**: slice 3's layout already makes it so (`new double[n]` for `PrimitiveArray⟦RR64,n⟧`, the `n` of a matrix being its `s0 s1`); a gathered operand is `new double[rows cols]`.
- **A kernel for each layout of the two operands** (`kDD`, `kDT`, `kTD`, `kTT`: each operand a row-major `double[]` or one read transposed), `int` counters, the unit strides written as 1, the other strides the sizes. A step runs 16 `DD` and 7 `TD` products in C5, 41 and 6 in C4; no `DT` or `TT`.
- **The variants.** `LvN`: slice 3's `RR64Ops.mul` as built, one loop whose four strides are values of the run. `LvNo`: that loop behind this probe's dispatcher (for the timer). `LvNs`: the four kernels, the sizes passed as arguments. **`LvNk`: the hook copies the dispatcher and the four kernels into each expanded instance of `Matrix`'s `mul` and replaces each load of `n0`, `n1`, `n2` by that instance's `s0`, `s1`, `s2` as constants** (7 instances in C5, 9 in C4). `LvNx`: `LvNk`, each kernel first testing that its three arrays have exactly the lengths `s0 s1`, `s1 s2`, `s0 s2`.

### HotSpot's evidence

**The method.** Each variant ran once with `-XX:CompileCommand=print,*.<method>` and `-XX:-TieredCompilation` (the diagnostic options are already unlocked in this container's `_JAVA_OPTIONS`). The JDK has no `hsdis`, so HotSpot prints each compiled method as a `[MachCode]` block of hex words; `disasm.py` turns each C2 block into bytes, disassembles it with `objdump -D -b binary -m i386:x86-64`, finds the innermost loops that hold a floating-point multiply (the product's inner loop, and the pre- and post-loops that C2 splits off it), and lists each unsigned compare-and-branch out of the loop. **Why it shows what it claims**: it is the code that runs, not a log of intentions; on x86-64 C2 compiles a range check as `cmp index, length; jae` to a stub outside the loop, and the loop's own exit as a signed `jl`/`jge`, so an inner loop with no unsigned exit has no range check, and the count of multiplies in it is the unrolling. Its limits: one run a variant; the on-stack-replacement compiles, which C2 makes in the middle of a first long loop and then replaces, are left out; an unsigned compare can also be an allocation's limit test, which is said where it occurs.

The inner loop of the product, per normal C2 compile (`jit/`; C5, 60 steps):

| variant | the inner loop | range checks in it |
|---|---|---|
| `LvN`, slice 3's loop (`RR64Ops.mul`) | 32 instructions, 2 multiplies | **4: both reads, at every multiply-add** |
| `LvNs`, `kDD`, sizes passed | 57 instructions, 4 multiplies | **4: one a multiply-add** (inferred: the read of `b[k n2 + q]`, whose stride is a size; `a[pa + k]` has a unit stride) |
| `LvNs`, `kTD`, sizes passed | 42 instructions, 2 multiplies | **4: both reads** (both strides are sizes) |
| **`LvNk`, `kDD` and `kTD`, sizes stamped** (10 compiles, sizes 16,16,16 to 64,16,16) | 17 to 20 instructions, 4 multiplies | **0**, in the main loop and in the post-loop |
| `LvNx`, the exact lengths tested | 17 to 20 instructions, 4 multiplies | 0; and the same 10 unsigned compares in the whole method as `LvNk` |
| `LvNk` with `-XX:-UseLoopPredicate` | 17 instructions, 4 multiplies | 0 in the main loop, 2 in the post-loop |
| `LvNk` with `-XX:-RangeCheckElimination` | 18 instructions, 4 multiplies | 0 |
| `LvNk` with both off | 30 instructions, 4 multiplies | **4** |

The stamped kernel's main loop for 16 by 16 by 16 (`jit/c5-LvNk-kDD-16-16-16.listing.txt`): the strides are shifts, the bound is the constant, and nothing is compared but the counter:

    mov    ebx,esi
    shl    ebx,0x4
    vmovsd xmm1,QWORD PTR [rax+rbx*8+0x190]
    vmulsd xmm1,xmm1,QWORD PTR [r8+rsi*8+0x28]
    …  (three more loads and multiplies)
    vaddsd xmm0,xmm0,xmm4 … vaddsd xmm0,xmm0,xmm1
    lea    ebx,[rsi+0x4]
    cmp    ebx,0xd
    jl     0x7f129c906fc0

- **Which optimisation.** Loop predication hoists the checks out of the `k` and `q` loops to a few compares once per row (`cmp r13d,r8d; jae` before the loops, against the array's length loaded from its header); with predication off, C2's range-check elimination splits the loop and clears the main part; with both off the checks are back. Both need the index to be the counter times a **constant** plus a loop-invariant term, so a stride that is a size passed at run time defeats them (`LvNs`), and a stride that is a size written into the class does not (`LvNk`). That is what the size in the type gives.
- **The exact length gives nothing.** In `LvNx` the method tests `cmp r11d,0x100; jne` on each array at entry and then still compares each row's first and last index against the loaded length: C2 does not carry "this array's length is 256" from a test to a later access. So the checks go once per row (16 to 64 times a product), not to zero, whatever the store's length is known to be.
- **One instance keeps a compare per result element**: at sizes 16, 4, 16 (C4), C2 unrolls the three-iteration inner loop away and two unsigned compares stay in the `q` loop (`jit/c4-LvNk.txt`); the other 12 inner loops of C4's kernels have none.

### What it is worth

The kernels alone (`ktime.sh`: `SizedBounds`' timer, two `System.nanoTime` calls around each product's kernel, the products of steps 100 to 300; three rounds; `kernel-times.txt`):

| entry | C4: ns a multiply-add | C4: kernels, ms a step | C5: ns a multiply-add | C5: kernels, ms a step |
|---|---|---|---|---|
| `LvNo`, slice 3's loop | 0.774 | 0.158 | 0.927 | 0.166 |
| `LvNs`, sizes passed | 0.908 | 0.185 | 0.907 | 0.163 |
| **`LvNk`, sizes stamped** | **0.425** | **0.087** | **0.415** | **0.074** |
| `LvNk`, C2's two eliminations off | 0.547 | 0.111 | 0.574 | 0.103 |
| `LvNx`, exact lengths tested | 0.500 | 0.102 | 0.418 | 0.075 |

(203,776 multiply-adds in 47 products a step in C4; 179,200 in 23 in C5.)

- Stamped against slice 3's loop: −0.335 ns (−43.3 %) and −0.466 ns (−50.3 %), every round. Stamped against the sizes passed: −53 and −54 %, every round. A kernel per layout with the sizes passed gains nothing by itself (+17 % in C4, every round; −7 % in C5, mixed).
- The elimination's own part, by the flags on the stamped kernels: +0.108 ns (+25 %) and +0.142 ns (+34 %) with both off, every round. The rest of the stamped kernels' gain is the constants' other effects (shifts for strides, a constant trip count, four-fold unrolling). The flags on slice 3's loop, where C2 eliminates nothing: +0.034 and +0.030 ns, the flags' effect on everything else.
- **On the step**: (N, stamped) − N is −0.07 ms (−1.6 %) [7; −0.33 to +0.15; mixed] for C4 and −0.24 ms (−4.2 %) [7; −0.62 to +0.54; mixed] for C5 at one thread; −0.65 ms (−11.3 %) [7; all −] and −0.19 ms [7; mixed] at four. The kernels' 0.07 to 0.09 ms a step is what the timer says is there; the step's rounds cannot see it at one thread. C2's eliminations off on the stamped kernels: +0.13 and +0.38 ms, mixed.

## 5. The Fortress leaf (slice H's pass): HotSpot's verdict

The leaf's inner loop (`fn@3152`'s `int` entry, `apply%ZZ32`; `jit/*-leaf.txt`):

| variant | inner loops with a multiply | with no unsigned compare-and-exit | instructions a multiply-add |
|---|---|---|---|
| F1 + Lv + U + Z + p (slice H's best) | 13 | **0** | 115 to 303 |
| F1 + Lp + U + Z + p (plain access, counters in cells) | 7 | **0** | 91 to 251 |
| **F1 + Lp + U + Z + p + i (plain access, int counters)**, C5 | 13 | **3** (sizes 16,16,16 first compile; 64,16,16; 16,16,27) | **19 to 21** in those; 35 to 235 in the others |
| the same, C4 | 15 | **5** | 18 to 21 in those |
| the same with C2's two eliminations off, C5 | 13 | 0 | 28 to 35 in the tight ones |

- **Three things must hold before C2 eliminates in the leaf**: the counters `p`, `q`, `r` are `int` slots (rule i; as `ZZ32` cells with a volatile field they make no counted loop); the element access is `daload` (form p; form v's `VarHandle` access with the transaction asked at each element keeps every check); and the strides are constants, which rule r already writes from the sizes in the type's name (`i c + j`).
- Then C2 clears the inner loop in the instances of the leaf whose two operands have one layout in the profile. An instance that also reads through a view keeps the call path and its checks; some unsigned compares counted there are the limit tests of the boxes those reads allocate (`cmp r10,[r15+0x1d8]`).
- **Their worth** (three rounds): plain access on slice H's best −1.94 ms (−19.5 %) and −1.18 ms (−12.1 %), every round; the int counters on plain access −0.46 ms (−5.9 %) and −0.73 ms (−8.4 %), every round; the elimination itself, by the flags, −0.05 and +0.12 ms off-minus-on at one thread, mixed, and +1.83 and +0.94 ms at four, mixed. The plain access is F-498's price of the store's semantics again, now on the unboxed leaf. Rule i gained here where slice H found it mixed under form v.

## 6. The values

- **The quick checks, compiled, 7 of 7** at one and at four threads for every program and variant timed: C4 and C5 under `base`, `O`, `LvN`, `LvNo`, `LvNs`, `LvNk`, `LvNx`, `LvNO`, `LvUZp`, `LpUZp`, `LpUZpi`; `c4g` and `c5g` under `base`, `LvN`, `LvNk`: 64 runs, each `VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS`, rc=0 (`checks.sh <tree> c5:base c4:base c5:O … c4:LpUZpi`, one line a run, as `10:21:20 c5g base t1 VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS rc=0  lines against the floor's: same`; the last 12 runs, `LvNo` and again `LvNk`, C5's `LvNs` and C4's `LvNx`, are of the shadow built again with the timer).
- **Their lines are the floor's, byte for byte**: `checks.sh` sets each run's lines beside the floor's own run at the same thread count, the machine, variant, total and JVM lines and the `(… ms)` cut: "same" in all 64, the two losses and the differences from the goldens included (`batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 … diff 4.440892098500626E-16 PASS`).
- **Every timed run** printed the goldens' losses at steps 1 and 2, 3.365966947584851 and 3.4242727838717717, and ended rc=0: `summary.py`'s last line, '348 runs read; 0 not at the goldens or not rc=0'; the 36 timer runs ended rc=0.
- `unboxed-store/StoreCheck.fss` compiled and ran under `LvNk`, `LvNx`, `O` and `LpUZpi`: 'VERDICT: 0 FAIL -- ALL PASS'.
- The kernels add each element's products from left to right over the inner index, the first added to nothing, as `RR64Ops.mul` and the library's leaf do; G reads the same element that the subscript reads.

## 7. How it was run, the machine, the loads

- **The scratch** (`<tree>/tmp/sb`, rebuilt, the earlier probes' being gone): `lib-base`, a copy of the tree's `caches-one`; `lib-O` and `lib-Z`, the one library compiled again with `offset-unchecked.patch`, and with slice 2's `unbox.patch` under `-Dfortress.probe.unbox.z=true`; the shadow `LH`, slice 3's two patches, slice H's `loader-unbox.patch` and `sized-kernels.patch`, first on the class path; the programs `c4`, `c5`, `c4g`, `c5g`, linked against `lib-base`. A variant is a library, the shadow and JVM properties (`run.sh`, its header).
- **The floor's entry runs with the shadow on the class path and every property off**: the hooks return their bytes unchanged.
- **The timed runs**: `session.sh`, 300 steps, each round C4 then C5, one then four threads, the entries one after another, so the pairs are inside a round. Rounds 1 to 3, all 17 entries, 10:36 to 11:24 UTC; rounds 4 to 7, the 9 entries on N, 11:26 to 11:52. The timer's three rounds 11:54 to 12:00. Every run at `nice -n 19`, one JVM at a time.
- **Beside the batch**: each timed run waited until no `java` or `ant` process of `/home/user/fortress`, and no `mg-run.sh`, `mg-compiled.sh` or `suite-compiled`, was seen twice 3 s apart. Two runs ended beside such a process (`time-c4-t4-F1-r1`, `time-c4-t4-O-r1`) and are in the tables. The runs for the counts and for the machine code are not timed runs and did not wait.
- **The machine**: 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.30GHz' (cpu family 6, model 173, cpu MHz 2300.000), boot 2026-12-12 02:08:46; about 15 GB, no swap; OpenJDK 25.0.5.1+2-1-24.04.1-Ubuntu; `FORTRESS_THREADS` 1 and 4.
- **The loads** at the runs' starts: 0.7 to 4.2, median 2.0, in the timed sessions; 1.6 to 3.0 in the timer's. The session's process was stopped once, between the sessions and the timer; no run was cut by it, and the value checks interrupted then were run again whole.
- Rough figures, as asked: four-thread figures are rougher than one-thread ones, and the medians of the steps rougher than the minima (`times-summary.txt` has all four tables).

## 8. What the probe leaves out

- **No proof was built.** The sites were classified by reading, and the proven ones rewritten by hand in scratch copies of the vocabularies; the checker's rule, its mark and the desugarer's emission are described, not written.
- **Why the rank-2 `offset` costs about 15 ns, and why the upper bound and the proven sites gain alike**, was not looked for: no inlining log, no allocation recording. Inferred, not measured: without its checks `offset` is small enough to be compiled into its caller and its tuple goes.
- **Only the product's kernels** for layer 2. Adam and the row lift, the largest parts of the step under N (F-500), are boxed code over `T`: their element reads are single calls of `PrimitiveArray.get`, where a range check has no loop to be hoisted from. Nothing here unboxes them.
- **Only `RR64`, only the layouts of N** (a `__DefaultMatrix`, a `TransposedMatrix` of one, anything else gathered), and the stores' dropped semantics of slices 3 and H (F-497): N's loops and form p take no part in a transaction.
- **HotSpot's verdict is of one run a variant**, on this JDK's default flags with tiered compilation off for the print; C5 for every variant, C4 for `LvN`, `LvNk` and the leaf.
- **The floor's layer-1 figures** are inside the spread; three rounds.
- **The class loader's cost of the copies** (five methods more in each instance of `mul`) was not measured; a run loads 7 to 9 such instances.
- The gate was not run; nothing is in the tree.

## 9. What each layer needs that the tree lacks, and its size

Sizes are estimates; nothing here was built for real.

- **Layer 1** needs nothing of the array decisions. It lacks: a fact in the checker about a function literal's parameter (none exists); the promise for the tabulators (question 2); a mark on the subscript node, or its rewriting in the checker. **1 rung** for class A alone (the checker's rule at `(lo#n).loop`, the desugarer's `get` and `put`, tests on both paths), which reaches 7 % of C5's calls and none of C4's; **1 to 2 more** for class B after the decision on the promise, which with A reaches 55 and 77 %. Or no rung of the compiler: the vocabularies read by `get` where their authors know the range, as the library's own code does (question 1).
- **Layer 2 on N** needs N first: the `double[]` store reachable from Java (the loader's layout, 4 to 6 rungs in `PLAN.md`, section 4, or another way of decision A) and the product as a Java operation (B2, a rung for each family of operations, there). On top of it, **1 rung**: the loader copies the kernels into each instance with its sizes (130 lines here), with the store's semantics kept. It also needs the layouts to be few: a view of a program's own is gathered.
- **Layer 2 on a Fortress leaf** has no rung of its own: C2 does it once the leaf has plain `int` counters, plain element access and constant strides. Those are slice H's pass with rules i and r and Z (12 to 16 rungs in `PLAN.md`, section 6) and the decision on the store's semantics (F-498).

## Decisions

1. **The base is N**, for the reasons of section 2. The brief left the judgement to the probe. Alternative: slice H's U + Z + p; it was timed and its machine code read (section 5), not used as the base.
2. **Layer 2 is a kernel per layout, copied by the loader into each instance with the sizes as constants**, rather than one kernel relying on C2 to inline it into each instance: the copy makes the constants certain. `LvNs` separates the layouts' part from the constants'.
3. **Layer 1 is measured by an upper bound (O) and by the proven sites rewritten by hand (G)**; the proof is described. Building the checker's rule was outside a probe's reach in one session.
4. **HotSpot's evidence is its machine code**, read with `objdump`, and the two flags for the worth; `-XX:+LogCompilation` was not used, since it records the checks at parse time, before the loop optimisations.
5. **The figure is the fastest steady step**, as the earlier slices; the step alone and Adam alone were added to tell layer 1's part.
6. **A timer inside the dispatcher** was added after the first rounds showed that the step cannot resolve the kernels; rounds 1 to 7 ran before it, the timer's runs after, on the shadow built again (its values checked again).
7. **Rounds**: three for all entries, seven for the entries on N, whose pairs changed sign in three.
8. **The two runs that ended beside a process of the batch are kept**: both are four-thread floor runs of round 1, and no claim rests on them.

## Defects

None measured in the tree. Read, not a defect of today's behaviour: `CodeGen.forSubscriptExpr` throws at its fourth line and the 30 lines after it never run (`compiler/codegen/CodeGen.java:7088`); no run shows it, since the desugarer leaves no subscript.

## Sentences of the specification made false

None: no file of the tree changes.

## Points to report

- **The scratch copies of the two vocabularies were edited** (`proven-c5.patch`, `proven-c4.patch`): 9 and 11 lines read by `get` or write by `put`. No model line and no file of the tree changed.
- **The brief's premise of two checks per element read** holds for a subscript only; the product's reads make one (answer 1).
- **A wait and a restart**: the first timed session waited 30 s before each run, which was cut to 6 s after 11 runs; the session's process was stopped once (section 7).

## For FACTS

1. **In microGPT's compiled step, every call of the library's bounds check `offset` comes from the programs' vocabularies, and the library's matrix product makes none.** On the compiled path, floor F1: 114,489 calls a step in C5 and 39,785 in C4, over 99 % at lines of `ArrayAlgebra.fss` and `FlatArrays.fss` that subscript with `a[i]` or `m[i,j]`; `Matrix.mul` and the element-wise closures read by `get` (`Library/FortressLibrary.fss:2405`, `:3152-3168`). Limits: counted on one run pair a program, one call in 97 sampled for the sites; under N, C5 makes 104,169. The choice it guards: a design that removes "the library's check" from the product's reads removes nothing. Numbers: 114,489 and 39,785 calls a step, against 438,384 and 496,752 reads of the product (F-499). Evidence: measured, a counter at the springboards' `offset` put in by a scratch class-loader hook (`sized-bounds/sized-kernels.patch`, `sites.py`). Detail: `perf-probes/sized-bounds/REPORT.md`, "3. Layer 1: the library's check", "Where `offset` runs".
2. **The static sizes prove 55 % of C5's and 77 % of C4's calls of `offset` in range, and removing them takes about 1 ms (17 to 19 %) off C5's compiled step on slice 3's N and nothing measurable off C4's.** Two rules give the proof: an index bound by a range written with the array's size (7 % and 0), and an index that is the parameter of a function given to a tabulator of that size (the rest). The gain is in the rank-2 `offset` (about 67,600 calls a step in C5, 7,200 in C4); the rank-1 sites cost nothing measurable. On the floor the gain is inside the spread. Limits: the proof is not built; the sites were classified by reading and rewritten by hand in scratch copies of the vocabularies; why a rank-2 `offset` costs about 15 ns was not established. The choice it guards: the vocabulary's subscripts, not the product, are where the library's check costs. Numbers: (N, proven sites) − N: −1.12 ms (−19.4 %), 7 rounds of one sign, C5; −0.12 ms, mixed, C4; the upper bound −0.98 and −0.10 ms. Evidence: measured, `session.sh`'s rounds 1 to 7 on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), boot 2026-12-12 02:08:46, JDK 25.0.5, `nice -n 19`, loads 0.7 to 4.2; the quick checks' lines the floor's. Detail: the same section, "The numbers" and "What the sizes prove".
3. **C2 removes the JVM's range checks from the matrix product's inner loop only where the strides are constants, which the sizes stamped into each instance of `mul` give; it makes nothing of a `double[]` of exactly the size.** On the compiled path with slice 3's N: in its loop as built both reads keep a check at every multiply-add; with a kernel per layout and the sizes passed as values the read whose stride is a size keeps it; with the kernels copied into each instance and its sizes as constants no check is left in the inner loop, which is unrolled four times, the checks hoisted to a few compares a row by loop predication (or cleared by range-check elimination with predication off); a test of the exact lengths at entry changes none of them. The kernels' own time halves (0.77 → 0.43 and 0.93 → 0.42 ns a multiply-add, every round; the elimination's part 0.11 to 0.14 ns), which is 0.07 to 0.09 ms of a 4.5 to 5.8 ms step, below what the step's timing resolves. Limits: JDK 25.0.5, C2 with tiered compilation off for the print, one run a variant; `RR64` and N's layouts only; scratch patches. The choice it guards: a Java product shared by all sizes, as N was built, keeps its range checks; and no work on the store's length helps. Evidence: HotSpot's machine code (`-XX:CompileCommand=print`), disassembled with `objdump` (`sized-bounds/disasm.py`, `jit/`); the timer and the timed pairs, same machine. Detail: `perf-probes/sized-bounds/REPORT.md`, "4. Layer 2: the JVM's check, on N".
4. **In the Fortress leaf under slice H's pass, C2 removes no range check until the leaf's counters are `int` slots and the store's access is plain; then it clears the inner loop of the instances whose operands have one layout.** As slice H built it (form v, counters in cells) every inner loop keeps its compares, 115 to 303 instructions a multiply-add; with rule i, Z and form p, 3 of 13 inner loops in C5 and 5 of 15 in C4 have none, at 18 to 21 instructions. Plain access takes 1.2 to 1.9 ms (12 to 20 %) off slice H's best at one thread, and the int counters on it 0.5 to 0.7 ms (6 to 8 %), every round; the eliminations themselves move the step by less than the spread. That leaf is still 1.6 to 2.7 ms slower than N with stamped kernels. Limits: three rounds; form p drops the store's volatile access and its transaction test (F-498). Evidence: the same machine code and sessions. Detail: `perf-probes/sized-bounds/REPORT.md`, "5. The Fortress leaf".
5. **A `for` loop reaches the compiled checker as `exp.loop(fn x ⇒ body)`, and a subscript leaves it as a `SubscriptExpr` that a later desugarer turns into the call of `opr[]`.** Read in the code (`compiler/desugarer/PreTypeCheckDesugaringVisitor.java:366`; `scala_src/typechecker/impls/Functionals.scala:2209`; `compiler/desugarer/AssignmentAndSubscriptDesugarer.scala:75`; `compiler/codegen/CodeGen.java:7088`); no run shows it. The choice it guards: a proof that an index is in range is a fact about a function literal's parameter, made in the checker and used by the subscript's desugarer; the code generator and the loader see neither the range nor the subscript. Detail: `perf-probes/sized-bounds/REPORT.md`, "What the sizes prove, and how a compiler would prove it".

## Commands

- `java … -XX:CompileCommand=print,*.<method> -XX:-TieredCompilation …` then `disasm.py <output> <method>`: HotSpot's code of a method without `hsdis`, its inner loops and their unsigned compare-and-exits; `--full N` prints one compile's listing, `--osr` includes the on-stack-replacement compiles.
- `-XX:-UseLoopPredicate -XX:-RangeCheckElimination`: both of C2's ways of removing a loop's range checks off (product flags on this JDK).
- `run.sh <tree> steps <prog> 1 <n> <label> <variant>cnt`, twice with two step counts, then `sites.py <short> <long> <steps between>`: the calls of `offset` a step by source line.
- `ktime.sh <tree> <rounds> <out> <label>=<variant>…` then `kernel-time.py <out>`: the product's kernels' own time.

## Rules for the skills

- A probe's script that is rewritten while a run of it is live breaks that run ('unexpected EOF' from the old process): write the new text to another file and `mv` it over. Evidence: `run.sh` here, once.
- `unzip` of a library jar fails on its long class names ('File name too long') and prints thousands of lines; list with `unzip -Z1` and read a class with `javap -cp <jar>`.

## Questions for the curator

1. **Who removes the vocabulary's checks.** Sources: the library's own code reads by `get` where it knows its range (`Library/FortressLibrary.fss:2405`, the team's, 2007 to 2012); the vocabularies subscript (the revival's programs); no decision on record covers it. (a) The checker proves the sites and the compiler reads by `get` (1 rung for ranges, 1 to 2 for tabulators): the vocabularies stay as written; C5's step loses about 1 ms on N. (b) The vocabularies read by `get` at those sites, as the library does: 9 and 11 vocabulary lines change, no compiler work, the same gain, and an out-of-range index there would no longer be reported by the library (the JVM's check remains under an unboxed store). (c) Neither. **(c) keeps the current behaviour.**
2. **The promise that a tabulator applies its function only inside its range**, which 48 % of C5's calls and 77 % of C4's need. (a) A table in the checker of the library's operations that keep it. (b) A type for the function's parameter that carries the size, so that the library states it. (c) None: only ranges written in the source are proved (7 % and 0). Nothing in the tree states such a promise today; **(c) keeps the current behaviour** of the checker.
3. **Whether a Java product, if decision B takes one, is stamped by the loader for each instance.** Without the stamp HotSpot keeps the range checks in the product's loop; with it the kernels' time halves, 1.5 % of the step. It costs a rung and five methods more in each instance of `mul`. Nothing of N is in the tree, so there is no current behaviour to keep.
4. **The store's plain access**, the question of `perf-probes/unboxed-store/REPORT.md`, "Questions for the curator", 3, again: on a Fortress leaf HotSpot's elimination, and 12 to 20 % of the step, depend on it.

## Files

- `REPORT.md`; `run.sh`, `checks.sh`, `session.sh`, `ktime.sh`, `mkpatch.sh`; `summary.py`, `kernel-time.py`, `sites.py`, `disasm.py`.
- Patches: `sized-kernels.patch` (the shadow's `SizedBounds.java` and one line of `InstantiatingClassloader.java`, over slice 3's and slice H's patches); `offset-unchecked.patch` (the one library, O); `proven-c5.patch`, `proven-c4.patch` (the scratch copies of the vocabularies, G).
- Derived tables: `times-summary.txt`, `kernel-times.txt`, `offset-sites-*.txt`; `jit/` (the inner loops of each variant's compiled product, and one listing).
