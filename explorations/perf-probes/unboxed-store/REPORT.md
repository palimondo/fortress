<!-- How microGPT's RR64 arrays can get a double[] store on the compiled path under the library's generic traits (array decision A), and where the arithmetic on the elements read can be unboxed (decision B): every way the library and the class loader offer, the smallest prototyped as a scratch patch with a second patch for B's part, and both measured on C4's and C5's compiled step with the speed probe's driver, on climb batch 40's merged and repaired run-2 tree (f3a61e53ab). A probe for the curator, 2026-12-11, by a delegated worker; preparation for P-84 and P-85, nothing recommended. Commands: run.sh beside this file. -->

# A double[] store for microGPT's RR64 arrays: the ways, and the smallest measured

Tree: `f3a61e53ab`, detached worktree `/home/user/fortress-punbox` seeded from `/home/user/fortress-base40b`, built (`ant compileAll`), the one library's fourteen jars compiled by `OneLibraryComponents.test` (`OK (14 tests)`), `FORTRESS_LIBRARY=one`. No file of the original tree is changed: the patches here are applied only to compile, and taken off again.

## 1. The answer

**The ways.** Every array of `RR64` that microGPT's programs make, whatever its trait (`Vector`, `Matrix`, `Array1`, `Array2`, `Array3`), keeps its elements in one object: a `PrimitiveArray[\T,n\]` held in the `mem` field of one of the library's four storing objects, `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` and `__DefaultArray3`, or returned bare by `array1`'s last arm (`Library/FortressLibrary.fss:2819`, `:3043`, `:3217`, `:3479`, `:2866`). `PrimitiveArray` holds its elements in a Java store behind the trait `JavaArrayStore` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-16`, F-333). So the store can be chosen at five levels (section 2):

| way | where the `double[]` is chosen | library | code generator | class loader | walk |
|---|---|---|---|---|---|
| W1 (prototyped) | in `PrimitiveArray`'s field, by the library's witness `typecase` | `NativeArray.fss` only | nothing | nothing | runs the same `typecase`; keeps its own store |
| W1b | in the Java store, by the first value written | nothing | nothing | nothing | nothing |
| W2 | in the four storing objects' fields, a mutable twin of `PrimImmutableRR64Array` | `NativeArray.fsi`/`.fss`, `FortressLibrary.fsi`/`.fss` | nothing | nothing | needs a `put` on its `double[]` store |
| W3 (A1 of the ways note) | in the generic factories, an `RR64` storing object through `cast` | `FortressLibrary.fss`, new objects | nothing | nothing | runs the same factories |
| W4 (A2) | a plain `RR64` factory beside the generic one, by dispatch | `FortressLibrary.fsi`/`.fss` | nothing | nothing | refuses the pair at load today |
| W5 (A3) | a factory name per element type, written in the model | `FortressLibrary.fsi`/`.fss`; model lines | nothing | nothing | runs it |
| W6 (A4) | the class loader, at the instance `PrimitiveArray⟦RR64,n⟧` | nothing, or a template | a mark, or nothing | the stub at `InstantiatingClassloader.java:168-172` | nothing; keeps boxes |
| W7 (A5) | a special type lowered by the code generator's table | a type outside the specification; model lines | a table entry and a Java class | nothing | needs a type of its own |

Under every way, a read of an element from a `double[]` makes a new `RR64` box and a write unboxes it. Where the arithmetic on the elements read stops being boxed is decision B (section 2): B0 the JIT alone, B1 the store's own natives at the library's sites (prototyped at the matrix product's leaves), B2 whole operations as natives, B3 the code generator's own unboxed values.

**The prototype.** W1 is the smallest: one witness `typecase` in `PrimitiveArray`'s field gives every `RR64` array of both programs a `double[]`, with no change to the code generator or the class loader (`store.patch`, called S below). `arith.patch` (B) is S plus B1 at the library matrix product's two leaves, `mma`'s and `mm`'s: the leaf hands its two operands to a native of the result's store, which reads, multiplies, adds and writes in `double`.

**The numbers**, C4h and C5h (the speed probe's hacked forms of C4 and C5, its drivers), one thread, 300 steps, three rounds, the variants in turn in each round; the machine loaded to 16 to 19 on 4 CPUs and every run at `nice -n 19` (section 7). Time is the median over steps 100 to 300 of step plus Adam, then the median of the rounds; "fastest" is each run's fastest steady step, the figure least moved by the load. Allocation is per step, from one JFR recording of 600 steps per variant.

| | C4h base | C4h S | C4h B | C5h base | C5h S | C5h B |
|---|---|---|---|---|---|---|
| step + Adam, median of rounds (ms) | 55.7 | 63.1 | 48.8 | 42.2 | 51.4 | 41.4 |
| against base, median of the rounds' differences | | +17.3 % | −13.1 % | | +21.2 % | −6.3 % |
| fastest steady step, median of rounds (ms) | 27.5 | 37.8 | 25.6 | 21.4 | 24.5 | 20.2 |
| against base, median of the rounds' differences | | +6.3 % | −8.5 % | | +14.5 % | −5.7 % |
| bytes allocated per step (MB) | 61.8 | 80.8 | 64.7 | 52.5 | 72.0 | 59.2 |
| number boxes per step (MB) | 32.2 | 49.6 | 35.3 | 32.0 | 51.6 | 38.5 |
| boxes' share of the bytes | 52.1 % | 61.4 % | 54.6 % | 61.0 % | 71.6 % | 65.0 % |
| of them `RR64` boxes (MB) | 12.7 | 29.3 | 16.4 | 12.9 | 31.0 | 18.6 |
| box construction's share of the time (sampled) | 9.4 % | 14.3 % | 13.3 % | 14.6 % | 17.8 % | 15.9 % |

- **The store alone (S) makes the step slower**, by 17 % (C4h) and 21 % (C5h) by medians, 6 % and 15 % by the fastest steps. It moves the `RR64` boxes from the writes to the reads: 16.6 and 18.1 MB more of them a step, about 0.7 million boxes of 24 bytes, so the JIT removed few of the boxes that a read makes. The store's own sampled share falls (14.6 → 7.7 %, 18.2 → 11.5 %); box construction rises.
- **The store plus the product's leaves in `double` (B)** is faster than the store alone by 15 % and 21 % (medians; 27 % and 20 % fastest), and than base by 13 % and 6 % (medians; 8.5 % and 5.7 % fastest). Its `RR64` boxes fall back to 16.4 and 18.6 MB a step, still above base's: the remaining reads, of the leaves' operands and of the element-wise operations, make boxes.
- So decision B's part, S to B, is larger than the store's own part, base to S, which is negative. The rounds spread widely under this load (section 4): read every figure as rough.

**The values.** With S and with B, both quick checks pass 7 of 7 compiled, at the same losses and the same differences as base (section 5). `StoreCheck.fss` (18 values at `RR64`, `ZZ32` and `String`, of ranks 1 to 3, worked out by hand) passes compiled and under walk, at base, S and B.

**Decisions not taken, for the curator** (section "Questions for the curator"): decision A's way (W1 to W7); decision B's place (B0 to B3); what an `RR64` store gives up that the boxed store keeps (transactions, a once-only initialisation, an error at an unwritten element); whether walk's arrays at `RR64` take a `double[]` too; whether the store lands before B.

## 2. The ways

### What every way works with

- **Where the elements live.** `NativeArray`'s `PrimitiveArray[\T, nat s0\]` holds `mem: JavaArrayStore = makeJavaArrayStore(s0)` and reads through `cast[\T\](mem.get(i))` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`). On the compiled path `JavaArrayStore` is the Java `FortressArrayStore`, an `Object[]` with volatile element access and transactional slots (`compiler/runtimeValues/FortressArrayStore.java`), reached through `nativeHelpers/arrayOps` (F-333). So the elements are in a Java object behind a trait, not in a field of the Fortress object: F-18's renaming, which gives no instance a `double[]` field, is not what keeps them boxed. The choice of the Java store is.
- **The one place.** The four storing objects each hold `mem: PrimitiveArray[\T,n\]` (`Library/FortressLibrary.fss:2819`, `:3043`, `:3217`, `:3479`), and `array1`'s last arm returns a bare `PrimitiveArray` (`:2866`). Every factory that the programs call reaches one of them: `vector` (`:2875`), `matrix` (`:3272-3273`), `array3` (`:3511`), `array1` and `array2` through their witness `typecase` (`:2856-2867`, `:3252`), `array[\E\](n)` through `array1` (`:2499`, `:2512`), the tabulated forms and every `replica`.
- **The device.** The library chooses by element type with a witness `typecase` and returns through `cast` (`array1`, `FortressLibrary.fss:2853-2867`, after `additiveIdentity`, `:3694`). The witness is a function value of type `() -> T` that is never called (`__thrower`, `:2851`).
- **An unboxed double on the compiled path exists only inside a Java helper.** The code generator boxes every number (F-11), so every `RR64` that Fortress code holds, the result of a read included, is a box: `FRR64.make` makes one from a `double` (`compiler/runtimeValues/FRR64.java:31`). A native that does arithmetic on stored elements without boxes must take the store and the index.
- **Walk** answers each `arrayOps` name with `interpreter/glue/prim/ArrayOps$<name>` over its own stores, an `AtomicArray` and a `double[]` (`JavaRR64ArrayStoreObject`), and refuses a name it lacks when it loads the library (F-333). So a new helper name needs a walk operation in every way that adds one.

### Decision A: what gives the RR64 arrays a double[] store

1. **W1, the store object chooses its Java store** (prototyped: `store.patch`). `PrimitiveArray`'s field becomes `typecase __witness[\T\] of () -> RR64 => __makeRR64ElementStore(s0) else => makeJavaArrayStore(s0) end`, with a private witness and a private binding in `NativeArray.fss`. The new Java store, `FortressRR64ElementStore`, extends `FortressArrayStore` (made non-final) over a `double[]`, so the field keeps its type and its trait; its `get` answers `FRR64.make(e[i])`, its `put` and `init` store the box's `double`.
   - Library: `NativeArray.fss`, 12 lines; no api changes. Code generator: nothing. Class loader: nothing. Java: one store class, one helper (`arrayOps.makeRR64Elements`), `FortressArrayStore` made non-final.
   - Walk: runs the same `typecase` and calls the new name; its operation answers with walk's boxed `AtomicArray`, so walk's arrays stay as they are (`StoreCheck` passes under walk, section 5). Walk could answer with its `double[]` store instead if its `get`, `put` and `init` accepted that store.
   - Reach: every `RR64` array of both programs. In C5h the sampled `Object[]` allocation falls from 0.8 % to 0.1 % of the bytes and `double[]` appears at 1.0 % (`jfr-c5h-base.txt`, `jfr-c5h-S.txt`, "allocation by class"); in C4h `Object[]` falls only from 0.80 to 0.73 MB a step, the rest being its other arrays and lists (not traced).
2. **W1b, the Java store chooses by the first value it receives.** `makeJavaArrayStore` returns a store that takes a `double[]` when its first element is an `RR64` box, as V8's elements kinds and PyPy's list strategies do. No library line, no code generator or class loader change, nothing in walk. It needs a way back to `Object[]` when another value arrives (an array at `Any` or `Number`), safe under parallel first writes and inside transactions. Not prototyped.
3. **W2, the storing objects choose.** Each storing object's `mem` becomes a trait-typed store (`Array1[\T,0,n\]`) made by a store factory with the witness `typecase`; at `RR64` a mutable twin of `PrimImmutableRR64Array` over `JavaRR64ArrayStore`, which has no `put` today (`FortressLibrary.fss:2542-2546`). Library: `NativeArray.fsi`/`.fss` (the new object), `FortressLibrary.fss` (four fields and the factory), `FortressLibrary.fsi` (the store's `put`). Code generator, class loader: nothing. Walk: a `putRR64` operation on its `double[]` store; walk's `RR64` arrays would then be unboxed too. Each element access goes through a trait-typed field. Not prototyped.
4. **W3, the factories choose (A1 of `reviews/array-design-ways.md`, section 3).** `vector`, `matrix` and `array3` return storing objects written for `RR64` through `cast`; `array1` and `array2` already reach `vector` and `matrix`. Library: three `RR64` storing objects and their `replica`, the three factories. Code generator, class loader: nothing. Walk runs the same factories; the ways note measured the device on both paths (`WayACast.fss`, `WayACastSized.fss`). Not prototyped here.
5. **W4, a plain `RR64` factory beside the generic one, chosen by dispatch (A2).** No `cast`. Walk refuses the pair when it loads the program (the ways note, `WayASpec.fss`; R-159, R-475). Not prototyped here.
6. **W5, a factory name per element type (A3).** The model names `rr64Vector` and the like; `vector[\RR64,s\]` stays boxed. Model lines change. Not prototyped.
7. **W6, the class loader chooses (A4, the team's direction: `compiler/optimization/Unbox.java`, the loader's stub at `runtimeSystem/InstantiatingClassloader.java:168-172`).** Since the elements are in the Java store, the loader's part at `PrimitiveArray⟦RR64,n⟧` would be to replace the call of `arrayOps.make` with W1's helper as it copies the template; the team's form, a class with a `[D` field, would first need the elements in the Fortress object. Library: nothing, or a template. Code generator: a mark naming the instances to specialise, or nothing. Loader: the rewrite. Walk: nothing; it instantiates in its evaluator and keeps its boxes. Not prototyped; F-18's statement, that no loader does it, still holds.
8. **W7, a special type (A5)**, as `ZZ32Vector` is lowered by the code generator's table: a type the specification does not have, named in the model; walk needs one of its own. Not prototyped.

### Decision B: where the arithmetic on the elements read is unboxed

- **B0, the JIT alone.** No change; C2's escape analysis removes a read's box where the read, the arithmetic and the write inline together (F-11). Measured with S: it does not, for most reads here (16.6 and 18.1 MB more `RR64` boxes a step, section 4).
- **B1, the store's own natives at the library's sites** (prototyped: `arith.patch`). `JavaArrayStore` gains `isRR64Elements()`, `mulRR64(i, x, y)` and `fmaRR64(i, x, y)` bindings (`FortressLibrary.fsi`, `.fss`), over `arrayOps` helpers that take `double`s; `NativeArray.fsi` exposes `PrimitiveArray`'s `mem`; `Matrix.mul` makes its result as `__DefaultMatrix` (what `matrix` makes), asks its store once whether it is an `RR64` element store, and at each leaf hands the two operands, read through their own `get`, to `fmaRR64` (`mma`) or `mulRR64` (`mm`). Code generator, class loader: nothing. Walk's store answers `isRR64Elements` with `false`, so walk keeps the generic leaves. Its reach: every library matrix product at `RR64`; not the programs' own products (C5h's `Blocks` product, the `Diag` objects' `mul`), nor the element-wise operations.
- **B2, whole operations as natives** (`dot`, `axpy`, the matrix product over `double[]`). It changes the algorithm as well as the boxes, which the leaf probe that the brief names measures. Not prototyped.
- **B3, the code generator's own unboxed values**: `RR64` locals and operators in `double`, an unboxed read on a store of static type `RR64`, a box only at a generic boundary. The largest change; nothing of it exists (F-11). Not prototyped.

## 3. The patches

- **`store.patch` (S, W1).** `NativeArray.fss` (the witness, the binding, the field), `FortressArrayStore.java` (non-final, a constructor for a subclass, `transaction()` visible to the package), `FortressRR64ElementStore.java` (new), `nativeHelpers/arrayOps.java` (`makeRR64Elements`), `interpreter/glue/prim/ArrayOps.java` (walk's `makeRR64Elements`, its boxed store). The new store mirrors the boxed store's access costs: volatile element access through a `VarHandle`, and the current transaction asked at each access. Its limits, each a semantic that the boxed store has (section "Questions for the curator", item 3): it refuses an access inside a transaction (`Transaction.TXReadSlot` and `TXWriteSlot` take an `Object[]`, `runtimeSystem/Transaction.java:216`, `:292`); an initialisation always writes and answers `true`, as both `RR64` stores of F-333 do, where `FortressArrayStore` keeps the first value; an element never written reads `0.0`, where `FortressArrayStore` raises `IllegalStateException` (`FortressArrayStore.java:48`).
- **`arith.patch` (B, W1 + B1).** All of `store.patch`, then the store's three operations on both stores (the boxed store answers `false` and refuses the two others), their helpers and walk's operations, the three bindings in `FortressLibrary.fsi` and `.fss`, `PrimitiveArray`'s `mem` in `NativeArray.fsi`, and `Matrix.mul`'s two leaves. `fmaRR64` computes `e[k] + x·y` with the product rounded first, as `res.get(a,c) + pr` does.
- **How they were run.** No build of the tree carries them. Their Java is compiled into a class-path shadow (`tmp/ub/shadow-<v>/classes`), first on the class path of each compile and run; their library components are compiled into a private copy of `caches-one` (`run.sh lib`), with the native wrapper of `arrayOps` made again; each program's private caches get the changed jars and wrapper (`run.sh overlay`). The programs' own jars are base's for all three variants: no program line changed.

## 4. The measurements

### Time (`run.sh <tree> session 3 300 base S B`, `session.py tmp/ub/out`)

    ## c4h at FORTRESS_THREADS=1: median ms of step + Adam over steps >= 100
    base    61.53   53.07   55.72   median   55.72
    S       71.18   63.09   50.57   median   63.09
    B       48.81   53.44   48.45   median   48.81
    base - S per round:  -9.65 -10.02   5.15   median  -9.65 ms (-17.3% of base)
    S - B per round:  22.37   9.65   2.12   median   9.65 ms ( 15.3% of S)
    base - B per round:  12.72  -0.37   7.27   median   7.27 ms ( 13.1% of base)
    ## c5h at FORTRESS_THREADS=1: median ms of step + Adam over steps >= 100
    base    42.16   44.00   41.63   median   42.16
    S       49.74   52.96   51.39   median   51.39
    B       38.95   41.35   42.58   median   41.35
    base - S per round:  -7.58  -8.95  -9.75   median  -8.95 ms (-21.2% of base)
    S - B per round:  10.79  11.60   8.80   median  10.79 ms ( 21.0% of S)
    base - B per round:   3.21   2.65  -0.95   median   2.65 ms (  6.3% of base)

    ## c4h at FORTRESS_THREADS=1: fastest ms of step + Adam over steps >= 100
    base    39.05   27.31   27.47   median   27.47
    S       37.83   40.15   29.20   median   37.83
    B       25.61   29.85   25.14   median   25.61
    base - S per round:   1.22 -12.84  -1.73   median  -1.73 ms ( -6.3% of base)
    S - B per round:  12.22  10.30   4.06   median  10.30 ms ( 27.2% of S)
    base - B per round:  13.44  -2.54   2.34   median   2.34 ms (  8.5% of base)
    ## c5h at FORTRESS_THREADS=1: fastest ms of step + Adam over steps >= 100
    base    21.82   21.41   20.93   median   21.41
    S       24.24   24.51   28.67   median   24.51
    B       19.42   20.18   20.66   median   20.18
    base - S per round:  -2.42  -3.10  -7.74   median  -3.10 ms (-14.5% of base)
    S - B per round:   4.82   4.32   8.01   median   4.82 ms ( 19.7% of S)
    base - B per round:   2.40   1.22   0.27   median   1.22 ms (  5.7% of base)

- C5h's three rounds agree in sign for every pair but one (base − B, round 3). C4h's round 3 reverses base − S and its round 2 base − B: under this load a single round of C4h says little; the medians of three do.
- The 18 runs started and ended at a 1-minute load of 15.8 to 19.4, all at `nice -n 19`, beside other agents' builds and a gate. Each run's quartiles span about 30 % of its median (`steps.py`: C4h base, round 1, q1 52.5, median 61.5, q3 78.8 ms).

### Allocation and the time's parts (`run.sh <tree> jfr <prog> <v> 600 30s`, `jfr-breakdown.py`, `perstep.py`)

    run            steps  MB/step  box %  box MB  RR64 MB  ZZ32 MB  Bool MB tasks MB double[] MB Object[] MB
    c4h base         600     61.8   52.1    32.2     12.7     17.2      2.2     15.8        0.00        0.80
    c4h S            600     80.8   61.4    49.6     29.3     17.6      2.7     14.5        0.48        0.73
    c4h B            600     64.7   54.6    35.3     16.4     16.7      2.2     16.0        0.65        0.52
    c5h base         600     52.5   61.0    32.0     12.9     15.9      3.2     14.0        0.00        0.42
    c5h S            600     72.0   71.6    51.6     31.0     16.2      4.4     13.1        0.72        0.07
    c5h B            600     59.2   65.0    38.5     18.6     15.9      4.0     13.9        0.65        0.00

- MB/step is the worker thread's whole allocation, from its start to its last `jdk.ThreadAllocationStatistics` event, over the run's 600 steps, the first step's warm-up included; the other columns split it by the sampled allocation's shares. So these figures are comparable among themselves, not with the speed probe's (which took the sampled rate times the median step).
- The time's parts, sampled (the leaf frame's part; `jfr-<prog>-<v>.txt` beside this file):

  | part | C4h base | C4h S | C4h B | C5h base | C5h S | C5h B |
  |---|---|---|---|---|---|---|
  | store | 14.6 % | 7.7 % | 6.5 % | 18.2 % | 11.5 % | 8.6 % |
  | box | 9.4 % | 14.3 % | 13.3 % | 14.6 % | 17.8 % | 15.9 % |
  | stm | 2.2 % | 4.7 % | 2.5 % | 0.7 % | 4.7 % | 4.4 % |
  | mulrec (the product's own closures) | 27.4 % | 26.6 % | 29.6 % | 28.8 % | 31.4 % | 32.3 % |
  | lookup | 17.9 % | 17.2 % | 21.3 % | 1.7 % | 2.0 % | 1.6 % |
  | forkjoin | 10.0 % | 9.9 % | 9.6 % | 12.3 % | 11.3 % | 13.0 % |

  Under S and B the lookup of the current transaction shows as leaves of its own (`BaseTask.getCurrentTransaction`, `FortressTaskRunner.getTask`: 2.8 % and 0.8 % in C5h B), where in base it is inlined into `arrayOps.get` and counts as `store` (read from the leaf frames, not traced further).
- The recordings ran at a load of 18.7 to 23.3, and two of them (C5h base and S) beside this probe's own `jfr print` of the C4h recordings, so their step times are not used; bytes and sampled shares do not depend on the load.

## 5. The values

`run.sh <tree> check <prog> <v>`: the quick checks, compiled, at one thread.

    c4h base: batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (577 ms): diff 4.440892098500626E-16 PASS
    c4h S:    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (698 ms): diff 4.440892098500626E-16 PASS
    c4h B:    batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (519 ms): diff 4.440892098500626E-16 PASS
    c5h base, S, B: the same line, each; and for each of the six: VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS

Every run printed the same losses at steps 1 and 2, 3.365966947584851 and 3.4242727838717717, and so did every timed run (`steps.py`, "losses 1,2"). `run.sh <tree> storecheck <v> [patch]` ran `StoreCheck.fss` compiled and under walk, the walk run with the patched library files in the folder that it runs from: `VERDICT: 0 FAIL -- ALL PASS`, rc=0, six times (base, S, B on each path).

## 6. Found on the way

- **A generic function whose body casts `()` to its static parameter fails the JVM's verification when its closure's class loads**, compiled against the one library: `w[\T\](): T = cast[\T\](())`, used as `typecase w[\ZZ32\] of () -> ZZ32 => ...`, compiles (rc=0) and dies at the run (`UnitCastWitness.fss`, `run.sh <tree> unitcast`):

      Caused by: java.lang.VerifyError: Operand stack underflow
        Location: UnitCastWitness?$\=w?...FZZ32??$?Arrow??,T?.the_function()L...FZZ32; @3: invokeinterface
        Reason: Attempt to pop empty stack.
        Bytecode: 0000000: b200 14b9 0019 0200 b0

  The call pushes no argument for `()`. The first draft of `store.patch` used this witness, and both quick checks died with it; the library's own body, `throw ForbiddenException(CallerViolation)`, loads. No ledger row holds it (`ledger-find:Operand stack underflow` finds none); R-1080 is the nearest, a tuple argument at a parameter of type `Any` stopping the code generator. Walk was not run on it.
- **A compile that ends in a checker crash with an empty message exits 0 and writes no jar.** The first draft of `StoreCheck.fss` (a `check(what: String, got: Any, want: Any)` that bound `ok = (got = want)` and printed an `if` expression) printed nothing and exited 0 under `fortress compile`; with `-debug stacktrace` it printed "File StoreCheck.fss has 1 error." with an `ApplicationError` from `Functionals.scala:1247` and exited 255. Not reduced; the draft is not kept, so no run here reproduces it.

## 7. How it was run, the machine, the loads, the limits

### Commands

Each from the worktree, with the `fortress-repo` skill's setup lines; every compile and run at `nice -n 19`.

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-punbox - f3a61e53ab
    nice -n 19 ant compileAll                                   # BUILD SUCCESSFUL, 5 min 14 s; both caches folders started again
    FORTRESS_LIBRARY=one ONE_JVM=1 nice -n 19 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib \
        ProjectFortress/one_library_tests OneLibraryComponents.test   # OK (14 tests), EXIT=0
    R=explorations/perf-probes/unboxed-store/run.sh; T=$PWD
    $R $T lib base; $R $T lib S store.patch; $R $T lib B arith.patch
    $R $T build c4h; $R $T build c5h                            # links, and the base quick checks
    for p in c4h c5h; do for v in S B; do $R $T overlay $p $v; $R $T check $p $v; done; done
    $R $T session 3 300 base S B; explorations/perf-probes/unboxed-store/session.py tmp/ub/out
    for p in c4h c5h; do for v in base S B; do $R $T jfr $p $v 600 30s; done; done
    explorations/perf-probes/unboxed-store/jfr-breakdown.py tmp/ub/out/jfr-<p>-<v>.jfr ['3152|3182' for B] > tmp/ub/out/jfr-<p>-<v>.breakdown
    explorations/perf-probes/unboxed-store/perstep.py tmp/ub/out c4h c5h
    $R $T storecheck S store.patch; $R $T storecheck B arith.patch; $R $T storecheck base; $R $T unitcast

`run.sh` takes the speed probe's drivers (`C4Steps.fss`, `C5Steps.fss`), hacks and `steps.py` from commit `4db74d73cc` (`explorations/perf-probes/microgpt-compiled/`). Its `steps` mode is the speed probe's, with a variant's shadow first on the class path and the program's caches for that variant. Every timed run waited first while `pgrep -f 'mg-run.sh|checker-count'` printed anything; none had to wait.

### The machine

`nproc` 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, family 6, model 207, `cpu MHz` 2100.000 on all four; boot 2026-12-11 04:19:36; JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)`; `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp"`, and the environment's `_JAVA_OPTIONS`; `FORTRESS_THREADS=1`. The speed probe names the same CPU lines and boot time, at a load of 0.3 to 5; its figures and these were not taken as a pair, and the loads differ.

### The loads

The session (08:48 to 09:04 UTC): 15.8 to 19.4 at the start and end of each run. The recordings (09:04 to 09:12): 18.7 to 23.3. The quick checks: 18.1 to 23.6.

### Limits

- **The hacked forms.** C4h and C5h are the speed probe's: one vocabulary hack each past R-1435 and R-1436. Whether those walls still stand at `f3a61e53ab` was not run.
- **One thread only.** The four-thread step was not measured.
- **The load.** At 16 to 23 on 4 CPUs and `nice -n 19`, the steps spread by about 30 % within a run and C4h's rounds disagree in sign once each for two pairs. The fastest-step table is given beside the medians for that reason; neither is precise.
- **The store's semantics** (section 3): the prototype's store refuses transactions and keeps neither the once-only initialisation nor the error at an unwritten element. These programs open no transaction, and their values pass.
- **B's reach** is the library's matrix product only; its operands are still read through `get`, as boxes.
- **What was not run**: W1b to W7, B2, B3; walk's microGPT checks (`mg-run.sh`); the gate; any suite.

## 8. Against the record

- **F-18** stays true: instantiation gives no instance a `double[]` field. For arrays it is not the obstacle: F-333 put the elements in a Java store behind a trait, so a library line chooses a `double[]` store without the class loader (W1, measured).
- **F-11** says escape analysis removes every temporary box in a hot loop within C2's inline depth. In microGPT's compiled step it leaves most of the boxes that a read from a `double[]` makes: 16.6 MB (C4h) and 18.1 MB (C5h) more `RR64` boxes a step under S.
- **`reviews/array-design-ways.md`, section 3**: "What an unboxed store buys alone ... nothing", from Java models (8.9× primitive through a boxing accessor against 6.4× for boxed storage). The compiled step agrees in direction: the store alone is 6 to 21 % slower.
- **P-85** lists how the array factory chooses the store of each element type among the open questions. W1 chooses below the factories, in the store object, which every factory reaches; it answers none of P-85's questions.
- **The speed probe** (`4db74d73cc`, section 1) measured box construction at 10 to 15 % of the step and number boxes at 53 to 61 % of the bytes. Here base gives 9.4 % and 14.6 % sampled, and 52.1 % and 61.0 % of the bytes.

## Decisions

1. **W1 is the smallest way**, by the files and lines it changes: one component's body (`NativeArray.fss`, 12 lines) and one Java class with its helper, against W2 (four storing objects, two apis), W3 (three new objects, three factories), W6 (loader work) and W7 (a new type). W1b changes no library line but needs a store that changes representation safely under parallel writes, more Java than W1. No decision of the curator covers the choice; the brief asks for the smallest.
2. **The new store mirrors the boxed store's access costs** (volatile access, the transaction asked at each access), so that the base−S pair measures the representation and not a lighter access path. The alternative, plain array access, would have mixed the two.
3. **B's patch is the matrix product's leaves**, because the product is 57.5 % (C4h) and 60.7 % (C5h) of base's step (inclusive, sampled), and because a native that does arithmetic without boxes must take the store and the index (section 2), which only the library's own storing objects expose. The alternatives were the element-wise operations (each a small share), or a whole native product (B2), which changes the algorithm too and is the leaf probe's question.
4. **Shadows and private caches, not a build.** The patches' Java ran from a class-path shadow and their library jars from private caches, so base, S and B ran in turn in one session from one tree, and the tree's files stayed as `f3a61e53ab` left them. The patches were applied to the tree only while their components compiled, with the files' dates restored after.
5. **`nice -n 19` for the timings as well as the builds**, on a machine loaded to 16 to 23 by other agents, at the curator's word that rough timings are enough; the fastest-step table is added for that reason.
6. **The witness's body is the library's** `throw ForbiddenException(CallerViolation)`, after `cast[\T\](())` failed (section 6).

## Defects

- **The empty tuple cast to a static parameter: `VerifyError: Operand stack underflow`** at class load, compiled against the one library (`UnitCastWitness.fss`, section 6). No ledger row; not added (the brief changes no record file).
- **A compile that ends in a checker crash with an empty message exits 0, prints nothing and writes no jar** without `-debug stacktrace` (section 6). Not reduced; no run here reproduces it now.

## For FACTS

- **One witness `typecase` in `PrimitiveArray`'s field gives every `RR64` array of microGPT's compiled programs a `double[]` store, with no change to the code generator or the class loader.** On the compiled path against the one library, `Vector`, `Matrix`, `Array1`, `Array2` and `Array3` at `RR64` all keep their elements in a `PrimitiveArray` (the four storing objects and `array1`'s last arm), whose Java store sits behind the trait `JavaArrayStore`. Limits: the probe's store gives up transactions, the once-only initialisation and the error at an unwritten element; walk kept its boxed store; measured on C4h and C5h only. A later worker would otherwise put the choice in each factory or in the class loader. Evidence: `store.patch`; the quick checks 7 of 7 and `StoreCheck.fss` under S; C5h's `Object[]` allocation falls from 0.8 % to 0.1 % of the bytes with `double[]` at 1.0 %; `f3a61e53ab`, the machine of section 7. Detail: sections 2 and 3.
- **On the compiled path, an `RR64` store over `double[]` that boxes at its reads makes microGPT's step slower: by 17 % (C4h) and 21 % (C5h), by medians of three rounds at one thread.** It moves the `RR64` boxes from writes to reads: 12.7 → 29.3 MB a step (C4h), 12.9 → 31.0 MB (C5h); all allocation 61.8 → 80.8 MB and 52.5 → 72.0 MB. Limits: a machine at a load of 16 to 19 and `nice -n 19`; by fastest steps the loss is 6 % and 15 %; the hacked forms C4h and C5h; one thread. The choice it guards: landing the store without decision B. Evidence: `run.sh session`, `jfr`, `perstep.py`, at `f3a61e53ab`. Detail: section 4.
- **The JIT does not remove the boxes that reads from a `double[]` store make in microGPT's compiled step** (16.6 and 18.1 MB more `RR64` boxes a step under S): this measures F-11's escape-analysis claim on the step. Evidence as above. Detail: sections 4 and 8.
- **Doing the library matrix product's leaf arithmetic in the result's `double[]` store, with the operands still read as boxes, makes the step 13 % (C4h) and 6 % (C5h) faster than base, and 15 % and 21 % faster than the store alone** (medians; by fastest steps 8.5 % and 5.7 %, 27 % and 20 %); `RR64` boxes fall to 16.4 and 18.6 MB a step. Limits: as above; the leaves of the library's `Matrix.mul` only. Evidence: `arith.patch`, the same runs. Detail: sections 2 to 4.
- **Compiled against the one library, a generic function whose body is `cast[\T\](())` fails the JVM's verification when its closure loads: 'Operand stack underflow'.** Limits: one form seen, as a witness in a `typecase`; walk not run. Evidence: `UnitCastWitness.fss`, `run.sh unitcast`. Detail: section 6.

## Commands

- **A variant of the one library without a build**: compile the variant's Java into a folder and put it first on the class path of `com.sun.fortress.Shell compile ../Library/X.fss`, with `FORTRESS_LIBRARY=one` and `FORTRESS_CACHES` naming a copy of `caches-one` (`run.sh lib`). Delete that copy's `nativewrapper_cache/.../nativeHelpers/<Class>.class` for each changed helper class, so the compile makes its wrapper again; keep the others.
- **A program on the variant**: copy its private caches and overlay the variant's changed jars and wrappers (`run.sh overlay`); run `MainWrapper` with the shadow first (`run.sh check`, `steps`).
- **Walk on a patched library without touching the tree**: put the patched `.fss` and `.fsi` files in the folder walk runs from; the source path's first entry hides the library's own (`run.sh storecheck`).
- **Exact allocation in a recording**: `jdk.ThreadAllocationStatistics#period=1s` gives each thread's cumulative allocated bytes (`jfr-breakdown.py`, `allocation_rate`).

## Rules for the skills

- Do not edit a library source in a tree while a compile runs there, such as `OneLibraryComponents.test`: it reads each component's source when it reaches it. Here an edit of `NativeArray.fss` stood for a few seconds during that compile; the jar was checked and built from the unpatched source.
- Do not edit a shell script while a detached run executes it: bash reads a script as it runs, and the run here stopped with "unexpected EOF" at a line that the edit moved.
- In an argument list, `f(x, a = b)` is not read as a comparison: the checker refused `verdict("", got = want)` for `verdict(what: String, ok: Boolean)` with "(String, Boolean)->() is not applicable to an argument of type String", and `verdict("", (got = want))` compiles and runs. Parenthesise a comparison passed as an argument (the reading as a keyword argument is inferred, not traced).

## Questions for the curator

Each is a decision not taken; nothing here recommends one.

1. **Decision A: which way gives a number type's array its unboxed store** (section 2): W1 the store object's witness `typecase` (measured); W1b the Java store by the first value; W2 the storing objects; W3 the factories, A1; W4 a plain factory by dispatch, A2; W5 a factory name per type, A3; W6 the class loader, A4; W7 a special type, A5. Evidence: section 1's table; the ways note's measurements of A1 and A2.
2. **Decision B: where the arithmetic on the elements read is unboxed** (section 2): B0 the JIT alone (measured: it leaves the read boxes); B1 the store's natives at the library's sites (measured at the matrix product's leaves); B2 whole operations as natives; B3 the code generator's unboxed values.
3. **What an `RR64` store keeps of the boxed store's semantics**: a transaction's tracking of each element (from the switch-over, F-333's store tracks them; `Transaction`'s slots take an `Object[]`); the once-only initialisation, which both `RR64` stores already drop (F-333, R-466); the error at a read of an unwritten element. The alternatives for each: keep it (a transactional `double[]` slot, a written-bit beside the array), drop it, or keep it only off the hot path.
4. **Walk's `RR64` arrays**: keep walk's boxed store under the new choice (the prototype), or answer it with walk's `double[]` store (`JavaRR64ArrayStoreObject`), which would then need `put` and the generic names.
5. **The order**: the store alone made both steps slower here (section 4). Land the store with decision B, before it, or after it.
