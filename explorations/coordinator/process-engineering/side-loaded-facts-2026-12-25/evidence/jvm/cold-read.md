# Cold read: F-530, F-531, F-533, F-544, F-543

Read with: `CLAUDE.md`, the `fortress-repo` core, and look-ups in its `references/` (without `revival-changes.md` and `sources.md`). Nothing else. In the order of the file.

"Blocks" marks a point that changes what I would do or conclude. "Slows" marks one that I resolved by rereading or guessing.

## F-530 (flat arrays of a value class)

**Established:** On an early-access build of JDK 28, an array of a value class holds the fields in place ("flat") only for small elements. In an ordinary array the element, with its one-byte null marker, may take at most 8 bytes, so the fields at most 7. If the array is made null-restricted, through the JDK's internal class `ValueClass`, the marker goes and the fields may take 8. More than 8 bytes is flat only if the array is null-restricted and the class also carries the internal annotation `@LooselyConsistentValue`, that is, accepts that an element is not read or written in one piece. In all other cases the array holds references to heap objects. The JVM rounds the size of a flat element up to a power of two. By example:

- two `double`s (`CC64`): 16 bytes, with the annotation and a null-restricted array; else a reference and a 32-byte object;
- one `double` (`RR64`): 8 bytes, null-restricted only;
- `(double, double, int, boolean)`: 32 bytes, against 21 in separate arrays;
- one `byte`, `short`, `char` or `boolean`: as dense as the primitive array only null-restricted; in a plain array twice the bytes, and for a `byte` class a loop about 6 times as slow as over a `byte[]`.

**Conditions:** JDK 28 EA, Java classes and not Fortress's compiled ones. The 6-times figure comes from one boot with other work on the machine, so it is a rough size.

**Consequence:** Do not expect to replace the planned array stores by JVM arrays of value classes. Without the internal API such an array is worse than the primitive array that P-84 asks for, and with it no better. So for elements with several fields the project still writes its own store. For `CC64` the design recommends one `double[]` with the two parts side by side. Whether to use one array for each part instead is for the curator, so a worker does not change it.

**Evidence:** The layouts as the JVM prints them, bytes allocated and times, measured at two commits; the 8-byte limit and the rounding also read in HotSpot's source; two reports under `perf-probes/`.

**Could not resolve:**

- **Blocks: "other bytes than the design's"** (mixed kinds, three `double`s). Two readings: more bytes, or another arrangement of the bytes. For three `double`s I can compute 32 against 24. For mixed kinds the entry does not say what the design's layout is, though the conclusion ("So the design's own store ... stays needed") rests on it. Wording.
- **Blocks: "slot".** Used in "one array for each slot" and "elements of several slots", never explained. I take it as one primitive field of a value. But the skill's only "slot" is the transaction's `TXReadSlot` / `TXWriteSlot`, which stands for an element of an array. With that sense, "one array for each slot" is nonsense. A project term that the skill lacks.
- **Slows: "kind"**, in "one array for each kind", "mixed kinds". I take it as a primitive type (`double`, `int`, `boolean`). In the skill "kind" is what a static parameter has (type, size, `bool`, `opr`). "One array for each kind" and "one array for each slot" stand near each other and look like the same thing; I had to work out that `(double, double, int, boolean)` gives three arrays by the first and four by the second. A project term.
- **Slows: "the design", "the design of the stores", "the design's own store".** Nothing says which design. The path `representation-design/` hints at it, and the skill only says that P-191 and P-192 design a table of representations and that `RR64[n]` is to be a `double[]`. That the store is not yet in the code I know from the skill, not from the entry. A reader could look for it in the tree. Wording.
- **Slows: "does not reach the Java array of a primitive type that P-84 asks for, and with it the JVM at best equals that array".** "With it" can be the internal API or P-84's array; I take the API. "Reach" I take as "is as dense and as fast as". Wording.
- **Slows: "a loop over one of a `byte` class".** "One" is the plain array of the clause before; I first read "one byte". Wording.
- **Slows: "only by that consent".** Consent to what is named only in the title ("gives up atomicity"), and the annotation is not said to be that consent. What the loss of atomicity means here (a torn element under parallel writes) is not said, and "atomic" is also a Fortress construct. Wording; the JVM concept I know.
- **Slows: "ran one kernel at the same speed".** Which kernel is not said. Not needed to follow the rest.
- **Slows: why the object of two `double`s has 32 bytes.** F-533 gives other sizes for a `CC64` (24 and 16), because its fields are references there. This entry does not say that its `CC64` holds two primitive `double`s in contrast to today's compiled one. Limits says "Java classes, not Fortress's", which is enough once one has read F-533.

## F-531 (value classes across calls)

**Established:** On JDK 28 EA, HotSpot's optimizing compiler C2 passes a value-class argument or result as its separate fields when it calls a method that it did not inline. So such calls allocate no object, also for nested value classes and for classes with narrow or mixed fields. This holds only if the method's descriptor names the value class itself. It does not hold through an abstract superclass. In a Mandelbrot step kept out of line, the value `CC64` cost about an eighth more time than plain `double`s, and an ordinary class with identity about three times as much. An identity object carried round a loop allocates one object a step even when all is inlined; a value object none.

**Conditions:** Only code that C2 has compiled; before that there is allocation. Java kernels, not Fortress. The times are from one boot. The convention's two flags have to be on.

**Consequence:** Fortress could get this for a value object if its class is made a value class (F-532), its fields are primitives and not boxes (F-533), and the descriptors name the concrete class. Today's descriptors for numbers name the payload class, such as `FRR64`, so numbers do not get it. A worker who writes descriptors for value objects names the concrete class.

**Evidence:** Bytes and times measured at one commit, bytes for the narrow, mixed and nested classes at another, with inlining prevented by a compiler option. The part on the abstract class is only read in HotSpot's source, and not run.

**Could not resolve:**

- **Blocks: "about three times as much".** Three times the time of the plain `double` loop, or three times the extra eighth, or three times the value `CC64`? I take the first. Wording.
- **Blocks: "Fortress gets this only for a value object whose class is converted ... and whose fields are primitive".** The sentence before gives a third condition (the descriptor names the concrete class), and "only" lists two. I cannot tell whether the descriptors of a program's own value object such as `CC64` already name its own class, so whether the descriptors have to be changed too. "Gets" also reads as if it works today; I take it as a possibility, since the skill says that a value object's fields are neither inlined nor unboxed. Wording.
- **Slows: conflict with F-533.** Here a value `CC64` allocates nothing across a call and none in a loop. In F-533 one `CC64` still reaches the heap in each orbit step after the conversion. Neither entry says why. I guess that the generated code stores it or passes it through an abstract type.
- **Slows: "the sweeps before that".** "Sweep" is not explained here or in the skill. I take it as one timed run of the whole benchmark loop. "Orbit" I know as the iteration of one point. A term of the measurement.
- **Slows: "the two flags of this calling convention".** Not named, so I could not check or set them without the report.
- **Slows: "an identity `CC64`".** The same class compiled as an ordinary class. A Valhalla term that the skill lacks; I know it from Java.

## F-533 (converting a value object whose fields are boxes)

**Established:** Turning a Fortress value object's compiled class into a JDK 28 value class brings nothing as long as its fields are references to number objects such as `FRR64`. On the one benchmark tried, the converted program was no faster, and its lowest allocation for each sweep was about a tenth higher. The inferred reason: one `CC64` still goes to the heap in each step, and as a value object it takes 24 bytes, not 16. The boxes of `RR64`, `Boolean` and `ZZ32`, which make up about three quarters of the allocation, stay.

**Conditions:** One benchmark, one boot, one thread, JDK 28 EA. Allocation varies between processes, so the lowest of ten was compared. That the `CC64` reaches the heap is an inference.

**Consequence:** Do not do the conversion now. First the fields of value objects have to become primitives (unboxed); then try again.

**Evidence:** Times and allocation from `perf-probes/valhalla-ea/e2/run-e2.sh` at one commit; the shares of the boxes from recordings of the unconverted program.

**Could not resolve:**

- **Blocks: "So the conversion waits for a value object with primitive fields."** Is this a decision, and whose, or the writer's conclusion? No `P-` number stands there. I also cannot tell whether it waits for the code generator to store primitive fields in general, or only for some value object that has them. Wording.
- **Slows: 24 bytes as a value against 16 with identity.** Surprising, and not explained: a reader expects a value object to be no bigger. An unknown property of the JVM, not in the skill.
- **Slows: "its lowest allocation a sweep".** "Sweep" as in F-531. "The lowest of ten" is ten processes; I inferred that from the sentence.
- **Slows: `CC64MandelbrotStoredBench`.** No path, and "Stored" is not explained. I can find it by name.
- **Slows: "recordings".** Of what kind (a flight recording?) is not said.

## F-544 (`VarHandle` access modes by array type)

**Established:** On JDK 25, a `VarHandle` from `MethodHandles.arrayElementVarHandle` on a `byte[]`, `short[]` or `char[]` supports opaque, acquire and volatile reads, release and volatile writes, and compare-and-set, each for an element of the array's own type. If a `byte[]` is viewed as `double`s through `byteArrayViewVarHandle`, only plain reads and writes work; the others throw `UnsupportedOperationException`, also when aligned. A heap `MemorySegment` over a `long[]` gives aligned volatile and acquire reads. One over a `byte[]` refuses a `double` at its aligned layout.

**Conditions:** JDK 25. Through the segment, only the reads were tried: not writes, opaque access, compare-and-set or unaligned layouts. For the three narrow arrays the handles were only asked which modes they support, and not used in a transaction.

**Consequence:** The store for 8- and 16-bit elements can be a `byte[]`, `short[]` or `char[]` and still work with transactions. A `byte[]` with `double`s written into it cannot. To hold an element with fields of several primitive types in one array on the heap, and still have ordered reads, use a `long[]` through a `MemorySegment`, after trying the writes and the compare-and-set that it needs.

**Evidence:** Small Java programs run on JDK 25, in the "Receipts" of two reviews.

**Could not resolve:**

- **Blocks: "keeps an element of mixed kinds whole on the heap and still reads it so".** "Whole" can mean that its fields lie together in one array, or that it is read in one piece. I take the first, with each field read by its own volatile or acquire read. In the second reading the element would be safe from tearing, which the entry does not show. "So" I take as "with acquire or volatile reads". Wording.
- **Slows: "the accesses that its transactions need".** Which of the listed ones a transaction needs is not said, and no source is named. The entry's limits say that no transaction was run, so the "So" is an inference that does not call itself one. Wording.
- **Slows: "the store of the design"**, "mixed kinds": as in F-530, the design is not named, and here not even a path to it is given.
- **Slows: "probe Q6", "probes P3 and R2".** Here a probe is a small test program in a review's appendix. In the skill it is a task that builds a change and does not land it. "P3" and "R2" also look like a position P-3 and a ledger row R-2.

## F-543 (narrow types in the JVM)

**Established:** The JVM keeps a `byte`, `short`, `char` or `boolean` at its own width only in an array, a field and a descriptor. In a local variable, in arithmetic and at a return it is an `int`. `javac` emits `i2b` or `i2s` to cut a result to width before it stores or returns it. `bastore` writes both `boolean[]` and `byte[]`. A load widens to `int`: with the sign for `byte[]` and `short[]`, with zeros for `char[]`. So 200 in a `byte[]` comes back as -56.

**Conditions:** Observed on JDK 25 in what `javac` emits and in runs. It was not tried whether the JVM demands the narrowing before a return.

**Consequence:** Generated code that loads an unsigned value must mask it: `& 0xFF` for `NN8` in a `byte[]`, `& 0xFFFF` for a 16-bit one in a `short[]`. A `char[]` needs no mask, which is why the design stores `NN16` as `char`. That was the coordinating session's choice and not the curator's, so it is open to change with reasons. Emit the narrowing before a store or return, as `javac` does, since nobody knows whether one may leave it out.

**Evidence:** The bytecode of small Java programs and their runs on JDK 25; two reviews.

**Could not resolve:**

- **Slows: whether the narrowing before an array store is needed.** "`javac` narrows a result by `i2b` or `i2s` before it stores or returns it" does not say stores where: a local, a field or an array. The 200 that reads back as -56 suggests that `bastore` itself cuts to 8 bits. The limit speaks only of the return. A code-generator worker would ask this first. Wording.
- **Slows: `char` left out.** The descriptor letters and the narrowing instructions are given for `byte`, `short` and `boolean`, or `byte` and `short`, but not for `char` (`C`, `i2c`), although the entry's conclusion is about `char`. I know both from the JVM; from the entry alone I would wonder whether `char` differs.
- **Slows: "the design stores `NN16` as `char`".** Reads as if the code does it. From the skill I know that the array store of the design is not built, and that the compiled number natives pass `NN16` as `int`. That it is a plan has to be inferred from the path `representation-design/`. "For this" I take as "for this reason".

## Across the entries

- "The design", "store", "slot", "kind" and "sweep" are used as known terms in several entries, and neither the skill nor the entries define them.
- The paths (`perf-probes/...`, `reviews/...`, `representation-design/...`) leave out `explorations/`. The skill's own examples write it, so I assume that it is the root. The skill does not say so.
- The JVM terms (value class, flat, null-restricted, null marker, C2, inlining, descriptor, `VarHandle` modes, `MemorySegment`) I knew from training. The skill explains none of them, but a worker who knows Java's recent work can follow. "EA" is early access.
