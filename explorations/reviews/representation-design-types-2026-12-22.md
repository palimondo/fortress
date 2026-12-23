<!-- The representation design weighed against every type to which the specification gives a machine representation, as P-196 asks before the table is built: type by type, whether the design held as it was written, what it said, what was missing or wrong, with the source of each claim; then the findings sorted by what each needs (a correction, a decision that the record settles, a measurement, a decision of the curator's), the corrections made in the four design documents and the rung table, and what they mean for the order of the rungs. Written on 2026-12-22 by an Opus worker for the coordinator, from `main` at `368856911d`, whose code is `8d7128af67`'s, the landed tree of climb batch 42's run 3. Read only: nothing was built and no Fortress program was run; four compiled classes were read with `javap`. Java and Scala paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The representation design against the specified types

The representation work gives the compiler one table that says how each type's values are held on the JVM. Its design is `explorations/representation-design/`: documents 1 to 4 (below, D1 to D4) and the rung table `00-rungs.md`. It was written on 2026-12-13. Since then the curator asked that it be weighed against every specified type (P-196), four small integer types were built, class files went to version 69, and type aliases were built. This review does the weighing. It builds on the inventory of the types (`specified-types-inventory-2026-12-17.md`, below "the inventory") and does not repeat it.

## 1. The answer in short

- **The core holds.** One table, one recursive rule by type, one flatten function, stores chosen by the element's layout: each specified type fits it. No type needs a second mechanism, and none asks the curator to change a decision.
- **Nine things did not hold as written.** All nine are corrected in the documents (section 5). The four that a rung would have built wrong:
  1. *The 8- and 16-bit types had no rows, and a value object over them would have lost its sign rule.* `value object Byte(b: NN8)` would have read 200 back as -56.
  2. *The loader's pass did not run for types with sizes alone,* such as the plain word `Word[\6\]` or the planned typed index.
  3. *The name of an unboxed method did not survive stamping.* A method `get(i: ZZ32): T` would have had one name in the template and another at its callers.
  4. *Only `CC64` could have had an unboxed array of its own.* The array's access methods for several fields were to be written by hand in Java, and a program's own type cannot be named there.
- **The first rungs.** C1 (the table) and SA (the array store's api) can be briefed now, C1 once the design note on `covariant` exists. S1 (the array stores) waits for the curator's answer on never-written elements, and now comes after C1, at no cost to the order.
- **No new question for the curator.** Two of his open questions gain evidence (section 4.4). Two measurements are named, neither before the first rungs (section 4.3).

## 2. The words used here

- **slot**: one JVM primitive value, such as one `double`. A type's **layout** is its list of slots. A type with a layout is **flat**; any other is **boxed**, held as one object.
- **kind**: how one slot is held. D1, section 2.1, lists nine.
- **stamping**: when a program first uses `Box[\RR64\]`, the class loader copies the compiled template of `Box[\T\]` and puts `RR64` in for `T`.
- **the pass**: the loader's rewriting of a stamped class so that its flat values are unboxed.
- **a base row**: the table's entry for one built-in type. **the leaf**: the plain word `Word[\b\]`, which holds bits that are not yet a number (`binary-word-link-design-2026-12-18.md`).

## 3. Type by type

"Held?" says whether the design held as it was written. D1:110 and the like are lines of the documents at `368856911d`, before the corrections.

| type, and its source | what the design said | held? | what was missing or wrong |
|---|---|---|---|
| `ZZ32`, `ZZ64`, `NN32`, `NN64`, `RR32`, `RR64`, `Boolean` (`types-vals-vars.tex:600-612`) | one base row each (D1:62-71) | yes | |
| `Char` | `int`, by the same rule (D1:75) | nearly | the template of rung C8 would drop a check: `Char`'s transfer helper refuses a code point out of range (`nativeHelpers/simpleChar.java:71-74`) |
| `ZZ8`, `ZZ16`, `NN8`, `NN16` (the same lines; built at `e143d45f00`, F-571) | "not this work's", an `int` slot and an `int[]` array (D1:76) | no | no rows; no place for the unsigned reading; no rule for the form in which they travel; not among the types whose native bindings need K5 and C8 (findings 1, 2, 7) |
| `ZZ128`, `NN128` (the same lines; R-1527) | nothing; a base row had one slot | no | the shape of a row: a list of slots (finding 3) |
| `BinaryWord[\b\]` as the type of a variable (`binary.tex:613-616`; R-1528) | a trait, so boxed (D1:110) | yes | settled by review-queue item 680: the box alone tells a `ZZ64` from an `NN64` of the same bits |
| `Word[\b\]`, `Bit`, `Byte`, the endian words (`binary.tex:540-554`, `:794`) | nothing; no row read a static argument, and "a size static argument does not trigger" the pass (D2:38) | no | a row that reads a size (finding 3); the pass at sizes (finding 4) |
| a number as a word: `lowHalf`, `signedLT` and the rest, inherited (P-201) | nothing on a trait's body that a flat type inherits | silent | `self` is a box there (finding 9): a measurement |
| `LinearSequence[\T, n\]` (`binary.tex:70-82`, `:150`) | a trait, so boxed (D1:110) | yes, with a reason | the inventory asked for `n` slots side by side. JVM locals cannot be chosen by a run-time index, so `x[j]` could not be read from them. A box over one flat store holds the elements unboxed, as the chapter asks |
| `HeapSequence[\T\]` (`binary.tex:400-530`) | nothing | yes | it is a reference object over one store (the inventory's Q-D; section 4.2) |
| ℂn, `Polar[\X\]`, `Interval[\X\]` (`types-vals-vars.tex:606-612`; R-1529) | the recursive rule: `CC64` is two `double`s (D1:91) | yes | no source gives their parts. Any parts that have rows give them a layout |
| floats of other sizes (`future.tex:77-93`, a proposal; a program's `BF16`) | `int` storage (D1:76) | no | by the rule over `NN16` once it has its row: 16 bits |
| a number with a unit (`dimensions.tex:237-254`; R-26, not built) | no word | silent | its box must keep its unit, so the type chooses the box, not the layout (finding 3) |
| tuples, `()`, objects without fields | rules 2 and 3 (D1:83-84) | yes | |
| a program's value object | rule 2 (D1:83) | in part | from another component its layout cannot be read off the api (finding 6); with several slots its array had no access methods (finding 5) |
| a value object generic in sizes alone, as the typed index of rung F8i-a | flat "at stamping" (D1:87) | no | the pass did not run (finding 4) |
| arrays, `nat` sizes in their types (P-84) | the store follows the element's layout (D3, section 2) | yes | four more store classes |
| `ZZ`, `QQ`, `String`, traits, functions, exceptions | boxed (D1:107-111) | yes | |
| `TotalComparison`, `Maybe` and other unions of value types (`comparison.tex:27-40`) | boxed (D1:115, Q6) | yes | each of the three comparison values is one object made once, so nothing is allocated |

The types that a program spells through an alias, as `Byte` for `BinaryWord[\3\]`, reach the table expanded on both paths (F-549). The table needs nothing for aliases.

## 4. The findings, by what each needs

### 4.1 Corrections of the documents

Each is made in place. What the record gives is cited; where the choice is mine, section 7 lists it.

1. **The four small integer types get rows, and their value travels as an `int`.** D1:76 parked them. P-196 and the landed types end that. The tree already settles how they travel: the payload classes, the helpers and the numeral constants all take the `int` of the value (F-571; `runtimeValues/FNN8.java`; `CodeGen.java:5839-5848`). A form that travelled as a JVM `byte`, which the inventory left open, would have found no helper at its descriptor, so each of their operations would have stayed boxed by D1's own rule (D1:358).
2. **The sign rule belongs to the kind of a slot, not to the type's row.** The inventory put the mask `& 0xFF` in `NN8`'s row. But a value object's layout is a list of kinds, and so are its record, its fields and its array. `Byte(b: NN8)` and a type over `ZZ8` would both have been "one `byte`". So there are four new kinds: signed and unsigned `byte`, `short`, and `char` for `NN16`, whose load needs no mask (F-544). A kind says how a slot travels and how it is stored.
3. **The shape of a row.** A row is now a list of kinds and may read a size or a boolean. That fits the words and the 128-bit integers without a rebuild. C1 writes the shape and builds none of them. The type chooses its box, so a quantity can keep its unit and stay apart from another unit under `SEQV` (P-168). A type wider than 255 words has no layout, since no JVM method could take it as a parameter.
4. **When the loader's pass runs.** D2:36 ran it only where a *type* argument has a layout. A class such as `f⟦6⟧`, made from `f[\nat b\](w: Word[\b\])`, has a size alone, and its size completes the layout of `Word[\6\]`. The same holds for the typed index `At[\nat n\](i: ZZ32)` of rung F8i-a, so the fault was not only the words'. The pass now runs where a static argument, a size among them, completes a layout.
5. **An array whose element has several slots.** D2:178 let Java's overloading pick a hand-written helper "with a carrier where `E` has several". The carrier's class is made at run time, and the layout can be a program's, so no hand-written method can take it. By the same paragraph such a call "keeps the boxed path", against P-192. The loader now writes one accessor class for each such layout, beside its carrier. It is part of the store's helpers, so the seam of P-193 stays one place.
6. **A value type from another component.** D1 computes a layout from a type's fields. An api may leave a field out (`Specification/basic/components/source-code.tex:459-460`), so the user of a type could compute another layout than its owner, and the two would name different methods. The debt review found this (`architecture-debt-2026-12-22/evidence/phases.md`, finding 1). The layout now comes from the facts that the owning component publishes, the road that the caches' review designs (`disk-caches-2026-12-22/REPORT.md`, section 4.3, S2). Without them the type is boxed there. D1's question Q4, native operations of another component, leaned on the caches folder, whose answer varies (R-1576). It takes the same road.
7. **Seven types, not three, have native bindings behind transfer helpers.** K5, C2a and C8 now name all seven and the fourteen helpers (`compiler/BuiltinPrimitiveRewriter.java:174-207`), and C8 moves `Char`'s check before the helper goes.
8. **The name of an unboxed method.** It held a digest of the whole boxed descriptor (D1:243). A template's `get(i: ZZ32): T` is written once, with `T` in that descriptor; a caller at `String` would have hashed `String`. The loader does not rename a digest, and at `String` its pass does not run. So the caller would have named a method that does not exist (inferred from the two documents; nothing is built). The digest now covers only the types that flatten takes out, with their positions. Those are the same in the template and at `String`.
9. **Class files at version 69** (P-199, P-200; F-521). D1 and D2 rested four statements on version 50. The one that mattered: the pass was to write its classes without frames and lean on the old verifier. That fall-back is gone, so a class with wrong frames would not load. The pass now computes its frames through the registry. The others were reasons that no longer hold for choices that still do: an interface could now carry default bodies, and D1's new question Q11 says why it does not.

Smaller ones, also made: the places that hold a type's representation are twelve, since the checker's list counts too (RANKED, item 12; F-519 rewritten); a program's rows belong to one compile (the same item); an array of one-bit words keeps a byte for each, since tasks may write neighbours (`memory-model.tex:69-75`); D3 no longer says that the rule from slots to bits stands outside the table; D3 and D4 no longer say that racing writes go to the curator with review-queue items 504 and 510, which are settled; the never-written probe has run; the discarded writes of a failed `atomic` block are shown by runs (R-1532, R-1533).

### 4.2 Decisions that the record settles

- **`HeapSequence` is a library type over the array store's api, not a second name for it** (the inventory's Q-D). The chapter gives a reference object with a length fixed when it is made, reads and writes of one element or a range, `reverse`, and two constructors that write every element (`binary.tex:404-530`). All of that is one object over one store. The other way, giving the store's api the chapter's name and shape, is ruled out by P-193 as it stands, which names `JavaArrayStore[\E\]` with `makeJavaArrayStore` as the seam. It would also lose `init`, which the library's arrays use. Such a sequence never holds an element that was not written.
- **A variable typed `BinaryWord[\b\]` is boxed:** review-queue item 680, settled by research on 2026-12-20 with a Fable read.
- **`LinearSequence` is boxed over one flat store** when it is built, by P-192's own sentence for a type with a field that has no flat form, and unseen by a program (P-193). Its `SEQV` must compare the elements, since the specification compares value objects by content.
- **An importer never computes a layout from an api, and an api need not state every field:** RANKED, section 7, from the specification and P-193.
- **S1 comes after C1.** The stores need each kind's array and bits. P-193 lets that knowledge stand in the table alone, and P-204 asks for one place first. Before, S1 and C1 shared a batch, and each would have written it.

### 4.3 Measurements

| what | why it cannot be decided by reading | the smallest one | needed by |
|---|---|---|---|
| **M1. Does `y.lowHalf` on a `ZZ64` allocate?** A trait's inherited body takes `self` as a box. Today that reaches only `asDebugString`, `ilkName` and `toString` on a number (read in `FortressLibrary$RR64`, `$ZZ32` and `FortressBuiltin$NN8`, compiled at `d81113740a`). Once the integers extend their words, eight of the words' members are such bodies | whether C2 removes the box depends on its inlining, and three leaf types share each body | a Java loop: one interface, three final classes, one static body that calls `self.word()`; count the thread's allocated bytes. No Fortress, a few minutes | the words' own rows (W1, new in the rung table); nothing before |
| **M2. One accessor class for each layout, against one shared helper that reads the widths from the store** | finding 5's fix is chosen for generality; its speed is inferred | a Java loop that copies elements of three layouts (`DD`, `DDD`, `IDD`) through each form in one JVM, timed in paired rounds | L4b, in batch B8 |

The measurements that the documents already place are unchanged: the question's cost and plain access in L4a, the layouts of `CC64` and of a mixed type in L4b.

### 4.4 The curator's decisions

None is new. Two of his open ones gain evidence, and one waits as before.

**What a read of a never-written element answers** (review-queue item 675; the rung table's A1; before S1). His objection of 2026-12-15 is to raising an exception "where not", that is, where a type has no zero.
- What the types show: every fixed-size number, word, character and boolean type has an all-zero value that is an ordinary value of the type, and so have complex types over them. So for all of them the default is what he leaned to on 2026-12-14, the zero.
- The raise half concerns two sorts of element alone. One is a value object that computes a field in its body. The other is every boxed element, and here the types show a flaw in the default as worded: `ZZ64` would read 0, but `ZZ` and `QQ` would raise, only because they are boxed. P-193 asks that behaviour follow the type and never the representation. So under the default, `ZZ` and `QQ` need their zero too.
- The ways: (a) the default, with that repair; (b) an element of any value type built from types with a zero reads as all-zero bits, also where no constructor could make that value, and a `String` still raises; (c) a mark for each element and a raise at every never-written read, as the specification says, at 0 to 0.11 ns a sequential read and 0.19 to 1.7 ns a gathered one, with vectorisation lost (`perf-probes/readbit-cost/REPORT.md`); (d) the specification's sentence relaxed, as he leaned, with the answer at a type without a zero left open. A rule that raises exactly where an array happens to be boxed is ruled out by P-193.
- P-190 rules out none of them.

**Racing writes of one element with several slots** (the consistency review's A4; before C7a and L4b, not before the first rungs).
- What the types add: with the small types, elements of several slots that fit in 64 bits become common, such as `(ZZ32, Boolean)`, two `RR32`, or two `NN8`.
- The ways: accept a mixed value for a program that breaks the memory model's discipline; let the later repair of `atomic` cover such writes; pay for a lock or a mark at each write; and a new one, to pack an element of at most 64 bits into one `long`, which one access writes whole. The JVM's own flat arrays are whole up to that size and no further (`perf-probes/valhalla-mixed/REPORT.md`, section 7 and its question 1). It costs a shift and a mask at each field, and does not help `CC64`.
- P-190 and P-193 rule out none of them. P-192 rules out boxing such elements, and P-180 rules out leaving the departure as a ledger row.

**What "runs as the native types run" is measured against** (item 676): unchanged by the types.

## 5. The corrections made

| document | what changed |
|---|---|
| D1, the table | sections 2.1 (twelve rows, nine kinds, the shape of a row), 2.2, 2.3 (`BinaryWord`, `LinearSequence`, the cap), 2.5 (twelve places, one compile, another component's types), 4.1 (names), 4.6 and 4.7 (stored and travelling forms), 4.9 and 4.11 (default bodies; inherited bodies), 5 (transfer helpers, another component's operations), the rungs, the risks. The list of open questions in section 11 repeated the table of section 1, so it is now a pointer |
| D2, the loader's pass | sections 2.1, 2.2 and 2.5 (when the pass runs), 3.4 (entries that the template already has), 4.1 and 4.3 (four stores, the accessor class), 4.4 (`HeapSequence`), 5 (frames at version 69), 6 (test values above 127 and 32,767) |
| D3, the stores | sections 0, 2.1 and 2.3 (kinds and four store classes), 3.2 and 3.5 (bits and cells), 4.1 and 4.4, 5.3 (the packed `long`), 1, 9 and 10 (what waits) |
| D4, the memory rules | M3, A2 and the head of section 4 |
| the rung table | the four landed rungs marked; C1, S1, C2a, K5, L1, NC, C8, L4a and L4b; the rows that await A1 say so again; a new later row, W1; the totals, which had left out NC |

## 6. What it means for the rungs

**The order.** The chain of nine batches is unchanged. Inside it:
- **S1 moves from B1 to B2,** after C1, and walk's S4a from B2 to B3. No rung on the chain waits for them.
- **NC goes before C1,** as PLAN already says; the rung table had it after.
- **W1 is new,** among the later rows: the plain word moves onto its own row once the words and the template are there. No row held it.
- **The total is 31.75 rungs, 3.5 of them landed.** The table said 30.25 since it had not counted NC. C1 grows from 1.5 to 2, by RANKED's item 12. PLAN has the new numbers.

**What can be briefed now (P-205).**

| rung | its data | what is still missing |
|---|---|---|
| C1, the table | decided, with three choices that the coordinator has confirmed (section 7) | the design note on `covariant`, which PLAN puts before C1's brief; NC and R-1495's fix before it |
| SA, the store's api | decided; how the checker reads a binding at a type parameter (D2, Q8) is the coordinator's to confirm | nothing. If the next batch takes RANKED's rung 11, SA's two readings become lines of that rule |
| K3 | decided | in run 4 now |
| S1, the array stores | decided, but for one read | the answer to item 675. Its classes and the transaction's part do not depend on it, so a planner could cut the rung there |
| C2a, the first unboxed arithmetic | decided for a component's own types | RANKED's items 3, 4 and 6 first, by P-204: its forwarders have seven writers, where the design knew one |

**If the next batch is RANKED's fixed list,** its rungs 11 and 16 hold K5 and shrink C8 to tests, its rung 12 gives C1 a run-time core apart from the compiler, and its rung 10 with the caches' record is what finding 6 needs before C2b and C6.

**A point for the `covariant` note.** D1 chooses a call's target at compile time where the argument's type is a leaf, and rests that on "an object trait type cannot be extended" (`types-vals-vars.tex:287`). Under declaration-site variance, `C[\Dog\]` lies below `C[\Animal\]`, so an object type would no longer always be a leaf. By reading, a flat type cannot vary in an argument that one of its fields names, since that argument's type is flat too. It could vary in an argument that no field names, and a flat slot would lose which type the value has. The note should check both.

## 7. For the record

**Decisions**, unseen by a program (P-193). All seven are the coordinator's, confirmed on 2026-12-22 after this review proposed them. None is the curator's:
- `NN16` is stored as `char`, not as `short` with a mask. Ground: F-544.
- The sign rule sits in the kind, against the inventory's change 2. Ground: finding 2.
- The cap on a layout is the JVM's own limit for one method's parameters, 255 words, not a number of the design's. The consistency review (its A2) asked for the JVM's limit in the neighbouring case.
- The digest covers the types that flatten takes out, with their positions. The other way, the loader writing every entry of every template, would make its pass run on nearly every stamped class.
- The loader writes an accessor class for each layout of several slots. The other ways: one shared helper that reads the widths (M2 compares them), or slot-by-slot calls, which would put the whole-element check into generated code.
- An interface gives no default body to an unboxed method (D1, Q11).
- S1 after C1.

**Defects.** None new. All faults found are in the design, before anything is built.

**Sentences of the specification made false.** None. When `LinearSequence` is built, the chapter's sentence that its variable occupies `n` times the storage of one value (`binary.tex:79-82`) will need a word on the JVM's box.

**For FACTS.** F-519 is rewritten: twelve places, with the lines of today's code.

**For the link design,** not changed here: its section 5 says that `word` is the identity on the slot. For `ZZ8` and `ZZ16` it takes a mask, since a signed value travels sign-extended and a word zero-extended.

**PLAN** carries three edits from this review: the table's 34 rows and 31.75 rungs; S1 and S4a one batch later; the sources check of Q-D as done, by section 4.2.

**Not checked.** The line numbers that the documents give for the code are of `5f0e12f1b2`, as their headers now say; only the sentences changed here were read again in today's code. The JVM's limits (255 words of parameters, 65,535 of locals, no instruction that picks a local at run time) and JLS §17.6 are from my own knowledge of the two specifications. Run 4 of climb batch 42 had not landed; it changes `CodeGen.java`, the checker's ranges and the library's `RR64` coercions, and nothing that this review rests on by its rungs' titles.

## Sources

- POSITIONS: P-33, P-58, P-62, P-84, P-85, P-168, P-180, P-190 to P-193, P-196 to P-202, P-204, P-205. FACTS: F-129, F-519, F-521, F-530 to F-533, F-541 to F-547, F-549, F-561, F-571. Rows: R-26, R-112, R-1478, R-1495, R-1526 to R-1530, R-1532, R-1533, R-1576.
- `reviews/specified-types-inventory-2026-12-17.md`; `reviews/value-types-overview-2026-12-17.md`, section 9; `reviews/binary-word-link-design-2026-12-18.md`, sections 3 and 5; `compile-ladder/plan-43/probes/binary-word-link/REPORT.md`; `reviews/items-680-699-2026-12-20.md`; `reviews/items-685-689-690-2026-12-20.md`, section 4; `reviews/representation-design-review-2026-12-13.md`; `reviews/architecture-debt-2026-12-22/` (`RANKED.md`, and in its `evidence/` `phases.md`, `checker.md`, `runtime.md`); `reviews/disk-caches-2026-12-22/REPORT.md`; `perf-probes/valhalla-mixed/REPORT.md`; `perf-probes/readbit-cost/REPORT.md`; review-queue items 675 to 700; PLAN, phase 6 and "Climb batch 42's content".
- The specification: `basic/types-vals-vars.tex:561-617`; `advanced-lib/binary.tex:12-170`, `:255-300`, `:400-646`; `basic/dimensions.tex:225-255`; `basic/memory-model.tex:69-75`; `appendices/future.tex:29-93`; `advanced-lib/comparison.tex:15-40`.
- The code at `8d7128af67`: `compiler/NamingCzar.java`; `compiler/BuiltinPrimitiveRewriter.java`; `compiler/codegen/NumeralCoercionFold.java`; `compiler/codegen/CodeGen.java`; `compiler/nativeInterface/FortressMethodAdapter.java`; `runtimeSystem/Naming.java`, `Flatten.java`, `MethodInstantiater.java`, `InstantiatingClassloader.java`; `scala_src/typechecker/CoercionOracle.scala`; `nativeHelpers/simpleUnsignedByteArith.java`, `SmallIntegers.java`, `simpleChar.java`; `interpreter/glue/StaticNativeApp.java`.
- The four classes read with `javap` (`RR64`, `ZZ32`, `NN8`, `Char`): from the one-library jars of the worktree of climb batch 42's rung I2, whose code was at `d81113740a`.
