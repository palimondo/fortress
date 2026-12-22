<!-- Design document 3 of the representation work (P-192): the unboxed array store, its classes by representation, a multi-slot element such as CC64's two doubles as one logical element, the transaction's slots extended to primitive arrays and multi-slot elements with validation by bits, the decided semantics (3b, 3c, 3e) with their attribution and the invariants that they keep, walk's half (4b) with its parity tests, initialisation, the tests of each piece and the rungs. Written on 2026-12-13 by a delegated design worker for the coordinator, from the record and the tree on `main` at `9833719639`; read only: nothing was built or run. What the document infers, and no source or run states, is marked "(inferred)"; every number is marked measured, with its source, or an estimate. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`; line numbers are of `9833719639`. Documents 1 and 2 of this folder (`01-table-and-codegen.md`, `02-loader-pass.md`) hold the table of representations, the code generator's rules and the loader's pass; this document takes from them only what a store needs and says where it depends on them. Revised the same day after the consistency review of the four documents (`reviews/representation-design-review-2026-12-13.md`), for its items A1, A4, B3, B7, B8, B10, B11, B12 and B13, by the same worker; after documents 1 and 2 landed (`1b782b9775`), for the multi-slot cells, the zero-slot types and the helpers' placement; and on 2026-12-22 for every type with a specified machine representation (`reviews/representation-design-types-2026-12-22.md`). -->

# The unboxed store and its semantics

## 0. Words used below

- **representation**: what the compiler's one table of representations gives a type (P-192). A built-in number type's representation is its payload: `RR64` one `double`. A `value object` whose fields all have flat representations is flat too: the concatenation of its fields' representations, so `value object CC64(re: RR64, im: RR64)` is two `double`s. A type with a field that has no flat representation stays boxed.
- **kind**: how a slot is held, one of the nine of document 1, section 2.1: `D` (`double`), `F` (`float`), `I` (`int`), `J` (`long`), `Z` (`boolean`), and four that travel as an `int` and are stored narrower: `B` and `N` (`byte`, signed and unsigned), `S` (`short`) and `C` (`char`).
- **slot**: one primitive value of a representation. CC64 has two slots, both of kind `D`.
- **width**: the number of slots of one kind in a representation. CC64 has width 2 in kind `D`.
- **logical element**: element `i` of the array as the program sees it, with all its slots. The program reads, writes and initialises logical elements; a slot is a detail of the store.
- **flat store**: the Java object that holds the elements of an array whose element type has a flat representation, one Java array for each kind present.
- **boxed store**: today's `compiler/runtimeValues/FortressArrayStore`, an `Object[]` of boxes, which stays for every element type without a flat representation.
- **the question**: "is the current task inside a transaction?" (fork 3 of `reviews/array-design-decisions-2026-12-12.md`, section 4).
- **plain, opaque, acquire, volatile**: the JVM's access modes for one variable, from weakest to strongest (the `java.lang.invoke.VarHandle` documentation, quoted in `reviews/array-store-memory-model-2026-12-13.md`, section 2.3).
- **global lock**: the compiled transactions' sequence lock, `Transaction.global_lock` (`runtimeSystem/Transaction.java:83`). A commit holds it (odd) while it writes; a reader validates when it has moved.
- **the memory-model review**: `reviews/array-store-memory-model-2026-12-13.md`. **The array review**: `reviews/array-design-decisions-2026-12-12.md`.

## 1. What is decided, and by whom

The curator's decisions:

- **P-192**: a program's own value type gets its unboxed representation by the same general rule as the built-in number types; an array's unboxed layout follows its element type's representation; the class loader applies the compiler's one table as it stamps the generic instance, triggered by the element type's representation, never by a class's or a function's name. The Java store classes under the arrays are substrate, as `FRR64` is. CC64 is the stress test, in a Mandelbrot-shaped program and in its stored form.
- **P-191**: decisions A and B are one mechanism, the one table.
- **P-169**: the compiled transaction tracks array elements by the array and the index; walk's array writes stay in walk's transactions.
- **P-183**: an atomic block undoes and isolates only what existed before it began (its ground, `Specification/basic/expressions/atomic.tex:63-67`).
- **P-180**: a difference between the paths is a defect, fixed as the work goes.
- **P-29, P-30**: walk's speed counts for no judgement of performance; walk's microGPT check stays under two minutes.
- **P-190**: no fast path for a named library function.

The triage's settled items (review-queue): **509**, an unboxed store takes part in transactions; **504 and 510**, an `atomic` block is atomic with respect to every access outside it, the way to build it left to the repair's design, with its cost measured (R-948, R-984 hold the gap).

The coordinator's determinations, made under those decisions and the measurements, and told to the curator with no objection (the boot note, "The fork dispositions"):

- **3b**: the store asks the question once per method that opens no `atomic` block; outside a transaction the accesses are plain; inside one they go through the transaction's slots; under the memory-model review's four conditions.
- **3c**: a second initialisation of an element writes, and wins.
- **3e**: an element never written reads zero.
- **4b**: walk gets its own `double[]` store, so that both paths do the same.

R-466 holds today's difference between the stores at a second initialisation.

Two parts of this design wait on the curator (the consistency review, A1 and A4):

- **3e awaits his answer.** The specification's principle reads: "a program must not read values that were never written. When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). A zero read of an unwritten element reads such a value; the memory-model review named the conflict (its section 2.7), and the record does not show that 3e weighed it. The way that keeps the principle is 3f: a written mark for each element, tested at each read. In a Java model the mark costs 0 to 0.11 ns a sequential read and 0.19 to 1.7 ns a gathered one, and stops C2's vectorisation of an elementwise loop (measured: `perf-probes/readbit-cost/REPORT.md`). The coordinator's default since, the zero where the type has one and a raise where it has none, is in `00-rungs.md`; he objected to its raise half (review-queue item 675). Rung S1 builds the store's semantics, so S1 waits for his answer. 3c is not of this kind: the boxed store does not raise at a second `init` either.
- **Racing writes of one multi-slot element** (Q4, sections 5.3 and 4.3). Review-queue items 504 and 510, with which it was to go, are settled, so it goes to him by itself, before rungs C7a and L4b. One answer covers array elements, cells and `var` fields.

What this document decides is design detail under those. Section 10 lists what it leaves open, each with a recommendation.

## 2. The store classes, by representation

### 2.1 Kinds and widths

The table of representations is document 1's. A store needs from it, for each element type, the ordered list of slots, each with its kind. Examples (the built-in types' payloads read from their classes in `compiler/runtimeValues/`; CC64 from P-192; the rest inferred from P-192's rule):

- `RR64`: `D` ×1. `RR32`: `F` ×1. `ZZ32`, `NN32`, `Char`: `I` ×1. `ZZ64`, `NN64`: `J` ×1. `Boolean`: `Z` ×1. `ZZ8`: `B` ×1. `NN8`: `N` ×1. `ZZ16`: `S` ×1. `NN16`: `C` ×1. A plain word has the kind of the unsigned integer of its width.
- `CC64(re: RR64, im: RR64)`: `D` ×2.
- `value object Seg(a: CC64, b: CC64)`: `D` ×4, by the rule applied twice.
- `value object P(x: RR64, n: ZZ32)`: `D` ×1 and `I` ×1.
- A value object with no field, and `()`: zero slots, by P-192's rule (a value object whose fields all have flat representations is flat, which a value object with no field meets), the coordinator's determination after the consistency review's A2, which document 1 carries (its section 2.3).
- `ZZ`, `QQ`, `String`, any reference object, and a value object with such a field: no flat representation; the boxed store.

### 2.2 The layout: one Java array per kind, the slots of an element side by side

A flat store holds one Java array for each kind that the representation uses. Element `i`'s slot at offset `o` within kind `K`, where `K` has width `w`, is at `arrayK[i·w + o]`. So CC64's element `i` is `d[2i]` (`re`) and `d[2i+1]` (`im`); `P`'s element `i` is `d[i]` and `ints[i]`.

This is an interleaved layout (an array of records, kind by kind). The other layout is planar: one Java array for each field (`re[]` and `im[]`). Why interleaved (the recommendation of open question Q1, section 10):

- It is the representation of P-192 laid end to end: "its representation the flat layout of its fields' representations". This document takes from the team's sketch (`compiler/optimization/Unbox.java`, class `Contains`) its field order only, not its packing of the fields into integer words, which document 1 declines (its section 2.4) since P-192 says that CC64 "is two `double`s".
- An element's slots of one kind are adjacent: CC64's 16 bytes are side by side, so a whole-element read touches one cache line, or two where the element straddles a line's end (inferred: HotSpot aligns objects to 8 bytes, not to 16; not checked). The logical element is one place in each kind's array: one place in one array for a type of one kind, as CC64; one place in each of its arrays for a `MixedStore`'s type, as `P`.
- One array per kind, not per field, keeps the number of Java arrays small for wide types. An access takes one range check per slot, which C2 may merge (inferred), as document 2's table says (its section 4.2).
- Planar favours vector operations on one field across elements. No probe measured either layout; the stored stress program (`cc64-stress/CC64MandelbrotStored.fss`) reads and writes whole elements.

### 2.3 The classes

Hand-written Java classes in `compiler/runtimeValues/`, substrate as `FRR64` is (P-192):

- `FlatElements`: an interface with the logical element's bits for the transaction (section 3): `readBits(i, long[] into)`, each slot with at least an acquire read, and `writeBits(i, long[] from)`, each slot with a volatile store. An interface, so that a stamped class can implement it where document 2's alternative (its Q7) puts the arrays in the stamped class itself.
- `FlatStore`: the abstract base, which implements `FlatElements`. It holds the length in elements and the layout (the widths of each kind).
- `DoubleStore`, `FloatStore`, `IntStore`, `LongStore`, `BooleanStore`, `ByteStore`, `NaturalByteStore`, `ShortStore`, `CharStore`: one for each kind, any width of 1 or more. `DoubleStore` with width 1 holds an `RR64` array; with width 2, a CC64 array. Each holds its Java array in a final field. `ByteStore` and `NaturalByteStore` both hold a `byte[]`. They differ in the read, so the store's class alone tells the helpers whether to mask.
- `MixedStore`: several kinds, one array for each kind present, as `P` needs.
- A store of zero slots, for `()` and a value object with no field (section 2.1): it holds no array, and each read answers the type's one value (document 1 says how that value is made).

The constructor computes `n·w` with `Math.multiplyExact` and raises on overflow or a negative size, as the boxed store raises for a negative size (inferred: `new Object[size]` raises `NegativeArraySizeException`).

Where the store sits. Two ways were measured for `RR64`: a store object in the field `mem` of `PrimitiveArray` (way W1, the store report's S) and a `double[]` field of the stamped instance itself (the loader's layout L). Over the sessions of slices 3 and H they differ by less than the rounds' spread in six of eight timings, and the instance's own field is faster in the other two (measured: F-497, the figure that document 2, section 4.1, also cites). This document designs the store as an object in the instance's field, because the transaction, the tests and walk's twin can then name hand-written classes. Document 2's pass gives the field the store class's type, and the native-binding template calls the store's helpers for that class; if that pass puts the arrays in the instance instead, the instance implements `FlatElements`, and nothing below changes.

The store's api is not this document's: the trait made generic in its element type, `makeJavaArrayStore[\E\](n)`, walk's glue and the compiled helpers are the consistency review's item B2, a rung of its own in the folder's rung table. This design needs from it only that the store's type names its element type, which the loader and walk both read (section 6.4). That element type is the static argument of the object that holds the store, so a read through a covariant trait at a wider type (P-62) boxes the element and never converts the store (`05-variance.md`, section 5.1).

`FortressRR64ArrayStore`, the `JavaRR64ArrayStore` trait and `PrimImmutableRR64Array` are a hand-written `RR64` path that no factory chooses (F-333). Once the loader stamps `PrimImmutableArray⟦RR64,n⟧` with a flat store, they are dead code, and P-180 asks to remove them. The removal edits the api `NativeArray.fsi` and walk's two operations `getRR64` and `initRR64`; it is a small part of the rungs of section 8.

### 2.4 The logical element

The logical element is the unit of every write, every initialisation and every transactional access:

- Fortress has no write of one field: a value object's fields are immutable, so `a[i] := CC64(x, y)` replaces the whole element (`Specification/basic/memory-model.tex:118-121`). So every write writes all slots.
- A read may take all slots (the element as a value) or one slot (an immediate field read, `a[i].re`). The specification asks a read of a value object to be performed atomically "if this isn't followed by an immediate field reference" (`memory-model.tex:121-124`). So a one-slot read needs no more than a one-slot access.
- Inside a transaction, a read of one field still reads, records and validates the whole element (section 3.2). This keeps one key for each element and one rule for a transaction's own writes.
- **No entry for one field, in the first rungs.** Document 2 gives a stamped array whole-element entries only (`get$u`, its section 4.3). So `a[i].re` is compiled as the whole-element read followed by the field, and it pays section 4.3's check once that check is built. The one-slot read that the specification allows is a later optimisation: an entry for one slot, built only where a measurement on the stored stress program shows the check's cost beyond the rounds' spread.

### 2.5 The access contract

The stamped code (document 2) reaches a flat store in one of three ways:

1. **Plain**, when the answer to the question is "no transaction" (section 4.1): `d[i·w + o]` read or written with `daload` and `dastore`. The access, the question and the transactional path all live in the store's helpers, one overload for each flat store class, which the stamped accessors call through the native-binding template and C2 inlines (document 2, section 4.1, items 3 and 4). Section 4.2 gives the access mode.
2. **Through the transaction**, when the answer names a transaction, or the access stands inside an `atomic` block of the method: `Transaction.TXReadElement(store, i)` and `TXWriteElement(store, i, bits)` (section 3).
3. **A whole multi-slot element read outside a transaction**: the plain read plus the check of section 4.3, if open question Q3 is answered as recommended.

## 3. The transaction's slots for flat stores

### 3.1 Today

`Transaction` keys a location in its read and write sets: a `MutableFValue` cell, or a `Slot` (an `Object[]` and an index, equal by the array's identity and the index; `Transaction.java:32-63`). The sets map a location to an `Any` (`:85-86`). A read records the value that it saw, or `EMPTY` for an element that holds nothing (`:77-80`, `:244`). Validation compares what each read saw with what the location holds now, by identity (`:264`). A commit stores each write while it holds the global lock, with a volatile store (`:48-50`, `:332-338`). A read checks the global lock before and after it reads, so that a read that overlaps a commit is done again (`:234-247`): a sequence lock. Every slot read is a volatile read (`:43-46`).

### 3.2 The design

- **The key.** A new location class, `ElementSlot(FlatStore store, int index)`, beside `Slot`. Two keys are equal when they name one store, by identity, and one logical index. Its hash is the store's identity hash times 31 plus the index, as `Slot`'s is.
- **The recorded value.** The logical element's bits: a `long[]` of its slots in the representation's order. A `double` is held as `Double.doubleToRawLongBits`, a `float` as `Float.floatToRawIntBits`, an `int` widened, and so an 8- or 16-bit value as it travels, a `boolean` as 0 or 1. One array of `long` serves every kind and every width, a `MixedStore`'s included. A write puts a new array into the write set and never changes it afterwards, so a nested commit can hand it to the parent as it is.
- **The read.** `TXReadElement(store, i)` runs `TXReadLocation`'s loop as it is: its own write first, then the nearest ancestor's write, then the committed bits, read inside the loop that checks the global lock before and after. The committed bits are read slot by slot with at least an acquire read each (invariant I4, section 4.1), through `MethodHandles.arrayElementVarHandle` of the kind's array type, `byte[]`, `short[]` and `char[]` among them (F-544). Since a commit writes only while it holds the global lock, a read whose two checks of the lock agree saw no commit midway, so it never sees half of a committed element.
- **The write.** `TXWriteElement(store, i, bits)` checks the index first, as `FortressArrayStore.checkIndex` does (a transaction stores its writes when it commits), then puts the bits into the write set under the element's key.
- **Validation by bits.** A recorded read is still valid when the element's bits now equal, slot by slot, the bits recorded (`Arrays.equals` on the two `long[]`). Why bits and not `==`:
  - `NaN == NaN` is false, so a transaction that read a `NaN` would fail every validation and start again for ever.
  - `-0.0 == 0.0` is true, so a commit that changes `0.0` to `-0.0` would pass unseen, and a block that divides by the element would compute with a stale sign.
  - Bits are the language's own sameness for floats: `SEQV` compares a float by its bits (P-168).
  - A change from A to B and back to A passes validation. That is the nature of validation by value, which today's validation of boxes by identity shares; all reads are compared at one time of the global lock, so the transaction can be ordered at that time (inferred; no run shows a case).
- **The commit.** A top-level commit writes each slot of each element with a volatile store, as `Slot.setValue` does, while it holds the global lock. The volatile store keeps a slot's new value from becoming visible before the lock is taken, which a plain store after the lock's compare-and-set would not promise under the Java memory model (inferred; H.-J. Boehm's seqlock analysis, cited by the memory-model review, section 2.6).
- **No empty mark.** A flat store has no empty element (3e), so `EMPTY` is not used for it. `EMPTY` stays for the boxed store's `Slot`.

### 3.3 Both slots commit or revert together

One entry of the write set holds all slots of one element. So:

- a commit writes all of them or, when it aborts, none;
- an exception that leaves the block drops the entry, and with it all slots (`TXLeave`, `Transaction.java:314-318`);
- a nested commit hands the whole entry to its parent (`handOver`, `:356-365`);
- a read of the element in the same transaction, or in a nested one, answers the entry whole (`TXReadLocation`'s own write and `AncestrialWrite`).

No transaction, and no read inside a transaction, sees one slot of an element committed without the other.

### 3.4 What changes in `Transaction.java`

- The read and write sets map a location to an `Object` (an `Any` for a cell or a `Slot`, a `long[]` for an `ElementSlot`). `AncestrialWrite` answers an `Object`.
- `committedValue`, `commitValue` and the comparison in `validateReads` choose by the location's class, as `committedValue` does today (`:66-74`): identity for a cell and a `Slot`, with `EMPTY` read as null; `Arrays.equals` for an `ElementSlot`.
- `TXReadSlot` and `TXWriteSlot` stay as they are for the boxed store.
- New: `TXReadElement`, `TXWriteElement`, the cells' entries of section 3.5, and the count of live transactions of section 4.1, raised in `TXBegin` and lowered once at each transaction's end.

The cost is one key object and one `long[]` for each transactional access, as today's `Slot` and table entry cost one key and one entry (inferred; not measured). Only programs that open transactions pay it.

### 3.5 Flat cells and `var` fields in a transaction

Document 1 gives a captured mutable variable of a flat type, and a `var` field, a cell of the type's layout: for one slot, a cell class of that slot's kind with one `volatile` field; for several slots, a cell with one `volatile` field for each slot (its section 4.7). This is the coordinator's determination after the consistency review's A2, under P-191; document 1 marks as staging each place where a box remains. A `var` field of a reference object compiles to a cell that the object holds (`compiler/codegen/VarCodeGen.java`, `MutableFieldVar`; document 1, section 4.6), so `var` fields take the same cells. The consistency review (its B3) placed the cells' transaction log here, beside the element slots.

**Today.** A cell is a `MutableFValue`, whose field holds a box (`compiler/runtimeValues/MutableFValue.java`). Inside a transaction, generated code calls `Transaction.TXRead(cell)` and `TXWrite(cell, box)` (`VarCodeGen.java:329-385`), and the log records the box that a read saw and validates it by identity (`Transaction.java:211-213`, `:264`).

**Why a flat cell cannot keep that log.** A flat cell holds a `double`, not a box. A box made at a read and compared by identity would fail every validation, since each read makes a new box. A comparison by `==` fails on `NaN` and misses a change to `-0.0`. So a flat cell's log uses bits, as an element's does (section 3.2).

**The design.**

- **The cell classes implement an interface `FlatCell`**: its width, `readBits(long[] into)` with at least an acquire read of each slot, and `writeBits(long[] from)` with a volatile store of each slot. A one-slot cell has width 1; a multi-slot cell, such as a `CC64` cell's two `double` fields, has its layout's width.
- **The key is the cell itself**, by identity, as a `MutableFValue` is keyed today. No key object is made.
- **The recorded value** is the cell's bits, a `long[]` (section 3.2's conversion by kind). **Validation** compares bits. **The commit** writes the bits with volatile stores while it holds the global lock. **A nested commit** hands the entry to its parent. These are the element's rules, with the cell for the element; so a multi-slot cell's slots are one entry, and commit or revert together (invariant I5).
- **The entry points.** `TXReadCell(FlatCell)` answers the `long[]`, and `TXWriteCell(FlatCell, long[])` puts one into the write set. Generated code calls typed forms that wrap them, so that it handles no arrays: `TXReadD(FlatCell)` answering a `double` and `TXWriteD(FlatCell, double)`, and the same for `F`, `I`, `J` and `Z`. A cell holds a slot as it travels, so the 8- and 16-bit kinds take the `I` cell and its entries.
- **A whole multi-slot read outside a transaction** takes section 4.3's check, M1', as an element does (document 1, section 4.7): `TXWriteCell` sets a field of the cell the first time a transaction puts a write to the cell into its write set; a whole read outside a transaction reads the slots, makes an acquire fence, and reads that field; where it is set, the read is done again under the global lock. So invariant I6 holds for cells too, once built.
- **Racing writes of one multi-slot cell or `var` field outside `atomic`** can interleave their slots, as for an element (section 5.3). The curator's answer to Q4 (the consistency review, A4) covers cells and `var` fields too.
- **A cell that still holds a box**, where document 1 marks a box as staging, keeps today's rule: the box, by identity. Each write makes a new box, so identity sees every write; a commit of an equal value aborts a reader that need not abort, which is safe.
- **The question at a cell** stays document 1's: the check before each access of a captured cell (F-460's rule). Section 4.1's count of live transactions can serve that check too; whether it does is measured in document 1's cell rung.

**Where it lands.** `FlatCell` and the cells' entries are Java in `Transaction.java` and `compiler/runtimeValues/`, tested by JUnit over small test cells. They land in document 1's rung of cells (the rung table's C7a), with the cell classes and the generated code, after S1 has landed the element slots that they follow.

## 4. The decided semantics, and the invariants that they keep

### 4.1 3b: the question, once per method

**What is decided** (the coordinator's determination 3b, under the memory-model review's four conditions): a compiled method that opens no `atomic` block asks the question once; if the answer is "no transaction", every access of a flat store in that method is plain; if it names a transaction, every access goes through the transaction's slots. Accesses inside an `atomic` block always go through the transaction.

**Why it is correct** (the memory-model review, section 3, read in the code, no run): a task's transaction lives in the task's field (`runtimeSystem/BaseTask.java:47`); that field is written at six places only; every `atomic` block restores it on every way out; every join, arm in line and help restores the current task. So the answer, read once the task is current, holds at every point of one call of a method that opens no `atomic` block.

**How the question is asked.** Two steps, in this order (a design of this document, revised after the consistency review's B8; the second step is today's question):

1. **The count of live transactions.** `Transaction` gets a static `AtomicInteger`, `live`. `TXBegin` raises it before it makes a transaction. Each transaction lowers it exactly once when it ends: in `endTransaction` after its commit, and in `leaveTransaction`, whether the block then starts again or the exception passes on. "Exactly once" is kept by a field of the transaction that the first lowering sets, so that the edge that the memory-model review found (its section 3.6: a JVM error thrown inside `endTransaction` reaches `leaveTransaction` after the parent is restored) cannot lower it twice. The question reads the count with at least an acquire read. If it reads 0, the answer is "no transaction", with no further load.
   - Why it is sound (inferred, no run). Suppose the current task is inside a transaction T. T's raise happened before the read: T began on this task's thread, or on its parent's before the fork. T's lowering happens after the read: T ends only after every task made inside it is joined (the review, section 3.5), and after the methods that run inside it return. Each transaction begins and ends on one thread, in the code of one method, so every lowering that the read sees follows its own raise in the count's order. So the read sees at least 1.
   - Its cost: one more atomic update at each transaction's start and at its end, on one word that every transaction shares. Not measured.
2. **The task's transaction.** If the count is above 0, the answer is the current task's transaction, read after `BaseTask.setTask(this)` in a task's `compute()`, or from the task object's own field (invariant I3 below). Off the compiled pool's threads the answer is "no transaction", as `FortressArrayStore.transaction()` answers (`compiler/runtimeValues/FortressArrayStore.java:35-37`).

**Why a count, not a flag.** This document's first version used a plain flag that `TXBegin` set and nothing cleared. The consistency review showed that it serves no program that reads a file through the library's generators (its B8), and it was dropped. By reading, not traced through every library call:

- C4 opens no block: no `atomic` in its sources, and its loader calls `readLine` (`explorations/run-c4/src/FlatData.fss:68-84`). Nor do the CC64 stress programs (grep: no `atomic` in `cc64-stress/*.fss`).
- C5 opens blocks while it reads its data: `MicroGptData.lines` calls `FileReadStream.lines()` (`explorations/run-c5/fable/src/MicroGptData.fss:13`), whose generator's `seq` and its sequential generator's `generate` each call a `consume` that is an `atomic` block (`Library/FileSupport.fss:152`, `:183-186`, `:221-225`).

So, until the count lands, every element access of C5 keeps the volatile read of the current task, for the whole run. With the count, once C5's data is read and its blocks have ended, its question is one acquire load of the count.

**Where the question is.** The store is touched only through its native bindings `get`, `put` and `init`, which the stamped accessors of each array class whose field has the store's type call (today `PrimitiveArray` and `PrimImmutableArray`: `get`, `put`, `init00`; `ProjectFortress/LibraryBuiltin/NativeArray.fss:15-35`). The native-binding template emits each binding's call as a call of the store's helper for the store class's layout, and the helper asks the question at each call (document 2, section 4.1, items 3 and 4). Each accessor call makes one helper call. C2 inlines the helper into the accessor, and the accessor into its caller. Document 2 copies no code into a caller (its Q4). So "once per method" is once per accessor call, as before. Today's question reads the worker's current task, a volatile field (`runtimeSystem/FortressTaskRunner.java:19`). The count is read with acquire. C2 hoists neither out of a loop (inferred). So each accessor call pays one load of the count, a word that no access of the step writes once the data is read.

- Measured: the transaction checks, the captured locals' and the store's question at each element access together, took 1.5 to 1.9 % of the step's samples and 2.7 % of the step by difference (F-489, at `8f138278c7`). So most of plain access's gain below is the access mode and what it lets C2 do, not the question.
- Not measured: whether a load with acquire inside a loop stops C2's range-check removal or vectorisation.
- **Rung L4a measures the question's cost on C5's step** (the review's B8): C5's step with the question at each accessor call, against a scratch variant with no question, in paired rounds at one thread and at four, as F-498 was measured; and C4's the same. A copy of the helper into the method that loops, which asks the question once there, is built only where that cost lies beyond the rounds' spread.

**What 3b is worth.** Its gain lies between nothing and plain access's gain over the boxed store's way. Measured: plain access against a volatile access with the question asked at each access, the same boxes, takes 1.97 ms (14.4 %) off C4's step and 1.45 ms (11.0 %) off C5's at one thread, each of ten paired rounds of one sign; at four threads 7.7 % off C4's in four of five rounds, and within the spread for C5 (F-498; `perf-probes/unboxing-slice3/REPORT.md`, section 1). Measured too: on a Fortress leaf, C2 removes the range checks only with plain access and `int` counters, and plain access there is worth 1.2 to 1.9 ms, every round (the array review, section 9, the sized-bounds probe). The question's own cost is not measured apart; rung L4a measures it (above).

**The invariants.** The memory-model review's four conditions, stated as invariants that the implementation keeps, each with its ground and what keeps it:

- **I1, one slot's plain access is indivisible and coherent.** Ground: every access is indivisible (`Specification/basic/memory-model.tex:252-256`); accesses that certainly touch one location keep their program order (`:282-283`, `:370-372`). The Java memory model promises neither for a plain `double` or `long` (JLS §17.7, §17.4.5). Kept by: the platform, a 64-bit HotSpot JVM. Measured: plain stores and loads of a shared `double[]` split no value, 0 of 2,246,516,736 reads, in one run of 8 s on OpenJDK 25.0.5.1 on x86-64 (the memory-model review, section 4). It binds only a program that breaks the discipline (the review, section 2.3). Section 4.2 settles the access mode under it. Writes of neighbouring `byte`, `short` or `char` elements do not touch one another (JLS §17.6), so an array of one-bit words keeps a byte for each element, never eight bits to a byte.
- **I2, a plain write takes every step that the strong-atomicity repair puts at a non-transactional write.** Ground: an `atomic` block is atomic with respect to every access outside it (`Specification/basic/expressions/atomic.tex:38-42`, `:103-106`; `memory-model.tex:391-399`; review-queue items 504 and 510). Today's volatile write takes no step either (`FortressArrayStore.java:55`; R-948), so 3b loses nothing; the question cannot carry the step, since another task's block can begin at any point of the method (the review, section 2.4). Kept by: the repair's rung, which must name the flat stores' plain write path beside the boxed store's. Whether the plain write is built before the repair's way is chosen is open question Q8 (section 4.6).
- **I3, the question is asked once the task is current.** Ground: before `setTask(this)` at the entry of a task's `compute()`, the current task is another one, the stolen task's predecessor or a joiner (the review, section 3.6; `compiler/codegen/CodeGen.java:6855-6859`). Kept by: the store's helpers, which read the current task at each call and are called only from code that runs after a task's `compute()` has called `setTask(this)`, its first call; and by any pass that copies a callee's code into a caller, which must not carry the callee's answer across an `atomic` block of the caller (the review, section 3.6).
- **I4, inside a transaction, a slot read is at least an acquire read.** Ground: `TXReadLocation` validates as a sequence lock does, and a plain read before the lock's re-check can be performed after it (the review, section 2.6). Kept by: `ElementSlot`'s committed read through the kind's `VarHandle`, as `Slot.getValue` reads with `getVolatile` today (`Transaction.java:43-46`).

This document adds two invariants for multi-slot elements:

- **I5, the logical element is the unit of a transaction.** Ground: every write replaces the whole value object (`memory-model.tex:118-121`); a block's writes appear at one step (`atomic.tex:38-42`). Kept by: section 3's one key and one entry per element.
- **I6, a whole multi-slot element read outside a transaction never sees half of a commit.** Ground: indivisibility holds "for a mutable location containing a large value object" (`memory-model.tex:255-256`). Kept by: section 4.3's check, if open question Q3 is answered as recommended. Until then it is not kept.

**A method that opens `atomic` blocks.** Under document 2's Q4, no code is copied, so the question lives only in the store's helpers, which open no `atomic` block. So this document's first open question on such methods (the answer read at entry, outside the method's own blocks) is moot, and is withdrawn. It returns only if a later pass copies an accessor into a method that opens blocks. Then the memory-model review's reading applies: the answer at a method's start holds at every access outside that method's own blocks (its sections 3.3 and 3.6), and it must be read at each call, not fixed at compile time, since F-460 met a static "no check" that failed at such an access.

**The boxed store.** This design applies 3b's plain access to the flat stores only. The boxed store keeps its volatile access: a plain store of a reference can make an object visible to a racing reader before its fields, unless the fields are `final` (JLS §17.5), and the principle asks that data be "properly initialized before they can be read by another thread" (`memory-model.tex:38-43`). Whether the code generator declares an object's immutable fields `final` was not traced. The count of live transactions can serve the boxed store's question at once, since it changes no access mode.

### 4.2 Plain against opaque access

**The question** (the memory-model review, question 1): outside a transaction, read and write a flat store's slot with plain `daload` and `dastore` (a), or with a `VarHandle`'s opaque access (b)? Neither keeps today's volatile access.

**What the review's own analysis gives:**

- A program that follows the discipline meets the memory model under plain access with no condition: tasks that write different elements in parallel (section 2.2; JLS §17.6 makes array elements distinct), and the visibility of an arm's writes at its join (section 2.5).
- Only a program that breaks the discipline, a write racing a read or a write of one element outside `atomic`, needs more: indivisible and coherent single accesses, which is opaque mode's promise and not plain mode's by the JLS's words (section 2.3; condition 1).
- 64-bit HotSpot gives indivisibility in practice: 0 split values in 2,246,516,736 reads (measured, section 4). Coherence of plain reads is not measured; x86-64 does not reorder loads with loads, so only the JIT could break it (section 2.3).
- No sentence of the chapter promises that a write becomes visible within a finite time, and `Specification/basic/evaluation/parallelism.tex:95-98` lets a loop that waits on another thread run for ever. So plain access, under which C2 may lift a load out of a loop, departs from nothing there (section 2.3, "No time bound"). This is the write-visibility sentence: there is none, and no access mode is needed for it.
- The cost of opaque access in C2's loops is not measured: whether C2 vectorises it and removes range checks around it is not known (the review, question 1(b)). Plain access is measured: F-498, and the range-check removal above.

**One more weight, from this document.** Opaque access is a promise about one variable of at most 64 bits. A CC64 element is two variables. So opaque access does not make a multi-slot element indivisible against a racing write; section 4.3 needs its own mechanism in any case. Opaque access would buy the JLS's words for single-slot elements in racy programs only.

**Recommendation: plain access (a)**, on four conditions:

1. The platform is a 64-bit HotSpot JVM. The flat stores' class comment states it, and this folder's rules note carries it as I1.
2. The access mode lives in one place, the store's helpers (document 2, section 4.1, item 4), so that a rung can switch it to opaque to measure it, or for a JVM that splits 64-bit values, without another design.
3. The racy cases that I1 covers are recorded as outside the discipline in the rules note (document 4, sections 3 and 4), so that no test relies on them.
4. If a run ever shows a split or an incoherent read on the platform, the switch to opaque is the remedy, and the curator hears of it.

The choice touches one area and can be undone, as the review says; under P-192's requirement that CC64 run as the native types run, plain access is what Java's own code runs.

### 4.3 A whole multi-slot element read outside a transaction

The memory-model review judged a `double[]` of single-slot elements. A multi-slot element adds a case that the review did not meet (this document's finding, inferred, no run):

- A program writes a CC64 element inside `atomic`, and another task reads it outside `atomic` at the same time. The program follows the discipline: only updates of shared locations must be atomic (`memory-model.tex:69-71`). So it is owed sequential consistency (`:65-66`), and each read must see the data of one write (`:252-256`).
- The commit writes `re` and then `im`, while it holds the global lock. A plain reader that reads both between the two stores sees the new `re` and the old `im`: a value that no one wrote.
- With the boxed store, one reference is written, and this cannot happen. The memory-model review's "Reads outside a transaction need nothing from the repair" (section 2.4) rests on a commit writing each element once; for a multi-slot element it writes each element in several stores.

The ways:

- **M1, a sequence-lock read against the global lock.** A whole-element read outside a transaction reads the global lock, waits while it is odd, reads the slots, makes an acquire fence, and reads the lock again; if it moved, it reads again. This is the team's own remedy in its note: "we can obtain the required semantics by just putting these large operations into a read-only or write-only transaction" (`memory-model.tex:247-250`). Cost: two loads of a word that every commit moves, and a fence, at each whole-element read; on x86-64 the acquire fence emits no instruction but stops C2 from moving memory accesses across it, so it may stop vectorisation of the loop (inferred; not measured).
- **M1', the same, only for a store that a transaction has written.** `TXWriteElement` sets a plain field `txWritten` of the store the first time a transaction puts a write to it into its write set; a commit writes the slots only after that. A whole-element read reads the slots, makes an acquire fence, and reads `txWritten`; if it is `false`, no commit had written the store when the slots were read, and the read stands; if `true`, the read is done again by M1. Cost: one load of a field of the store already in hand, and the fence. A store that no transaction writes, as in every program that opens no `atomic` block, never takes M1's path. The ordering argument rests on the fence and on HotSpot's x86-64 practice, as I1 does, since the Java memory model orders plain reads by fences only informally (inferred).
- **M3, no mechanism.** Record the case as a departure from `memory-model.tex:252-256` in the ledger, for programs that follow the discipline, and leave it to the strong-atomicity repair (items 504 and 510).

**Recommendation: M1'**, built in the multi-slot rung (section 8, S3) with its test (section 7) and measured on `CC64MandelbrotStored.fss`. If its cost on that program lies beyond the rounds' spread, the coordinator brings M3 to the curator as a decision not taken, since M3 departs from the specification for programs that follow its discipline. An immediate field read, `a[i].re`, needs neither M1 nor M1' (`memory-model.tex:121-124`, section 2.4).

Writes outside a transaction of a multi-slot element are covered by I2 and by section 5.3: a plain write races a transaction only in a program that breaks the discipline.

A cell or a `var` field of a multi-slot type meets the same case, since document 1 now gives it flat slots (its section 4.7). It takes the same check, M1' (section 3.5), so one rule serves elements, cells and `var` fields.

### 4.4 3c and 3e: what changes against the boxed store

**What is decided** (the coordinator's determinations 3c and 3e): on a flat store, a second initialisation writes and wins, and an element never written reads zero, the team's own unboxed store's way (Jan-Willem Maessen's `PrimImmutableRR64Array` of 2008; the array review, section 1.2). **3e awaits the curator's answer** (section 1): until he answers, every sentence below about a zero read describes the design if 3e stands. If he chooses 3f, an unwritten read raises on both stores, and the zero element is not needed.

**Zero, for a multi-slot element**, is the value whose every slot holds all-zero bits: `0.0` (positive zero), `0`, `false`, and `CC64(0.0, 0.0)`. Every type of the table's base rows and every plain word has it as an ordinary value, the character U+0000 among them. For a value object that declares a field in its body, with an initial value (`Specification/basic/objects.tex:266-308`), the all-zero element is a value that its factory cannot make: for `value object U(x: RR64) inv: RR64 = 1/x end`, zero gives `inv` zero where the factory at `x = 0.0` gives an infinity (the consistency review, A1 and B5; inferred example). That is one more weight for the curator's answer on 3e.

What changes, for an element type that gets a flat store:

- **An element never written.** Boxed: a read raises (`IllegalStateException`, "Access to uninitialized element", `FortressArrayStore.java:48`; walk: `ArrayOps.get`, `interpreter/glue/prim/ArrayOps.java:31-41`). Flat: reads zero.
- **A second `init`.** Boxed: keeps the first value and answers `false` (`FortressArrayStore.java:60-67`; walk's `AtomicArray.init`). Flat: writes the second value and answers `true`, as both `RR64` stores do today (`FortressRR64ArrayStore.java:24-27`; walk's `ArrayOps.initRR64`).
- **`init` inside a transaction.** Boxed: records a read of the empty element, then writes. Flat: writes only, with no read recorded (section 5.1).
- **Two transactions that each `init` one element.** Boxed: the read of the empty element is recorded, so the later commit aborts, runs again and answers `false` (R-466's notes; `ArrayStoreJUTest.testTwoTransactionsInitialiseOneElementOnce`). Flat: both commit; the later commit's value stays.

What does not change: the library's `init0` discards `init00`'s answer (`NativeArray.fss:21-24`, `:31-34`), so a program sees `init`'s answer only by calling `init00`.

**R-466 already holds the difference.** It records that the boxed stores keep the first value at a second initialisation while the two `RR64` stores keep the second. Under P-192, every element type with a flat representation moves to the second group: `ZZ32`, `Boolean` and CC64 as well as `RR64`. So R-466's claim stays true, with the second group larger; its notes should say so when the flat store lands. The api's sentence on `JavaArrayStore`'s `init` (`Library/FortressLibrary.fsi:1661-1664`) stays true, since it describes the boxed store's trait.

**A test changes.** `ProjectFortress/tests/ArrayInitOnceWalk.fss` asserts that a `ZZ32` array and an immutable `ZZ32` array filled twice keep their first values (`6`, `:7-9`, `:13-15`). Once walk's `ZZ32` arrays take the flat store's semantics (section 6), those two asserts become `8`. The test is the revival's (climb batch 7, rung A), not the team's. Its `String` lines do not change.

### 4.5 What a program that follows the rules can and cannot observe

"The rules" here are the memory model's discipline (`memory-model.tex:65-83`) and the arrays' rule: each element initialised at most once, before any other access to it, and before it is first read (`Specification/advanced/parallelism-locality/arrays-distributed.tex:71`).

Such a program **can** observe, with the same answers as under the boxed store:

- every value that parallel tasks write into distinct elements, after the group that wrote them ends;
- every `atomic` block as one step among the other blocks;
- for a read outside `atomic` of an element that blocks write, the old value or the new one, whole: by I1 for a single-slot element, and by I6 for a multi-slot one once Q3 is answered as recommended.

It **cannot** observe:

- 3c and 3e: it never initialises twice and never reads an unwritten element;
- the access mode (plain or opaque), the question's place, the count of live transactions, the layout (interleaved or planar), or whether a store is boxed or flat;
- anything that I1 covers, since I1 binds only racy accesses.

It **can** observe one thing that the boxed store never showed, until Q3 is answered: a torn CC64 element, read outside `atomic` while a block commits it (section 4.3).

A program that breaks the rules can observe 3c, 3e, the cases of section 5.3, and R-948's gap; document 4's table lists each case.

### 4.6 The plain write and the strong-atomicity repair (the memory-model review's question 2)

The memory-model review asks which comes first (its question 2): (a) build 3b's plain write now, and let the strong-atomicity repair add its step at non-transactional writes of shared elements later, as it must at today's volatile writes; or (b) choose the repair's way first, which is held for the curator (review-queue items 504 and 510; `explorations/coordinator/CLIMB-BATCH-39.md:776`), so that the write outside a transaction is built once, with its step or without it. This document's first version took (a) without saying so (in I2). It is open question Q8.

**Recommendation: (a), build the plain write in rung S2.** Its ground:

- Today's volatile write takes no step either (`FortressArrayStore.java:55`; R-948), so (a) keeps as much of the specification as today does; the review says that neither order keeps more (its question 2).
- The plain write is emitted by one helper (section 4.2, condition 2). So the repair, when its way is chosen, adds its step in one place for the flat stores. Building twice costs that helper's edit, not a second design.
- The gain that 3b exists for is the access mode (F-498, section 4.1), and microGPT's arrays take it at once. (b) holds the store's gain on an answer that the consistency review times before rung S3 (its A4), not before S2.
- (a) does not choose the repair's way: the step at a shared plain write, and multi-slot writes with it (Q4), stay the curator's.

## 5. Initialisation

### 5.1 `init` on a flat store

- Outside a transaction, `init(i, v)` writes all slots of element `i`, plainly, and answers `true` (3c).
- Inside a transaction, it is `TXWriteElement(store, i, bits)` and answers `true`. It records no read, since no empty state exists to test. So it reverts with its transaction, as a `put` does.
- The `fill` and `tabulate` methods call `init` for each element (`Specification/advanced/parallelism-locality/arrays-distributed.tex:53-57`, `:71`), in parallel over the indices where the generator splits (`Library/FortressLibrary.fss:3133-3140` for `Matrix`). Each element is initialised by one task, so the parallel case is the discipline's partitioned case: plain stores to distinct elements, visible at the join.

### 5.2 Immutable arrays

`PrimImmutableArray⟦T,n⟧` gets the same flat store as `PrimitiveArray⟦T,n⟧`. The array is immutable because its type declares no `put` (`NativeArray.fss:27-35`); the store is the same. Its reads follow the same rule as a mutable array's. A shortcut that reads an immutable array plainly inside a transaction is not designed: an `init` inside the same transaction is still in the write set, and a plain read would miss it.

### 5.3 The write-once question for multi-slot elements

A single-slot element initialised twice by two racing tasks ends with one of the two values (I1). A multi-slot element can end with a mix: `re` from one `init` and `im` from the other, a value that no one wrote. So can any two racing plain writes of one multi-slot element, and a plain write racing a reader. Each of these programs breaks the arrays' rule or the discipline, and the specification still asks each read to see the data of one write (`memory-model.tex:252-256`).

The ways:

- **Accept the departure for programs outside the discipline.** A multi-slot element written by racing non-transactional writes can then hold slots of different writes. The team's text foresaw the cost of preventing it: "hugely expensive mechanisms (the easiest of which is boxing and copying)" (`memory-model.tex:240-245`), and P-192 has ruled out boxing for CC64.
- **A step at non-transactional writes of shared elements**, which the strong-atomicity repair may add (I2): the one place where preventing it can be cheap.
- **A written bit for multi-slot elements only** (option 3d of the array review, narrowed): keeps one `init` whole against another, but not a `put` against a `put`, at a cost at each `init` that no probe measured.
- **A lock at each multi-slot write**: serialises the parallel writes of the stored stress program.
- **An element of at most 64 bits in one `long`**, packed by the store, as `(ZZ32, Boolean)`, two `RR32` or eight `NN8`: one access writes it whole, with no check. The JVM's own flat arrays are indivisible up to that size and no further (`perf-probes/valhalla-mixed/REPORT.md`, section 7 and its question 1). It costs a shift and a mask at each field, and leaves larger elements to the ways above.

**The answer is the curator's** (open question Q4; the consistency review, A4). A row that records a departure designed in is what P-180 rules out ("a ledger row records a defect until its fix lands; it is no place to leave one"), so this document's first recommendation, "accept and record", is withdrawn. One answer covers elements, cells and `var` fields, before rungs C7a and L4b. Its options, as the review puts them: (i) he accepts the departure for programs outside the discipline; (ii) the strong-atomicity repair takes multi-slot writes into its step; (iii) a cost on every multi-slot write, by the written bit or a lock. The packed `long` can join any of them for elements that fit.

This document's weighing, for that ask: (ii) where the repair's way already puts a step at a shared plain write, since that step can then make a multi-slot write whole at no further cost; (i) where it does not, since (iii) puts a cost on every program, rule-following ones included, for programs that break the rules. The written bit of option 3d was weighed by determination 3c for single-slot elements; declining it for multi-slot elements too is this document's own step, not 3c's.

### 5.4 Arrays made inside a transaction

The specification retains a failed block's writes to objects allocated inside it: "all writes to objects allocated before the atomic expression began evaluation are discarded. Writes to newly allocated objects are retained" (`atomic.tex:63-66`). Both paths discard them for array elements, by reading the code: the compiled store sends every access inside a transaction to the write set (`FortressArrayStore.java:52-57`), which an exception drops (`Transaction.TXLeave`); walk's `AtomicArray` cells take the transaction as writer (`interpreter/env/ReferenceCell.java:143-153`), whose writes are discarded when the block does not commit (F-466). Runs show it on both paths since 2026-12-18, and for a `var` field of an object made in the block too: R-1532 (walk, where the field's read stops with a NullPointerException) and R-1533 (the compiled path, where the field reads its value from before the write).

A store can record the transaction in which it was made, as walk's `ReferenceCell.Local` records its `declaredIn` (`ReferenceCell.java:241-252`), and take an access whose current transaction is that one directly, with no slot. Not one of its descendants: to a nested block, the array existed before the block began, so the nested block's writes must revert. This meets `atomic.tex:63-66` and is faster for arrays built inside a block, by P-183's own reason. It changes 3b's "inside a transaction, through the slots" for such arrays, so it is open question Q5, with the recommendation: a test first that shows the departure on both paths, then a rung for both stores and both paths, after the store's first rungs.

## 6. Walk's half (4b)

### 6.1 What is decided

The coordinator's determination 4b: walk gets its own `double[]` store, with the semantics of fork 3, so that both paths do the same (P-180). P-169 keeps walk's array writes inside walk's transactions. Walk's speed does not count (P-29), but its microGPT check stays under two minutes (P-30). The array review estimated 1 to 2 rungs (its section 5, an estimate).

### 6.2 Walk's flat store

Walk's `JavaRR64ArrayStoreObject.Value` already holds a `double[]` (`interpreter/glue/prim/JavaRR64ArrayStoreObject.java:39-58`), with `getRR64` and `initRR64` (`ArrayOps.java:56-73`) and no `put` and no transaction. The design extends it into one walk store for each single-slot kind (a `double[]`, `float[]`, `int[]`, `long[]` or `boolean[]`):

- **Values.** The kind's array holds each element's committed value while no transaction has touched the element. An element never written reads zero (3e). `init` writes and answers `true` (3c).
- **Transactions, by walk's own cells.** Beside the array, a `ReferenceCell` for each element, made only when a transaction first touches the element. From then on the cell holds the element, and the array's entry is not read again. The cell is made holding the array's value as a committed value with no writer: walk's constructor `ReferenceCell(FType, FValue)` takes the current transaction as the writer (`ReferenceCell.java:50-55`), which would lose the value if that transaction aborts, so the rung adds a constructor for a committed value.
- **Striped locks for the change of home.** A lock guards each test of "has element `i` a cell?" together with the array access that follows it, and the making of a cell. Without it, a write outside a transaction can land in the array after a transaction has moved the element into a cell, and be lost. One lock for the whole array would make parallel writes of distinct elements contend under walk, where each element has its own cell's monitor today (`ReferenceCell.getValue` and `assignValue` are `synchronized`; the consistency review, B7, inferred). So the store keeps a small array of locks and takes element `i`'s lock as stripe `i mod k`, `k` about 64 (an estimate, to measure). Two elements of one stripe still contend; a test of parallel writes over distinct elements measures it.
- **P-30 is measured in the rung that touches walk's store.** Walk's speed counts for no judgement of performance (P-29), but its microGPT check must stay under two minutes, each program against its own last run (P-30). Every array of walk's microGPT is `RR64` or `ZZ32`, so this store carries the whole check. The rung that builds it (S4a, section 8) runs the check on the same host against its base, as P-30 asks.
- **Walk's strong atomicity stays.** Once an element has a cell, an access outside a transaction goes through the cell, whose read aborts an active writer and whose write aborts the readers and the writer (`ReferenceCell.java:163-171`, `:134-140`). An element without a cell has no transactional reader or writer to abort. So walk keeps its 0 of 300 on R-948's program (R-948's notes).
- **Nested transactions** come with the cells (F-466).

Walk has no unboxed arithmetic, so its store boxes at every read and unboxes at every write, as `getRR64` does today.

### 6.3 Multi-slot element types under walk

Walk's values are objects; a CC64 element is an `FObject`. A `double[]` layout under walk would need a CC64 object made at every read and its fields read at every write. What parity needs is the semantics, not the layout. So for an element type whose representation has more than one slot, the recommendation (open question Q6) is: walk's boxed `AtomicArray`, with the flat semantics: each cell starts holding the type's zero value, and `init` assigns, as `put` does. One cell per element keeps each element indivisible under walk. The compiled path promises that for racy programs only if the curator's answer to Q4 says so (section 5.3); until then a parity test must not rely on either side of that difference, and the difference itself is part of the question that goes to him (the consistency review, A4).

**The zero value is made once for each store, not at each read.** The first version of this section said that no walk code makes a value object from its slots, and then needed one such value, the zero, for each store: the consistency review found the contradiction (its B7). The resolution:

- Walk makes values of a program's value type all the time, by running its factory. But the zero value is not the factory's value at zero arguments: for a value object with a field declared in its body, the factory computes that field, and the flat store's zero holds all-zero bits in it (section 4.4). So walk must make the zero field by field, each declared field, body fields included, set to its own zero, recursively, without running the factory's body.
- Whether walk can make an `FObject` from given field values without running its constructor was not traced. Rung S4b traces it, and builds the one function that makes a type's zero, with a walk test that the zero of `CC64` and of a value object with a body field equals, by `SEQV`, the compiled flat store's unwritten element.
- If the curator answers A1 with 3f, no zero value is needed under walk or compiled, and this part goes.

### 6.4 How walk chooses the store

The compiled path chooses by the element type's representation, at the loader's stamping (P-192). Walk runs the same library text, so it must see the same mark, the store's type at its element type (the store's api, the consistency review's B2), and ask the same table. That walk must never choose by a type's name is this document's reading of P-192, which speaks of the class loader, applied to walk by the same reason.

**Whether walk's operation sees the static argument: traced in the code, no run.**

- Walk applies a native body in `FunctionClosure.applyInnerPossiblyGeneric`, which calls `((NativeApp) def).applyToArgs(args)` with the argument values only (`interpreter/evaluator/values/FunctionClosure.java:188-192`). `NativeApp.applyToArgs` takes a `List<FValue>` (`interpreter/glue/NativeApp.java:175`), and `NativeFn1` passes its one value on (`interpreter/glue/NativeFn1.java:28-32`). `NativeApp` exposes the declaration's static parameters (`NativeApp.java:119-121`), which are names, not their values at a call.
- The values are bound in the instance's environment: a generic function's instance is made by `FGenericFunction`'s factory, which binds its static parameters in a new environment and makes the closure over it (`interpreter/evaluator/values/FGenericFunction.java:108-114`), and the closure answers that environment (`FunctionClosure.getEnv`, `:231`).
- So the element type is in the closure's environment, and does not reach the operation.

**The design.** A native base class for an operation that needs its static arguments, whose `applyToArgs` also receives the closure's environment; `FunctionClosure`'s native branch passes `getEnv()` when its native is of that class. The store factory's operation reads `E` from the environment and asks walk's front of the table (below). A walk test first: a store factory generic in `E`, called at `RR64`, `ZZ32`, `CC64` and `String`, answers a store of the matching kind.

**Walk's front of the table.** The table's run-time core reads JVM descriptors and records (document 1, section 2.5); walk's types are `FType`s. Walk's front maps an `FType` to the table's layout: a built-in number type to its row, a `value` object type to its fields' layouts, its body fields included, recursively, and every other type to "boxed". It is a second front over the one table's rule, as document 1 plans (its section 2.5). A test asserts that walk's front and the compile-time front give the same layout for `RR64`, `ZZ32`, `Boolean`, `CC64`, a value object with a body field, `String`, and a value object with a `ZZ` field. It lands in rung S4a, with walk's one-slot store that first uses it (section 8).

### 6.5 The parity tests

Each runs as a walk test (`ProjectFortress/tests/…Walk.fss`) and as a compiled test on the one library (`ProjectFortress/one_library_tests/`, or `compiler_tests/` once the switch-over moves them), with the same asserts, at one thread and at four:

- **P1, unwritten reads zero**: an `RR64`, a `ZZ32` and a `Boolean` array, and a CC64 array, made and read before any write: `0.0`, `0`, `false`, `CC64(0.0, 0.0)` by `SEQV`. The boxed `String` array beside them still raises.
- **P2, a second `init` wins**: R-466's reproducer at `RR64`, `ZZ32`, `Boolean` and CC64, mutable and immutable. `ArrayInitOnceWalk.fss`'s `ZZ32` lines change with it (section 4.4).
- **P3, a block's writes revert together**: an `atomic` block writes CC64 elements and an `RR64` element, then throws; after it, every element holds its old value. A nested block's writes reach the outer block, and revert with it.
- **P4, a block reads its own write, and its parent's**, as `ArrayStoreJUTest.testInsideATransaction` checks for the boxed store.
- **P5, four tasks add into one element inside `atomic`**: an `RR64` element and a CC64 element (both slots added), 4 × 2,000 adds; the sums exact.
- **P6, partitioned parallel writes**: a parallel `for` over a range longer than the grain knob (F-506) writes distinct elements of an `RR64` and a CC64 array; the values read after the loop equal a sequential computation, exactly.
- **P7, bits round-trip**: `-0.0` and a `NaN` stored and read back, compared by `SEQV` (the bits), on both paths.

## 7. Tests, piece by piece (test first)

Each piece's tests are written and seen failing through the harness before the piece is built (the `fortress-repo` skill's rule). JUnit tests follow `compiler/runtimeValues/ArrayStoreJUTest.java`'s pattern: a pool of the compiled runtime (`onPool`), a body run as a compiled block runs (`atomic`).

**The flat store classes and the transaction's element slots** (JUnit, compiled runtime only; no loader):

- outside a transaction, on a thread of no pool and on the pool: `put`, `get`, `init` at widths 1 and 2 and on a `MixedStore`; an unwritten element reads zero; a second `init` writes and answers `true`; an index past the end raises `ArrayIndexOutOfBoundsException`, also for a transactional write (checked before it is buffered);
- inside a transaction: a write is read back by the same block and by a nested one; it is invisible to a reader outside until the commit; an aborted block writes nothing; an exception leaves no slot written; a nested block's commit hands the whole element to its parent;
- validation by bits: a block that read `0.0` aborts and runs again when another commit stores `-0.0` meanwhile; a block that read a `NaN` commits when the global lock moves for an unrelated commit (it does not loop);
- four tasks at four threads add into one two-slot element inside `atomic`, each adding to both slots: both slots equal the exact sum, every round;
- the count of live transactions: on a fresh pool it reads 0 and the answer is "no transaction"; inside a block, and inside a task forked inside one, it reads at least 1 and the answer names the block's transaction; after the block, 0 again, also after a block that aborted and ran again, after one that threw, and after a nested one; a `StackOverflowError` thrown inside `endTransaction` (made by a test hook) lowers it once, not twice.

**The cells' log** (JUnit, over small test cells that implement `FlatCell`, before document 1's cell classes exist):

- a one-slot `D` cell read and written inside a block, nested and not; its write invisible outside until the commit; reverted by an exception;
- validation by bits at a cell: a block that read `0.0` runs again when another commit stores `-0.0`; a block that read a `NaN` commits;
- four tasks at four threads add into one `D` cell inside `atomic`: the exact sum, every round;
- a two-slot `D` cell: both slots commit together, and revert together on an exception; reader tasks that read the cell whole outside a transaction while a writer commits `(k, k)` never see two different slots (M1'), as for an element (below);
- a cell that still holds a box keeps today's identity rule (a `MutableFValue`'s tests stay green).

**The question once per method** (bytecode, as `compiler/codegen/LocalTransactionCheckJUTest` checks the locals' question; and runs):

- each call of a stamped accessor makes one call of the store's helper, which asks the question once; no helper is called in a task's `compute()` before `setTask`;
- called inside an outer `atomic` block, a stamped accessor's writes revert with the outer block (as `compiler_tests/LocalRevertsInAtomicCompiled` checks for locals).

**The multi-slot read outside a transaction (I6)** (JUnit, a race test): a writer task commits `(k, k)` into a two-slot element in a loop, `k` rising; reader tasks read the element whole outside a transaction and count each read whose two slots differ. With M1' the count is 0 in every run. Without it, a run can show a count above 0; the test cannot prove absence, so it runs for a fixed number of commits, as the suites run each race test once.

**Walk's one-slot store, its front and its static argument** (rung S4a): a JUnit test that walk's front of the table and the compile-time front give the same layout for the types of section 6.4; a walk test that a store factory generic in `E` answers a store of `E`'s kind at `RR64`, `ZZ32`, `CC64` and `String`; a walk test that an element first touched by a block keeps its committed value when that block aborts (the constructor for a committed value); a walk test of four tasks writing distinct elements of one stripe and of different stripes, every value kept; the parity tests P1, P2, P3, P4, P5 and P7 at the one-slot types. And the walk check of microGPT on the same host against its base, as P-30 asks.

**Walk's multi-slot semantics** (rung S4b, walk tests): the parity tests P1 to P7 at `CC64`; a walk test that the zero of `CC64` and of a value object with a body field equals, by `SEQV`, the compiled store's unwritten element (only if 3e stands).

**The question's cost** (rung L4a, measured, not a test): C5's and C4's steps with the question at each accessor call against a scratch variant with none, in paired rounds at one and four threads (section 4.1).

**The paths end to end**: `cc64-stress/CC64MandelbrotStored.fss` compiled and under walk, asserting as it does now, on the flat store (it uses unwritten-then-written arrays and parallel writes); microGPT's quick checks 7 of 7 on both paths with the goldens' lines unchanged, as every probe of the store did (`perf-probes/unboxing-slice3/REPORT.md`, section 4).

**Arrays made inside a transaction** (if Q5 is taken): an `atomic` block makes an array, writes it, and throws; the exception carries the array, whose elements hold the writes (`atomic.tex:63-70`); on both paths, at both stores.

## 8. The rungs, with rough sizes

The folder's one rung table, `00-rungs.md`, written by the writer of documents 1 and 2 after the consistency review (its B1), places these rungs among the others, each item in one rung; where it and this section differ, it wins. Each size here is this document's estimate, in rungs. A rung cannot build on another rung of its own batch (PLAN, "The principle for the batches").

- **S1, the flat store classes and the transaction's element slots** (sections 2.3, 3.1 to 3.4, the count of section 4.1, the semantics of section 4.4). Java only: `Transaction.java`, the new classes and the `FlatElements` interface in `compiler/runtimeValues/`, their JUnit tests. Nothing uses the classes yet, so it lands no gain and changes no program. It needs document 1's C1, whose list of kinds it reads, and **it waits for the curator's answer on 3e** (section 1): 3e or 3f is the store's read semantics. About 1 rung.
- **The cells' log** (section 3.5): the same rules over the `FlatCell` interface, with its JUnit tests, land in document 1's rung of cells (the rung table's C7a), which depends on S1. They add no rung here.
- **S2, the flat store in the stamped instances, with the question once per method and the plain write** (sections 2.5, 4.1, 4.2, 4.6). Every stamped class whose field has the store's type at a flat element type gets the flat store for that type's layout. The store's helpers, one overload for each flat store class, ask the question and access plainly; the stamped accessors call them through the native-binding template. It needs S1, the store's api rung (the consistency review's B2) and document 2's layout rung, of which it is the store half, about 0.5 rung on top of it. Measured against the boxed store on C4, C5 and the stored stress program in that rung, with the reads unboxed, as PLAN's order asks; the question's cost on C5 and C4 is measured there too (section 4.1). The removal of the hand-written `RR64` path (section 2.3) goes there.
- **S3, multi-slot elements end to end** (sections 2.2, 4.3, 5.3). CC64 arrays stamped with two slots of kind `D`; I6's check (M1', if Q3 is so answered) with its race test; the stored stress program on it, measured. It needs S2, and the curator's answer to Q4 (section 1). About 1 rung, inside document 2's multi-slot layout rung.
- **S4a, walk's one-slot store** (sections 6.2 and 6.4). Walk's flat store for one-slot kinds, with its cells and striped locks; its choice through walk's front of the table; the native base class that receives the closure's environment; the walk check measured against P-30. It needs the store's api rung (B2), S1 and document 1's table rung. About 1 rung.
- **S4b, walk's multi-slot semantics** (sections 6.3 and 6.5). Walk's boxed store with the flat semantics for multi-slot types; the zero of a type, field by field (only if 3e stands); the parity tests at `CC64`. It needs S4a and S3. About 1 rung.
- **S5, arrays made inside a transaction** (section 5.4, Q5). Both stores, both paths. About 1 rung, after S2 and S4a.

In all about 5.5 rungs (the sum of the estimates above), of which S2 and S3 lie inside document 2's layout rungs; the rung table counts them there, once. The store's api (B2) is not counted here.

## 9. What this document asks of documents 1 and 2

- **Of the table (document 1):** for each element type, its ordered slots with their kinds, its zero (every slot all-zero bits), and the code that makes its box from its slots and opens a box into its slots (document 1, section 2.5, holds these). The conversion of slots to the transaction's `long[]` bits is a fixed rule by kind (section 3.2). It stands once in the table's list of kinds (document 1, section 2.5), which the store's and the cells' code of rung S1 calls. So S1 lands after C1.
- **Of the loader's pass (document 2):** the store's helpers, one overload for each flat store class of one kind and an accessor class for each layout of several slots, which the native-binding template calls from the stamped accessors, with no method's name in a rule (the consistency review, B12). The helpers hold the semantics' code: the question at each call, with the count of live transactions first (section 4.1); the access mode in this one place (section 4.2, condition 2); inside a transaction, the element slots (section 3); for a multi-slot element read whole outside a transaction, the check of section 4.3. Any pass that ever copies a helper or an accessor into a caller asks the question once at that caller's entry, never carried across an `atomic` block of the caller (I3). Rung L4a measures the question's cost on C5's and C4's steps (section 4.1). Document 2, section 4.1, holds all of these.

## 10. Open questions, each with a recommendation

Each is the coordinator's to confirm, unless it says that it goes to the curator.

- **Q1, the multi-slot layout: interleaved or planar?** Recommendation: interleaved, one Java array per kind, an element's slots side by side (section 2.2); document 2 agrees (its Q1). Planar only if a measurement on the stored stress program shows a gain beyond the rounds' spread, and then the switch goes to the curator, since it reads P-192's "an array's unboxed layout follows its element type's representation" anew (the consistency review, A3).
- **Q2, a method that opens `atomic` blocks.** Withdrawn: moot under document 2's Q4, which copies no code (section 4.1).
- **Q3, a whole multi-slot element read outside a transaction against a commit (I6).** Recommendation: M1', the check of a store's `txWritten` mark after the read, and the sequence-lock read where it is set (section 4.3); measured on the stored stress program in S3. If its cost lies beyond the spread, M3 goes to the curator as a decision not taken.
- **Q4, racing non-transactional writes of one multi-slot element, racing `init`s included.** Goes to the curator, before rungs C7a and L4b; one answer covers elements, cells and `var` fields (section 5.3, with this document's weighing there).
- **Q5, arrays made inside a transaction (`atomic.tex:63-66`).** Recommendation: a test first that shows the departure on both paths, then rung S5, which accesses such a store directly in the transaction that made it (section 5.4).
- **Q6, walk's store for multi-slot element types.** Recommendation: walk's boxed `AtomicArray` with the flat semantics, its zero made once for each store, field by field (section 6.3). 4b names a `double[]` store; this narrows it to one-slot kinds.
- **Q7, how walk sees the element type when it makes a store.** Recommendation: a native base class that receives the closure's environment, where the static arguments are bound (section 6.4, traced in the code). The store's api, which carries the element type in the store's type, is the consistency review's B2.
- **Q8, the plain write before or after the strong-atomicity repair's way** (the memory-model review's question 2). Recommendation: build the plain write now, in S2, in one helper (section 4.6).
- **Plain against opaque access.** Recommendation: plain, on four conditions (section 4.2). It is the coordinator's to confirm. It bears on microGPT's speed (F-498), so under the coordinator's rule for consequential choices it lands with its default and is asked.
- **3e against 3f.** With the curator, before S1 (section 1; review-queue item 675).

## 11. Findings for the record

- **A multi-slot element can be torn for a program that follows the discipline** (section 4.3): a commit writes its slots one by one, and a plain reader outside `atomic` can see half of it. Inferred, no run; it exists only once a flat multi-slot store exists, so no row is due before S3. The memory-model review's "Reads outside a transaction need nothing from the repair" holds for single-slot elements only.
- **Walk's native operations receive no static argument** (section 6.4): `FunctionClosure.applyInnerPossiblyGeneric` passes the argument values only, while the instance's environment binds the static parameters. Read in the code, no run.
- **Writes to an array made inside a failed `atomic` block are discarded on both paths**, against `atomic.tex:63-66` (section 5.4). Shown by runs since 2026-12-18, for a `var` field of an object made in the block too: R-1532 (walk) and R-1533 (the compiled path).
- **F-466's limits name `interpreter/evaluator/transactions/AtomicFTypeArray.java` as walk's array elements' records**; no other file names that class except `ReadRecord.java` (grep of `AtomicFTypeArray` under `ProjectFortress/src/`), and walk's store is `AtomicArray`, a `ReferenceCell` for each element (`interpreter/glue/prim/JavaArrayStoreObject.java:35-38`). The entry's pointer is wrong; read in the code.
- **C5 opens `atomic` blocks while it reads its data**, through the library's file generators (`explorations/run-c5/fable/src/MicroGptData.fss:13`; `Library/FileSupport.fss:152`, `:183-186`, `:221-225`), where C4 reads with `readLine` and opens none. Read in the code, not run. So a run-time rule that keys on "no block was ever opened" serves C4 and not C5; the count of live transactions replaces it (section 4.1).
- **`ArrayInitOnceWalk.fss`'s `ZZ32` asserts change** once walk's `ZZ32` arrays take the flat semantics (section 4.4): a changed line of a revival test, a point for the rung's report.
