# Cold read 2: F-530, F-531, F-533, F-544, F-543

Read with: `CLAUDE.md`, the `fortress-repo` skill's core, and its references for terms (`compiler.md`, `records.md`, `library.md`, `toolchain.md`). Not read: the record, its history, git, any report, the other files of this folder. All five entries are facts.

Terms that the skill settled: payload class and `FRR64` (`compiler.md`, "What each path has of its own"); the array store and its transactions (`compiler.md`, "The runtime"); P-84 as "`RR64` in an unboxed `double[]`" (`compiler.md`); "one boot" as one boot of the machine (`records.md`, "A time holds for one machine and one boot"); `NN16` as an unsigned 16-bit integer (`library.md`); JFR (`compiler.md`).

## F-530: flat arrays of value classes on JDK 28 EA

**Established:** On the early-access JDK 28, the JVM stores the elements of a value-class array in the array itself ("flat") only while an element takes at most 8 bytes.

- Plain array: a one-byte null marker counts, so at most 7 bytes of fields.
- Null-restricted array, made through the internal `ValueClass`: no marker, so 8 bytes of fields.
- More than 8 bytes: flat only if the class carries the internal `@LooselyConsistentValue` and the array comes from `ValueClass.newNullRestrictedNonAtomicArray`. Otherwise the array holds references to heap objects.
- An element's size is rounded up to a power of two.

Examples: two `double`s are flat only in the non-atomic internal form, at 16 bytes; one `double` only null-restricted, at 8; `(double, double, int, boolean)` takes 32 bytes against 21 in one array per primitive type; one `byte`, `short`, `char` or `boolean` takes twice the primitive array's bytes in a plain array, and equals it only null-restricted. A loop over a plain array of a `byte` class was about 6 times as slow as over a `byte[]`.

**Conditions:** JDK 28 EA; Java classes, not classes that Fortress compiles. Each duration comes from one boot of the machine, and the `byte` loop ran with other work beside it, so the times are weak and the layouts strong.

**Consequence:** The JVM's flat arrays do not replace the project's own array store. Without the internal API they are less dense than the primitive array that P-84 asks for; with it, they equal it at best. Keep building the design's store for elements with several fields: `re` and `im` side by side in one `double[]` for `CC64`, and one array per primitive type for mixed fields. A worker does not change the `CC64` layout to one array per field on his own; that is the curator's decision.

**Evidence:** The layouts as the JVM printed them and the bytes allocated, and the times, at two commits; the 8-byte limit and the rounding also read in HotSpot's source. Two reports, by section.

**Could not resolve:** nothing that blocks. Small points:

- "gives up atomicity": the entry does not say what is lost, that a racing reader can see half of an old element and half of a new one. I know it from the JVM. A JVM concept, not in the skill; a reader could mix it up with Fortress's `atomic`.
- "flat, at 16 bytes an element, only there": "there" points back over the sentence about rounding, to the class with the annotation in the non-atomic array. I got it at the second reading.
- "a switch to one array for each field is the curator's to decide": a switch away from the layout that the design recommends. It does not say whether the question is already before the curator or only reserved for them. Unclear wording, small.
- "one array for each field" and "one array for each primitive type" are two different layouts, and stand close together. Readable, since both are spelled out.
- "each time was measured on one boot": at first sight "each time" reads as "every time"; "times" as durations follows from the rest. Wording, small.

## F-531: calls that pass a value class as its fields

**Established:** On JDK 28 EA, when the JIT compiler C2 compiles a call that it does not inline, it passes and returns a value class as its separate fields, if the method's descriptor names that value class itself. Such a call allocates nothing, also for a value that holds another value and for classes of small or mixed fields. With the two flags of this convention off, a call allocates one or two objects. One Mandelbrot step kept out of line cost about an eighth more than a loop over plain `double`s with a value class, and about three times that loop with an ordinary class. An ordinary object carried round a loop is allocated once a step even with everything inlined; a value is not.

**Conditions:** Only in code that C2 has compiled, so the first rounds of a program still allocate. Only where the descriptor names the concrete class. Java kernels, not Fortress; the times from one boot.

**Consequence:** Fortress's numbers do not get this as they are, since the compiled path's descriptors name the abstract payload class (`FRR64`). A program's own `value object` can gain, since the descriptors name its class already, but only if its class is converted to a value class and its fields are stored as primitives. Neither holds today, as I read this entry with F-533 and the skill ("The modifier does not inline or unbox the fields").

**Evidence:** Bytes and times measured at one commit, the bytes for small, mixed and nested classes at another, with inlining prevented by a compiler option. The rule for abstract classes is read in HotSpot's source, not run; the descriptors are read in the compiled classes of one program.

**Could not resolve:** nothing that blocks.

- "the conversion" (F-532): that entry is not in the file. I read it as turning the class file that Fortress compiles into one of a JVM value class. Whether a tool in the tree does this, or only a probe did, I cannot tell from here. A pointer, so acceptable.
- "the two flags of this calling convention": not named. Who wants to repeat the measurement has to open the report.
- "stamped class" stands only in the title of a cited section. Not in the skill, and not needed for the meaning.
- `CC64MandelbrotStored`: I take it for a Fortress benchmark program; the entry does not say where it is. Small.

## F-533: converting a compiled value object gave no gain

**Established:** The compiled class of a Fortress value object, `CC64` with two boxed `FRR64` fields, was made a JDK 28 value class in `CC64MandelbrotStoredBench`. The program got no faster (its median lay within the unconverted program's range), and its lowest allocation for one pass over the grid was about a tenth higher. The likely reason is an inference: one `CC64` a step still goes to the heap, and as a value it takes 24 bytes with its null marker against 16. The number and `Boolean` boxes, about three quarters of the allocation, stay as they were.

**Conditions:** While the value object's fields are boxes. One benchmark, one boot, one thread, JDK 28 EA. Allocation differs between processes, so the lowest of ten was compared.

**Consequence:** Do not adopt the conversion for speed now, and do not measure it again before the code generator stores a value object's fields as primitives. Then it is worth a new measurement. The entry does not say that it will help then.

**Evidence:** Times and allocation from `run-e2.sh` at one commit, on JDK 28 EA; the shares of the boxes from JFR recordings of the unconverted program.

**Could not resolve:** nothing that blocks.

- "the lowest of ten": ten processes, I conclude from "differs between processes". The noun is missing. Small.
- "where as a value it takes 24 bytes": reads for a moment as "whereas a value". Wording, small.
- `CC64` holds two boxes here and two `double`s in F-530 and F-531. Each entry says which, so no conflict, but a reader of only one of them could carry the wrong picture over.

## F-544: which access modes `VarHandle` and `MemorySegment` give

**Established:** On JDK 25, the elements of a `byte[]`, `short[]` or `char[]`, read as what they are, support every ordered access through `MethodHandles.arrayElementVarHandle`: opaque, acquire and volatile reads, release and volatile writes, and compare-and-set. A `double` seen inside a `byte[]` through `byteArrayViewVarHandle` has plain access only; ordered reads throw `UnsupportedOperationException`, even when aligned. A `MemorySegment` over a `long[]` gives acquire and volatile reads of a field that is aligned to its size, and refuses a misaligned `double`; a segment over a `byte[]` refuses a `double` with the aligned layout.

**Conditions:** JDK 25. Through the segment only reads were tried, not release or volatile writes, opaque access, compare-and-set or an unaligned layout. The handles of the three arrays were asked for their modes, not used in a transaction.

**Consequence:** Arrays of these three element types can back the planned store, whose transactions need an acquire read and a volatile write of each element. Do not pack fields of different types into a `byte[]` if transactions must read them. If the fields of an element must lie side by side in one heap array, a segment over a `long[]` is the only one of the ways tried that gives ordered reads, and its writes must be tested first.

**Evidence:** Small Java programs on JDK 25; two reviews, by probe number.

**Could not resolve:** nothing that blocks.

- "gives the store that the representation design plans what its transactions need": the sentence has to be read twice, since "what" comes late and "store" first looks like the thing given. Meaning clear after that. Unclear wording.
- "refuses a `double`": it does not say whether every access is refused, a plain one too, or only the ordered ones, nor with which error. I read it as every access. Could be read two ways; it matters little, since either way this form is of no use for the store.
- "at its aligned layout": a term of the Java foreign-memory API, not in the skill. I know it: the default layout, which demands 8-byte alignment.
- `boolean[]` is not named, though F-530 and F-543 treat `boolean` with the other three. Whether it was not tried or has fewer modes, the entry does not say. A gap, not a wording fault.

## F-543: narrow types on the JVM

**Established:** The JVM keeps `byte`, `short`, `char` and `boolean` narrow only in arrays, fields and descriptors. In locals, arithmetic and returns they are `int`s. `javac` writes `i2b` or `i2s` before an array store or a return where the source casts. `bastore` writes both `boolean[]` and `byte[]`. Loads from a `byte[]` or `short[]` extend the sign, loads from a `char[]` fill with zeros.

**Conditions:** Any JVM by its wording; observed on JDK 25 in the bytecode and runs of small Java programs. Not tried: whether the JVM itself requires the narrowing instruction before a store or a return.

**Consequence:** Code that keeps an unsigned 8-bit value in a `byte[]` must mask with `& 0xFF` at each load, and an unsigned 16-bit value in a `short[]` with `& 0xFFFF`; in a `char[]` no mask is needed. So the design is to store `NN16` as `char`. That is the coordinator's choice, not the curator's decision, and not built. Generated code should narrow as `javac` does, and not rely on the JVM to do it.

**Evidence:** Bytecode and runs of small Java programs on JDK 25; two reviews, by probe number.

**Could not resolve:** nothing that blocks.

- "narrow only in ... a descriptor": a descriptor holds no value, so "narrow" there means that the type keeps its own letter. The next sentence says so.
- The letters are given for `byte`, `short` and `boolean`, not for `char` (`C`), and `i2c` is missing beside `i2b` and `i2s`. A reader may wonder whether `char` differs or was only not observed. A gap, small, but `char` is the type that the conclusion rests on.
- "asks for the narrowing instruction": I read "asks for" as "requires". Clear enough.

## For all entries

- The paths (`representation-design/...`, `perf-probes/...`, `reviews/...`) do not name their root. I take it to be `explorations/`: the skill cites `explorations/perf-probes/...`. Not said in the entries.
- `2114edecbe` and `7bce26dd40` are commits, by their form. The entries don't say whether the measured code is in them or was run on top of them.
- "The representation design" is not a term of the skill's core; `SKILL.md` names only "the table of representations that P-191 and P-192 design". The path beside it settles it.
