<!-- The check of the clarity workflow's chunk "jvm", 2026-12-25: the five rewritten, three merged and two removed entries against their sources, the cold reader's answers against the source meaning, the coverage of plan.md's claims, the re-sort's rules, and what each entry adds. Run: reads, greps, the two mechanical checks, record.py apply and check on a scratch copy, javap on one compiled jar, and one small Java program on JDK 25. -->

# Check of the chunk "jvm"

Read: `proposals.md`, `clean.txt`, `proposals.apply`, `cold-read.md`, `assessment.md`, `plan.md`, `concepts.md`, `repoint.md`, `resort.md`; the ten entries at the base; and the sections that they name. C-numbers are those of `plan.md`. "EA", "MIX", "OV", "INV", "D1", "D2", "D3" as in `proposals.md`.

## In short

- No entry passes whole; the two removals, F-542 and F-535, pass.
- Fidelity: F-530 (three), F-531 (one, small), F-533 (two).
- Coverage: F-544 (one: a clause of F-541's C2).
- Rule: F-544's opening does not lead to the claim that came from F-541.
- Wording: every one of the five.
- The gravest: F-530 leaves out that an element of more than 8 bytes is flat only in the *non-atomic* one of the two null-restricted arrays, and gives another reason than the source's for "the design's own store stays needed".

## The mechanical checks

- Openings that hold `R-N`, `P-N` or `F-N`: none printed. `proposals.rewrite`, `proposals.add`, `splits/`: none, and none is needed.
- The entry lines of `proposals.apply`, `proposals.md` and `clean.txt` are equal, letter for letter.
- `record.py apply` on a scratch copy of the record: all ten changes applied; `record.py check` there: 0 failures.
- No line number, no row restated, no state word, no skill named, no entry outside the chunk written. Every section title that the entries cite stands in its report.

---

## F-530 · flat arrays of a value class (takes F-545 and F-546)

**Class fidelity 1 (also coverage: C4, and the factory of C1 and C2).** "An element of more than 8 bytes is flat only in such an array, and only where the class carries the internal annotation `@LooselyConsistentValue`; otherwise the array holds references". "Such an array" is any null-restricted one. `ValueClass` makes two sorts, and only the non-atomic one is flat above 8 bytes, also for a class that carries the annotation: MIX 3.5, on consenting classes, "The atomic arrays of every class above 8 bytes are references (`nrAtomic flat=false`)"; EA 3.3. The base said "only through its internal null-restricted non-atomic factory" and, in C4, "The null-restricted atomic array of the 16-byte class is not flat". `proposals.md` says that C4 stands in "An element of more than 8 bytes"; it does not. A worker who annotates the class and calls `newNullRestrictedAtomicArray` gets references. Wording:

> An element of more than 8 bytes is flat only where the class carries the internal annotation `@LooselyConsistentValue` and `ValueClass.newNullRestrictedNonAtomicArray` makes the array; in every other array, a null-restricted atomic one included, each element is a reference to an object on the heap.

Then "is flat at 16 bytes an element only by that consent" → "is flat, at 16 bytes an element, only there". This also answers the reader's "consent to what?".

**Class fidelity 2.** "For mixed kinds and for three `double`s the JVM's flat array has other bytes than the design's. So the design's own store of elements of several slots stays needed on JDK 28." The "So" gives a reason that the source does not give, and it lets a reader conclude that for `CC64` alone the JVM's array would do. EA 5.1, on L4b: "on JDK 28 that array exists only through internal API and only non-atomic […] So L4b's own store stays needed on JDK 28"; C6 the same: "the JVM flattens 128 bits only for a class that gives up atomicity". Wording, with the reader's block on "other bytes" (more bytes, or another arrangement?) and on "slot" and "kind" settled by D2 4.2 and D3 2.2, which say "one Java array for each field" of the planar layout:

> The JVM's flat array of `CC64` has the bytes of the layout that the design recommends, `re` and `im` side by side in one `double[]`, and ran one kernel at the same speed; a switch to one array for each field is the curator's to decide (`representation-design/02-loader-pass.md`, section 4.2). For three `double`s, or fields of different primitive types, the JVM lays an element out otherwise: as one block, rounded up to a power of two, where the design keeps one array for each primitive type. Above 8 bytes the JVM's flat array exists only through the internal API and only without atomicity. So the design's own store of elements with several fields stays needed on JDK 28.

**Class fidelity 3, small.** C8's "one boot" is gone for the kernel's time; only the `byte` loop keeps it. → "each time was measured on one boot, and the loop over the `byte` class with other work beside it".

**The rest holds:** the 7 bytes (MIX 3.1), `CC64` and `RR64` (EA 3.3, 3.4), 32 against 21 (MIX 3.3), the small classes and the 6 times (MIX 3.2, 6: 5.3 against 0.9 ms), the opening. The correction of "a plain value-class array is not flat" is right: `VB`, `VBI` and `VISB` are flat in plain arrays (MIX 3.2, 3.3). P-84 is the right entry for the Java array of the primitive type.

**Class wording:**
- "a loop over one of a `byte` class" → "a loop over a plain array of a `byte` class".
- "For the design of the stores this means: a value class in an array made without the internal API does not reach the Java array of a primitive type that P-84 asks for, and with it the JVM at best equals that array." The reader could not tell which design, nor what "with it" is. → "For the store that the representation design plans (`representation-design/03-store-and-semantics.md`) this means: an array of a value class made without the internal API is less dense than the Java array of the primitive type that P-84 asks for, and one made with the internal API at best equals it." (MIX 3.2: twice the bytes at 1, 2 and 4 bytes, references at 8; EA 3.3.)
- "one array for each kind" → "one array for each primitive type".

**Concepts the reader lacked:** "slot" and "kind", which the skill uses for other things (`TXReadSlot`; a static parameter's kind). `concepts.md` sends them to `compiler.md`; right, and the wordings above no longer need them. "The design": below.

## F-531 · value classes across calls

**Class fidelity, small.** "cost a value `CC64` about an eighth more time than the same loop over plain `double`s". That loop makes no call: it is EA's kernel (d), "the same arithmetic on `double` locals". Without this, a reader takes the eighth for the price of the fields against `double`s across the same call. The wording settles the reader's block on "three times as much" (of what?) too; 28.0 against 9.0 ms, EA 3.5:

> The step of a Mandelbrot orbit, kept out of line, took about an eighth more time with a value `CC64` than the loop written over plain `double`s, which makes no call, and about three times that loop's time with an identity `CC64`, an ordinary Java class.

**Uncertain, now settled: no change owed.** "what HotSpot does for an abstract class is read in its source". The line that the review cites (`fieldLayoutBuilder.cpp`, "Flat layouts are only for concrete value classes") is about layouts, not calls. I read the calls at `jdk-28+28`: `SignatureStream::as_value_klass` (`signature.cpp`) answers a class only where `is_value_klass()`, and `instanceKlass.cpp` makes such a class only for `is_concrete_value_class()`, which excludes an abstract one. The sentence is true.

**Class wording:**
- The reader's block: "Fortress gets this only for a value object whose class is converted […] and whose fields are primitive" leaves open whether the descriptors must change too, since the sentence before it makes the descriptor a condition. They need no change for a program's own value object: `reviews/valhalla-state-2026-12-14.md`, 5.3, `get` answers `LCC64MandelbrotStored$CC64;`; I saw the same by `javap` in the compiled `CC64MandelbrotStored.jar`, on its top-level functions. A worker decides otherwise with it. "Gets" also reads as if it worked today. →

> Fortress can gain from this only for a value object whose class is converted to a value class (F-532, the conversion) and whose fields are primitive (F-533, no gain while they are boxes); the descriptors of a program's own value object name its class already.

  and in Detail, for the review: "5.3 What a stamped class names: the concrete value class" beside section 6.
- The reader saw a conflict with F-533, where one `CC64` still reaches the heap. The two `CC64` differ in their fields. → at the first mention "a value `CC64` of two `double`s".
- "each call pays objects on the heap" → "each call allocates one or two objects".
- "so the sweeps before that allocate": the skill does not know "sweep". → "so a program's first rounds, before that, allocate".

**The rest holds:** the 0 bytes for nested, small and mixed classes (EA 3.5, `RV(int, CV)`; MIX 4), the convention switched off, the loop-carried value (EA 3.4), the limits.

**A concept the reader knew only from Java's own texts:** "identity" class; the clause above says it.

## F-533 · converting a value object whose fields are boxes

**Class fidelity 1.** "the converted program was no faster, its times within the scatter of the unconverted one". The base said it of the medians: "the p10 medians […] stay within the unconverted range". It is false of the times: EA 4.4 gives 64.5 to 133.3 ms over the converted program's eight short processes against 56.1 to 81.3, and says "one has a p10 of 133 ms". → "the converted program was no faster, the median of its times within the range of the unconverted one's".

**Class fidelity 2.** The opening, "gains nothing while its fields are boxes", states as a law what one benchmark showed; EA says "no gain is shown". The base's opening named the benchmark's result, and the general sentence was a conclusion in the body. → "**A compiled value object made a JDK 28 value class showed no gain while its fields were boxes.**"

**The rest holds:** a tenth (347.8 to 386.9 MB), the inference and the shares now marked as the unconverted program's, the lowest of ten (eight short and two long processes).

**Class wording:**
- The reader's block: "So the conversion waits for a value object with primitive fields" reads as a decision, and whose is not said. It is the probe's conclusion (EA, "For FACTS", 2: the wrong choice is "converting value objects before C6 has made their fields primitive"). → "So a conversion is worth measuring again only once the code generator stores a value object's fields as primitives."
- "its lowest allocation a sweep" → "its lowest allocation for one pass over the grid".
- "it takes 24 bytes against the 16 of the identity object": the reader expects a value object to be no larger. → "it takes 24 bytes, its null marker included, against the 16 of the ordinary object" (EA 5.3, "because of the null marker (measured)").
- "from recordings" → "from JFR recordings".

## F-544 · access modes of array elements (takes F-541)

**Class rule: the opening.** F-541's main claim came in, that a heap `MemorySegment` over a `long[]` gives the reads. The new opening names the `byte[]` view alone. Its reader is the one who times "the whole-element store a `long[]` segment" (`00-rungs.md`, L4b), and he searches for `MemorySegment`, which F-541's opening held and no opening of FACTS will hold. One claim still covers all, since the probes read the segment through a `VarHandle` too (OV, R2):

> **On JDK 25 a `VarHandle` gives acquire and volatile reads of the elements of a `byte[]`, `short[]` or `char[]`, and of a `MemorySegment` over a `long[]`, but not of a `byte[]` viewed as `double`s.**

**Class coverage: F-541's C2.** "the segment over a `long[]` refuses a misaligned access" has gone; `proposals.md` says that C2 stands in its sentences. It decides how a worker places the fields: an element packed to 13 bytes is refused (OV, P3: a `double` at offset 13), one padded to 16 is not (OV 3.2). → "over a `long[]` gives volatile and acquire reads of a field at a place aligned to its size, and refuses a `double` at any other place; over a `byte[]` …".

**Class wording:**
- The reader's block: "keeps an element of mixed kinds whole on the heap and still reads it so" can say that the element is read in one piece, which nothing shows: "None of the three layouts gives that by one JVM access for an element over 64 bits" (OV 3.3). → "So of the ways tried to keep the fields of one element side by side in one array on the heap, where the fields have different types, only a segment over a `long[]` gives an acquire or volatile read of each field."
- "gives the store of the design the accesses that its transactions need": which, and whose? D3 3.2: "at least an acquire read each", "each slot […] with a volatile store". → "gives the store that the representation design plans what its transactions need, an acquire read and a volatile write of each element (`representation-design/03-store-and-semantics.md`, section 3.2)".

**The rest holds.** "Plain access only" for the view is broader than the reads that P3 and R2 tried. I settled it with a small program on this JDK 25: `isAccessModeSupported` of the `byte[]` view for `double` answers yes to `GET` and `SET` alone. The limits are true of the two reports.

The cut of C3's second half is right: D1 2.1 says "**The reading belongs to the kind.**" since `3fa93f7391` of 2026-12-22.

"Probe Q6", "P3", "R2" slowed the reader, who took them for tasks, positions or rows. They are the reports' own labels, and lead to the place: no failure.

## F-543 · small values in JVM bytecode (takes the extension from F-544)

**Fidelity: pass.** The letters and the `int` instructions (OV, R1), `bastore`, the loads and the masks (INV 2.1, Q6: 200 reads as -56), `NN16` as `char`, "These two choices are the coordinator's" (D1 2.1). The cut of C3 is right: by D1 2.1 `Z` travels as its own letter, and B, N, S and C travel as `I`. The narrowing is now `javac`'s, as P2 and R1 show it.

**Class wording:**
- "before it stores or returns it" does not say where it stores, and the limit names the return alone; a worker on the code generator asks for the array store first. P2 is an array store: `b[i] = (byte)(b[i] + 1)`. → "before it stores it in an array or returns it", and "Limits: whether the JVM itself asks for the narrowing instruction, before an array store or a return, was not tried."
- "For this the design stores `NN16` as `char`" reads as if the code did it. → "For this reason the representation design is to store `NN16` as `char`, the coordinator's choice (…)".

**No change:** the letter of `char` and `i2c` were not among the probes; the reader knows both from the JVM.

## F-542, removed: pass

No decision found: no type of the library or the specification is a 16-bit float; whether one is built in is the curator's, and PLAN names "the value-types overview's decision 8" for it, which with OV 2.8 and receipt P2 holds every claim, the trial that ran 40 times slower beside them. A program's `BF16` computes through `RR32` in any case. No live file cites the entry or its claims by their words.

## F-535, removed: pass

No decision found: the entry's point is that no raise of the class-file version is needed, and every class is now written at 69 (F-521, P-199). Who weighs dispatch later goes by review-queue item 688 to the dossier's section 4, where 4.3 holds the probe with its limits and 4.4 the route (R4) beside the others. The one live citation, `sources.md:2307`, is in `repoint.md`.

---

## Coverage

| Entry | Claims | Where they stand |
|---|---|---|
| F-530 | C1 to C10 | as `proposals.md` says, but C4 (the atomic null-restricted array) and half of C8 (one boot), above |
| F-545 | C1 to C6 | in F-530, as said |
| F-546 | C1 to C6 | in F-530, as said; that the null-restricted array ran as fast is held by "at best equals" |
| F-531 | C1 to C10 | as said |
| F-533 | C1 to C7 | as said; C2's medians, above |
| F-544 | C1 to C6 | as said; the extension in F-543 with its probe and section |
| F-541 | C1 to C6 | in F-544, but C2's refusal at a misaligned place, above |
| F-543 | C1 to C6 | as said; C3 overtaken, confirmed in D1 |
| F-542, F-535 | all | removed, above |

"A property of the JVM, not of the tree" changes no decision in any of the ten: right to cut.

**`repoint.md`: pass.** I checked its four lines and the three that keep their numbers at their places today. A search of every tracked file finds no other live citation of the ten. No entry outside the chunk points to one.

## What each entry adds

Characters of the whole line, old and new.

| Entry | Old | New | Sentences added, by the test |
|---|---|---|---|
| F-530 | 2,124 (with F-545, F-546: 3,948) | 2,671 | the null marker's byte and "at most 7": keep, else a class of 8 bytes is taken for flat. What null-restricted means: keeps. Whose the layout is: keeps, the mark of a choice |
| F-531 | 1,369 | 1,727 | classes that hold a `CC64`, and of small or mixed fields (MIX 4): keep, they bear the opening. What "concrete" asks: keeps, whether numbers gain from the JVM |
| F-533 | 1,175 | 1,119 | why the lowest was compared: keeps. F-532's pointer: keeps |
| F-544 | 882 (with F-541: 1,634) | 1,337 | the limits on what was tried: keep |
| F-543 | 800 | 1,371 | the loads and masks came from F-544. `NN16` as `char`: keeps, which load a worker writes; whose the choice is stands beside it. The limit: keeps |
| F-542 | 650 | 0 | |
| F-535 | 1,234 | 0 | |
| sum | 10,810 | 8,225 | |

No added sentence fails the test. The wordings above add one claim, that the descriptors of a program's own value object name its class already.

## Concepts

`concepts.md` names the right terms and homes. Two to add:
- **the representation design** (`explorations/representation-design/`, documents 00 to 05), its store and its layouts, planned and not yet built: the reader met "the design" in three entries and could not tell which, or whether it is in the tree. Home: `fortress-repo`, `references/compiler.md`, at its bullet on the array of `RR64`, which names P-84, P-85, P-190 to P-192 and P-196 and not the folder.
- **a path in a record entry starts from `explorations/`** where it names no other root: the reader had to assume it. Home: the `fortress-repo` core, where it says how to read the record.

"Sweep" and "identity class" need no home: the wordings above say them.
