<!-- The Valhalla early-access probe, E0 to E2 of `reviews/valhalla-state-2026-12-14.md` section 8, run on 2026-12-14 on JDK 28 EA Build 28 at the curator's word, before the next climb batch, for whether Valhalla changes the PLAN order: the stored Mandelbrot kernel in Java over five layouts of CC64 (the JVM's flat CC64 array, reachable only through internal API, equals our interleaved `double[]` in bytes and time; a plain value array is not flat), C2's scalarization of value classes across calls that are not inlined (zero bytes a call), and the compiled program's own `CC64` made a value class with the JDK's class-file API (four changes and its three superclasses; it runs and passes, but gains nothing while its fields are boxes); R-1477 blocked nothing, the loader's ASM refuses version 72, and nothing reorders the batches. Written by an Opus probe worker for the coordinator, from `main` at `2114edecbe` (record-only commits landed beside it up to `89b200300c`; no code changed). Nothing of the original tree was changed: the programs are under `perf-probes/valhalla-ea/`, the JDK and every scratch class under `tmp/`. Marks: "(inferred)" is this note's reasoning with no run; "(read in source)" was read in code. Paths are under `explorations/` unless they start with `ProjectFortress/` or `tmp/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The Valhalla early-access probe (E0 to E2), 2026-12-14

## 1. For the curator

**The five layouts of `CC64(re, im)`**, Java on JDK 28 EA with `--enable-preview`, the stored kernel of `cc64-stress/CC64MandelbrotStoredBench.fss` at its 512 x 256 grid and cap 256 (3,610,246 orbit steps a sweep, every sweep asserting the pinned total and the spot cells). Allocation is per sweep in C2's steady state, the same to the byte in all six processes; time is the per-process p10 of 350 single-sweep samples, median and range over six processes:

| layout | the JVM's layout (printed) | bytes a sweep | above the three arrays | p10, ms |
|---|---|---|---|---|
| (a) final identity class, `CI[]` | 24-byte objects, array of references | 94,510,272 | one 24-byte `CI` per **orbit step**, and the stored ones | 19.8 (19.0 to 20.0) |
| (b) `value class`, plain `CV[]` | no flat layout fits (`NULLABLE_ATOMIC_FLAT: -/-`); references to 32-byte buffers | 9,961,520 | a 32-byte buffer per **stored element**, none per step | 10.0 (9.7 to 10.2) |
| (c) `@LooselyConsistentValue` value class, `ValueClass.newNullRestrictedNonAtomicArray` | **flat**, `NULL_FREE_NON_ATOMIC_FLAT`, element 16 bytes | 4,718,640 | none | 9.1 (8.8 to 9.2) |
| (d) interleaved `double[2n]` | — | 4,718,640 | none | 9.0 (8.8 to 9.4) |
| (e) planar two `double[n]` | — | 4,718,672 | none (one more array header) | 8.9 (8.6 to 9.0) |

- (c) is the interleaved layout, made by the JVM: 16-byte elements, `re` at +0, `im` at +8, the same bytes and the same time as (d). Planar (e) is no faster on this kernel.
- (b) confirms the review's reading by measurement: a plain array of a 16-byte value class is not flat on JDK 28.
- **Scalarization holds across a call that is not inlined:** with `orbit` (one call a pixel) or one orbit step (3.6 million calls a sweep) kept out of line by `CompileCommand=dontinline`, value `CC64` allocates nothing in the calls, a `(ZZ32, CC64)`-shaped result included; identity `CC64` allocates 24 bytes a step. With `-XX:-ValueTypePassFieldsAsArgs -XX:-ValueTypeReturnedAsFields` the value form pays 64 bytes a call (an argument buffer and a result buffer). So the JVM's calling convention is what does it.

**E2, the compiled `CC64` as a value class.** It works, with four changes to `CC64` and its whole superclass chain made abstract value classes (section 4.2), and `CC64MandelbrotStored` passes every assert on JDK 28 with `--enable-preview`. Each change is needed: left out one at a time, the JVM answers `ClassFormatError`, `VerifyError` or `IncompatibleClassChangeError`. But it gains nothing: `CC64`'s fields are `FRR64` boxes, the orbit's `CC64` still escapes once a step, and a value object's buffer is 24 bytes against the identity object's 16. Over eight processes each, the converted program's lowest allocation is 383 to 387 MB a sweep against 348 MB unconverted, and its time is within the noise (p10 medians 66.9 to 73.1 ms against 72.0).

**R-1477 blocked nothing.** `CC64`, its three superclasses and the component class all passed HotSpot's type-checking verifier at version 72.65535, where no fallback exists. No frames had to be recomputed by hand. The seven classes stayed at version 50 and fell back on JDK 28 exactly as on JDK 25. A second blocker of the wholesale raise showed instead: the loader's bundled ASM 9.10.1 refuses a version-72 class inside a component jar.

**The three answers** are in section 5. In short:
1. Nothing reorders. The batches' content stands, with two notes for B4's brief and a measurement for L4b's choice of layout (section 5.1).
2. R-1477 blocked nothing in E1 or E2, not even one class. The wholesale raise stays blocked by R-1477, and by ASM 9.10.1 too.
3. Valhalla would give us C4's and C2b's work for free in C2, but only for value classes of primitive fields, only in class files pinned to JDK 28, and only after warm-up. It gives no flat atomic 128-bit store, no flat one-slot store and no specialization. Our design gives all of those.

**One measured side finding** that is not a rung but moves every baseline: JDK 28 EA turns compact object headers on by default; JDK 25 has them as a product flag, off. On JDK 25, `-XX:+UseCompactObjectHeaders` alone takes the boxed stored benchmark from 438 to 508 MB a sweep down to 345 to 410 MB, and its p10 median from 92.3 to 73.0 ms (section 4.4). This is a question for the curator.

## 2. Setup, machine and method

- **Machine.** `nproc` 4; `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 173`, `cpu MHz: 2300.000`; boot 2026-12-14 07:04:07.
- **Load.** At E1's start the 1-minute load was 1.16, with another session's `python3 -I scan.py` at about 90 % of one core (gone by 09:27). It was 2.40 at E1's end, 0.33 to 1.04 over E2's long runs, and 1.23 to 1.50 over E2's short runs.
- **JDKs.** JDK 28 EA `28-ea+28-2339` (`openjdk 28-ea 2027-03-23`), and JDK 25.0.5.1+2-1-24.04.1-Ubuntu.
- **Run settings.** G1, `-Xmx4g -Xss64m`, `FORTRESS_THREADS=1`, every timed JVM under `nice -n 19`, one JVM at a time.
- **The container's `_JAVA_OPTIONS`.** It adds `-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock` to every JVM. It was left as found.
- **Object headers.** JDK 28 EA runs with `UseCompactObjectHeaders` true by default, an 8-byte header; JDK 25 runs with it false, a 12-byte header (`-XX:+PrintFlagsFinal` on both).
- **Caches.** `default_repository/caches-one`, stamp `436409c103…`, the same as `ProjectFortress/build/implementation.stamp`. The compiled jars were used as they were: `CC64MandelbrotStored.jar` (2026-12-13 22:28) and `CC64MandelbrotStoredBench.jar` (2026-12-14 08:28).
- **Statistics.** By `perf-probes/bench-stats.py`: warm-up dropped (50 sweeps), per-process p10, minimum and lag-1, and the median and range of the p10 across processes. Allocation is read per sweep:
  - in E1, by `ThreadMXBean.getCurrentThreadAllocatedBytes` around each sweep;
  - in E2, by `getTotalThreadAllocatedBytes` between sweep lines (`e2/AllocProbe.java`).
- **Not comparable.** These timings are on a different boot from F-511's baseline (2026-12-13 22:14:43), so they are not set beside it. Only pairs within this note's own runs compare.

## 3. E0 and E1

### 3.1 E0: the build

- The download, at the URL the review names, took 2.9 s over the proxy:

      $ curl -sS --fail -o openjdk-28-ea+28_linux-x64_bin.tar.gz https://download.java.net/java/early_access/jdk28/28/GPL/openjdk-28-ea+28_linux-x64_bin.tar.gz
      200 244032667 2.910218

- The checksum matches the review's (section 4.1) and the `.sha256` beside the tarball:

      $ sha256sum openjdk-28-ea+28_linux-x64_bin.tar.gz
      f5a9ad11616217b0a5da48437b330a613c7cae7b263365fc48ae068feedd7133

- The JDK was extracted to `tmp/jdk28/jdk-28/` (457 MB) and the tarball deleted. `df -h /` showed 16 GB available before and after. `java --version` printed `OpenJDK 64-Bit Server VM (build 28-ea+28-2339, mixed mode, sharing)`.
- **The layout printers work.** `e0/E0.java` declares three value records. With `--enable-preview -XX:+PrintValueLayout -XX:+PrintFlatArrayLayout`:
  - `P(int x, int y)`: 8 bytes plus a null marker gives `NULLABLE_ATOMIC_FLAT layout: -/-`, so it is not flat in a plain array either.
  - `C(double re, double im)`: `BUFFERED layout: 17/8`, and every flat layout is `-/-` except `NULLABLE_NON_ATOMIC_FLAT 17/8`, which only a strict field can use.
  - `I(int v)`: its plain array prints `Flat Type Array: [LE0$I; … layout kind: NULLABLE_ATOMIC_FLAT … element size 8`.
  - `PrintFlatArrayLayout` prints only when the JVM makes a flat array class.
- With `--enable-preview` the flags `UseArrayFlattening`, `UseFieldFlattening`, the four `Use…ValueFlattening`, `ValueTypePassFieldsAsArgs` and `ValueTypeReturnedAsFields` are all true. Without it they are all false (`-XX:+PrintFlagsFinal`).

### 3.2 E1's program

`e1/E1.java` is one program on JDK 28 with `--enable-preview`, and `e1/run-e1.sh` runs it.

**Layouts (a) to (c).** Each declares `CC64` with `plus`, `times` and `norm2` written as in the Fortress source. The sweep does the following:
1. It fills a new store of `c` from `-2.0 + k dx`, `-2.0 + r dy`.
2. For each pixel it runs `z = z.times(z).plus(c)` while `norm2 <= 4.0` and the count is below 256.
3. It writes the count into an `int[]` and the final `z` into a second new store.
4. It asserts the benchmark's six spot cells and the total, 3,610,246.

**Layouts (d) and (e)** run the same arithmetic on `double` locals, as our multi-slot entries do.

**The scalarization kernels** (`xa`, `xb`, `sa`, `sb`) store into `double[]`, so that only the calls can allocate:
- the orbit out of line, `static RV orbitOutV(CV c)` returning `value record RV(int n, CV z)`, against identity `record RI(int n, CI z)`;
- one step out of line, `static CV stepV(CV z, CV c)` against `stepI`.

What (c) took:
- `@jdk.internal.vm.annotation.LooselyConsistentValue` on the class. javac needs `--add-exports java.base/jdk.internal.vm.annotation=ALL-UNNAMED`.
- `jdk.internal.value.ValueClass.newNullRestrictedNonAtomicArray(CF.class, n, new CF(0, 0))`. javac and java need `--add-exports java.base/jdk.internal.value=ALL-UNNAMED`.
- javac with `--enable-preview --source 28`: `--release 28` refuses the exports ("exporting a package from system module java.base is not allowed with --release").
- No `--add-opens`. The class-file parser honoured the annotation on an application class: `CF`'s `NULL_FREE_NON_ATOMIC_FLAT layout: 16/8`.

### 3.3 Layouts, as the JVM prints them and reports them

`java --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED -cp … E1 layouts`:

    layout (a) CI[] identity: isFlatArray false, isNullRestrictedArray false, isAtomicArray true
    layout (b) CV[] value, plain: isFlatArray false, isNullRestrictedArray false, isAtomicArray true
    layout (c) CF[] value, null-restricted non-atomic: isFlatArray true, isNullRestrictedArray true, isAtomicArray false
    layout R[] value RR64-shape, plain: isFlatArray false, ...
    layout R[] value RR64-shape, null-restricted atomic: isFlatArray true, isNullRestrictedArray true, isAtomicArray true
    layout CV[] value, null-restricted atomic: isFlatArray false, isNullRestrictedArray true, isAtomicArray true

`-XX:+PrintValueLayout -XX:+PrintFlatArrayLayout -XX:+PrintFieldLayout`, abridged:

    E1$CI  (identity):  @8 "re" D  @16 "im" D   Instance size = 24 bytes
    E1$CV  (value):     @8 "re" D  @16 "im" D  @24 NULL_MARKER   Instance size = 32 bytes
                        BUFFERED 17/8  NULL_FREE_NON_ATOMIC_FLAT -/-  NULL_FREE_ATOMIC_FLAT -/-  NULLABLE_ATOMIC_FLAT -/-  NULLABLE_NON_ATOMIC_FLAT 17/8
    E1$CF  (loosely consistent): the same, but NULL_FREE_NON_ATOMIC_FLAT 16/8
    Flat Type Array: [LE1$CF;  layout kind: NULL_FREE_NON_ATOMIC_FLAT  array properties: NULL_RESTRICTED NON_ATOMIC  element size 16
    E1$R   (RR64 shape): BUFFERED 9/8  NULL_FREE_NON_ATOMIC_FLAT 8/8  NULL_FREE_ATOMIC_FLAT 8/8  NULLABLE_ATOMIC_FLAT -/-
    Flat Type Array: [LE1$R;   layout kind: NULL_FREE_NON_ATOMIC_FLAT  element size 8

**The RR64-shaped `R(double v)`.**
- In a plain array it is not flat: 8 bytes plus the marker is over the atomic limit.
- Null-restricted through the internal API, it is flat at 8 bytes, the same as `double[]`. A one-field class counts as naturally atomic, so the JVM chose the non-atomic layout even for the atomic factory.
- So P-84's `double[]` stays: at best the JVM equals it, and only through internal API.

**A 16-byte value class, null-restricted but atomic** (`CV` through `newNullRestrictedAtomicArray`), is not flat: 16 bytes is over the 8-byte atomic limit.

### 3.4 Allocation and time

`e1/run-e1.sh <jdk28> <classes> <out> 6 400 a b c d e`: six rounds, the five layouts interleaved, 400 sweeps a process, 50 dropped. The per-process lines:

    main/a-1.txt | a sweep (dropped 50): n 350, min 18.7, p05 18.9, p10 19.0, ... lag-1 +0.84, n_eff 30.0
      a sweep: 6 processes, median 19.8 ms, range 19.0 to 20.0 ms (5.3 %)
      b sweep: 6 processes, median 10.0 ms, range 9.7 to 10.2 ms (4.5 %)
      c sweep: 6 processes, median 9.1 ms, range 8.8 to 9.2 ms (4.3 %)
      d sweep: 6 processes, median 9.0 ms, range 8.8 to 9.4 ms (6.7 %)
      e sweep: 6 processes, median 8.9 ms, range 8.6 to 9.0 ms (5.1 %)

The process minima are 18.7, 9.6, 8.5, 8.4 and 8.4 ms. Lag-1 runs from +0.62 to +0.84 for (a), +0.65 to +0.75 for (b), +0.30 to +0.64 for (c), +0.24 to +0.59 for (d) and +0.12 to +0.28 for (e).

**Steady allocation, the same in all six processes of each layout:**

    a-1.txt steady alloc (sweeps 50 on, n 350): median 94510272 bytes, min 94510272, max 94510272
    b-1.txt steady alloc ...: median 9961520 bytes
    c-1.txt steady alloc ...: median 4718640 bytes
    d-1.txt steady alloc ...: median 4718640 bytes
    e-1.txt steady alloc ...: median 4718672 bytes

**The arithmetic of these numbers:**
- (c) and (d) allocate the arrays alone: two 2 MB stores, the counts and the check's six doubles.
- (b) adds 2n x 32 = 8,388,608 bytes: one buffer per stored element, the 32-byte `Instance size` above.
- (a) has 2n x 24 for the stored objects, and 86,645,904 = 3,610,246 x 24 bytes more: **exactly one `CI` per orbit step**.
  - The loop-carried `z` escapes C2's escape analysis at the loop's phi (inferred). The `times` temporary is eliminated: one object a step, not two.
  - The value class has no such phi problem.

**During warm-up the value forms do allocate.** Before C2 the first sweeps' allocation is:
- (b): 29.2 MB, 71.8 MB, then 10.2 MB;
- `sb`: 19.5 MB, 66.6 MB, then steady.

This agrees with the project's performance page: scalarization only in C2.

### 3.5 Scalarization across calls

`e1/run-e1.sh … 3 300 xa xb sa sb`, and then the same with the calling convention switched off, two rounds:

| kernel | calls a sweep | bytes a sweep | above the arrays | p10 median (range), ms |
|---|---|---|---|---|
| `xa` identity, orbit out of line | 131,072 | 99,753,152 | 24 bytes a step, plus 64 a call (`c`, the first `z`, `RI`) | 20.3 (19.9 to 21.1) |
| `xb` value, orbit out of line | 131,072 | 4,718,640 | **none** | 9.1 (8.8 to 9.2) |
| `xb`, convention off | 131,072 | 13,107,248 | 64 a call: an argument buffer and a result buffer | 10.1 (9.8 to 10.4) |
| `sa` identity, step out of line | 3,610,246 | 97,656,000 | 24 a step, plus 48 a pixel | 28.0 (27.9 to 28.3) |
| `sb` value, step out of line | 3,610,246 | 4,718,640 | **none** | 10.2 (10.1 to 10.2) |
| `sb`, convention off | 3,610,246 | 239,968,688 | 64.0 a step, and a 32-byte `c` a pixel | 38.2 (37.0 to 39.5) |

The convention-off rows ran with `-XX:+UnlockDiagnosticVMOptions -XX:-ValueTypePassFieldsAsArgs -XX:-ValueTypeReturnedAsFields`. The calls stayed out of line in C2 (`-XX:+PrintCompilation -XX:+PrintInlining`, one run each):

    62  148         4       E1::stepV (10 bytes)
                                  @ 338   E1::stepV (10 bytes)   failed to inline: disallowed by CompileCommand
                                  @ 277   E1::orbitOutV (74 bytes)   failed to inline: disallowed by CompileCommand

- So a C2-compiled method whose descriptor names a concrete value class takes it as fields and returns it as fields. A value with a value field, `RV(int, CV)`, is returned as its scalars.
- A step out of line costs value `CC64` 13 % over the scalar kernel (d) (10.2 against 9.0 ms). It costs identity `CC64` three times as much (28.0 ms). The orbit out of line costs value `CC64` nothing measurable (9.1 ms).

## 4. E2: the compiled `CC64` as a value class

### 4.1 The classes as compiled, and the verifier

Setup lines of `build-and-caches.md` (JDK 25), then from `cc64-stress/`:

    $ JAVA_FLAGS="… -Dfortress.bytecodes.expanded.directory=$X -Xlog:verification=info:file=$X/verif.log" FORTRESS_LIBRARY=one ../../bin/fortress run CC64MandelbrotStored
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS
    $ grep 'Fail over' verif.log | sed 's/.*for: //'
    fortress.FortressLibrary$ZZ  …$ZZ32  …$RR64  …$ZZ64  fortress.FortressBuiltin$NN32  fortress.FortressLibrary$NN64  fortress.FortressBuiltin$RR32

- These are R-1477's seven, reproduced. The same run with `JAVA_HOME` at JDK 28, with and without `--enable-preview`, printed `PASS` and the same seven.
- **`CC64`'s own class is not affected.** `Verifying class CC64MandelbrotStored$CC64 with new format`, with no fail-over line for it, nor for its superclasses `fortress.FortressBuiltin$Object$DefaultTraitMethods`, `fortress.AnyType$Any$DefaultTraitMethods` and `com.sun.fortress.compiler.runtimeValues.FValue`, nor for the component class `CC64MandelbrotStored`.
- **The unconverted program runs on JDK 28 with `--enable-preview`.** There the JDK's wrappers are value classes, and nothing in the runtime minded.
- Compiled `CC64` (`javap -p -v`):
  - `public final class CC64MandelbrotStored$CC64 extends fortress.FortressBuiltin$Object$DefaultTraitMethods`, version 50.0, flags `0x0031 ACC_PUBLIC, ACC_FINAL, ACC_SUPER`;
  - fields `public final FRR64 %re`, `%im`;
  - its constructor calls `super()` first, then writes each field as `aload_1 aload_0 swap putfield`;
  - no method has a `StackMapTable`.
- **The superclass chain is three classes, not one:**
  - `FortressBuiltin$Object$DefaultTraitMethods`: code generator, version 50, `0x0401`, no fields;
  - `AnyType$Any$DefaultTraitMethods`: javac, from `ProjectFortress/src/fortress/AnyType.java:37`, version 69, `0x0421`;
  - `FValue`: javac, `compiler/runtimeValues/FValue.java`, version 69, `0x0421`, no fields.

### 4.2 The conversion, and what each change is for

`e2/ToValue.java` makes the conversion with JDK 28's `java.lang.classfile`, with `StackMapsOption.GENERATE_STACK_MAPS` and a hierarchy resolver that parses the caches' jars and `ProjectFortress/build`. It printed:

    final CC64MandelbrotStored$CC64 (was 50.0, flags 0x31, super fortress/FortressBuiltin$Object$DefaultTraitMethods)
      change: class flags 0x31 -> 0x11 (ACC_SUPER, now read as ACC_IDENTITY, cleared)
      change: version 50.0 -> 72.65535
      change: field \%re …FRR64; flags 0x11 -> 0x811 (ACC_STRICT_INIT)
      change: field \%im …FRR64; flags 0x11 -> 0x811 (ACC_STRICT_INIT)
      change: <init>(FRR64,FRR64)V: field writes moved before the super <init> call (2 labels and line/variable entries dropped; frames recomputed)
    abstract fortress/FortressBuiltin$Object$DefaultTraitMethods (was 50.0, flags 0x401 …): version 50.0 -> 72.65535
    abstract fortress/AnyType$Any$DefaultTraitMethods (was 69.0, flags 0x421 …): 0x421 -> 0x401; version 69.0 -> 72.65535
    abstract com/sun/fortress/compiler/runtimeValues/FValue (was 69.0, flags 0x421 …): 0x421 -> 0x401; version 69.0 -> 72.65535
      class-file API verify: no errors   (each)

**The list a later integration must emit** (E3 of the review), for a value object `V` of the program:

1. **`V`'s class at version 72.65535.** It is pinned to JDK 28 (JVMS 28 §4.1).
2. **`V`'s `ACC_SUPER` clear.** At 72.65535 that bit is `ACC_IDENTITY`. `ACC_FINAL` is already set by the code generator.
3. **`ACC_STRICT_INIT` (0x0800) on each instance field.** The code generator already makes them `final`.
   - Left out: `java.lang.ClassFormatError: Illegal field modifiers (value class fields must be either non-static final and strict, or static) in class CC64MandelbrotStored$CC64: 0x11`.
4. **The field writes before `super()`.** The code generator writes them after. Straight-line code needs no `early_larval_frame`.
   - Left out (byte-patched by `e2/patch-flags.py`): `java.lang.VerifyError: All strict fields must be initialized before super(): 2 field(s) in CC64MandelbrotStored$CC64 … Reason: Invalid use of strict instance fields`.
   - The class-file API itself refuses to write that class: `IllegalArgumentException: Unset fields mismatch at bytecode offset 1 of method <init>`.
5. **Every superclass up to `Object` an abstract value class:** version 72.65535 and `ACC_SUPER` clear. These are `FortressBuiltin$Object$DefaultTraitMethods`, generated, and `AnyType$Any$DefaultTraitMethods` and `FValue`, the runtime's own Java.
   - Left out: `java.lang.IncompatibleClassChangeError: Value type CC64MandelbrotStored$CC64 has an identity type as supertype`.
   - The three converted superclasses alone, under the unconverted identity `CC64` and every other object of the program and the library, run the program to `PASS`. Identity subclasses of the abstract value classes stay legal.
6. **Optional: `LoadableDescriptors` in each class whose descriptors name `V`.** The attribute exists only in 72.65535 class files (JVMS 28 §4.7.32), so such a class must be raised too.
   - It was added to the component class, raised with `ACC_IDENTITY` kept. HotSpot verified it at 72.65535, and `CC64` then loads 0.205 s into the run, right after the component class, instead of at 0.807 s (`-Xlog:class+load`).
   - The loader's stamped classes, `PrimitiveArray⟦CC64,…⟧` and `ConcreteTuple⟦FZZ32,CC64⟧`, are made at run time at version 50. They cannot carry the attribute without a change to the loader, so they were left.

**What was not needed.**
- No frames by hand. The API recomputed every frame of the converted classes. For `FortressBuiltin$Object$DefaultTraitMethods` the result is byte-identical to the code generator's after the version bytes (`cmp` from byte 9; its `asDebugString` has three frames).
- No `early_larval_frame`.
- No change to any other class.

**What else refuses: the loader's ASM.** Put the converted `CC64` inside a copy of the program's jar, in a private caches copy (`FORTRESS_CACHES` and `-Dfortress.caches`), instead of first on the class path:

    java.lang.IllegalArgumentException: Unsupported class file major version 72
        at org.objectweb.asm.ClassReader.<init>(ClassReader.java:200)
        at com.sun.fortress.runtimeSystem.InstantiatingClassloader.componentClasses(InstantiatingClassloader.java:201)
        at com.sun.fortress.runtimeSystem.MainWrapper.initializeInRootTask(MainWrapper.java:32)

- `componentClasses` reads every class of a component's jar with ASM's `ClassReader`, and the bundled ASM 9.10.1 refuses version 72. The review read that in source (its section 4.2, item 6); this run shows it.
- `MethodInstantiater.interfaceByClassFile` (`runtimeSystem/MethodInstantiater.java:319-331`) reads class files the same way. This program did not reach it with `CC64` (inferred from the run's success with the converted class first on the class path).
- So a code generator that writes 72.65535 into jars needs the loader off ASM 9.10.1 first: a newer ASM, or the class-file API.

### 4.3 The run

With the setup lines, then `JAVA_HOME` at JDK 28 and `FORTRESS_LIBRARY=one`, from `cc64-stress/`. `$E/conv` holds the four converted classes:

    $ java --enable-preview -Xmx4g -Xss64m … -cp "$E/conv:$(../../bin/run_classpath)" com.sun.fortress.runtimeSystem.MainWrapper CC64MandelbrotStored
    rep 0: stored pass 7214 us … rep 4: stored pass 3068 us
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS

- The same seven fail-over lines appeared; none for the converted classes.
- **Its layout**, by `-XX:+PrintValueLayout`, shows the value class's 8-byte payload, two compressed references to the `FRR64` boxes:

      Layout of class CC64MandelbrotStored$CC64 extends fortress/FortressBuiltin$Object$DefaultTraitMethods
       @8 REGULAR 4/4 "\%re" Lcom/sun/fortress/compiler/runtimeValues/FRR64;
       @12 REGULAR 4/4 "\%im" Lcom/sun/fortress/compiler/runtimeValues/FRR64;
       @16 NULL_MARKER 1/1
      Instance size = 24 bytes   BUFFERED 9/8   NULL_FREE_ATOMIC_FLAT 8/8   NULLABLE_ATOMIC_FLAT -/-
      Layout of class \=ConcreteTuple⟦…FZZ32,CC64MandelbrotStored\%CC64⟧ … @12 REGULAR 4/4 "f2" LCC64MandelbrotStored$CC64;

- So `CC64` is a value class at run time, and a reference wherever the program stores it: the tuple's field, and the array store's `Object` slots.

### 4.4 Allocation and time against the unconverted program

The program is `CC64MandelbrotStoredBench`, the same `CC64` at the benchmark's 512 x 256 grid with every sweep asserted. Its `CC64` was converted by the same tool, with the same list. The program ran through `e2/AllocProbe.java`, in six variants interleaved (`e2/run-e2.sh`):

| variant | JDK | flags | classes |
|---|---|---|---|
| `j25` | 25 | none | as compiled |
| `j25coh` | 25 | `-XX:+UseCompactObjectHeaders` | as compiled |
| `j28np` | 28 EA | none | as compiled |
| `j28` | 28 EA | `--enable-preview` | as compiled |
| `j28conv` | 28 EA | `--enable-preview` | converted `CC64` and its superclasses |
| `j28convld` | 28 EA | `--enable-preview` | the same, plus the component class with `LoadableDescriptors` |

The runs:
- **Long:** two rounds over the benchmark's 45 s budget.
- **Short:** eight rounds stopped after 150 sweeps (`STOPN=151 OUTD=short`). The meter ends the JVM after the 151st sample line; the benchmark asserts each sweep before printing its line.
- Every run printed `PASS` or `STOP after 151 sample lines, each sweep's asserts passed`.

**Allocation a sweep is constant to within 5 KB inside one process, but it takes different values in different processes.** The cause is the JIT's per-process decisions (inferred: the Java kernels of E1 gave one value in every process). So it is read across processes, in MB a sweep, sorted, the eight short processes then the two long:

    j25        437.6 457.5 467.9 477.1 479.2 479.2 483.9 507.7 | long 469.9 507.7
    j25coh     345.4 372.9 382.1 382.1 382.1 382.1 397.9 409.6 | long 370.9 373.0
    j28np      347.8 351.0 351.7 351.7 354.9 380.5 403.2 403.2 | long 351.7 351.7
    j28        347.8 351.0 351.7 380.5 390.3 399.3 403.2 432.7 | long 377.3 428.8
    j28conv    386.9 386.9 386.9 405.8 412.5 545.8 549.7 565.5 | long 386.9 412.5
    j28convld  383.0 383.0 386.2 390.1 390.1 412.5 412.5 425.5 | long 386.2 415.6

**Per-process p10 of the sweep, ms, median (range) over the processes:**

| variant | 8 short processes | 2 long processes | short minimum |
|---|---|---|---|
| `j25` | 92.3 (68.5 to 95.2) | 86.0 (83.4 to 88.6) | 66.6 |
| `j25coh` | 73.0 (67.0 to 83.7) | 68.5 (63.6 to 73.4) | 65.9 |
| `j28np` | 68.5 (57.5 to 80.8) | 58.6 (58.5 to 58.6) | 54.1 |
| `j28` | 72.0 (56.1 to 81.3) | 74.1 (65.7 to 82.5) | 52.0 |
| `j28conv` | 73.1 (64.5 to 133.3) | 73.1 (69.9 to 76.2) | 59.5 |
| `j28convld` | 66.9 (59.6 to 73.2) | 68.0 (64.8 to 71.1) | 55.9 |

What the runs show:
- **`--enable-preview` alone changes nothing measurable.** `j28` and `j28np` reach the same allocation values: 347.8, 351.0, 351.7, 380.5 and 403.2 MB appear in both.
- **The conversion raises the allocation floor** from 347.8 to 386.9 MB, or 383.0 MB with `LoadableDescriptors`, about +10 %.
  - Without `LoadableDescriptors`, three of eight processes allocate 546 to 566 MB, and one has a p10 of 133 ms.
  - With it, the spread is the narrowest of the JDK 28 variants. Its time is within the others' ranges: no gain is shown.
- **Where the bytes go.** By a JFR recording of one process each (`settings=profile`, `jfr view allocation-by-class`, unconverted), the allocation pressure is:

  | class | `j28np` | `j28` |
  |---|---|---|
  | `RR64` | 25.8 % | 34.1 % |
  | `Boolean` | 25.8 % | 22.9 % |
  | `ZZ32` | 22.0 % | 17.6 % |
  | `CC64` | 16.8 % | 17.8 % |
  | the tuple `⟦FZZ32,FZZ32⟧` | 5.9 % | 3.3 % |

  - About 17 % of about 350 MB is about 60 MB, about one 16-byte `CC64` per orbit step (inferred). It is E1's (a) pattern: one object escapes a step.
  - As a value class, each such object is a 24-byte buffer instead of a 16-byte object (the layout above). 8 bytes more for 3.6 million step objects and 262,144 stored ones is about 31 MB: most of the floor's rise of 35 to 39 MB (inferred). The rest is not traced.
  - The boxes of `RR64`, `Boolean` and `ZZ32`, about three quarters of the pressure, are untouched by the conversion. Those are C2a's and C6's work.
- **JDK 28 against JDK 25** is mostly the headers: `j25coh` is near `j28np` in allocation and within the ranges in time. Without the flag, JDK 25 allocates about 25 % more and its p10 median is about 25 % higher, in both the short and the long runs.
- **Context only, two different programs:** the boxed compiled Fortress sweep (`j28np`, long, p10 58.6 ms) is about 6.5 times E1's flat Java kernel (d) (9.0 ms), on the same JDK, machine and grid.

## 5. The three answers

### 5.1 Does anything change the rung table's order or content?

**The probe recommends no change of order.** Rung by rung:

- **C2b and C4** (B3, B4), the multi-slot entries and the carrier.
  - JDK 28's C2 does their work: a concrete value class in a descriptor passes as its fields and returns as its fields, with zero allocation across a non-inlined call (section 3.5). The control shows the convention is the cause.
  - It reaches Fortress only under three conditions:
    - `CC64` has primitive fields, which is C6's work. E2 shows that with box fields the conversion gains nothing.
    - The class files are 72.65535, so pinned to one JDK, and the loader's ASM is replaced (section 4.2).
    - The code is in C2: the warm-up sweeps allocate.
  - On JDK 25 nothing replaces C2b or C4. Keep C4 small and measured on its own, as the review's section 7.1, item 4 says. The JVM's version of it is now shown to work, so C4 is the rung a later Valhalla backend deletes.
- **C6** (B4), flat fields. Two notes for B4's brief, both measured here:
  1. The one code change that turning a value object's class into a Java value class needs is **writing the fields before `super()`**. The code generator writes them after, and the JVM refuses with `VerifyError` (section 4.2, item 4).
     - If C6 emits final fields of primitive or concrete value-object type, written in straight code before `super()`, a later conversion is flags and version alone. Such writes are legal at version 50 too (the verifier allows `putfield` on `uninitializedThis` for the class's own fields; inferred, no run at 50).
     - This confirms the review's section 7.1, item 2.
  2. A value object's class has a superclass chain of three classes, two of them the runtime's own Java (`FValue`, `AnyType$Any$DefaultTraitMethods`). A Valhalla backend makes all three abstract value classes. That is safe for every identity subclass (section 4.2, item 5). A rung that adds a field to any of the three should know it. This confirms and widens the review's section 7.1, item 5, which named one superclass.
- **L4b** (B8), the multi-slot store, and **the interleaved layout's long game.**
  - The long game holds, and E1 now measures it. The JVM's own flat array of a 16-byte value class is the interleaved layout: element 16 bytes, `re` at +0, `im` at +8. It has the same allocation as `double[2n]` to the byte, and the same time (p10 9.1 against 9.0 ms).
  - So swapping L4b's store for a JVM `CC64!` array behind the store's helpers is a like-for-like swap.
  - Planar (e) is no faster on this kernel (8.9 ms). Nothing argues for planar here.
  - But on JDK 28 that array exists only through internal API and only non-atomic: a 16-byte null-restricted atomic array is not flat, as measured. A plain value array is references plus a 32-byte buffer per stored element, 2.1 times (c)'s bytes and 11 % slower.
  - So L4b's own store stays needed on JDK 28 and until the null-restricted JEP ships. The A4 consequence the review drew (its section 6.2) stands, now by measurement: the JVM flattens 128 bits only for a class that gives up atomicity.
- **The one-slot store** (L4a, P-84). The RR64 shape is not flat in a plain array, and flat at 8 bytes only through internal API. `double[]` stays.
- **Not a rung, but every baseline:** compact object headers on JDK 25 (section 4.4; Questions, 1).

### 5.2 What is blocked on R-1477?

**Correcting the expectation:** nothing in E1, as expected, and nothing at all in E2, not even a one-class workaround.
- The classes that E2 raised to 72.65535 passed HotSpot's type checker, where no fallback exists: `CC64`, its three superclasses and, in the `LoadableDescriptors` variant, the component class.
- No frames were recomputed by hand. The API's recomputed frames equal the code generator's in the one converted class that has any.
- The seven classes of R-1477 are library number classes. They stayed at version 50 and fell back, the same seven on JDK 28 as on JDK 25.

**The wholesale raise stays blocked**, and by two things:
- R-1477, whose fix is rung F1477 in B2;
- the loader's ASM 9.10.1, which refuses version 72 at the first class it scans in a component's jar (section 4.2).

F1477 does not cover the second; the dossier's point 5 leaves the version raise to later work.

### 5.3 The dream check

**What Fortress on Valhalla would give that our design does not already build:**
- **The carrier and the multi-slot entries, done by the JVM.** C2 scalarizes a concrete value class across non-inlined calls, both ways, a value-in-value result included. We build C2b and C4 by hand for JDK 25. Valhalla would make them redundant in C2 code for any value class of primitive fields.
- **Loop-carried values without allocation, without our help.** Identity `CC64` allocates once an orbit step (E1 (a), 86.6 MB a sweep). The value class allocates nothing. Our design reaches the same result through scalars, so this is equal, not extra.
- **Bitwise `==` and flat value fields inside value objects at any size.** C9's `SEQV`, and the nested case of C6, come free.
- **The JDK's own value classes** (`Integer`, `Optional`, `java.time`). Fortress does not use them.

**What our design gives that Valhalla still lacks:**
- **Specialization.** Stamping writes the concrete class into generic code's descriptors (the review's section 5.3). Valhalla scalarizes only through such descriptors and has no specialized generics.
- **A flat 128-bit store that keeps the specification's indivisibility** (L4b with M1'). The JVM's only flat 128-bit array is internal, null-restricted and non-atomic. Its atomic flat layouts stop at 8 bytes (measured).
- **A flat one-slot store** (`double[]` for `RR64`), which a plain value array of the RR64 shape is not (measured).
- **Unboxed values in every tier.** Valhalla's are heap-buffered until C2 (E1's warm-up sweeps allocate 20 to 72 MB).
- **Class files that run on any JDK.** Ours are version 50 and 69 and ran unchanged on JDK 25 and 28 (E2). Preview class files are pinned to one JDK.
- **Cheaper objects where values do escape.** A buffered value `CC64` costs 24 bytes against 16 for the identity object, and Java's 32 against 24, because of the null marker (measured).
- **Multiple dispatch, sizes in types, transactions over elements and walk** (the review's section 6).

## Defects

- **None new in the tree.** R-1477's seven classes were reproduced on JDK 25.0.5.1 and on JDK 28 EA, with and without `--enable-preview` (section 4.1); its row needs no change.
- **The loader's component scan refuses a version-72 class** (`runtimeSystem/InstantiatingClassloader.java:201`, ASM 9.10.1). This is not a defect today: nothing writes such a class. It is a precondition of any class-file raise past 71, shown by run in a scratch caches copy (section 4.2). No row added: the brief allows only this folder and an INDEX line.

## Sentences of the specification made false

None. Nothing was changed.

## Decisions

No decision of the curator covers any of these.

- **E2's timings and allocation on `CC64MandelbrotStoredBench`, its asserts on `CC64MandelbrotStored`.**
  - The brief names the latter. Its timing is five passes of a 32 x 64 grid, while the benchmark form has the same `CC64` declaration at E1's grid with per-sweep asserts, so E2 is set beside E1.
  - Both were converted with the same tool and the same list of changes.
  - The alternative was five passes of the small grid, too short for the discipline.
- **The whole superclass chain converted, three classes.** The JVM refuses a value class with an identity superclass (section 4.2, item 5). The brief expected one superclass.
- **Frames recomputed by the class-file API, not by hand.** `ToValue` asks the API to generate all frames from a hierarchy resolver over the caches' jars. They verified, and the one class with frames came out identical. The brief's "by hand" workaround was not needed.
- **`LoadableDescriptors` only on the component class.** The stamped classes are made at run time by the loader at version 50, and the attribute exists only at 72.65535. Changing them means changing the loader, which is original tree.
- **E2's short runs stopped by the meter after 150 sweeps.** The benchmark's 45 s budget is in its source. A stop after a printed line keeps every counted sweep asserted. It let eight processes per variant run in 12 minutes, which the per-process allocation spread required.
- **E1's (d) and (e) compute on `double` locals, (a) to (c) on objects.** Each layout runs in its natural code shape, and ours is the scalar one, the multi-slot entries. The calls test separates the call's cost from the layout's.
- **Allocation read across processes in E2.** The brief calls allocation the noise-free metric. In E2 it is noise-free inside a process but not across processes (section 4.4), so it is reported as a distribution.
- **`_JAVA_OPTIONS` left as the container sets it.** All runs share it.

## Points to report

The brief's points, all reached:
- **The five layouts:** section 1's table, with the layouts in section 3.3 and the method in sections 3.2 to 3.4.
- **The scalarization check:** section 3.5.
- **E2's conversion list and its outcome:** sections 4.2 to 4.4.
- **The three answers:** section 5.
- **Batches:** nothing reorders them (section 5.1).

## For FACTS

1. **A program's own value object's compiled class becomes a JDK 28 preview value class with four changes:**
   - version 72.65535;
   - `ACC_SUPER` cleared;
   - `ACC_STRICT_INIT` on its fields;
   - its field writes moved before `super()`;

   with its superclasses `FortressBuiltin$Object$DefaultTraitMethods`, `AnyType$Any$DefaultTraitMethods` and `FValue` made abstract value classes. Then `CC64MandelbrotStored` passes every assert on JDK 28 EA with `--enable-preview`.
   - **Limits:**
     - one program's `CC64`, by a scratch class-file rewrite, not by the code generator;
     - the stamped classes unchanged at version 50;
     - `FORTRESS_THREADS=1`.
   - **The choice a later worker would get wrong:** emitting only flags and version, which gives `VerifyError: All strict fields must be initialized before super()` because the code generator writes the fields after `super()`; or converting only the direct superclass, which gives `IncompatibleClassChangeError: … has an identity type as supertype`.
   - **Evidence**, observed in runs at `2114edecbe` on JDK 28 EA `28-ea+28-2339`:
     - the converted run's `PASS`;
     - each change left out once, with the three errors quoted in section 4.2;
     - `CC64`, its superclasses and the component class verified at 72.65535 with no fail-over.
   - **Detail:** this report, section 4.2.
2. **With its fields `FRR64` boxes, `CC64` as a value class does not lower the compiled stored benchmark's allocation or time on JDK 28 EA.**
   - Its lowest per-process allocation rises from 347.8 to 383 to 387 MB a sweep, and the p10 stays within the unconverted range.
   - The orbit's `CC64` still escapes once a step, and its buffer is 24 bytes against the identity object's 16.
   - **Limits:** one benchmark, eight short and two long processes per variant, one boot. The cause of the escape was inferred from JFR's allocation shares, not traced.
   - **The choice a later worker would get wrong:** converting value objects before C6 has made their fields primitive.
   - **Evidence:** section 4.4's runs at `2114edecbe`, machine as section 2.
   - **Detail:** this report, section 4.4.
3. **The loader's component scan reads every class of a component's jar with the bundled ASM 9.10.1, which refuses class-file version 72.** So a class at 72.65535 inside a component jar stops the program before it runs: `IllegalArgumentException: Unsupported class file major version 72` at `InstantiatingClassloader.java:201`.
   - **Limits:** shown for `componentClasses`. `MethodInstantiater.interfaceByClassFile` reads class files the same way (read in source, no run reached it).
   - **The choice a later worker would get wrong:** raising the code generator's version, for Valhalla or otherwise, past 71, with ASM 9.10.1 still in the loader.
   - **Evidence:** section 4.2's scratch-caches run.
   - **Detail:** section 4.2.
4. **Compiled runs allocate per sweep a value that is constant inside a process but differs between processes.**
   - The stored benchmark gave 437.6 to 507.7 MB on JDK 25 and 347.8 to 432.7 MB on JDK 28 over ten processes each, against one value in every process for E1's Java kernels.
   - **The choice a later worker would get wrong:** taking one process's allocation as the program's.
   - **Evidence:** section 4.4.
   - **Detail:** section 4.4.
5. **`-XX:+UseCompactObjectHeaders` on JDK 25 (a product flag there; JDK 28 EA's default) lowers the compiled boxed stored benchmark's allocation a sweep from 438 to 508 MB to 345 to 410 MB, and its per-process p10 median from 92.3 to 73.0 ms** (8 processes each; long runs 86.0 to 68.5 ms).
   - **Limits:** one benchmark, one boot, `FORTRESS_THREADS=1`, not run on microGPT.
   - **The choice a later worker would get wrong:** comparing a JDK 28 timing with a JDK 25 timing without equal header settings.
   - **Evidence:** section 4.4.
6. **About the JVM, not the tree, if wanted.** E1's layouts and calls (sections 3.3 to 3.5):
   - a 16-byte value class is not flat in a plain array, and costs a 32-byte buffer a stored element;
   - only the internal null-restricted non-atomic array is flat, and it equals `double[2n]` in bytes and time;
   - C2 scalarizes a concrete value class across non-inlined calls, arguments and results, zero bytes a call.

## Commands

- **The JDK.** `curl -sS --fail -O https://download.java.net/java/early_access/jdk28/28/GPL/openjdk-28-ea+28_linux-x64_bin.tar.gz`, its sha256 `f5a9ad11616217b0a5da48437b330a613c7cae7b263365fc48ae068feedd7133`, then `tar xzf … -C tmp/jdk28`. It is kept at `tmp/jdk28/jdk-28/`, gitignored.
- **Preview Java with the internal value API.**
  - Compile: `javac --enable-preview --source 28 --add-exports java.base/jdk.internal.value=ALL-UNNAMED --add-exports java.base/jdk.internal.vm.annotation=ALL-UNNAMED`.
  - Run: `java --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED`.
  - `--release 28` refuses the exports.
- **Layouts.** `-XX:+PrintValueLayout` prints every value class's five layout kinds. `-XX:+PrintFlatArrayLayout` prints a flat array class when one is made. `jdk.internal.value.ValueClass.isFlatArray(Object[])` answers at run time.
- **Scalarization.**
  - Keep a call out of line: `-XX:CompileCommand=dontinline,E1::stepV`.
  - The control: `-XX:-ValueTypePassFieldsAsArgs -XX:-ValueTypeReturnedAsFields`, which needs diagnostic options unlocked; this container's `_JAVA_OPTIONS` already does it.
  - The proof that a call stayed out of line: `-XX:+PrintCompilation -XX:+PrintInlining`, which says "failed to inline: disallowed by CompileCommand".
- **Converting a compiled class.**
  - `java --enable-preview -cp <tool> ToValue final|abstract IN OUT <class path>`.
  - `ToValue loadable IN OUT <class path> C…` raises an identity class and adds `LoadableDescriptors`.
  - `-Dtovalue.skip=strict|reorder` leaves one change out; `-Dtovalue.frames=keep` copies untouched frames.
  - `e2/patch-flags.py` makes the flags-only class by bytes.
- **Running compiled classes with patched classes first:** `java <flags> -cp "<dir>:$(FORTRESS_LIBRARY=one bin/run_classpath)" com.sun.fortress.runtimeSystem.MainWrapper P` from the program's folder.
- **Allocation a sweep of a compiled benchmark:** `java … -cp "<probe>:<class path>" AllocProbe P`, with `-Dallocprobe.stop=N` to end after N sample lines. `e2/run-e2.sh` runs the six variants.
- **JFR's allocation by class:** `-XX:StartFlightRecording=filename=F,settings=profile`, then `jfr view allocation-by-class F`. Use the JDK's `jfr`; the JVM must end by `System.exit`, not `halt`, or the recording is empty.

## Rules for the skills

- **Read allocation across processes.** A compiled Fortress program's allocation a sweep is constant inside one JVM but differs between JVMs, here by up to 16 % at JDK 25 (section 4.4). Read it over several processes, as time is, and report the distribution.
- **Equal headers in JDK comparisons.** JDK 28 EA has compact object headers on by default, and JDK 25 off. A comparison of the two names the setting, or sets `-XX:+UseCompactObjectHeaders` on JDK 25 (section 4.4).
- **The container's `_JAVA_OPTIONS`.** It unlocks diagnostic VM options and disables two base64 intrinsics in every JVM. Name it with timings (seen in every run here).

## Questions for the curator

These are decisions not taken; the reader of this note brings them.

1. **Compact object headers for compiled runs on JDK 25.**
   - Ways:
     - (a) add `-XX:+UseCompactObjectHeaders` to the compiled path's JVM flags and to measurement settings now, and re-take F-511's baseline with it;
     - (b) keep JDK 25's default, and name the setting with every timing.
   - Evidence: section 4.4. On the stored benchmark it lowers allocation by about a fifth to a quarter and the p10 by about a fifth; it is a product flag on JDK 25 (JEP 519). Untested on microGPT.
   - It is not a rung and changes no decision. It changes every later timing's baseline, so it is the curator's.
2. **No other.** The review's questions 2 to 5 stand with the inputs above: section 5.1 adds measurements to A4 and to the JDK decision, and nothing found argues against (a) JDK 25 through stage 5 and then (c) a probe branch.

## Files

- `e0/E0.java`: E0's three value records.
- `e1/E1.java` and `e1/run-e1.sh`: E1's kernels, and their interleaved runs and statistics.
- `e2/ToValue.java`: the conversion, by `java.lang.classfile`.
- `e2/patch-flags.py`: the flags-only byte patch, for the leave-one-out check.
- `e2/AllocProbe.java`: the per-sweep allocation meter for compiled benchmarks.
- `e2/run-e2.sh`: E2's six variants.
- The JDK, the extracted and converted classes, and every log are under `tmp/` (gitignored), re-made by the commands above.
