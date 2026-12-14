<!-- The one rung table of the representation work (P-192, P-191): every rung of design documents 1 to 3, with fork 7's views protocol, fork 8's residue, the compiler architecture review's consolidation rungs and R-1477's frames fix, each item of work in exactly one rung, with its dependencies under the batch rules, its earliest batch, the curator's answers that it awaits, the declarations that it shares with another rung, how it is verified, and its size, counted once; it is authoritative over the rung sections of documents 1, 2 and 3. Written on 2026-12-13 by an Opus worker for the coordinator, from `main` at `7584d88f11` and document 3 as revised at `e29e8afd38`, to answer item B1 of `reviews/representation-design-review-2026-12-13.md`; updated on 2026-12-14 from `main` at `2dec161091`, to place the consolidation rungs of `reviews/compiler-architecture-review-2026-12-14.md` (its section 4) under the coordinator's determinations of that day. Read only: nothing was built or run; the declarations named were read in the code at that commit. Every size is an estimate in rungs unless it names a measured prototype. Paths are under `explorations/` unless they start with `Library/` or `ProjectFortress/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The rungs of the representation work

This table holds every rung of documents 1, 2 and 3 of this folder, and these pieces besides:

- fork 7's views protocol (option 7a) and fork 8's residue (options 8i, 8l and 8h), which review-queue item 661 places inside these documents;
- the consolidation rungs K1 to K5 and the widening of C1, from the compiler architecture review (below, AR), its section 4.1;
- F1477, R-1477's frames fix, from AR, section 4.2, sized by the verifier dossier (below, the dossier: `reviews/verifier-class-version-dossier-2026-12-14.md`).

Each item of work is in exactly one rung. The documents keep their rung sections, which say what each rung holds in their own terms; where they and this table differ, this table holds. "The consistency review" is `reviews/representation-design-review-2026-12-13.md`.

## The rules that the table keeps

- **The batch rules** (`coordinator/PLAN.md`, "The principle for the batches"): a rung cannot build on another rung of its own batch; and two rungs of one batch may not change the same declaration.
- **Batch B0** (the coordinator's determination of 2026-12-14, from AR, section 4.1): K1 alone, before B1. K1's ~107 call lines that choose a descriptor's form lie in dozens of `CodeGen` and `OverloadSet` methods, so it would share a declaration with almost any compiler rung. The representation rungs keep their order and their batch letters; each batch now runs one batch later in time.
- **Dependencies.** "Depends on" lists every rung whose landed work this rung builds on. A rung's earliest batch is one more than the latest earliest batch among its dependencies; a rung with none can go in B1. A planner may put a rung later, never earlier.
- **Shared declarations.** Where two rungs could fall in one batch and change one declaration, one of them is made to depend on the other, and the column "shares" says so. A declaration shared with K1 is named too, though B0 keeps K1 apart.
- **Fork 5's order** (the coordinator's determination, item 661): the arithmetic first, then the store with unboxed reads. The store alone makes the step slower (F-497), so no store rung lands before the reads that it serves.
- **Producers with consumers** (document 1, section 3.4): a type's locals are unboxed in the rung that unboxes its operators. So the rungs split by kind of type (one slot, several slots), never by rule.
- **Consolidate before extending** (AR, section 0): where a representation rung extends a decision that today's code makes in several places, a consolidation rung first makes the places one, and the representation rung depends on it.

### How each rung is verified

- **A representation rung** ("tests" in the column): the tests that its document's section writes first, seen failing before the change, as P-102 asks; then the suites, the gate as the batch runs it.
- **A consolidation rung** ("oracle" in the column; K1 to K5, and C1 for its places): it changes no behaviour, so two things hold.
  - **The byte oracle** (AR, section 3.1). The rung's base build and its head each compile the prelude, the one library, both `CC64` stress programs and the three quick checks into caches that start empty, and run the programs at one thread. Then:
    - every jar of `bytecode_cache` and `nativewrapper_cache`, and every stamped class of each run's `expanded.jar`, is compared entry by entry with AR's `jarcmp.py` (its appendix): the set of entry names, then each entry's bytes. Raw jar files are not compared: each entry carries the time of its writing (`runtimeSystem/ByteCodeWriter.java:33`), so two equal compiles give different files (AR, sections 3.1 and 3.3);
    - the sorted `Fail over` lists of the verifier's logs must be equal: today F-521's seven classes;
    - each program prints `PASS`; the verdict is zero differing jars.
  - **The suites green.**
  - **Its test first** ("JUnit first" in the column): a JUnit test of the new single function, written first and seen failing, since the function does not exist yet; the oracle stands as the proof that nothing else changed. This is the coordinator's determination of 2026-12-14 under P-102 (`coordinator/BOOT.md` at `2dec161091`), which answers AR's question 2 of its section 7.
- **F1477** changes the frames of many classes, so the byte oracle cannot verify it. Its own measure is in its row.

## The table

"Awaits" names the answers of the curator that the consistency review puts to him (A1 to A4, its section 1) before the rung lands. "AR" cites the compiler architecture review by section.

| rung | content | doc | depends on | earliest batch | awaits | shares | verified by | size |
|---|---|---|---|---|---|---|---|---|
| **K1, flatten v0** | today's tuple spreading (F-378), written in six places of both layers (AR, §1.2), becomes one string-level function in the table's run-time core, which the loader can load; the ~107 call lines that choose a form by flags (`jvmTypeDesc`, `jvmBoxedTypeDesc`, `jvmBoxedTypeName`, `jvmTypeDescAsTrait`) name a role instead: a declaration's parameters, a result, a local, a field, a cast target, an interface position; `jvmMethodDesc`, "Clone of above", folded into `jvmTypeDesc`; today's exceptions as roles, not flags: the size-1 domain, a dispatch over joined parameter types, no spreading inside arrows (`runtimeSystem/InstantiationMap.java:234`, `:343`) | AR, §1.2, §4.1 | none | **B0** (determined) | | dozens of `CodeGen` and `OverloadSet` methods; `NamingCzar`'s `jvmTypeDesc`, `jvmSignatureFor`, `jvmMethodDesc`; `VarCodeGen`, `FortressMethodAdapter`, `Instantiater`, `InstantiationMap`, `MethodInstantiater`: hence B0 alone | oracle (the first across two builds: AR, §3.3; F-354); suites; JUnit first | 1.5, soft |
| **C1, the table** | the one table class in `Unbox.java`'s role; the eleven places of AR §1.1 read it (F-519): the five of document 1, §2.5, and here places 6 to 10, the run time's maps (`runtimeSystem/Naming.java:276-323`), the numeral emitters with `numeralTarget`, `CodeGen.NUMBER_CONVERSIONS`, the literal and condition boxes with `NamingCzar`'s constant pairs, the loader's size box (`runtimeSystem/MethodInstantiater.java:236-247`); place 11, the foreign tables, through K5; NamingCzar's maps filled from the table, their readers unchanged; K1's flatten taken into the table's run-time core; the layout record in each value object's class; layouts of zero slots | 1, §2; AR, §4.1 | K1 | B1 | | `jvmTypeDesc`'s visitor, possibly, with K1 (B0) | tests (document 1, §2.5); oracle, with one difference named: each value object's layout record; suites | 1.5 (the five places: 1, 400 to 700 lines; the six more: +0.5, AR §4.1) |
| **S1, the flat stores and the element slots** | document 3's `FlatStore` classes and the transaction's `ElementSlot`, with validation by bits; the count of live transactions that the question reads first; 3c and 3e | 3, §2 to §4 | none | B1 | A1 (S1 builds 3e) | | tests; suites | 1 (document 3) |
| **SA, the store's api** | `JavaArrayStore[\E\]`, generic and exported, its `get`, `put`, `init` native bindings at `E`; `makeJavaArrayStore[\E\](n)`; `PrimitiveArray` and `PrimImmutableArray` hold `JavaArrayStore[\T\]`; the checker's two readings of the store's bindings, in the one library's foreign table: `Object` read as `Any` (`NamingCzar.java:489`) where a binding declares `E`, and the helpers' `FortressArrayStore` read as the store's trait with no static argument (`:494`); walk's glue and walk's store object (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:55`); boxed on both paths, no change of representation | 2, §4.4 | none | B1 (it does not ride in B0: below) | | the one library's foreign table (`NamingCzar.java:468-497`), and `BuiltinPrimitiveRewriter.fn` if the reading of `E` must know the declaration: with K5 (K5 after it); `NamingCzar.extendsClauseToInterfaces` (`:905-912`), possibly, for walk's store object, with K1 (B0) | tests; suites | 1 |
| **K2, the pawn decided once** | one function answers whether a declaration's method carries `NON_OVERLOADED_TAG` (`NamingCzar.mangleAwayFromOverload`, `NamingCzar.java:946-949`), from one set keyed by the declaration and its instance; its 16 sites in 10 methods of `CodeGen` and `OverloadSet` call it, at the definition and at the call; the four sets become one, or views of one | AR, §1.3, §4.1 | none | B1 | | `generateCall`, `generateForwardingFor`, with K1 (B0) | oracle; suites; JUnit first | 0.5 |
| **K3, one template-parameter rule** | the three copies of the eight lines that give a generated class its static parameters and translation data, in `delegate` (`compiler/codegen/CodeGen.java:6909-6915`), function expressions (`:4979-4986`) and local functions (`:5135-5141`), become one function | AR, §1.11, §4.1 | none | B1 | | `delegate`, with LT (LT after it) | oracle; suites; JUnit first | 0.25 |
| **K4, one cell-access emitter** | the transaction-checked read and write of a mutable cell, emitted three times (`MutableStaticBinding`, `LocalMutableVar`, `MutableTaskVarCodeGen`: `compiler/codegen/VarCodeGen.java:314-400`, `:464-610`, `:665-790`), become one emitter, by how the cell is reached: a static field, a local, a task's field; it de-risks C2a's rule M | AR, §1.11, §4.1 | none | B1 | | `VarCodeGen`'s cell methods, where K1's roles reach their descriptor calls, with K1 (B0) | oracle; suites; JUnit first | 0.5 |
| **L1, the hook and the trigger** | the hook in `readAndExpandGenericThing`; the trigger by representation; the record reader; the verification check after the pass | 2, §2 | C1 | B2 | | | tests; suites | 0.5 (slice 3's hook: two calls, measured) |
| **C2a, one-slot arithmetic** | unboxed entries by flatten (both forms), K1's function extended, and the native-binding template, with G, M and Z's general form. Its rules fire at every one-slot type by its row, since P-192 leaves no type out by its name; the template serves the types whose bindings call their helper alone (`ZZ32`, `ZZ64`, `RR32`, `RR64`, `Boolean`). At `NN32`, `NN64` and `Char` the rewriter wraps the helper's call in transfer helpers (`compiler/BuiltinPrimitiveRewriter.java:132-156`), so their bindings keep the boxed path here: their template is C8's, after K5. **Note** (AR, §4.3): each unboxed entry's forwarder twin is added in the funnel, `generateForwardingFor` and `tupleElementsBridge`, not in each of the six forwarder analyses | 1, §3, §4.1 to §4.2, §5 | C1, K1, K2 | B2 | A3, for its measurement on the arithmetic stress program | | tests; suites | 1, soft (slice 2: 511 lines at two types, measured) |
| **K5, the binding readings through the table** | the six transfer helpers' names and readings, written three times (`NamingCzar.java:367-389` and `:499-510`; `BuiltinPrimitiveRewriter.java:176-193`), read from the table's base rows: `NN32` and `Char` as `I`, `NN64` as `J`; the two foreign tables (`NamingCzar.java:416-462`, `:468-497`), place 11 of AR §1.1, read the table's rows, the store's row as SA leaves it; `FortressMethodAdapter`'s round trip (`compiler/nativeInterface/FortressMethodAdapter.java:293-370`) asks the table | AR, §1.6, §4.1 | C1, SA | B2 | | the foreign tables and `BuiltinPrimitiveRewriter`, with SA (K5 after it); a planner checks that C2a's template changes none of K5's declarations | oracle; suites; JUnit first | 0.5 |
| **LT, task classes stamped** | the task classes of a generic declaration named and stamped with its static arguments, so that a forked arm reaches stamped entries; `delegate`'s set widened through K3's one function | 2, §3.7 | K3 | B2 (moved from B1, at AR's recommendation, §4.1) | | `delegate`, with K3 (LT after it) | tests; suites | 1, soft |
| **F1477, the frames fix** | R-1477's cause, `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:38-56`), which answers `java/lang/Object` where ASM cannot load a class, answers from a model of the class hierarchy that loads nothing, for the classes that the code generator writes (the dossier, §5.2, points 1 to 4). No representation rung needs it: the loader's pass keeps version 50 and `COMPUTE_MAXS` (document 2, §5). The raise of the version and the loader's stamped names (the dossier's point 5) are later work, not in it | AR, §4.2; the dossier, §5 | none | B1; placed in B2, beside L1 (determined) | | `getCommonSuperClass`; and `CodeGenClassWriter`, if the model needs a registry that the code generator fills (the dossier, §5.2, point 2): a planner checks it against C2a | the verifier's fall-back list from 7 (F-521) to 0 on the oracle's programs; suites; test first: one of the seven classes loaded at version 51, which fails today (the dossier, §5.3). Not the byte oracle: it changes frames | 1, soft (the dossier's first rung, §5.6) |
| **S4a, walk's one-slot store** | walk's flat store for one-slot kinds, with its cells and striped locks; its choice through walk's front of the table; the native base class that receives the closure's environment; walk's microGPT check measured against P-30 | 3, §6.2, §6.4 | SA, S1, C1 | B2 | A1 | | tests; suites | 1 (document 3) |
| **C2b, multi-slot arithmetic** | the same rules at every value type of several slots or none: static entries over a receiver's slots, construction as slots, field selection, multi-slot locals and parameters, `()` results as `V`; multi-slot results as boxes until C4 | 1, §3, §4.1, §4.2 | C2a, K1 | B3 | A3 | | tests; suites | 1, soft |
| **C3, static choice and dispatch** | the one choice function; static choice at leaf types; dispatch methods' flat positions and arms; the arms data beside each dispatch. **Note** (AR, §4.3): the arms data is derived from `generateCall`'s own `TypeStructure` arrays (`compiler/OverloadSet.java:1140-1225`), the objects that emit the `instanceof` tests, and `membersUnderAssumptions` goes through the one choice function where it applies; no chooser is built beside them | 1, §4.4 to §4.5 | C2a, K2 | B3 | | `OverloadSet.java`, with L2a | tests; suites | 1, soft |
| **L2a, one-slot rules in stamped code** | rule a by the choice function; c with i; p; stack instructions of `D` and `J` rewritten by word count | 2, §3.1 to §3.3, §3.5 | L1, C2a, C3 | B4 | | the pass, with L3a | tests; suites | 1 (slice H: 556 lines of code, measured) |
| **C4, the carrier** | multi-slot results by a carrier that the caller passes; tuples as results; the loader's carrier classes | 1, §4.3, §4.8 | C2b, K1 | B4 | | `CodeGen.java`, with C6: call sites and results against object declarations; a planner checks that no declaration is in both | tests; suites | 1, soft |
| **C6, fields** | flat immutable fields, a value object's own class, body fields, `make$u`, `SEQV`'s reader by bits | 1, §4.6 | C2b | B4 | | `CodeGen.java`, with C4 | tests; suites | 1 |
| **L3a, entries in stamped classes** | unboxed entries and bridges in stamped classes, interfaces and springboards, both flatten forms; the code generator's entries in classes at flat instances of traits; the general read through stamped interfaces. **Note** (AR, §4.3): the forwarder twins in the funnel, as C2a's, and in the loader's element-method writer (`runtimeSystem/Instantiater.java:136-205`) | 2, §3.4, §3.6; 1, §4.11 | L2a, C2b, C4, LT, K1 | B5 | | the pass, with L2a (L3a after it) | tests; suites | 1, soft |
| **C5, closures** | arrow interfaces' unboxed `apply`, abstract and wrapped arrows (the loader's synthesis), closures (the code generator) | 1, §4.9 | C2b, C4 | B5 | | | tests; suites | 1, soft |
| **C7a, cells** | captured cells and `var` fields of every layout, through K4's one emitter; their transaction log by bits, document 3's `FlatCell` with its typed entries (its section 3.5); the whole-read check of multi-slot cells after a fence | 1, §4.6, §4.7; 3, §3.5 | C6, S1, K4 | B5 | A4 | | tests; suites | 1, soft |
| **C7b, tasks and tuple classes** | task captures and arm results flat; the tuple classes' flat fields (the loader's synthesis) | 1, §4.8, §4.10 | C6, C4 | B5 | | | tests; suites | 1, soft |
| **F8l, the inlinable bounds check** | the three `offset`s written so that C2 inlines them; the check and its error kept | 2, §9 | L2a | B5 | | | tests; suites | 1 (the array review's estimate) |
| **L4a, the one-slot store** | the store's type at a flat `E` represented by document 3's store class; the store's natives through the template at stamping; the immutable arrays; the hand-written `RR64` path removed; the question's cost measured on C4 and C5 | 2, §4; 3, §2.5, §4.1 | L3a, SA, S1 | B6 | A1 | the pass, with L2b (L2b after it) | tests; suites | 1 (document 3's S2 inside it; slice 3's L: 266 lines, measured) |
| **F8i-a, the typed index's type** | the index value object of a static range, its checked conversion, the subscripts and `put` at ranks 1 and 2 | 2, §9 | L3a, F8l | B6 | | | tests; suites | 1 (half of the array review's 2 to 3) |
| **C8, the remaining types** | the native-binding template at `NN32`, `NN64` and `Char`, their slots read from the table through K5 (C2a's rules already fire there by their rows); `ZZ64`, `NN32`, `NN64`, `RR32` and `Char` through every rule, mostly tests | 1, §9 | C5, C7b, K5 | B6 | | | tests; suites | 0.5 |
| **L2b, multi-slot values in stamped code** | locals and cells of a multi-slot `T`; multi-slot values on the stack moved into locals | 2, §3.5 | L4a, C2b, C4 | B7 | | the pass | tests; suites | 1, soft |
| **S5, arrays made inside a transaction** | document 3's section 5.4, on both stores and both paths | 3, §5.4 | L4a, S4a | B7 | | | tests; suites | 1 (document 3) |
| **V7, the views protocol (fork 7's 7a)** | a matrix, a view included, answers its store, offset and strides; the product's leaf reads through it where its operands answer | 2, §3.6 | L4a, SA | B7 | | `Library/FortressLibrary.fss`'s `Matrix` | tests; suites | 1 (the array review's estimate) |
| **F8i-b, the typed index's reach** | ranges and `indices` that yield the type; the tabulators' signatures; the vocabularies' loops | 2, §9 | F8i-a | B7 | | `Matrix`'s declarations, with V7: if both change one, F8i-b goes after V7 | tests; suites | 1, soft |
| **L4b, the multi-slot store** | `CC64` arrays of width 2; document 3's whole-element check (M1'); the layouts measured against each other at `CC64` | 2, §4.2; 3, §4.3 | L2b, L4a | B8 | A1, A3, A4 | | tests; suites | 1 (document 3's S3 inside it) |
| **L3b, stamped fields** | a stamped class's own fields of a flat `T`, flat | 2, §3.4 | L4b, C6 | B9 | | the pass | tests; suites | 0.5 |
| **S4b, walk's multi-slot semantics** | walk's boxed store with the flat semantics for multi-slot types; the trace of whether walk can build a value object from its slots, for the zero of a type, field by field, only if 3e stands; the parity tests at `CC64` | 3, §6.3, §6.5 | S4a, L4b | B9 | A1, A4 | | tests; suites | 1 (document 3) |

**The clean-up pile is in no row:** N1 to N5, and N7, which C1's api covers, about 2.75 rungs that no representation rung needs (AR, section 4.4).

**8h has no rung.** C2's removal of the range checks of a stamped loop needs `int` counters (L2a), plain access (L4a) and the sizes that stamping writes in as constants. L4a measures it (document 2, section 9).

### Later, and optional

| rung | content | doc | depends on | size |
|---|---|---|---|---|
| C9, `SEQV` slot by slot | `SEQV` of a flat static type compiled by bits | 1, §6 (Q7) | C6 | 0.5 |
| C10, the wrapper folded | the `native.` wrapper folded into the declaration's boxed entry | 1, §5 (Q8) | C2a, K5 (it changes the wrapper's body, whose round trip K5 rewrites) | 0.5 |
| L6, p across loops | boxes carried across a loop's back edge, by a dataflow over the method | 2, §3.3 | L2b | 1, soft |

## The totals, counted once

- **The table's rows:** 30.25 rungs (the sum of the 33 rows above), of which 13 rows are marked soft. Read the total as 30 to 37 rungs (estimate): a soft row can grow by half.
- **By source:**
  - document 1's C rows, 10 (C1 at 1.5);
  - document 2's L, LT, SA, V7 and F8 rows, 12;
  - document 3's S rows, 4 (S2 and S3 counted inside L4a and L4b, not again);
  - the consolidation rows K1 to K5, 3.25; with C1's +0.5, AR's 3.75 (its section 4.5);
  - F1477, 1: the dossier's first rung of its 2 to 4 for the whole fix (its section 5.6).
- **Against the earlier estimates:** documents 1 and 2 gave 13 to 18 rungs, document 3 4.5 to 5.5 with half a rung inside L4, the array review 1 rung for 7a and 3 to 4 for fork 8 (its section 10): about 21 to 28 in all. Before AR, this table came to 25.5, by its two new rows SA (the consistency review's B2) and LT (its B14); the splits of C2, L2, L3, L4, C7 and S4 add no work. AR adds 3.75 rungs of consolidation, and the dossier 1 for the frames fix.
- **Not counted:** the optional rows, 2 rungs more; the clean-up pile, about 2.75 (AR, section 4.4).

## The batches, as the dependencies allow

The earliest batches give ten batches, B0 to B9, along the chain K1 → C1 → C2a → C3 → L2a → L3a → L4a → L2b → L4b → L3b and S4b. Each batch's rows can share a batch:

- **B0:** K1, alone (1.5 rungs).
- **B1:** C1, S1, SA, K2, K3, K4 (4.75 rungs). They change no declaration in common: the consistency review, section 5, for SA, C1 and S1; AR, section 4.1, for K2, K3, K4 and C1's widening against the others; and for SA's readings, the foreign table is no place of C1's (C1 takes places 1 to 10). S1 waits for A1.
- **B2:** L1, C2a, K5, LT, F1477, S4a (5 rungs).
- **B3:** C2b, C3.
- **B4:** L2a, C4, C6.
- **B5:** L3a, C5, C7a, C7b, F8l.
- **B6:** L4a, F8i-a, C8.
- **B7:** L2b, S5, V7, F8i-b.
- **B8:** L4b.
- **B9:** L3b, S4b.

**SA does not ride in B0.** Read in the code, SA as document 2, section 4.4, designs it changes none of K1's named declarations: it changes the library's text, walk's glue, the one library's foreign table and, possibly, `BuiltinPrimitiveRewriter.fn`. It stays in B1 for three reasons:

- it may change `NamingCzar.extendsClauseToInterfaces` (`NamingCzar.java:905-912`), whose descriptor call K1 turns into a role. Walk's store object (`FortressBuiltin.fss:55`) then extends a generic trait that a class carries, and that method names a carried parent's interface by a lookup that ignores static arguments (`:527-554`). Only SA's own build can show whether the method must change;
- it changes `NamingCzar.java`, a file that K1 changes, and AR's own test is a file in common (its section 4.1);
- it gains nothing in B0: every rung that builds on SA builds on a B1 rung too (S4a on S1 and C1; L4a and V7 much later). B0's oracle stays K1's alone.

**K5 is in B2,** for two reasons, either of them enough:

- **It depends on C1.** It reads the table's base rows (AR, section 4.1, "read from the table's base rows"), which C1 builds in B1. So AR's option of K5 in B1 is not open, whatever SA does.
- **SA changes K5's declarations.** SA changes the one library's foreign table, which K5 rewrites to read the table: the store's row reads the helpers' `FortressArrayStore` as `JavaArrayStore` with no static argument (`NamingCzar.java:494`), and `Object` reads as `Any` (`:489`) where the generic api declares `E` (document 2, section 4.4). Where that reading must know the declaration, SA makes it in `BuiltinPrimitiveRewriter.fn`, beside K5's `transfer`. So K5 lands after SA, and K5 takes the store's row as SA leaves it.

**C2a and C8: C8 owns the template at `NN32`, `NN64` and `Char`.** C2a's rules fire at every one-slot type by its row: P-192 lets no rule leave out a type by its name. But at these three types the rewriter wraps the helper's call in transfer helpers (`BuiltinPrimitiveRewriter.java:132-156`). So C2a's template does not serve their bindings, which keep the boxed path. K5, in C2a's own batch, makes the rewriter's transfer readings come from the table's rows, so C2a cannot build on it. C8 (B6) depends on K5 and gives the three types the template, which reads their slots from the table and calls the helper on the slot itself. `ZZ64` and `RR32` call their helpers alone, so they get the template in C2a; C8 tests them through every rule, as before.

**F1477 in B2.** It depends on nothing, so B1 is its earliest batch. The coordinator placed it in B2, beside L1, following AR, section 4.2. It shares no declaration with L1, whose hook is in `readAndExpandGenericThing`, and it stays out of B0, so that B0's oracle is clean.

**Where the gains land, measured on the prototypes where one exists:**

- B0 and the K rungs: none; they change no behaviour (the oracle). F1477: none in time; the class-file version can rise afterwards (AR, section 4.2), which the curator decides (the dossier, section 6.3).
- C2a and C2b: code written at a flat type, the arithmetic stress program and the programs' own `RR64` code; not measured.
- L2a with C2a's Z: the library's generic code; on the prototypes, 30 % (C4) and 23 % (C5) off the step against the layout alone, and with p 33 % and 30 % off the floor F1, at one thread, every round (measured: `perf-probes/unboxing-sliceH/REPORT.md`, sections 1 and 11, on names that the general forms replace).
- L4a: the store's reads; the sized-bounds probe's leaf with plain access and `int` counters took 50 % and 44 % off its floor (measured, on rule r's named classes: `reviews/array-design-decisions-2026-12-12.md`, section 3).
- L4b: the stored stress program.

## What changed against the documents' own tables

- **L4 and doc 3's S2 and S3.** L4a holds S2's work and L4b holds S3's; doc 3's S2 and S3 are no rows of their own.
- **L5 and doc 3's S2.** L5 is gone. The immutable arrays are in L4a, since the store's rule reaches every stamped class whose field has the store's type (document 2, section 4.1). The removal of the hand-written `RR64` path is in L4a, as doc 3's S2 had it.
- **L3 and C5, C7.** The arrows are in C5 alone; the tuple classes' flat fields in C7b alone; L3a holds no synthesised class.
- **L3's dependencies.** Document 1 said C2 and C4, document 2 said L2, C2 and C4. L3a depends on L2a, C2b, C4 and LT: on L2a because both change the pass, on LT so that forked arms reach its entries.
- **L2 after C3.** The arms data that rule a reads is written in C3, and C3 changes `OverloadSet`; L2a comes after it (the consistency review, B9).
- **S4 beside S2.** Doc 3's S4 "can run beside S2" broke the batch rule, since S2 lay inside L4 and L4 built the mark that S4 needs. With the store's api in its own rung SA, S4a depends on SA, S1 and C1 only, and S4b on L4b for its parity tests.
- **The splits** (the consistency review, B14): C2 by kind of type; L2 by kind of type; L3 into the entries (L3a) and the stamped fields (L3b), the task classes made a rung of their own (LT); L4 by kind of type; C7 into cells and tasks; S4 into its two halves. Document 3 owns S4's content; the split here is this table's.

**On 2026-12-14, from AR and the coordinator's determinations of that day:**

- **B0 and K1** before B1. The representation batches keep their letters and run one batch later.
- **K2 to K5** added as rows, with AR's dependencies: C2a after K1 and K2; C2b, C4 and L3a after K1; C3 after K2; LT after K3; C7a after K4; C8 and C10 after K5. C1 depends on K1, whose function its run-time core takes in (document 1, section 2.5, puts the flatten function in the table).
- **C1 widened** from five places to eleven (AR, section 4.1; F-519): an amendment of its row, +0.5, not a new rung. Place 11 is K5's.
- **LT moved to B2,** behind K3, at AR's recommendation: LT has no dependent before L3a (B5).
- **F1477** added in B2.
- **SA stays in B1; K5 in B2; C8 owns the template at `NN32`, `NN64` and `Char`.** The reasons are under the batches above. SA's row now names its two foreign readings, and document 2, section 4.4, names them too.
- **AR's two guidances,** which are not rungs, are notes in the rows of C2a, L3a and C3.
- **The column "verified by"** added, with the consolidation rungs' oracle and their test-first form, the coordinator's determination under P-102.
