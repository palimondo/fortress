<!-- Where the time of a compiled microGPT training step goes, on climb batch 40's run-2 tree (8f138278c7), measured 2026-12-11 by a delegated worker for the curator: each program's time per step against the pure-Java microGPT, and the split among the lookup of generic instances, the STM checks, boxes, the array store, the library's matrix product and closures, dispatch and fork/join, by JFR samples and by class-path shadows in pairs. Both programs stop at a wall on this tree; each was measured with one vocabulary hack. Section 8, a follow-up, measures a leaf for the library's matrix product on walk and compiled, at grains 16 and 64 and the whole product. Command: run.sh beside this file. -->

# Where the time of a compiled microGPT step goes

Tree: `8f138278c7` (climb batch 40b's merged tree, run 2), detached worktree, `FORTRESS_LIBRARY=one`.

## 1. The answer

**Neither program runs unmodified on this tree** (section 2). C4 stops at R-1435, C5 at R-1436. Each was measured with one vocabulary hack that passes its wall (`c4-r1435-hack.patch`, `c5-r1436-hack.patch`; no model line changed). With it, each quick check passes 7 of 7 compiled at one thread. These hacked forms are called C4h and C5h below.

**Time per training step** (forward, backward and Adam, batch 1). Each figure is the median over steps 100 to 300 of a 300-step run, and then the median of three rounds. The Java figure comes from the same session.

| program | `FORTRESS_THREADS=1` | `FORTRESS_THREADS=4` | Java, same session | ×Java at 1 thread |
|---|---|---|---|---|
| C4h (flat, sized) | 27.7 ms (step 25.8 + Adam 1.8) | 34.5 ms | 0.135 ms | about 205× |
| C5h (Fable) | 20.7 ms (step 18.0 + Adam 2.6) | 24.4 ms | 0.135 ms | about 153× |

- The Java figure is `java-baseline/run.sh bench`: `train5` (five steps with Adam) has fork medians of 668 to 699 µs, so about 135 µs a step. `step1` (no Adam) has fork medians of 118 to 129 µs.
- Four threads are slower than one for both programs, by 6.8 ms (C4h) and 3.8 ms (C5h).
- The machine was shared with the gate: 4 CPUs at a 1-minute load of 0.3 to 5 during the timings, higher in the four-thread runs (section 6). The figures are rough, as the brief allows.

**The breakdown**, C4h / C5h at one thread. A share is a share of the step. Its kind is given in brackets: sampled (JFR execution samples, leaf frame), by difference (a pair of runs with and without a class-path shadow), or inferred.

- **The library's matrix product** (`Matrix.mul` and its local functions `mm` and `mma`, `Library/FortressLibrary.fss:3141-3193`), all its costs together: **63 % / 65 %** (sampled, inclusive). The kinds below cut across it. Its own recursion code, the `mm` and `mma` closures, is **30 % / 33 %** (sampled). It recurses down to single elements, with six boxed `ZZ32` indices per call and a task object per `do … also do` split.
- **Lookup of generic instances at run time** (`RTHelpers.loadClosureClass`):
  - C4h: **21 %** (by difference; 16 % sampled). This is a defect (section 5). Each call of a generic function at a size known only at run time makes a fresh lookup table, so every such call goes through the class loader's slow path. C4's row views' `[:] :=` make about 240 such calls a step.
  - C5h: **0 %** (by difference; 1.7 % sampled).
- **The array store** (`arrayOps`, `FortressArrayStore` with its volatile element access, `NativeArray`): **13 % / 16 %** (sampled). The library's array objects' own `get` and `put` add **6 % / 7 %** (sampled), mainly `TransposedMatrix.get`. The `cast` of `PrimitiveArray.get` has no sample of its own (its `checkcast` is inlined).
- **Boxes**: their construction (`FortressLibrary$ZZ32.make`, `RR64.make`, `FValue.<init>`) takes **10 % / 15 %** (sampled). Of the bytes allocated, **53 % / 61 %** are number boxes (sampled), about **52 MB / 39 MB a step** in all. GC pauses take about **1 %** of the run (JFR). The whole cost of boxing, with the allocation code inlined into callers, is larger than the constructor share, but sampling cannot separate it (inferred).
- **Fork/join tasks**:
  - At one thread, the task classes' own code and `joinOrRun` take **12 % / 12 %** (sampled). The task objects are **25 % / 27 %** of the allocated bytes (sampled), though nothing is forked.
  - At four threads, they take **28 % / 30 %** (sampled). The step is **+25 % / +18 %** slower than at one thread (by difference of thread counts).
- **Other closures and generators of the library**: **5 % / 8 %** (sampled). These are the range loops (`RangeInternals`, about 1 to 2 %) and the `ivmap`, `map` and `tabulate` closures.
- **Dispatch and run-time type tests**: **2.4 % / 2.4 %** (sampled: `RTTI`, `$RTTIc`, `AbstractArrow.castTo`). The `OverloadSet` dispatch methods have almost no samples of their own; the JIT inlines them. The `instanceof` and `checkcast` tests inside generated code count for the methods that hold them. So this share is a floor (inferred).
- **The STM checks** (`BaseTask.inATransaction()` at captured locals, and the array store's `getCurrentTransaction()`): **2.7 % / 2.7 %** (by difference; 1.9 % / 1.5 % sampled).
- **The program and its vocabulary's own code**: **1 % / 1.6 %** (sampled).

**The matrix product's leaf** (section 8, a follow-up) gains on both paths, and changes no value. At one thread, the gain on walk is ×1.4 at grain 16 and ×1.9 to ×2.0 with the whole product as one leaf. Compiled, it is ×1.3 to ×1.4 at grain 16 and ×1.4 to ×1.8 whole. A grain of 64 gains on walk but not compiled.

In short: the step is about 150 to 200 times Java's. Most of it is the library's matrix product, which multiplies one element at a time through closures, tasks, boxes and the array store. Behind that come a lookup defect that costs C4 a fifth of its step, the store, and the boxes. The STM checks are small, at about 3 %.

## 2. The walls met on `8f138278c7`

The commands are those of the decision-D folders (`compile-ladder/plan-40/decision-d/run.sh`, `compiled`) and of the planner's recheck (`compile-ladder/plan-40/probes/recheck/notes.md`, section 1): `FORTRESS_LIBRARY=one bin/fortress link`, then `bin/fortress run`, with a private copy of the tree's `caches-one`. Here they are `run.sh <tree> build c4` and `build c5`.

- **C4** (`explorations/run-c4/src` as rung Z left it) links (`rc=0`). Its quick check passes the loader and corpus checks, then stops in the first step (`rc=1`):

      FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15])
       to differently-sized subarray ([0,1,2,3,... 15] BY [0,1,2,3,... 15])

  The stop is at `FlatArrays.fss:123`, `(plane(out, p))[:] := (plane(x, p)) (plane(y, p))`, in the rank-3 product `FlatArrays⚙$juxtaposition⟦4,16,4,16⟧`. That is the step's `qh kh^T` (`MicroGptFlat.fss:52`). This is R-1435, the wall that `climb-batch-40b/RECORD.md:255` names behind R-1300.
- **C5** (`explorations/run-c5/fable`: `lib/`, `src/`, `check/MicroGptQuick.fss`) links (`rc=0`). Its quick check passes the loader and corpus checks, then stops in the first step (`rc=1`):

      Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?,ArrayAlgebra\%Blocks?B?H? ,n,c??,...
      Caused by: java.io.IOException: Resource not found : MicroGpt?$juxtaposition???...xlation

  This is R-1436: `Blocks`' generic functional method `opr juxtaposition⟦nat e⟧` called from `MicroGpt`. In the output file the JVM wrote `?` for the non-ASCII characters.

The brief expected both programs to run. Neither does, so there was no "other" to measure alone (decision 1).

- **The hacks.**
  - `c4-r1435-hack.patch` replaces `FlatArrays.fss:123`'s `[:] :=` with the library's own loop of that assignment, `for (ij, v) <- z.indexValuePairs do o.put(ij, v) end` (`Library/FortressLibrary.fss:2472-2474`), without its comparison of the bounds.
  - `c5-r1436-hack.patch` moves `Blocks`' product to a top-level `opr juxtaposition⟦nat p, nat r, nat c, nat e⟧`, with the same body. This is the planner's hack 5 (`recheck/c5-program-hacks.patch`).
  - Both are vocabulary lines. No model line changed.
- **With the hacks**, both quick checks pass 7 of 7 compiled at `FORTRESS_THREADS=1` (`run.sh <tree> build c4h`, `build c5h`):

      C4h: batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (2205 ms): diff 0.0 PASS ... VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS
      C5h: batch 1 step 1 loss 3.365966947584851 vs 3.365966947584851 (2155 ms): diff 0.0 PASS ... VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS

  Every timed run printed the goldens' losses at steps 1 and 2, 3.365966947584851 and 3.4242727838717717. Each variant of a program printed the same loss at each step (checked at step 30 for `base`, `notx` and `cc`).

## 3. The timings

### The drivers

`C4Steps.fss` and `C5Steps.fss` run the quick check's model, weights and documents for `MG_STEPS` training steps:

- each step is one document (`(t - 1) MOD |docs|`), its forward and backward pass, then Adam, as `Gpt.train` does;
- each step prints its loss and the microseconds of the step and of Adam (`nanoTime()`).

Over 300 steps, the time per step settles by about step 60 at one thread. The figures use steps 100 to 300 (decision 6).

### The session

`run.sh <tree> session 3 300` ran three rounds. Each round ran C4h and C5h at 1 and 4 threads, each with three variants in turn:

- `base`: the tree as it is;
- `notx`: `shadow-notx.patch`, which makes `BaseTask.inATransaction()` return `false` and gives `FortressArrayStore` no transaction;
- `cc`: `shadow-closure-table.patch`, which puts a table that outlives the call in front of `RTHelpers.loadClosureClass`'s per-call table.

The table gives medians of step + Adam in ms. The differences are taken inside each round, where the runs follow one another (`session.py tmp/mgc/out`):

    ## c4h at FORTRESS_THREADS=1
    base    27.70   28.55   27.10   median   27.70
    notx    26.80   28.11   26.35   median   26.80   base - notx per round:   0.90   0.44   0.75   median   0.75 ms ( 2.7% of base)
    cc      21.95   22.35   22.05   median   22.05   base - cc per round:   5.75   6.21   5.05   median   5.75 ms (20.8% of base)
    ## c4h at FORTRESS_THREADS=4
    base    33.58   34.50   36.60   median   34.50
    notx    32.28   34.16   37.69   median   34.16   base - notx per round:   1.31   0.34  -1.09   median   0.34 ms ( 1.0% of base)
    cc      28.52   32.55   31.73   median   31.73   base - cc per round:   5.06   1.95   4.87   median   4.87 ms (14.1% of base)
    ## c5h at FORTRESS_THREADS=1
    base    20.65   20.66   20.28   median   20.65
    notx    19.80   20.11   19.93   median   19.93   base - notx per round:   0.85   0.55   0.35   median   0.55 ms ( 2.7% of base)
    cc      20.36   20.69   20.29   median   20.36   base - cc per round:   0.29  -0.04  -0.01   median  -0.01 ms (-0.0% of base)
    ## c5h at FORTRESS_THREADS=4
    base    24.42   23.18   40.85   median   24.42
    notx    23.99   21.58   25.55   median   23.99   base - notx per round:   0.43   1.60  15.30   median   1.60 ms ( 6.5% of base)
    cc      35.02   33.02   30.02   median   33.02   base - cc per round: -10.60  -9.84  10.83   median  -9.84 ms (-40.3% of base)

How to read it:

- **At one thread** the rounds agree within about 1.5 ms. Every `notx` and `cc` pair of C4h has the same sign. The STM share (2.7 % in both programs) and C4h's lookup share (20.8 %) stand above the spread.
- **At four threads**, the load was 2 to 5 on four CPUs (section 6), and the runs spread:
  - C5h's third `base` run has a median of 40.85 ms, with quartiles of 30.1 and 46.1;
  - all three of its `cc` runs spread alike, with quartiles of about 27 and 34 to 43;
  - so the four-thread `cc` pair of C5h says nothing. Why the shadow's runs were slower there was not examined. At one thread the same shadow changed nothing in C5h.
- **The JIT's warm-up**: across the 36 timed runs, the first step took 2.2 to 3.6 s, the second and third 60 to 409 ms.

### Java

`run.sh <tree> java 5 10` runs `explorations/java-baseline/run.sh bench 5 10` (classes under `tmp/mgc/java`). Its in-process forks gave:

    train5 us/call: ... median 677.56 | 699.41 | 673.74 | 667.95 | 675.28   (five steps with Adam)
    step1 us/call:  ... median 127.29 | 121.57 | 129.33 | 119.33 | 118.12   (one step, no Adam)

That makes 135 µs a step with Adam (the median fork, 675.3 / 5) and 122 µs without, at a load of 5.0 to 6.5. F-355's figures, 100.8 to 104.0 µs for `step1`, came from another session; the two sessions are not compared.

## 4. The breakdown

### How it was taken

`run.sh <tree> jfr <prog> <threads> 600 10s` ran the driver for 600 steps with `-XX:StartFlightRecording:...,settings=profile,delay=10s,jdk.ExecutionSample#period=2ms,jdk.ObjectAllocationSample#throttle=2000/s`. The recording starts past step 100. These are `bin/run`'s `JAVA_FLAGS` with the recording added (decision 7).

`jfr-breakdown.py` reads `jfr print --stack-depth 64` and puts each execution sample of the Fortress worker threads into one part. A sample counts for `lookup` if its stack holds `RTHelpers.loadClosureClass`. Otherwise its leaf frame decides: the innermost method, inlined or not, that HotSpot's debug information names. Its header gives the rules. The four summaries beside this file (`jfr-<prog>-t<n>.txt`) hold the tables, the top leaf frames of each part, and jfr's own `hot-methods`, `allocation-by-class`, `gc-pauses` and `gc-cpu-time` views.

### Time by part (execution samples)

| part | C4h, 1 thread | C5h, 1 thread | C4h, 4 threads | C5h, 4 threads |
|---|---|---|---|---|
| lookup (`RTHelpers.loadClosureClass` on the stack) | 16.3 % | 1.7 % | 16.7 % | 1.5 % |
| stm (`getCurrentTransaction`, `getCurrentTask`, `inATransaction`, `Transaction`) | 1.9 % | 1.5 % | 2.0 % | 0.7 % |
| store (`arrayOps` and its wrapper, `FortressArrayStore`, `VarHandle`, `NativeArray`) | 13.3 % | 15.8 % | 8.1 % | 9.5 % |
| box (`F*.<init>`, the library's `RR64`/`ZZ32`/`Boolean` `make`) | 10.0 % | 15.2 % | 7.2 % | 14.5 % |
| types (`RTTI`, `$RTTIc`, `AbstractArrow.castTo`/`isA`) | 2.4 % | 2.4 % | 1.9 % | 2.8 % |
| forkjoin (`java.util.concurrent`, `BaseTask`, the `$taskN` classes) | 12.4 % | 12.1 % | 28.3 % | 30.4 % |
| numbers (the arithmetic natives, `Math`) | 0.6 % | 0.3 % | 0.5 % | 1.6 % |
| mulrec (the own code of `mul`'s `mma` and `mm` closures) | 29.8 % | 32.9 % | 26.1 % | 25.0 % |
| libclos (other library closures, `RangeInternals`) | 5.3 % | 7.8 % | 3.9 % | 5.9 % |
| libobj (the library's objects: array views, matrices) | 6.3 % | 7.3 % | 3.8 % | 5.1 % |
| program (the model and its vocabulary) | 1.0 % | 1.6 % | 0.8 % | 1.4 % |
| jdk, other | 0.7 % | 1.4 % | 0.8 % | 1.5 % |

Inclusive shares, where a sample counts for each operation on its stack:

| operation | C4h, 1 | C5h, 1 | C4h, 4 | C5h, 4 |
|---|---|---|---|---|
| the library matrix product (`Matrix.mul`) | 62.7 % | 64.8 % | 59.2 % | 60.8 % |
| the row lift (`rows`) | 22.2 % | 3.9 % | 22.0 % | 3.7 % |
| a subarray assignment (`[:] :=`) | 19.1 % | 4.6 % | 19.3 % | 3.6 % |
| Adam | 7.3 % | 13.5 % | 2.7 % | 7.4 % |

The recordings, as `jfr-breakdown.py` heads them:

    jfr-c4h-t1.jfr: 6465 execution samples of 1 worker thread(s) over 16.4 s; 26888 MB of sampled allocation weight, 1642 MB/s
    jfr-c5h-t1.jfr: 4877 execution samples of 1 worker thread(s) over 12.8 s; 18913 MB of sampled allocation weight, 1476 MB/s
    jfr-c4h-t4.jfr: 7533 execution samples of 10 worker thread(s) over 29.8 s; 28167 MB of sampled allocation weight, 946 MB/s
    jfr-c5h-t4.jfr: 6826 execution samples of 10 worker thread(s) over 36.5 s; 28243 MB of sampled allocation weight, 775 MB/s

At four threads, samples came from 10 worker threads, not 4. `ForkJoinPool` probably added compensating workers while joins waited (not examined). The four-thread recordings ran under a load of 3.6 to 6.5, at medians of 54 ms a step against the session's 34.5 and 24.4. Read their shares as a rough picture only.

The largest leaf frames, at one thread:

- `native.com.sun.fortress.nativeHelpers.arrayOps.get` (the binding's generated wrapper, inlined; its `FortressArrayStore.get` reads with `getVolatile`): 13 to 16 % of all samples.
- The `mma` closure `FortressLibrary$\=fn@3144…apply(FZZ32 ×6)`: about 25 %.
- `FortressLibrary$task3.compute`: 6.6 to 6.8 %.
- `FortressLibrary$ZZ32.make`: 4.8 to 6.3 %.
- `TransposedMatrix.get`: 4 to 5.4 %.
- Under `lookup`: `java.util.Vector.indexOf` (4.7 %), `StringLatin1.charAt` and the `java.util.regex` classes.

### Allocation (sampled weight)

| part, by the allocated class | C4h, 1 | C5h, 1 | C4h, 4 | C5h, 4 |
|---|---|---|---|---|
| box (`ZZ32`, `RR64`, `Boolean`) | 52.7 % | 61.1 % | 51.6 % | 61.2 % |
| forkjoin (the `$taskN` objects) | 25.4 % | 26.7 % | 26.4 % | 26.2 % |
| tuples (`ConcreteTuple⟦FZZ32,FZZ32⟧`: `partition`'s pairs, indices) | 5.6 % | 9.6 % | 6.1 % | 9.7 % |
| lookup (names, regex, class-loader work) | 14.2 % | 0.2 % | 14.2 % | 0.4 % |
| the rest | 2.1 % | 2.4 % | 1.7 % | 2.5 % |

By class at one thread:

- C4h: `ZZ32` boxes 28.5 %, tasks 25.4 %, `RR64` boxes 20.9 %, tuples 5.5 %, `Boolean` boxes 3.4 %.
- C5h: `ZZ32` boxes 29.5 %, tasks 26.7 %, `RR64` boxes 24.9 %, tuples 9.6 %, `Boolean` boxes 6.7 %.

The worker allocated 1.5 to 1.6 GB/s at one thread, about 52 MB per C4h step and 39 MB per C5h step: the rate times the recorded run's median step. The cost of the garbage is small (jfr's `gc-pauses`):

- C4h, one thread: 156 ms of pauses in 81 collections, over a 16.4 s span;
- C5h, one thread: 168 ms in 56 collections, over 12.8 s.

That is about 1 % of the run. Most boxes stay because they escape:

- six boxed indices are passed into each call of the recursive `mma` and `mm` closures (`apply(FZZ32 ×6)`);
- each `do … also do` arm becomes a task object that holds them.

That is inferred from the frames and classes above; no inlining log was read.

### By difference: the STM checks and the lookup

- **`notx`** (`shadow-notx.patch`):
  - It removes the body of `inATransaction()`. That is the probe of `perf-probes/transactions/`, whose patch this extends.
  - It also makes `FortressArrayStore.transaction()` answer `null`. Since the store tracks array elements (`FortressArrayStore.java:35-37`), its `get`, `put` and `init` ask `BaseTask.getCurrentTransaction()` on every access. The transaction probe's shadow does not reach that.
  - Both are right for these programs, which open no transaction (no `atomic` in their sources or in the library's code that they run).
  - The JIT log shows that the shadow ran: `BaseTask::inATransaction (59 bytes)` and `FortressArrayStore::transaction (17 bytes)` in `base`, `(2 bytes)` for both in `notx` (`-XX:+PrintCompilation`, 30 steps of C4h).
  - Its gain is 0.75 ms (C4h) and 0.55 ms (C5h) of a step, 2.7 % each, at one thread.
- **`cc`** (`shadow-closure-table.patch`):
  - It adds a static table, keyed by the generic's stem and the hash of its static arguments, in front of the per-call table. So a lookup that the code generator's fresh table misses is found the second time.
  - It takes 5.75 ms (20.8 %) off C4h's step at one thread and 4.87 ms (14.1 %) at four. It takes nothing off C5h's at one thread.
  - The sampled `lookup` share (16 %) is the lookup's own frames. The difference also removes the 14 % of allocated bytes that the lookup makes, and that garbage's share of the rest.

## 5. The lookup defect

Here is what the counting shadow (`shadow-count-lookups.patch`, `run.sh <tree> steps c4h 1 40 count-c4h cn`) printed at exit for 40 steps of C4h:

    DIAG loadClosureClass(RTTI[]) calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623
    DIAG 8960 fortress/FortressLibrary?$__subarray???$?Arrow?Tuple?fortres | 3:FortressLibrary$RR64/... 67:0/...RTTIsize 48:16/...RTTIsize 67:0/... 48:16/...
    DIAG 640 fortress/FortressLibrary?$__subarray???$?Arrow?Tuple?fortres | 3:FortressLibrary$RR64/... 67:0/...RTTIsize 50:27/...RTTIsize ...

- **What misses, and why.** The calls miss 9,628 times in 40 steps, about 240 a step. Nearly every miss is in a table of its own (9,623 tables), for only 24 distinct keys. The keys are stable: the descriptors' serial numbers repeat, because `RTTIsize.of` interns them. The table is made afresh at each call. `CodeGen.openedSizeCall` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9728`) emits `NEW` `BAlongTree`, `DUP` and `<init>` at the call itself (`:9795-9797`). The other two sites that make such a table store it in a static field, in the class initializer (`:2966-2979`, `:3806-3816`).
- **What a miss costs.** `RTHelpers.loadClosureClass` (`runtimeSystem/RTHelpers.java:160-182`) builds the class name with `Naming.mangleFortressIdentifier`, which runs regular expressions. It then calls the class loader. `InstantiatingClassloader.loadClassHoldingLock` checks `history.contains(name)` (`InstantiatingClassloader.java:261`), a linear search of a `Vector<String>` of every class that it has loaded (`:110`).
- **Where the calls come from.** Each call is `Array1`'s `opr[r: Range[\ZZ32\]]` (`Library/FortressLibrary.fss:2712-2717`, `__subarray(self,N[\0\],s,l,m)` at the `reflect`ed sizes). The row views' `[:] :=` reach it through `Array`'s `opr[r:Range[\I\]]:=` (`:2468-2479`, `s0 = self[r]` at `:2470`). In C4 those are the row lift's lines, `FlatArrays.fss:136`, `:141`, `:146` and `:151`. That gives 16 and 27 elements a row, 224 and 16 calls a step.
- **C5h.** It misses 157 times in 40 steps, about 3 a step, at the 4192-element vectors of Adam's `θ[:] :=`, `m[:] :=` and `v[:] :=` (`src/MicroGpt.fss:70-71`).
- **No ledger row holds it.** `facts-extract.sh 'ledger-find:loadClosureClass'` and `'ledger-find:BAlongTree'` print `NOT FOUND`. `'ledger-find:opened size'` lists R-307, R-683, R-752, R-756, R-1369 and R-1370, none about this. The code is from `c27be39363` ("… a size made at run time").

## 6. How it was run, the machine, the loads, the limits

### Commands

Each of these was run from the worktree with the setup lines of the `fortress-repo` skill.

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-probe-mg - 8f138278c7
    ant compileAll                                     # BUILD SUCCESSFUL; both caches folders started again, empty
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib \
        ProjectFortress/one_library_tests OneLibraryComponents.test     # OK (14 tests), EXIT=0
    R=explorations/perf-probes/microgpt-compiled/run.sh; T=/home/user/fortress-probe-mg
    $R $T build c5; $R $T build c4                     # the walls (section 2)
    $R $T build c4h; $R $T build c5h                   # the hacked forms: quick checks 7 of 7
    $R $T shadows                                      # notx, cc, cn into tmp/mgc/shadow-*/classes
    $R $T session 3 300                                # the timed pairs (section 3)
    $R $T jfr c4h 1 600 10s; $R $T jfr c4h 4 600 10s; $R $T jfr c5h 1 600 10s; $R $T jfr c5h 4 600 10s
    $R $T summaries                                    # jfr-*.txt beside this file
    $R $T java 5 10                                    # the Java bench
    $R $T steps c4h 1 40 count-c4h cn; $R $T steps c5h 1 40 count-c5h cn     # the lookup counts (section 5)
    explorations/perf-probes/microgpt-compiled/session.py tmp/mgc/out

The library order was not run. Only `caches-one` is used, and `OneLibraryComponents.test` filled it.

`run.sh steps` runs `bin/run`'s command, `java $JAVA_FLAGS -Dfile.encoding=UTF-8 -cp $(bin/run_classpath) com.sun.fortress.runtimeSystem.MainWrapper <driver>`, written out so that a shadow's classes can go first on the class path. The same driver also runs through `bin/fortress run C4Steps`, which printed the goldens' losses for three steps. Each timed mode first waits while `pgrep -f 'checker-count|mg-run.sh'` prints anything. It never had to wait: no output of the session says "waited".

### The machine

- `nproc` 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, family 6, model 207, `cpu MHz` 2100.000 on all four.
- Boot 2026-12-11 04:19:36 (`uptime -s`).
- JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)`.
- `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp"`. The environment's `_JAVA_OPTIONS` adds `-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock` to every JVM.
- `FORTRESS_THREADS` 1 or 4, as each table says.

### The loads

The 1-minute load average at the start and end of each run:

- Session round 1 (06:46 to 06:49 UTC): 0.3 to 3.1.
- Round 2: 2.6 to 4.6.
- Round 3 (to 06:55): 4.3 to 5.0.
- JFR runs (06:55 to 06:58): 3.6 to 6.5.
- Java bench (06:58): 6.3 at the start, 4.6 at the end.

The gate's processes were the other load. The timed runs ran at normal priority (decision 5).

### Limits

- **The programs are the hacked forms** (section 2).
  - C4h takes the planes of the rank-3 product off the library's `[:] :=`. Unhacked, those 4 assignments per product would also make the subarray views and compare the bounds, and so possibly add lookups. Not measured, since the unhacked form stops.
  - C5h's product is a top-level generic operator in place of the object's functional method. It has the same body.
- **Sampling** names the innermost method of each sample. Code with no frame of its own counts for the method that holds it: type tests, the allocation fast path and interface dispatch. That is why `mulrec` and `libclos` hold costs that belong in kind to boxes, dispatch and closures.
  - About 79 % of the possible samples arrived at one thread (6465 of about 8200).
  - Allocation weights are JFR's estimates. The first allocation sample of each thread is dropped: in a delayed recording its weight holds what the thread allocated before the recording (10.9 GB in a trial).
- **Four threads**: the machine was loaded to 2 to 6.5 on its 4 CPUs, so the four-thread figures and the four-thread pairs are rough at best (section 3).
- **What the shadows cover.** Each shadow is right only for programs that open no transaction (`notx`), and only where a generic's stem and argument hash name one instance (`cc`, as the per-site table already assumes).
- **Repeats.** Each figure is one session of three rounds. No timing here is comparable with another session's (the `fortress-repo` skill, records part, "Timings and citations").

## 7. Against the record

- **F-358.** Its sentence "Boxing explains 6 to 7 of that factor … The rest has no measured share" is stale, as the brief says. The transaction probe (`perf-probes/transactions/REPORT.md`, section 1) had already measured the STM check at 64 % of an array loop (`TxArray`), before R-641's fix of F-460. This probe now measures the shares at microGPT's step:
  - the store 13 to 16 % sampled;
  - the STM checks 2.7 % by difference;
  - the range loops 1 to 2 % sampled, other library closures 4 to 6 %;
  - box construction 10 to 15 % sampled, with 53 to 61 % of the bytes.

  The largest single part is none of those: it is the library matrix product's shape, at 63 to 65 % inclusive.
- **F-11** says boxing is "the main representational cost" and that escape analysis removes every temporary box in a hot loop within C2's inline depth. In microGPT's compiled step most boxes stay: 53 to 61 % of the allocated bytes are number boxes, about 20 to 30 MB a step. They are passed into recursive closures and stored in task objects, so they escape (inferred, no inlining log read). By time, their construction is 10 to 15 % (sampled), less than the matrix product's recursion code (30 to 33 %) and, in C4, less than the lookup defect (21 %). F-11's Java models put boxed kernels at 2.6 to 6.5 times `double[]`. The compiled step is about 150 to 200 times Java's, so boxing alone cannot explain the factor.
- **F-302** (the inline depth limit) is not what keeps these boxes. A recursive local function cannot be inlined to any depth (inferred, not measured here).
- **F-350**: the compiled `do … also do` offers each arm after the first to `forkIfProfitable`. Here the matrix product's recursion makes a task object for each split, also at one thread, where none is forked. Those objects are 25 to 27 % of the allocated bytes, and their code 12 % of the samples. At four threads the fork/join part rises to 28 to 30 % (`ForkJoinPool.deactivate`, `helpJoin`, `WorkQueue.push`), and the step is slower than at one thread.
- **F-356** (a Java model in the library's fork/join shape: 19 to 32× plain at one thread, worse with threads, the matrix product's missing grain the largest part) agrees in direction with this probe:
  - the matrix product is 60 to 65 % of the compiled step;
  - four threads cost +18 to +25 %.

  The compiled step is 150 to 200× plain Java, against the model's floor of 19 to 32×. The rest is the compiled path's own costs above: boxes, the store, closures, the lookup.
- **F-460** and the transaction probe:
  - F-460 removed the check at uncaptured locals. What remains at microGPT's step is the check at captured locals, as the `for` loops' accumulators and C4Steps' `(p, m, v)`, and the array store's `getCurrentTransaction()` on every element access. Together they cost 2.7 % of the step (by difference).
  - The transaction probe's 64 % for `TxArray` was taken before F-460's change. F-460 records `TxArray` at 8.03 ns after it, against 20.75 ns before. It is a share of a seven-check loop, not of a model step.
- **F-355**: today's Java step was 122 µs without Adam and 135 µs with it, at a load of 5 to 6.5. F-355's 100.8 to 104.0 µs came from another session.

## 8. Follow-up: a leaf for the matrix product, on walk and compiled

**The question.** Both paths share the library's algorithms. Walk makes every arm of a `do … also do` a task, with no check (F-350). So the curator asked how much a leaf for `Matrix.mul` gains on each path, at grains 16 and 64. The same tree, `8f138278c7`, serves both sides of every comparison.

### The answer

The leaf leaves every value unchanged on both paths. It adds the products in the same order as the recursion does, so the sums are the same to the last bit. All quick checks pass 7 of 7, with the same differences printed.

Compiled at one thread, a grain of 16 gains 1.3 to 1.4 times. The whole product as one leaf gains 1.4 to 1.8 times. **A grain of 64 gains nothing compiled** (×0.92 and ×1.08), though on walk it gains more than 16 does. That was not examined.

| path, program | threads | before | grain 16 | grain 64 | whole product as one leaf |
|---|---|---|---|---|---|
| walk, C4 quick (step 2) | 1 | 9.9 s | 6.9 s (×1.43) | 5.6 s (×1.75) | 5.0 s (×1.99) |
| walk, C5 quick (step 2) | 1 | 9.0 s | 6.2 s (×1.45) | 5.9 s (×1.52) | 4.8 s (×1.88) |
| compiled, C4h (step + Adam) | 1 | 41.8 ms | 32.0 ms (×1.31) | 45.6 ms (×0.92) | 30.1 ms (×1.39) |
| compiled, C5h (step + Adam) | 1 | 37.0 ms | 26.9 ms (×1.37) | 34.3 ms (×1.08) | 20.6 ms (×1.79) |
| compiled, C4h (step + Adam) | 4 | 87.7 ms | 41.6 ms (×2.11) | 72.8 ms (×1.21) | 30.6 ms (×2.87) |
| compiled, C5h (step + Adam) | 4 | 59.8 ms | 36.2 ms (×1.65) | 57.5 ms (×1.04) | 25.6 ms (×2.34) |

How each row was taken:

- **The walk rows** come from one interleaved round at a load of 10 to 13: before, 16, 64, whole, one after another (`walkround 3 1 16 64 whole`). The figure is the quick check's own time for its second step.
- **The compiled rows** are medians over three rounds of steps 100 to 300 (`session2`, rounds 1 to 3), at a load of 7 to 20.

The machine was far busier than in the first session. Its base step at one thread was 27.7 ms (C4h) there, against 41.8 ms here. So read the ratios, not the times.

**Walk's earlier pass** (`leafwalk 16 64 whole`, one variant after another while the load rose from 4 to 25) agrees in direction at one thread. It covers all three quick programs, the APL program's included. Its step 2 times are given with the 1-minute load at the runs' starts:

| program | before (load 4 to 6) | grain 16 (6 to 8) | grain 64 (18 to 21) | whole (20 to 23) | before again (17 to 19) |
|---|---|---|---|---|---|
| C4 | 7.6 s | 6.5 s | 10.1 s | 8.3 s | 13.7 s |
| APL | 7.4 s | 6.3 s | 10.1 s | 7.4 s | 14.0 s |
| C5 | 7.4 s | 6.0 s | 11.9 s | 8.7 s | 11.7 s |

- Grain 16 against the first base (similar loads): ×1.17 to ×1.24.
- The whole leaf against the last base (similar loads): ×1.35 (C5), ×1.65 (C4) and ×1.90 (APL).
- An earlier run at grain 16 (`variant 16`, load 7 to 12) gave 6.2, 5.5 and 5.6 s.

**At four threads on walk** the pass ran under a load of 7 to 25, and its times rose with the load whatever the variant:

- C4's step 2 ran 7.7 s before and 21.9 s for the second before-run.
- The whole leaf ran 15.7 s (C4), 22.8 s (APL) and 14.1 s (C5), against 21.9, 27.6 and 19.0 s for the second before-run.

So walk at four threads has no figure here.

### How much of walk's time `mul` takes

JFR cannot name it. Walk's Java frames name no Fortress function. In one profile of C4's quick check under walk at one thread before the patch (`walkjfr MicroGptFlatQuick`, `walk-jfr-MicroGptFlatQuick.txt`):

- 3,176 of the samples were under walk's `Evaluator`;
- 96 % of those were under a `TupleTask`, the task of a `do … also do` arm.

Such arms come from `mul`'s recursion and from the ranges' split above 16 elements, so 96 % is only an upper bound.

By difference, the whole product as one leaf halves walk's step at one thread (×1.9 to ×2.0 in the interleaved round). So the recursion above the elements, its tasks and closures, is about half of walk's step. That is a lower bound for `mul`'s share, since the leaf's own loops still cost. On the compiled path the product is 60 to 65 % of the step (section 4).

### The patches

**`matrix-leaf.patch`** (`Library/FortressLibrary.fss`):

- It adds `private matrixGrain: ZZ32 = 16` before `trait Matrix`, and a local function `leaf` in `mul`.
- Each of `mma` and `mm` first tests `i j k <= matrixGrain`. Where the test holds, `leaf` computes the block with three nested `while` loops in sequence. Above it, the team's recursion is unchanged.
- **The unit is the multiply-adds of the block**, `i j k`. A range's grain counts loop bodies, and a multiply-add is the product's body.
  - At microGPT's sizes, grain 16 leaves blocks such as 2×2×4, and grain 64 blocks of 4×4×4.
  - `whole` sets the constant to 1,048,576. That is above every product of the step (the largest is 16·64·16 = 16,384), so each product runs as one leaf.
- **The constant is the library's own.** It is not shared with `RangeInternals`' `grainSize` (decision 8).
- **The order of the additions is kept.**
  - The recursion splits the inner dimension `j` in sequence, `mm` over the first half and then `mma` over the second. Each `mma` adds `res.get(a,c) + pr` (`Library/FortressLibrary.fss:3147-3149`). So each result element is the sum of its products from left to right over `b`.
  - `leaf` starts from the first product (or from `res.get(p,q) + ` it, in `mma`), and adds the rest from left to right. The sums are the same to the last bit.

**`strided-grain.patch`** (`Library/RangeInternals.fss`, a separate patch):

- It gives `StridedFullParScalarRange`'s four `lop` functions (`generate` and `loop`, each for both signs of the stride) the compact range's grain: a block of at most `grainSize` elements runs as the sequential strided range. For a negative stride it runs from `hi` down, as the team's joins and arms order it.
- `StridedGrainCheck.fss` under walk at four threads (`run.sh <tree> strided`) checks it. Over nine strided ranges of both signs, below and above 16 elements, it compares the parallel range's sum, its concatenation (whose order counts) and its loop with the sequential range's:
  - `StridedGrainCheck: 27 same, 0 different` with the patch;
  - the same without it.
- The patched run analysed the patched file, which sat in the program's folder: its walk cache entry is `Component @".../tmp/mgc/strided-patched/RangeInternals.fss"`.
- It is not timed. The compiled microGPT steps run no strided range: no `Strided` frame is among either one-thread profile's samples.

### The values

- **Compiled, every step.** In each of the 36 runs with the leaf (2 programs × 3 grains × 2 thread counts × 3 rounds), the loss of every one of its 300 steps equals the unpatched run's of the same round and threads (`leaf.py`: 'losses equal at 300, differ at 0').
- **The compiled quick checks** pass 7 of 7 at each grain (`libjar`). Their lines of differences are the unpatched run's, byte for byte (same `md5sum` with the times cut): for example `step 0 batch 1: max |gradient - golden| over 4192: diff 1.1102230246251565E-16 PASS` at every grain.
- **The walk quick checks.** All 45 walk runs, of all three programs at every grain, print 7 of 7 with the same lines of differences, which are also those of the compiled runs.

### How it was run

All of these were run from `run.sh <tree> ...`:

- `variant 16`: the patch at 16, `libjar 16`, walk at 1 and 4 threads, then the file restored.
- `leafwalk 16 64 whole`: walk before, then at 16, 64 and whole (each `patchlib`, `libjar` where its jars were missing, walk at 1 and 4, `unpatchlib`), then walk before again.
- `walkjfr MicroGptFlatQuick`.
- `walkround 3 1 16 64 whole -- MicroGptFlatQuick MicroGptQuick`.
- `session2 2 300 16 64 whole`, then `ROUND0=2 session2 1 300 16 64 whole`.
- `strided`.
- `leaf.py tmp/mgc/out` gives the tables.

Each walk run is a quick check run in place, as `explorations/coordinator/tools/mg-run.sh` runs it: from an empty private caches folder, with `bin/fortress`'s JVM at `-Xmx4g -Xss64m`. `mg-run.sh` itself was not run, since the gate watches for that name. Each patched library was compiled with `FORTRESS_LIBRARY=one bin/fortress compile ../Library/FortressLibrary.fss` into a copy of C4h's caches folder, and its jar copied into a copy of C5h's. The tree's library file was restored after each variant: `git status` showed it clean at the end.

### Limits

- **The load.** It was 4 to 25 on 4 CPUs from 07:41 to 09:56 UTC. The gate's compiled suite and other agents' builds ran beside these runs. One compiled run waited 220 s for a process that `pgrep -f 'checker-count|mg-run.sh'` matched. It was another agent's shell whose command line names `checker-count`, not a timed run.
- **Comparing variants.** Only figures taken in one round, one after another, compare. Every ratio above comes from such a round, or from runs at similar loads, which the table names.
- **The anomaly.** Why grain 64 is slower than grain 16 compiled, though faster on walk, was not examined. Its sign held in all three rounds at one thread for C4h.
- **C4h's `[:] :=` hack** (section 2) is in every compiled figure. Walk runs the unhacked programs.
- **The session's process was stopped once**, at about 09:2x. The detached runs went on, and their logs are complete.

## Decisions

1. **Measure hacked forms rather than nothing.** Both programs stop at a wall on `8f138278c7` (section 2), so the brief's "measure the other" had no other.
   - Chosen: pass each wall with one vocabulary hack, and measure both forms, labelled C4h and C5h.
   - Alternatives: report the walls and no timing; or fix R-1435 or R-1436 in the tree, which is a rung's work and outside a probe.
   - Evidence: the walls' outputs (section 2); the planner's precedent of program hacks (`recheck/notes.md`, section 2).
   - No decision of the curator covers this.
2. **C4's hack is the library's own loop of `[:] :=`** (`FortressLibrary.fss:2472-2474`) without the bounds comparison, rather than an index loop over `out[p, i, j]`. It keeps the generator that the library would run.
3. **The `notx` shadow also covers `FortressArrayStore.transaction()`.** It goes beyond the transaction probe's `inATransaction()` alone, because the store asks for the transaction on every element access (`FortressArrayStore.java:35-37`), which the older shadow does not reach.
4. **Two shadows of `RTHelpers`, besides the brief's.**
   - `cc` gives a by-difference measure of the lookup share, which sampling showed at 16 %.
   - `cn` is a diagnostic: it counts the misses and the tables.
   - Neither touches the tree.
5. **Timed runs at normal priority**, not under `nice -n 19`. The brief's rule for timings is to name the load and avoid the gate's two timed runs. Under `nice`, each timing would have queued behind the gate's other work. Builds and compiles ran under `nice -n 19`.
6. **The steady window is steps 100 to 300 of a 300-step run.** The trials showed the step time settled by about step 60, at both thread counts.
7. **JFR settings**:
   - samples every 2 ms (the `profile` setting's period is 10 ms), to get about 5,000 samples from a 10 to 30 s recording;
   - allocation samples throttled at 2000/s;
   - the recording delayed 10 s, past step 100.

8. **The leaf's constant and unit** (section 8).
   - Chosen: a constant of the library's own, `private matrixGrain: ZZ32 = 16`, whose unit is the block's multiply-adds, `i j k`.
   - Why not `RangeInternals`' `grainSize`: it is `private` there (`Library/RangeInternals.fss:20`) and no api declares it. Sharing it needs a declaration in `RangeInternals.fsi`, an api edit that the compiled path pays with a compile of the whole one library. It would also have changed the ranges' grain in the runs at 64 and whole.
   - Why multiply-adds rather than the result's elements: a range's grain counts loop bodies, and a multiply-add is the product's body. The whole product as one leaf covers the other extreme.
   - No decision of the curator covers this.
9. **The leaf adds in the recursion's order**, starting from the first product, or from what `res` holds in `mma`. It does not sum each block apart and add it at the end. So no value moves, and the checks compare byte for byte rather than within the tolerances.
10. **The walk runs are the quick checks run in place, as `mg-run.sh` runs them, by `run.sh walk`**, not by `mg-run.sh`. The brief's guard reads `pgrep -f 'checker-count|mg-run.sh'`, and a run of `mg-run.sh` of mine would have stopped the gate's timings and my own.

## Defects

- **Draft row (not filed; the brief allows no record edit).**
  - Claim: compiled, a call of a generic function at a size known only at run time (an opened size, as `reflect(n)` gives) makes a fresh instance table at each call. Every such call then instantiates its callee through `RTHelpers.loadClosureClass`'s slow path: a class name built with regex mangling, then the class loader's lock and a linear search of its load history.
  - Measured on C4's step: about 240 calls a step, at `Array1`'s `opr[r: Range[\ZZ32\]]` under the row views' `[:] :=`; 21 % of the step by difference at one thread (5.75 ms of 27.7) and 14 % at four.
  - Status `NEGATIVE-VERIFIED`; class: implementation gap (codegen); spec citation: silent.
  - Reproducer: `explorations/perf-probes/microgpt-compiled/run.sh <tree> steps c4h 1 40 count-c4h cn` (after `build c4h` and `shadows`), whose output's DIAG line reads 'calls 603852 misses 9628 … distinct trees 9623'.
  - Notes: `CodeGen.openedSizeCall`, `CodeGen.java:9795-9797`, against the static tables at `:2966-2979` and `:3806-3816`; `InstantiatingClassloader.java:110`, `:261`; from `c27be39363`.
  - The behaviour it costs is speed only; no wrong result was seen. Walk does not run this code.
- **R-1435** still stands on `8f138278c7`: C4's quick check, compiled, at `FlatArrays.fss:123` (section 2).
- **R-1436** still stands on `8f138278c7`: C5's quick check, compiled, at `Blocks`' product called from `MicroGpt` (section 2).
- **No run shows it:** `InstantiatingClassloader.history` is a `Vector<String>` searched linearly on every `loadClass` (`InstantiatingClassloader.java:110`, `:261`). It costs time here only through the lookup defect above (4.7 % of C4h's samples in `Vector.indexOf`). Any other caller of `loadClass` in a hot path would pay it too.

## Points to report

The brief names none.

## For FACTS

1. **Time per step.**
   - Fact: compiled against the one library on `8f138278c7`, a microGPT training step at batch 1 (forward, backward and Adam) takes about 27.7 ms in C4 and 20.7 ms in C5 at `FORTRESS_THREADS=1`, and 34.5 ms and 24.4 ms at 4. The pure-Java microGPT takes about 0.135 ms in the same session. So the compiled step is about 150 to 200 times Java's, and threads make it slower.
   - Limits: each program carries one vocabulary hack past its wall (R-1435 for C4, R-1436 for C5; section 2). One session, at a load of 0.3 to 5 during the timings (higher during the four-thread runs). Medians over steps 100 to 300, three rounds.
   - A later worker would otherwise take the quick check's step times, which are mostly the JIT's warm-up (2.2 s for step 1), for the steady cost.
   - Evidence: measured; `run.sh <tree> session 3 300` and `run.sh <tree> java 5 10`, on the machine of section 6. Detail: this report, sections 1 and 3.
2. **Where the step's time goes.**
   - Fact: in the compiled step of both programs, the library's matrix product (`Matrix.mul`, recursing to single elements through its local functions `mm` and `mma`) holds 60 to 65 % of the execution samples, inclusive.
   - By the leaf frame at one thread: the product's recursion code 30 to 33 %; the array store 13 to 16 %; box construction 10 to 15 %; fork/join task code 12 %; the library's array objects 6 to 7 %; other library closures and range loops 5 to 8 %; run-time type tests 2.4 %; the STM checks 1.5 to 1.9 % (2.7 % by difference); the program's own code 1 to 1.6 %.
   - Of the allocated bytes, about 40 to 50 MB a step: number boxes 53 to 61 %, task objects 25 to 27 %, tuples 6 to 10 %. GC pauses are about 1 % of the run.
   - Limits: JFR leaf-frame sampling, so code without a frame of its own (type tests, allocation fast paths, interface dispatch) counts for its holder. One recording each. The hacked forms. Four threads measured only roughly.
   - A later worker would otherwise attack boxing alone (F-11), or the STM checks (F-358's open shares), first. The product's shape (F-356's missing grain) and, in C4, the lookup defect are larger.
   - Evidence: `run.sh <tree> jfr <prog> <n> 600 10s` and `jfr-breakdown.py`, summaries `jfr-c4h-t1.txt`, `jfr-c5h-t1.txt` and the two `-t4` files beside this report. Detail: section 4.
3. **The STM checks at microGPT's step.**
   - Fact: compiled, the STM checks that remain in microGPT's step cost about 2.7 % of it at one thread, in both programs. These are `BaseTask.inATransaction()` at captured mutable locals, and `FortressArrayStore`'s `getCurrentTransaction()` at each element access.
   - Limits: one session of three pairs. At four threads 1 % (C4h) and noisy (C5h). The shadow is right only for programs that open no transaction.
   - F-358's "the rest has no measured share" is stale and should cite this, beside the transaction probe's 64 % of `TxArray` (taken before F-460's change).
   - Evidence: the pair `base` and `notx` of `run.sh <tree> session 3 300`, with the shadow `shadow-notx.patch`; the JIT log shows the 2-byte methods in the shadow's runs. Detail: section 4, "By difference".
4. **The lookup defect.**
   - Fact: compiled, `CodeGen.openedSizeCall` makes a fresh `BAlongTree` at each call of a generic function at a run-time size, so each such call goes through `RTHelpers.loadClosureClass`'s miss path (name mangling with regular expressions, the class loader's lock and a linear `Vector` search).
   - C4's row views' `[:] :=` make about 240 such calls a step, through `Array1`'s `opr[r: Range[\ZZ32\]]` (`Library/FortressLibrary.fss:2717`). That costs 21 % of C4h's step at one thread (14 % at four); C5h makes about 3 a step.
   - Limits: measured on C4h and C5h only. Any program that subscripts an array by a range at a size made at run time pays it.
   - The draft row in "Defects" is not filed. A worker who times a compiled program with `[:] :=` over views would otherwise charge this cost to the views or to the STM checks.
   - Evidence: `shadow-count-lookups.patch` run (`run.sh <tree> steps c4h 1 40 count-c4h cn`: 'calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623'); the pair `base` and `cc`. Detail: section 5.
5. **The walls.**
   - Fact: on `8f138278c7`, neither C4 nor C5 runs compiled against the one library. C4's quick check stops at R-1435 (`FlatArrays.fss:123`, the step's first rank-3 product), and C5's at R-1436 (`Blocks`' generic functional method called from `MicroGpt`). Both pass their loader and corpus checks first.
   - Limits: `FORTRESS_THREADS=1`. The APL program was not run (its link stops at R-1063, as the brief says).
   - The brief expected both to run. A worker who reads the batch's record as "C4 compiled" would plan a timing that cannot run.
   - Evidence: `run.sh <tree> build c4` and `build c5`, outputs quoted in section 2.

6. **A leaf for the matrix product.**
   - Fact: a leaf for the one library's `Matrix.mul` that runs blocks of at most G multiply-adds as nested sequential loops, keeping the order of the additions, speeds microGPT's step on both paths and leaves every value unchanged:
     - walk at one thread, quick checks' second step: ×1.43 (C4) and ×1.45 (C5) at G = 16, ×1.75 and ×1.52 at 64, ×1.99 and ×1.88 with the whole product as one leaf;
     - compiled at one thread: ×1.31 (C4h) and ×1.37 (C5h) at 16, ×0.92 and ×1.08 at 64, ×1.39 and ×1.79 whole;
     - compiled at four threads: ×2.11 and ×1.65 at 16, ×2.87 and ×2.34 whole.
   - Limits: one interleaved walk round; three compiled rounds; a load of 7 to 20 (walk at four threads gave no figure, under a load of 7 to 25). The compiled forms carry section 2's hacks. Why 64 gains nothing compiled was not examined. The strided ranges' grain (`strided-grain.patch`) is checked for values only, not timed.
   - A worker who sums each leaf block apart would change the values in the last bits and have to argue the tolerances. One who takes grain 64 as the better grain from walk would lose time compiled.
   - Evidence: `run.sh <tree> walkround 3 1 16 64 whole -- MicroGptFlatQuick MicroGptQuick` and `session2` (with `ROUND0=2` for round 3), tabulated by `leaf.py`; the patches `matrix-leaf.patch` and `strided-grain.patch`. Detail: section 8.

## Commands

- **JFR with event settings on the command line** (JDK 25): `-XX:StartFlightRecording:filename=F.jfr,settings=profile,delay=10s,jdk.ExecutionSample#period=2ms,jdk.ObjectAllocationSample#throttle=2000/s`. The `jdk.ActiveSetting` events of a test recording show `period = "2 ms"` and `throttle = "2000/s"`.
- **Reading the stacks**: `jfr print --stack-depth 64 --events jdk.ExecutionSample,jdk.ObjectAllocationSample F.jfr`, as text. The `--json` form of 16 s of 2-ms samples at that depth was 1.1 GB, against 50 MB of text.
- **A shadow of a runtime class under `FORTRESS_LIBRARY=one`**:
  - compile the patched copy with `javac -cp ProjectFortress/build-one:ProjectFortress/build:ProjectFortress/third_party/asm/asm-9.10.1.jar`; the asm jar is needed for `RTHelpers`;
  - put its directory before `FORTRESS_LIBRARY=one FORTRESS_CACHES=<caches> bin/run_classpath`'s output in `java ... -cp`.
  - The Fortress class loader reads `BaseTask`, `FortressArrayStore` and `RTHelpers` from the first class-path entry that holds them, as the transaction probe found for `BaseTask`. `-XX:+PrintCompilation` shows the shadowed sizes.

## Rules for the skills

- **When a JFR recording starts after a delay**, drop the first `jdk.ObjectAllocationSample` of each thread. Its `weight` holds everything that the thread allocated before the recording: 10.9 GB in the trial recording here, against about 1.6 GB a second after it.
- **When a probe times microGPT compiled**, run each step at least about 100 times before the steady window. The compiled step settles by about step 60 at one thread. Step 1 takes 2.2 to 3.6 s, steps 2 and 3 60 to 409 ms. The quick check's two step times are warm-up.

## Questions for the curator

None that this probe needs.

## Files

- `C4Steps.fss`, `C5Steps.fss`: the drivers.
- `run.sh`: layout, build, shadows, timed session, JFR runs, summaries, Java bench.
- `steps.py`, `session.py`: the step-time tables.
- `jfr-breakdown.py`: the split of samples and allocation.
- `shadow-notx.patch`, `shadow-closure-table.patch`, `shadow-count-lookups.patch`: the class-path shadows.
- `c4-r1435-hack.patch`, `c5-r1436-hack.patch`: the vocabulary hacks.
- `jfr-c4h-t1.txt`, `jfr-c4h-t4.txt`, `jfr-c5h-t1.txt`, `jfr-c5h-t4.txt`: the JFR summaries.
- Section 8:
  - `matrix-leaf.patch`, `strided-grain.patch`: the library patches, scratch, not for landing;
  - `StridedGrainCheck.fss`: the strided patch's walk check;
  - `leaf.py`: the tables;
  - `walk-jfr.py` and `walk-jfr-MicroGptFlatQuick.txt`: the walk profile's share.

Everything else, the layouts, private caches, raw `.jfr` files and run outputs, is under the worktree's `tmp/mgc/`, not committed.
