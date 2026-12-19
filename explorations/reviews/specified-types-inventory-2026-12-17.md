<!-- An inventory, for P-196, of every type to which the team's sources give a machine representation, with what each source says of its size, sign, layout and equality, what the tree has, what the representation design (documents 0 to 4 of `explorations/representation-design/`) does with it, and what the table needs from rung C1 so that the type is added later without a rebuild; written 2026-12-17 by an Opus worker, reading and probing only, from `main` at `7bce26dd40`, building on `reviews/value-types-overview-2026-12-17.md` and citing it where it already establishes a point. -->
<!-- Corrected 2026-12-19 at the amendment of climb batch 42's run 3, by the sources check of Q-B (`reviews/small-types-float-coercions-2026-12-19.md`, section 6, "Corrections to the inventory's Q-B and to fork X26", from its probes P1 to P4 on both paths): trap 5 and Q-B's "What changes" and option (a) said that a generic call over a `ZZ16` and an `NN16` is "Ambiguous coercion", that the ambiguity stands "as for `NN32` today", and that it falls at "more pairs"; a generic call takes its type parameter's bound and converts no argument, only an overloaded operator or function is a static error, `NN32` does not coerce into `RR64` today, so nothing is ambiguous now, and the tie falls at four ordered pairs, those of `NN16` with a signed type. The coordinator's ruling on the check: rung I builds none of the eight float edges while review-queue items 21 and 281 stand unanswered (`coordinator/CLIMB-BATCH-42.md`, fork X26). -->

# The specified types, weighed against the representation design

P-196 asks that the table of representations (rung C1, `explorations/representation-design/00-rungs.md:42`) be designed against every type that the specification gives a machine representation, before it is built. This note lists those types and, for each, what the design does with it and what it lacks. It builds on the value-types overview (below, "the overview"), which already covers `Char`, `Boolean`, half-precision floats, mixed-kind arrays, `SEQV` and byte input and output; it cites the overview for those and does not redo them.

Citations are of `main` at `7bce26dd40`. "Doc 1" to "doc 4" are the design's documents `01-table-and-codegen.md` to `04-parallelism-and-memory-rules.md`; "the rungs" is `00-rungs.md`. A run is cited as probe Qn and listed under "Receipts". No file of the original tree was changed. Each claim read in the code and not run says so.

## Summary

- **The set.** The specification gives a representation to: the fixed-size integers `ZZ8` to `ZZ128` and `NN8` to `NN128`; `RR32` and `RR64`; `Char`; `Boolean`; the binary chapter's `BinaryWord[\b\]` (with `Bit` and `Byte`), `LinearSequence[\T, n\]` and `HeapSequence[\T\]`; the fixed-size complex types ℂn; quantities with dimensions and units; tuples and `()`; arrays with their sizes; and a program's value objects. The future-work appendix sketches a float family by exponent and significand sizes, as a proposal only. Left out, since no source gives a representation: `ZZ` and `QQ` beyond "not fixed-size" (the design boxes them, doc 1:107-108), `Interval[\X\]`, `BooleanInterval`, `Polar[\X\]`, `String`.
- **The tree today.** Of these, the library declares `ZZ32`, `ZZ64`, `NN32`, `NN64`, `RR32`, `RR64`, `Char` and `Boolean` (the design's eight base rows, doc 1:62-71), tuples, `()`, arrays and a program's value objects. Every other type above is undeclared: probes Q1 to Q4 show `ZZ8`, `ZZ16`, `NN8`, `NN16`, `ZZ128`, `NN128`, `CC64`, `BinaryWord`, `LinearSequence` and `HeapSequence` refused as undefined, on both paths where run. Dimensions and units are not built (R-26). Aliases stop a component on both paths (R-18, probe Q5).
- **What the design lacks, before C1.** Six changes to the design documents (section 3): the four sub-word base rows that P-196 builds now, in place of document 1's park of sub-word storage; each row's reading of its slot (the unsigned mask) kept in the row, not in the kind; a choice of kind for `NN16` (`short` with a mask, or `char`, the JVM's one unsigned type); a cap on the width of a flat layout, not only on descriptors; base rows whose layout is a function of a `nat` static argument, and of more than one slot, so that `BinaryWord[\b\]` and the 128-bit integers can be added; and the box of a type chosen by the type, so that a quantity with a unit is boxed with its unit. Two smaller corrections: document 3 still says that the bit conversion is not the table's, against document 1; and K5's row names only today's three transfer readings.
- **Gaps for the ledger.** Four draft rows, each with its run (section 4): the sub-word integer types, the 128-bit integer types, the binary chapter's types, the fixed-size complex types.
- **Questions for the curator.** Four (section 5): `narrow` and `widen` at eight and sixteen bits under P-161; the implicit coercions of the sub-word types into the floats under P-74 and P-75, which make the narrowest common type ambiguous as P-75 already found for `NN32`; whether `BinaryWord` and `LinearSequence`, which the specification declares as traits, are declared value objects so that the table can make them flat; and whether the binary chapter's `HeapSequence` is the store's seam of P-193 or a library type over it.

## 1. The sources, and where they disagree

- **The revised specification** lists the standard numeric types: "fixed-size representations for integers including the types ℤ8, ℤ16, ℤ32, ℤ64, ℤ128, their unsigned equivalents ℕ8, ℕ16, ℕ32, ℕ64, ℕ128, floating-point numbers (described below), intervals ... and imaginary and complex numbers of fixed size (in rectangular form with types ℂn for n = 16, 32, 64, 128, 256 and polar form with type Polar[\X\])", and "low-level binary data types such as LinearSequence, HeapSequence, and BinaryWord" (`Specification/basic/types-vals-vars.tex:590-617`). The Working Draft of February 2011 has the same text (`Specification-1.0-frozen/basic/types-vals-vars.tex:507-529`).
- **The restart** of 2012 (`275b907733`, Victor Luchangco, 2012-05-31, "New types chapter (draft)") keeps the passage word for word (`Documentation/Specification/Prose/Language/types.tick:967-1005`). On types it is the team's later word (P-25, P-26).
- **The 1.0 release** of 2008-03-31 (`Specification-1.0-frozen/fortress.1.0.pdf`), which the team synchronised with its interpreter by dropping features, names only ℝ64, ℤ64 and ℤ32 in its overview, and no unsigned, sub-word, binary-word or complex type (probe Q7). So the long list is in the Working Draft (from the text imported whole on 2009-11-06, `0f49d86983`, "Added the entire spec files. The next task is to integrate the technical decisions since 1.0") and in the restart, and absent from the 2008 release. The later texts win (P-26): the types are specified.
- **The revised library chapter**, the revival's own text, names four fixed-size integer types (`Specification/basic-lib/basic-integers.tex:19-31`) and eight number types in all (`Specification/basic-lib/numbers.tex:27-31`). It describes what the library declares; it does not unspecify the others. P-196 builds the four sub-word types now.
- **The team's unboxing sketch** (David Chase, `ecd4c41e05`, 2009-03-11) chooses a JVM kind by bit width: `V` for 0 bits, `B` to 8, `S` to 16, `I` to 32, then `J`, `JJ`, ... (`ProjectFortress/src/com/sun/fortress/compiler/optimization/Unbox.java:46-64`); its integers take 8, 16, 32 and 64 bits, signed only (`:96-113`); its reals 32 and 64 (`:119-137`). It has no unsigned case. No code calls it (F-129).

## 2. Type by type

Each entry: the sources; the tree; the design; what C1 needs.

### 2.1 `ZZ8`, `ZZ16`, `NN8`, `NN16` (P-196 builds them now)

- **Sources.** Named among the integers (above). The binary chapter defines the signed and unsigned readings of a word by two's complement (`Specification/advanced-lib/binary.tex:556-568`). The general overflow rule covers every fixed-width type (P-73).
- **Tree.** Declared nowhere; refused as undefined on walk and both compiles (probe Q1). No payload class (the overview, receipt G15).
- **Design.** Document 1 still parks them: "short and byte store kinds ... are not this work's, and go with the speed roadmap's `float` stage" (`01-table-and-codegen.md:76`). P-196 now decides otherwise. Document 1 already writes each kind's facts in one list so that `B` and `S` are "two more entries of the same sort as `boolean`" (`01-table-and-codegen.md:139`); documents 0 and 3 still list five kinds and five one-kind stores (`03-store-and-semantics.md:8`, `:79`).
- **How the unsigned types sit in the JVM's signed types.** The bits are the same; only the reading differs. Probe Q6, on JDK 25.0.5.1:
  - `NN8` in a `byte`: 200 is stored as the byte 0xC8, which `baload` reads as -56; the value is the load masked, `baload; sipush 255; iand`. There is no unsigned byte in the JVM.
  - `NN16` in a `short`: 60000 reads as -5536, masked 60000. In a `char` it reads as 60000 with no mask: `caload` zero-extends. `char` is the JVM's only unsigned primitive.
  - `ZZ8` and `ZZ16` in `byte` and `short`: the sign-extending load is the value (the overview, probe R1).
  - The array element handles of `byte[]`, `short[]` and `char[]` give opaque, acquire, volatile and compare-and-set access, so document 3's transactions, which read each slot with acquire and write it with a volatile store (`03-store-and-semantics.md:116-121`), serve these kinds as they serve `int[]`; unlike a `byte[]` viewed as `double` (the overview, probe P3).
- **The traps, each with its source:**
  1. **The mask belongs to the type, not the kind.** `ZZ8` and `NN8` share `B`; a forgotten mask makes 200 compare below 1. So the row must hold the reading (sign-extend or mask), as `NN32`'s helpers today give the unsigned meaning of an `int` (`01-table-and-codegen.md:73`). The design says "two types with one layout stay two types" but gives the reading to the helpers alone; for a sub-word row the open code itself reads the slot (inferred).
  2. **One canonical form in locals and descriptors.** A JVM `byte` descriptor carries -128..127. Either an `NN8` travels as `B` and every consumer masks, or it travels as `I` holding 0..255 and only arrays and fields hold `B`. The flatten function and the digest of document 1, section 4.1, need one rule per row (inferred; no rule chosen in the design).
  3. **Overflow (P-73).** An add at 8 or 16 bits is an `int` add and one range check: `r != (byte) r` for `ZZ8` (the overview, probe R1), `(r >>> 8) != 0` on masked operands for `NN8`, `(r >>> 16) != 0` for `NN16` in a `char` (probe Q6: 200 + 56 and 65535 + 1 raise). The wrapping operators narrow (`i2b`, `i2s`, `i2c` or a mask); the saturating ones are not in the one library yet (R-797).
  4. **The conversion getters (P-161) and their count.** Today each of the five integer types has `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ`: 25 getters, 5 identities, 7 equal to coercions, 13 that can raise (P-161). With nine integer types, each has nine getters: 81, of which 9 are identities, 26 equal the coercions (the 7 of today and 19 new: `ZZ8` into `ZZ16`, `ZZ32`, `ZZ64`, `ZZ`; `ZZ16` into `ZZ32`, `ZZ64`, `ZZ`; `NN8` into `NN16`, `NN32`, `NN64`, `ZZ16`, `ZZ32`, `ZZ64`, `ZZ`; `NN16` into `NN32`, `NN64`, `ZZ32`, `ZZ64`, `ZZ`), and 46 can raise (counted from P-74's rule, not from a library). The `bitsAs…` getters go from four to eight. `signed`, `unsigned` and `big` extend by their definitions. `narrow` and `widen` do not: the specification defines them between 32 and 64 bits and has `narrow` of `ZZ32` return its value unchanged (`Specification/basic-lib/basic-integers.tex:44-71`), so what `narrow` of a `ZZ32` means once `ZZ16` exists is a question (section 5, Q-A).
  5. **Coercions (P-74, P-75).** Each wider type declares a `coerce` from each narrower type that it holds (P-74): the 19 above, each type's `coerce` into `QQ`, and its `=` with each type that it coerces into (P-165; `NN32`'s pattern, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:133-137`). Every 8- and 16-bit value is exact in `RR32` and `RR64`, so the letter of P-74's exactness sentence makes those coercions implicit too. Then a `ZZ8` or `ZZ16` with an `NN16` coerces into `ZZ32` and into `RR32`, neither of which coerces into the other: the narrowest common type is not unique at those four ordered pairs, the conflict that P-75 would bring for `NN32` if it were built (section 5, Q-B; corrected 2026-12-19, see the head).
  6. **Numerals.** Each type takes `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])`, as `NN32` does (`FortressBuiltin.fsi:124`); a numeral out of range is refused statically (P-173). A numeral's default stays `ZZ32` (P-173), so `x = 5` is not an `NN8`. A negative constant such as `-128` folds exactly before the checker (P-173), so `ZZ8`'s minimum needs no special case. The fold's target table and the numeral emitters (C1's places, the rungs' row C1) take the row's kind and reading: the constant for an `NN8` 200 is the byte -56 (inferred).
  7. **Native bindings (F-106, P-58).** The native-wrapper generator skips every method with a Java `byte` or `short` in its signature (`compiler/nativeInterface/SignatureParser.java:52-55`, `:71-73`), and the foreign tables read no Java `char` (`compiler/NamingCzar.java:440-461`, `:475-492`; read in the code). So a helper of these types takes and answers `int` today, and each type needs a pair of transfer readings, as `NN32`, `NN64` and `Char` have, keyed by name in three places (`compiler/BuiltinPrimitiveRewriter.java:176-193`; `NamingCzar.java:367-389`, `:499-510`). Rung K5 makes those readings come from the table's rows (the rungs' row K5); it lists only today's three (change 7 below).
  8. **Valhalla.** A one- or two-byte value class flattens in a plain array with a null byte, so 2 or 4 bytes an element (the overview, section 2.8, inferred from `reviews/valhalla-state-2026-12-14.md:98-112`); another worker probes JDK 28 now.
- **What C1 needs.** Four base rows (`ZZ8`, `NN8` as `B`; `ZZ16` as `S`; `NN16` as `S` or `C`), each with its reading; the kinds `B`, `S` (and `C` if chosen) in the one list, with their stores and their widening into the transaction's bits (`03-store-and-semantics.md:117` says "an `int` widened"; a byte widens by sign extension for both `ZZ8` and `NN8`, which keeps equality by bits exact; inferred).

### 2.2 `ZZ128`, `NN128`

- **Sources.** Named in the same list. The JVM has no 128-bit primitive; the team's sketch gives a width over 64 bits the kinds `JJ` (`Unbox.java:56-62`).
- **Tree.** Undefined (probe Q2). Not in P-196's four.
- **Design.** The base rows are one slot each (doc 1:62-71), and nothing says that a base row's payload may span two slots.
- **What C1 needs.** That a base row's layout is a list of slots like any other, so that a later `ZZ128` is a base row `JJ` whose box opens into two slots and whose results travel by C4's carrier (inferred). No decision is asked.

### 2.3 `RR32`, `RR64`

- **Sources.** "32 and 64-bit IEEE 754 floating-point numbers" (`Specification/appendices/future.tex:77-79`); `SEQV` by bits (P-168; the overview, section 5.1).
- **Tree and design.** Base rows `F` and `D`. Gaps the overview already holds: `RR32` made from bits (its section 10), the `SEQV` field reader on NaNs (its draft row). Nothing more.

### 2.4 The future appendix's float family

- **Sources.** A proposal, "proposed but not yet fully discussed" (`future.tex:15-16`): `Double[\F\]`, a float type twice the size of `F`, and `Extended[\F\]`, defined through "more powerful type aliases" over `FloatNumber[\e, s, …\]` (`future.tex:75-93`). The Working Draft's alias section gives `SimpleFloat[\nat e, nat s\] = DetailedFloat[\Unity, e, s, …\]` (`Specification/basic/types-vals-vars.tex:725`). No size other than 32 and 64 is named.
- **Design.** Nothing; nothing is needed for C1. A `FloatNumber` of another size has no JVM primitive; a 16-bit one would be stored in an `S` slot by P-192's rule over `NN16` (the overview, decision 8).

### 2.5 `Char` and `Boolean`

Settled: `I` and `Z` (the overview, decision 9). Nothing more.

### 2.6 `BinaryWord[\b\]`, `Bit`, `Byte`

- **Sources.** "A binary word of 2^b bits; b may be any natural number", with `type Bit = BinaryWord[\0\]` and `type Byte = BinaryWord[\3\]` (`binary.tex:540-554`); signless, read as signed or unsigned by the operation (`:556-568`); most operations do not depend on endianness, and those that do have their own types (`:53-60`); "two binary words are strictly equivalent if and only if they contain the same bit pattern" (`Specification/basic/objects.tex:452-473`). It is declared `trait BinaryWord[\nat b\] extends { BasicBinaryWordOperations[\BinaryWord[\b\]\] } comprises { ... } where { b <= maxBinaryWordBitLog }` (`binary.tex:613-616`), a plain trait (the overview, section 6.1). Its operations include tuple results, `add(other: T, carryIn: Bit=0): (T, Bit)`, and closures, `signedAdd(other: T, overflowAction: () -> T)` (`binary.tex:1255-1258`). The chapter's commented draft sets `maxBinaryWordBitLog = 30` (`binary.tex:3142`), a word of 2^30 bits. The chapter calls these types the substrate on which `ZZ64` and the arrays are "defined by libraries coded entirely in Fortress" (`binary.tex:15-40`). `ZZ64` and `NN64` "support units and dimensions, but BinaryWord values do not" (`binary.tex:30-31`). The chapter was added with the whole specification in 2009 (`0f49d86983`); git does not record who wrote it.
- **Tree.** Undefined on both paths (probe Q3). No code names it.
- **Design.** Boxed twice over: a trait type is boxed (doc 1:110), and so is a `comprises` union (doc 1:115). A base row is a fixed type with a fixed layout (doc 1:62-71, :82); no row is generic in a `nat`.
- **What the table would need for it.** (a) A base row whose layout is a function of a `nat` static argument: `b = 0` one bit, `b = 3` `B`, `4` `S`, `5` `I`, `6` `J`, `b ≥ 7` `2^(b-6)` `J` slots, the team's sketch's rule (`Unbox.java:46-64`), computed by the run-time core from the size descriptor at stamping, as the rule already applies to generic value objects at stamping (doc 1:87). (b) A cap on a flat layout's width: the design boxes only a descriptor past 255 words and keeps the type flat "in locals, fields and arrays" (doc 1:117), but a `BinaryWord[\20\]` is 16,384 `long`s and a JVM method has at most 65,535 local words (my knowledge of the class-file format), so above some width the type must be boxed everywhere. (c) A declaration the table can make flat: as written, a trait (section 5, Q-C). (d) A `Bit` array keeps one byte or boolean an element, not eight bits to a byte: tasks may write different elements of one array (`Specification/basic/memory-model.tex:69-75`, "Programming Discipline"), which a packed bit store would break without atomic read-modify-write (the overview, section 8.2). (e) Signless words of one width share their kind with `NN8` and `ZZ8`, two types with one layout. Endianness is in the types, not the representation, so it makes no layout observable (P-193).
- **Aliases.** `Bit` and `Byte` are aliases (section 2.11).

### 2.7 `LinearSequence[\T, n\]`

- **Sources.** A `value trait ... comprises { ... }` (`binary.tex:102`, `:150`). "If T is a value type, then LinearSequence[\T,n\] describes a sequence of 'unboxed' values, and a variable of type LinearSequence[\T,n\] occupies an amount of storage equal to n times the amount of storage required to hold one value of type T" (`binary.tex:76-82`). Subscripted assignment is "value object assignment" (`binary.tex:270`, `:291`): it replaces the variable's value. The team's note of 2007-07-24 adds: "Only initializing writes are permitted and the sequence is then frozen", and that "arrays of fixed bounds" are not unboxed, "a different other thing" (`future.tex:42-43`); the two agree that a linear sequence is a value and not an array.
- **Tree.** Undefined (probe Q4).
- **Design.** A trait type, so boxed (doc 1:110). The recursive rule concatenates fields and tuple elements (doc 1:83-84); it has no repetition of a layout `n` times by a `nat` argument.
- **What the table would need.** A layout `T × n` for a fixed `n`, computed at stamping, under the width cap of 2.6 (b). Or the library declares it as a value object over a tuple, which the rule already covers for small fixed `n` (inferred). Section 5, Q-C.

### 2.8 `HeapSequence[\T\]`

- **Sources.** A plain trait (`binary.tex:421`), a reference to "an object that occupies an amount of storage greater than or equal to" a linear sequence of its length (`binary.tex:407-412`); no operation but construction allocates (`:416-418`); the "lowest-level substrate that allows the complete distributed and multi-dimensional array types to be defined by libraries coded entirely in Fortress" (`binary.tex:36-40`). The compiler's `Types.java:47` keeps a team comment: "Replace ImmutableArray with ImmutableHeapSequence when ImmutableHeapSequence is put into the libraries."
- **Tree.** Undefined (probe Q4).
- **Design.** Its role is the design's store: `JavaArrayStore[\E\]` with the flat store classes, the one seam of P-193 (doc 2, section 4.4; doc 3, section 2.3). The design does not name the binary chapter. Section 5, Q-D.

### 2.9 ℂn, the fixed-size complex types

- **Sources.** "ℂn for n = 16, 32, 64, 128, 256" (`types-vals-vars.tex:610`); the text does not say whether n counts the whole number or each part. Victor Luchangco's note beside it asks whether they are "intended to be only integral complex numbers", and records "Guy's going to provide APIs for complex numbers" (`types-vals-vars.tex:561-567`), in the Working Draft too (`Specification-1.0-frozen/basic/types-vals-vars.tex:483-489`).
- **Tree.** Undefined (probe Q2: "CC64 is undefined"). A program's own `value object CC64(re: RR64, im: RR64)` runs on both paths (F-326) and is P-192's stress test.
- **Design.** A program's or the library's complex type over `RR64` or `RR32` is `DD` or `FF` by the rule, with nothing more. ℂ16 and ℂ32, if n counts the whole, would need 8- and 16-bit floats, which no source specifies. Nothing is needed for C1.

### 2.10 Quantities with dimensions and units

- **Sources.** "When the value 3 m is placed in an array of objects, the value is boxed, and the unit associated with the value must be included as part of the boxed value. However, unboxed values need not include unit information at runtime" (`Specification/basic/dimensions.tex:237-242`); Guy Steele's note: "a measurement is a value object ... unit information is 'static', that is, part of the type, and so the unit information can be omitted from a run-time representation exactly when type information can be omitted" (`:244-254`).
- **Tree.** Not built (R-26).
- **Design.** No word. Two types with one layout stay two types (doc 1:73), and overloads that flatten alike are kept apart by a digest of the boxed descriptor (doc 1:243). But a base row has one box class (`FRR64`), so a boxed `3 m` would lose its unit, and `SEQV` would find `3 m` and `3 s` alike against P-168 ("values of different types are never strictly equivalent").
- **What C1 needs.** That the box of a flat type is chosen by its whole type, so that a later dimensioned type can have its own box (or a box with its unit) while it keeps its number's layout, and its boxed descriptor differs from its number's so the digest separates the overloads (inferred). No decision is asked.

### 2.11 Tuples, `()`, arrays with their sizes, a program's value objects

Designed: tuples and `()` by rule 3 and zero slots (doc 1:84, :99-101); arrays by P-84 with `nat` sizes, stored by the element's layout (doc 3, section 2); a program's value objects by P-192. Mixed kinds: the overview, section 3. Nothing more.

### 2.12 Which specified types are spelled through an alias

A separate probe tries to build aliases (P-197; `explorations/compile-ladder/plan-42/probes/type-aliases/REPORT.md`). Today both paths stop at an alias, at top level and in an api (probe Q5; R-18). The specification spells these types through aliases:

| alias | where | what it needs |
|---|---|---|
| `type Bit = BinaryWord[\0\]` | `binary.tex:549` | a plain alias to an instantiation at a `nat` argument |
| `type Byte = BinaryWord[\3\]` | `binary.tex:550` | the same |
| `type BinaryLinearSequence[\nat b, nat n\] = LinearSequence[\BinaryWord[\b\], n\]` | `binary.tex:46` | an alias with `nat` static parameters, substituted into a nested instantiation |
| `type BinaryHeapSequence[\nat b\] = HeapSequence[\BinaryWord[\b\]\]` | `binary.tex:47` | the same, one parameter |
| `type BinaryLinearSPARCSequence[\b, n\] = BinaryLinearEndianSequence[\b, true, false, n, false\]` | `binary.tex:3099`, in the chapter's commented draft | `bool` static arguments, and parameters written without their kinds |
| `type Double[\F extends FloatNumber[\e, s, …\]\] where { nat e, nat s, … } = FloatNumber[\e+3, 2 s - 6, …\]` | `future.tex:89-94`, a proposal | "more powerful type aliases": a `where` clause that binds the argument's own static parameters, and arithmetic on them; beyond the Working Draft's section |
| `type SimpleFloat[\nat e, nat s\] = DetailedFloat[\Unity, e, s, false, …\]` | `types-vals-vars.tex:725`, the section's example | a unit and `bool` static arguments |

The table's need from aliases is none: an alias makes no new type and is expanded before type checking (`types-vals-vars.tex:732-734`), so the table sees `BinaryWord[\3\]`, never `Byte`. The integer types `NN8`, `ZZ8` and the rest are names of their own, not aliases. The advanced numbers chapter's `type QQ = RationalQuantity[\…\]` (`Specification/advanced-lib/numbers-advanced.tex:46`) belongs to a design that the revision marks superseded (`numbers-advanced.tex:14-30`).

## 3. Changes to the design documents before C1

1. **Document 1, section 2.1: the four sub-word base rows.** Add `ZZ8` (`B`), `NN8` (`B`), `ZZ16` (`S`), `NN16` (`S`, or `C` by change 3), each with its payload class to come and the declaring component, and replace the bullet "A named limit: sub-word storage" (`01-table-and-codegen.md:76`), which parks them, by: "P-196 builds the specification's `ZZ8`, `ZZ16`, `NN8` and `NN16` now; a program's `value object Byte(b: NN8)` is `B` and `value object BF16(bits: NN16)` is `S` by the rule." Document 1's words (`:12`) and document 3's (`03-store-and-semantics.md:8`, `:79-80`) list the kinds `B` and `S` and the stores `ByteStore` and `ShortStore`; `UnboxJUTest` (`01-table-and-codegen.md:160`) asserts the four rows, `value object Byte(b: NN8)` as `B`, and a mixed `(NN8, RR64)` as `BD`.
2. **Document 1, section 2.5: each base row holds its reading of a slot.** Beside the kind's facts: whether the row reads its slot sign-extended or masked, and the canonical form of its value in locals and descriptors (`B` everywhere with a mask at each use, or `I` holding 0..255 with `B` only in fields and arrays). The open code, the numeral emitters, the transfer readings and the `SEQV` reader take it from the row (trap 1 and 2 of section 2.1).
3. **Document 1, section 2.1, and document 3, section 2.3: `NN16`'s kind.** `S` with a mask `& 0xFFFF` on each load, or `C` (`char`), whose load zero-extends with no mask (probe Q6), at the cost of an eighth kind and a `CharStore`. The design's choice, for the coordinator; it changes nothing observable (P-193).
4. **Document 1, section 2.3 (or 4.2): a cap on a flat layout's width.** A type whose layout passes a set number of slots is boxed everywhere, not only in descriptors, so that a wide `BinaryWord` or `LinearSequence` (or a program's very wide value object) does not pass the JVM's limit of 65,535 local words (section 2.6 (b)).
5. **Document 1, section 2.5: base rows of any slot count, and base rows generic in a `nat`.** The row's layout is a list of slots, so that `ZZ128` can be `JJ`; and a row may be a family over a `nat` static argument whose layout the run-time core computes at stamping, so that `BinaryWord[\b\]` can be added without rebuilding the table's shape (sections 2.2 and 2.6). C1 builds neither type; it writes the row's shape so that both fit.
6. **Document 1, section 2.5: the box chosen by the type.** A flat type's box is the type's own, not its layout's or its base type's, so that a dimensioned quantity keeps its unit when boxed and `SEQV` tells two units apart (section 2.10).
7. **Corrections.** Document 3 says that the conversion of slots to the transaction's bits "is not the table's" (`03-store-and-semantics.md:449`), against document 1, which now puts it in the table's list by kind (`01-table-and-codegen.md:139`); document 3's sentence goes. The rungs' row K5 lists the transfer readings "`NN32` and `Char` as `I`, `NN64` as `J`" (`00-rungs.md:50`); it should say that every base row whose Java helper type differs from the foreign table's reading gets its transfer reading from its row, the four sub-word rows included, so that F-106's skip of `byte` and `short` needs no new named case (section 2.1, trap 7).

## 4. Gaps for the ledger (draft rows)

Each row was checked with `python3 explorations/coordinator/tools/ledger.py check --rows FILE` with a number in place of `?`: "4 rows, 0 fail the template". Section 2 of the ledger is where R-18 sits; section 6, "Integer arithmetic", fits the first two, and section 3 or 9 the others; the coordinator files them.

    | ? | the specification's 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` are declared nowhere: a program that names one is refused on both paths, "NN8 is undefined" | NEGATIVE-VERIFIED | library gap vs spec (library) | `basic/types-vals-vars.tex`, "Types in the Fortress Standard Libraries" | none | specified-types inventory | `x: NN8 = 5` and its three twins in a `run()`, at `7bce26dd40`: walk, `compile` and `compile` with `FORTRESS_LIBRARY=one` each print 'ZZ8 is undefined.', 'ZZ16 is undefined.', 'NN8 is undefined.', 'NN16 is undefined.', exit 255. No library, built-in or run-time class declares them (`grep -rlw` over `Library` and `ProjectFortress/LibraryBuiltin`: 0 files). The team's unboxing sketch has `ZZ8` and `ZZ16` with JVM kinds `B` and `S` (`compiler/optimization/Unbox.java:23`, `:46-64`), called by no code. The restart of 2012 lists the same types (`Documentation/Specification/Prose/Language/types.tick:988-992`). |

    | ? | the specification's 128-bit integer types `ZZ128` and `NN128` are declared nowhere: a program that names one is refused under walk, "ZZ128 is undefined" | NEGATIVE-VERIFIED | library gap vs spec (library) | `basic/types-vals-vars.tex`, "Types in the Fortress Standard Libraries" | none | specified-types inventory | `a: ZZ128 = 5` and `b: NN128 = 5` in a `run()` under walk, at `7bce26dd40`: 'ZZ128 is undefined.', 'NN128 is undefined.', exit 255. The JVM has no 128-bit primitive; the team's sketch gives a width over 64 bits the kinds `JJ` (`compiler/optimization/Unbox.java:56-62`). R-394 is the coercion chapter's example, not these types. |

    | ? | the binary chapter's low-level types `BinaryWord[\b\]`, `LinearSequence[\T, n\]` and `HeapSequence[\T\]`, with `Bit` and `Byte`, are declared nowhere: a program that names one is refused on both paths, "BinaryWord is undefined" | NEGATIVE-VERIFIED | library gap vs spec (library) | `advanced-lib/binary.tex`, "Memory Sequences and Binary Words" | none | specified-types inventory | `w: BinaryWord[\3\] = 5` in a `run()`, at `7bce26dd40`: walk and `compile` with `FORTRESS_LIBRARY=one` print 'BinaryWord is undefined.', exit 255; `LinearSequence[\RR64, 2\]` and `HeapSequence[\RR64\]` under walk: 'LinearSequence is undefined.', 'HeapSequence is undefined.'. No `.fss`, `.fsi`, Java or Scala file names them, but a comment in `compiler/Types.java:47`. `Bit` and `Byte` are type aliases (`binary.tex:549-550`), which R-18 refuses. |

    | ? | the specification's fixed-size complex types `CC16` to `CC256` and `Polar[\X\]` are declared nowhere: a program that names `CC64` is refused under walk, "CC64 is undefined" | NEGATIVE-VERIFIED | library gap vs spec (library) | `basic/types-vals-vars.tex`, "Types in the Fortress Standard Libraries" | none | specified-types inventory | `c: CC64 = 5` in a `run()` under walk, at `7bce26dd40`: 'CC64 is undefined.', exit 255. The specification gives the sizes n = 16, 32, 64, 128, 256 and not whether n counts the whole number or each part; Victor Luchangco's note beside it asks whether they are integral, "Guy's going to provide APIs for complex numbers" (`basic/types-vals-vars.tex:561-567`). A program's own `value object CC64(re: RR64, im: RR64)` runs on both paths (`ProjectFortress/tests/ValueObjectCC64Walk.fss`). |

R-18's notes cite the checker's unreachable expansion at `TypeAnalyzer.scala:703`; it is at `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:716` now. The index builder's refusal is still at `scala_src/typechecker/IndexBuilder.scala:187`, and probe Q5 shows the row's message unchanged, for an api's alias too.

## 5. Questions for the curator (decisions not taken)

**Q-A. What `narrow` and `widen` mean once 8- and 16-bit integer types exist.**
- Sources: the specification, in the revival's text under P-161: `narrow` converts 64 to 32 bits and `widen` 32 to 64, and `narrow` of `ZZ32` and `NN32` returns its value unchanged (`basic-integers.tex:44-71`); P-72 and P-161 stand on it. The team's prelude of 2011-2012 had only 32 and 64 bits (P-161's grounds).
- Options: (a) `narrow` and `widen` stay between 32 and 64 bits; the sub-word types convert by the checked getters, `bitsAs…`, `signed` and `unsigned`, and their low bits are taken through `ZZ32` (for example `x.asZZ32` then a wrapping operator), with no new name; (b) one step per width, so `narrow` of a `ZZ32` gives a `ZZ16`, which changes the specification's sentence and every caller that relies on `narrow` of a `ZZ32` returning itself; (c) named low-bit conversions per target width, the revival's own names. (a) keeps current behaviour. P-161 is his; (b) changes it.

**Q-B. Whether the sub-word types coerce implicitly into `RR32` and `RR64`.**
- Sources: P-74, an exact conversion is implicit; P-75, the same rule for `NN32` into `RR64`, whose conflict (an operator of both `RR64` and `ZZ64` ambiguous for a `ZZ32` with an `NN32`) is held by R-575 and left to him.
- What changes: every 8- and 16-bit value is exact in `RR32`, so a `ZZ8` or `ZZ16` with an `NN16` has two narrowest common types, `ZZ32` and `RR32`: each operator that both declare is a static error for such a pair, "Ambiguous coercion", and a generic function over it takes its type parameter's bound and converts no argument, against P-74's promotion (corrected 2026-12-19, see the head).
- Options: (a) implicit, by P-74's exactness sentence, and the tie stands at the four pairs, as building P-75 would make it stand for `NN32`, which does not coerce into `RR64` today; (b) implicit, with a rule that an integer target is preferred to a float one, a change of P-74's promotion; (c) into `RR64` only, written out into `RR32`, a departure from P-74's rule. P-75's answer, when he gives it, decides the same question for these types.
- Since 2026-12-19: the sources check leaves the question open (`reviews/small-types-float-coercions-2026-12-19.md`, section 4); by the coordinator's ruling, rung I builds none of the eight edges while review-queue items 21 and 281 stand unanswered, a ledger row beside R-575 owes them, and the items' answer decides them (`coordinator/CLIMB-BATCH-42.md`, fork X26).

**Q-C. Whether `BinaryWord` and `LinearSequence`, traits in the specification, are declared value objects so that the table can make them flat.**
- Sources: `trait BinaryWord[\nat b\] ... comprises { ... }` (`binary.tex:613-616`) and `value trait LinearSequence[\T, n\] comprises { ... }` (`binary.tex:150`), with the chapter's statement that a linear sequence of a value type is unboxed (`binary.tex:76-82`); the design boxes every trait type and every `comprises` union (doc 1:110, :115); P-178 replaced the number types' trait-with-one-object pattern by one value object under each name.
- Options: (a) the library declares each as one value object generic in its static parameters, P-178's pattern, and the specification's declaration is revised in the revision form; (b) the table gains a rule for a value trait whose one hidden object is known, flat as that object; (c) both stay traits and boxed, so `Byte` takes a box and `LinearSequence` is not unboxed, against the chapter. Not needed before C1; C1 needs only change 5's row shape. (b) puts a rule in the table that names no library type, so P-190 does not rule it out; (c) departs from the chapter.

**Q-D. Whether the binary chapter's `HeapSequence` is the store's seam or a library type over it.**
- Sources: `HeapSequence` as the substrate of the array types (`binary.tex:36-40`, `:404-418`); P-193 names the seam `JavaArrayStore[\E\]` with `makeJavaArrayStore`; the team's comment in `Types.java:47`.
- Options: (a) `HeapSequence[\T\]` is built later as a library trait over the seam, which keeps P-193's words; (b) the seam itself takes the specification's name and shape, which changes the api that P-193 names. (a) keeps current behaviour. Not needed before C1.

## 6. For the record

**Defects.** The four gaps of section 4, each shown by its probe. R-18's stale line number (section 4).

**Sentences of the specification made false.** None: nothing was changed.

**Decisions.** None taken. The kind of `NN16` (change 3) and the canonical form of an unsigned slot (change 2) are the coordinator's to confirm; each is unobservable (P-193).

**For FACTS.**
- On JDK 25.0.5.1, `MethodHandles.arrayElementVarHandle` of `byte[]`, `short[]` and `char[]` supports opaque, acquire and volatile reads, release and volatile writes, and compare-and-set; `caload` zero-extends a `char` (60000 reads as 60000), while `baload` and `saload` sign-extend (200 reads as -56, 60000 as -5536), so an unsigned 8-bit value in a `byte` needs `& 0xFF` on each read and a 16-bit one in a `short` `& 0xFFFF`, and none in a `char`. A property of the JDK, not the tree. The choice it informs: a `byte`, `short` or `char` store serves document 3's transactions; the unsigned reading belongs to the row, not the kind. Evidence: probe Q6. Detail: section 2.1.
- On both paths at `7bce26dd40`, `ZZ8`, `ZZ16`, `NN8`, `NN16`, `ZZ128`, `NN128`, `CC64`, `BinaryWord`, `LinearSequence` and `HeapSequence` are undefined (the last five, and the 128-bit types, run under walk only; `BinaryWord` also compiled). Evidence: probes Q1 to Q4. It answers P-196's "is `NN8` refused".

**Commands.** A walk run or a compile in a private caches folder from a scratch directory: the skill's setup lines, then `export FORTRESS_CACHES=<scratch>/caches` and `$FORTRESS_HOME/bin/fortress walk P.fss` from the program's folder; with `FORTRESS_LIBRARY=one`, a second folder `FORTRESS_CACHES=<scratch>/caches-one`. A cold walk run took 14 s, a cold one-library compile 34 s (probe Q1).

## Receipts

The scratch folder S is `/tmp/claude-0/s/942566632896/scratchpad/sti`, not kept; each program is quoted whole enough to run again. Setup: the `fortress-repo` skill's lines from `/home/user/fortress`, then `export FORTRESS_CACHES=$S/caches`, in `$S/p`.

**Q1, the sub-word types.** `SubWordUndefined.fss`: `component SubWordUndefined export Executable run() = do a: ZZ8 = 5; b: ZZ16 = 5; c: NN8 = 5; d: NN16 = 5; println "reached" end end`, one declaration a line. `bin/fortress walk SubWordUndefined.fss` (13.9 s), `bin/fortress compile SubWordUndefined.fss` (7.7 s), and `FORTRESS_LIBRARY=one FORTRESS_CACHES=$S/caches-one bin/fortress compile SubWordUndefined.fss` (33.8 s), each exit 255, each printing:

    SubWordUndefined.fss:4:6-7:  ZZ8 is undefined.
    SubWordUndefined.fss:5:6-8:  ZZ16 is undefined.
    SubWordUndefined.fss:6:6-7:  NN8 is undefined.
    SubWordUndefined.fss:7:6-8:  NN16 is undefined.

and the compiles "File SubWordUndefined.fss has 4 errors."

**Q2 and Q4, the wide, complex and sequence types.** `WideUndefined.fss`, a `run()` with `a: ZZ128 = 5`, `b: NN128 = 5`, `c: CC64 = 5`, `d: LinearSequence[\RR64, 2\] = 5`, `e: HeapSequence[\RR64\] = 5`. Walk, exit 255: 'ZZ128 is undefined.', 'NN128 is undefined.', 'CC64 is undefined.', 'LinearSequence is undefined.', 'HeapSequence is undefined.'

**Q3, `BinaryWord`.** `BinaryUndefined.fss`, a `run()` with `w: BinaryWord[\3\] = 5`. Walk and the one-library compile, exit 255: "BinaryUndefined.fss:4:6-14: BinaryWord is undefined."

**Q5, aliases.** `AliasTop.fss`, `type Idx = ZZ32` at top level and `i: Idx = 3` in `run()`: walk, exit 1, and the one-library compile, exit 255: "** bug! Not yet implemented: TypeAlias at .../AliasTop.fss:3.1". `AliasApi.fsi` (`api AliasApi type Idx = ZZ32 end`), its component `AliasApi.fss`, and `AliasApiUse.fss`, which imports it: walk, exit 1, and the one-library compile, exit 255: "** bug! Not yet implemented: TypeAlias at .../AliasApi.fsi:2.1".

**Q6, unsigned sub-word storage on the JVM.** `S/j/SubKinds.java` on `openjdk version "25.0.5.1" 2026-11-17`: `loadNN16(char[] a, int i) { return a[i]; }`, `loadNN8(byte[] a, int i) { return a[i] & 0xFF; }`, `addNN8` (masked operands, raise if `(r >>> 8) != 0`), `addNN16` over `char` (raise if `(r >>> 16) != 0`), and a listing of `isAccessModeSupported` for each array element handle. `javac -d classes SubKinds.java && java -cp classes SubKinds`:

    byte[]: getOpaque=yes getAcquire=yes getVolatile=yes setRelease=yes setVolatile=yes compareAndSet=yes
    short[]: getOpaque=yes getAcquire=yes getVolatile=yes setRelease=yes setVolatile=yes compareAndSet=yes
    char[]: getOpaque=yes getAcquire=yes getVolatile=yes setRelease=yes setVolatile=yes compareAndSet=yes
    byte[] holding NN8 200: plain -56, masked 200
    char[] holding NN16 60000: 60000; short[]: plain -5536, masked 60000
    addNN8(200,55) = 255
    addNN8(200,56) raises
    addNN16(65535,1) raises

`javap -c -p`: `loadNN16` is `aload_0, iload_1, caload, ireturn`; `loadNN8` is `aload_0, iload_1, baload, sipush 255, iand, ireturn`.

**Q7, the 1.0 release.** `pdftotext Specification-1.0-frozen/fortress.1.0.pdf`; the text is dated "March 31, 2008"; `grep -n -i "unsigned\|N32\|BinaryWord\|Byte\b"` prints nothing; its only sized types are in "64-bit integers are denoted by the type Z64 and 32-bit integers by the type Z32" and R64.

**Searches.** `grep -rln "BinaryWord\|LinearSequence\|HeapSequence"` over the tree's `.java`, `.scala`, `.fss`, `.fsi`, `.rats` and `.ast` files, `explorations/` and `research/` left out: only `ProjectFortress/src/com/sun/fortress/compiler/Types.java`. The specification's aliases: `grep -rn "^%%* *type [A-Z][A-Za-z]*\(\[\\\\.*\\\\\]\)\? *=" Specification --include=*.tex` (the table of section 2.12). Ledger: `$T 'ledger-find:…'` for `dimension*` (R-26, R-27, R-28), `complex`, `interval*`, `BooleanInterval`, `BinaryWord`, `LinearSequence`, `Polar`, `ZZ128` (R-394 only), `NN8`, `Byte`, `alias*` (R-13, R-18, R-1181): no row on any type of section 4. Record reads: P-25, P-26, P-58, P-73, P-74, P-75, P-84, P-161, P-168, P-178, P-180, P-190, P-191, P-192, P-193, P-196, P-197; F-106; R-18, R-26.
