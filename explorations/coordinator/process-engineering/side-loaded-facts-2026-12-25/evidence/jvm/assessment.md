<!-- The assessor's settlements for the re-sort's chunk "jvm" (10 entries of FACTS: what the JVM and the JDK do with value classes and small elements), by resort.md, "The assessor's part": for each entry, each point settled by a bounded read with its source, each check that fails with its quoted passage, each place where the plan and the rules differ, and what the writer needs for the opening, the moves and the removals. Written 2026-12-25 against main's working tree at `5ec4d17b9b`; nothing run but greps, counts and reads of the reports, the design documents and the record. -->

# Assessment: chunk "jvm"

`remains.md`, the map's section 8 and the checks of 2026-11-24 were made before these entries, as `plan.md` says, so nothing there names one. Paths are under `explorations/` unless they start with `.claude/`. "EA" is `perf-probes/valhalla-ea/REPORT.md`, "MIX" is `perf-probes/valhalla-mixed/REPORT.md`, "OV" is `reviews/value-types-overview-2026-12-17.md`, "INV" is `reviews/specified-types-inventory-2026-12-17.md`, "D1", "D2", "D3" are the documents 01, 02 and 03 of `representation-design/`.

## Summary

| Entry | Scope | Present meaning | Evidence | Comprehension | Ownership | Consistency | Disposition |
|---|---|---|---|---|---|---|---|
| F-530 | fail | fail | pass | fail | fail | fail | reorganize: takes F-545 and F-546 |
| F-545 | fail | pass | pass | pass | fail | pass | reorganize: merged into F-530 |
| F-546 | pass | pass | fail (a wrong pointer) | fail | fail | fail (with F-530's opening) | reorganize: merged into F-530 |
| F-531 | fail | fail | fail (section 3.4 not named) | fail | pass | pass | reword |
| F-533 | pass | fail | fail (an inference stated as seen) | fail | pass | pass | reword |
| F-544 | pass | pass | pass | pass | fail | fail (with D1 today) | reorganize: takes F-541, gives C2 and half of C1 to F-543 |
| F-541 | fail | pass | pass | pass | fail | pass | reorganize: merged into F-544 |
| F-543 | fail | fail | pass | fail | pass | fail (with D1 today) | reorganize: takes the extension from F-544 |
| F-542 | fail | fail | pass | pass | pass | pass | reorganize: removed |
| F-535 | pass | fail | pass | pass | pass | pass | reorganize: removed |

Counts: keep 0, reword 2, reorganize 8, investigate 0. All ten go to rewrite. No question needs a run or the curator to settle a claim; review-queue item 724's question, whether facts of the JVM or the JDK alone belong in FACTS, stays his and removes nothing here.

The three findings that matter most:

1. **F-544's C3 and F-543's C3 state a design that was changed on 2026-12-22** (`3fa93f7391`): the reading of a slot now belongs to its kind, not to the type's row, and an 8- or 16-bit value travels as an `int`, so its kind is not of the same sort as `Z`. A worker of the table's rung who acts on either entry builds against D1.
2. **F-530's opening says "a plain value-class array is not flat"**, which is false for a class of 7 bytes or less, as F-546 and MIX show.
3. **F-533 states as seen that the converted `CC64` escapes once a step**; the report infers it, from a recording of the unconverted program.

## For every entry

- **"A property of the JVM, not of the tree"** (F-530 C7, F-531 C7's first half, F-544 C4, F-541 C4, F-543 C4, F-542 C4, F-535 C5): it changes no decision and prevents no misreading, since each opening names the JVM or the JDK. Remove it everywhere.
- **The build and the machine:** `28-ea+28-2339`, `--enable-preview`, `25.0.5.1`, the processor, the boot, the load, `nproc`, G1's flags stand in EA section 2, MIX section 2, OV "Receipts" and INV "Receipts". The entry keeps "JDK 28 EA" or "JDK 25" and "one boot" where it limits a time. The commit of a measurement stays: `2114edecbe` (F-530, F-531, F-533), `7bce26dd40` (F-545, F-546).
- **"machine as F-530"** (F-531 C9, F-533 C6) points at a line that F-530 loses. Cut it in both. No entry outside the chunk uses that pointer: F-534 names its machine itself.
- **Who cites the chunk in FACTS, POSITIONS and the ledger:** only entries of the chunk (F-530 from F-531, F-533, F-545; F-545 from F-546). No row names an entry of the chunk. So `repoint.md` has no part `## FACTS and POSITIONS, for the applier`, and the chunk rewrites and adds no row.
- **Rungs by name** ("rung L4b", "rung C6"): an entry holds no item of a plan. Say what the thing waits for, and point to the design document, not to `00-rungs.md`.

## F-530: reorganize, takes F-545 and F-546

Failing checks:

- **Scope:** "a plain value-class array is not flat". False as stated. A plain array is flat where the payload and its null-marker byte fit in 8 bytes, so for a payload of at most 7 bytes: MIX 3.1 (the nullable atomic layout), 3.2 (`VB` plain: `flat=true`, 2.00 bytes an element) and 3.3 (`VISB`, 7 bytes: `flat=true`). True only of the two classes that EA measured, `CC64`'s and `RR64`'s shape.
- **Present meaning:** "rung L4b's own multi-slot store stays needed on JDK 28", and C9's machine line.
- **Comprehension:** the opening holds three claims in 313 characters. "cap 256", "p10 median of 9.1 against 9.0 ms (planar `double[n]` pair 8.9)" and "`NULL_FREE_NON_ATOMIC_FLAT`" ask for the report.
- **Ownership:** three entries hold one subject, when an array of a value class is flat and how large its element is.
- **Consistency:** its opening against F-546's "a plain array of it takes twice the bytes, a null-marker byte an element", which is a flat plain array.

Settled, with the source:

- C1's rest is right: `CC64`'s shape is flat only from the internal null-restricted non-atomic factory (EA 3.3, layouts (a) to (c)), 16 bytes an element, `re` at +0 and `im` at +8, the bytes of `double[2n]` exactly and the same time within the scatter (EA 3.4).
- C3, C4 and C5 are right (EA 3.3). C5's one-`double` class is flat from the null-restricted atomic factory too, since one field is naturally atomic.
- C6, "the JVM flattens 128 bits only for a class that gives up atomicity": right (EA 3.3, 5.1; MIX 3.1). "So P-84's `double[]` store stands" says too much: a property of the JVM decides nothing about the curator's P-84. What the source gives is "at best the JVM equals the `double[]` that P-84 asks for, and only through internal API".
- **"the design's interleaved layout" is a choice, stated as a property.** D2 section 4.2 recommends it "for the coordinator to confirm", and says that a later switch to the planar layout "goes to the curator". Mark it in a few words with that pointer. `00-rungs.md`, L4b, still measures the layouts against each other.
- "P-196's `byte[]` store" (from F-546 C3): P-196 gives the kinds `byte` and `short`; that a number type's array is a Java array of its primitive type is P-84's. Cite P-84 for the array.

What the merged entry holds, by the plan's numbers:

- The rule first, since each case follows from it: in an array, the atomic flat layouts stop at 8 bytes, the null marker of a plain array counted. A larger element is flat only non-atomic: the class consents by the JDK's internal annotation, and the array comes from the internal null-restricted factory (F-530 C4, C6; F-545 C1). The element is the layout rounded up to a power of two (F-545 C1).
- What it gives: `CC64`'s shape as above (F-530 C1, C2's layout); a class of one `double` holds references in a plain array and equals `double[]` at best (C5); a plain array of either is references to heap buffers (C3), one size enough, a 32-byte buffer for each stored `CC64`; `(double, double, int, boolean)` takes 32 bytes against 21 with one array for each kind (F-545 C2); a one-field `byte`, `short`, `char` or `boolean` class is as dense as its primitive array only null-restricted, and a plain array takes twice the bytes and was about 6 times slower in a loop (F-546 C1, C2: 5.3 against 0.9 ms, MIX 6).
- What it means: the JVM's flat array has the bytes of the design's store for `CC64` and not for a mixed or three-`double` type (F-545 C3). `00-rungs.md`, L4b, cites F-545 for this, so it stays, in words that the citation finds. The design's own store of an element of several slots (D3 sections 2.2 and 2.3) stays needed on JDK 28 (C6). A value class in a public array does not reach the `byte[]` or `double[]` that P-84 asks for (C5, F-546 C3).
- Limits: Java classes, not Fortress's; EA's time from one kernel, MIX's loop on one boot with other work beside it.
- Evidence: the layouts printed by the JVM and the bytes allocated, at `2114edecbe` and `7bce26dd40`; the rounding also read in HotSpot's source, `flatArrayKlass.cpp`, without its line. Detail: EA "3.3 Layouts, as the JVM prints them and reports them" and "3.4 Allocation and time"; MIX "3.1 The layouts, and when each exists", "3.2 Sub-word fields alone", "3.3 Sub-word fields beside wider ones, and mixed kinds", "3.5 Element size: always a power of two" and "6. A loop over one field". MIX 3.1 is new to the entry's sources, and it is where the 8-byte rule is stated.

To the report alone: C2's factory name with its `--add-exports`, the allocation in bytes, the times; C8's processes; C9. Say "through the JDK's internal API" and give `ValueClass` or `@LooselyConsistentValue` as the one word to search for.

**Opening.** One claim covers every case: the 8-byte limit and its exception. For example: "On JDK 28 EA the JVM lays an array of a value class out flat only up to 8 bytes an element, unless the class gives up atomicity through the JDK's internal API." It holds by the sources above. Do not open with `CC64` or with one factory.

**Not owed, and not to be added:** MIX's facts 3 to 6 (tearing, calls, fields, the stride loop) went into no entry. D3 section 5.3 and review-queue item 716 cite MIX for the first directly. "Gives up atomicity" says enough here.

## F-545: reorganize, merged into F-530

- **Scope:** "a flat layout over 8 bytes exists only non-atomic, by the class's consent through the internal `@LooselyConsistentValue`, in the internal null-restricted array". True of an array's element only. As a field of another value class, a value is flat at any size without consent (MIX 3.6). The merged sentence says "in an array".
- **Ownership:** F-530's subject.
- A line number to cut: "`flatArrayKlass.cpp:157`".
- C2: 21 against 32 bytes is right (MIX 3.3); "a plain array of it holds references" is right (`VDDIZ` plain: `flat=false`). C3 is right, for three `double`s too (24 bytes to 32, MIX 3.5).
- C4's "compact headers on": the report's (MIX 2).

## F-546: reorganize, merged into F-530

- **Evidence:** "P-196's `byte[]` store": see F-530 above, P-84 for the array.
- **Comprehension:** "the probe's `ML` layouts and its `Loop` kernels `pB`, `nrB` and `kB`" names programs that only the report explains. "Limits: as F-545's" points to an entry that goes.
- **Ownership:** F-530's subject. **Consistency:** F-530's opening, above.
- C1 is right (MIX 3.2), and "a null-marker byte an element" needs "rounded up": a `short` class takes 4 bytes in a plain array, not 3.

## F-531: reword

Failing checks:

- **Scope:** "C2 passes and returns a concrete value class as its fields". The cited section shows it for `CC64` and a pair of an `int` and a `CC64`. The wider claim has support that the entry does not name: MIX "4. Across a call that is not inlined", classes of `byte`, `short`, `boolean` and mixed fields and one with value fields, 0 bytes a call, one process a kernel. Name that section. Do not narrow the opening.
- **Present meaning:** C4's five times.
- **Evidence:** C5 and C6 are not in the section that Detail names. Both are in EA "3.4 Allocation and time" ("During warm-up the value forms do allocate"; the arithmetic of layout (a)). Add it.
- **Comprehension:** "the orbit kept out of line (131,072 calls a sweep) or one orbit step (3,610,246 calls)" and "72.65535" ask for the report and for F-532.

Settled:

- C1 to C4 are right (EA 3.5). "Concrete" is a condition that Fortress meets only in part, so it stays: the descriptor must name the value class itself. The payload classes' descriptors name the abstract class, as `FRR64` (`reviews/valhalla-state-2026-12-14.md`, its table at rungs C2a and C10; read there in HotSpot's source).
- C3: "64 bytes a call, an argument buffer and a result buffer" is this kernel's figure; MIX 4 saw one buffer a call. Say that without the convention each call pays heap buffers.
- C4, one size: a step out of line costs a value `CC64` about an eighth more than the scalar kernel, and an identity `CC64` about three times as much (EA 3.5). This is what shows that the JVM would do the carrier's work.
- C6 is about a loop, not a call. It stays, by the plan, as the contrast: an identity `CC64` carried round a loop allocates one object a step even where everything is inlined, and a value `CC64` none. "The loop-carried `z` escapes ... at the loop's phi" is inferred in the report; do not state the cause. It agrees with F-11, by which one box stays for each assignment to a mutable variable in a compiled loop; so one clause is enough.
- C7 stays, in words that last: Fortress gets this only where a value object's class is converted (F-532, the conversion) and its fields are primitive (F-533, no gain while they are boxes).

**Opening.** The first half alone: "On JDK 28 EA, C2 passes and returns a concrete value class as its fields across a call that it does not inline." The 0 bytes and the cause go to the body.

## F-533: reword

Failing checks:

- **Present meaning:** "converting value objects gains nothing before rung C6 makes their fields primitive".
- **Evidence:** "The orbit's `CC64` still escapes once a step", with the limit "the escape's cause inferred from JFR's shares". EA 4.4 infers the one object a step itself ("about one 16-byte `CC64` per orbit step (inferred)"), and the recordings are of the unconverted program (`j28np`, `j28`). The three quarters for the `RR64`, `Boolean` and `ZZ32` boxes are the unconverted program's shares too. Say both.
- **Comprehension:** "383.0 with `LoadableDescriptors` in the component class" and "within the unconverted range" ask for the report. The opening holds a condition, two claims and a size.

Settled: the numbers are right (EA 4.4): 347.8 to 386.9 MB is 11 %, to 383.0 is 10 %. Keep one size, about a tenth more at the lowest, and "no faster, within the scatter of the unconverted runs". The buffer of 24 bytes against the object's 16 is right (EA 4.3, 4.4) and explains the rise, by inference; it stays. C2's variant with `LoadableDescriptors` changes no decision: to the report.

**Opening.** C4 is the claim, so it goes there and leaves the body. For example: "Making a compiled value object a JDK 28 value class gains nothing while its fields are boxes." The body then names the program, `CC64MandelbrotStoredBench`, whose `CC64` holds two `FRR64`. How the conversion is done is F-532's, which no chunk of this run writes; a pointer to it, where the writer finds that a reader needs one.

## F-544: reorganize, takes F-541, gives to F-543

Failing checks:

- **Consistency:** "the unsigned reading belongs to the type's row of the representation table, not to its storage kind". Contradicted since 2026-12-22 by D1 section 2.1: "**The reading belongs to the kind.** `ZZ8` and `NN8` share a `byte` and differ in the load", with the reason that a mask in `NN8`'s row alone would be lost in `value object Byte(b: NN8)`, and "These two choices are the coordinator's". The change is `reviews/representation-design-types-2026-12-22.md`, 4.1, item 2, and its section 7. INV section 3, item 2, from which C3 was written, is what it replaced. Cut this half. Do not write its opposite here: D1 holds it, and the claim is of the design, not of the JDK.
- **Ownership:** two subjects, the access modes and the extension of a small load.

Settled:

- C1's first half is right: INV, Q6, `isAccessModeSupported` for `getOpaque`, `getAcquire`, `getVolatile`, `setRelease`, `setVolatile` and `compareAndSet` on the three array types. It was asked of the handle and not run in a transaction: "reported as supported".
- C3's first half stays: such an array gives the store's transactions what they need. D3 section 3.2, "The read", cites F-544 for it.
- What F-544 has after the move: the element handles at the array's own type (its own), and the wider view and the segment (F-541).

**Opening.** It must cover both, and name `VarHandle`, the word that a search uses. The shared claim is that the access modes depend on the type at which a heap array is reached. For example: "On JDK 25 a `VarHandle` gives acquire and volatile access to the elements of a `byte[]`, `short[]` or `char[]` at their own type, but not to a `byte[]` viewed as a wider type." Compare-and-set and opaque go to the body, since for a segment neither was tried.

## F-541: reorganize, merged into F-544

- **Scope:** "over a `byte[]` it refuses an 8-byte access". Seen with the layout `ValueLayout.JAVA_DOUBLE`, which asks for 8-byte alignment (OV, P3: "incompatible with alignment constraint 8"). An unaligned layout was not tried. Say "at its aligned layout".
- **Scope, the segment over a `long[]`:** seen are `getVolatile` of a `double` and `getAcquire` of an `int` (P3, R2). A release or volatile write, opaque access and compare-and-set were not tried. "gives aligned volatile and acquire access" becomes "reads".
- **Ownership:** F-544's subject.
- C3 stays with its limit: a store that keeps a mixed element whole on the heap and needs such reads is a `long[]` segment. `00-rungs.md`, L4b, already times that store beside the design's, by OV's decision 3 (b), so the sentence says what the JDK allows and no plan. The design keeps one array for each kind (D3 section 2.2).
- C2's `UnsupportedOperationException` in a few words.

## F-543: reorganize, takes the extension from F-544

Failing checks:

- **Consistency:** "So a `byte` or `short` kind is an addition to the representation table's kinds of the same sort as its `Z`, not a second letter on every slot." Contradicted by D1 section 2.1 today: D, F, J, I and Z travel as their own letter, while the kinds B, N, S and C travel as `I` and are stored as `byte`, `short` or `char`; "An 8- or 16-bit value travels as the `int` of its value"; and C1 of `00-rungs.md` gives each kind "the form in which it travels and the form in which it is stored". Cut C3. The decision that it informed is taken, and D1 holds it. D1 cites F-543 for the ground, "the JVM computes it so", so the entry's other claims stay.
- **Scope:** "On the JVM ... A value is narrowed by `i2b` or `i2s` before a return or a store". The evidence is `javac`'s output for a written cast (`(byte)(b[i] + 1)`, `(byte)(a + b)`; OV, P2 and R1). So "`javac` narrows it", or "in the bytecode of a Java method". Whether the JVM needs the instruction was not asked.
- **Comprehension:** "are loaded, computed and returned by the `int` instructions" beside "`b[i] = (byte)(b[i] + 1)` is `baload`". The source means the loads of a local (`iload`), not of an array (`baload`). Say "held in a local, computed and returned".
- **Present meaning:** C3, above.

What comes in, with its evidence (INV section 2.1 and Q6, observed by a run on JDK 25 and by `javap`): `baload` and `saload` sign-extend, `caload` zero-extends; so an unsigned 8-bit value in a `byte[]` takes `& 0xFF` at each load, an unsigned 16-bit one in a `short[]` `& 0xFFFF`, and one in a `char[]` none. One example is enough (200 stored in a `byte` reads as -56). For the work: D1 section 2.1 stores `NN16` as `char` for this reason, the coordinator's choice; a few words with that pointer, since the reader who writes a kind's load turns on it.

F-571 says how the tree holds such a value (an `int`, sign- or zero-extended in the payload classes). Its subject is the types, not the bytecode: no overlap to remove, and a pointer is not needed.

**Opening.** The plan's move needs an opening that leads to the extension, and the old one does not. One claim holds both: a small value is narrow only where it is stored or declared, and an `int` everywhere else. For example: "On the JVM a `byte`, `short`, `char` or `boolean` is narrow only in an array, a field and a descriptor, and is an `int` in every local and computation." The probes saw a `char` in an array alone; its letter in a descriptor was not among them, so the sentence on the letters keeps `B`, `S` and `Z`.

The evidence line names three probes from two reports: OV "Receipts" (P2, R1) and INV "Receipts" (Q6) with its section 2.1.

## F-542: reorganize, removed

The decision that I looked for, and why the reader decides the same:

- **A 16-bit float type, built in or a program's own.** It is the curator's, put off to the speed roadmap's `float` stage (`coordinator/PLAN.md`, the lines on sub-word storage and on the value-types overview). PLAN names "the value-types overview's decision 8". That decision, with OV 2.8, holds all of F-542 and more: the two formats, the rounding, the way through `RR32`, and that `Float16Vector` is read into JDK 28 with a trial 40 times slower.
- **How a program's `BF16` or `Float16` computes, for the stress programs that PLAN names.** Through `RR32` in any case, since the library has no other way; D1 section 2.1 sends the arithmetic to the same stage.
- No type of the library is a 16-bit float, and the specification names none (OV, section 9, decision 8; receipt G15).

It is also the entry that ages soonest. **Scope and present meaning fail:** "on a CPU of this machine", "which this machine reports (`avx512_fp16`)", "`Float16Vector` does not exist". And its C3, "costs a few instructions an operation (inferred, not timed)", is the sentence that OV's review said to time "before it is told to him as a fact".

Who cites it: only finished reports, in lists of what they read (`reviews/items-680-699-2026-12-20.md`, `reviews/representation-design-types-2026-12-22.md`, both as a range). No live file restates it. Nothing to repoint.

## F-535: reorganize, removed

The decision that I looked for, and why the reader decides the same:

- **The class-file version, or a wait for a raise.** Every class of the compiled path is written at 69 (F-521, P-199), and P-199 says that `invokedynamic` and method-handle constants come from 51. "so dispatch through call sites needs no class-file version raise" is true and settles nothing now. That is the **present meaning** that fails; climb batch 42's landing found the same (`compile-ladder/climb-batch-42/record-landing/owed.md`, C79: "moot, not false").
- **How the remaining dynamic call sites are dispatched.** PLAN races `invokedynamic` against small inlinable dispatchers after the representation program, and review-queue item 688 sends the reader to the dossier's section 4. There the route through a `static final` method handle is one of five side by side (4.4, R4), with F-535's probe and limits (4.3). At version 69 the route has no advantage left over `invokedynamic`, whose lazy linking it lacks (C4).
- The report itself says of this fact: "the record may keep it in this note only" ("For FACTS", 1).

Who cites it: `.claude/skills/fortress-repo/references/sources.md`, "The skill batch of 2026-12-14". The skill's passage on the class-file version no longer rests on it: `compiler.md` cites F-521 and P-200. No other live file cites or restates it.

## Lines for `repoint.md`

Checked at their lines today; the writer checks the numbers again.

| Line | Its words | Now |
|---|---|---|
| `representation-design/00-rungs.md:70` (L4b) | "For mixed kinds and for three `double`s the JVM's flat array has other bytes (F-545)" | F-530 |
| `representation-design/01-table-and-codegen.md:88` | "`NN16` takes `char`, whose load needs no mask, and whose arrays give the transactions every access mode that they need (F-544)" | "whose load needs no mask (F-543), and whose arrays ... (F-544)" |
| `representation-design/02-loader-pass.md:378` (Sources) | "F-521, F-544" | "F-521, F-543, F-544": the document uses the mask (its sections 4.3 and 6) and, for a store, the access modes |
| `.claude/skills/fortress-repo/references/sources.md:2307` | "the facts of F-521, F-535, R-1477 and R-1483" | cut "F-535, ": the line already names the dossier's section 4.3, its source |

Stay as they are: `01-table-and-codegen.md:87` (F-543, "the JVM computes it so") and `:584` (both numbers); `03-store-and-semantics.md:118` (F-544, the access modes). Finished reports keep their citations: `reviews/items-680-699-2026-12-20.md`, `reviews/representation-design-types-2026-12-22.md`, MIX itself.

## For `concepts.md`

- `C2`: HotSpot's optimizing compiler. The skill `fortress-repo` uses `C4` and `C5` for two of the model program's versions, and outside `sources.md` it names no `C2`, so a reader can take it for a third program. F-531 needs it, and F-11 and F-302 use it too.
- "Value class", "null-restricted" and "flat array" are the JDK's words. They belong to these entries alone, so F-530 says in a few words what null-restricted means: the array holds no `null`.
