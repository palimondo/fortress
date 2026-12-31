<!-- The proposals of the re-sort of the chunk "jvm" of FACTS (F-530, F-545, F-546, F-531, F-533, F-544, F-541, F-543, F-542, F-535), 2026-12-25: each new entry with its history note, what changed in its meaning, where each sentence comes from, and where each claim of the old text stands now. -->

# The proposals of the chunk "jvm"

`C1` and so on are the claim numbers of `plan.md`. "EA" is `perf-probes/valhalla-ea/REPORT.md`, "MIX" `perf-probes/valhalla-mixed/REPORT.md`, "OV" `reviews/value-types-overview-2026-12-17.md`, "INV" `reviews/specified-types-inventory-2026-12-17.md`; "D1", "D2" and "D3" are the documents 01, 02 and 03 of `representation-design/`. Nothing was run. No ledger row names an entry of the chunk or changes, so there is no `proposals.rewrite` and no `proposals.add`, and no entry is split. Under each entry stands its line of history, as in `proposals.apply`.

**Removed from every entry:**
- "A property of the JVM, not of the tree". Looked for: whether a change in the tree can alter the behaviour. Each opening names the JVM or the JDK.
- The JDK's build, the flags, the machine, the boot and the load. Looked for: whether a new measurement compares with an old one. The report that the entry names has them, and the entry keeps the JDK, the commit and "one boot" where a time stands.

## F-530

- F-530 **On JDK 28 EA the JVM lays an array of a value class out flat only up to 8 bytes an element, unless the class gives up atomicity through the JDK's internal API.** In a plain array the 8 bytes include a null marker of one byte, so the fields can take at most 7. An array that the internal class `ValueClass` makes null-restricted, so that it holds no `null`, needs no marker. An element of more than 8 bytes is flat only where the class carries the internal annotation `@LooselyConsistentValue` and `ValueClass.newNullRestrictedNonAtomicArray` makes the array; in every other array, a null-restricted atomic one included, each element is a reference to an object on the heap. The size of a flat element is rounded up to a power of two. So a class of two `double`s, as `CC64`, is flat, at 16 bytes an element, only there; in a plain array each stored value is a reference to a 32-byte object. A class of one `double`, as `RR64`, is flat only null-restricted, at the 8 bytes of a `double[]`. A class of `(double, double, int, boolean)` takes 32 bytes, against 21 in one array for each primitive type. A class of one `byte`, `short`, `char` or `boolean` is as dense as its primitive array only null-restricted; a plain array of it takes twice the bytes, and a loop over a plain array of a `byte` class took about 6 times as long as over a `byte[]`. For the store that the representation design plans (`representation-design/03-store-and-semantics.md`) this means: an array of a value class made without the internal API is less dense than the Java array of the primitive type that P-84 asks for, and one made with the internal API at best equals it. The JVM's flat array of `CC64` has the bytes of the layout that the design recommends, `re` and `im` side by side in one `double[]`, and ran one kernel at the same speed; a switch to one array for each field is the curator's to decide (`representation-design/02-loader-pass.md`, section 4.2). For three `double`s, or fields of different primitive types, the JVM lays an element out otherwise: as one block, rounded up to a power of two, where the design keeps one array for each primitive type. Above 8 bytes the JVM's flat array exists only through the internal API and only without atomicity. So the design's own store of elements with several fields stays needed on JDK 28. Limits: Java classes, not Fortress's; each time was measured on one boot, and the loop over the `byte` class with other work beside it. Evidence: the layouts observed as the JVM prints them and by the bytes allocated, and the times measured, at `2114edecbe` and `7bce26dd40`; the 8-byte limit and the rounding also read in HotSpot's source (`fieldLayoutBuilder.cpp`, `flatArrayKlass.cpp`). Detail: `perf-probes/valhalla-ea/REPORT.md`, "3.3 Layouts, as the JVM prints them and reports them" and "3.4 Allocation and time"; `perf-probes/valhalla-mixed/REPORT.md`, "3.1 The layouts, and when each exists", "3.2 Sub-word fields alone", "3.3 Sub-word fields beside wider ones, and mixed kinds", "3.5 Element size: always a power of two" and "6. A loop over one field".
  by: the clarity pass; note: re-sort of the chunk "jvm". Takes F-545 and F-546 whole. Corrected: "a plain value-class array is not flat" is false for a class of at most 7 bytes (`perf-probes/valhalla-mixed/REPORT.md`, sections 3.1 to 3.3). "P-84's store stands" became what the JVM reaches at best, since a property of the JVM decides nothing about P-84. Marked: the interleaved layout is a recommendation of the design. Left to the reports: the other factories' names and their `--add-exports`, the bytes and milliseconds of the Mandelbrot kernel, the JDK's build, the machine, the number of processes; rung L4b of `representation-design/00-rungs.md`, which builds the design's own store

**Meaning:** corrected in one place, and one mark added; both stand in the note above.

**Sources:** the rule, MIX 3.1 and 3.5, and EA 3.3; `CC64` and `RR64`, EA 3.3 and 3.4 (the 32-byte buffer, the same speed: 9.1 against 9.0 ms); the mixed class and three `double`s, MIX 3.3 and 3.5; the small classes, MIX 3.2, the loop, MIX 6 (5.3 against 0.9 ms); the layout as a recommendation, D2, section 4.2; one array for each primitive type, D2, section 4.2, and D3, section 2.2; "at best", EA 3.3; why the design's own store stays needed, EA 5.1, on L4b.

**Claims of F-530:** C1: the rule, the sentence on `CC64` and the one on the design's layout. C2: the 16 bytes and the annotation; the offsets and the kernel's figures are the report's. C3: the reference to a 32-byte object. C4: "a null-restricted atomic one included" (EA 3.3; MIX 3.5). C5: the sentence on `RR64`. C6: the sentence on P-84, and the reason that stands before "So the design's own store". C7: removed, as above. C8: "Limits", with the one boot; that one kernel was timed stands beside the claim. C9: "Evidence". C10: "Detail".

**Claims of F-545:** C1: the rule, with "in an array": as a field of another value class a value is flat at any size without consent (MIX 3.6). C2: its sentence. C3: "For three `double`s, or fields of different primitive types", for which `00-rungs.md`, L4b, cites it. C4: "Java classes, not Fortress's"; the compact headers are the report's. C5: "Evidence", without the line number. C6: "Detail".

**Claims of F-546:** C1: the sentence on the small classes; "a null-marker byte an element" is now the rule at the head, since a `short` class takes 4 bytes and not 3. C2: the loop; that the null-restricted array ran as fast is removed. Looked for: whether to use such an array for a small type. "At best equals that array" decides it. C3: "is less dense than the Java array of the primitive type", citing P-84 for the array; P-196 gives the kinds. C4: "Limits". C5: "Evidence"; the kernels' names are the report's. C6: "Detail".

**The opening** leads to each claim that came in: how large a flat element is, and when an array is flat.

**Added sentences:** the null marker's byte and what null-restricted means (without them, a reader takes a class of 8 bytes to be flat in a plain array); whose the layout is (decision: whether a worker may change it).

## F-545 and F-546

merge F-545 into F-530
  by: the clarity pass; note: one question with F-530, when an array of a value class is flat and how large its element is. Narrowed there to an array's element (`perf-probes/valhalla-mixed/REPORT.md`, section 3.6: a field of another value class is flat at any size)

merge F-546 into F-530
  by: the clarity pass; note: one question with F-530, when an array of a value class is flat and how large its element is. The Java array of the primitive type is P-84's, not P-196's, which gives the kinds. Left to the report, sections 3.2 and 6: the names of the probe's programs and kernels, the number of processes

Their claims are listed under F-530.

## F-531

- F-531 **On JDK 28 EA, C2 passes and returns a concrete value class as its fields across a call that it does not inline.** So such a call allocates nothing for a value `CC64` of two `double`s, nor for a value that holds one, nor for classes of small or mixed fields. With the two flags of this calling convention switched off, each call allocates one or two objects. The step of a Mandelbrot orbit, kept out of line, took about an eighth more time with a value `CC64` than the loop written over plain `double`s, which makes no call, and about three times that loop's time with an identity `CC64`, an ordinary Java class. An identity `CC64` that is carried round a loop allocates one object a step even where every call is inlined, and a value `CC64` none. "Concrete" means that the method's descriptor names the value class itself: the compiled path's descriptors for a number name the abstract payload class, such as `FRR64`, which HotSpot does not pass so. Fortress can gain from this only for a value object whose class is converted to a value class (F-532, the conversion) and whose fields are primitive (F-533, no gain while they are boxes); the descriptors of a program's own value object name its class already. Limits: only code that C2 has compiled, so a program's first rounds, before that, allocate; Java kernels, not Fortress; one boot for the times. Evidence: the bytes and times measured at `2114edecbe`, and the bytes for the small, mixed and nested classes at `7bce26dd40`, with the calls kept out of line by a compiler option; what HotSpot does for an abstract class is read in its source, and the descriptors in the compiled classes of `CC64MandelbrotStored`. Detail: `perf-probes/valhalla-ea/REPORT.md`, "3.4 Allocation and time" and "3.5 Scalarization across calls"; `perf-probes/valhalla-mixed/REPORT.md`, "4. Across a call that is not inlined"; `reviews/valhalla-state-2026-12-14.md`, "5.3 What a stamped class names: the concrete value class" and "6. The mapping: what Valhalla subsumes, helps or ignores, layer by layer".
  by: the clarity pass; note: re-sort of the chunk "jvm". Two sections added to its evidence: `perf-probes/valhalla-mixed/REPORT.md`, section 4, for classes other than `CC64`, and `perf-probes/valhalla-ea/REPORT.md`, section 3.4, for the warm-up and the loop. "64 bytes a call" was one kernel's figure. Left to the reports: the names of the two flags, the bytes and times of each kernel, the machine, the number of processes; the class-file version 72.65535, which F-532 holds

**Meaning:** unchanged, but for two additions: what "concrete" asks, which the compiled path's descriptors for a number do not meet; and that the descriptors of a program's own value object do.

**Sources:** the calls, EA 3.5 (0 bytes; 10.2, 28.0 and 9.0 ms; `RV(int, CV)`), and MIX 4; the convention switched off, EA 3.5 and MIX 4; the loop and the warm-up, EA 3.4; the abstract payload class, `reviews/valhalla-state-2026-12-14.md`, the table's row on one-slot entries, and for calls HotSpot's `signature.cpp` and `instanceKlass.cpp` at `jdk-28+28`, as `check.md` read them; the descriptors of a program's own value object, the same review, section 5.3 (`get` answers `LCC64MandelbrotStored$CC64;`), and `check.md`, by `javap` on the program's top-level functions.

**Claims:** C1: the opening and "So such a call allocates nothing"; the cause, the flags' sentence. C2: the same sentences; the numbers of calls are the report's. C3: "each call allocates one or two objects", since the two reports saw 64, and 16 to 40, bytes a call. C4: one size. C5: "Limits". C6: its sentence; the cause at the loop's phi is inferred in the report and not stated. C7: removed in its first half, as above; the second half stands with its two pointers. C8: "Limits". C9: "Evidence". C10: "Detail".

**Added sentences:** what "concrete" asks (decision: whether to count on the JVM for a number's calls, or to build one-slot entries for them); that the descriptors of a program's own value object name its class already (decision: whether a conversion must change the descriptors too).

## F-533

- F-533 **A compiled value object made a JDK 28 value class showed no gain while its fields were boxes.** Tried on `CC64MandelbrotStoredBench`, whose `CC64` holds two `FRR64` objects: the converted program was no faster, the median of its times within the range of the unconverted one's, and its lowest allocation for one pass over the grid was about a tenth higher. By inference, one `CC64` still reaches the heap in each orbit step, where as a value it takes 24 bytes, its null marker included, against the 16 of the ordinary object. The boxes of `RR64`, `Boolean` and `ZZ32`, about three quarters of the unconverted program's allocation, are not touched by the conversion (F-532, how it is done). So a conversion is worth measuring again only once the code generator stores a value object's fields as primitives. Limits: one benchmark, one boot, one thread; the allocation differs between processes, so the lowest of ten was compared. Evidence: the times and the allocation measured at `2114edecbe` by `perf-probes/valhalla-ea/e2/run-e2.sh` on JDK 28 EA; the shares of the boxes from JFR recordings of the unconverted program. Detail: `perf-probes/valhalla-ea/REPORT.md`, "4.4 Allocation and time against the unconverted program".
  by: the clarity pass; note: re-sort of the chunk "jvm". Corrected: that one `CC64` escapes in each orbit step is inferred in the report, from recordings of the unconverted program, and was stated as seen. "Before rung C6" of `representation-design/00-rungs.md` became what the conversion waits for, primitive fields. Left to the report: the megabytes and milliseconds of each variant, the variant with `LoadableDescriptors`, the machine, the number and length of the processes

**Meaning:** corrected in one place, the inference, as the note says. The conclusion that a conversion gains nothing is now said as what the one benchmark showed.

**Sources:** EA 4.4: 347.8 against 386.9 MB; the p10 medians 72.0 and 73.1 ms, where single converted processes ran from 64.5 to 133.3 ms against 56.1 to 81.3; the inferred object a step and its 24 bytes, and the null marker as their cause, EA 5.3; the shares by class, from the recordings `j28np` and `j28`.

**Claims:** C1: the opening and its two results. C2: one size, "about a tenth"; the variant with `LoadableDescriptors` is removed. Looked for: which way to convert. Its times lie in the same range, so no way gains. C3: marked as inferred, and the shares as the unconverted program's. C4: the opening, as what the one benchmark showed, and "worth measuring again only once", the probe's conclusion (EA, "For FACTS", 2). C5: "Limits". C6: "Evidence". C7: "Detail".

**Added sentence:** why the lowest was compared (without it, a reader takes "lowest" for a choice of the best run).

## F-544

- F-544 **On JDK 25 a `VarHandle` gives acquire and volatile reads of the elements of a `byte[]`, `short[]` or `char[]`, and of a `MemorySegment` over a `long[]`, but not of a `byte[]` viewed as `double`s.** For the elements at their own type, `MethodHandles.arrayElementVarHandle` also supports opaque reads, release and volatile writes, and compare-and-set. So an array of any of the three gives the store that the representation design plans what its transactions need, an acquire read and a volatile write of each element (`representation-design/03-store-and-semantics.md`, section 3.2). Through `MethodHandles.byteArrayViewVarHandle`, a `double` in a `byte[]` has plain access only: opaque, acquire and volatile reads throw `UnsupportedOperationException`, also at an aligned place. A `MemorySegment` over a `long[]` gives volatile and acquire reads of a field at a place aligned to its size, and refuses a `double` at a misaligned place; over a `byte[]` it refuses a `double` at its aligned layout. So of the ways tried to keep the fields of one element side by side in one array on the heap, where the fields have different types, only a segment over a `long[]` gives an acquire or volatile read of each field. Limits: through the segment, release and volatile writes, opaque access and compare-and-set were not tried, nor was an unaligned layout; the handles of the three arrays were asked which modes they support, and not run in a transaction. Evidence: observed in small Java programs on JDK 25. Detail: `reviews/specified-types-inventory-2026-12-17.md`, "Receipts", probe Q6; `reviews/value-types-overview-2026-12-17.md`, "Receipts", probes P3 and R2.
  by: the clarity pass; note: re-sort of the chunk "jvm". Takes F-541 whole. That a small load extends the sign moved to F-543. Removed as overtaken: that the unsigned reading belongs to the type's row of the representation table and not to its storage kind; since 2026-12-22 the design gives the reading to the kind, the coordinator's choice (`representation-design/01-table-and-codegen.md`, section 2.1; `reviews/representation-design-types-2026-12-22.md`, section 4.1). Narrowed: over a segment only reads were tried, and the refusal over a `byte[]` is of the aligned layout

**Meaning:** changed in two places: the overtaken half of C3 is gone, and the claims on segments are narrowed to what the probes ran. Both stand in the note.

**Sources:** the three arrays, INV, Q6; the view and the segments, OV, P3 and R2; what the transactions need, D3, section 3.2, "The read" and "The commit"; that the segment is read through a `VarHandle` too, OV, R2; the misaligned place, a `double` at offset 13, P3. That the view gives plain access alone, for writes too: `check.md`, by `isAccessModeSupported` on JDK 25.

**Claims of F-544:** C1: the opening and the second sentence; its second half is in F-543. C2: F-543. C3: "gives the store that the representation design plans"; its second half is removed. Looked for: where to put the mask of an unsigned type. D1, section 2.1, decides it, and the old words said the opposite. C4: removed, as above. C5, C6: "Evidence" and "Detail".

**Claims of F-541:** C1: the opening and its two sentences. C2: the same sentences, with the refusal at a misaligned place, which decides how a worker pads an element. C3: "only a segment over a `long[]`", bounded to the ways tried, and said of each field: no layout reads an element of more than 64 bits by one access (OV, section 3.3). C4: removed, as above. C5, C6: "Evidence" and "Detail". The opening names the `MemorySegment` and the viewed `byte[]`, which lead a reader to them.

**Added sentences:** none beyond the limits, each of which says what no probe tried.

## F-541

merge F-541 into F-544
  by: the clarity pass; note: one subject with F-544, which access modes the JDK gives to the elements of an array on the heap, by the type at which they are reached

Its claims are listed under F-544.

## F-543

- F-543 **On the JVM a `byte`, `short`, `char` or `boolean` is narrow only in an array, a field and a descriptor, and is an `int` in every local and computation.** In the descriptor of a field and of a method, a `byte`, a `short` and a `boolean` keep their own letters, `B`, `S` and `Z`. In a local, in arithmetic and at a return, the `int` instructions handle them. In the bytecode of a Java method, `javac` narrows a result by `i2b` or `i2s` before it stores it in an array or returns it, as the source's cast asks. A `boolean[]` and a `byte[]` are both written by `bastore`. A load from an array widens the value: `baload` and `saload` extend the sign, and `caload` fills with zeros. So 200 stored in a `byte[]` reads as -56. An unsigned 8-bit value in a `byte[]` needs `& 0xFF` at each load and an unsigned 16-bit value in a `short[]` needs `& 0xFFFF`, while one in a `char[]` needs no mask. For this reason the representation design is to store `NN16` as `char`, the coordinator's choice (`representation-design/01-table-and-codegen.md`, section 2.1). Limits: whether the JVM itself asks for the narrowing instruction, before an array store or a return, was not tried. Evidence: observed on JDK 25 in the bytecode of small Java programs and in their runs. Detail: `reviews/value-types-overview-2026-12-17.md`, "Receipts", probes P2 and R1; `reviews/specified-types-inventory-2026-12-17.md`, section 2.1 and "Receipts", probe Q6.
  by: the clarity pass; note: re-sort of the chunk "jvm". Takes from F-544 how a load from a small array extends the value. Removed as overtaken: that a `byte` or `short` kind of the representation table is of the same sort as its `Z`; since 2026-12-22 an 8- or 16-bit value travels as an `int` and is narrow only in a store (`representation-design/01-table-and-codegen.md`, section 2.1). Narrowed: the narrowing before a store or a return is what `javac` wrote for a cast

**Meaning:** changed in two places: C3 is gone, and the narrowing is `javac`'s. Both stand in the note.

**Sources:** the letters, the locals and the returns, OV, R1; the narrowing, OV, P2 and R1; `bastore`, R1; the loads and the masks, INV, section 2.1 and Q6; `NN16` as `char`, D1, section 2.1.

**Claims of F-543:** C1: the opening and the two sentences after it; "loaded" now means a local. C2: the narrowing and `bastore`; the example `b[i] + 1` is the report's. C3: removed. Looked for: how a small kind travels between methods. D1, section 2.1, decides it, and the old words said the opposite. C4: removed, as above. C5, C6: "Evidence" and "Detail".

**Claims of F-544:** C1's second half and C2: the sentences on the loads, with one example of the three. The opening leads to them, since a value that is narrow in an array and an `int` elsewhere has to be widened.

**Added sentence:** that the design is to store `NN16` as `char`, and whose choice that is (decision: which array and which load a worker writes for the kind).

## F-542

remove F-542
  by: the clarity pass; note: removed by the test of the re-sort: it changes no decision. A worker meets it at a 16-bit float type, built in or a program's own. No type of the library or of the specification is one; whether one is added, and when, is the curator's, and `reviews/value-types-overview-2026-12-17.md`, whose decision 8 (section 9) PLAN names for it, holds these facts, with the probe under "Receipts", P2. Its cost of an operation was inferred and never timed

**Why nobody decides otherwise without it:** the note above says it. A program's own `Float16` or `BF16` computes through `RR32` in any case, since the library has no other way. **Its claims:** C1, C2, C5 and C6 stand in OV's receipts (P2); C3 was an inference about the cost; C4 goes as in every entry. **Who cites it:** finished reports alone.

## F-535

remove F-535
  by: the clarity pass; note: removed by the test of the re-sort: it changes no decision. It said that a class of version 50 can call a method handle held in a `static final` field, so that dispatch through call sites needs no raise of the version. The compiled path now writes every class at version 69 (F-521, P-199), where `invokedynamic` is open. A worker who chooses how a dynamic call is dispatched finds this route, its probe and its limits beside the others in `reviews/verifier-class-version-dossier-2026-12-14.md`, sections 4.3 and 4.4

**Why nobody decides otherwise without it:** the note above says it. **Its claims:** C1 to C4, C6 and C7 stand in the dossier, section 4.3; C5 goes as in every entry; that version 51 opens `invokedynamic` and method-handle constants stands in P-199. **Who cites it:** one line of a live text, a `sources.md`, in `repoint.md`.

## Where the plan was not followed

- C3 of F-543 and the second half of C3 of F-544 were to stay. The design that they state was changed on 2026-12-22, so they are cut.

## Questions for the curator

None that the rewrite raises. Whether facts of the JVM or the JDK alone belong in FACTS (review-queue item 724) stays open, and nothing was removed for that reason.

## For a worker to run

No defect was found.
