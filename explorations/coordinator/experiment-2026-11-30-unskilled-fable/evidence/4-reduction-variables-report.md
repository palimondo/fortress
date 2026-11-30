# `s += a[i,j]` in a `for` loop: is it a race?

## Verdict

- **Claim A** ("the loop is parallel and the updates race; a sum must be written `SUM[...]`") is **partly right**. It describes both implementations today correctly. I ran the loop, and the updates are lost at four threads on walk and on the compiled path. As a rule of the language as designed, though, it is wrong: for exactly this loop, the specification makes `s` a reduction variable and the loop race-free. "Must" also overstates the case. `atomic do s += … end` is correct today too, though it serialises the updates, and so is a `seq` loop.
- **Claim B** ("as specified, `s` is a reduction variable, no race by design; A presents an implementation gap as a rule") is **partly right**. The design half is right for this loop, because the loop meets the three conditions of the specification's Reduction Variables section. But B reached this without reading the conditions, and they matter. If the body also reads `s`, or mixes `:=` or another operator into the updates, or `s` is captured by a function or is a field, then `s` is an ordinary shared variable and the update is a data race under the memory model. B is also wrong to treat A as merely misleading:
  - the gap is real on both paths;
  - the team itself marked reduction variables "not yet supported" in the 1.0 specification;
  - the revival's record (ledger row 59) and its skill give A's advice as the working rule.

  A gives good advice, but presents it as a rule of the language when it is a rule of the current implementations.

## 1. The language as designed

All sources below are the specification, read in this tree.

**When `s` is a reduction variable.** `Specification/basic/evaluation/reduction.tex`, §"Reduction Variables" (lines 12-130), sets three conditions on a variable `l` in a thread group:
1. Every assignment to `l` in the group has the form `l ⊕= e`, with exactly one operator `⊕` (or its group inverse `⊖`). `⊕` must be a reduction operator for `l`'s type `T`, which means that `T` extends `Monoid[\T, ⊕\]`.
2. The group reads the value of `l` nowhere else.
3. `l` is not a free variable of a functional, and this includes the receiver's fields in a method.

**The specification's own example has this loop's shape.** `arraySum` reads `sum: ZZ64 := 0; for i <- a.indices do sum += a[i] end; sum` (lines 78-95).

**Intended semantics.** The strategy is OpenMP's (lines 40-46, 67-76):
- each iteration starts from `Identity[\⊕\]`;
- the partial values are combined at the end of the group;
- the association of the terms is arbitrary and guided by the generators, while their order is the generator's natural order;
- other threads that touch `l` during the loop may see arbitrary values, and may lose their updates.

**Supporting sections:**
- `Specification/basic/expressions/for.tex:34-35`: "The body of a `for` expression can make use of reduction variables". Lines 25-30 say that each iteration must be assumed to run in parallel unless every generator is `sequential`.
- `Specification/advanced/parallelism-locality/defining-generators.tex:268-299` gives the desugaring of a `for` loop that has reduction variables: `(r1,…,rn) ⊕= T[...](gs)(do (r1,…,rn) := Identity[\⊕\]; block; (r1,…,rn) end)`. Lines 497-500 say that a loop whose generator is wrapped in `sequential` needs no reduction variables.
- `Specification/basic/memory-model.tex:426-437` gives a reduction variable a distinct location for each iteration, initialised to the identity, and writes the result back after the loop.

**When the conditions do not hold,** `s` is an ordinary mutable variable that the iterations share:
- The memory model's Programming Discipline (`memory-model.tex:62-75`) says: "Updates to shared mutable locations must always be performed using an `atomic` expression".
- Its introduction (lines 15-19) says that without reductions or `atomic`, "*data races* will occur and programs will behave in an unpredictable way".
- Its stylistic guidelines (lines 88-91) say: "Where feasible, reduction must be used in favor of updating a single shared object."
- A compound assignment is one read, one operator call and one write. Nothing in it is atomic (`Specification/basic/expressions/bindings.tex:70-85`).

**Status in the team's specification.**
- `\note{Reduction variables are not yet supported.}` heads `reduction.tex`, `for.tex`, `also.tex:15` and `case.tex:77`.
- The same notes are in `Specification-1.0-frozen/`. The file entered git in 5a68404fdf (2012-07-19, David Chase, a bulk import). So the note is the team's own statement of their implementation's status, not the revival's.
- The revival added a revision to `Specification/basic/evaluation/parallelism.tex:16-22`: "Reduction variables are not supported."

**Papers.** A grep of `Papers/` finds no "reduction variable". The papers (Dispatch, Types, Variance, Welterweight and others) cover types and dispatch, so they are silent here.

**Conclusion:** for the note's loop as written, the language as designed has no race.

## 2. The interpreter today: verified by running

**What the source does.** The desugaring takes no account of reduction variables:
- Both paths' `forFor` (`compiler/desugarer/PreDisambiguationDesugaringVisitor.java:419-439` and `PreTypeCheckDesugaringVisitor.java:366`) rewrite `for x <- g do body end` into `g.loop(fn x => body)`. The body becomes a closure over the shared `s`.
- No class under `ProjectFortress/src` names reduction variables.
- The library's `PossibleReductionPair` and `NoReductionPair` (`Library/FortressLibrary.fsi:2057`) serve the distributivity of reductions. They are not the specification's `ReductionPair`.

Program `RowSumRace.fss`:

```
component RowSumRace
export Executable

run(): () = do
    n: ZZ32 = 400
    i: ZZ32 = 3
    a = array[\ZZ64\](n, n).fill(0)
    for p <- 0#n, q <- 0#n do a[p,q] := 1000 p + q end
    expected: ZZ64 = SUM[j <- 0#n] a[i,j]
    println("SUM[j <- 0#n] a[i,j] = " expected)
    for trial <- seq(1#5) do
        s: ZZ64 := 0
        for j <- 0#n do s += a[i,j] end
        t: ZZ64 := 0
        for j <- 0#n do atomic do t += a[i,j] end end
        println("trial " trial ": plain += gives " s ", atomic += gives " t ", SUM gives " expected)
    end
end

end
```

The exact answer is 1279800: 400·3000 plus the sum of 0 to 399.

`bin/fortress walk RowSumRace.fss` at `FORTRESS_THREADS=4` took about 12.6 s:

```
SUM[j <- 0#n] a[i,j] = 1279800
trial 1: plain += gives 1241598, atomic += gives 1279800, SUM gives 1279800
trial 2: plain += gives 1266624, atomic += gives 1279800, SUM gives 1279800
trial 3: plain += gives 1254140, atomic += gives 1279800, SUM gives 1279800
trial 4: plain += gives 1273379, atomic += gives 1279800, SUM gives 1279800
trial 5: plain += gives 1153969, atomic += gives 1279800, SUM gives 1279800
```

At `FORTRESS_THREADS=1`, all five trials give 1279800 for all three forms. The race is therefore invisible at one thread, which is the setting the skill uses by default.

**Record entries this agrees with:**
- Ledger row 59 (NEGATIVE-VERIFIED). A bare `acc := acc + c` in a parallel `for` "silently loses updates above one thread, on walk and on the compiled path". "The specification's reduction-variable form `acc += e` is unimplemented". `atomic` is correct.
- Ledger row 60. Reductions and `__generate` are parallel-safe at four threads.
- The fortress-repo skill, "Parallelism and mutable state".
- POSITIONS and FACTS have no entry on reduction variables.

## 3. The compiler today: verified by running

**`RowSumRace.fss` does not compile, for reasons unrelated to the race:**
- **Against the compiler's prelude:** 'Function array is not defined'. The prelude has no arrays (skill, `references/compiler.md`, line 86).
- **With `FORTRESS_LIBRARY=one`, at `ZZ64`:** the checker refuses `a[p,q] := 1000 p + q` with 'Could not check method invocation Array[\ZZ64,(ZZ32, ZZ32)\]._[_]:= … not applicable to an argument of type (ZZ32, ZZ32, ZZ32)'. In this probe `1000 p + q` is a `ZZ32` and the array holds `ZZ64`. Walk has no static types, so it ran the probe anyway.
- **With `FORTRESS_LIBRARY=one`, at `ZZ32`:** `RowSumRace32.fss` is `RowSumRace.fss` with every `ZZ64` replaced by `ZZ32` and the component renamed. The same refusal remains, now as a rank-2 indexed assignment. Ledger row 1171 records failures of rank-2 subscripts on the compiled path against the one library.

**Rank-1 and read-only rank-2 versions** compile against the one library but die at load with 'Resource not found : n#75$RTTIc.class' (and `n#76$RTTIc` for the second). The array's size is a run-time variable. I did not chase this.

`RowSumRaceC1.fss`:

```
component RowSumRaceC1
export Executable

run(): () = do
    n: ZZ32 = 20000
    r = array[\ZZ32\](n).fill(0)
    for q <- 0#n do r[q] := q end
    expected: ZZ32 = SUM[j <- 0#n] r[j]
    println("SUM[j <- 0#n] r[j] = " expected)
    for trial <- seq(1#5) do
        s: ZZ32 := 0
        for j <- 0#n do s += r[j] end
        t: ZZ32 := 0
        for j <- 0#n do atomic do t += r[j] end end
        println("trial " trial ": plain += gives " s ", atomic += gives " t ", SUM gives " expected)
    end
end

end
```

`RowSumRaceC2.fss`:

```
component RowSumRaceC2
export Executable

run(): () = do
    n: ZZ32 = 2000
    i: ZZ32 = 3
    a = array[\ZZ32\](n, n).fill(1)
    expected: ZZ32 = SUM[j <- 0#n] a[i,j]
    println("SUM[j <- 0#n] a[i,j] = " expected)
    s: ZZ32 := 0
    for j <- 0#n do s += a[i,j] end
    println("plain += gives " s)
end

end
```

**The race itself, without arrays.** `RowSumRaceC3.fss`:

```
component RowSumRaceC3
export Executable

f(j: ZZ32): ZZ32 = 3000 + j

run(): () = do
    n: ZZ32 = 20000
    expected: ZZ32 = SUM[j <- 0#n] f(j)
    println("SUM[j <- 0#n] f(j) = " expected)
    for trial <- seq(1#5) do
        s: ZZ32 := 0
        for j <- 0#n do s += f(j) end
        t: ZZ32 := 0
        for j <- 0#n do atomic do t += f(j) end end
        println("trial " trial ": plain += gives " s ", atomic += gives " t)
    end
end

end
```

The exact answer is 259990000. I compiled the program and ran it with `bin/fortress compile` and `bin/fortress run`, at `FORTRESS_THREADS=4`, with private copies of the caches (`FORTRESS_CACHES`):

```
[compiler's prelude]
SUM[j <- 0#n] f(j) =  259990000
trial  1 : plain += gives  139326660 , atomic += gives  259990000
trial  2 : plain += gives  221977725 , atomic += gives  259990000
trial  3 : plain += gives  219577015 , atomic += gives  259990000
trial  4 : plain += gives  211717365 , atomic += gives  259990000
trial  5 : plain += gives  209841518 , atomic += gives  259990000
[FORTRESS_LIBRARY=one]
SUM[j <- 0#n] f(j) = 259990000
trial 1: plain += gives 212997711, atomic += gives 259990000
trial 2: plain += gives 236384924, atomic += gives 259990000
trial 3: plain += gives 242258535, atomic += gives 259990000
trial 4: plain += gives 235742559, atomic += gives 259990000
trial 5: plain += gives 226399361, atomic += gives 259990000
```

**Result:** the compiled path accepts the loop without a warning. The race loses updates on both libraries, while `SUM` and `atomic` are exact on both. This agrees with row 59's compiled `mySum` figure.

## 4. Is `SUM[j <- 0#n] a[i,j]` correct and idiomatic?

**Correct: yes, verified under walk** (1279800 at four threads, in both `RowSumRace.fss` and `RowSumSlice.fss`):
- `0#n` is the range of `max(0,n)` integers `{0, …, n-1}` (`Specification/basic/expressions/ranges.tex:80-83`). That is one row of an array with lower bound 0, which is what `array[\T\](n,n)` makes.
- Range components must be `ZZ32` (`ranges.tex:42-49`, and the curator's decision on scalar ranges in the skill's `library.md`). A wider `n` is a static error, and walk stops on it.
- `a[i,j]` is the rank-2 subscript. It passes the tuple `(i,j)` as one index (`Specification/basic/types-vals-vars.tex:351`), and `ProjectFortress/tests/Array2SubscriptInBounds.fss` uses it.
- `SUM a[i,:]`, a reduction over the row slice, also gives 1279800 under walk.

`RowSumSlice.fss`:

```
component RowSumSlice
export Executable

run(): () = do
    n: ZZ32 = 400
    i: ZZ32 = 3
    a = array[\ZZ64\](n, n).fill(0)
    for p <- 0#n, q <- 0#n do a[p,q] := 1000 p + q end
    viaGen: ZZ64 = SUM[j <- 0#n] a[i,j]
    viaRow: ZZ64 = SUM a[i,:]
    println("SUM[j <- 0#n] a[i,j] = " viaGen ", SUM a[i,:] = " viaRow)
end

end
```

Output at four threads: `SUM[j <- 0#n] a[i,j] = 1279800, SUM a[i,:] = 1279800`.

**Caveats today:**
- An empty `SUM` with no static argument and no declared result type gives the integer 0, whatever the element type (ledger row 716). Declare the result, as in `s: RR64 = SUM[j <- 0#n] a[i,j]`.
- On the compiled path, the subscript form does not run yet (point 3).
- Until the switch-over, a compiled `SUM` runs its bodies one at a time (`references/compiler.md`, line 140; ledger row 982).

**Idiomatic, and what the team wrote.** The team's demos use exactly this shape:
- `ProjectFortress/demos/npbft.fss:111`: `SUM [j<-0:1023] X[j MOD n1, (3 j) MOD n2, (5 j) MOD n3]`
- `ProjectFortress/demos/aStar.fss:227`: `SUM [i<-(3 i0)#3, j<-(3 j0)#3] …`
- `ProjectFortress/demos/mg.fss:28`: nested `SUM [i<-0:(x-1)] … data[i,j,k]`

In rendered or Unicode form, they would write `∑[j←0#n] a[i,j]`. Where the team accumulated in a parallel `for`, they wrapped the update in `atomic`, as in `ProjectFortress/tests/buffons.fss:32,34` (`atomic do hits += 1.0 end`) and `ProjectFortress/tests/atomic2.fss`. They never relied on reduction variables in code, which fits their "not yet supported" note. In the specification, however, they presented the `+=` loop as the intended form (`arraySum`).

## 5. A corrected note (60 words or fewer)

> Summing. By the specification, `s += a[i,j]` in a parallel `for` makes `s` a reduction variable, but neither walk nor the compiled path implements reduction variables, so today the updates race and are lost above one thread. Write `SUM[j <- 0#n] a[i,j]`, or wrap the update in `atomic`. `s` stops being a reduction variable once the body reads it.

(57 words.)

## What I ran, and what I did not verify

**Runs:**
- walk at 4 and at 1 threads: `RowSumRace.fss`;
- walk at 4 threads: `RowSumSlice.fss`;
- compiled runs on the prelude and on the one library at 4 threads: `RowSumRaceC3.fss`;
- the compile and run attempts in point 3: `RowSumRace`, `RowSumRace32`, `RowSumRaceC1`, `RowSumRaceC2`.

**Side effects:**
- The compiled runs used private copies of the caches, which I deleted afterwards.
- The walk runs added their own entries to `default_repository/caches/interpreter_*`, which git ignores.
- `git status` is clean, and I changed no tracked file.

**Not verified:**
- The compiled behaviour of the exact subscript form, which does not compile or load (point 3).
- Whether the specification's reduction-variable semantics is well defined for `RR64`, whose `+` is not associative. The specification requires a `Monoid[\T,+\]`, and I did not check how the library declares `RR64`'s `+`. Floating-point sums can differ in the last bits under any reduction, `SUM` included.
- Behaviour under `atomic` at more threads or with more contention.

## Extra section: findings outside the five points

- **Possibly unrecorded.** Compiled against the one library, a program whose array size is a local `ZZ32` variable (`array[\ZZ32\](n).fill(0)` with `n: ZZ32 = 20000`) compiles, then dies at load with `Resource not found : n#75$RTTIc.class`. The repro is `RowSumRaceC1.fss` above. A quick ledger grep for `RTTIc` found related rows (408, 763, 1012, 995) but none for this case. Check the record before filing it.
- The compiled checker refuses `a[p,q] := v` on a rank-2 one-library array. This probably falls under ledger row 1171.
- The race is invisible at the default `FORTRESS_THREADS=1`. A suite run at four threads, once each, may or may not catch it (row 59).
