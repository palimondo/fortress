<!-- An overview of value types in Fortress for the curator, written 2026-12-17 at his word of 07:1x UTC by an Opus worker, reading only, from `main` at `62957e2680` (whose code, library and specification equal `b5d1d1bf08`'s): what a value type is in the specification, its restart, the team's notes, papers and library; its representation (P-192's recursive rule, what is designed and built, the named limit on sub-word storage, what a byte, bfloat16 or Float16 value type would need); value types with fields of mixed kinds in arrays, at his addition of the same morning; their arithmetic and numerals; their equality (`SEQV`, floats by bits, F-326's flaw, shown here by a run); the specification's `Byte` and `BinaryWord`, and byte input and output; strings where they touch value types; the cost of each on the JVM and what a native backend would change; and the decisions that rung C1's table needs before it is built, each marked settled by the sources or left to him; with a receipt for every claim, and the searches and probes listed at the end, for Fable 5.2's review. -->

# Value types in Fortress: an overview

This note gathers what the tree says about value types, in one place. It reads the team's sources first: the specification (`Specification/`, and the Working Draft in `Specification-1.0-frozen/`), the specification's unfinished restart of 2012 (`Documentation/Specification/`), the team's notes, papers, library and code. Then it reads the record. The peers come last, as context.

How to read the receipts. A citation `file:line` is of `main` at `62957e2680`. A POSITIONS entry is cited as P-N, a FACTS entry as F-N, a ledger row as R-N. A run is cited as "probe Pn" and is listed with its command and output under "Receipts" at the end. A claim from my own knowledge, not checked in the tree, says so. Nothing in the original tree was edited. No Fortress program was run. Three small Java probes ran in a scratch folder against the tree's build and its JDK.

Whose rule is which. A rule that the specification states is the specification's, also where a decision of the curator adopts it. A decision of the curator is his, by its P-number. A design recommendation is the design document's. A determination or a default is the coordinator's. The held list asks for this care (`explorations/coordinator/HELD.md:30`).

## Summary

- A value object has no identity. Its fields are immutable, and two value objects with the same type, environment and fields cannot be told apart, so an implementation may copy them freely (`Specification/basic/objects.tex:35-40`). Tuples and `()` are value objects too (`objects.tex:30-33`). A `value` trait makes every object below it a value object (`Specification/basic/traits.tex:980-983`).
- The team meant a value type to be an unboxed type: flat, of fixed size, with no header in a field or an array element (`Specification/appendices/future.tex:29-44`). The team left only a sketch of that (`ProjectFortress/src/com/sun/fortress/compiler/optimization/Unbox.java`), which no code calls (F-129, F-502).
- Today every value is boxed, on the compiled path too: a `CC64` is one object that holds two `RR64` boxes (F-511; `explorations/representation-design/01-table-and-codegen.md:430`).
- P-192, the curator's decision, gives a program's own value type its unboxed representation by one recursive rule by type: a value object whose fields all have flat representations is flat, the concatenation of its fields' slots. The design is in `explorations/representation-design/`, documents 1 to 3, with the rung table `00-rungs.md`. Nothing of the table is built yet. Climb batch 42 carries its first rung, K1 (`explorations/coordinator/CLIMB-BATCH-42.md:1`); rung C1 builds the table in the batch after it (`00-rungs.md:42`).
- The design has five slot kinds: `int`, `long`, `float`, `double` and `boolean` (`01-table-and-codegen.md:12`; `03-store-and-semantics.md:8`). So a value object over 8 or 16 bits gets an `int` slot and an `int[]` store: correct and unboxed, but not compact. Document 1 names this limit (`01-table-and-codegen.md:76`).
- The team's own sketch had byte and short kinds, and 8- and 16-bit integer types (`Unbox.java:23`, `:46-64`, `:96-113`). The specification names 8- and 16-bit integer types (`Specification/basic/types-vals-vars.tex:600-604`) and a `Byte` (`Specification/advanced-lib/binary.tex:546-554`). The library has none of them (receipt G1).
- On the JVM a byte or 16-bit value costs nothing extra to compute: the JVM computes in `int` and narrows only when it stores (probe P2). Half-precision floats convert to and from `float` by intrinsics on this machine (probe P2). The JVM does not reach the CPU's own half-precision arithmetic, which this machine has (receipt G9).
- A value type whose fields mix kinds, such as an `RR64`, a `ZZ32` and a `Boolean`, is stored by document 3's design as one Java array for each kind, an element's slots side by side within each (`03-store-and-semantics.md:62-71`). That is neither a pure array of structures nor a pure structure of arrays. The design did not weigh a whole-element byte store. Probe P3 shows its limit on JDK 25: a `byte[]` viewed as `double` gives only plain access, which the design's transactions cannot use.
- `SEQV` compares value objects field by field and floats by their bit patterns. That is the specification's rule (`objects.tex:452-473`), which P-168 has both paths follow. F-326 names a flaw in the compiled helper: a flat `double` field would compare by Java's `equals`, which makes all NaNs one. Probe P1 shows it: the helper answers `true` for two NaNs of different bits.
- Nothing in the tree reads or writes bytes. Every stream is text in UTF-8 (`Library/FortressLibrary.fsi:1291-1316`; `ProjectFortress/src/com/sun/fortress/nativeHelpers/fileOps.java:35`, `:80`). The specification defines no stream at all (receipt G8).
- A `Char` is a code point held in an `int`. A `String` is a reference object stored in UTF-16 and indexed by 16-bit units (R-912). Strings are boxed in every design; they touch value types through `Char`, and through a future `Byte` view of their bytes.
- Of the ten decisions of section 9, three are settled by the sources, two are the coordinator's to make, and five are the curator's. Of his five, only one must be answered before C1 is built: whether its rows carry a storage kind narrower than `int` from the start. The other four wait for later rungs.

## 0. Words

- **value object**: an object without identity, by the specification's rule (section 1).
- **value type**: the type of a value object: a `value object`'s type, a tuple type or `()` (`01-table-and-codegen.md:80`, from `objects.tex:24-33`).
- **box**: a heap object that holds one value. Today every number is a box on the compiled path (F-11).
- **flat**: held without a box, as JVM primitive values.
- **slot**: one JVM primitive value of a flat representation (`01-table-and-codegen.md:12`).
- **kind**: the JVM primitive type of a slot (`03-store-and-semantics.md:8`).
- **layout**: a type's ordered list of slots, written by their letters, `DD` for `CC64` (`01-table-and-codegen.md:14`).
- **the table**: the compiler's one table of representations that P-191 and P-192 decide, and rung C1 builds.
- **sub-word**: narrower than the JVM's 32-bit `int`: 8 or 16 bits.

## 1. What a value type is in Fortress

### 1.1 The specification

- Three kinds of object. "An object is a value object, a reference object, or a function object." It is a value object "if it has a tuple type, the type (), or an object trait type declared with the value modifier" (`Specification/basic/objects.tex:24-33`).
- No mutable field. "A value object cannot have mutable fields, and it is completely determined by its type, environment and its fields" (`objects.tex:35-37`). Changing a field directly "is a static error" (`objects.tex:385-386`).
- No identity. "Value objects with the same type, environment and fields are indistinguishable. Thus, an implementation may freely copy value objects" (`objects.tex:38-40`).
- Examples. "Most objects with simple standard types, such as booleans, numeric literals, IEEE floating-point numbers, integers of every precision, and rational numbers are value objects" (`objects.tex:41-46`). Strings are reference objects (`objects.tex:55-57`), by the revival's revision box at `objects.tex:58-65` (P-166, P-168).
- A "primitive" value. "An object declaration with the modifier value declares a value object that is called in many languages a primitive value" (`objects.tex:378-379`).
- Settable fields are sugar. A `settable` field of a value object abbreviates building a new value object with one field changed, and assigning it to a mutable variable (`objects.tex:387-450`, with the `Complex` example). R-116 records the abbreviation working.
- Value traits. "If a trait declaration has the modifier value, all subtraits of that trait must also have the modifier value, and all objects extending that trait are required to be value objects" (`Specification/basic/traits.tex:980-983`).
- Equality. `SEQV` compares two value objects of one type field by field, "in particular, two binary words are strictly equivalent if and only if they contain the same bit pattern" (`objects.tex:452-473`). Section 5 reads it.
- The memory model. A mutable location of a value type is written whole. A read of it "conceptually causes the entire value object to be read; if this isn't followed by an immediate field reference, the read must be performed atomically" (`Specification/basic/memory-model.tex:118-125`). "Indivisibility holds for a mutable location containing a large value object" (`memory-model.tex:252-256`).
- The chapter's note. The team's note said "Value objects and properties are not yet supported." The revival changed it to "Of value objects, only strict equivalence is supported" (`objects.tex:15-17`; receipt H1, `git show 598331c0d2`).

### 1.2 The restart and the team's notes

- The restart. "In value objects, fields have values; in reference objects, locations", and "Every field in a value object is immutable" (`Documentation/Specification/Prose/Language/values.tick:48-55`). The restart is the team's unfinished rewrite of 2012 (`explorations/coordinator/spec-lineage.md`, via its INDEX line).
- The team's design note. The future-work appendix summarises Jan's note #82 of 2007-07-24, "Unboxed Types: the design space" (`Specification/appendices/future.tex:29-44`). Its points: the `value` modifier means "an unboxed type"; a flattened representation; copying semantics; "a fixed-size representation"; header-freedom, so that "a field or array of unboxed object type" carries no header or type information; no object identity, with strict equivalence "defined recursively for value objects, based upon content"; a field or array element of a trait type is boxed; recursive value objects forbidden; unboxed arrays are "a different other thing" (`future.tex:42`).
- One point of the note conflicts with the specification: "Immutability: It is not necessary for unboxed objects to be immutable" (`future.tex:38`). The specification and the restart make every field immutable (`objects.tex:35`; `values.tick:55`). The team's later word wins (P-26), so value objects are immutable. This needs no ask.
- The team's open question on recursion across components: if two value objects refer to each other across component boundaries, a compiler of one component cannot see the cycle. "Value objects should be layed out in APIs", and a cycle across components would get "no size guarantee" (`future.tex:47-58`).

### 1.3 The papers

- The implementation paper treats "some primitive types" as "special cases", each with its payload class (`Papers/Implementation/TypeMapping.tex:91-110`).
- It passes a tuple to a supertype by copying it into a new object, which "works easily because tuples are value types; there is no notion of tuple object identity" (`TypeMapping.tex:154`).
- No paper names value objects or unboxing otherwise (receipt G2).

### 1.4 The library

- Each built-in number type is one `value object` under its own name (P-178): `RR64`, `ZZ32`, `ZZ64`, `NN64` and `ZZ` in `Library/FortressLibrary.fsi:294`, `:579`, `:649`, `:518`, `:720`; `RR32` and `NN32` in `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:41`, `:123`.
- `Boolean` and `Char` are value objects (`FortressBuiltin.fsi:184`, `:188`). `QQ`'s values are the value object `Ratio` (`Library/FortressLibrary.fss:721`; P-166).
- The library's other value types include the value trait `Maybe` with `Just` and `Nothing` (`FortressLibrary.fsi:1080`, `:1091`, `:1117`), and `Lazy`, a value object with a `var` field (`Library/Lazy.fss:18`), against the specification (R-112). Receipt G3 lists them all.
- A program declares its own number type as a value object below `Number` (P-160). No type can extend one of the seven number objects, since an object is a leaf (`.claude/skills/fortress-repo/references/revival-changes.md`, "Numbers").

### 1.5 What the implementations enforce

- The value trait rule is enforced on both paths (R-115).
- A value object's `var` field is not refused. Walk mutates it in place. The compiled path keeps it in a cell, and `SEQV` then compares the cells by identity (R-112).

### 1.6 Whose rule is which, for the rest of this note

- The rule that value objects have no identity, immutable fields and field-by-field `SEQV` is the specification's (`objects.tex:24-46`, `:452-473`). P-168 is the curator's decision that both paths follow it, with strings as reference objects, where the specification was silent.
- The rule that a value type is unboxed is the team's design note's (`future.tex:33`). P-191 and P-192 are the curator's decisions that finish it by one table and one recursive rule.

## 2. Representation

### 2.1 Today

- Every number is a box on the compiled path (F-11). An `RR64` is an object whose class extends the payload class `FRR64`, which holds the `double` (F-388).
- A value object's fields are boxes too. The factory loads each parameter as an object, under the team's comment "when we unbox, this will be type-dependent" (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6280`; F-502 cites it at `:6248` and `01-table-and-codegen.md:295` at `:6247-6250`; it has since moved).
- So `CC64(re: RR64, im: RR64)` is three objects, and each `TIMES` of the stress program makes a `CC64` and six `RR64` boxes, of which C2 removes those that do not escape its inlined code (`01-table-and-codegen.md:430`, read in the code there).
- The payload table names each built-in type's JVM kind: `I` for `ZZ32`, `NN32` and `Char`, `J` for `ZZ64` and `NN64`, `F` for `RR32`, `D` for `RR64`, `Z` for `Boolean` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:638-656`). The same knowledge is written in ten more places (F-519).

### 2.2 The team's traces

- `Unbox.java` lists four cases: "1) primitive. ZZ{8,16,32,64}, RR{32,64}, Boolean", "2) singleton (non-generic) object", "3) unboxed fields", "4) comprises unboxed" (`Unbox.java:20-28`).
- Its JVM representation is chosen by bit width: `V` for 0 bits, `B` (byte) up to 8, `S` (short) up to 16, `I` up to 32, then `J`, `JJ` and so on (`Unbox.java:46-64`).
- Its integer case takes widths 8, 16, 32 and 64 (`Unbox.java:96-113`). Its real case takes only 32 and 64, as `F` and `D` (`Unbox.java:119-137`).
- A struct is the concatenation of its members' bit widths (`Contains`, `Unbox.java:227-248`). A `comprises` union is a tag and the widest member (`Comprises`, `Unbox.java:167-221`).
- No code calls it (F-129; receipt G4).

### 2.3 The decided rule

- P-191: the code generator owns each value's representation, chosen by type, by a general rule. A native binding is a template on the compiled path. Boxing remains only where no static type fixes a representation.
- P-192: a program's own value type gets its unboxed representation by the same rule as the built-in number types. The rule is recursive and by type. A value object whose fields all have unboxed representations is unboxed, "the flat layout of its fields' representations". An array's layout follows its element type's representation. The work succeeds when `CC64` runs as the native types run, measured by two stress programs.
- P-193: behaviour follows the type, never the representation. No change makes a layout observable to a program, or puts knowledge of representations anywhere but the one table. The store stays behind one seam, `JavaArrayStore[\E\]` and its helpers.
- P-190: no fast path for a named library function. The table names types, not functions (`01-table-and-codegen.md:34`).

### 2.4 What is designed, and where

- The base rows are the payload table's eight types (`01-table-and-codegen.md:58-76`).
- The recursive rule (`01-table-and-codegen.md:78-87`): a base row's type has its row's layout; a value object has a layout if each field has one and none is mutable, its parameters' slots first, then its body's fields in text order; a tuple is its elements' layouts concatenated; every other type is boxed. A value object with no field, and `()`, take zero slots.
- Each field keeps its own JVM kind. The team's packing of fields into integer words is declined, since P-192 says that `CC64` "is two `double`s" (`01-table-and-codegen.md:119-121`).
- Boxed always: `ZZ`, `QQ`, `String` and every reference object, every trait type, arrows, an open type parameter until stamping, a value object with a mutable field, a recursive value object, and `comprises` unions (`01-table-and-codegen.md:103-117`).
- The table lives in one Java class in `Unbox.java`'s role. It holds the base rows, the store's row, each flat type's box and open code and its zero, the rule, the layout record, the flatten function and the descriptor cap (`01-table-and-codegen.md:135-145`).
- The loader cannot run the checker, so each value object's class carries its layout as a record, such as `$layout = "re:D;im:D"` (`01-table-and-codegen.md:147`, its open question Q2).
- C1 builds the table and makes ten of the eleven places read it, with the layout record; K5 makes the eleventh (`00-rungs.md:42`, `:50`).
- C1's tests: `UnboxJUTest` asserts the base rows, `CC64` as `DD`, a mixed `Cell` as `ID`, `(ZZ32, CC64)` as `IDD`, a value object with a `var` field boxed, a recursive one boxed, and more (`01-table-and-codegen.md:160`).

### 2.5 What is built

- Nothing of the table. `compiler/optimization/` holds only the team's `Unbox.java` (receipt G4).
- Climb batch 42 is planned and waits on his go (`explorations/coordinator/BOOT.md:23`). Its rung K1 makes today's tuple spreading one function, which C1 later takes into the table (`CLIMB-BATCH-42.md:1`, `:644`).

### 2.6 Nested value types and recursion

- A value type inside a value type flattens by the same rule. `value object Seg(a: CC64, b: CC64)` is four `double`s (`03-store-and-semantics.md:57`). The tuple `(ZZ32, CC64)` is `IDD` (`01-table-and-codegen.md:94`).
- A type met again while its own layout is computed is boxed, so the rule ends (`01-table-and-codegen.md:114`). That answers the team's "Forbid recursive definitions in value objects" (`future.tex:41`) by boxing, not by refusal.
- The team's question of a cycle across components (`future.tex:47-58`) is answered by the same rule, applied where the layout is computed. The loader sees another component's value type only through its record (`01-table-and-codegen.md:147`). That a cycle across components is boxed, not refused, is the design's reading, not a team source's (inferred).

### 2.7 The named limit: sub-word storage

- Document 1 names it: a value object over a sub-word bit pattern "holds its bits in an `I` row's field, so the table as decided gives it an `int` slot and its arrays an `int[]` store, correct and unboxed but not compact" (`01-table-and-codegen.md:76`).
- Its two cases: the bfloat16 case of 2026-11-08, which was the coordinator's example, taken up by the curator; and the curator's own Byte and Float16 question of 2026-11-22 (`01-table-and-codegen.md:76`; commit `5d11b87eff`). His question, on the change that showed `value object Byte(b: ZZ32)`: how would a program declare a true `Byte` stored in `byte`, or a `Float16`? His words: "But we cannot avoid it, if we are to meet our goal." (`explorations/coordinator/postmortem-2026-11-24-held-list/evidence/held-lines-001-074.md:52-53`).
- The triage read those words as settling that a program's own value type maps onto a JVM primitive, with the design coming to him with its ways in phase 6 (`explorations/coordinator/review-queue.md:651`, item 623).
- PLAN parks short and byte store kinds and the FP16 and BF16 arithmetic with the speed roadmap's `float` stage, beside R-1092. That is a default, "Default: parked", not his word (`explorations/coordinator/PLAN.md:217`).

### 2.8 What an 8- or 16-bit value type would need

A `Byte` stored in a JVM `byte`, and a `BF16` or `Float16` stored in a JVM `short`: what each needs, part by part.

**A type with a sub-word row.** Under P-192's rule, a value object takes its fields' kinds. `value object Byte(b: ZZ32)`, the skill's example (`.claude/skills/fortress-repo/references/library.md:26`), gets `I`. For a `B` slot, some type in the table must have a `B` row. The general way, by type, is a built-in sub-word type: then `value object Byte(b: NN8)` gets `B` by the rule, with no special case.
- The specification names such types: "fixed-size representations for integers including the types ZZ8, ZZ16, ZZ32, ZZ64, ZZ128, their unsigned equivalents NN8, NN16, NN32, NN64, NN128" (`Specification/basic/types-vals-vars.tex:600-604`). The library chapters name only the four of 32 and 64 bits: "Library also declare four integer types of fixed size" (`Specification/basic-lib/basic-integers.tex:19-31`, the revival's text).
- The specification's binary chapter defines `BinaryWord[\b\]`, a word of 2^b bits, and `type Byte = BinaryWord[\3\]` (`Specification/advanced-lib/binary.tex:540-554`). `BinaryWord` is a plain trait, not a value trait (`binary.tex:613`). A numeral from -128 to 255 coerces to a byte (`binary.tex:638-646`).
- The team's sketch has `ZZ8` and `ZZ16` with the kinds `B` and `S` (`Unbox.java:23`, `:50-53`, `:96-113`).
- The library has no such type (receipt G1). A program cannot write the specification's `type Byte = BinaryWord[\3\]` either: a type alias stops its component on both paths (R-18).

**Storage kinds in the table and the stores.** The design's kinds are five (`01-table-and-codegen.md:12`; `03-store-and-semantics.md:8`). Its store classes are one per kind: `DoubleStore`, `FloatStore`, `IntStore`, `LongStore`, `BooleanStore` and `MixedStore` (`03-store-and-semantics.md:79-80`). The flat cells' typed transaction entries are for `D`, `F`, `I`, `J` and `Z` (`03-store-and-semantics.md:161`). A `B` or `S` kind would add a `ByteStore` and a `ShortStore`, and the cells' entries. The transaction's bits need no change: it holds every slot as a `long`, and "an `int` widened" (`03-store-and-semantics.md:117`) serves a byte or a short as well (inferred).

**Arithmetic.** On the JVM a byte or a short is computed as an `int`. The JVM narrows only at the store. Probe P2's `javap` of `b[i] = (byte)(b[i] + 1)` shows `baload`, `iadd`, `i2b`, `bastore`, and the same with `saload`, `i2s`, `sastore` for a `short`. So a sub-word kind is a storage kind: on the operand stack, in locals and in descriptors it travels as `I` (my reading of the JVM's computational types, confirmed for this case by P2). So the table would need two letters per slot: the storage kind (`B`) and the kind it computes in (`I`). Section 9, decision 1, turns on this.

For a half-precision float, the program computes through `RR32`:
- Every bfloat16 and every binary16 value is exactly a `float`. So an operation can widen both operands to `float`, compute once, and round back to 16 bits.
- Rounding twice, first to `float`'s 24-bit significand and then to 16 bits, gives the correctly rounded result for `+`, `-`, `×`, `/` and the square root when the wider significand has at least 2p + 2 bits: 24 ≥ 2·11 + 2 for binary16, and 24 ≥ 2·8 + 2 for bfloat16. This is Figueroa's result ("When is double rounding innocuous?", 1995), from my own knowledge, not checked in the tree. It holds for normal results; the subnormal edge needs its own check.
- On this JDK both conversions of binary16 are intrinsics: `Float.floatToFloat16` and `Float.float16ToFloat` (probe P2, `-XX:+PrintIntrinsics`). JDK 25's incubating `jdk.incubator.vector.Float16` exists; `Float16.add` is inlined as the two conversions around a `float` add, by the inlining log (probe P2). `Float16Vector` does not exist in JDK 25 (probe P2). The speed roadmap reads it into JDK 28, where a trial build ran 40 times slower than `float` (`explorations/reviews/speed-roadmap-2026-11-20.md:260`, `:267`).
- bfloat16 is the top half of a `float`. Rounding a `float` to it, to nearest with ties to even, is an integer add and a shift; probe P2 rounds 1.00390625 to `0x3F80`, the value that the numeral test asserts for that midpoint (`ProjectFortress/tests/NumeralOwnTypeWalk.fss:109-110`). A NaN needs its own case (my knowledge).
- So a program's `Float16` or `BF16` on the JVM costs a few instructions an operation, not orders of magnitude (inferred from P2; not timed). What the JVM does not reach is the CPU's own half-precision arithmetic: this machine reports `avx512_fp16`, `avx512_bf16` and `amx_bf16` (receipt G9), which no scalar Java operation uses (my knowledge).

**A library gap.** `RR32` has the getter `rawBits` (`FortressBuiltin.fsi:58`), but nothing makes an `RR32` from bits. `RR64` has both (`FortressLibrary.fsi:315`, `:2724`). No helper calls `Float.intBitsToFloat` (receipt G5). So a program's `BF16` today binds its own helper with `builtinPrimitive`, as the numeral test binds its rounding helper (`NumeralOwnTypeWalk.fss:5-6`). P-58 allows a native for an operation the language cannot express; P-180 would rather the library declare it once.

**Numerals.** These already work. A program's `BF16` takes a radix-point numeral through its own numeral coercion, rounded once from the numeral's exact value (`NumeralOwnTypeWalk.fss:38-49`, `:107-110`; its compiled twin `ProjectFortress/compiler_tests/NumeralStaticDesignCompiled.fss:27-37`, `:97-100`). The value is made once per place (P-176), as a JVM constant or a static field (F-347). So no numeral costs anything at run time.

**What Valhalla would do for one.** JDK 28 flattens a value class into a plain array only if its payload and a null marker byte fit in 8 bytes (`explorations/reviews/valhalla-state-2026-12-14.md:98-112`). A one-byte or two-byte value class fits. By that table's rule, a `Byte` class would take 2 bytes an element and a `BF16` class 4, against 1 and 2 in a `byte[]` and a `short[]` (inferred from the table; not run). So P-84's primitive arrays stay the dense store for sub-word types too.

## 3. Value types whose fields mix kinds, in arrays

The curator's point: `CC64` is the easy case, two fields of one kind, whose array can interleave `re` and `im` in one `double[]`. A value type whose fields mix kinds reopens the layout question: one interleaved store (an array of structures), one store per field (a structure of arrays), or something else.

### 3.1 What the design decides

- The table gives each type its ordered slots with their kinds (`01-table-and-codegen.md:14`, `:83`). `value object P(x: RR64, n: ZZ32)` is one `D` and one `I` (`03-store-and-semantics.md:58`). `Cell(n: ZZ32, x: RR64)` is `ID` (`01-table-and-codegen.md:93`).
- Document 3 stores a flat array as one Java array for each kind present, with an element's slots of one kind side by side: element `i`'s slot `o` of kind `K` of width `w` is at `arrayK[i·w + o]` (`03-store-and-semantics.md:62-64`). A type of several kinds takes a `MixedStore`, "one array for each kind present" (`03-store-and-semantics.md:80`).
- So for `(RR64, RR64, ZZ32, Boolean)` the store holds a `double[2n]`, an `int[n]` and a `boolean[n]` (inferred from the rule). It is an array of structures within each kind, and a structure of arrays across kinds. It needs no conversion of bits for any kind.
- Document 2 compares three layouts: one interleaved array, one interleaved array for each kind, and one array per slot (planar). It rejects the first for mixed kinds, since it would need bit conversions into a `long[]`, as the team's packing would (`02-loader-pass.md:191-210`, the table's first row).
- Both documents recommend one array for each kind, for the coordinator to confirm (`02-loader-pass.md:212`; `03-store-and-semantics.md:456`). A switch to planar on a measurement goes to the curator, since it reads P-192's "an array's unboxed layout follows its element type's representation" anew (`02-loader-pass.md:224`; `explorations/reviews/representation-design-review-2026-12-13.md:60`, item A3).
- No layout of a multi-slot element was measured. The planned measure is `CC64` with both layouts, in rung L4b (`02-loader-pass.md:222`; `00-rungs.md:72`).
- Every stress program in the record is of one kind: `CC64` (`DD`) and the quaternion `HH64` (`DDDD`) (`explorations/coordinator/PLAN.md:116`, `:134`). No program measures a mixed-kind element.

### 3.2 What the design did not weigh: a whole-element byte store

Document 2's single interleaved array is a `long[]` with bit conversions (`02-loader-pass.md:201`). It does not weigh the other way to lay a mixed element out whole on the JVM: a byte store read through typed views, a `byte[]` with `MethodHandles.byteArrayViewVarHandle`, or a `MemorySegment` over a heap array. Probe P3 tried both on JDK 25:
- A `byte[]` viewed as `double` gives plain `get` and `set` only. `getOpaque`, `getAcquire` and `getVolatile` throw `UnsupportedOperationException`, also at an 8-aligned offset.
- A `MemorySegment` over a `byte[]` refuses a `double` access at offset 16: its alignment is one byte.
- A `MemorySegment` over a `long[]` is 8-aligned. It gives `getVolatile` of a `double` at offset 16 and `getAcquire` of an `int` at offset 24, and refuses a `double` at offset 13.

What follows for the design (inferred from P3 and document 3):
- Document 3's transactions need acquire reads and volatile stores of each slot (`03-store-and-semantics.md:77`), and its plain-against-opaque choice needs opaque reads (`03-store-and-semantics.md:215-237`). A `byte[]` store cannot give them on JDK 25.
- A whole-element store on the heap is therefore a `long[]` seen as a segment, with each field at an offset aligned to its size. For `(RR64, ZZ32, Boolean)` that is 13 bytes padded to 16 an element, against 13 for one array per kind.
- The speed of such segment access against plain arrays is not measured in the tree. P-193 says that off-heap memory's and `MemorySegment`'s speed against arrays "change from one JDK to the next" and are probed again when that stage nears. The roadmap reads that JDK 26 made loops over `MemorySegment` much faster (`speed-roadmap-2026-11-20.md:258`, its source C §9).

### 3.3 What each layout costs on the JVM

Three layouts, for an element of mixed kinds:
- **Whole element in one store** (a `long[]` segment): one store; one bounds check per access, or per field if each view checks (not read); one cache line for an element of 64 bytes or fewer; padding to align each field; access through `VarHandle`s, behind which the JIT must see the offsets as constants (not measured).
- **One array per kind** (the design): one array, and one bounds check, for each kind present; an element's slots of one kind in one cache line; a reduction over one field reads every w-th slot of its kind (`02-loader-pass.md:204-207`).
- **One array per field** (planar): one array and one check per field; one cache line per field for a random element; a loop over one field reads a dense array, which C2 can pack into vector lanes; an element-wise complex product does the same operation in every lane (`02-loader-pass.md:204-208`, inferred there, not measured).

What does not change with the layout:
- **The transaction.** It keys an element by the store and its logical index, never by a Java array, and records the element's bits as a `long[]` by slot (`03-store-and-semantics.md:116-120`; P-193). Every layout above has a store and an index. So the transactions do not choose the layout.
- **The seam.** Every element access goes inside the store's helpers, so that a later store swaps behind them alone (`00-rungs.md:65`, `:72`, the notes from the Valhalla review). So the layout can change later without a language change, as P-193 asks.
- **The specification's atomicity.** A whole read of a multi-slot element must be indivisible (`memory-model.tex:118-125`, `:252-256`). None of the three layouts gives that by one JVM access for an element over 64 bits; document 3's check after the read (M1') serves all three (`03-store-and-semantics.md:238-256`, `:458`).

### 3.4 What Valhalla does for a mixed value class

- JDK 28 flattens a value class only into one interleaved element, an array of structures: there is no planar flat array (`valhalla-state-2026-12-14.md:98-103`).
- A mixed class of more than 8 bytes, as `(RR64, ZZ32, Boolean)`, is not flat in a plain array: the nullable atomic layout stops at 8 bytes with its null marker (`valhalla-state-2026-12-14.md:102`). It is flat only null-free and non-atomic, through internal API (`valhalla-state-2026-12-14.md:100`, `:114-121`). F-530 measured that case for `CC64`: the flat array was the design's interleaved layout byte for byte, at the same speed.
- So on the JVM's own terms, a mixed element laid out whole and flat needs a class that gives up atomicity. The specification asks indivisible reads of a whole value object (section 3.3), so such a store needs its own check after each whole read, as document 3 designs for `CC64` (`03-store-and-semantics.md:238-256`).

### 3.5 What the peers do (context, from my own knowledge, not checked in the tree)

- C: a `struct` is laid out whole, in declaration order, each field aligned to its size, so `{double; int; bool}` takes 16 bytes. An array of structs is an array of structures. A structure of arrays is written by hand.
- Rust: an array or `Vec` of a struct is laid out whole. The default representation may reorder fields to save padding; `#[repr(C)]` keeps C's order. Structure-of-arrays layouts come from libraries.
- Swift: an array of a struct is contiguous, each element laid out whole with padding (`MemoryLayout<T>.stride`). Swift has no built-in structure of arrays.
- Julia: an array of an immutable plain-data struct stores its elements inline, laid out whole like C. The package StructArrays.jl gives a structure of arrays behind the same array interface.
- .NET lays arrays of structs out whole too (cited, unverified, at `02-loader-pass.md:220`).
- So every peer stores whole elements by default and leaves the structure of arrays to a library or the programmer. Fortress's design differs: it splits by kind. P-193 keeps that choice behind the seam, so a later store can follow the peers or not.

### 3.6 Does rung C1 need a decision on it?

- No, by the design as it stands. C1 builds the table: each type's ordered slots with their kinds, and the layout record (`00-rungs.md:42`). The store's layout is rung S1's classes and rung L4a's and L4b's stamping (`00-rungs.md:43`, `:65`, `:72`). Every layout of section 3.3 can be computed from the ordered, typed slots.
- One condition: the table and its record must keep each slot's kind and its field, in order, and no packed offsets, as the record `re:D;im:D` does (`01-table-and-codegen.md:147`). Then any store can compute its own offsets and padding.
- What the layout question does need, before L4b: a mixed-kind stored stress program, since every program in the record is of one kind (section 3.1), and the whole-element segment store beside the design's two in the comparison (section 3.2). Section 9, decision 3, puts this.

## 4. Arithmetic and numerals

- The number types are flat siblings under `Number` (P-43; `revival-changes.md`, "Numbers"). A program's own number type extends `Number` (P-160). `Number` declares nothing, so generic code over `T extends Number` cannot call an operator on a `T` (P-165). A program's type declares its own operators, as `CC64`'s `+` and `TIMES` in the stress programs (F-511).
- A numeral converts where it stands (P-173). A program's own number type takes a numeral only through a numeral coercion, a coercion generic over the numeral's four numbers, such as `value object Byte(b: ZZ32)` with `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 256 } = Byte(v)` (P-174). The coercion's body is a computation at compile time, and the compiler folds it; walk runs it at the place's first evaluation (P-176).
- Coercions do not chain. So `b: Byte = 2 + 3` needs a coercion from `ZZ32`, the folded value's type; a numeral coercion is not enough (P-174; `revival-changes.md`, "Numbers").
- The design leaves out the binary chapter's numeral coercion and its `||` operators (P-174), and the revised specification marks them so (`binary.tex:1752-1760`, `:1779-1786`).
- Two departures on the compiled path: a numeral at another component's type that does not fit is not refused statically (R-1131); a number at a call in a coercion's body runs the declaration that takes a `ZZ` (R-1132).
- A numeral has no exponent (R-14).
- The fixed-width integers raise `IntegerOverflow`; the specification's dotted operators wrap and its boxed operators saturate (P-73). The integer conversions are checked getters and low-bits functions (P-161). Every rounding operator of the specification is implemented on `RR64` and `RR32` (P-195), and on no other type. A program's `Float16` or `BF16` declares its own.
- The stress programs. `explorations/cc64-stress/CC64Mandelbrot.fss` runs `CC64` arithmetic and stores none; `CC64MandelbrotStored.fss` stores `CC64` in arrays. Both pass under walk and compiled against the one library, boxed. Their boxed baseline is 57.0, 33.8 and 99.8 ms a sweep, with drift between runs of up to 12 % on one boot and 17 % on another (F-511).
- On the JVM today an operation at a value type makes boxes, which C2 removes only within its inline limits (F-11, F-302, F-501). The design's rule G keeps flat values in slots between a producer and a consumer, every declaration gets an unboxed entry, and a native binding becomes the helper's call itself (`01-table-and-codegen.md:174-196`, `:228-248`, `:347-369`). A multi-slot result needs a carrier object, since a JVM method returns one value (`01-table-and-codegen.md:256-263`, rung C4); JDK 28's C2 does that work for a concrete value class (`explorations/perf-probes/valhalla-ea/REPORT.md:332-338`).

## 5. Equality

### 5.1 The rule, and whose it is

- The specification's rule: values of different dynamic types are never strictly equivalent; two value objects of one type are when their fields are; "in particular, two binary words are strictly equivalent if and only if they contain the same bit pattern"; two references are when they refer to one object (`objects.tex:452-473`).
- Floats compare by their bits under that rule because the specification defines its number types over binary words: "Even such conceptually primitive data types as ZZ and ZZ32 and RR64 are defined in terms of memory sequences and binary words" (`binary.tex:15-18`). So `0.0` and `-0.0` are not `SEQV`, and a NaN is `SEQV` a NaN of the same bits only.
- P-168 is the curator's decision that both paths answer by that rule, "with no special case for any type", and that strings are reference objects, where the specification was silent. P-166 adds that `ZZ`'s and `QQ`'s values are value objects. The rule is the specification's (`HELD.md:30`).

### 5.2 What each path does

- Walk compares an `RR64` by `doubleToRawLongBits` and an `RR32` by `floatToRawIntBits` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/FFloat.java:44`; `FRR32.java:47`), and value objects field by field (F-326).
- The compiled helper `equalityRule.sEquiv` compares an `FRR64` by `doubleToRawLongBits` and an `FRR32` by `floatToRawIntBits` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/equalityRule.java:45-50`). A class marked `ValueObjectMark` goes to `fields` (`equalityRule.java:51`), which compares each declared field (`equalityRule.java:83-100`).
- Tests: `ProjectFortress/tests/StrictEquivalenceRuleWalk.fss`, `ProjectFortress/tests/ValueObjectCC64Walk.fss`, `ProjectFortress/compiler_tests/StrictEquivalenceRuleCompiled.fss` (F-326). The compiled test asserts `0.0` against `-0.0` and a NaN against itself, and `CC64` cases (`StrictEquivalenceRuleCompiled.fss:20-24`, `:51-52`). None compares two NaNs of different bits (receipt G6).
- Until the switch-over, the prelude's `===` answers floats and strings by `=` (R-908). The library's `=` on a tuple of four or more falls back to `SEQV` (R-923). A value object's `var` field compares by cell identity (R-112).

### 5.3 The flaw that F-326 names

- `fields` compares a field value that is no Fortress object by Java's `equals` (`equalityRule.java:92`). A flat `double` field, read by reflection, is a `Double`, whose `equals` compares `doubleToLongBits`, which makes all NaNs one (F-326; `01-table-and-codegen.md:300`).
- Today no Fortress program reaches that branch: every compiled field is a box (F-326). Rung C6 makes fields flat (`00-rungs.md:59`), and then every value object with a float field would reach it.
- Its named test is a JUnit test of `equalityRule`: a Java class that implements `ValueObjectMark` with two `double` fields; two objects whose first fields are NaNs of different bits must not be `SEQV`; it fails first, since the reader answers `true` (`01-table-and-codegen.md:302`).
- Probe P1 is that test's body, run against the tree's build. It answers `true` for the two NaNs, which the rule makes `false`. It answers `false` for `0.0` against `-0.0`, which is right: `Double.equals` keeps those apart. F-326 calls the flaw "read in the code that no run shows"; P1 is such a run, at the helper's level.
- The repair the design gives: compare a flat field by its raw bits, as `sEquiv` compares a box (`01-table-and-codegen.md:300`). Later, `SEQV` at a flat static type compiles slot by slot, by raw bits, in an optional rung C9 (`01-table-and-codegen.md:397-399`, `:521`). The transaction validates an element by its bits too (`03-store-and-semantics.md:117-120`). So three places compare a slot by its raw bits.

## 6. The specification's `Byte` and `BinaryWord`, and byte input and output

### 6.1 What the specification gives

- The binary chapter calls memory sequences and binary words "the lowest-level data structures in Fortress, upon which all others are built" (`binary.tex:12-41`). `BinaryWord[\b\]` has methods that are "a modest abstraction of operations supported by typical hardware instruction sets" (`binary.tex:30-33`).
- A binary word has 2^b bits, so `BinaryWord[\3\]` is a byte; `Bit` and `Byte` are type abbreviations (`binary.tex:540-554`). It is read as signed or unsigned as an operation needs (`binary.tex:556-568`), and it has no endianness (`binary.tex:577-580`).
- `LinearSequence` is a value trait (`binary.tex:150`); `BinaryWord` is a plain trait (`binary.tex:613`).
- The revised chapter equals the Working Draft's through line 700: `diff` of the two prints nothing (receipt G7).
- The restart lists `LinearSequence`, `HeapSequence` and `BinaryWord` among the library's "low-level binary data types" (`Documentation/Specification/Prose/Language/types.tick:1002-1005`), as the revised specification does (`types-vals-vars.tex:614-617`).

### 6.2 What the tree has

- No `Byte`, no `BinaryWord`, no 8- or 16-bit integer type, in the library or the built-ins (receipt G1).
- The specification's `type Byte = BinaryWord[\3\]` cannot be written: type aliases are not built (R-18).
- A program can declare `value object Byte(b: ZZ32)` with a numeral coercion (P-174). It is stored as an `int` (section 2.7).
- No ledger row names the specification's `ZZ8`, `ZZ16`, `NN8` or `NN16` (receipt G1, the ledger searches).

### 6.3 Byte input and output

- The specification defines no stream at all (receipt G8).
- The library's streams are text. `FileReadStream` and `FileWriteStream` read and write characters and strings (`Library/File.fsi:17-61`). Their Java-backed reader and writer work "in UTF-8" (`Library/FortressLibrary.fsi:1291-1316`). The helpers open each file through a UTF-8 reader or writer (`fileOps.java:35`, `:80`), and standard output, error and input too (`fileOps.java:88`, `:93`, `:98`). Walk's glue does the same (`ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/Reader.java:57`; `Writer.java:39`).
- So bytes exist only inside Java's encoders. No operation reads or writes a byte, and a binary file cannot be read.
- What byte input and output would need: a byte type (section 2.8), an array of it with a dense store, and native bindings that read and write bytes, which P-58 allows for input and output.

## 7. Strings, where they touch value types

- A `Char` is one Unicode code point, a value object over an `int` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:405`; walk's `FChar.java:19-20`: "Fortress supports 21-bit Unicode, so we use int to represent char"). The table makes it flat as `I` (`01-table-and-codegen.md:75`).
- A `String` is a trait. Its flat form, `FlatString`, holds a Java string, stored in UTF-16 (`explorations/reviews/strings-in-fortress-2026-11-07.md`, points 5 and 35). Its `size` and `get` are Java's `length()` and `charAt` (`Library/FlatString.fss:33-34`, `:81-82`).
- So a string sizes, indexes, slices and iterates by 16-bit units, and `s[i]` can be half of a character (R-912). It orders by units, against `Char`'s order by code point (R-913, contested). `upto` and `beyond` fail at a character past U+FFFF (R-914). A reader splits such a character (R-931). `||` with such a `Char` keeps the whole character now (R-915, fixed; F-420).
- The specification takes the code-point side: a character "is associated with a single code point", and a string "represents a finite sequence of abstract Unicode characters" (`Specification/basic/lexical-structure.tex:120-126`, `:817`, `:955`).
- The strings review asks the curator whether a string counts code points or Java units (`strings-in-fortress-2026-11-07.md`, point 80). The record holds no answer (receipt G10).
- Strings are reference objects (P-168, P-171), so the table always boxes them (`01-table-and-codegen.md:109`).
- Where a byte type would touch them: a view of a string's UTF-8 bytes, as Swift's `utf8` view (the strings review, point 42, unverified there), and reading text from a byte stream with a chosen encoding. Neither exists.

## 8. The JVM's costs, and what a native backend would change

### 8.1 On the JVM

- Boxes. Boxed array elements cost 2.6 to 6.5 times `double[]` in Java models of microGPT's kernels (F-11). microGPT's compiled step takes 10.81 ms for C4 against 0.113 ms for the pure-Java step (`PLAN.md:10`; F-508, F-355).
- Escape analysis removes a box only within C2's inline limits (F-302, F-501).
- A JVM method returns one value, so a multi-slot result needs a carrier (`01-table-and-codegen.md:256-263`). A descriptor holds at most 255 words, so a very wide value type travels boxed there (`01-table-and-codegen.md:253`).
- One JVM access is indivisible only up to 64 bits. A two-`double` element needs the store's own check to read whole (`03-store-and-semantics.md:238-256`). JDK 28 flattens 128 bits only for a class that gives up atomicity (F-530).
- Sub-word storage costs nothing in arithmetic (probe P2). Half-precision floats cost a conversion each way, by intrinsics on this machine (probe P2).
- A whole-element byte store gives only plain access on JDK 25 (probe P3).
- Equality by bits is a register move on x86-64 (my knowledge); the reflection in `fields` is the cost today, which C9 removes (`01-table-and-codegen.md:397-399`).
- Directed rounding is a software correction of 3 to 5 instructions, estimated, not measured (P-195).

### 8.2 What a native backend would change (from my own knowledge, except where cited)

- Types. LLVM has 8- and 16-bit integers, `half` and `bfloat`. A native backend could use the CPU's half-precision arithmetic and bfloat16 dot products, which this machine has (receipt G9).
- Layout. A native struct can take any layout, and a native array of structs is laid out whole. The table's ordered slots would serve it unchanged; only the stores and the code that reads them change (P-193's seam).
- Results. A small struct returns in registers, with no carrier.
- Atomicity. x86-64 can write 16 bytes indivisibly (`cmpxchg16b`), so a two-`double` element could be written whole without a transaction; wider elements still need the store's check.
- Rounding. LLVM's constrained floating-point intrinsics carry a rounding mode, so the directed operators map onto the hardware (P-195).
- Equality. A byte comparison of a padded element must skip the padding; a field-by-field comparison by bits does not have that problem.
- A packed bit array would differ: the JVM guarantees that writes to adjacent elements of a `byte[]` do not interfere (the Java Language Specification, section 17.6, my knowledge). A store of single bits, as an array of the specification's `Bit`, would need atomic read-modify-write to keep the memory model's rule that tasks may write different elements of one array (`memory-model.tex:69-75`), on the JVM and natively alike.

## 9. The decisions rung C1's table needs before it is built

Each decision says what the sources settle, and whose the rest is. "His" means the curator's. A decision the team's sources prescribe is not his (`HELD.md:28`).

**1. Do C1's rows carry a storage kind narrower than `int` from the start?** Open, his.
- The question. The design's kinds are five (`01-table-and-codegen.md:12`). A byte or a short computes as an `int` and is narrowed only at a store (probe P2). So a sub-word slot needs two letters in the table: the kind it is stored in, and the kind it computes in. If C1's rows have one letter, adding `B` or `S` later changes every reader of the kind: flatten, locals, word counts, descriptors, the record.
- What the sources settle. The mechanism is by type, through base rows (P-192). The team's sketch has `B` and `S` (`Unbox.java:50-53`). The specification names 8- and 16-bit integer types (`types-vals-vars.tex:600-604`) and `Byte` (`binary.tex:546-554`). His word of 2026-11-22 wants a program's `Byte` in a `byte` (section 2.7).
- What they leave open. When. Document 1 names the limit and leaves it out (`01-table-and-codegen.md:76`); PLAN's default parks it with the `float` stage (`PLAN.md:217`). The triage's reading of his word says the design comes to him with its ways (`review-queue.md:651`, item 623), so this is his.
- Options. (a) As designed: five kinds; sub-word kinds later, with the `float` stage. (b) C1's rows carry a storage kind beside the computational kind, with `B` and `S` defined and used by no row yet; the stores, cells and transactions stay at five kinds until a row needs more. (c) As (b), and base rows for sub-word types now, which needs decision 7 first.
- Recommendation: (b). It changes no generated code, so it keeps C1's byte oracle, with the layout record its one named difference (`00-rungs.md:42`), and it costs a field in each row (estimate). It turns later sub-word work into rows and stores, not a change of every reader.

**2. Does the table hold ordered, typed slots by field, and no packed offsets?** Settled by the design and P-192.
- The rule orders the parameters' slots, then the body's fields in text order (`01-table-and-codegen.md:83`). Each field keeps its own kind (`01-table-and-codegen.md:119-121`). The record names each field and its kind (`01-table-and-codegen.md:147`).
- Why it matters. Every store layout of section 3.3 can be computed from that, so C1 does not choose the array layout. P-193 makes a layout unobservable, so a store may reorder or pad later.

**3. The layout of a mixed-kind element in an array.** Not needed for C1. Before rung L4b, part his.
- What is decided. One array for each kind, the design's recommendation, for the coordinator to confirm (`02-loader-pass.md:212`; `03-store-and-semantics.md:456`). A switch to planar is his (`representation-design-review-2026-12-13.md:60`).
- What is open. Every stress program is of one kind (section 3.1), so no measurement can show what mixed kinds cost. The comparison lacks the whole-element store, which on JDK 25 must be a `long[]` segment, not a `byte[]` (probe P3).
- His part. Whether P-192's criterion gains a mixed-kind stored program beside `CC64`, such as a particle of two `RR64`, a `ZZ32` and a `Boolean`, measured at L4b in the three layouts of section 3.3. The coordinator's part: adding the whole-element store to L4b's comparison.

**4. A value object with a `var` field.** Settled by the specification.
- The specification refuses it: "A value object cannot have mutable fields" (`objects.tex:35`); a direct change "is a static error" (`objects.tex:385-386`); the restart agrees (`values.tick:55`). The team's 2007 note says otherwise (`future.tex:38`); the later word wins (P-26).
- So the table's "boxed" for such a type (`01-table-and-codegen.md:113`) is a stopgap until R-112 is fixed by refusing it. C1's JUnit case "a value object with a `var` field is boxed" (`01-table-and-codegen.md:160`) becomes a refused program then, and the library's `Lazy` must change (`Library/Lazy.fss:18`). When to fix R-112 is the coordinator's (P-180).

**5. Where the rule "a slot compares and logs by its raw bits" lives.** The coordinator's.
- Document 1 keeps the conversion of slots to bits out of the table, as "a fixed rule by kind" in rung S1's code (`01-table-and-codegen.md:139`). The same rule is needed by `SEQV`'s field reader (`01-table-and-codegen.md:300`) and by C9 (`01-table-and-codegen.md:397-399`).
- P-193 asks that no change put knowledge of representations anywhere but the table. A kind's bit conversion is knowledge of a kind, not of a type, so P-193 does not settle it. Recommendation: one function per kind in the table's run-time core, called by the three, so that a sub-word kind (decision 1) is added once.

**6. When `SEQV`'s field reader is fixed.** The coordinator's.
- The rule is the specification's (section 5.1). The design fixes it in rung C6, where fields become flat (`01-table-and-codegen.md:300-302`; `00-rungs.md:59`). Its test detects a concrete wrong answer today, at the helper's level (probe P1). So under P-180 it can land before C6, in any batch. No ledger row holds it (F-326); section 10 drafts one.

**7. Does the library gain the specification's sub-word integer types?** Open, his. Not needed for C1.
- The specification names `ZZ8`, `ZZ16`, `NN8` and `NN16` (`types-vals-vars.tex:600-604`) and `BinaryWord[\b\]` with `Byte` (`binary.tex:540-554`). The team's sketch has `ZZ8` and `ZZ16` (`Unbox.java:23`). The library has none (receipt G1). The revised library chapter says four fixed-size integer types (`basic-integers.tex:19-31`). So the revised specification names them in one chapter and not in the other.
- Options. (a) Not now: a program's `Byte` stays an `int`. (b) `NN8` and `NN16` (and their signed twins) as built-in value objects, each a base row; then a program's `value object Byte(b: NN8)` is stored as a `byte` by P-192's rule. (c) The binary chapter's `BinaryWord[\b\]`, which needs type aliases (R-18) for `Byte`, and a generic base row.

**8. Half-precision floats: `Float16` and `BF16`.** Open, his. Not needed for C1.
- No team source names a 16-bit float. The specification has `RR32` and `RR64`, with a proposal of float types by their sizes (`future.tex:77-90`). The team's sketch takes reals of 32 and 64 bits only (`Unbox.java:119-137`). So a half-precision base row would be the revival's own.
- A program can declare either today over a 16-bit pattern and compute through `RR32`, correctly rounded for normal results (section 2.8). It needs `RR32` made from bits, which the library lacks (receipt G5). That gap is a library asymmetry under P-180, not a decision.

**9. `Char` and `Boolean`.** Settled.
- `Char` is `I`: a code point needs 21 bits (`FChar.java:19-20`; `NamingCzar.java:654`), and P-192's rule leaves no type out by name (`01-table-and-codegen.md:75`). `Boolean` is `Z` (`NamingCzar.java:653`; `Unbox.java:23`).

**10. Byte input and output.** Open, his. Not C1's.
- The specification has no stream (receipt G8). P-58 allows input and output natives. It waits on decision 7.

Already decided, and not reopened here: the never-written read follows A1's default, the coordinator's derivation that the curator has not objected to and can overturn before rung S1 (`00-rungs.md:76`).

## 10. For the record

**Defects.**
- F-326's flaw, now shown by a run (probe P1): `equalityRule.sEquiv` answers `true` for two value-marked objects whose `double` fields are NaNs of different bits. No ledger row holds it. A draft row, for the coordinator to file in section 3 or 7 of the ledger:

      | ? | on the compiled path `equality.sEquiv` compares a value object's field values that are no Fortress objects by Java `equals`, so two flat `double` fields holding NaNs of different bits are strictly equivalent, where the specification compares floats by their bit patterns | NEGATIVE-VERIFIED | implementation gap (runtime) | `basic/objects.tex`, "Object Equivalence" | none | value-types overview | `equalityRule.fields` takes `x.equals(y)` for a field value that is no `fortress.AnyType.Any` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/equalityRule.java:92`, at 62957e2680), where `sEquiv` compares an `FRR64` by `doubleToRawLongBits` (`:45-47`). No Fortress program reaches it today: every compiled field is a box; flat fields (the representation design's rung C6) would. A scratch class implementing `ValueObjectMark` with two `double` fields, through `equalityRule.sEquiv` on the build: NaNs 0x7ff8000000000001 and 0x7ff8000000000002 answer 'true'; 0.0 against -0.0 'false'. |

  The draft passes the ledger's lint with a number in place of `?`: `ledger.py check --rows FILE` printed "1 rows, 0 fail the template".
- `RR32` has no conversion from bits, where `RR64` has `fromRawBits` (`FortressBuiltin.fsi:58`; `FortressLibrary.fsi:315`, `:2724`; receipt G5). Read in the code; no program was run, so no row is drafted.
- The revised specification names `ZZ8`, `ZZ16`, `ZZ128`, `NN8`, `NN16` and `NN128` (`types-vals-vars.tex:600-604`), and its library chapter four fixed-size types (`basic-integers.tex:19-31`). No row records the difference (receipt G1). Whether it is a gap or a scope to revise is decision 7.

**Citations that moved.** F-502 cites the team's unboxing comment at `CodeGen.java:6248`, and document 1 at `:6247-6250`; it is at `:6280` now. The strings review's line numbers are of `1176c7979`; `Char` is at `FortressBuiltin.fss:405` now, and `FlatString`'s `size` and `get` at `FlatString.fss:33-34` and `:81-82`.

**A sentence of the specification that may be stale.** The chapter note says "Of value objects, only strict equivalence is supported" (`objects.tex:15-17`), while R-116 records the `settable` abbreviation working and R-115 the value trait rule enforced. Neither row names its path in its claim.

**For FACTS**, for the coordinator to word:
- `equalityRule.sEquiv` answers `true` for two `ValueObjectMark` objects whose `double` fields are NaNs of different raw bits, and `false` for `0.0` against `-0.0`. Path: the compiled run time's helper, called directly; no Fortress program reaches it until fields are flat. Limit: one Java stand-in class, not a compiled value object. Evidence: probe P1. It replaces F-326's "no run shows it".
- On JDK 25.0.5.1, a `byte[]` viewed as `double` through `MethodHandles.byteArrayViewVarHandle` gives plain access only; opaque, acquire and volatile throw `UnsupportedOperationException`, also aligned. A heap `MemorySegment` over a `long[]` gives aligned volatile and acquire access and refuses a misaligned one; over a `byte[]` it refuses an 8-byte access. A property of the JDK, not the tree. The choice it informs: a whole-element store of a mixed value type on the heap is a `long[]` segment, not a `byte[]`. Evidence: probe P3.
- On the same JDK and this machine, `Float.floatToFloat16` and `Float.float16ToFloat` are intrinsics; `jdk.incubator.vector.Float16` exists and its `add` inlines as the two conversions around a `float` add; `Float16Vector` does not exist; a `byte` or `short` array element is computed as an `int` and narrowed at the store. Evidence: probe P2. A property of the JDK and the CPU (receipt G9).

**Commands worked out.** Running a helper of `nativeHelpers` directly: compile a class in the package `com.sun.fortress.nativeHelpers` against `ProjectFortress/build` into a scratch folder, and run it with both on the class path (probe P1). A helper that makes a number box, such as `FRR64.make`, needs the library's classes, which an empty `bytecode_cache` does not hold (P1's first run).

## Receipts

The commands ran from `/home/user/fortress` unless they say otherwise. `$T` is `explorations/coordinator/tools/facts-extract.sh`. S is the scratch folder `/tmp/claude-0/s/942566632896/scratchpad/vt`, which is not kept; each probe's source is quoted whole enough here to run again.

**Probe P1: `SEQV`'s field reader on flat `double` fields.** Source `S/src/com/sun/fortress/nativeHelpers/NaNFieldProbe.java`: a class `Flat implements ValueObjectMark` with `final double re, im`; `nan1 = Double.longBitsToDouble(0x7ff8000000000001L)`, `nan2 = ...0002L`; it prints `equalityRule.sEquiv(new Flat(nan1, 0.0), new Flat(nan2, 0.0))` and `equalityRule.sEquiv(new Flat(0.0, 0.0), new Flat(-0.0, 0.0))`. Command: `B=/home/user/fortress/ProjectFortress/build; javac -cp $B -d classes src/com/sun/fortress/nativeHelpers/NaNFieldProbe.java; java -cp classes:$B com.sun.fortress.nativeHelpers.NaNFieldProbe`. Output:

    raw bits differ: true
    Double.equals(nan1, nan2): true
    sEquiv(Flat(nan1,0), Flat(nan2,0)): true
    sEquiv(Flat(0.0,0), Flat(-0.0,0)): false

A first version also called `FRR64.make(nan1)`; it stopped with `java.lang.Error: No class fortress.CompilerBuiltin$RR64 for the type RR64`, since `default_repository/caches/bytecode_cache` is empty (`ls` printed nothing). The build's `equalityRule.class` is dated 2026-12-12, after the source's last change, commit `a26e74f5c8` of 2026-11-09 (`stat`; `git log -1 -- .../equalityRule.java`).

**Probe P2: sub-word storage and half-precision floats on this JDK.** Sources `S/jsrc/SubWordProbe.java`, `F16Hot.java`, `F16Ops.java`. `java -version`: `openjdk version "25.0.5.1" 2026-11-17`. `java -cp jclasses SubWordProbe` and the same with `--add-modules jdk.incubator.vector`, lines chosen:

    ARRAY_BYTE_INDEX_SCALE = 1
    ARRAY_SHORT_INDEX_SCALE = 2
    ARRAY_INT_INDEX_SCALE = 4
    ARRAY_DOUBLE_INDEX_SCALE = 8
    Float.floatToFloat16(1.0f) = 0x3c00
    bfloat16 of 1.00390625f by round-to-nearest-even = 0x3f80 (16256)
    jdk.incubator.vector.Float16 present: jdk.incubator.vector.Float16
    jdk.incubator.vector.Float16Vector: java.lang.ClassNotFoundException: jdk.incubator.vector.Float16Vector

`javap -c -cp jclasses SubWordProbe`, for `b[i] = (byte)(b[i] + 1)` and its `short` twin: `baload`, `iconst_1`, `iadd`, `i2b`, `bastore`; `saload`, `iconst_1`, `iadd`, `i2s`, `sastore`.
`java -XX:+UnlockDiagnosticVMOptions -XX:+PrintIntrinsics -cp jclasses F16Hot` (a loop of 5,000,000 round trips), lines chosen:

    @ 15   java.lang.Float::floatToFloat16 (254 bytes)   (intrinsic)
    @ 21   java.lang.Float::float16ToFloat (154 bytes)   (intrinsic)

The same flags with `--add-modules jdk.incubator.vector` on `F16Ops` (a loop of `Float16.add` and `Float16.multiply`), lines chosen: `jdk.incubator.vector.Float16::add (13 bytes) inline (hot)`, `java.lang.Float::float16ToFloat (154 bytes) (intrinsic)`, `java.lang.Float::floatToFloat16 (254 bytes) (intrinsic)`; no line names an intrinsic for `add` itself.

**Probe P3: a whole-element store of a mixed value.** Sources `S/jsrc/ByteStoreProbe.java` and `ByteStoreProbe2.java`. `java -cp jclasses ByteStoreProbe2`, whole output:

    byte[] view, aligned 16, plain get: 2.5
    byte[] view, aligned 16, getOpaque: java.lang.UnsupportedOperationException: getOpaque
    byte[] view, aligned 16, getAcquire: java.lang.UnsupportedOperationException: getAcquire
    byte[] view, aligned 16, getVolatile: java.lang.UnsupportedOperationException: getVolatile
    byte[] view, offset 13, plain get: 0.0
    segment over byte[], JAVA_DOUBLE set at 16: java.lang.IllegalArgumentException: Target offset 16 is incompatible with alignment constraint 8 (of d8) for segment MemorySegment{ kind: heap, heapBase: [B@1f32e575, address: 0x0, byteSize: 64 }
    segment over long[], JAVA_DOUBLE set at 16: ok
    segment over long[], JAVA_DOUBLE getVolatile at 16: 2.5
    segment over long[], JAVA_INT set at 24: ok
    segment over long[], JAVA_INT getAcquire at 24: 42
    segment over long[], JAVA_DOUBLE set at 13: java.lang.IllegalArgumentException: Target offset 13 is incompatible with alignment constraint 8 (of d8) for segment MemorySegment{ kind: heap, heapBase: [J@8efb846, address: 0x0, byteSize: 64 }

`ByteStoreProbe` showed a padded element read back whole: `padded read: x=2.5 n=42 alive=true`.

**Searches.**
- G1, sub-word types. `grep -rlw "Byte\|BinaryWord\|ZZ8\|NN8\|ZZ16\|NN16\|RR16" Library ProjectFortress/LibraryBuiltin | wc -l` prints `0`. `$T 'ledger-find:ZZ8'` and `$T 'ledger-find:ZZ16'`: "no row ... holds every word". `grep -n "ZZ128\|fixed-size representations\|..."` over the ledger and the coordinator's and reviews' notes finds only R-394 and F-272, on the coercion chapter's `ZZ128` example. `grep -rn "mathbb{Z}\$8" Specification/` finds only `types-vals-vars.tex:601`.
- G2, the papers. `grep -rln -i "value object\|value trait\|unboxed" Papers/` prints nothing; `grep -rn -i "\\KWD{value}\|value type\|primitive type\|boxed\|unbox" Papers/ --include=*.tex` finds `Papers/Implementation/TypeMapping.tex:91`, `:92`, `:154`.
- G3, the library's value types. `grep -rn "^\s*value \(object\|trait\)" Library/*.fsi Library/*.fss ProjectFortress/LibraryBuiltin/*.fsi ProjectFortress/LibraryBuiltin/*.fss`: among others the lines cited in section 1.4, `Library/Lazy.fss:18`, `Library/ChunkedSparseArray.fss:36` (`value object Bits(x0:ZZ64)`) and `Library/CaseInsensitiveString.fss:20`.
- G4, the team's sketch unused. `ls ProjectFortress/src/com/sun/fortress/compiler/optimization/` prints `Unbox.java`; `grep -rn "optimization.Unbox\|Unbox\." ProjectFortress/src --include=*.java --include=*.scala`, outside `Unbox.java`, prints nothing.
- G5, floats from bits. `grep -n -i "rawbits\|fromBits\|bitsTo\|intBitsToFloat\|longBitsToDouble\|fromRaw" ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi Library/FortressLibrary.fsi` finds `FortressBuiltin.fsi:58` (`getter rawBits():ZZ32`), `FortressLibrary.fsi:315` and `:2724`. `grep -rn "intBitsToFloat\|longBitsToDouble" ProjectFortress/src/com/sun/fortress/nativeHelpers/*.java` finds only `DeterministicRandom.java:27` and `simpleDoubleArith.java:261`, both `longBitsToDouble`.
- G6, the `SEQV` tests. `grep -n -i "nan\|0.0\b\|CC64\|rawBits\|fromRawBits"` over `StrictEquivalenceRuleCompiled.fss`, and `grep -n -i "nan\|fromRawBits"` over `StrictEquivalenceRuleWalk.fss` and `ValueObjectCC64Walk.fss`: a NaN only with itself (`StrictEquivalenceRuleCompiled.fss:22-24`; `StrictEquivalenceRuleWalk.fss:29-31`), no NaN of other bits.
- G7, the binary chapter. `diff <(sed -n 1,700p Specification-1.0-frozen/advanced-lib/binary.tex) <(sed -n 1,700p Specification/advanced-lib/binary.tex)` prints nothing.
- G8, streams in the specification. `grep -rln -i "ReadStream\|WriteStream\|binary file\|readBytes\|byte stream" Specification/ Specification-1.0-frozen/ Documentation/Specification/Prose` prints nothing. `grep -rn -i "byte" Specification/basic/*.tex Specification/basic-lib/*.tex` finds only the unit `byte` of the dimensions chapters (`basic/dimensions.tex:123-124`, `basic-lib/dimensions.tex:308-311`). Byte streams in the code: `grep -rln "FileInputStream\|FileOutputStream\|DataInputStream\|readAllBytes\|Files.read"` over walk's glue and `nativeHelpers` finds `Reader.java`, `Writer.java` and `fileOps.java`, each wrapping the stream in a UTF-8 reader or writer (the lines cited in section 6.3).
- G9, the CPU. `grep -o -w "f16c\|avx512_fp16\|avx512_bf16\|amx_bf16" /proc/cpuinfo | sort | uniq -c` prints each of the four flags 4 times; `model name: Intel(R) Xeon(R) Processor @ 2.10GHz`.
- G10, the strings question. `grep -n "code points or\|Java units\|counts code points\|R-912"` over `review-queue.md`, `PLAN.md`, `POSITIONS.md` and `FACTS.md` finds only F-420 (`FACTS.md:373`), which says strings still index by units.
- G11, the half-precision record. `grep -rn -i "float16\|bfloat\|\bBF16\b" explorations/coordinator/*.md explorations/reviews/*.md`, the history files left out: `CLIMB-BATCH-29.md:63`, `:433`; `CLIMB-BATCH-29b.md:241`; `HELD.md:30`; `PLAN.md:217`; `review-queue.md:651`; `batch-29b-review.md:72`; `literal-design-judgement-2026-11-08.md:90`, `:94`; `speed-roadmap-2026-11-20.md:39`, `:260`, `:267`. `grep -rn "cannot avoid it" explorations/` finds the held line, item 623 and the triage (`review-queue-triage-2026-12-08.md:157`).
- G12, the BF16 tests. `grep -rln "BF16\|bfloat\|Float16\|Half("` over the test folders, the library and the stress programs finds `NumeralStaticDesignWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralStaticDesignCompiled.fss` and `TypecaseBindRungG.fss`.
- G13, the store kinds in the design. `grep -n "byte\|short\|int\[\]\|by kind\|kinds\|FlatStore\b\|width 0\|long\[\]" 03-store-and-semantics.md` and `grep -n -i "byte\b\|short\b\|sub-word" 02-loader-pass.md 04-parallelism-and-memory-rules.md`: no store or kind for a byte or a short in documents 2 to 4.
- G14, Valhalla and mixed classes. `grep -n -i "reorder\|field order\|mixed\|int and\|boolean"` over `valhalla-state-2026-12-14.md` and `perf-probes/valhalla-ea/REPORT.md`: no case of a value class with fields of mixed kinds; section 3.4 infers it from the layout table.
- H1, history. `git show 598331c0d2 -- Specification/basic/objects.tex` shows the team's note "Value objects and properties are not yet supported." replaced. `git log -L15,17:Specification/basic/objects.tex` names `598331c0d2` (2026-11-07). `grep -n "when we unbox, this will be type-dependent" .../CodeGen.java` prints `6280`.
- Record reads. `$T` on P-17, P-43 (through `revival-changes.md`), P-58, P-66, P-73, P-84, P-160, P-161, P-165, P-166, P-167, P-168, P-171, P-173, P-174, P-176, P-178, P-180, P-190, P-191, P-192, P-193, P-195; F-11, F-129, F-302, F-326, F-347, F-388, F-497, F-498, F-501, F-502, F-511, F-519, F-527, F-530; R-14, R-18, R-112, R-113, R-115, R-116, R-908, R-912, R-1092, R-1131, R-1132, R-1478, R-931; `$T 'ledger-find:equalityRule'` (R-112 only), `$T 'ledger-find:NaN'` (R-330, R-440, R-672, R-863, R-908, R-1152; none on a value object's field), `$T 'ledger-find:surrogate'` and `'ledger-find:units String'` (R-912 to R-915); `python3 explorations/coordinator/tools/ledger.py find --cites ProjectFortress/src/com/sun/fortress/nativeHelpers/equalityRule.java` (R-112 only).
