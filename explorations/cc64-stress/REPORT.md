<!-- The CC64 stress test of P-192, built and measured on 2026-12-13 from `main` at 13e683a145 (programs run unchanged at fddda816bc, which changed only record files): a Mandelbrot program whose own `value object CC64(re: RR64, im: RR64)` is generated and never stored, and a stored form that holds CC64 in the library's plain arrays; both pass their asserts under walk and compiled on the one library, with no trait declared on CC64, and the sized `Vector`/`Matrix` need `Number` and `MultiplicativeRing[\CC64\]` and then stop at `+` (R-1356). -->

# The CC64 stress test: what it is and where it runs today

The curator's criterion of 2026-12-13 (P-192): the array and representation work succeeds when a program's own value type runs as the built-in number types run, by the same general mechanism, measured by a complex number `value object CC64(re: RR64, im: RR64)` in two forms. This folder holds the two forms and the probes of what the library asks of CC64. Everything here is boxed today; the timings are the boxed baseline.

## 1. What was built

| file | what it is |
|---|---|
| `CC64Mandelbrot.fss` | The arithmetic form. Adapted from `explorations/mandelbrot_swifty.fss`: `value object CC64` with `+`, `TIMES` and a getter `norm2`, an imperative orbit (`while`) and a functional one (tail recursion), over a 64 x 32 grid of [-2,2) x [-2,2), cap 64 iterations. No CC64 is stored in an array. |
| `CC64MandelbrotStored.fss` | The stored form. The same CC64 and orbit; the grid of `c`, the escape counts and the final `z` written into library arrays by three factories, `array2[\CC64,32,64\]()`, `array1[\CC64,2048\]()` (row-major) and the plain `array[\CC64\](h, w)`, and every checksum read back from them. |
| `probes/VectorBare.fss`, `VectorNumber.fss`, `VectorRing.fss`, `VectorNumberRing.fss`, `MatrixBare.fss` | What `vector`/`matrix` (the sized `Vector`/`Matrix`) ask of CC64: CC64 extending nothing, `Number` alone, `MultiplicativeRing[\CC64\]` alone, both. Each builds a `vector[\CC64,4\]()` and a `matrix[\CC64,2,2\]()`, writes and reads elements, then calls the library's `v + v`. |

The expected values come from a Python reference that repeats the same IEEE operations in the same order (`(z TIMES z) + c`, `c = (-2.0 + k dx, -2.0 + r dy)`, `dx = 1/16`, `dy = 1/8`, both exact).

### What `CC64Mandelbrot.fss` asserts

- the total of all escape counts over the grid is 19046, by the imperative counter and by the functional counter, each summed by `SUM[r <- 0#h, k <- 0#w]`;
- 215 cells reach the cap of 64;
- seven spot cells, each its count by both counters and its final `z` exactly (`z = CC64(zre, zim)`, which falls back to `SEQV`, field by field, since CC64 declares no `=`): (16,32) c=0: 64, z=0; (16,0) c=-2: 64, z=(2,0); (0,0) c=-2-2i: 1, z=(-2,-2); (16,16) c=-1: 64, z=0; (20,40) c=0.5+0.5i: 5, z=(3.28515625, 1.34375); (12,40): 5, z=(3.28515625, -1.34375); (10,22) c=-0.625-0.75i: 5, z=(1.8624238581709314, 1.6546916337064204);
- `(1+2i)(3+4i) = -5+10i`;
- then 5 timed repetitions of both totals, each asserting 19046; it prints `PASS` last.

### What `CC64MandelbrotStored.fss` asserts

- the row-major sequential sum of the final `z.re` is -470.30029335429936 exactly (the reference `ref`);
- `array2`: the stored counts total 19046 (by `SUM` over the indices, and by `SUM[n <- ns2] n`, the array as a generator), 215 at the cap, the stored `z.re` sum within 1e-9 of `ref` (a parallel `SUM` may add in another order), and at every one of the 2048 cells the stored `c`, count and final `z` equal a fresh computation (`checkAt`); two spot reads;
- `array1`: the same total and `z.re` sum by indices, and by the array as a generator (`SUM[n <- ns1] n`, `SUM[z <- zs1] z.re`, `SUM[z <- zs1] (if z.norm2 <= 4.0 then 1 else 0 end)` = 215), and the per-cell check;
- `array` (plain, 2-D, `a[r, k]`): the same total, `z.re` sum and per-cell check;
- 5 timed stored passes (`storedPass`: build an `array2` of `c`, write counts and `z` into two more, `SUM` the counts), each asserting 19046; `PASS` last.

The compiled asserts are live: a copy of the arithmetic form with 19047 expected, compiled and run under the one library, stopped with `FAIL: imperative total of escape counts is 19046` and `FortressException: class fortress.FortressLibrary$FailCalled`, exit 1 (scratch copy, not committed).

## 2. What CC64 had to extend, per container

Setup of every run: the lines of the skill's build-and-caches part (JDK 25, `FORTRESS_THREADS=1`, `TMPDIR` and `-Djava.io.tmpdir` at `tmp/`), run from this folder; compiled runs with `FORTRESS_LIBRARY=one`, whose `default_repository/caches-one` held the fourteen components' jars of the current build (stamps equal).

| container | walk | compiled, one library |
|---|---|---|
| `array[\CC64\](h, w)` (plain `Array[\E,(ZZ32,ZZ32)\]`) | nothing | nothing |
| `array1[\CC64,n\]()` (`Array1`) | nothing | nothing |
| `array2[\CC64,m,n\]()` (`Array2`) | nothing | nothing |
| `vector[\CC64,n\]()` (`Vector`) | nothing checked (see below) | `Number` and `MultiplicativeRing[\CC64\]` |
| `matrix[\CC64,m,n\]()` (`Matrix`) | nothing checked | `Number` and `MultiplicativeRing[\CC64\]` |

So the plain arrays ask nothing: the stored form's CC64 is the same bare `value object` as the arithmetic form's, with no `extends`. `array1` and `array2` at CC64 give plain arrays (their `typecase` builds a vector or matrix only at the eight number types, F-229), which is what lets them take a CC64 that is no ring.

For `Vector` and `Matrix`, the compiled checker's refusals, verbatim (`FORTRESS_LIBRARY=one ../../../bin/fortress compile P.fss`, exit 255):

CC64 extending nothing (`probes/VectorBare.fss`):

    VectorBare.fss:10:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound Number.
    VectorBare.fss:14:7-21:
        Ill-formed type: Vector[\CC64,4\]
        The static argument CC64 does not satisfy the corresponding bound MultiplicativeRing[\CC64\].
    VectorBare.fss:14:7-21:
        Ill-formed type: Vector[\CC64,4\]
        The static argument CC64 does not satisfy the corresponding bound Number.
    File VectorBare.fss has 3 errors.

`extends Number` (`probes/VectorNumber.fss`):

    VectorNumber.fss:10:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound MultiplicativeRing[\CC64\].
    ...
    File VectorNumber.fss has 2 errors.

`extends MultiplicativeRing[\CC64\]` (`probes/VectorRing.fss`):

    VectorRing.fss:23:7-21:
        Ill-formed call of vector:
        The static argument CC64 does not satisfy the corresponding bound Number.
    ...
    File VectorRing.fss has 2 errors.

`matrix` alone, CC64 extending nothing (`probes/MatrixBare.fss`):

    MatrixBare.fss:8:7-24:
        Ill-formed call of matrix:
        The static argument CC64 does not satisfy the corresponding bound Number.
    File MatrixBare.fss has 1 error.

At a call, the checker names only the first unmet conjunct of the bound `{ Number, MultiplicativeRing[\T\] }` (`Number` first), and does not report the `matrix` call of a file whose `vector` call it already refused (VectorBare reports line 10 and the `typecase` type at line 14, not the `matrix` call at line 18). At a written type (`typecase v of Vector[\CC64,4\]`) it names both.

What `extends { Number, MultiplicativeRing[\CC64\] }` then obliges the author to declare (`probes/VectorNumberRing.fss` compiles, exit 0): the abstract members `getter one()`, `opr TIMES(self, other: CC64)`, `opr ^(self, other: AnyIntegral)` (`Library/FortressLibrary.fsi:284-288`) and `opr +` (`:272`). `zero` and both `-` have defaults: a variant without `zero` and either `-` (scratch `MinB`) compiled too, exit 0; by reading `:269-275`, a call of `-` there would recurse between the two defaults (no run shows it). Leaving out `^` is refused on both paths, verbatim:

    walk:  Object CC64 does not define an abstract method declared in type MultiplicativeRing:
           /home/user/fortress/Library/FortressLibrary.fss:380:5-381:1: ^(AnyIntegral):CC64
    compiled:  The inherited abstract method ^(self:(MultiplicativeRing[\T\] & {T}),other:AnyIntegral):T from the trait MultiplicativeRing[\CC64\]

`^` must also be written without arithmetic on its `AnyIntegral` argument: `if other <= 0 then ... else self TIMES (self^(other - 1)) end` (the form of `explorations/complex_ring.fss`, which runs under walk) is refused by the compiled checker, `Could not check call to operator <=` / `Could not check call to operator -`, `(AnyIntegral, NaturalNumeral[\1,10,0\])` matching none of the listed overloads. `AnyIntegral` declares no `<=` or `-` (`Library/FortressLibrary.fsi:468-470`). The probes use `typecase other of e: ZZ32 => powZ(self, e) else => throw CastError end`, as the library's `QQ` `^` dispatches by `typecase` (`Library/FortressLibrary.fss:698-701`).

Once built, the `Vector`'s own operators fail at CC64 on both paths. `v + v` in `probes/VectorNumberRing.fss`: walk stops with `CastError` at `Library/FortressLibrary.fss:36:13-27`, context `:2805:9-78`; compiled, `FortressException: class fortress.FortressLibrary$CastError with string Cast error` at `fortress.FortressLibrary$\=Vector?VectorNumberRing\%CC64,4?$DefaultTraitMethods.+?0(/home/user/fortress/Library/FortressLibrary.fss:2805)`. This is ledger R-1356 (the `+` of `Vector` casts `ivmap`'s plain-array result to `Vector`; the row names `Vector`'s five sites at `:2804-2808`), found before; walk's ring-only case is R-53. Construction, element writes and reads of `vector` and `matrix` at CC64 work on both paths once the bound is met.

Walk checks no bound at these calls: with CC64 extending nothing, `vector[\CC64,4\]()` and `matrix[\CC64,2,2\]()` build, `typecase v of Vector[\CC64, 4\]` answers true for a type that is not well-formed, and elements are written and read; `v + v` then stops at `Failed to find any matching overload, args = (CC64,CC64)` at `Library/FortressLibrary.fss:2805:66` (the library's `+` at `T` reaches only `AdditiveGroup`'s and the number types' `+`, not CC64's own). R-53's notes say walk does not check `Number` at a factory call; these probes show it checks `MultiplicativeRing` there neither.

## 3. Walk results

`../../bin/fortress P.fss` from this folder, at 13e683a145 + these files:

    $ ../../bin/fortress CC64Mandelbrot.fss
    imperative total 19046 in 436 ms
    functional total 19046 in 299 ms
    rep 0: imperative 191608 us, functional 184377 us
    ...
    PASS                                   (wall 5.7 s)

    $ ../../bin/fortress CC64MandelbrotStored.fss
    rep 0: stored pass 318636 us
    ...
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS                                   (wall 8.2 s)

Both pass every assert.

## 4. Compiled results (one library)

`FORTRESS_LIBRARY=one ../../bin/fortress compile P.fss`, then `FORTRESS_LIBRARY=one ../../bin/fortress run P`:

    $ FORTRESS_LIBRARY=one ../../bin/fortress compile CC64Mandelbrot.fss         # exit 0, no output
    $ FORTRESS_LIBRARY=one ../../bin/fortress run CC64Mandelbrot
    imperative total 19046 in 283 ms
    functional total 19046 in 9 ms
    ...
    PASS                                   (wall 1.1 s)

    $ FORTRESS_LIBRARY=one ../../bin/fortress compile CC64MandelbrotStored.fss   # exit 0, no output
    $ FORTRESS_LIBRARY=one ../../bin/fortress run CC64MandelbrotStored
    ...
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS                                   (wall 1.8 s)

No wall: both forms check, generate, load and run compiled, with every assert passing, the value object, its functional-method operators, tuple returns `(ZZ32, CC64)`, `while` with `var` of CC64, the tail-recursive counter, `SUM` over two generators, and the plain, `Array1` and `Array2` factories at CC64 (writes, reads, the arrays as generators) included. The only walls met are those of section 2: the bound of `vector`/`matrix` (by design, F-151), `AnyIntegral` arithmetic in `^`, and `Vector`'s `+` (R-1356). No ledger row holds `CC64` (`ledger-find:CC64`: not found).

## 5. Timings: the boxed baseline

One run of each, with in-process repetitions, `FORTRESS_THREADS=1`, at fddda816bc (no code change from 13e683a145). Machine: `nproc` 4; `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 173`, `cpu MHz: 2300.000`; boot 2026-12-13 22:14:43 (`uptime -s`); load at start 1.52 1.03 0.47 (the 1-minute figure from this task's own walk runs just before; no other JVM was running at the check after); JDK `openjdk version "25.0.5.1" 2026-11-17`, build 25.0.5.1+2-1-24.04.1-Ubuntu. The machine was not quite idle and the reps are short, so the numbers are rough.

One pass = 2048 cells, 19046 orbit steps.

| program, pass | compiled reps (us) | compiled median | walk reps (us) | walk median |
|---|---|---|---|---|
| arithmetic, imperative | 3916, 2932, 2968, 2702, 1678 | 2.9 ms | 191608, 182211, 194152, 178505, 180985 | 182 ms |
| arithmetic, functional | 1867, 1339, 1226, 1009, 1234 | 1.2 ms | 184377, 184181, 191699, 183808, 182074 | 184 ms |
| stored pass (array2 x 3) | 9572, 3109, 2738, 2621, 2391 | 2.7 ms | 318636, 411105, 320946, 309051, 316239 | 319 ms |

The compiled reps still fall from rep to rep (HotSpot has not settled in five passes of a few ms), so the medians overstate the steady state; the first unrepeated compiled pass of the imperative counter took 283 ms (class loading and the first instantiations). Per orbit step, the compiled imperative median is about 150 ns and the functional about 65 ns, each step allocating boxed CC64 and RR64 objects. A later measurement of the unboxed work should raise `reps` (a top-level constant in each program) or the grid, and set both runs side by side in one session.

## Defects

- R-1356 (seen again, no new row): the library's `Vector` `+` raises `CastError` at a program's own number type, on both paths; reproduced by `probes/VectorNumberRing.fss` (walk at `Library/FortressLibrary.fss:36`, compiled at `:2805`).
- R-53 (seen again): walk builds a `Vector` and a `Matrix` at an element type outside the bound; the probes extend its note from `Number` to `MultiplicativeRing` too: walk checks neither conjunct at `vector`/`matrix`, and its `typecase` matches the ill-formed `Vector[\CC64,4\]`. No new row: the row holds the gap (walk checks no static bound at a factory call).
- No new defect: both programs run on both paths.

## Decisions

- The grid is 64 x 32 with a cap of 64 (the Swifty port's grid; its cap of 16 raised so that 215 cells reach it and the orbit loop dominates), so that walk runs each program in 6 to 8 s. Alternatives: a larger grid, which walk would take minutes on. No decision of the curator sizes it; the brief asks for seconds.
- The stored form's CC64 extends nothing, since the plain arrays ask nothing; the sized `Vector`/`Matrix` were probed apart (`probes/`) rather than made part of the stored form, because their `+` stops on both paths (R-1356) and the brief asks for the stored form to pass.
- Float checksums of parallel `SUM`s are asserted within 1e-9 of a sequential reference, which is asserted exactly; every other value is asserted exactly. A parallel reduction may add in another order (the skill's "Parallelism" section).
- `^` in the probes dispatches by `typecase` on `ZZ32` and throws `CastError` otherwise, since the compiled checker refuses arithmetic on `AnyIntegral`.

## For FACTS

- A program's own `value object CC64(re: RR64, im: RR64)` with functional-method `+` and `TIMES` runs a Mandelbrot escape count (while loop with `var` of CC64, tail recursion, tuple returns, `SUM` over two generators) with every assert passing under walk and compiled on the one library (`FORTRESS_LIBRARY=one`), and so does its stored form through `array`, `array1` and `array2` at CC64 (element writes and reads, the arrays as generators of `SUM`). Limits: `FORTRESS_THREADS=1` only; boxed on both paths; at 13e683a145/fddda816bc on the 2.30 GHz Xeon model 173 host. A later worker would otherwise assume the compiled path has a wall here and look for one. Evidence: `explorations/cc64-stress/CC64Mandelbrot.fss` and `CC64MandelbrotStored.fss`, their run lines in sections 3 and 4. Detail: this report, sections 1, 3, 4.
- The plain arrays (`array`, `array1`, `array2`) take a program's own value object that extends no trait, on both paths; the sized `vector` and `matrix` take it, compiled, only if it extends `Number` and `MultiplicativeRing[\T\]`, and then oblige `one`, `TIMES`, `^` (on `AnyIntegral`, written without arithmetic on it) and `+`. The compiled checker names only the first unmet conjunct at a call. Walk checks neither conjunct (R-53). Once built, `Vector`'s `+` raises `CastError` on both paths (R-1356). Evidence: `explorations/cc64-stress/probes/*.fss`, the refusals in section 2. Detail: section 2.
- The boxed baseline: compiled one-library medians of 2.9 ms (imperative), 1.2 ms (functional) and 2.7 ms (stored pass) per 2048-cell, 19046-step pass, walk 182, 184 and 319 ms; rough (rising JIT, light load). Detail: section 5.

## Commands

- Expected values: a Python script that repeats the orbit with the same operation order (`(zr*zr - zi*zi) + cre`, `(zi*zr + zr*zi) + cim`) gives the totals, spot cells and row-major `z.re` sum. Not committed (scratch); the numbers are in the asserts.

## Rules for the skills

- A float literal with an exponent such as `1.0e-9` is a parse error in a Fortress program ("Syntax Error: a numeral contains letters and does not have a radix specifier"); write `0.000000001`.
- A one-line `typecase x of T => a else => b end` is a syntax error; the arms go on their own lines.
- A program's `opr ^(self, other: AnyIntegral)` that compares or subtracts on `other` passes walk and is refused by the compiled checker; dispatch on `other` by `typecase` instead.
- `nanoTime()` returns `ZZ64` in the one library (`Library/FortressLibrary.fsi:2716`) and `RR64` in the compiler's prelude (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:23`); divide by `DIV` to print whole milliseconds (`/` gives a `QQ`, printed as a fraction).

## Questions for the curator

- Decision not taken: whether the stress test's stored form should also hold CC64 in a `Vector`/`Matrix` (the "number" containers, which need `extends { Number, MultiplicativeRing[\CC64\] }`) once R-1356 is repaired. Alternatives: (a) the plain arrays only, as now, which ask nothing of CC64 and so test the store at a type that is no number; (b) add a `Vector[\CC64,n\]` leg, which tests the library's algebra at a program's own number type too. The evidence: section 2. Acted on: (a).
