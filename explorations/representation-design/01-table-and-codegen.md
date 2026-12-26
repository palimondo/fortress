<!-- Design document 1 of the representation work (P-192, P-191): the compiler's one table of representations and the code generator's rules that apply it, inside a method and across descriptors, with the native-binding template, the boxed boundary, `value object CC64(re: RR64, im: RR64)` worked beside `RR64`, the test that pins each rule, a rung decomposition in fork 5's order and the open risks and questions. Written on 2026-12-13 by an Opus worker for the coordinator, from `main` at `5f0e12f1b2` (the code) and documents 3 and 4 as they landed at `817e7d62e5`; revised the same day after the consistency review (`reviews/representation-design-review-2026-12-13.md`), and on 2026-12-22, at the tree of `8d7128af67`, for every type with a specified machine representation (`reviews/representation-design-types-2026-12-22.md`); from the unboxing probes' patches and reports (`perf-probes/unboxing-plan/`, `unboxing-slice2/`, `unboxing-slice3/`, `unboxing-sliceH/`), the array review (`reviews/array-design-decisions-2026-12-12.md`) and the code; read only: nothing was built or run. Document 2, `02-loader-pass.md`, designs the class loader's half and the store's api; document 3 (`03-store-and-semantics.md`) designs the store's classes and semantics, and document 4 (`04-parallelism-and-memory-rules.md`) states the memory rules; `00-rungs.md` holds the one rung table. Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/` or `Specification/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. Line numbers are of `5f0e12f1b2` unless a sentence names another commit. A number is marked "measured" with its source, or "estimate". -->

# The representation table and the code generator's rules

This document designs two things. The first is the compiler's one table of representations. The second is the set of rules by which the code generator applies the table to code written at a representable type. The class loader applies the same table to code that it stamps at a representable type; document 2 designs that half. The two halves are one mechanism (P-191, P-192).

The document starts from the probes. Slice 2 built the code generator's rules inside one method (`unboxing-slice2/unbox.patch`). Slice H built the loader's rules (`unboxing-sliceH/loader-unbox.patch`). Slice 3 built the loader's layout (`unboxing-slice3/loader-layout.patch`). Each prototype named library operators or classes in a table, to measure in one session. P-190 rules out that shape for the build. So each rule below is stated in its general form, and the prototype is named as its measurement.

## 0. Words

- **representation**: the form in which compiled code holds a value of a type. It is a box, or a list of JVM primitive values.
- **slot**: one JVM primitive value of a representation. Its **kind** is one of the nine of section 2.1, which says how the slot travels and how it is stored.
- **travel, store**: a slot travels in locals, on the stack, in descriptors, carriers, cells and task fields. It is stored in arrays and in an object's immutable fields. Only a kind below 32 bits has two forms.
- **word**: one unit of the JVM's local variables and operand stack. A `long` or a `double` takes two words; the other slots take one.
- **layout**: the ordered list of slots of a type, written by their kinds' letters: `D` for `RR64`, `DD` for `CC64`, `IDD` for the tuple type `(ZZ32, CC64)`.
- **flat type**: a type that has a layout in the table. Every other type is boxed.
- **box**: a heap object that holds a value of a flat type. For a number, it is an object of the number object's class, which extends the payload class, such as `FRR64` (F-388). For a value object, it is an object of its class.
- **open** (a box): read the slots out of a box.
- **boxed entry, unboxed entry**: the two JVM methods of one declaration. The boxed entry takes and answers boxes, with today's descriptor. The unboxed entry takes and answers slots (section 4.1).
- **flatten**: the table's function from a boxed descriptor to the unboxed entry's descriptor (section 4.1).
- **carrier**: a small JVM object that holds a multi-slot result for one call (section 4.3).
- **stamping**: the class loader's making of a generic instance's class from its template (F-18 calls it expansion).
- **leaf type**: a type that no other type extends. Every object type is a leaf: "an object trait type cannot be extended" (`Specification/basic/types-vals-vars.tex:287`). A value object's type is an object type, so it is a leaf. A tuple of leaf types is a leaf. Declaration-site variance (P-62) leaves this true: only a trait's static parameter can vary, and a trait was never a leaf (F-594; `05-variance.md`, section 5.1).
- **static choice**: the code generator's choice, at compile time, of the declaration that a call's run-time dispatch would choose (section 4.4).
- **quick checks**: the three model programs' compiled quick checks: `explorations/run-c4/src/MicroGptFlatQuick.fss`, `explorations/apl/mg/MicroGptAplQuick.fss` and `explorations/run-c5/fable/check/MicroGptQuick.fss`.

## 1. What is decided, and what this document leaves open

### Decided

- **One table, two layers, one mechanism.** The code generator owns each value's representation, chosen by type, by a general rule (P-191). The compiler has one table of representations, designed for every type to which the specification gives a machine representation (P-196) and from the bits up: a fixed-size number is a word of its size with the meaning that its type adds (P-201). The code generator applies it to code written at a representable type, a program's own `CC64` code included. The class loader applies it to code stamped at a representable type (P-192).
- **The rule is recursive and by type (P-192).** A built-in number type's representation is its payload: `RR64` is one `double`. A `value object` whose fields all have unboxed representations is unboxed, with the flat layout of its fields' representations: `CC64` is two `double`s. A value type with a field that has no flat representation stays boxed.
- **A native binding is a template on the compiled path (P-191).** Walk calls the named helper. The code generator emits the operation directly on unboxed values, in place of the boxed wrapper that C2 must inline away.
- **Boxing remains only where no static type fixes a representation (P-191).**
- **No fast path for a named library function or class (P-190).** The table names types, as the payload table names the number types today, which every program's numbers have; the array review found such a table outside P-190's reach (review, section 3, option 2c). No rule of this document names a library function, class or operator.
- **The criterion (P-192).** The work succeeds when `CC64` runs as the native types run. Two programs measure it beside microGPT: an arithmetic form whose `CC64` values are generated and never stored, and a stored form. Both exist and pass boxed on both paths (F-511: `cc64-stress/CC64Mandelbrot.fss`, `CC64MandelbrotStored.fss`).
- **The coordinator's determinations on the array forks** (review-queue item 661, closed; `coordinator/BOOT.md`): fork 5, the arithmetic first; fork 7, option 7a, a views protocol; fork 3, options 3b, 3c and 3e; fork 4, option 4b. Forks 3 and 4 are designed in document 3; this document follows fork 5's order (section 9).
- **When.** The work follows the clean-up and the consolidation (P-33). It runs on the one library, before the names work.
- **The rungs.** `00-rungs.md` of this folder holds the one rung table, with each rung's dependencies under the batch rules; it holds where section 9 here and it differ.
- **What waits on the curator** (`reviews/representation-design-review-2026-12-13.md`, section 1): A1, whether an element never written reads zero (3e), which the zero of section 2.5 serves; A3, the executable reading of the acceptance criterion (section 7.4); A4, racing writes of a multi-slot value outside `atomic` (section 4.7). A4 has a new option for elements of at most 64 bits (document 3, section 5.3). This document marks the content that waits on each.

### Left open here, each with a recommendation

| | question | recommendation | section |
|---|---|---|---|
| Q1 | How a multi-slot result travels | a carrier that the caller passes | 4.3 |
| Q2 | How a program's value type's layout reaches the loader | a record constant in the value object's class | 2.5 |
| Q3 | When a flat type travels boxed in a descriptor | only where its slots would pass the JVM's limit of 255 words | 4.2 |
| Q4 | Whether a caller emits a native helper's call itself | yes, where it can read the callee's body | 5 |
| Q5 | A captured mutable variable or `var` field of a multi-slot type | flat slots, with document 3's check after a fence for a whole read | 4.7 |
| Q6 | `comprises` unions of flat types | boxed in this work | 2.3 |
| Q7 | `SEQV` at a flat static type | compiled slot by slot, in a later rung | 6 |
| Q8 | The `native.` wrapper class | folded into the declaration's boxed entry | 5 |
| Q9 | How to measure "runs as the native types run" | against twins that hold the same values at the same layout, with a planar twin as information; awaiting the curator's confirmation | 7.4 |
| Q10 | Where the one choice function lives | in the table's run-time core, fed by each layer's instance-of sets | 4.4 |
| Q11 | Whether an interface gives an unboxed entry a default body | no: a missing entry stays an error | 4.9 |
| Q12 | What `self` is in a trait's body that a flat type inherits | a box, measured once the words are built | 4.11 |

## 2. The table of representations

### 2.1 The base rows

The base rows are the payload objects of today's table, `NamingCzar.payloadObjects` (`compiler/NamingCzar.java:654-676` at `8d7128af67`), whose payload is a JVM primitive.

| type | declared in (one library) | payload class | kind | words |
|---|---|---|---|---|
| `ZZ8`, `ZZ16` | `FortressBuiltin` | `FZZ8`, `FZZ16` | B, S | 1 |
| `NN8`, `NN16` | `FortressBuiltin` | `FNN8`, `FNN16` | N, C | 1 |
| `ZZ32` | `FortressLibrary` | `FZZ32` | I | 1 |
| `NN32` | `FortressBuiltin` | `FNN32` | I | 1 |
| `ZZ64`, `NN64` | `FortressLibrary` | `FZZ64`, `FNN64` | J | 2 |
| `RR32` | `FortressBuiltin` | `FRR32` | F | 1 |
| `RR64` | `FortressLibrary` | `FRR64` | D | 2 |
| `Boolean` | `FortressBuiltin` | `FBoolean` | Z | 1 |
| `Char` | `FortressBuiltin` | `FCharacter` | I | 1 |

The kinds:

| kind | travels as | stored as | a load from storage |
|---|---|---|---|
| D, F, J, I, Z | the same letter | `double`, `float`, `long`, `int`, `boolean` | the value |
| B | I | `byte` | sign-extends |
| N | I | `byte` | sign-extends, then `& 0xFF` |
| S | I | `short` | sign-extends |
| C | I | `char` | zero-extends |

- **An 8- or 16-bit value travels as the `int` of its value.** The tree holds it so: the payload classes, the helpers and the numeral constants all take that `int` (F-571), and the JVM computes it so (F-543). So the native-binding template finds its helpers, and no local needs a mask. Only a store narrows, by `i2b`, `i2s` or `i2c`.
- **The reading belongs to the kind.** `ZZ8` and `NN8` share a `byte` and differ in the load. A layout is a list of kinds, so `value object Byte(b: NN8)` carries the mask into its record, its fields and its arrays. A mask kept in `NN8`'s row alone would be lost there. `NN16` takes `char`, whose load needs no mask (F-543), and whose arrays give the transactions every access mode that they need (F-544). These two choices are the coordinator's. No program sees them (P-193).
- Two types with one layout stay two types. The type chooses its operations: `NN32`'s helpers give the unsigned meaning of an `int` (`nativeHelpers/simpleUnsignedIntArith.java`).
- **The type chooses its box too,** never the layout or the number under it. A quantity such as `3 m` travels as its number, and its box keeps its unit (`Specification/basic/dimensions.tex:237-242`), so `SEQV` tells it from `3 s`.
- **The shape of a row.** A row names a type and the static parameters, sizes or booleans, that its layout reads. Its layout is a list of kinds, of any length. Today's rows have one kind and read no parameter. The shape serves what the specification adds, and C1 builds none of it:
  - the plain word `Word[\b\]`, 2^b bits (`reviews/binary-word-link-design-2026-12-18.md`, section 5): N for `b` from 0 to 3, C for 4, I for 5, J for 6, JJ for 7. A one-bit word keeps a byte in an array, since tasks may write neighbouring elements (`Specification/basic/memory-model.tex:69-75`). The endian words are the same by `b`, whatever their two booleans. One function from a width and a sign to a kind serves the words and the integers (P-201);
  - `ZZ128` and `NN128`: JJ, their results by the carrier (section 4.3).
- `Boolean` is in the team's first case (`compiler/optimization/Unbox.java:20-28`). `Char`, a `value object` over an `int` payload, is flat by the same rule, with the lowest priority.
- A program's `value object BF16(bits: NN16)` is flat by section 2.2's rule, as C. Half-precision arithmetic goes with the speed roadmap's `float` stage (`coordinator/PLAN.md`, "Off the path, parked").

### 2.2 The recursive rule

A value type is a `value object` type, a tuple type or `()` (`Specification/basic/objects.tex:24-33`). The rule:

1. A base row's type has its row's layout.
2. A `value object` type has a layout if each of its fields has a layout and no field is mutable. Its fields are the fields of its parameters, then the fields that its body declares, each with its initial-value expression (`Specification/basic/objects.tex:266-308`). Its layout is their layouts, concatenated in that order: the parameters' in the order of its factory's parameters, then the body's in text order. A value object with no field has the empty layout, zero slots: P-192's rule covers it, since every one of its fields, none, has a layout.
3. A tuple type has a layout if each of its elements has one. Its layout is its elements' layouts, concatenated in order. The empty tuple, `()`, has the empty layout.
4. Every other type is boxed (section 2.3).

The rule applies to a type whose static arguments are all known, sizes among them. In a template, a type that names an open static parameter has no layout: its entries' names (section 4.1) are known only once the parameter is fixed. The code generator applies the rule where the source fixes the argument, as `Just[\RR64\]`. The loader applies it at stamping (document 2, section 2).

| type | layout | words | why |
|---|---|---|---|
| `CC64` (`re: RR64, im: RR64`) | DD | 4 | rule 2 (P-192's own example) |
| `HH64` (`a, b, c, d: RR64`), the curator's quaternion (`coordinator/PLAN.md`, phase 5's stress tests) | DDDD | 8 | rule 2 |
| `value object Cell(n: ZZ32, x: RR64)` | ID | 3 | rule 2, mixed slot kinds |
| `(ZZ32, CC64)` | IDD | 5 | rule 3 |
| `Just[\RR64\]` (`Library/FortressLibrary.fsi:1091`) | D | 2 | rule 2 at a fixed argument |
| `Just[\String\]` | boxed | | its field is boxed |
| `value object Named(s: String, x: RR64)` | boxed | | `String` is boxed |
| `value object U(x: RR64) twice: RR64 = x + x end` | DD | 4 | rule 2, with a field declared in its body |
| `value object Byte(b: NN8)`; `(NN8, RR64)` | N; ND | 1; 3 | rules 2 and 3: the kinds of `NN8` |
| `At[\16\]`, of `value object At[\nat n\](i: ZZ32)` | I | 1 | rule 2, once the size is known |
| `value object Origin end`, and `()` | empty | 0 | rules 2 and 3: no field, no element |

**A type of zero slots** travels as nothing: a parameter adds no word, a result flattens to `V`, a local takes no JVM local. Its box is its one value: `()`'s, or the value object's one instance, which its factory can make once. An array of such a type takes document 3's store of width 0 (its section 2.3).

### 2.3 Types that have no flat representation

Each of these stays boxed:

- **`ZZ`.** Its size is not fixed. The team's note asks "A fixed-size representation" of an unboxed type (`Specification/appendices/future.tex:36`).
- **`QQ`.** It is a trait, and its values, `Ratio` objects, hold `ZZ` fields (P-166).
- **`String` and every reference object.** A reference object has identity, and `SEQV` compares it by identity (P-168; `objects.tex:24-33`).
- **Every trait type**, as `Number`, `Any`, `Object`, `MultiplicativeRing[\RR64\]` or a `comprises` trait. So is a slot typed by the trait `BinaryWord[\6\]`: `ZZ64`, `NN64` and `Word[\6\]` below it share J, and only the box tells them apart (review-queue item 680, settled). The team's note: "What happens when we have a field or an array element whose type is a trait type, one of whose instances is an unboxed type? Box the object" (`future.tex:40`).
- **Arrow types** (function objects), unions and intersections.
- **An open type parameter** in a template, until the loader stamps it.
- **A value object with a mutable field.** The specification refuses one ("A value object cannot have mutable fields", `objects.tex:35`), but nothing refuses it today (R-112), so this box is a stopgap. A `var` field compiles to a cell, which has identity.
- **A recursive value object.** The team's note: "Forbid recursive definitions in value objects" (`future.tex:41`). The rule must end: a type met again while its own layout is computed is boxed.
- **`comprises` unions** of flat types, the team's case 4 (`Unbox.java:159-221`). Such a union is a trait type, which P-192's rule does not cover. It stays boxed in this work (Q6), the coordinator's to revisit.
- **`LinearSequence[\T, n\]`**, the binary chapter's value type of `n` elements, once it is built. Its box holds one flat store, and its `SEQV` compares the elements. `n` slots in locals would not serve `x[j]`, since no JVM instruction chooses a local at run time.

A type whose slots would take a descriptor past the JVM's limit is flat in locals, fields and arrays, and boxed in that descriptor alone (section 4.2). A type whose own slots pass that limit, 255 words, has no layout: no descriptor could carry it, and a method holds at most 65,535 words of locals (the coordinator's cap).

### 2.4 Typed slots, not the team's bit concatenation

The team's sketch packs a struct into integer words: `Contains` sums bit widths, and `javaRep` answers `J`, `JJ` and so on (`Unbox.java:46-64`, `:223-248`). That would hold `CC64` as two `long`s and convert bits at each use. P-192 says that `CC64` "is two `double`s". So each field keeps its own JVM type. This is decided by P-192's words.

### 2.5 Where the table lives, and who reads it

**Today the knowledge is in five places**, each a partial copy:

- `compiler/optimization/Unbox.java`: the team's sketch, which no code calls (F-129, F-502);
- `NamingCzar.payloadObjects`: each payload object's payload class and JVM type;
- `NamingCzar.specialFortressTypes` (`compiler/NamingCzar.java:566-600`): each type's box class, for descriptors;
- `FortressMethodAdapter`'s entries (`compiler/nativeInterface/FortressMethodAdapter.java:173-190`): each box class's `getValue` and `make` descriptors, for the native wrappers;
- `NumeralCoercionFold.REPRESENTATION` (`compiler/codegen/NumeralCoercionFold.java:61-71`): each built-in type's Java type, for the numeral fold.

**Seven more places hold the same knowledge** (F-519; the compiler architecture review, `reviews/compiler-architecture-review-2026-12-14.md`, section 1.1): the run time's own maps (`runtimeSystem/Naming.java:276-323`), the numeral emitters with `numeralTarget`, `CodeGen.NUMBER_CONVERSIONS`, the literal and condition boxes, the loader's size box (`runtimeSystem/MethodInstantiater.java:236-247`), the foreign tables that read a native helper's Java types back as Fortress types (`compiler/NamingCzar.java:416-497`), and the checker's list of number types (`scala_src/typechecker/CoercionOracle.scala`, `NumeralConversion`).

**The design.** One Java class, in the role of the team's `compiler/optimization/Unbox.java`, holds the table. P-192 cites that file as the rule's ground. The class holds:

- the base rows: type, payload class, layout, and the methods that make and open a box. The library's rows are fixed. A program's rows belong to one compile, so that one program's `CC64` never answers for the next one's in the same JVM (`reviews/architecture-debt-2026-12-22/RANKED.md`, item 12);
- one row for the store's type, `JavaArrayStore[\E\]` (document 2, sections 4.1 and 4.4): at each flat layout of `E`, document 3's store class and its constructor. It binds the store's type to the substrate as the base rows bind the number types; the review judged it to meet P-192 on its conditions (its section 3). It is the one answer that reads a trait type's argument, and `E` can carry no variance modifier (document 2, section 4.4); every other trait type is boxed, whatever its arguments;
- for each flat type, the code that makes its box from its slots and opens a box into its slots (section 6), and its zero, every slot's bits zero, which document 3's stores need (its sections 4.4 and 9), awaiting the curator's answer on 3e (the review, A1). The table writes each kind's facts once, in one list by kind: how it travels and is stored, its word count, its load (the mask among it), store and return instructions, its array type, and its conversion of slots to the transaction's `long[]` bits, a fixed rule by kind that document 3's code of rung S1 (document 3, section 9), `SEQV`'s field reader (section 4.6) and rung C9 call. No reader of the table assumes how many kinds the list holds;
- the recursive rule of section 2.2;
- the record format of a value object's layout (below);
- the flatten function of section 4.1, which extends K1's `runtimeSystem/Flatten` (F-561), and `fixesInstance`, whether every value of a type implements the type's own stamped interface: true for every type today, and later the one place that variance changes (`05-variance.md`, section 5.1);
- the descriptor cap of section 4.2.

It has two fronts. The compile-time front reads Fortress types (it needs the `nodes` classes), after both paths have expanded every type alias (F-549), so it sees `BinaryWord[\3\]`, never `Byte`. The run-time core reads JVM descriptors and records, and depends on no class of the checker, since the loader runs it in every program's JVM. The eleven places (F-519) read the table in place of their copies: rung K5 makes `compiler/NativeTypes.java`, the table of the types that cross into Java, read it, and rung C1 the ten others (`00-rungs.md`).

**The record.** The loader sees a program's value type only as a class name in a static argument. It cannot run the checker. So the code generator writes each value object's layout into the object's class, and the loader reads it. Recommendation (Q2): a `static final String` constant field with a `ConstantValue`, such as `$layout = "re:D;im:D"`. A generic value object's template holds its field types with the static parameters named, such as `"x:T"`, and the loader substitutes them at stamping. The loader reads the constant from the class's bytes with ASM's `ClassReader`, and defines no class to read it (document 2, section 2.2). The alternatives: a custom class-file attribute, which works the same way and is harder to read; or computing the layout from the class's instance fields, which depends on field order and on how cells compile.

**A value type of another component.** The compile-time front computes a layout only in the component that declares the type. An api may leave a field out (`Specification/basic/components/source-code.tex:459-460`), so a layout computed from the api could differ from the declaring component's, and the two would name different entries. The importer takes the layout from the facts that the declaring component publishes (`reviews/disk-caches-2026-12-22/REPORT.md`, section 4.3, S2). Without them, the type is boxed there, and the importer calls the boxed entries, which every declaration keeps.

**Who reads the table:**

- the code generator, for descriptors, locals, fields and calls (sections 3 and 4);
- the native wrapper generator and the native-binding template (section 5);
- the numeral fold (F-347);
- the loader's pass and its synthesised classes (document 2);
- walk's choice of an array's store, which asks the same table at the element type that the store factory receives (document 3, section 6.4), through a front over walk's own run-time types;
- `SEQV`'s field reader (section 4.6).

**Test first.**

- `compiler/optimization/UnboxJUTest` (new). It asserts the twelve base rows, and that an `NN8` parameter flattens to `I`; `Byte(b: NN8)` gives N; `At[\16\]` gives I and `At[\n\]` none; a row that reads a size gives `Word`'s kinds at 0 to 7; a type of 256 words is boxed; `CC64` gives DD; `Cell` gives ID; `(ZZ32, CC64)` gives IDD; `Named` is boxed; a value object with a `var` field is boxed; a recursive value object is boxed and the computation ends; a generic value object has no layout at an open parameter and D at `RR64`; `U`, with a body field, gives DD; a value object with no field and `()` give the empty layout; a descriptor whose slots would pass 255 words boxes its widest parameters. It fails first, since `Unbox.java` has no such methods.
- A JUnit test that compiles `value object CC64(re: RR64, im: RR64)`, reads its class from the jar (as `compiler/codegen/ArmInLineJUTest.java` reads a compiled class), and asserts the record `re:D;im:D`. It also asserts that the run-time core computes from the record the same layout that the compile-time front computes from the types. It fails first, since no record is written.
- **The quick checks unchanged.** The table changes no generated code but the layout record: the places read it and give the same answers. The compiler architecture review's byte oracle shows it (its section 3.1), with each value object's layout record the one difference named (`00-rungs.md`, "How each rung is verified"). The three quick checks pass 7 of 7 at one and four threads, with every check line equal to the base's, the times cut.

## 3. The code generator's rules inside one method

**The prototype.** Slice 2's `unbox.patch` adds 511 lines to `CodeGen.java` and `VarCodeGen.java` for its rules G, M and Z, at `RR64` and `ZZ32` only (measured: slice 2, section 3). What it measured, on the product written again at `RR64` (slice 2, section 1):

- G's own gain on the step is within the spread: +0.04 ms and −0.33 ms at one thread, mixed over five rounds (measured). On the product alone, G took 18 % in one session and 2 % in another (measured).
- M took 19 % more on the product alone, every round of three (measured: slice 2, section 1, the product's pairs of minima, +0.11 ms, "[3; all +]").
- Z took 6 % (C4) and 15 % (C5) off the step on top of G, at one thread, every round (measured).

Why G gained nothing on the step: where code is written at `RR64`, its operator calls are small static wrappers, and C2 already removes the boxes inside one compiled method (F-501). In the library's generic code at `T := RR64`, the operators are dispatching functions of 783 and 374 bytes, which C2 does not inline (F-302). That is the loader's domain (document 2, rule a).

### 3.1 Rule G, in its general form

An expression whose static type is flat compiles to its layout's slots on the JVM operand stack, where its producer gives slots and its consumer takes them.

**Producers that give slots:**

- a numeral at a flat place: already one JVM constant (F-347);
- a read of an immutable local of a flat type;
- a call of an unboxed entry (section 4.1), the native-binding template's call among them (section 5);
- a read of a flat field (section 4.6);
- a construction of a flat value object: its parameters' slots, then its body fields' slots, which the construction computes from their initial-value expressions in text order, are the value, and no object is made;
- a tuple expression whose elements are flat;
- a field selection on a flat value, as `z.re`: it keeps that field's slots and drops the others; no call;
- an `if` or `case` whose arms are flat at one type.

**Consumers that take slots:** a binding of an immutable local; an argument of an unboxed entry; the result of an unboxed entry; a field initialiser; a condition of `if` or `while` (a `Z` slot, tested by `ifeq` with no `FBoolean`); a field selection; a tuple's destructuring.

**Elsewhere** the value is boxed, at the boundary of section 6.

**An immutable local** of a flat type that no closure, local function or task names lives in JVM locals, two words for each `D` or `J` slot. The code generator already decides which locals are captured (`VarCodeGen.LocalMutableVar`, `compiler/codegen/VarCodeGen.java:464-470`).

**Not part of the rule: a table of operators.** Slice 2's `ubOp` named the library's `RR64` and `ZZ32` operators by their checker names and wrote their helpers into the patch (slice 2, decision 6). P-190 reaches that table (review, section 3, option 2c). The general form calls every declaration through its unboxed entry, by the declaration's types. Where the declaration's body is a native binding, the unboxed entry is the helper's call (section 5). C2 inlines what is left.

### 3.2 Rule M: mutable locals in JVM locals

A mutable local of a flat type that no closure, local function, task or `atomic` block names lives in JVM locals, in place of its `MutableFValue` cell. Today every such local is a cell ("LocalMutableVar's must be MutableFValues", `VarCodeGen.java:465`), whose field is `volatile` (`compiler/runtimeValues/MutableFValue.java:19`). A local that an `atomic` block names keeps its cell, so that the transaction tracks it (`runtimeSystem/Transaction.java:211`, `TXRead(MutableFValue)`).

Measured: M took 19 % off the product alone beyond G (slice 2, section 1); its loader twin, rule c, took 0.7 and 0.6 ms (5 %) off the step at one thread, every round (slice H, section 1).

### 3.3 Rule Z's general form: local functions

A local function that only its own block calls, with a parameter or a result of a flat type, gets an unboxed entry (section 4.1). The block's calls use it. Slice 2 built this at `ZZ32` as `apply$ZZ32` (slice 2, section 3). Its measured gain is in section 3's list.

**A finding that binds the design.** Inside a generic method, a forked arm is a task class that the loader does not stamp, so a class name of the template in the arm's code stays the template's. Slice 2's first Z named the closure's class and failed at four threads with a `ClassCastException` (slice 2, section 2, item 4, and its fact 5). The fix: the arm reaches the entry through an interface of the component, one for each descriptor, which no instantiation renames. Section 4.1 keeps this device for entries whose descriptors name no static parameter.

### 3.4 One principle: unbox a value with its producers and consumers

Two measurements say that a variable unboxed apart from the operators that read it loses:

- Z without the counters' cells moved the `ZZ32` boxes from the arithmetic into the cells (slice 2, fact 4).
- The counters in `int` slots without their operators made the step 30 % (C4) and 24 % (C5) slower at one thread, every round (measured: slice H, section 1, rule i; F-501).

So a type becomes flat in its locals only in the rung that makes its operators' entries unboxed. Rule G states this already: slots only where the producer gives them and the consumer takes them. Section 9 keeps G and M in the rung that builds the entries.

**Test first** (sections 3.1 to 3.4):

- Shape (JUnit, as `ArmInLineJUTest`): compile the arithmetic form's `orbit` and its `RR64` twin (section 7). Assert that `z`, `i` and `go` are JVM locals of `D` and `I` and `Z` slots, that no `MutableFValue` is made for them, and that the loop holds no `new` and no `make`. It fails first: today each is a cell.
- Values (harness, `ProjectFortress/one_library_tests/`): the arithmetic form's asserts; a loop over a mutable `String` local, which must keep its cell and its values; a local that an `atomic` block names, at `RR64` and at `CC64`, run at four threads.
- The quick checks unchanged (section 8).

## 4. Representations across descriptors

No probe carried a value across a descriptor: every descriptor kept `FRR64` (review, section 3, "What no probe did"). This section designs that part. Nothing in it is measured.

### 4.1 Entries, and the flatten function

**Which declarations.** Each top-level function, method, functional method, getter, local function and object factory whose boxed descriptor holds a flat type gets unboxed entries.

**Flatten, in two forms.** The table's flatten function maps a boxed descriptor to an unboxed one:

- each parameter of a flat type becomes its layout's slots, in order; a parameter of zero slots adds nothing;
- a result of one slot becomes that slot; a result of zero slots, `()` among them, becomes `V`; a result of several slots becomes `V`, with a carrier as the last parameter (section 4.3);
- **the instance form** keeps the receiver as the JVM receiver, a box (`this`), and flattens the other parameters. Every method that a JVM interface declares or implements has it, since an interface call chooses by the JVM receiver;
- **the static form** is for a method of a flat value object: a static method whose first parameters are the receiver's slots. A call whose static choice is the method (section 4.4) uses it, and makes no box of the receiver.

A value object's method that implements a trait's method has both forms: the instance form, which the trait's interface declares where its stamped descriptor holds a flat type (document 2, section 3.4), and the static form. Its instance entry opens the receiver and calls its static entry.

The code generator computes the boxed descriptor as today (`NamingCzar.jvmSignatureFor`) and applies flatten. The loader applies the same function to a stamped descriptor, a stamped generic value object's methods included (document 2, section 3.4). So both layers compute the same entries for the same declaration, by construction. This is what makes them one mechanism.

**Names.** The instance form: the boxed name, then `$u`, then a short digest of the types that flatten took out of the boxed descriptor, each with its position. The static form: the boxed name, then `$us`, then the same digest. The digest keeps apart two overloads whose descriptors flatten alike: `f(x: RR64)` and `f(x: Meters)`, for `value object Meters(v: RR64)`, both flatten to `(D)`. It reads no type that stays boxed, so a template's `get(i: ZZ32): T` has one name in the template and at `T := String`, where the loader's pass does not run (document 2, section 2.1). The examples in this folder (`TIMES$u`, `get$u`, `make$u`) omit the digest.

**The entries.** An unboxed entry holds the body. The boxed entry opens its arguments, calls the unboxed entry and boxes the result. Slice 2's Z did the same: "the arrow's `apply` opens the boxes and calls it" (slice 2, section 3).

**Reach.** A caller reaches an unboxed entry where the call's static choice is one declaration (section 4.4), or through an interface that declares the entry (sections 4.9 and 4.11; document 2, section 3.4). A forked arm inside a generic declaration reaches entries whose descriptors name a static parameter once its task class is stamped (document 2, section 3.7, rung LT); until then such a value crosses the arm boxed, as staging (section 6).

### 4.2 Parameters

Each flat parameter travels as its layout's slots, in order: `orbit(c: CC64)` takes `(DD)`, four words. A parameter of zero slots takes none.

**The JVM's limit (Q3).** A method descriptor holds at most 255 words, the receiver included (the JVM specification, section 4.3.3). Flatten keeps every descriptor under it: where the flattened descriptor would pass 255 words, the parameters of the widest flat types, from the last, travel boxed until it fits. That is the only place where a flat type is boxed in a descriptor, and the JVM forces it; the review recommends the JVM's limit over a cap of the design's own (its A2). No program of the record comes near it: `HH64` takes 8 words.


### 4.3 Results

- **One slot:** natively, as its kind travels: `D`, `I`, `J`, `F` or `Z`. An `RR64` result needs no object, whether C2 inlines the callee or not.
- **Several slots (Q1).** Three ways:
  - **R1, the box.** The unboxed entry answers the value's box. C2's escape analysis removes it where the callee inlines (F-501). Where it does not inline, each call makes a box. It is staging, not the design: a static type fixes the representation there, which P-191 leaves unboxed, and rung C4 replaces it with R2.
  - **R2, a carrier that the caller passes.** The unboxed entry takes one more parameter, a carrier of the result's layout, writes the slots into it and answers `V`. The carrier's class is one for each layout, such as `Slots⟦D;D⟧`, which the loader synthesises as it synthesises tuple classes (`runtimeSystem/InstantiatingClassloader.java:343`, `:2142`; document 2, section 3.4). The caller makes one carrier in each JVM activation that needs one, at its first use, keeps it in a local, passes it to each call, and reads the slots right after the call. Where both inline, escape analysis removes the carrier. Where the callee does not inline, there is one carrier for each activation of the caller, not one for each call. A carrier belongs to one activation: the code never stores it in a field, captures it, or hands it to another task. A callee that answers the result of another call of the same layout passes its own carrier on.
  - **R3, a per-thread return area.** The callee writes the slots after the first into fields of the current worker thread, and answers the first slot. There is no allocation, but there is a thread lookup at each return and each read, the stores stay where both inline, and code off the pool's threads needs a second path.
- **Recommendation: R2** (this document's, for the coordinator to confirm). It is the one way in which a multi-slot result makes no object for each call whether C2 inlines or not, as an `RR64` result makes none. R1 lands in rung C2b, R2 in rung C4 (`00-rungs.md`), measured on the arithmetic form, whose `orbit` answers `(ZZ32, CC64)`.

### 4.4 Static choice at leaf types, and the one choice function

**The rule.** A call of an overloaded name whose arguments' static types are all leaf types: the code generator chooses, at compile time, the declaration that the run-time dispatch would choose, and calls its entry directly, the unboxed entry where its types are flat.

**Why it is sound.** A value of a leaf type is of that type's class at run time: an object cannot be extended (P-178 for the number types; every object is a leaf). So the run-time types are the static types, and the dispatch's choice is fixed. The plan said the same of `RR64`: "a call on it of `RR64`'s own declaration needs no test" (`perf-probes/unboxing-plan/PLAN.md`, section 3, "Risks").

**The one choice function (Q10).** The code generator at compile time and the loader at stamping (document 2's rule a) must choose alike. So one function chooses for both, as one flatten function computes the entries for both. Its inputs:

- the overload set's arms, in the order in which the dispatch method tries them, each with its tests and its callee's entries, a test being the parameter's type, its stem and arguments, and not a JVM class alone: the arms data that the code generator writes beside each dispatch (section 4.5);
- for each argument, the set of JVM types that its leaf class is an instance of: the class and every supertype, as the class files list them.

Its answer: the first arm whose every test holds for the arguments' sets, every earlier arm failing; or none, where an argument is no leaf, a set is incomplete, or a test's type does not fix its instance (section 2.5). The code generator supplies the sets of the classes that it writes, the loader those of the classes that it reads; both read the interface lists that the code generator wrote. The function lives in the table's run-time core (section 2.5), which both layers load.

**Where it does not fire.** Where the choice cannot be made at compile time, the call keeps the dispatch: a candidate with a `where` clause on its own static parameters, checked at the call (P-151); an argument whose static type is a trait or a type parameter.

**Test first.** Values (harness): overloads `f(x: RR64)`, `f(x: CC64)`, `f(x: Number)` and `f(x: Any)`, each answering a different value; calls at leaf static types, at `Number` and at `Any`, at `RR64`, `CC64`, `ZZ32` and `String`. Shape: the calls at leaf types are `invokestatic` of the chosen unboxed entry, with no dispatch method between. JUnit: the choice function answers alike on the sets that the code generator computes and on those that the loader reads from the written classes.

### 4.5 Dispatch methods and their arms

Today a dispatch method tests its arguments' run-time types, from the most specific declaration to the least (`compiler/OverloadSet.java:1168`, the `instanceof` of each arm; `:2324`, `generateAnOverloadDefinitionInner`).

- **Its descriptor.** A parameter position where every declaration of the set has one and the same flat type carries that type's slots, and its arms do not test it. Every other position carries a box. The result is flat where every declaration answers one and the same flat type. By the Return Type Rule, a more specific declaration's return type lies below the other's; a flat type is a leaf, so the two agree, or the general one answers a trait and the result is boxed.
- **An arm.** It tests only the boxed positions, as today. When it has chosen a declaration, it opens each boxed argument whose parameter type in that declaration is flat: a `checkcast` to the value's class, then its slots (`getValue()` for a payload, the fields for a value object). It passes the flat positions' slots as they came, and calls the declaration's unboxed entry. Where the dispatch's result is boxed and the declaration's is flat, it boxes the result.
- **A caller** with a flat argument at a boxed position boxes it at the call.
- **The arms data.** The code generator writes each dispatch's arms as a data constant beside it, in rung C3, the rung that changes the dispatch methods' descriptors, and the choice function reads it in both layers (section 4.4; document 2, section 3.1). The library's generic dispatching functions, as the generic `+` at `T`, are stamped by the loader, whose rule a then replaces their calls where the stamped arguments are leaves (document 2, section 3.1); rule a lands after C3. Each arm's declared result type is in the data too: under P-48 the dispatcher's own result type bounds the instance of a generic arm (R-538; `05-variance.md`, section 5.4).

**Test first.** Values: an overload set with one position that every declaration types `RR64` and one position at `Number`, `CC64` and `String` in turn; calls through the dispatch, at one and four threads. Shape: the dispatch method's descriptor carries `D` at the first position, and the arm for `CC64` calls `$u` with four `double` words.

### 4.6 Fields

- **An immutable field of a flat type** is stored as one JVM field for each slot, in the storage form of its kind, `final`, named from the field and the slot (`re`, or `pos$re` for a field `pos` of type `CC64`). This holds for a reference object's fields and for a value object's own fields, the fields of its body included. `CC64`'s class then holds two `double` fields, and its box is one object, not three. Today each field is an `FRR64` box: the factory loads each parameter with `ALOAD`, where the team's comment reads "when we unbox, this will be type-dependent" (`compiler/codegen/CodeGen.java:6247-6250`).
- **The factory.** The boxed factory `make(boxes)` stays. The unboxed factory `make$u(slots)` takes the parameters' slots, computes the body's fields from their initial-value expressions, and answers the box. A construction at a flat place makes no object (rule G), and computes the body's fields the same way.
- **A field read** on a flat value takes the slots (rule G). On a box, it reads the JVM fields directly, or calls the getter's unboxed entry.
- **A `var` field** of a reference object compiles today to a cell that the object holds (`VarCodeGen.MutableFieldVar`, `VarCodeGen.java:208`). It takes the cells of section 4.7, of any number of slots.
- **The zero of a type with body fields.** Document 3's element never written reads every slot's bits zero (its section 4.4, rule 3e). For a type with body fields, that value can be one that its factory cannot make: for `value object U(x: RR64) inv: RR64 = 1/x end`, a `U` whose `inv` is zero (the review's example, its A1). This waits on the curator's answer on 3e.
- **`SEQV`'s field reader.** `equalityRule.fields` reads each declared field by reflection and compares a value that is no Fortress object by `equals` (`nativeHelpers/equalityRule.java:83-92`). A flat `double` field read by reflection is a `Double`, whose `equals` compares `doubleToLongBits`, which makes all NaNs one. P-168 asks that a float compare by its bits, as `sEquiv` already does for an `FRR64` with `doubleToRawLongBits` (`equalityRule.java:45-50`). So the reader must compare a flat field by its raw bits.

**Test first.** Shape: `CC64`'s class has two `D` fields and a `make$u(DD)` factory; `value object U(x: RR64) twice: RR64 = x + x end` has two `D` fields, and its `make$u(D)` computes `twice`. Values: `compiler_tests/StrictEquivalenceRuleCompiled.fss`'s `CC64` cases, and `tests/ValueObjectCC64Walk.fss` compiled, stay green; printing a `CC64` prints the same text; a `U` made at a flat place and by the boxed factory are `SEQV`. A JUnit test of `equalityRule`: a Java class that implements `ValueObjectMark` with two `double` fields stands in for a flat value object's class; two of its objects whose first fields are NaNs of different bits (made with `Double.longBitsToDouble`) must not be `SEQV`. It fails first: today's reader answers true, through `Double.equals`.

### 4.7 Cells

- **A mutable local that nothing captures:** rule M (section 3.2).
- **A captured mutable variable of a flat type, and a `var` field,** get a cell of the type's layout: for one slot, a cell class with one `volatile` field of the form in which the slot travels, so that an `NN8` takes the `int` cell, as `MutableFValue`'s field is `volatile` (`MutableFValue.java:19`); for several slots, a cell with one `volatile` field for each slot. The generated code keeps its transaction check before each access (`BaseTask.inATransaction()`, the calls in `VarCodeGen.java`).
- **Inside a transaction,** a flat cell is logged by its bits. Document 3 designs the log (its section 3.5): the cells implement its interface `FlatCell`, the cell itself is the key, the recorded value is a `long[]` of bits, validated by bits, and generated code calls typed entries, `TXReadD(FlatCell)`, `TXWriteD(FlatCell, double)` and the like. It lands in the cells' rung C7a, after document 3's rung S1 (`00-rungs.md`).
- **A whole multi-slot read outside a transaction (Q5).** A commit writes a multi-slot cell's slots one by one, so a reader outside `atomic` could see half of a commit (as document 3 finds for an array element, its section 4.3). The cell takes document 3's check for an element, M1': a field of the cell that a transaction sets when it first puts a write to the cell into its write set, read after the slots and an acquire fence; where it is set, the read is done again by the sequence-lock read against the global lock. One rule then serves elements, cells and fields (the review's recommendation, its A2). This document first kept a box in such a cell; it keeps none now. Document 3's section 3.5 still names the box as document 1's choice, and gives the flat form as the branch that serves once the box goes: that branch applies.
- **Racing writes of a multi-slot cell outside `atomic`**, from two tasks, can interleave their slots. It is the question that the review puts for array elements, held for the curator (its A4); this rule waits on his answer.


### 4.8 Tuples

A tuple of flat elements has its elements' layout (section 2.2).

- **As a parameter:** its slots. Today a factory's single tuple parameter is already spread into its elements (`CodeGen.java:6240-6243`).
- **As a result:** a carrier (section 4.3). The destructuring `(n, z) = orbit(c)` reads the carrier's slots into JVM locals.
- **At a boxed place** (`Any`, a trait, an open type parameter): the tuple's box, today's `ConcreteTuple⟦…⟧` class, which the loader makes (`InstantiatingClassloader.java:343`, `:2142`). Its fields of flat element types become flat by section 4.6's rule. That is a change of the loader's synthesis (document 2, section 3.4).

### 4.9 Closures and arrow interfaces

- **The interface.** A function value's arrow interface, which the loader makes (`instantiateArrow`, `InstantiatingClassloader.java:1039`), gets an unboxed `apply` entry by flatten, where its domain or range holds a flat type, beside the boxed `apply`.
- **The implementations.** Closures extend the abstract arrow class that the loader makes (`instantiateAbstractArrow`, `:1257`). It bridges each entry to the other. A closure compiled at an arrow type with flat parts puts its body in the unboxed entry, and inherits the boxed bridge. A wrapped arrow (`instantiateWrappedArrow`, `:1116`) implements the unboxed entry by boxing and calling the wrapped function's boxed `apply`.
- **No default bodies (Q11).** Class files are at version 69 (P-199; F-521), so an interface could give an unboxed entry a default body that boxes and calls the boxed one. This design gives none: each class that implements an arrow interface carries both entries, itself or from the abstract arrow class. A forgotten entry then stays an error, which a check of the class files can report (`RANKED.md`, item 1), where a default would hide it as a slow call. Two default bodies for one entry, inherited from two instances of one trait, would also conflict, and the JVM refuses that call (`perf-probes/variance/JvmShapes.java`).
- **A caller** that holds a function value of an arrow type with flat parts calls the unboxed entry.

**Test first.** Values: a closure at `RR64 -> RR64`, at `CC64 -> CC64`, at `ZZ32 -> ZZ32` and at `String -> String`, called as a value, passed to a generic function, and wrapped by a cast to a wider arrow type; at one and four threads. Shape: the closure's class has the unboxed `apply` and the call site uses it.

### 4.10 Tasks and arms

A task object captures its free variables as fields (`VarCodeGen.TaskVarCodeGen`, `:615`; `MutableTaskVarCodeGen`, `:665`).

- An immutable capture of a flat type is a flat `final` field. The code writes it before the fork, and the fork makes it visible to the task (`reviews/array-store-memory-model-2026-12-13.md`, section 2.5).
- A mutable capture is a cell (section 4.7).
- An arm's result of a flat type is a flat field of its task, read after the join.
- A forked arm inside a generic declaration: section 3.3's limit, which rung LT removes (document 2, section 3.7).

**Test first.** Values: `do … also do …` whose arms answer an `RR64`, a `CC64`, a `ZZ32` and a `String`, and write a captured `var` of each type inside `atomic`; at four threads, in several runs, since one passing run does not prove that a race is absent.

### 4.11 Overriding, and the interfaces of traits

A method that implements or overrides a trait's method whose parameter or result type is a trait or a type parameter keeps the boxed entry that the trait's interface asks, and adds its unboxed entry for calls whose static choice reaches it. The plan named the case: "A method declared at `T` and defined at `RR64` … needs a bridge between the two descriptors" (`PLAN.md`, section 3, "Risks").

A class that the code generator compiles at a flat instance of a trait, such as C4's `PView` below `Matrix[\RR64, …\]`, implements the unboxed entries that the trait's stamped interface declares at that instance (document 2, section 3.4). Both layers compute these entries by flatten, so they agree.

**A trait's body that a flat type inherits (Q12).** Its `self` is typed by the trait, so no static type fixes the representation, and `self` is a box. Today a built-in number inherits only `asDebugString`, `ilkName` and `toString` so (read by `javap` in the one library's classes). Once the integers extend their words (P-201), `lowHalf`, `bit`, `signedLT` and the words' other members are such bodies, and `y.lowHalf` on a `ZZ64` makes a box at each call that C2 does not inline. Recommendation: keep the box, and count the bytes that such a loop allocates once C2b and the words are built. If the boxes stay, a general rule serves every trait: the inherited body is compiled again for the flat type, with `self` as its slots.

## 5. The native-binding template (P-191)

**Today.** A binding `builtinPrimitive("pkg.Class.method")` compiles to an `invokestatic` of `method` in a generated wrapper class `native.pkg.Class`. The wrapper opens each argument with `getValue`, calls the helper and boxes the result with `make` (F-301; `compiler/nativeInterface/FortressMethodAdapter.java`). A call of `RR64`'s `+` from code written at `RR64` goes through four frames: `FortressLibrary.+(FRR64,FRR64)`, then `RR64."+?0"`, then `"+?0?"`, then `native/…/simpleDoubleArith.doubleAdd(FRR64,FRR64)` (slice 2, section 3, by `javap`).

**The template.**

1. **In the declaring component.** For a declaration whose body is a native binding (after `compiler/BuiltinPrimitiveRewriter.java`'s rewrite into a synthetic `import java`), the code generator emits the unboxed entry as the helper's call on the unboxed parameters, and nothing else: for `RR64`'s `+`, `invokestatic simpleDoubleArith.doubleAdd(DD)D`. The helper's Java signature gives the slots. The checker already checks the declaration against that signature (P-58).
2. **At the call (Q4).** Where the caller can read the callee's body, the caller emits the helper's call itself, and no frame of the declaration stays. It can read the body in its own component, and another component's in the facts that it publishes (section 2.5). The numeral fold's road, another component's analysed tree in the caches folder, does not serve: its answer depends on what lies in the folder (R-1576). Elsewhere the caller calls the unboxed entry, a method of a few bytes that C2 inlines.

So the path of `x + y` at `RR64` becomes one `invokestatic` of a helper of a few bytes, from two to four frames shorter. C2's depth limit counts frames (it inlines to depth 15, `MaxInlineLevel`: F-302). That is P-191's point: C2's budget goes to the program's calls, not to the bridges.

**Which helper.** The template calls the helper that the binding's string names, by its class and method name, at the Java overload whose parameter types are the flattened ones, the receiver's representation included: `doubleAdd(DD)D` for `RR64`'s `+`; for the store's `get` at a flat element type, the overload over the store class that the table answers for the receiver (document 2, section 4.1). Java's own overloading on parameter types picks it, so no table of names is needed. Where the helper has no overload at the flattened types, the call keeps the boxed path. The store's factory takes the same arguments at every element type, so the table's row for the store's type names its constructor instead, as the base rows name each payload's `make` (document 2, section 4.1).

**The transfer helpers.** At `NN32`, `NN64`, `Char` and the four 8- and 16-bit types, the rewriter wraps a binding's helper in two of fourteen transfer helpers (`compiler/BuiltinPrimitiveRewriter.java:184-207` at `8d7128af67`). Thirteen return their argument. The fourteenth refuses a code point out of range (`nativeHelpers/simpleChar.java`), so that check moves into the helpers that make a `Char` before the template drops the transfer.

**The caches (Q4).** A caller that emits another component's helper call depends on that component's binding, and must be compiled again when the binding changes. The record of the facts that a compile read holds that dependency (section 2.5).

**No table of operators, and no table of opcodes.** The helper is the operation. A `dadd` in place of `invokestatic doubleAdd` would need a table from helper names to opcodes. That table would buy nothing that C2 does not give: it inlines a static method of a few bytes (the JDK's `MaxInlineSize` of 35 bytes, a default not printed in the record).

**What remains of the wrapper.** The boxed path. The declaration's boxed entry and the `native.` wrapper serve the callers that hold boxes: a dispatch arm at a boxed position, a function value of the operator, code at a boxed type. Recommendation (Q8): fold the `native.` wrapper into the declaration's boxed entry (open the boxes, call the helper, box), so that the boxed path loses one frame too. It is an optional rung.

**Walk.** Walk calls the named helper (P-58, P-191). The compiled path calls the same helper on the same operands in the same order, so the two paths give the same values (P-180).

**Test first.** Shape: a program's own native-bound function (bound as `ProjectFortress/compiler_tests/NativeHelperBindingCompiled.fss` binds one) and `RR64`'s `+`: each unboxed entry's code is exactly one `invokestatic` of the helper and a return; a caller in the same component calls the helper itself. Values: the same results on walk and compiled, at `RR64`, `ZZ32` (whose helpers raise `IntegerOverflow`: a test at the overflow) and `Boolean`. It fails first: no unboxed entry exists.

## 6. The boxed boundary

### Exactly when a value is boxed

1. **At a place whose static type is not flat:** `Any`, `Object`, a trait type, a union, an arrow's boxed position, an open type parameter in a template until the loader stamps it, a dispatch method's boxed position.
2. **Where it crosses into code whose types do not fix it:** a call that keeps a dispatch with a boxed position (section 4.5); a trait's interface method declared at a trait or a type parameter (section 4.11); a closure's boxed `apply` (section 4.9); the `native.` wrapper's path (section 5).
3. **A flat type in a descriptor past the JVM's limit** (section 4.2), which the JVM forces.
4. **At the run time's services that take objects:** `SEQV`, and `=` where it falls back to `SEQV` (`equalityRule.sEquiv(Object, Object)`); `asString` and printing; `typecase` and `asif` on a subject whose static type is not a leaf (on a leaf, the arm is known at compile time); an exception, a label's `exit` with a value; a multi-slot cell's log inside a transaction, where document 3's section 3.5 keeps one.

Nowhere else, once the rungs have landed. A place whose static type is a flat type then never holds a box.

**Staging: boxes that a later rung removes.** Each of these is a place where a static type fixes the representation, which P-191 leaves unboxed; each is boxed only until its rung lands (`00-rungs.md`):

- a multi-slot result, until rung C4's carrier (section 4.3);
- a value of a type parameter across a forked arm inside a generic declaration, until rung LT (document 2, section 3.7);
- in stamped code, a value under a stack instruction that the pass cannot follow (document 2, section 3.5), until rung L6 or a later rewrite;
- `SEQV` at a flat static type, until Q7's rung C9.


### The conversions at the boundary

- **Box.** The type's box factory: `F<T>.make(slot)` for a payload, as `FRR64.make(D)`; a value object's `make$u(slots)`; a tuple's class constructor. Each box is a new object. A value object has no identity (`objects.tex:24-33`; the team's note "No object identity", `future.tex:39`), and `SEQV` compares it by content (P-168), so two boxes of one value are not told apart.
- **Open.** A `checkcast` to the type's class, then its slots: `getValue()` of a payload, the fields of a value object, the elements of a tuple. Where the static type fixes the class, the cast cannot fail.
- **A box made and opened at once** is never emitted by the code generator. In stamped code, the loader's rule p removes such pairs (document 2, section 3.3).
- **Bits.** Boxing and opening never change a value: a box holds the same bits.
- **A numeral at a boxed place** stays today's one value, made once (F-347).

### `SEQV` at a flat static type (Q7)

Recommendation: a later rung compiles `SEQV` of two values of one flat type slot by slot, each `D` and `F` slot by its raw bits, as `sEquiv` compares a payload (`equalityRule.java:45-50`). That is a rule by representation. Until then, `SEQV` boxes both operands and calls `sEquiv`.

## 7. `CC64` beside `RR64`, end to end

The running example is the arithmetic form's `orbit` (`cc64-stress/CC64Mandelbrot.fss`; F-511):

```
value object CC64(re: RR64, im: RR64)
  getter norm2(): RR64 = (re re) + (im im)
  opr +(self, other: CC64): CC64 = CC64(re + other.re, im + other.im)
  opr TIMES(self, other: CC64): CC64 =
    CC64((re other.re) - (im other.im), (im other.re) + (re other.im))
end

orbit(c: CC64): (ZZ32, CC64) = do
  var z: CC64 := CC64(0.0, 0.0)
  var i: ZZ32 := 0
  var go: Boolean := true
  while go do
    z := (z TIMES z) + c
    i := i + 1
    go := (z.norm2 <= 4.0) AND (i < maxIter)
  end
  (i, z)
end
```

Its `RR64` twin writes the same loop over a real `z: RR64`, with `z z + c` and `z z <= 4.0`.

### 7.1 Today

Every value is a box (F-511: "Both are boxed on both paths"). `c` is a `CC64` object that holds two `FRR64` objects. `z`, `i` and `go` are `MutableFValue` cells. In its bytecode, each `TIMES` makes a `CC64` and six `RR64` boxes, one for each product, sum and difference; C2 removes those that do not escape its inlined code (read in the code, not measured). The boxed baseline is the benchmark forms' steady time (measured: F-511; `cc64-stress/REPORT.md`, section 6), compiled on the one library at one thread, `CC64MandelbrotBench.fss` and `CC64MandelbrotStoredBench.fss` over a 512 × 256 grid with a cap of 256, 3,610,246 orbit steps a sweep: 57.0 ms a sweep (15.8 ns an orbit step) for the `while` counter, 33.8 ms (9.3 ns) for the tail-recursive counter, and 99.8 ms (27.6 ns an orbit step, all work counted) for the stored sweep. Passes scatter about ±10 %, and the medians of runs differ by up to 9 %, so a comparison against it needs several runs on one host and boot, or a difference well beyond 10 to 15 % (F-526).

### 7.2 Under the design

| construct | `RR64` twin | `CC64` | rule |
|---|---|---|---|
| `orbit`'s parameter | `(D)`, 2 words | `(DD)`, 4 words | 4.2 |
| `orbit`'s result `(ZZ32, X)` | carrier of ID | carrier of IDD | 4.3, 4.8 |
| `var z`, nothing captures it | one `double` local | two `double` locals | M |
| `var i: ZZ32`, `var go: Boolean` | an `int` and a `boolean` local | the same | M |
| `CC64(0.0, 0.0)` | | two `dconst_0`: no object | G |
| `z TIMES z` / `z z` | static choice: `RR64`'s juxtaposition, a native binding: `doubleMul(DD)D` | static choice: `CC64.TIMES$u(DDDD, carrier)`, a program's own method | 4.4, 5, 4.1 |
| `… + c` | `doubleAdd(DD)D` | `CC64.+$u(DDDD, carrier)` | 4.4, 5 |
| inside `CC64.TIMES$u` | | `re other.re` and the rest: the receiver's and the argument's slots, the helpers, the result's slots into the carrier | G, 5 |
| `z.norm2` | | `CC64.norm2$u(DD)D` | 4.1 |
| `… <= 4.0`, `AND` | the helpers' `Z` | the same | 5 |
| `while go` | `ifeq` on a `Z` local | the same | G |
| `(i, z)` | the carrier's slots set | the same | 4.3 |
| `countOrbit(z0, c, i)`, tail recursion | `(DDI)I` | `(DDDDI)I` | 4.2 |
| `SUM[r <- 0#h, k <- 0#w] imperative(cell(r, k))` | a closure over `r`, `k` answering `ZZ32` | the same | 4.9 |
| `z = CC64(zre, zim)` in `spot` | | `SEQV`: both boxed (until Q7's rung) | 6 |
| `println(… z.re …)` | a box, for the string concatenation | the same | 6 |

The orbit's loop then makes no object, at any tier of the JVM: its bytecode holds no `new`. Where C2 inlines `TIMES$u` and `+$u`, escape analysis removes the carrier; where it does not, `orbit` makes one carrier for each call of `orbit`, not one for each step.

### 7.3 What `CC64` asks beyond `RR64`

Each item is general: it holds for any value type, and none names `CC64`.

- two slots for one parameter (section 4.2);
- two JVM locals for one local (rule M);
- a carrier for one result (section 4.3);
- flat fields in the value object's own class (section 4.6);
- a construction that makes no object, and a field selection that is a slot selection (rule G);
- a value object's methods as static unboxed entries over the receiver's slots (section 4.1).

The stored form (`CC64MandelbrotStored.fss`) adds the store. `zs2[r, k] := z` becomes a call of the stamped `put`'s unboxed entry with the index pair's two `int`s and `z`'s two `double`s, down to the store's `double` array. Document 2 designs that path (its section 4).

### 7.4 How to measure "runs as the native types run" (Q9)

Recommendation, an executable reading of P-192's criterion that **awaits the curator's confirmation** (the review, A3): set each stress program's benchmark form beside a twin that holds the same values at the same layout with the native types, with the same operations in the same order, and time each pair in one session, in paired rounds (`PLAN.md`, section 2, "What to measure"), in several runs on one host and boot (F-526).

- **The arithmetic twin** carries each complex number as two `RR64` variables, the operations written out on them.
- **The stored twin** holds the complex numbers at the layout that the `CC64` array has. Under the recommended layout, interleaved by kind (document 2, section 4.2), that is one `RR64` array of twice the length, `re` at `2i` and `im` at `2i + 1`, so that the pair compares like with like.
- **A planar twin**, two `RR64` arrays, is timed as information. It says what the planar layout would give; a switch to that layout is the curator's (the review, A3).

The criterion holds where the `CC64` form's time is within the rounds' spread of its like-for-like twin's, and its loops allocate no more. The twin is what a programmer writes with the native types alone, so it is "the native types". A ratio against the boxed baseline (F-511) says how far the work went, not whether it met the criterion.


## 8. The tests, and what the quick checks must show

**Three kinds of test**, each written first and seen to fail through the harness or JUnit:

- **Shape** (JUnit, as `compiler/codegen/ArmInLineJUTest.java`): compile a small program, read its class files with ASM, assert a descriptor, an entry, or the absence of `new` and `make` in a loop. It pins the rule itself, with no timing.
- **Values** (harness, in `ProjectFortress/one_library_tests/`, compiled against the one library; walk's twin in `ProjectFortress/tests/` where walk runs it, P-180): each generic at a one-slot number type, at the two-slot `CC64`, at `ZZ32` and at an object type; at one and four threads where the rule touches tasks.
- **Allocation** (a few tests only): a helper that reads the current thread's allocated bytes (`com.sun.management.ThreadMXBean.getThreadAllocatedBytes`), bound as a native for tests. It reads a counter of the JVM, an operation that the language cannot express, as the clock is (P-190's own example). After one warm-up pass, a loop's allocation must be under a small bound. Unboxed bytecode makes no object at any tier, so the test is stable after the change, and it fails before it, since the boxed loop allocates while it runs interpreted.

**What the quick checks must show unchanged, for every rule:** the three quick checks compiled, 7 of 7 at one and four threads; the losses 3.365966947584851 and 3.4242727838717717 at steps 1 and 2 (`PLAN.md`, section 2); every check line equal to the base's, the times cut, as each probe found under all its variants (slice 2, section 4; slice 3, section 4; slice H, section 4). Unboxed code multiplies and then adds as the boxed code does, and never fuses the two. Also unchanged: both stress programs' asserts (F-511), compiled and under walk; `perf-probes/unboxed-store/StoreCheck.fss` from the first rung that touches arrays; the gate's suites.

| rule | the test written first | what it must show |
|---|---|---|
| the table (2) | `UnboxJUTest`; the record's JUnit test | the layouts of section 2.2; the record equals the types' layout |
| zero slots (2.2) | a method answering `()`; a field-less value object as a parameter and a result | no word for it; `V` results |
| G and M (3) | shape of `orbit` and its twin; values of the arithmetic form; a `String` local and a local named by `atomic` keep their cells | JVM locals, no cell, no `new` in the loop |
| Z's general form (3.3) | values of a local function with `ZZ32` and `CC64` parameters, called from forked arms inside a generic function at four threads | no `ClassCastException`; the values |
| entries (4.1) | shape of `CC64.TIMES`'s static and instance entries; a method answering `()` flattens to `V`; values of `f(x: RR64)` beside `f(x: Meters)` | distinct names; both forms; the right overload runs |
| static choice (4.4) | values and shape of section 4.4; the choice function's JUnit test | the most specific declaration; no dispatch between; both layers choose alike |
| dispatch (4.5) | values and shape of section 4.5 | flat positions untested; arms open boxes |
| carrier (4.3) | shape: `orbit$u` takes a carrier; allocation of the orbit loop | no object for each step |
| fields (4.6) | shape of `CC64`'s and `U`'s classes; `SEQV` tests; the raw-bits JUnit test | `D` fields, body fields computed; `SEQV` by bits |
| cells (4.7) | captured `var`s and `var` fields of `RR64` and `CC64` written in `atomic` by parallel arms and read whole outside it | the values; no half-committed `CC64` read |
| tuples (4.8) | destructuring of `(ZZ32, CC64)` and `(String, RR64)` results | the values; the second stays boxed |
| closures (4.9) | values and shape of section 4.9 | the unboxed `apply` used |
| tasks (4.10) | values of section 4.10 | the values at four threads |
| template (5) | shape and values of section 5 | one `invokestatic` of the helper |

## 9. Rungs, in fork 5's order

The rung table, with each rung's dependencies under the batch rules, its earliest batch, what it awaits and its size, and the totals counted once, is `00-rungs.md`; it holds where this section and it differ. This document's rungs, in fork 5's order, the arithmetic first (the coordinator's determination, item 661; the array review, section 6, option 5b):

- **C1, the table** (section 2): the class in `Unbox.java`'s role, ten of the eleven places reading it (the eleventh, `compiler/NativeTypes.java`, through K5), the twelve base rows and their nine kinds, the shape of a row, the layout record, zero-slot layouts. No speed of its own.
- **C2a, one-slot arithmetic** (sections 3, 4.1, 4.2 and 5): unboxed entries in both forms, the native-binding template, G, M and Z's general form, at every one-slot type; the template at the seven types with transfer helpers (section 5) is C8's, after K5. Slice 2's 511 lines for G, M and Z at two types, without entries, are its prototype (measured).
- **C2b, the other value types** (sections 3, 4.1 and 4.2): the same rules at every value type of several slots or of none: static entries over a receiver's slots, constructions as slots with their body fields, field selection, multi-slot locals and parameters, `()` results as `V`; multi-slot results as boxes, staging until C4. The split keeps each type's locals with its operators' entries (section 3.4).
- **C3, static choice and dispatch** (sections 4.4 and 4.5): the one choice function, static choice, the dispatch methods' flat positions and arms, and the arms data. Document 2's rule a lands after it.
- **C4, the carrier** (sections 4.3 and 4.8): R2, tuples as results, the loader's carrier classes.
- **C5, closures** (section 4.9), with the loader's arrow classes.
- **C6, fields** (section 4.6), body fields included.
- **C7a, cells** (section 4.7), with document 3's cell log (its section 3.5), after document 3's S1.
- **C7b, tasks and tuple classes** (sections 4.8 and 4.10).
- **C8, the remaining types:** the template at `NN32`, `NN64`, `Char` and the 8- and 16-bit types, after K5; these seven, `ZZ64` and `RR32` through every rule, mostly tests.
- **The consolidation rungs before them** (the compiler architecture review, section 4.1): K1, flatten v0, in a batch of its own before C1; K2, K3, K4 and K5; and R-1477's frames fix. Their places and dependencies are in `00-rungs.md`.
- **Later, optional:** C9, `SEQV` slot by slot (Q7); C10, the `native.` wrapper folded (Q8).

**What each step is expected to give**, where a probe measured a prototype of it:

- C2a and C2b reach code written at a flat type: the arithmetic stress program, and the programs' own `RR64` code (Adam, the row lift), which no probe compiled with G (slice 2, decision 5). Not measured.
- Document 2's L2a, with C2a's Z, reaches the library's generic code: on the prototypes, 30 % (C4) and 23 % (C5) off the step against the layout alone, and with p 33 % and 30 % off the floor F1, at one thread, every round (measured: slice H, sections 1 and 11). The prototypes named library classes and operators; the general forms are not measured.
- Document 2's L4a, after L3a, reaches the store's reads. The sized-bounds probe timed the leaf under the loader's rules with plain access and `int` counters: 50 % and 44 % off its floor (measured, on rule r's named classes: the array review, section 3, "How they weigh").

**Size.** Document 1's rungs come to 10.5 (estimate; `00-rungs.md`), C1 widened to twelve places and twelve rows included, against the plan's 7 to 10 for the code generator alone (`PLAN.md`, section 3). The difference is the multi-slot work that P-192 adds: the carrier and the value objects' own fields. The whole work, counted once, is in `00-rungs.md`.


## 10. Open risks

1. **One template, stamped forms that differ beyond names.** A template then has several stamped forms whose code differs in more than names, so a defect can show at one instantiation only (`PLAN.md`, section 6). Mitigation: every generic that a rung touches is tested at a one-slot number type, at the two-slot `CC64`, at `ZZ32` and at an object type, with the loader's check of each stamped class on (`-Dfortress.bytecode.verify=true`, which runs ASM's `CheckClassAdapter` in `readAndExpandGenericThing`, `InstantiatingClassloader.java:487-494`).
2. **Generics tested at a number type and at an object type.** The same rule, for the code generator's side: a generic function whose body the code generator compiles once, called from code at `RR64`, at `CC64` and at `String`, must give the same values; the boxed path stays live and is tested.
3. **The two layers must agree on every entry.** Both compute entries by the one flatten function. A JUnit test compiles a class at `RR64` (the code generator's) that implements a stamped interface (the loader's), and calls through the interface.
4. **Forked arms inside generic declarations are not stamped** (slice 2, fact 5) until document 2's rung LT; until then, values of a type parameter cross such an arm boxed.
5. **More boxes at generic crossings.** Today one box flows through many places. Unboxed, a value that crosses twice into boxed code is boxed twice (`PLAN.md`, section 3, "Generics"). Each rung records the boxes left by site, as the probes did (`unboxing-sliceH/sites.py`).
6. **A variable unboxed apart from its operators** makes the step slower (section 3.4: 30 % and 24 %, measured). Rung boundaries keep a type's locals and its operators' entries together: C2a and C2b split by kind of type, never by rule.
7. **The descriptor's 255 words.** Flatten keeps every descriptor under the JVM's limit (section 4.2).
8. **Transactions.** A flat cell inside `atomic` is logged by bits (document 3, section 3.5); a whole read of a multi-slot cell outside it takes document 3's check (section 4.7).
9. **`SEQV` by bits** for flat fields (section 4.6).
10. **Walk's values** (P-180): the compiled path must call the same helpers on the same operands in the same order. The quick checks' byte-for-byte lines guard it.
11. **A forgotten entry.** Every implementer carries both entries (section 4.9). A rung that forgets one gets an `AbstractMethodError` at the first call.
12. **Code size.** Each declaration with a flat type has two entries, a value object's method three. Not measured.
13. **Facts of another component.** A caller that emits another component's helper call, or lays out its value type, depends on facts that no api states. They come by one recorded road, or the caller stays with the boxed entries (sections 2.5 and 5).

## 11. Open questions

The table of section 1, "Left open here", gives each question, its recommendation and the section that argues it. Q9, the reading of the criterion, awaits the curator's confirmation (the review, A3).


## Sources

- POSITIONS: P-17, P-33, P-58, P-62, P-84, P-85, P-151, P-166, P-168, P-178, P-180, P-190 to P-193, P-196, P-199, P-201.
- FACTS: F-18, F-129, F-301, F-302, F-347, F-388, F-497, F-501, F-502, F-511, F-519, F-521, F-543, F-544, F-549, F-561, F-571.
- `reviews/representation-design-review-2026-12-13.md`, sections 1 to 5; `00-rungs.md`; `03-store-and-semantics.md` as revised at `e29e8afd38`.
- `perf-probes/unboxing-plan/PLAN.md`, sections 2, 3, 5 and 6; `perf-probes/unboxing-slice2/REPORT.md`, sections 1 to 5, decisions 5 and 6, facts 2, 4, 5 and 6; `perf-probes/unboxing-sliceH/REPORT.md`, sections 1, 3, 7 and 11; `perf-probes/unboxing-slice3/REPORT.md`, sections 1 and 4; `reviews/array-design-decisions-2026-12-12.md`, sections 1.6, 3, 6 and 10; `reviews/array-store-memory-model-2026-12-13.md`, section 2.5; `cc64-stress/REPORT.md`, sections 1 and 5; review-queue item 661; `coordinator/BOOT.md`.
- The code, at `5f0e12f1b2`: `compiler/optimization/Unbox.java`; `compiler/NamingCzar.java`; `compiler/nativeInterface/FortressMethodAdapter.java`; `compiler/codegen/NumeralCoercionFold.java`; `compiler/codegen/CodeGen.java`; `compiler/codegen/VarCodeGen.java`; `compiler/OverloadSet.java`; `compiler/runtimeValues/MutableFValue.java`; `nativeHelpers/equalityRule.java`; `runtimeSystem/InstantiatingClassloader.java`; `runtimeSystem/Transaction.java`.
- The specification: `Specification/basic/objects.tex:24-35`; `Specification/appendices/future.tex:29-44`; `Specification/basic/memory-model.tex:252-255`.
