<!-- The design of the link between the specification's binary words and the integer types, so that a program takes the low bits of an integer into a narrower integer type through the words and `narrow` and `widen` are deleted on every type; written 2026-12-18 by an Opus worker, design only (nothing built, nothing run), from `main` at `36d965c251`, for the second judgement of `reviews/small-integer-conversions-2026-12-18.md`, with the curator's two later points weighed in section 6: whether the same-width conversions (`bitsAs…`, `signed`, `unsigned`) also become readings through the words, and whether the integer-level names are faces of the word operations to keep rather than delete. -->

# The link between binary words and the integer types: a design

Every choice that is this design's own, and not the team's text or a decision of the curator, is marked **(design's own)**. Section 8 lists them together, with the alternative not taken. Nothing here was built or run; a claim read in the code says so.

## Summary

- **The link is three steps, all in the chapter's terms.** An integer of a fixed width gives its word by a getter, `x.bits`. The word changes width by the chapter's `lowHalf`, `highHalf` and `||`. A word gives an integer back by that integer type's reading of it: a ℤ type reads the word in two's complement, an ℕ type reads it unsigned, as the chapter pairs ℤ64 and ℕ64 with the two readings of `BinaryWord[\6\]` (`Specification/advanced-lib/binary.tex:20-28`). The reading is a getter named for its target, `w.asNN8`, and raises `IntegerOverflow` where the reading does not fit, as the chapter's own way out, `signedIndex()` and `unsignedIndex()`, raises (`binary.tex:1246-1247`, `:1494-1495`).
- **So the low byte of a `ZZ32` as an `NN8` is `x.bits.lowHalf.lowHalf.asNN8`,** and today's `narrow(y)` of a `ZZ64` is `y.bits.lowHalf.asZZ32`, with the same value at every input (P-72's rule is the chapter's `lowHalf`, read signed).
- **The integer types gain one getter each, `bits`;** everything bitwise between widths is generic over the word's size `b`, declared once. That answers the flattening: a flat family needs each type to declare what a tower inherited, and the word view moves the bit conversions to one generic type instead of eight flat ones.
- **Deleted on every type:** `narrow` and `widen` (the judgement), and by this design also `signed`, `unsigned` and `big` (section 6). `RR64`'s `narrow` into `RR32`, a rounding, becomes the getter `asRR32`, named for its target as P-165's `asRR64` is.
- **Kept:** the checked `as…` getters (P-161), the exact coercions (P-74), and Steele's `bitsAs…` getters, as the integer-level face of the word's other reading, defined by the word (`x.bitsAsNN32` is `x.bits.asNN32` letter for letter), and extended to the 8- and 16-bit types (section 6).
- **On the JVM** a word is held as the unsigned integer of its width is held: `BinaryWord[\3\]` a `byte`, `[\4\]` a `short` (or `char`, with `NN16`), `[\5\]` an `int`, `[\6\]` a `long`; so `bits` and a reading at the same width cost no instruction, and a halving costs one (section 5). This needs the base-row family over a `nat` that the specified-types inventory asks of rung C1 (its change 5).
- **The probe** declares the word over a stand-in field, links the four 32- and 64-bit types, and asserts the chapter's laws, the round trips, P-72's values through the view and the checked readings, on both paths (section 7). It builds no representation and takes no timing.

## 1. What binds this design

- **The judgement.** `narrow` and `widen` go on every type, their callers respell with values unchanged, and the link between words and integers is designed now, probed first, and built in the batch after 42, in the rung that deletes `narrow` and `widen` (`reviews/small-integer-conversions-2026-12-18.md`, "The second judgement"; its evidence, `fable5-second-answer.md`, section 2: the text fixes the two readings, the halving law, the static coercion in and `signedIndex`/`unsignedIndex` out; the getter from an integer to its word, the readings back and the word's JVM form are left to design). It waits for the curator's yes.
- **P-43** (the number types are flat siblings under `Number`; the exclusion rule stays). Nothing here makes one number type a subtype of another or of a word.
- **P-161** (checked `as…` getters on every integer type, `bitsAs…` for the bit pattern, `ZZ` out only by its getters). This design keeps the getters and amends the clause "today's names as the low-bits forms" (section 6).
- **P-178** (each built-in number type is one `value object`). The word follows the same pattern (section 3.1).
- **P-190** (no fast path for named library functions), **P-192** (a value type's representation by the general rule), **P-193** (a representation is never observable), **P-196** (the table weighed against `BinaryWord` before it is built). Section 5.
- Also in force: P-26 (the team's later word wins), P-55 (sizes with arithmetic), P-66 (a hardware behaviour gets its own explicit spelling), P-72 (narrow keeps the low 32 bits), P-73 (fixed-width arithmetic raises), P-74 (exact conversions are implicit coercions), P-156 (an index is an `Index`; only `ZZ32` among the integers), P-165 (an early idea of the interpreter's library goes where the specification does not ground it and the later prelude eliminated it; conversions named for their target), P-173 and P-174 (numerals), P-196 (the four small types built now), P-197 (aliases to be built).

## 2. Every integer conversion, after the design

| from | to | spelling | behaviour | ground |
|---|---|---|---|---|
| any integer type | any integer type | `x.asT` | keeps the value or raises `IntegerOverflow` | P-161 |
| a narrower integer type | a wider one that holds it | implicit, or `x.asT` | the coercion; exact | P-74 |
| a fixed-width integer | its own word | `x.bits` | the same bits; never raises | binary.tex:20-28 (design's own name) |
| `BinaryWord[\b\]` | `BinaryWord[\b-1\]` | `w.lowHalf`, `w.highHalf` | the low or high half; never raises | binary.tex:709-720 |
| two `BinaryWord[\b\]` | `BinaryWord[\b+1\]` | `h || l` | concatenation | binary.tex:724-737 |
| `BinaryWord[\b\]` | ℤn, ℕn, `ZZ` | `w.asZZ32`, `w.asNN8`, … | the target's reading (ℤ two's complement, ℕ unsigned), checked into the target | binary.tex:20-28, :556-568 (design's own name) |
| `BinaryWord[\b\]` | the index integer | `w.signedIndex()`, `w.unsignedIndex()` | the signed or unsigned reading, checked into `ZZ32` | binary.tex:1494-1495 |
| a static natural (a numeral) | `BinaryWord[\b\]` | `w: BinaryWord[\b\] = 255` | the word whose unsigned reading is the numeral | binary.tex:638-646, P-174 |
| a fixed-width integer | the other sign, same width | `x.bitsAsNN32` (face), `x.bits.asNN32` | the same bits read with the other sign; never raises | P-161 (the prelude's names), section 6 |
| `RR64` | `RR32` | `x.asRR32` | rounds once | P-165's pattern (design's own) |

Worked examples, each value fixed by the chapter's readings; `(e: T)` names a value `e` of type `T`, which a program binds to a typed local:

- `y: ZZ64 = 4294967301` (2^32 + 5): `y.bits.lowHalf.asZZ32` is 5, as `narrow(y)` is today.
- `y: ZZ64 = 2147483648`: `y.bits.lowHalf.asZZ32` is -2147483648 (the low 32 bits read signed), as `narrow(y)` is; `y.asZZ32` raises.
- `x: ZZ32 = -56`: `x.bits.lowHalf.lowHalf.asNN8` is 200 and `.asZZ8` is -56; `x.bits.lowHalf.lowHalf.asZZ64` is -56 (sign-extended by the signed reading) and `.asNN64` is 200 (zero-extended by the unsigned one).
- `x: ZZ32 = -1`: `x.bits.asNN32` is 4294967295, as `x.bitsAsNN32` is; `x.bits = (4294967295: NN32).bits` is `true`, the same 32 bits under two disciplines.
- `w: BinaryWord[\6\]` of all ones: `w.asNN32` raises (the unsigned reading 2^64-1 does not fit); `w.lowHalf.asNN32` is 4294967295; `w.signedIndex()` is -1; `w.unsignedIndex()` raises.

## 3. What the library declares, and at which types

### 3.1 The word

One declaration in `Library/FortressLibrary.fsi` and `.fss`, beside `ZZ32`, `ZZ64` and `NN64`, whose `bits` getters name it (the built-in apis see each other's types without imports, as `NN32` in `FortressBuiltin.fsi:123-130` names `ZZ64`). Its first form:

    value object BinaryWord[\nat b\]
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 2^(2^b) }
        bit(m: ZZ32): BinaryWord[\0\]
        getter lowHalf(): BinaryWord[\b-1\] where { b > 0 }
        getter highHalf(): BinaryWord[\b-1\] where { b > 0 }
        opr ||(self, other: BinaryWord[\b\]): BinaryWord[\b+1\] where { b < 6 }
        opr =(self, other: BinaryWord[\b\]): Boolean
        signedLT(other: BinaryWord[\b\]): Boolean
        unsignedLT(other: BinaryWord[\b\]): Boolean
        getter asZZ32(): ZZ32
        getter asZZ64(): ZZ64
        getter asNN32(): NN32
        getter asNN64(): NN64
        getter asZZ(): ZZ
        signedIndex(): ZZ32
        unsignedIndex(): ZZ32
    end

- **A value object, not the chapter's trait (design's own; the inventory's Q-C, option (a)).** The chapter declares `trait BinaryWord[\nat b\] ... comprises { ... }` (`binary.tex:590-592`, `:613-616`). The table boxes every trait type and every `comprises` union (`representation-design/01-table-and-codegen.md:110`, `:115`), so a trait would box every word; and P-178 replaced the number types' trait-with-one-object pattern by one value object under each name, a leaf that no program can extend. The specification's declaration is revised in the revision form (section 4).
- **The readings at the target's sign.** `asZZ…` reads two's complement, `asNN…` unsigned, and each checks that the reading fits its target. When `ZZ8`, `ZZ16`, `NN8` and `NN16` land, the word gains `asZZ8`, `asZZ16`, `asNN8` and `asNN16`: nine readings, one for each integer type. Each getter has a fixed result type, so each is declared once for every `b`, with no per-width overload.
- **`signedIndex()` and `unsignedIndex()`, the chapter's own out-direction,** answer `ZZ32` (the chapter's `IndexInt`, read as the one integer `Index` of P-156). `signedIndex()` equals `asZZ32`; `unsignedIndex()` is the unsigned reading checked into `ZZ32`. The library raises `IntegerOverflow` without a `throws` clause, as its other getters that raise do (`ZZ32`'s `asNN32`, `Library/FortressLibrary.fsi:587`; the exception is unchecked, `IntegerOverflow extends UncheckedException`).
- **`maxBinaryWordBitLog` is 6 here (design's own).** The chapter's draft sets 30 (`binary.tex:3142`). No integer type is wider than 64 bits until `ZZ128` and `NN128` exist (P-196 builds 8 and 16 only), so the word's only makers, the numeral coercion, `bits`, the halves and `||` with `where { b < 6 }`, make no word wider than 64 bits. The bound rises to 7 with the 128-bit types and the `JJ` row.
- **Not in the first form:** the chapter's `BasicBinaryOperations` (the bitwise, arithmetic, shift and count methods, `binary.tex:1192-1252`), `bitShuffle`, the endian types and the sequences. They are words' own operations, not the link; a later rung adds them. No `opr -` and no `<` on words: the chapter gives words neither (`binary.tex:26-29`; `wrappingNegate()` is their negation).
- **`Bit` and `Byte`** are the chapter's aliases (`binary.tex:549-550`), which wait for P-197's aliases (R-18); until then a program writes `BinaryWord[\0\]` and `BinaryWord[\3\]`.

### 3.2 The integer types

| type | gains | keeps | loses |
|---|---|---|---|
| `ZZ32` (`FortressLibrary.fsi:579`) | `getter bits(): BinaryWord[\5\]` | `asZZ32` … `asZZ`, `bitsAsNN32`, `asRR64` | `widen`, `narrow`, `unsigned`, `signed`, `big` (`:641-646`) |
| `NN32` (`FortressBuiltin.fsi:123`) | `getter bits(): BinaryWord[\5\]` | the getters, `bitsAsZZ32` | `widen`, `signed`, `narrow`, `unsigned`, `big` (`:176-181`) |
| `ZZ64` (`FortressLibrary.fsi:649`) | `getter bits(): BinaryWord[\6\]` | the getters, `bitsAsNN64` | `narrow`, `widen`, `unsigned`, `big`, `signed` (`:713-717`) |
| `NN64` (`FortressLibrary.fsi:518`) | `getter bits(): BinaryWord[\6\]` | the getters, `bitsAsZZ64` | `narrow`, `signed`, `widen`, `unsigned`, `big` (`:572-576`) |
| `ZZ` (`FortressLibrary.fsi:720`) | nothing | its five getters | `big` (`:779`) |
| `ZZ8`, `NN8` (P-196) | `bits(): BinaryWord[\3\]`, `bitsAsNN8` or `bitsAsZZ8` | born with the nine `as…` getters | born without the deleted names |
| `ZZ16`, `NN16` (P-196) | `bits(): BinaryWord[\4\]`, `bitsAsNN16` or `bitsAsZZ16` | the same | the same |
| `RR64` (`FortressLibrary.fsi:294`) | `getter asRR32(): RR32` | `asRR64`, `rawBits` | `narrow` (`:388`) |

- **`bits` is a dotted getter, not a functional method (design's own).** A functional method's name is reserved in every program that imports it, and programs name variables `bits` (`ProjectFortress/library_tests/Integer1.fss:23`, `Integer2.fss:23`; a field in `ProjectFortress/compiler_tests/NumeralStaticDesignCompiled.fss:27`). A getter reserves nothing.
- **`ZZ` has no word (design's own).** Its size is not fixed, and P-161 gives it only its checked getters out. The specification's `lowBits(self, k)` on ℤ (`Specification/basic-lib/basic-integers.tex:888-898`) is the place for its low bits; the library does not declare it, and no caller asks for it (no tracked `.fss` or `.fsi` file outside `Library/incomplete/` names `lowBits`, by `git ls-files` and `grep -l`).
- **The `bitsAs…` getters are defined by the word:** `getter bitsAsNN32(): NN32 = self.bits.asNN32`, and so for each (section 6). The library may bind the same native as today, provided its tests assert the equality; one behaviour either way.
- **The library's own bodies bind natives directly.** Today the getters and coercions call `widen`, `unsigned`, `signed` and `big` (`Library/FortressLibrary.fss:865-869`, `:960-964`, `:1072-1075`, `:1181`). Each such body binds its `builtinPrimitive` helper itself, as `asRR64` and `asString` already do (`FortressLibrary.fss:858-859`, `:870-871`), or uses a numeral at its typed place (`getter zero(): ZZ64 = 0`). No helper name is exported.
- **The compiler's prelude.** Its `narrow`, `widen`, `signed` and `unsigned` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:206-207`, `:269-270`, `:328-329`, `:386-387`) are the revival's (`d980244258`); at the team's last commit the prelude declares none of them, only `as…` and `bitsAs…` (`git show a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, lines 146-152, 201-205, 256-260, 313-318). Default (design's own): the rung deletes them there too, by the same exception to P-37 that P-178 took, and moves the compiled tests that assert low bits into `one_library_tests/`, where the word exists. The `.fsi` stubs in `CompilerLibrary/` follow.

### 3.3 The callers

By `git ls-files -- '*.fss' '*.fsi'`, `Library/incomplete/` left out, and `grep -n -E '\b(narrow|widen)\b'`, `narrowToRange` left out: 627 lines in 125 files name `narrow` or `widen`, comments and test names included: 11 in `Library/`, 5 among the built-in and prelude files, 98 in test folders, 7 demos and 4 elsewhere (old probes under `explorations/`, and `Sandbox/`). None is a model line: no file of the three model programs or their vocabularies is among them. The same count for `signed`, `unsigned` and `big` is larger and noisier (English words): about 500 call-like uses of `unsigned` in 61 files, many of them the team's idiom `unsigned(5)` for an `NN32` numeral, which the numeral coercion now makes unneeded.

The library's live `narrow` sites, by reading (no run shows it):

| class | respelling | sites |
|---|---|---|
| the value fits by a guard or by construction | `e.asZZ32` (raises only where the old call wrapped silently) | `Format.fss:72`, `:74` (`val REM base`, base at most 36); `FortressLibrary.fss:811`, `:813`, `FortressBuiltin.fss:237`, `:239` (clamped); `FortressLibrary.fss:837`, `:841`, `:1082`, `FortressBuiltin.fss:250`, `:255` (guarded); `FortressLibrary.fss:4873`, `Shuffle.fss:24`, `Generator22D.fss:149` (the floor of a value below a `ZZ32` bound); `QuickCheck.fss:43`, `:293`, `:294` (in range by construction); `Random.fss:387` |
| the identity on a `ZZ32` | delete the call | `RangeInternals.fss:1346` (`r-l+1` of a `CompactFullRange[\ZZ32\]`) |
| `RR64` into `RR32` | `e.asRR32`, or the numeral at its `RR32` place | `FortressLibrary.fss:3737`, `:3754`; `FortressBuiltin.fss:69`, `:70`, `:193`; `String.fss:529`; `QuickCheck.fss:350`, `:360` |
| dead | none | `Random.fss:213` (inside a comment) |

So no live library site needs bits that wrap; the word view's callers are the tests of `narrow` itself (the team's `UnsignedTest.fss:104-106`, the revival's `IntConversionsRungW.fss`, `IntSemanticsRungI.fss`, `NativeHelperShiftPowerWalk.fss` and their kin), each assert respelled onto `bits.lowHalf.as…` with its value unchanged. Every `widen` is exact and becomes the coercion, an `as…` getter or a numeral at a typed place. `signed(e)` and `unsigned(e)` become `e.bitsAs…`, or vanish where they are the identity; `big(e)` becomes `e.asZZ`.

## 4. What the specification's text needs

In the revision form (Appendix I entry, `\revision` callouts, the preamble's paragraph if made false, a `decision-record.md`):

1. **`Specification/basic-lib/basic-integers.tex:39-76`, the conversion paragraphs.** The getters stay, stated for the nine integer types when the small types land. The sentence on `bitsAs…` (`:45-49`) gains the definition by the word: "keeps the bits of a value and reads them at the same width with the other sign, as `x.bits` read by the other type". A new sentence states `bits`: each fixed-size type has the getter `bits`, which answers the binary word of its width (\secref{lib:BinaryWord}) holding its bits. The paragraph on `narrow`, `widen`, `signed`, `unsigned` and `big` (`:51-72`) goes, and with it the sentence that `ZZ` has neither `narrow` nor `widen`. The callout `revival-int-conversions` (`:73-76`) and the shifts' callout, which names `narrow` (`:94-98`), are rewritten. Appendix I's entry `revival-int-conversions` is amended: its effect, its way back (the deleted names), and P-72 retired.
2. **`Specification/advanced-lib/binary.tex:590-635`, the declaration of `BinaryWord`.** `trait ... comprises { ... }` becomes `value object` (section 3.1), with a callout. The intro (`:15-33`) gains one sentence: the fixed-size integer types give their words by `bits` and take them back by their readings.
3. **`binary.tex:593`, `:616`, `:638-646`, the static coercion.** Its `where` clause, `-2^(b-1) <= r < 2^b`, disagrees with its own prose, which admits -128 to 255 at `b = 3` (`:641-646`), that is `-2^(2^b - 1) <= r < 2^(2^b)`; the clause writes `b` where the chapter means `2^b` bits (design's reading of a slip; see section 8). Under P-174 the coercion is a numeral coercion, and a numeral has no sign, so the clause becomes `v < 2^(2^b)`. A negative constant reaches a word through a signed integer, `(-1).bits`, or by `wrappingNegate()`; the word has no prefix `-`, so `w: BinaryWord[\3\] = -1` is refused, as P-174 refuses a negated numeral at a type without `-`. The callouts at `:925`, `:1146` and `:1752` say that the revival leaves out the chapter's operators and coercions over `NaturalNumeral` (P-174); none names this coercion from a static integer, so the entry names it, and states that the revival reads it as a numeral coercion. The same holds for `BinaryEndianWord`'s copy (`:797`, `:863`, `:935-940`).
4. **The readings.** New member lines for `asZZ8` … `asNN64` and `asZZ`, and descriptions for `signedIndex()` and `unsignedIndex()`, which read "[Description to be supplied.]" (`binary.tex:1497`): the signed or unsigned reading, checked into `ZZ32`.
5. **`IndexInt`.** The chapter uses it 465 times and defines it nowhere; its machine parameters set `indexIntBitLog = 6` (`binary.tex:3141`), a 64-bit index. The entry states that the revival reads `IndexInt` as `ZZ32` (P-156, P-77) and names the draft constant as a departure.
6. **`opr ||[\nat m\]`** (`binary.tex:606`, `:724`): its static parameter `m` is used nowhere; the library declares the operator without it (section 8).
7. **The operations trait's name.** `BinaryWord` extends `BasicBinaryWordOperations[\BinaryWord[\b\]\]` (`:590`), `BinaryEndianWord` extends `BasicBinaryWordOperations[\…, b\]` with two arguments (`:794`), and the section declares `BasicBinaryOperations[\T\]` (`:1192`). The first form does not extend it; the rung that adds it names it `BasicBinaryOperations[\T\]`, the declared one, and the entry records the three spellings.
8. **`maxBinaryWordBitLog`.** The entry states the library's value, 6, and when it rises.

No sentence of `Specification/basic/types-vals-vars.tex` changes: it already lists ℤ8 to ℕ128 and the binary types (`:600-617`).

## 5. How the JVM holds a word

By the representation design and its inventory (`reviews/specified-types-inventory-2026-12-17.md`, sections 2.1, 2.6 and changes 1 to 5):

- **A base row that is a family over `b`.** The run-time core computes the row from the size descriptor when the loader stamps `BinaryWord[\b\]` (the inventory's change 5; document 1, section 2.2, already applies the rule to generic value objects at stamping). The team's sketch chose the kind by bit width in the same way (`ProjectFortress/src/com/sun/fortress/compiler/optimization/Unbox.java:46-64`).
- **The word takes the row of the unsigned integer of its width (design's own):** `b` from 0 to 3, `B`; 4, the kind chosen for `NN16` (`S` with a mask, or `C`; the inventory's change 3); 5, `I`; 6, `J`; 7, `JJ`, with `ZZ128`; above a cap, boxed everywhere (the inventory's change 4). A word below a byte, `b` from 0 to 2, holds its value zero-extended in its byte, so that equality of slots is equality of bit patterns, the specification's rule for words (`Specification/basic/objects.tex:452-473`).
- **What each step costs, read from the kinds** (inferred; not measured): `bits` and the reading into the unsigned type of the same width are the identity on the slot; the signed reading at the same width is the identity at `I` and `J` and a sign-extending load at `B` and `S`; `lowHalf` is `l2i`, `i2s` (or `i2c`) or `i2b`; `highHalf` adds one shift; `||` is a shift and an or; a reading into a wider type sign- or zero-extends (`i2l`, or `i2l` and a mask); a reading into a narrower type adds one range check before the truncation, the check that `IntegerOverflow` needs (P-73's pattern, the inventory's trap 3).
- **Two types with one layout stay two types** (document 1, section 2.1): `NN32` and `BinaryWord[\5\]` are both `I`, and the type, not the slot, chooses the operations. A program sees bit patterns, which the specification defines, and never a kind (P-193).
- **Arrays and transactions.** A word array takes its kind's store (`ByteStore`, `ShortStore`, `IntStore`, `LongStore`; the inventory's change 1); a `BinaryWord[\0\]` array keeps one byte an element, never eight bits to a byte, since tasks may write different elements of one array (`Specification/basic/memory-model.tex:69-75`; the inventory's 2.6 (d)). The transaction holds a slot widened to a `long` by its kind's rule (`representation-design/03-store-and-semantics.md:117`).
- **Natives (P-58, P-190).** In the row form the word has no field a program can reach, so its operations are primitive bit operations on a payload, bound with `builtinPrimitive` as `ZZ32`'s are; they are emitted by the native-binding template (P-191; document 1, section 5) at the size that the loader stamps. A word native needs `b`: on the compiled path from the stamped class, under walk from the closure's environment, which document 3's native base class of rung S4a carries (`03-store-and-semantics.md:380`). Both are the word rung's design, after C1; the probe builds neither.
- **Walk** holds a word as its own value, with a Java `long` for `b` up to 6; walk's representation is not observable either.
- **Before C1's row shape exists,** the word can land in the probe's stand-in form (section 7): a value object over one `NN64` field, which rule 2 makes `J` at every `b`. It is correct and unboxed but not compact; the move to the row family later changes nothing that a program can observe (P-193), so its tests carry over unchanged.
- **Not done (design's own):** redefining the integers' operators through the word's (the chapter's "conveniently used to implement the operator `<`", `binary.tex:28-29`). It adds a layer of calls for no change of meaning; P-190 asks no such thing; and the bytecode it would emit depends on the native template, not on the link. The second answer's proposed test of `<` through `signedLT` is left out of the probe for that reason.

## 6. The curator's two points: the same-width conversions, and faces against deletion

### 6.1 Where each name comes from

- **The Working Draft** names none of `narrow`, `widen`, `signed`, `unsigned`, `big` or `bitsAs…` (its revision callout, `basic-integers.tex:73-76`).
- **The binary chapter** (2009) names the operations on words: the two readings in prose (`binary.tex:556-568`), `lowHalf` and `highHalf` with the halving law (`:571-575`, `:709-720`), the static coercion in (`:638-646`) and `signedIndex()` and `unsignedIndex()` out, which raise (`:1494-1495`). It names no conversion between integer types.
- **The interpreter's library at the team's last commit** has a tower (`ZZ32 extends ZZ64 extends ZZ`, `NN32 extends NN64 extends ZZ`) with `narrow(self): ZZ32` and `widen(self): ZZ64` declared on `ZZ` and inherited by every integer type, overridden on `ZZ64`, `ZZ32` and `NN64`, beside `signed`, `unsigned` and `big` (`git show a874948ac:Library/FortressLibrary.fsi`, lines 434-540). So the team's `narrow` meant "into the 32-bit type", from anywhere in the tower, not "one step down".
- **The compiler's prelude at the team's last commit,** the flat one, declares on each fixed width only `asZZ32` or `asNN32` or `asNN64`, `asZZ`, and one `bitsAs…` getter, and none of the five names (`git show a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, lines 146-152, 201-205, 256-260, 313-318); P-161's grounds name it Steele's work of 2011 and 2012.
- **The revival** re-declared the five names on the flat types (P-161; `d980244258` for the prelude's), each on every type where it applies, so that no call reaches one through a coercion: the tower's inheritance written out type by type.

### 6.2 Each name as a face of a word operation

The curator's reading: Steele's `bitsAs…` is the code of the chapter's words at the integer level, the word step skipped because the prelude had no words, so the integer names are faces of the word operations, not rivals. Name by name:

- **`bitsAs…` is a face, and a whole one.** `x.bitsAsNN32` is `x.bits.asNN32`: the integer's word read with the other sign. The reading fits the face exactly, at every input, and the name even spells the two steps. It is whole across the family: each of the eight fixed widths has one twin of the other sign, so `bitsAs…` extends to 8 and 16 bits with one getter per type and no ragged end. It is the team's later word (P-26), which P-161 adopted for that reason. **Kept, defined by the word, extended to the four small types.**
- **`signed` and `unsigned` are the same face under the earlier names.** `unsigned(x)` of a `ZZ32` is `x.bitsAsNN32`, and of an `NN32` the identity; `signed` the reverse. They are whole too, but they duplicate `bitsAs…` plus an identity, they are the interpreter library's names, which the team's later prelude dropped, and the team's text grounds no integer function of these names (the revised sentence that states them is the revival's, P-161): the chapter's "signed" and "unsigned" name the readings of a word (`signedLT`, `unsignedIndex`), not conversions between integers. By P-165's rule they go. **Deleted, respelled onto `bitsAs…` or removed where they are the identity.** The way not taken: keep these two and drop `bitsAs…`. It costs fewer respellings (about 40 uses of `bitsAs…` in 9 files against several hundred of the two), but it keeps the earlier names over the team's later ones.
- **`narrow` is a face of `lowHalf` at one width only.** Today's `narrow` of a `ZZ64` is `y.bits.lowHalf.asZZ32`, exactly. As a family it fails three ways. Its team meaning was "into 32 bits" (above), which cannot extend down: `narrow` of a `ZZ8` would widen. Its one-step meaning extends down only by changing `narrow` of a `ZZ32` from the identity, which the revival's sentence states (`basic-integers.tex:65-70`) and a library caller relies on (`RangeInternals.fss:1346`, which would then wrap a range's size above 32767 silently, by reading). And it is ragged at both ends: no `narrow` on `ZZ8`, `NN8` or `ZZ` (P-161). Neither the Working Draft nor the later prelude has it. **Not supported; deleted, as the judgement says.**
- **`widen` is a face of nothing in the chapter.** A word is signless and the chapter gives it no widening; a wider word is made only by `||`, with a given high half. The chapter's static coercion takes a static integer into a word of the same size, not a word into a wider one. What `widen` does, keep the value in a wider type, is P-74's implicit coercion and the `as…` getter. **Not supported; deleted.**
- **`big`** is the coercion into `ZZ` and the getter `asZZ` under a third name, from the interpreter's library. **Deleted (design's own, beyond the judgement, by the same argument as `widen`).**

### 6.3 What the team's text and his decisions support

The faces reading holds for `bitsAs…` and for `narrow` at 64 to 32 bits, and the design takes it where it holds: every bit conversion is defined by a word operation, and the integer level keeps exactly the face that the team's later text names and that is whole across the family, `bitsAs…`. The rest of the integer names fail as faces kept across 8 to 64 bits: `narrow` cannot be whole and changes meaning at 32; `widen` and `big` have no word operation behind them; `signed` and `unsigned` duplicate `bitsAs…` under names the team's later prelude dropped. That rests on: the later prelude (P-26) and P-161's adoption of its names; P-165's rule; P-74; the judgement's "nowhere, rely on the low half"; and his "the named size is the checked thing". So: the same-width conversions **become readings through the word view in their definition, and keep one name, `bitsAs…`**; `narrow`, `widen`, `signed`, `unsigned` and `big` go.

If he wants a short name for the low bits all the same, the one form that is consistent is a one-step `narrow` of the same sign, defined as `x.bits.lowHalf` read by the half-width type, declared on `ZZ16`, `NN16`, `ZZ32`, `NN32`, `ZZ64` and `NN64` and nowhere else. Its cost: the specification's sentence and P-72's statement at 32 bits change, and every caller of `narrow` on a 32-bit value changes meaning silently, `RangeInternals.fss:1346` among them.

## 7. The probe

### 7.1 What it builds

On a worktree of `main`, as a patch it does not land (`fortress-repo`'s committing part, "a probe"):

- In `Library/FortressLibrary.fsi` and `.fss`: the word of section 3.1 in its stand-in form, `value object BinaryWord[\nat b\](hidden payload: NN64)`, the unsigned reading of its bits in one field, for `b` up to 6; its members written in Fortress over the field, with `b` read as a value (a size used as a value is a `ZZ32`) for the masks and the halving: the numeral coercion with its `where` clause, `bit`, `lowHalf`, `highHalf`, `||`, `=`, `signedLT`, `unsignedLT`, the five readings `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ`, and `signedIndex()` and `unsignedIndex()`.
- `getter bits()` on `ZZ32`, `ZZ64` and `NN64` (`FortressLibrary`) and `NN32` (`FortressBuiltin`).
- No deletion: `narrow`, `widen` and the rest stay, so that its tests can compare the view with them.
- No Java, no table change, no natives, no small types, no timing.

### 7.2 What its tests assert

A walk test, `ProjectFortress/tests/BinaryWordLinkWalk.fss`, and its compiled twin, `ProjectFortress/one_library_tests/OneLibraryRunBinaryWordLink.fss` (`link`, `run`, `run_out_contains=PASS`), each value asserted inside the program, with typed locals as operands so that nothing folds (`(e: T)` below is such a local):

1. **Round trips.** `x.bits.asZZ32 = x` for `ZZ32` -2147483648, -1, 0, 1, 2147483647; `n.bits.asNN32 = n` for `NN32` 0 and 4294967295; the same at `ZZ64` (its minimum, -1, its maximum) and `NN64` (0, 18446744073709551615).
2. **The other reading equals today's `bitsAs…`.** `(-1: ZZ32).bits.asNN32` is 4294967295, as `bitsAsNN32` of the same value is; `(2147483648: NN32).bits.asZZ32 = -2147483648`; `(-1: ZZ64).bits.asNN64 = 18446744073709551615`; `(9223372036854775808: NN64).bits.asZZ64` is `ZZ64`'s minimum; each also against the `bitsAs…` getter of today.
3. **One word, two disciplines.** `(-1: ZZ32).bits = (4294967295: NN32).bits` is `true`; `(-1: ZZ32).bits = (1: ZZ32).bits` is `false`.
4. **The halving law and the bit properties** (`binary.tex:571-575`, `:716-720`, `:733-737`). For `v = (81985529216486895: NN64).bits` (the bits 0123456789ABCDEF): `v.highHalf.asNN64 = 19088743`, `v.lowHalf.asNN64 = 2309737967`, `v.asNN64.asZZ = v.highHalf.asNN64.asZZ 4294967296 + v.lowHalf.asNN64.asZZ`; `v.lowHalf.lowHalf` and `v.lowHalf.highHalf` read unsigned are `52719` and `35243`, one level further `239` and `205`, and one more `15` and `14`; for each `m` in `0#32`, `v.lowHalf.bit(m) = v.bit(m)` and `v.highHalf.bit(m) = v.bit(m + 32)`; `v.bit(64)` and `v.bit(-1)` are the zero bit; `(v.highHalf || v.lowHalf) = v`.
5. **P-72's values through the view.** For `ZZ64` 4294967301, 2147483648, -2147483649 and -1, `y.bits.lowHalf.asZZ32 = narrow(y)`, that is 5, -2147483648, 2147483647 and -1; for `NN64` 18446744073709551615, 9223372036854775808 and 4294967296, `n.bits.lowHalf.asNN32 = narrow(n)`, that is 4294967295, 0 and 0; and the team's `UnsignedTest.fss:104-106` asserts through the view: `x.asNN64.bits.lowHalf.asNN32 = x` for `x` 4, `DOTMINUS 1` and `1 LSHIFT 31`.
6. **The byte path, standing in for the small types.** `(-56: ZZ32).bits.lowHalf.lowHalf.asNN32 = 200` and `.asZZ32 = -56`; `(200: ZZ32).bits.lowHalf.lowHalf.asZZ32 = -56`; `(-56: ZZ64).bits.lowHalf.lowHalf.lowHalf.asZZ64 = -56` and `.asNN64 = 200`.
7. **The readings check.** `(-1: ZZ64).bits.asNN32` and `(4294967296: ZZ64).bits.asZZ32` raise `IntegerOverflow`, each caught and asserted; `(-1: ZZ64).bits.asZZ32 = -1`; `(2147483648: NN32).bits.asZZ64 = -2147483648`.
8. **The chapter's out-direction.** `(-1: ZZ64).bits.signedIndex() = -1`, and its `unsignedIndex()` raises; `(2147483648: NN32).bits.signedIndex() = -2147483648`, and its `unsignedIndex()` raises; `(7: ZZ64).bits.unsignedIndex() = 7`.
9. **The numeral coercion.** `w: BinaryWord[\3\] = 255` gives `w.asNN32 = 255` and `w.asZZ32 = -1`; `w0: BinaryWord[\0\] = 1` gives `w0.asNN32 = 1` and `w0.asZZ32 = -1`.
10. **The comparisons agree with the integers'.** `(-1: ZZ32).bits.signedLT((0: ZZ32).bits)` is `true` and `unsignedLT` is `false`, as `-1 < 0` in `ZZ32` and `4294967295 < 0` in `NN32`.

And two refusal tests, each with its expected message: `w: BinaryWord[\3\] = 256`, refused by the checker statically and by walk when the binding runs (P-174's rule; the message names the coercion's `where` clause); and `w0.lowHalf` at `BinaryWord[\0\]`, whose outcome on each path the probe records, not asserts (question 2 below).

### 7.3 Its questions, each with what follows from the answer

1. **Size arithmetic in a getter's and an operator's declared type** (`BinaryWord[\b-1\]`, `[\b+1\]`) on a generic value object, on both paths (P-55; R-1337, walk's half fixed by `8ef1a94401` and open for a test). No inference meets it: the receiver fixes `b`, so R-767 does not apply. If a path fails, the probe files a row and the link waits for its fix; the design keeps the chapter's getters.
2. **A `where` clause on a `nat` in a member** (`b > 0`, `b < 6`) and in the numeral coercion (`v < 2^(2^b)`, naming the object's parameter). If a member's clause is not checked, the probe files a row; the body then raises at run time.
3. **The generic value object at sizes:** its class stamped per `b` on the compiled path, `SEQV` and `=` by the field, dispatch telling `BinaryWord[\5\]` from `BinaryWord[\6\]` (an overload of a test function on each).
4. **Walk's load and the checker with the new `||`** beside `String`'s, and with `=` on the word (P-160's Meet Rule; walk's checks at load).
5. **The count stage of `FortressLibrary` stays at 0** with the word and the four `bits` getters (`compiler.md`, "The checker's time").
6. **Whether the api can hide the stand-in's constructor.** If not, a program can make `BinaryWord[\3\](300)`; the probe notes it as the stand-in's leak, which the row form does not have.

### 7.4 What it runs, and where it commits

Its two tests and two refusal tests through the harness, on walk and on the one library compiled; the count stage; and, unchanged, `UnsignedTest`, `IntConversionsRungW` and `IntSemanticsRungI`, to show that nothing else moved. No suite (it lands nothing), no timing. It commits its patch, programs and report in the folder its brief names; this design suggests `explorations/reviews/binary-word-link-design-2026-12-18/probe/`. Size, by estimate: about 100 lines of library and 200 of tests, one worker.

## 8. Points the team's text leaves open, with the choice made

Each is **the design's own**, for the curator's yes, with the way not taken.

1. **The getter from an integer to its word: `bits`.** Not taken: `word`, `asBinaryWord` (`as…` names a checked value conversion, which this is not), a functional `bits(x)` (reserves the name in every program).
2. **The readings back: getters named for the target, the target's sign choosing the reading** (ℤ two's complement, ℕ unsigned, `binary.tex:20-28`), checked like the integers' getters. Not taken: two total readings per width, `signed(w)` and `unsigned(w)`, as overloads on each instantiation (`signed(w: BinaryWord[\3\]): ZZ8`, …), since their result type depends on `b` and so each width needs its own declaration, the per-type raggedness of the flat family again.
3. **A value object, not the chapter's trait** (the inventory's Q-C, option (a)). Not taken: (b) a table rule for a trait with one hidden object; (c) a trait, boxed everywhere.
4. **`IndexInt` is `ZZ32`** (P-156, P-77). Not taken: `ZZ64`, by the chapter's draft constant `indexIntBitLog = 6` (`binary.tex:3141`), which the revival's ranges over `ZZ32` do not follow.
5. **The static coercion's range is its prose's, `2^(2^b)`, not its clause's, `2^b`;** and under P-174 only its unsigned half is a numeral coercion, its negative half reached through a signed integer's `bits` or `wrappingNegate()`. This reads a disagreement inside one passage of the team's text (the clause against its worked example); the curator may want it treated as a conflict of sources (`fortress-repo`, "When to explore"). Not taken: the clause as written (a byte word would take only -4 to 7); a prefix `-` on words (the chapter gives words none).
6. **`maxBinaryWordBitLog` is 6 until the 128-bit types,** not the draft's 30: no word wider than the widest integer, so no word without a reading.
7. **`ZZ` has no word.** Not taken: a word of a chosen width from `ZZ` (`z.bits[\6\]`), which would give `ZZ` a low-bits way out that P-161 withheld; the specification's `lowBits` is its place.
8. **`opr ||` without the unused static parameter `m`.**
9. **`bitsAs…` kept as faces, defined by the word, extended to 8 and 16 bits; `signed`, `unsigned` and `big` deleted beside `narrow` and `widen`** (section 6). Not taken: deleting `bitsAs…` too (one spelling, `bits.as…`, at the cost of the team's later name); keeping `signed` and `unsigned` in its place.
10. **`RR64`'s `narrow` becomes `asRR32`,** since "deleted on every type" reaches it. Not taken: keeping it as the one `narrow`, a rounding among no low-bits names.
11. **The prelude loses the revival's four names too,** by P-178's exception to P-37 (section 3.2). Not taken: leave them until the switch-over deletes the prelude.
12. **No integer operator is redefined through the word's** (section 5).
13. **The word's row is the unsigned integer's of its width,** and a sub-byte word sits zero-extended in its byte (section 5).

## 9. The order of the work

- **Now:** the probe (section 7), beside batch 42's run; it enters no merge.
- **The batch after 42** (the judgement's order): one rung that lands the word, `bits` on the four 32- and 64-bit types, the readings, the specification's text of section 4, and the deletion of `narrow` and `widen` on every type with their callers respelled, so that no caller is left without a low-bits form. Beside it, as siblings that need nothing from it: the small types' rung (P-196), born with the nine `as…` getters, their coercions and `bitsAs…`, and without the deleted names; and, if the curator says yes to section 6, a rung that respells `signed`, `unsigned` and `big` onto `bitsAs…` and `asZZ` and deletes them, which needs no word. The 8- and 16-bit link, `bits` on the four small types and the word's four small readings, needs both the word and the small types, so it is a small rung after them, or part of whichever lands second.
- **After C1's row shape:** the word moves from the stand-in field to its row family, with its natives through the template (section 5); its tests unchanged.
- **Later, each its own rung:** the chapter's `BasicBinaryOperations` on words; `Bit` and `Byte` with P-197's aliases; the 128-bit types with `BinaryWord[\7\]`; `RR64`'s and `RR32`'s `rawBits` as words, if he wants the floats on the same view (they answer `ZZ64` and `ZZ32` today, `Library/FortressLibrary.fsi:315`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:58`).

## 10. Decisions not taken (for the curator)

1. **The faces question (section 6).** Keep `bitsAs…` as the integer face of the word's other reading and delete `signed`, `unsigned` and `big` with `narrow` and `widen` (this design's default); or delete `bitsAs…` too; or keep `signed` and `unsigned` in place of `bitsAs…`; or keep a one-step `narrow` as a face of `lowHalf` on six types, at the cost in section 6.3. The default amends P-161's clause on today's names and retires P-72.
2. **The word as a value object** (section 8, point 3; the inventory's Q-C).
3. **The static coercion's range** (section 8, point 5): the prose's reading as a slip of the clause, or a conflict to explore.
4. **The readings' form** (section 8, point 2): getters named for the target, or per-width `signed(w)` and `unsigned(w)`.
5. **The probe's launch**, beside batch 42.

## Sources

- The judgement and its evidence: `explorations/reviews/small-integer-conversions-2026-12-18.md`; `small-integer-conversions-2026-12-18/evidence/fable5-second-answer.md`, sections 1 and 2.
- The curator's decisions, by `explorations/coordinator/tools/facts-extract.sh`: P-26, P-43, P-55, P-66, P-72, P-73, P-74, P-156, P-161, P-165, P-173, P-174, P-176, P-178, P-190, P-191, P-192, P-193, P-196, P-197. Ledger rows: R-18, R-767, R-1337.
- The specification: `Specification/advanced-lib/binary.tex:12-41`, `:540-575`, `:586-646`, `:705-737`, `:794-940`, `:1192-1252`, `:1490-1497`, `:3136-3142`; `Specification/basic-lib/basic-integers.tex:16-98`, `:888-898`; `Specification/basic/types-vals-vars.tex:589-617`; `Specification/basic/objects.tex:452-473`; `Specification/basic/memory-model.tex:69-75`; `Specification/basic/expressions/constant.tex:158-164`.
- The team's last commit: `git show a874948ac:Library/FortressLibrary.fsi` (the tower and its five names) and `git show a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (the flat prelude's `as…` and `bitsAs…`, none of the five).
- The library: `Library/FortressLibrary.fsi:294`, `:388`, `:518-576`, `:579-646`, `:649-717`, `:720`, `:779`; `Library/FortressLibrary.fss:854-871`, `:959-964`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:123-130`, `:176-181`; `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:206-207`, `:269-270`, `:328-329`, `:386-387`; the call sites of section 3.3.
- The representation: `explorations/representation-design/01-table-and-codegen.md`, sections 2.1 to 2.5 and 5; `03-store-and-semantics.md:117`, `:380`; `explorations/reviews/specified-types-inventory-2026-12-17.md`, sections 2.1, 2.6, 3 and 5 (Q-C); `explorations/reviews/value-types-overview-2026-12-17.md`, sections 2.8 and 6; `ProjectFortress/src/com/sun/fortress/compiler/optimization/Unbox.java:20-64`.
- Counts: `git ls-files -- '*.fss' '*.fsi'`, `Library/incomplete/` left out, then `grep -n -E '\b(narrow|widen)\b'`, `narrowToRange` left out: 627 lines, 125 files.
