<!-- The plan of the chunk "jvm" (10 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that came in from probes and reviews since 2026-12-04 and that no record landing has rewritten. By the coordinator's clone, 2026-12-25, at `08c51ab680`; review-queue item 724. -->

# The plan of the chunk "jvm": what the JVM and the JDK do with value classes and small elements

**Why this run.** The curator wants these entries put through the same process as the batches' entries, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names, and the entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**The map does not know these entries.** The sorting map of 2026-12-02, its `map.json`, its section 8, `evidence/remains.md` and the checks of 2026-11-24 were made before them, so nothing there names one. This plan stands in their place: the dispositions, the owners and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

**Facts of the JVM or the JDK alone.** Whether they belong in FACTS is a question of the curator's that he has not answered (review-queue item 724). Until then none is removed for that reason: the test of `resort.md` decides, as for every other entry.

## Receivers and givers outside the chunk

None. The five chunks of this run, `step`, `bench`, `jvm`, `checker` and `runtime`, run side by side, and no claim crosses from one into another by this plan. Pointers between them stay as they stand at the base.

## The entries

- F-530: rewritten in place; takes F-545 and F-546. Subject: the JVM's flat arrays of value classes (JDK 28 EA).
- F-545: merged into F-530. Subject: the JVM's flat arrays of value classes (JDK 28 EA).
- F-546: merged into F-530. Subject: the JVM's flat arrays of value classes (JDK 28 EA).
- F-531: rewritten in place. Subject: the JVM's passing of value classes across calls (JDK 28 EA).
- F-533: rewritten in place. Subject: a compiled value object as a JDK 28 value class.
- F-544: rewritten in place; takes F-541, gives C2 to F-543. Subject: the JDK's access modes for array elements.
- F-541: merged into F-544. Subject: the JDK's access modes for array elements.
- F-543: rewritten in place; takes the sign extension from F-544. Subject: small values in JVM bytecode: descriptors, instructions, extension.
- F-542: rewritten in place, or removed if the test finds no decision. Subject: half-precision floats on the JDK.
- F-535: removed, if the test finds no decision. Subject: a method handle called from a version-50 class.

### F-530
- The plan's line: F-530 · rewritten in place; takes F-545 and F-546: "the JVM's flat arrays of value classes (JDK 28 EA)".
- Fates: One question: when is an array of a value class flat, and how large is an element. C1, C3 to C6 stay; of C2 the layout; C9 is the report's. `representation-design/00-rungs.md` cites F-545.
- Its claims, word for word (C1 is the opening):

~~~
C1. On JDK 28 EA the JVM flattens an array of a two-`double` value class such as `CC64` only through its internal null-restricted non-atomic factory, and that array is the design's interleaved layout byte for byte at the same speed; a plain value-class array is not flat, nor is a plain array of a one-`double` class.
C2. The flat one, a `@LooselyConsistentValue` class made by `jdk.internal.value.ValueClass.newNullRestrictedNonAtomicArray` (it needs `--add-exports java.base/jdk.internal.value=ALL-UNNAMED`), is `NULL_FREE_NON_ATOMIC_FLAT` with 16-byte elements, `re` at +0 and `im` at +8; the stored Mandelbrot kernel in Java (512 x 256, cap 256) then allocates 4,718,640 bytes a sweep, as an interleaved `double[2n]` does, at a p10 median of 9.1 against 9.0 ms (planar `double[n]` pair 8.9).
C3. A plain array holds references to 32-byte buffers (the null marker): 9,961,520 bytes, 10.0 ms.
C4. The null-restricted atomic array of the 16-byte class is not flat: the atomic flat layouts stop at 8 bytes.
C5. A one-`double` class, `RR64`'s shape, is not flat in a plain array (8 bytes and its null marker) and is flat at 8 bytes only null-restricted through the internal API, so at best it equals `double[]`.
C6. So P-84's `double[]` store stands, and rung L4b's own multi-slot store stays needed on JDK 28: the JVM flattens 128 bits only for a class that gives up atomicity (`representation-design/00-rungs.md`, L4b).
C7. A property of the JVM, not of the tree.
C8. Limits: JDK 28 EA `28-ea+28-2339` with `--enable-preview`; Java kernels, not Fortress; one kernel; six processes a layout; one boot.
C9. Evidence: measured at `2114edecbe`: the layouts by `-XX:+PrintValueLayout -XX:+PrintFlatArrayLayout` and `ValueClass.isFlatArray`; `perf-probes/valhalla-ea/e1/run-e1.sh`, six rounds of 400 sweeps, 50 dropped, allocation by `ThreadMXBean` the same in every process; machine: `nproc` 4, Intel(R) Xeon(R) Processor @ 2.30GHz, family 6, model 173, 2300 MHz, boot 2026-12-14 07:04:07, load 1.16 to 2.40, G1 `-Xmx4g`.
C10. Detail: `perf-probes/valhalla-ea/REPORT.md`, "3.3 Layouts, as the JVM prints them and reports them" and "3.4 Allocation and time".
~~~

### F-545
- The plan's line: F-545 · merged into F-530: "the JVM's flat arrays of value classes (JDK 28 EA)".
- Fates: C1 to C3 move.
- Its claims, word for word (C1 is the opening):

~~~
C1. On JDK 28 EA, a value class's flat array element is its layout rounded up to a power of two, and a flat layout over 8 bytes exists only non-atomic, by the class's consent through the internal `@LooselyConsistentValue`, in the internal null-restricted array.
C2. So `(double, double, int, boolean)` takes 32 bytes an element against 21 in one array per kind, and a plain array of it holds references.
C3. So the JVM's whole-element flat array is not the design's layout for a mixed or three-`double` type, as it is for `CC64` (F-530).
C4. Limits: JDK 28 EA `28-ea+28-2339` with `--enable-preview`; Java classes, not Fortress's; compact headers on.
C5. Evidence: observed by `perf-probes/valhalla-mixed/layouts/run-layouts.sh` at `7bce26dd40` (`PrintFlatArrayLayout`'s `element size 32 aligned layout size 32` and the bytes allocated an element); the rounding read in HotSpot's source (`flatArrayKlass.cpp:157` at `jdk-28+28`).
C6. Detail: `perf-probes/valhalla-mixed/REPORT.md`, "3.3 Sub-word fields beside wider ones, and mixed kinds" and "3.5 Element size: always a power of two".
~~~

### F-546
- The plan's line: F-546 · merged into F-530: "the JVM's flat arrays of value classes (JDK 28 EA)".
- Fates: C1 to C3 move; C2 in a few words.
- Its claims, word for word (C1 is the opening):

~~~
C1. On JDK 28 EA, a one-field `byte`, `short`, `char` or `boolean` value class is as dense as its primitive array only in the internal null-restricted array; a plain array of it takes twice the bytes, a null-marker byte an element.
C2. A loop over a plain array of a `byte` value class ran 6 times slower than over `byte[]`, where the null-restricted one ran as fast.
C3. So a Valhalla `Byte` class in a public array does not equal P-196's `byte[]` store.
C4. Limits: as F-545's; the loop timed on one boot with other work beside it, in 5 and 3 processes.
C5. Evidence: observed by the probe's `ML` layouts and its `Loop` kernels `pB`, `nrB` and `kB`.
C6. Detail: `perf-probes/valhalla-mixed/REPORT.md`, "3.2 Sub-word fields alone" and "6. A loop over one field".
~~~

### F-531
- The plan's line: F-531 · rewritten in place: "the JVM's passing of value classes across calls (JDK 28 EA)".
- Fates: C1, C5, C6, C7 stay; the times and bytes of C2 to C4 once.
- Its claims, word for word (C1 is the opening):

~~~
C1. On JDK 28 EA, C2 passes and returns a concrete value class as its fields across a call that it does not inline, so a value `CC64` allocates 0 bytes a call; the calling convention is the cause.
C2. With the orbit kept out of line (131,072 calls a sweep) or one orbit step (3,610,246 calls), the value form allocates only the kernel's arrays, a `(int, CC64)`-shaped value result included, where an identity `CC64` allocates 24 bytes a step.
C3. With `-XX:-ValueTypePassFieldsAsArgs -XX:-ValueTypeReturnedAsFields` the value form pays 64 bytes a call, an argument buffer and a result buffer.
C4. A step out of line costs the value form 10.2 ms a sweep against 9.0 for the scalar kernel and 28.0 for identity `CC64`; 38.2 with the convention off.
C5. Only in C2: the warm-up sweeps allocate 20 to 72 MB.
C6. An identity `CC64` carried round a loop allocates one object a step even inlined.
C7. A property of the JVM, not of the tree: it reaches Fortress only through value classes of primitive fields in 72.65535 class files (F-532, F-533).
C8. Limits: Java kernels, one boot, three processes each.
C9. Evidence: measured at `2114edecbe` by `perf-probes/valhalla-ea/e1/run-e1.sh` with `-XX:CompileCommand=dontinline`, `-XX:+PrintInlining` showing "failed to inline: disallowed by CompileCommand"; machine as F-530.
C10. Detail: `perf-probes/valhalla-ea/REPORT.md`, "3.5 Scalarization across calls".
~~~

### F-533
- The plan's line: F-533 · rewritten in place: "a compiled value object as a JDK 28 value class".
- Fates: C1, C3 and C4 stay. "Before rung C6" names a plan: say it by what it waits for, primitive fields.
- Its claims, word for word (C1 is the opening):

~~~
C1. With its fields `FRR64` boxes, `CC64` as a JDK 28 value class makes the compiled stored benchmark no faster and raises its lowest allocation about 10 %.
C2. On `CC64MandelbrotStoredBench`, the lowest per-process allocation goes from 347.8 to 386.9 MB a sweep (383.0 with `LoadableDescriptors` in the component class), and the p10 medians, 73.1 and 66.9 ms against 72.0, stay within the unconverted range.
C3. The orbit's `CC64` still escapes once a step, and a buffered value `CC64` is 24 bytes against the identity object's 16; the `RR64`, `Boolean` and `ZZ32` boxes, about three quarters of the allocation by JFR, are untouched.
C4. So converting value objects gains nothing before rung C6 makes their fields primitive.
C5. Limits: one benchmark, eight short (150-sweep) and two long processes a variant, one boot, `FORTRESS_THREADS=1`; the escape's cause inferred from JFR's shares, not traced.
C6. Evidence: measured at `2114edecbe` by `perf-probes/valhalla-ea/e2/run-e2.sh`, allocation by `e2/AllocProbe.java`; machine as F-530, load 0.33 to 1.50, JDK 28 EA `28-ea+28-2339`.
C7. Detail: `perf-probes/valhalla-ea/REPORT.md`, "4.4 Allocation and time against the unconverted program".
~~~

### F-544
- The plan's line: F-544 · rewritten in place; takes F-541, gives C2 to F-543: "the JDK's access modes for array elements".
- Fates: C1's first half and C3 stay. The sign extension of C1 and C2 is about how a small value is stored: it moves to F-543. The design documents 00 to 03 of `representation-design/` cite the entry: list each line that means the moved claim in `repoint.md`.
- Its claims, word for word (C1 is the opening):

~~~
C1. On JDK 25.0.5.1, `MethodHandles.arrayElementVarHandle` of `byte[]`, `short[]` and `char[]` supports opaque, acquire and volatile reads, release and volatile writes, and compare-and-set, and `baload` and `saload` sign-extend where `caload` zero-extends.
C2. 200 stored in a `byte` reads as -56, 60000 in a `short` as -5536, 60000 in a `char` as 60000; so an unsigned 8-bit value in a `byte` needs `& 0xFF` on each read and a 16-bit one in a `short` `& 0xFFFF`, and one in a `char` none.
C3. So a `byte`, `short` or `char` store serves the store design's transactions, and the unsigned reading belongs to the type's row of the representation table, not to its storage kind.
C4. A property of the JDK, not of the tree.
C5. Evidence: observed in the inventory's probe Q6.
C6. Detail: `reviews/specified-types-inventory-2026-12-17.md`, "2.1 `ZZ8`, `ZZ16`, `NN8`, `NN16` (P-196 builds them now)".
~~~

### F-541
- The plan's line: F-541 · merged into F-544: "the JDK's access modes for array elements".
- Fates: C1 to C3 move.
- Its claims, word for word (C1 is the opening):

~~~
C1. On JDK 25.0.5.1 a `byte[]` viewed as `double` through `MethodHandles.byteArrayViewVarHandle` gives plain access only, and a heap `MemorySegment` over a `long[]` gives aligned volatile and acquire access.
C2. Through the `byte[]` view, opaque, acquire and volatile access throw `UnsupportedOperationException`, also aligned; the segment over a `long[]` refuses a misaligned access, and over a `byte[]` it refuses an 8-byte access.
C3. So a whole-element store of a mixed value type on the heap that keeps volatile or acquire access is a `long[]` segment, not a `byte[]`.
C4. A property of the JDK, not of the tree.
C5. Evidence: observed in the overview's probe P3 and the review's probe R2.
C6. Detail: `reviews/value-types-overview-2026-12-17.md`, "Receipts".
~~~

### F-543
- The plan's line: F-543 · rewritten in place; takes the sign extension from F-544: "small values in JVM bytecode: descriptors, instructions, extension".
- Fates: C1 to C3 stay.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the JVM a `byte`, a `short` and a `boolean` keep their own letters `B`, `S` and `Z` in a field's and a method's descriptor, and are loaded, computed and returned by the `int` instructions.
C2. A value is narrowed by `i2b` or `i2s` before a return or a store: `b[i] = (byte)(b[i] + 1)` is `baload`, `iadd`, `i2b`, `bastore`, and a `boolean[]` and a `byte[]` are both written by `bastore`.
C3. So a `byte` or `short` kind is an addition to the representation table's kinds of the same sort as its `Z`, not a second letter on every slot.
C4. A property of the JVM, not of the tree.
C5. Evidence: observed on JDK 25.0.5.1 by `javap` in the overview's probe P2 and the review's probe R1 (`static byte addB(byte, byte)`, descriptor `(BB)B`).
C6. Detail: `reviews/value-types-overview-2026-12-17.md`, "Receipts".
~~~

### F-542
- The plan's line: F-542 · rewritten in place, or removed if the test finds no decision: "half-precision floats on the JDK".
- Fates: No type of the specification or the library is a half-precision float; look for the decision that C3 would change.
- Its claims, word for word (C1 is the opening):

~~~
C1. On JDK 25.0.5.1, on a CPU of this machine, `Float.floatToFloat16` and `Float.float16ToFloat` are intrinsics, and `jdk.incubator.vector.Float16`'s `add` inlines as the two conversions around a `float` add.
C2. `Float16Vector` does not exist.
C3. So a program's half-precision type on the JVM costs a few instructions an operation (inferred, not timed), and the CPU's own half-precision arithmetic, which this machine reports (`avx512_fp16`), is not reached.
C4. A property of the JDK and the CPU, not of the tree.
C5. Evidence: observed in the overview's probe P2 (`-XX:+PrintIntrinsics`).
C6. Detail: `reviews/value-types-overview-2026-12-17.md`, "Receipts".
~~~

### F-535
- The plan's line: F-535 · removed, if the test finds no decision: "a method handle called from a version-50 class".
- Fates: Overtaken: every compiled class is written at version 69 (P-199, F-521). `.claude/skills/fortress-repo/references/sources.md` cites the entry: list the line in `repoint.md`.
- Its claims, word for word (C1 is the opening):

~~~
C1. A class file of version 50 can call a method handle held in a `static final` field, such as a `MutableCallSite`'s invoker, so dispatch through call sites needs no class-file version raise; only `invokedynamic` and method-handle constants need version 51.
C2. On JDK 25.0.5.1 a version-50 class written with ASM 9.10.1 that calls `invokeExact` on such a field passes the type-checking verifier ("Verifying class Gen with new format", no fall-over), follows a retarget, and C2 inlines the current target.
C3. With `invokedynamic` the same class is refused at 50 (`ClassFormatError: Class file version does not support constant tag 15`) and runs at 51.
C4. Against `invokedynamic` it loses lazy per-site linking by a bootstrap and the `ldc` of method-handle constants; the target sits about three adapter frames below the call, whose cost against `MaxInlineLevel` was not measured.
C5. A property of the JVM, not of the tree.
C6. Limits: one trivial site, no timing, no Fortress class.
C7. Evidence: observed by a scratch probe outside the tree (`V50Probe.java`, not kept), `-Xlog:verification=info` and `-XX:+PrintInlining`.
C8. Detail: `reviews/verifier-class-version-dossier-2026-12-14.md`, "4.3 The probe: what a version-50 class can and cannot do".
~~~

