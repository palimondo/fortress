<!-- The one rung table of the representation work (P-192, P-191): every rung of design documents 1 to 3, with fork 7's views protocol and fork 8's residue, each item of work in exactly one rung, with its dependencies under the batch rules, its earliest batch, the curator's answers that it awaits, the declarations that it shares with another rung, and its size, counted once; it is authoritative over the rung sections of documents 1, 2 and 3. Written on 2026-12-13 by an Opus worker for the coordinator, from `main` at `7584d88f11` and document 3 as revised at `e29e8afd38`, to answer item B1 of `reviews/representation-design-review-2026-12-13.md`, from documents 1 to 3 as they stood then and the review; read only: nothing was built or run. Every size is an estimate in rungs unless it names a measured prototype. Paths are under `explorations/` unless they start with `Library/` or `ProjectFortress/`. -->

# The rungs of the representation work

This table holds every rung of documents 1, 2 and 3 of this folder, and two pieces that no document held before: fork 7's views protocol (option 7a) and fork 8's residue (options 8i, 8l and 8h), which review-queue item 661 places inside these documents. Each item of work is in exactly one rung. The documents keep their rung sections, which say what each rung holds in their own terms; where they and this table differ, this table holds.

## The rules that the table keeps

- **The batch rules** (`coordinator/PLAN.md`, "The principle for the batches"): a rung cannot build on another rung of its own batch; and two rungs of one batch may not change the same declaration.
- **Dependencies.** "Depends on" lists every rung whose landed work this rung builds on. A rung's earliest batch is one more than the latest earliest batch among its dependencies; a rung with none can go in batch 1. A planner may put a rung later, never earlier.
- **Shared declarations.** Where two rungs could fall in one batch and change one declaration, one of them is made to depend on the other, and the column "shares" says so.
- **Fork 5's order** (the coordinator's determination, item 661): the arithmetic first, then the store with unboxed reads. The store alone makes the step slower (F-497), so no store rung lands before the reads that it serves.
- **Producers with consumers** (document 1, section 3.4): a type's locals are unboxed in the rung that unboxes its operators. So the rungs split by kind of type (one slot, several slots), never by rule.

## The table

Earliest batch: B1 is the first batch of this work. "Awaits" names the answers of the curator that the review puts to him (A1 to A4 of the review, section 1) before the rung lands.

| rung | content | doc | depends on | earliest batch | awaits | shares | size |
|---|---|---|---|---|---|---|---|
| **SA, the store's api** | `JavaArrayStore[\E\]`, generic and exported, its `get`, `put`, `init` native bindings at `E`; `makeJavaArrayStore[\E\](n)`; `PrimitiveArray` and `PrimImmutableArray` hold `JavaArrayStore[\T\]`; the checker's reading of a binding's type parameter against Java `Object`; walk's glue; boxed on both paths, no change of representation | 2, §4.4 | none | B1 | | | 1 |
| **C1, the table** | the one table class in `Unbox.java`'s role; the five copies read it; the layout record in each value object's class; layouts of zero slots | 1, §2 | none | B1 | | | 1 (400 to 700 lines) |
| **S1, the flat stores and the element slots** | document 3's `FlatStore` classes and the transaction's `ElementSlot`, with validation by bits; the count of live transactions that the question reads first; 3c and 3e | 3, §2 to §4 | none | B1 | A1 (S1 builds 3e) | | 1 (document 3) |
| **LT, task classes stamped** | the task classes of a generic declaration named and stamped with its static arguments, so that a forked arm reaches stamped entries | 2, §3.7 | none | B1 | | | 1, soft |
| **L1, the hook and the trigger** | the hook in `readAndExpandGenericThing`; the trigger by representation; the record reader; the verification check after the pass | 2, §2 | C1 | B2 | | | 0.5 (slice 3's hook: two calls, measured) |
| **C2a, one-slot arithmetic** | unboxed entries by flatten (both forms) and the native-binding template, with G, M and Z's general form, at every one-slot type | 1, §3, §4.1 to §4.2, §5 | C1 | B2 | A3, for its measurement on the arithmetic stress program | | 1, soft (slice 2: 511 lines at two types, measured) |
| **S4a, walk's one-slot store** | walk's flat store for one-slot kinds, with its cells and striped locks; its choice through walk's front of the table; the native base class that receives the closure's environment; walk's microGPT check measured against P-30 | 3, §6.2, §6.4 | SA, S1, C1 | B2 | A1 | | 1 (document 3) |
| **C2b, multi-slot arithmetic** | the same rules at every value type of several slots or none: static entries over a receiver's slots, construction as slots, field selection, multi-slot locals and parameters, `()` results as `V`; multi-slot results as boxes until C4 | 1, §3, §4.1, §4.2 | C2a | B3 | A3 | | 1, soft |
| **C3, static choice and dispatch** | the one choice function; static choice at leaf types; dispatch methods' flat positions and arms; the arms data beside each dispatch | 1, §4.4 to §4.5 | C2a | B3 | | `OverloadSet.java`, with L2a | 1, soft |
| **L2a, one-slot rules in stamped code** | rule a by the choice function; c with i; p; stack instructions of `D` and `J` rewritten by word count | 2, §3.1 to §3.3, §3.5 | L1, C2a, C3 | B4 | | the pass, with L3a | 1 (slice H: 556 lines of code, measured) |
| **C4, the carrier** | multi-slot results by a carrier that the caller passes; tuples as results; the loader's carrier classes | 1, §4.3, §4.8 | C2b | B4 | | `CodeGen.java`, with C6: call sites and results against object declarations; a planner checks that no declaration is in both | 1, soft |
| **C6, fields** | flat immutable fields, a value object's own class, body fields, `make$u`, `SEQV`'s reader by bits | 1, §4.6 | C2b | B4 | | `CodeGen.java`, with C4 | 1 |
| **L3a, entries in stamped classes** | unboxed entries and bridges in stamped classes, interfaces and springboards, both flatten forms; the code generator's entries in classes at flat instances of traits; the general read through stamped interfaces | 2, §3.4, §3.6; 1, §4.11 | L2a, C2b, C4, LT | B5 | | the pass, with L2a (L3a after it) | 1, soft |
| **C5, closures** | arrow interfaces' unboxed `apply`, abstract and wrapped arrows (the loader's synthesis), closures (the code generator) | 1, §4.9 | C2b, C4 | B5 | | | 1, soft |
| **C7a, cells** | captured cells and `var` fields of every layout; their transaction log by bits, document 3's `FlatCell` with its typed entries (its section 3.5); the whole-read check of multi-slot cells after a fence | 1, §4.6, §4.7; 3, §3.5 | C6, S1 | B5 | A4 | | 1, soft |
| **C7b, tasks and tuple classes** | task captures and arm results flat; the tuple classes' flat fields (the loader's synthesis) | 1, §4.8, §4.10 | C6, C4 | B5 | | | 1, soft |
| **F8l, the inlinable bounds check** | the three `offset`s written so that C2 inlines them; the check and its error kept | 2, §9 | L2a | B5 | | | 1 (the array review's estimate) |
| **L4a, the one-slot store** | the store's type at a flat `E` represented by document 3's store class; the store's natives through the template at stamping; the immutable arrays; the hand-written `RR64` path removed; the question's cost measured on C4 and C5 | 2, §4; 3, §2.5, §4.1 | L3a, SA, S1 | B6 | A1 | the pass, with L2b (L2b after it) | 1 (document 3's S2 inside it; slice 3's L: 266 lines, measured) |
| **F8i-a, the typed index's type** | the index value object of a static range, its checked conversion, the subscripts and `put` at ranks 1 and 2 | 2, §9 | L3a, F8l | B6 | | | 1 (half of the array review's 2 to 3) |
| **C8, the remaining types** | `ZZ64`, `NN32`, `NN64`, `RR32` and `Char` through every rule, mostly tests | 1, §9 | C5, C7b | B6 | | | 0.5 |
| **L2b, multi-slot values in stamped code** | locals and cells of a multi-slot `T`; multi-slot values on the stack moved into locals | 2, §3.5 | L4a, C2b, C4 | B7 | | the pass | 1, soft |
| **S5, arrays made inside a transaction** | document 3's section 5.4, on both stores and both paths | 3, §5.4 | L4a, S4a | B7 | | | 1 (document 3) |
| **V7, the views protocol (fork 7's 7a)** | a matrix, a view included, answers its store, offset and strides; the product's leaf reads through it where its operands answer | 2, §3.6 | L4a, SA | B7 | | `Library/FortressLibrary.fss`'s `Matrix` | 1 (the array review's estimate) |
| **F8i-b, the typed index's reach** | ranges and `indices` that yield the type; the tabulators' signatures; the vocabularies' loops | 2, §9 | F8i-a | B7 | | `Matrix`'s declarations, with V7: if both change one, F8i-b goes after V7 | 1, soft |
| **L4b, the multi-slot store** | `CC64` arrays of width 2; document 3's whole-element check (M1'); the layouts measured against each other at `CC64` | 2, §4.2; 3, §4.3 | L2b, L4a | B8 | A1, A3, A4 | | 1 (document 3's S3 inside it) |
| **L3b, stamped fields** | a stamped class's own fields of a flat `T`, flat | 2, §3.4 | L4b, C6 | B9 | | the pass | 0.5 |
| **S4b, walk's multi-slot semantics** | walk's boxed store with the flat semantics for multi-slot types; the trace of whether walk can build a value object from its slots, for the zero of a type, field by field, only if 3e stands; the parity tests at `CC64` | 3, §6.3, §6.5 | S4a, L4b | B9 | A1, A4 | | 1 (document 3) |

**8h has no rung.** C2's removal of the range checks of a stamped loop needs `int` counters (L2a), plain access (L4a) and the sizes that stamping writes in as constants. L4a measures it (document 2, section 9).

### Later, and optional

| rung | content | doc | depends on | size |
|---|---|---|---|---|
| C9, `SEQV` slot by slot | `SEQV` of a flat static type compiled by bits | 1, §6 (Q7) | C6 | 0.5 |
| C10, the wrapper folded | the `native.` wrapper folded into the declaration's boxed entry | 1, §5 (Q8) | C2a | 0.5 |
| L6, p across loops | boxes carried across a loop's back edge, by a dataflow over the method | 2, §3.3 | L2b | 1, soft |

## The totals, counted once

- **The table's rows:** 25.5 rungs (the sum of the 27 rows above), of which 11 rows are marked soft. Read the total as 25 to 31 rungs (estimate): a soft row can grow by half.
- **By document:** document 1's C rows, 9.5; document 2's L, LT, SA, V7 and F8 rows, 12; document 3's S rows, 4 (S2 and S3 counted inside L4a and L4b, not again).
- **Against the earlier estimates:** documents 1 and 2 gave 13 to 18 rungs, document 3 4.5 to 5.5 with half a rung inside L4, the array review 1 rung for 7a and 3 to 4 for fork 8 (its section 10): about 21 to 28 in all. This table lies in the upper part of that range and above it, by its two new rows, SA (the review's item B2) and LT (item B14); the splits of C2, L2, L3, L4, C7 and S4 add no work.
- **The optional rows:** 2 rungs more.

## The batches, as the dependencies allow

The earliest batches give at most nine batches, along the chain C1 → C2a → C3 → L2a → L3a → L4a → L2b → L4b → L3b and S4b. Each batch's rows can share a batch:

- **B1:** SA, C1, S1, LT. They change no declaration in common (the review, section 5, for SA, C1 and S1). S1 waits for A1.
- **B2:** L1, C2a, S4a.
- **B3:** C2b, C3.
- **B4:** L2a, C4, C6.
- **B5:** L3a, C5, C7a, C7b, F8l.
- **B6:** L4a, F8i-a, C8.
- **B7:** L2b, S5, V7, F8i-b.
- **B8:** L4b.
- **B9:** L3b, S4b.

**Where the gains land, measured on the prototypes where one exists:**

- C2a and C2b: code written at a flat type, the arithmetic stress program and the programs' own `RR64` code; not measured.
- L2a with C2a's Z: the library's generic code; on the prototypes, 30 % (C4) and 23 % (C5) off the step against the layout alone, and with p 33 % and 30 % off the floor F1, at one thread, every round (measured: `perf-probes/unboxing-sliceH/REPORT.md`, sections 1 and 11, on names that the general forms replace).
- L4a: the store's reads; the sized-bounds probe's leaf with plain access and `int` counters took 50 % and 44 % off its floor (measured, on rule r's named classes: `reviews/array-design-decisions-2026-12-12.md`, section 3).
- L4b: the stored stress program.

## What changed against the documents' own tables

- **L4 and doc 3's S2 and S3.** L4a holds S2's work and L4b holds S3's; doc 3's S2 and S3 are no rows of their own.
- **L5 and doc 3's S2.** L5 is gone. The immutable arrays are in L4a, since the store's rule reaches every stamped class whose field has the store's type (document 2, section 4.1). The removal of the hand-written `RR64` path is in L4a, as doc 3's S2 had it.
- **L3 and C5, C7.** The arrows are in C5 alone; the tuple classes' flat fields in C7b alone; L3a holds no synthesised class.
- **L3's dependencies.** Document 1 said C2 and C4, document 2 said L2, C2 and C4. L3a depends on L2a, C2b, C4 and LT: on L2a because both change the pass, on LT so that forked arms reach its entries.
- **L2 after C3.** The arms data that rule a reads is written in C3, and C3 changes `OverloadSet`; L2a comes after it (the review, B9).
- **S4 beside S2.** Doc 3's S4 "can run beside S2" broke the batch rule, since S2 lay inside L4 and L4 built the mark that S4 needs. With the store's api in its own rung SA, S4a depends on SA, S1 and C1 only, and S4b on L4b for its parity tests.
- **The splits** (the review, B14): C2 by kind of type; L2 by kind of type; L3 into the entries (L3a) and the stamped fields (L3b), the task classes made a rung of their own (LT); L4 by kind of type; C7 into cells and tasks; S4 into its two halves. Document 3 owns S4's content; the split here is this table's.
