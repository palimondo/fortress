<!-- The design of the link between the specification's binary words and the integer types, so that a program takes the low bits of an integer into a narrower integer type through the words and `narrow` and `widen` are deleted on every type; written 2026-12-18 by an Opus worker, design only (nothing built, nothing run), from `main` at `36d965c251`, for the second judgement of `reviews/small-integer-conversions-2026-12-18.md`, with the curator's two later points weighed in section 6: whether the same-width conversions (`bitsAs…`, `signed`, `unsigned`) also become readings through the words, and whether the integer-level names are faces of the word operations to keep rather than delete. -->
<!-- Revised 2026-12-18 by an Opus writer, from `main` at `aa688f3214` (the note as first written: `933979092d`), after the third and fourth Fable 5 readings and the curator's corrections of 01:48 to 05:14 UTC: the integers are now built on the words, as `Vector` is built on an array, in place of the first form's getter from a number to its word; the probe starts from the size-conditions probe's patch. -->

# The link between binary words and the integer types: a design

Every choice that is this design's own, and not the team's text, a decision of the curator or the fourth Fable 5 reading, is marked **(design's own)**. Section 8 lists them together, with the alternative not taken. Where the readings leave a choice open, section 10 states it with its options and the reading's default; the text below writes the default and decides nothing. Nothing here was built or run; a claim read in the code says so.

## Summary

- **The integers are built on the words, as `Vector` is built on an array.** The curator, at 02:34 UTC: "binary word is a substrate that the numbers are built on top of". The fourth Fable 5 reading gives the form (`small-integer-conversions-2026-12-18/evidence/fable5-fourth-answer.md`). `BinaryWord[\b\]` stays the chapter's trait (`Specification/advanced-lib/binary.tex:590-616`). Each fixed-width integer value object extends the word of its width: `ZZ32` and `NN32` extend `BinaryWord[\5\]`, `ZZ64` and `NN64` extend `BinaryWord[\6\]`, and the 8- and 16-bit types extend `[\3\]` and `[\4\]`. A plain leaf, `value object Word[\b\]`, holds bits that are not yet a number. So `BinaryWord[\6\]` holds `ZZ64`, `NN64` and `Word[\6\]`: the same 64 bits under two disciplines and under none.
- **Number to word needs no conversion.** A number is a word. It inherits the word's structure: `bit`, `lowHalf`, `highHalf`, `||`, `signedLT`, `unsignedLT`, and the chapter's `signedIndex()` and `unsignedIndex()`. One getter on the trait, `word`, gives the plain leaf of the same bits; it forgets the discipline, as a `Matrix` stored in an `Array2` variable forgets its algebra. On `Word` it is the identity. The name, `word` or `bits`, is open (section 10, item 3).
- **Width changes happen on the word layer, now on the numbers directly.** `lowHalf`, `highHalf` and `||` answer the plain leaf, so `y.lowHalf` of a `ZZ64` is a `Word[\5\]`. The chapter's halving law governs (`binary.tex:571-575`).
- **Word to number: the readings, on the plain leaf.** `Word[\b\]` declares getters named for their target, `asZZ8` to `asNN64` and `asZZ`. The target's sign chooses the reading: a ℤ type reads two's complement, an ℕ type reads unsigned (`binary.tex:556-568`). Each raises `IntegerOverflow` where its reading does not fit the target, as the chapter's `signedIndex()` and `unsignedIndex()` raise (`binary.tex:1246-1247`). On the leaf, not the trait, a number's `asNN64` stays P-161's value getter, and the leaf's `=` by bits does not make a `ZZ64` equal to an `NN64` (P-165). Their place is open (section 10, item 2).
- **So today's `narrow(y)` of a `ZZ64` is `y.lowHalf.asZZ32`,** and the low byte of a `ZZ32` as an `NN8` is `x.lowHalf.lowHalf.asNN8`, with the same value at every input (P-72's rule is the chapter's `lowHalf`, read signed).
- **The names on the numbers are those of the first form; deleting any of them waits for his yes** (section 10, item 1). The checked `as…` getters (P-161) and the exact coercions (P-74) stay. `bitsAs…` stays, defined by the word (`x.bitsAsNN32` is `x.word.asNN32`), and extends to 8 and 16 bits. `narrow` and `widen` go by the second judgement; `signed`, `unsigned` and `big` go by this design, beyond it. `RR64`'s `narrow` becomes `asRR32`.
- **The revival's sizes write the declarations.** It built them for the arrays: `Word[\b-1\]` and `Word[\b+1\]` in member types, one generic trait and one generic leaf over `nat b` (P-40, P-41, P-55, P-84). His point of 02:30 UTC: "that was one of the blockers why the bit words were not written. So now we have the machinery to express that". The conditions `where { b > 0 }` and the bound on `b` are checked by the size conditions' Step 1, a rung of batch 42 at his word of 04:59 UTC. The link probe starts from that step's probe patch.
- **On the JVM the leaves stay unboxed.** `Word[\b\]` takes the row of the unsigned integer of its width, so `ZZ64`, `NN64` and `Word[\6\]` share the `J` row, and `word` is the identity on the slot. A slot typed by the trait boxes under today's table. Whether it may take its leaves' kind belongs to P-196's weighing (section 10, item 4).
- **The probe** builds the trait and the leaf over a stand-in field and links the four 32- and 64-bit types. On both paths it asserts the chapter's laws, the round trips, P-72's values through the view, the checked readings and the size conditions (section 7). It builds no representation and takes no timing.
- **The order** (his words of 04:59, 05:03 and 05:14 UTC). The probe runs now, beside batch 42. Step 1 and the 8- and 16-bit types are rungs of batch 42. The word rung, which restates the integers on the words, goes in the next climb batch, or in a later run of batch 42 if the planner splits that batch into runs (section 9).

## 1. What binds this design

- **His words of the night,** 2026-12-18, in UTC (his clock is CET), from the session's transcript:
  - 01:48: "We either have the narrow and widen through the whole numeric family, because that's where it was before we flattened numeric types, or we have it nowhere and we rely on the low half. The consistency is the name of the game".
  - 01:52: "I think the link needs to be built between the binary words and numeric types, and it should probably be built now."
  - 01:59: "we are now extending the numeric tower down to smaller types, and I want to have consistent behavior between them."
  - 02:30: the sizes in types as the machinery that the words lacked (Summary).
  - 02:34, his correction of the first form's door from a number down to its word, sent while a turn ran: "I think you have it backwards, like binary word is a substrate that the numbers are built on top of. It is like when we have array, which then becomes vector when it gets mathematical operation on top of it. Or you go from array of vectors into matrix, and it goes back, like the matrix is in the end array, but you are losing stuff. Like this same property, the same pattern should be visible through the numbers and their connection to binary words."
  - 04:59, on the size conditions: "let the preparatory work be done here and the remaining in the next climb batch. If the Fable planner decides to split the climb batch 42 into several runs with dependent steps separated, the dependent rungs separated in different runs, we'll shove it in."
  - 05:03: "only restating the numeric types as something built on top of the binary words is blocked by this, and this whole thing with restating the numbers and as built on top of binary words, I think there was just preparation for the next batch after 42."
  - 05:14: "fuck yes!", to the 8- and 16-bit types as a rung of batch 42 (P-196, as revised at `aa688f3214`: they "do not wait for the binary words").
- **The fourth Fable 5 reading** (`evidence/fable5-fourth-answer.md`). It is the design that this note carries, and its confidence is high on the direction and medium on the exact form. It leaves three points open, which section 10 states (items 2 to 4).
- **The third Fable 5 reading** (`evidence/fable5-third-answer.md`) made five corrections of the first form, in its section 3. The fourth keeps each one, and each is folded in here:
  - `asRR32` against the naming rule: sections 2 and 10, item 1.
  - The static coercion's signed half, split from its range: section 4, point 3, and section 10, items 5 and 6.
  - `wrappingNegate()`, which the first form does not hold, is no longer cited: section 4, point 3.
  - Masks are formed at the half width: section 7.1.
  - The chapter's named constant: section 10, item 7.
- **The judgement.** `narrow` and `widen` go on every type. Their callers respell, with their values unchanged. The link is designed now, probed first, and built in the rung that deletes them (`reviews/small-integer-conversions-2026-12-18.md`, "The second judgement"). The deletion waits for his yes. Until then the reset check-in's step 5 holds back `narrow`, `widen`, `signed`, `unsigned` and `big` from the small types.
- **The size conditions' Step 1** (`reviews/size-conditions-design-2026-12-18.md`) and its probe (`explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md`, with `size-conditions.patch`). One evaluator, shared by the checker, walk and the class loader, decides each size condition wherever its sizes are numerals. The step is a rung of batch 42 at his word of 04:59.
- **P-43.** The number types are flat siblings under `Number`, and the exclusion rule stays. No number type extends another, and the word trait is not a `Number`.
- **P-161.** On every integer type, the checked `as…` getters, and `bitsAs…` for the bit pattern. This design amends its clause "today's names as the low-bits forms", for his yes (section 10, item 1).
- **P-165.** Two numbers of different types compare by `=` only where a coercion carries one into the other. This keeps the bit `=` off the trait.
- **P-174.** A numeral has no sign, and at a program's type `-3` is that type's prefix `-` on the coercion's result for `3`. This bears on the static coercion's signed half.
- **P-178.** Each built-in number type is one `value object`, a leaf. It gains one more trait.
- **P-190, P-192, P-193 and P-196.** No fast path for named library functions; a value type's representation by the general rule; a representation never observable; the table weighed against `BinaryWord` before it is built. Section 5.
- Also in force: P-26 (the team's later word wins), P-40 and P-41 (sizes checked; a size at run time), P-55 (sizes with arithmetic), P-60 and P-147 (`comprises` and its coverage), P-66, P-72 (`narrow` keeps the low 32 bits), P-73, P-74, P-84 (sizes in the array types), P-151 (the `where` forms), P-156 (`ZZ32` the one integer `Index`), P-173 (numerals), P-180 (a difference between the paths is a defect), P-197 (aliases), P-198 (general structure built to the team's whole design).

## 2. Every integer conversion, after the design

| from | to | spelling | behaviour | ground |
|---|---|---|---|---|
| any integer type | any integer type | `x.asT` | keeps the value or raises `IntegerOverflow` | P-161 |
| a narrower integer type | a wider one that holds it | implicit, or `x.asT` | the coercion; exact | P-74 |
| a fixed-width integer | `BinaryWord[\b\]` of its width | none: it is one | subsumption; nothing changes | the fourth reading; binary.tex:15-34 |
| a fixed-width integer, or any word | the plain leaf `Word[\b\]` | `x.word` | the same bits, the discipline forgotten; never raises | the fourth reading (name open) |
| `BinaryWord[\b\]`, a number among them | `Word[\b-1\]` | `w.lowHalf`, `w.highHalf` | the low or high half; never raises | binary.tex:709-720 |
| two `BinaryWord[\b\]` | `Word[\b+1\]` | `h \|\| l` | concatenation | binary.tex:724-737 |
| `Word[\b\]` | ℤn, ℕn, `ZZ` | `w.asZZ32`, `w.asNN8`, … | the target's reading (ℤ two's complement, ℕ unsigned), checked into the target | binary.tex:20-28, :556-568; on the leaf (place open) |
| `BinaryWord[\b\]` | the index integer | `w.signedIndex()`, `w.unsignedIndex()` | the signed or unsigned reading, checked into `ZZ32` | binary.tex:1246-1247 |
| a numeral | `BinaryWord[\b\]` | `w: BinaryWord[\b\] = 255` | the plain word whose unsigned reading is the numeral | binary.tex:638-646, P-174 (signed half open) |
| a fixed-width integer | the other sign, same width | `x.bitsAsNN32` (face), `x.word.asNN32` | the same bits read with the other sign; never raises | P-161 (the prelude's names), section 6 |
| `RR64` | `RR32` | `x.asRR32` | rounds once | P-165's pattern (design's own) |

An `as…` name keeps the value or raises where its target is an integer type, and rounds where its target is a float. `asRR64` of a `ZZ64` already rounds (P-165). So `asRR32` names a rounding departure from "the named size is the checked thing", and section 10, item 1, records it (the third reading's correction 1).

Worked examples, each value fixed by the chapter's readings. `(e: T)` names a value `e` of type `T`, which a program binds to a typed local.

- `y: ZZ64 = 4294967301` (2^32 + 5): `y.lowHalf.asZZ32` is 5, as `narrow(y)` is today.
- `y: ZZ64 = 2147483648`: `y.lowHalf.asZZ32` is -2147483648, the low 32 bits read signed, as `narrow(y)` is; `y.asZZ32` raises.
- `x: ZZ32 = -56`: `x.lowHalf.lowHalf.asNN8` is 200 and `.asZZ8` is -56. `x.lowHalf.lowHalf.asZZ64` is -56, sign-extended by the signed reading, and `.asNN64` is 200, zero-extended by the unsigned one.
- `x: ZZ32 = -1`: `x.word.asNN32` is 4294967295, as `x.bitsAsNN32` is. `x.word = (4294967295: NN32).word` is `true`: the same 32 bits under two disciplines. Yet `(-1: ZZ64) = (18446744073709551615: NN64)` is `false`, since no coercion carries one into the other (P-165).
- `(2147483648: NN32).word.asZZ64` is -2147483648, a reading, while `(2147483648: NN32).asZZ64` is 2147483648, P-161's value getter. The name means the reading on the leaf and the value on the number.
- `w: Word[\6\]` of all ones: `w.asNN32` raises, since the unsigned reading 2^64-1 does not fit; `w.lowHalf.asNN32` is 4294967295; `w.signedIndex()` is -1; `w.unsignedIndex()` raises.

## 3. What the library declares, and at which types

### 3.1 The trait and its plain leaf

They are declared in `Library/FortressLibrary.fsi` and `.fss`, beside `ZZ32`, `ZZ64` and `NN64`, which extend the trait. The built-in apis see each other's types without imports, as `NN32` in `FortressBuiltin.fsi:123-130` names `ZZ64`. The first form, at the readings' defaults:

    trait BinaryWord[\nat b\] comprises { ... } where { b <= 6 }
        coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v < 2^(2^b) }
        getter word(): Word[\b\]
        bit(m: ZZ32): Word[\0\]
        getter lowHalf(): Word[\b-1\] where { b > 0 }
        getter highHalf(): Word[\b-1\] where { b > 0 }
        opr ||(self, other: BinaryWord[\b\]): Word[\b+1\] where { b < 6 }
        signedLT(other: BinaryWord[\b\]): Boolean
        unsignedLT(other: BinaryWord[\b\]): Boolean
        signedIndex(): ZZ32
        unsignedIndex(): ZZ32
    end

    value object Word[\nat b\] extends BinaryWord[\b\] where { b <= 6 }
        opr =(self, other: Word[\b\]): Boolean
        getter asZZ32(): ZZ32
        getter asZZ64(): ZZ64
        getter asNN32(): NN32
        getter asNN64(): NN64
        getter asZZ(): ZZ
    end

- **The chapter's trait, with the numbers and one plain leaf below it.** This is the fourth reading's form. It withdraws the first form's value object, the inventory's Q-C option (a). The api keeps the chapter's `comprises { ... }`, as `QQ`'s api does (`FortressLibrary.fsi:399`). At each width, the trait holds the two numbers of that width and `Word[\b\]`; at widths 0 to 2 it holds `Word[\b\]` alone. How the component states that for a generic trait is a question of the probe (section 7.4).
- **Each number is still one leaf value object (P-178), with one more trait,** as `ZZ32` already extends `AnyIntegral`, `Integral[\ZZ32\]` and `Index` (`FortressLibrary.fsi:579`). P-43 stands. No number extends a number. The word trait is not a `Number`: the chapter gives words no `<` and no units (`binary.tex:20-34`). Each number extends one instantiation of the trait, so the exclusion rule holds. `ZZ64` and `NN64` exclude each other as distinct leaves while they share `BinaryWord[\6\]`, as the library's `Vector` shares `Array1` with that trait's other subtypes (`FortressLibrary.fsi:1784-1786`).
- **The trait carries the chapter's structure, declared once over `b`.**
  - The trait's members: `bit`, the two halves, `||`, the two comparisons, and the chapter's out-direction, `signedIndex()` and `unsignedIndex()`.
  - The chapter declares the last two in its operations trait (`binary.tex:1246-1247`), which `BinaryWord` extends. The first form declares them on the trait itself, since it does not yet extend that operations trait. So the numbers inherit them.
  - `signedIndex()` and `unsignedIndex()` answer `ZZ32`: the chapter's `IndexInt`, read as the one integer `Index` of P-156.
  - They raise `IntegerOverflow` without a `throws` clause, as the library's other getters that raise do (`ZZ32`'s `asNN32`, `FortressLibrary.fsi:587`). The exception is unchecked: `IntegerOverflow extends UncheckedException`.
- **The halves, `||` and `bit` answer the plain leaf,** since a part of a number is bits, not yet a number. The halves and `||` follow the fourth reading; `bit` follows the same rule (design's own). The chapter's result types, `BinaryWord[\b-1\]`, `[\b+1\]` and `Bit`, narrow to the subtype `Word[\…\]`, and the specification's text records it (section 4).
- **`word` is the trait's one abstract member (design's own).** Each number defines it from its own bits, and `Word` defines it as itself. The trait's other members have bodies through `self.word`, so a number declares only `word`. The structure is then written once, not once for each flat type, which was the flattening's cost. In the row form `word` is the identity on the slot (section 5).
- **The readings and `=` sit on the leaf only, at the fourth reading's default** (section 10, item 2).
  - If the trait declared `asNN64`, `ZZ64` would inherit a bit reading under the name of P-161's checked value getter, and its own getter would shadow it. The one name would then mean two things, chosen by the dynamic type.
  - A bit `=` on the trait would answer `=` between a `ZZ64` and an `NN64`, which no overload of the numbers covers, with `true` at equal bits. That breaks P-165; the fourth reading likens it to R-859's silent fall-through.
  - So a comparison across disciplines is written `x.word = y.word`.
- **The readings at the target's sign.** `asZZ…` and `asZZ` read two's complement, and `asNN…` reads unsigned. Each checks that its reading fits its target. When `ZZ8`, `ZZ16`, `NN8` and `NN16` land, the leaf gains `asZZ8`, `asZZ16`, `asNN8` and `asNN16`: nine readings, one for each integer type. Each getter has a fixed result type, so each is declared once for every `b`, with no per-width overload.
- **The numeral coercion sits on the trait, where the chapter declares its static coercion (`binary.tex:593`), and its body makes the plain leaf (design's own).** So `w: BinaryWord[\3\] = 255` is valid. Whether a place typed `Word[\b\]` takes a numeral too, through the same coercion on the leaf, is the probe's to try (section 7.4). Its range and its sign: section 4, point 3, and section 10, items 5 and 6.
- **The bound on `b` is written as its numeral, 6.** That is the size-conditions note's default (its decision 4); the third reading would keep the chapter's name `maxBinaryWordBitLog` (section 10, item 7).
  - The chapter's draft sets the bound to 30 (`binary.tex:3142`).
  - No integer type is wider than 64 bits until `ZZ128` and `NN128` exist (P-196 builds 8 and 16 only). So no word exists without a reading.
  - The bound rises to 7 with the 128-bit types and the `JJ` row.
- **The bound is restated on the leaf (design's own),** so that a use of `Word[\7\]` meets its own type's condition. This is the size-conditions note's part (b) 3; it does not rest on the trait's condition being checked through an `extends` entry.
- **Not in the first form:** the chapter's `BasicBinaryOperations` (the bitwise, arithmetic, shift and count methods, `wrappingNegate()` among them, `binary.tex:1186-1252`), `bitShuffle`, the endian types and the sequences. They are the words' own operations, not the link; a later rung adds them. The plain leaf has no `opr -` and no `<`: the chapter declares neither on words (`binary.tex:20-29`, `:590-616`). The numbers keep their own.
- **`Bit` and `Byte`** are the chapter's aliases (`binary.tex:549-550`). They come with P-197's aliases, which batch 42's rung A builds. Until then a program writes `BinaryWord[\0\]` and `BinaryWord[\3\]`.

### 3.2 The integer types

| type | gains | keeps | loses, at his yes (section 10, item 1) |
|---|---|---|---|
| `ZZ32` (`FortressLibrary.fsi:579`) | `BinaryWord[\5\]` in its `extends`; `getter word(): Word[\5\]` | `asZZ32` … `asZZ`, `bitsAsNN32`, `asRR64` | `widen`, `narrow`, `unsigned`, `signed`, `big` (`:641-646`) |
| `NN32` (`FortressBuiltin.fsi:123`) | `BinaryWord[\5\]`; `word` | the getters, `bitsAsZZ32` | `widen`, `signed`, `narrow`, `unsigned`, `big` (`:176-181`) |
| `ZZ64` (`FortressLibrary.fsi:649`) | `BinaryWord[\6\]`; `word` | the getters, `bitsAsNN64` | `narrow`, `widen`, `unsigned`, `big`, `signed` (`:713-717`) |
| `NN64` (`FortressLibrary.fsi:518`) | `BinaryWord[\6\]`; `word` | the getters, `bitsAsZZ64` | `narrow`, `signed`, `widen`, `unsigned`, `big` (`:572-576`) |
| `ZZ` (`FortressLibrary.fsi:720`) | nothing | its five getters | `big` (`:779`) |
| `ZZ8`, `NN8` (batch 42's rung, P-196) | in the word rung: `BinaryWord[\3\]`; `word` | from batch 42: the checked getters, the exact coercions, `bitsAsNN8` or `bitsAsZZ8`, numerals | born without the five names, which wait for his answer (the reset check-in's step 5) |
| `ZZ16`, `NN16` (the same) | in the word rung: `BinaryWord[\4\]`; `word` | the same | the same |
| `RR64` (`FortressLibrary.fsi:294`) | `getter asRR32(): RR32` | `asRR64`, `rawBits` | `narrow` (`:388`) |

- **`word` is a dotted getter, not a functional method (design's own).** A functional method's name is reserved in every program that imports it. Programs name variables `bits` (`ProjectFortress/library_tests/Integer1.fss:23`, `Integer2.fss:23`; a field in `ProjectFortress/compiler_tests/NumeralStaticDesignCompiled.fss:27`), and a getter reserves nothing. The inherited `lowHalf`, `highHalf`, `bit`, `signedLT` and `unsignedLT` are dotted members for the same reason. `||` is an operator.
- **`ZZ` has no word and extends no word,** by both readings; the first form chose this too. Its size is not fixed, and P-161 gives it only its checked getters out. The specification's `lowBits(self, k)` on ℤ (`Specification/basic-lib/basic-integers.tex:888-898`) is the place for its low bits. The library does not declare it, and no caller asks for it: by `git ls-files` and `grep -l`, no tracked `.fss` or `.fsi` file outside `Library/incomplete/` names `lowBits`.
- **The `bitsAs…` getters are defined by the word:** `getter bitsAsNN32(): NN32 = self.word.asNN32`, and likewise for each (section 6). The library may bind the same native as today, provided its tests assert the equality; the behaviour is one either way.
- **The library's own bodies bind natives directly.** Today the getters and coercions call `widen`, `unsigned`, `signed` and `big` (`Library/FortressLibrary.fss:865-869`, `:960-964`, `:1072-1075`, `:1181`). Each such body binds its `builtinPrimitive` helper itself, as `asRR64` and `asString` already do (`FortressLibrary.fss:858-859`, `:870-871`), or uses a numeral at its typed place (`getter zero(): ZZ64 = 0`). No helper name is exported.
- **The numbers' own operators keep their natives in the first form** (design's own; section 5, last point; section 10, item 8).
- **The compiler's prelude.** Its `narrow`, `widen`, `signed` and `unsigned` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:206-207`, `:269-270`, `:328-329`, `:386-387`) are the revival's (`d980244258`). At the team's last commit the prelude declares none of them, only `as…` and `bitsAs…` (`git show a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, lines 146-152, 201-205, 256-260, 313-318). Default (design's own): at his yes the rung deletes them there too, by the same exception to P-37 that P-178 took. It moves the compiled tests that assert low bits into `one_library_tests/`, where the word exists. The `.fsi` stubs in `CompilerLibrary/` follow. The prelude gets no word.

### 3.3 The callers

By `git ls-files -- '*.fss' '*.fsi'`, with `Library/incomplete/` left out, and `grep -n -E '\b(narrow|widen)\b'`, with `narrowToRange` left out, 627 lines in 125 files name `narrow` or `widen`, comments and test names included:

- 11 in `Library/`;
- 5 among the built-in and prelude files;
- 98 in test folders;
- 7 demos;
- 4 elsewhere (old probes under `explorations/`, and `Sandbox/`).

None is a model line: no file of the three model programs or their vocabularies is among them. The same count for `signed`, `unsigned` and `big` is larger and noisier, since they are English words. It finds about 500 call-like uses of `unsigned` in 61 files, many of them the team's idiom `unsigned(5)` for an `NN32` numeral, which the numeral coercion now makes unneeded.

The library's live `narrow` sites, by reading (no run shows it):

| class | respelling | sites |
|---|---|---|
| the value fits by a guard or by construction | `e.asZZ32` (raises only where the old call wrapped silently) | `Format.fss:72`, `:74` (`val REM base`, base at most 36); `FortressLibrary.fss:811`, `:813`, `FortressBuiltin.fss:237`, `:239` (clamped); `FortressLibrary.fss:837`, `:841`, `:1082`, `FortressBuiltin.fss:250`, `:255` (guarded); `FortressLibrary.fss:4873`, `Shuffle.fss:24`, `Generator22D.fss:149` (the floor of a value below a `ZZ32` bound); `QuickCheck.fss:43`, `:293`, `:294` (in range by construction); `Random.fss:387` |
| the identity on a `ZZ32` | delete the call | `RangeInternals.fss:1346` (`r-l+1` of a `CompactFullRange[\ZZ32\]`) |
| `RR64` into `RR32` | `e.asRR32`, or the numeral at its `RR32` place | `FortressLibrary.fss:3737`, `:3754`; `FortressBuiltin.fss:69`, `:70`, `:193`; `String.fss:529`; `QuickCheck.fss:350`, `:360` |
| dead | none | `Random.fss:213` (inside a comment) |

So no live library site needs bits that wrap. The word view's callers are the tests of `narrow` itself: the team's `UnsignedTest.fss:104-106`, the revival's `IntConversionsRungW.fss`, `IntSemanticsRungI.fss`, `NativeHelperShiftPowerWalk.fss` and their kin. Each of their asserts is respelled onto `lowHalf.as…`, on the number itself, with its value unchanged. Every `widen` is exact and becomes the coercion, an `as…` getter or a numeral at a typed place. `signed(e)` and `unsigned(e)` become `e.bitsAs…`, or vanish where they are the identity, and `big(e)` becomes `e.asZZ`.

## 4. What the specification's text needs

Each change takes the revision form: an Appendix I entry, `\revision` callouts, the preamble's paragraph if the change makes it false, and a `decision-record.md`.

1. **`Specification/basic-lib/basic-integers.tex:39-76`, the conversion paragraphs.**
   - The getters stay, stated for the nine integer types when the small types land.
   - The sentence on `bitsAs…` (`:45-49`) gains its definition by the word: it "keeps the bits of a value and reads them at the same width with the other sign, as `x.word` read by the other type".
   - A new sentence: each fixed-size integer type extends the binary word of its width (\secref{lib:BinaryWord}), so a value of it is a binary word, and its getter `word` answers the plain word of the same bits.
   - At his yes, the paragraph on `narrow`, `widen`, `signed`, `unsigned` and `big` (`:51-72`) goes, and with it the sentence that `ZZ` has neither `narrow` nor `widen`. The callout `revival-int-conversions` (`:73-76`) and the shifts' callout, which names `narrow` (`:94-98`), are rewritten. Appendix I's entry `revival-int-conversions` is amended: its effect, its way back (the deleted names), and P-72 retired.
2. **`Specification/advanced-lib/binary.tex:590-635`, the declaration of `BinaryWord`.**
   - It stays a `trait ... comprises { ... }`; the first form's revision to a value object is withdrawn.
   - The trait gains the getter `word`.
   - The result types of `bit`, `lowHalf`, `highHalf` and `||` narrow to the plain word.
   - A new declaration, `Word[\b\]`, carries the readings and `=`, with a callout.
   - The intro (`:15-33`) gains one sentence: each fixed-size integer type extends the binary word of its width, and the plain word reads a word back as a number of a named type. This is the chapter's own "defined in terms of ... binary words" made literal.
3. **`binary.tex:593`, `:616`, `:638-646`, the static coercion.** Two decisions sit here, split as the third reading asks.
   - **Its range.** Its `where` clause, `-2^(b-1) <= r < 2^b`, disagrees with its own prose, which admits -128 to 255 at `b = 3` (`:641-646`), that is `-2^(2^b - 1) <= r < 2^(2^b)`. The clause writes `b` where the chapter means `2^b` bits. The default reads this as a slip (section 10, item 5).
   - **Its sign.** Under P-174 the coercion is a numeral coercion, and a numeral has no sign, so the clause becomes `v < 2^(2^b)`. A negative constant then reaches a word as a signed integer, which is a word: `(-1: ZZ32)` is a `BinaryWord[\5\]`, and `(-1: ZZ32).word` is its plain word. `w: BinaryWord[\3\] = -1` is refused, as P-174 refuses a negated numeral at a type without `-`. Leaving out the chapter's signed half is a departure from its stated behaviour, and it is the curator's own decision (section 10, item 6). The entry cites no `wrappingNegate()`: the first form does not hold it (the third reading's correction 3).
   - The callouts at `:925`, `:1146` and `:1752` say that the revival leaves out the chapter's operators and coercions over `NaturalNumeral` (P-174). None names this coercion from a static integer, so the entry names it and states that the revival reads it as a numeral coercion. The same holds for `BinaryEndianWord`'s copy (`:797`, `:863`, `:935-940`).
4. **The readings.** New member lines on `Word` for `asZZ8` … `asNN64` and `asZZ`, and descriptions for `signedIndex()` and `unsignedIndex()`, which read "[Description to be supplied.]" (`binary.tex:1497`): the signed or unsigned reading, checked into `ZZ32`.
5. **`IndexInt`.** The chapter uses it 465 times and defines it nowhere. Its machine parameters set `indexIntBitLog = 6` (`binary.tex:3141`), a 64-bit index. The entry states that the revival reads `IndexInt` as `ZZ32` (P-156, P-77), and names the draft constant as a departure.
6. **`opr ||[\nat m\]`** (`binary.tex:606`, `:724`): its static parameter `m` is used nowhere, so the library declares the operator without it (section 8).
7. **The operations trait's name.** `BinaryWord` extends `BasicBinaryWordOperations[\BinaryWord[\b\]\]` (`:590`), `BinaryEndianWord` extends `BasicBinaryWordOperations[\…, b\]` with two arguments (`:794`), and the section declares `BasicBinaryOperations[\T\]` (`:1186-1192`). The first form does not extend it. The rung that adds it names it `BasicBinaryOperations[\T\]`, the declared one, and the entry records the three spellings.
8. **`maxBinaryWordBitLog`.** The entry states the library's bound, 6, how it is written (section 10, item 7) and when it rises. The size-conditions note's part (g) writes the grammar and the size conditions' own entry.

No sentence of `Specification/basic/types-vals-vars.tex` changes: it already lists ℤ8 to ℕ128 and the binary types (`:600-617`).

## 5. How the JVM holds a word

This section follows the representation design and its inventory (`reviews/specified-types-inventory-2026-12-17.md`, sections 2.1, 2.6, changes 1 to 5, and Q-C).

- **A base row that is a family over `b`, for the leaf.** The run-time core computes the row from the size descriptor when the loader stamps `Word[\b\]` (the inventory's change 5). Document 1, section 2.2, already applies the rule to generic value objects at stamping. The team's sketch chose the kind by bit width in the same way (`ProjectFortress/src/com/sun/fortress/compiler/optimization/Unbox.java:46-64`).
- **The leaf takes the row of the unsigned integer of its width (design's own).**
  - `b` from 0 to 3: `B`. 4: the kind chosen for `NN16`, `S` with a mask or `C` (the inventory's change 3). 5: `I`. 6: `J`. 7: `JJ`, with `ZZ128`. Above a cap, boxed everywhere (the inventory's change 4).
  - A leaf below a byte, `b` from 0 to 2, holds its value zero-extended in its byte. Then equality of slots is equality of bit patterns, the specification's rule for words (`Specification/basic/objects.tex:452-473`).
  - A value object of one word is its payload (P-192). So `ZZ64`, `NN64` and `Word[\6\]` share the `J` row, as the library's `__DefaultVector` and the `PrimitiveArray` it holds share one memory (the fourth reading).
- **What each step costs, read from the kinds** (inferred; not measured).
  - `word`, and the reading into the unsigned type of the same width, are the identity on the slot.
  - The signed reading at the same width is the identity at `I` and `J`, and a sign-extending load at `B` and `S`.
  - `lowHalf` on a number or a leaf is `l2i`, `i2s` (or `i2c`) or `i2b`, and `highHalf` adds one shift.
  - `||` is a shift and an or.
  - A reading into a wider type sign- or zero-extends (`i2l`, or `i2l` and a mask).
  - A reading into a narrower type adds one range check before the truncation, the check that `IntegerOverflow` needs (P-73's pattern, the inventory's trap 3).
- **A slot typed by the trait boxes under today's table.** The table boxes every trait type and every `comprises` union (`representation-design/01-table-and-codegen.md:110`, `:115`; the team's `Unbox.java:159-221`, its case 4). So a local, a field or an array element declared `BinaryWord[\6\]` boxes, and so may a trait body run on a number, depending on how the code generator compiles an inherited body (the probe records it, section 7.4). The fourth reading's candidate rule would let a `comprises`-sealed generic trait whose leaves share one kind take that kind. That rule reopens the inventory's Q-C inside P-196's weighing, and section 10, item 4, holds it open.
- **Two types with one layout stay two types** (document 1, section 2.1). `NN32`, `ZZ32` and `Word[\5\]` are all `I`, and the type, not the slot, chooses the operations. A program sees bit patterns, which the specification defines, and never a kind (P-193).
- **Arrays and transactions.**
  - A leaf array takes its kind's store: `ByteStore`, `ShortStore`, `IntStore` or `LongStore` (the inventory's change 1).
  - A `Word[\0\]` array keeps one byte an element, never eight bits to a byte, since tasks may write different elements of one array (`Specification/basic/memory-model.tex:69-75`; the inventory's 2.6 (d)).
  - An array whose element type is the trait boxes under today's table (the point above).
  - The transaction holds a slot widened to a `long` by its kind's rule (`representation-design/03-store-and-semantics.md:117`).
- **Natives (P-58, P-190).**
  - In the row form the leaf has no field that a program can reach. Its operations are primitive bit operations on a payload, bound with `builtinPrimitive` as `ZZ32`'s are, and emitted by the native-binding template (P-191; document 1, section 5) at the size that the loader stamps.
  - A leaf native needs `b`. On the compiled path it comes from the stamped class; under walk, from the closure's environment, which document 3's native base class of rung S4a carries (`03-store-and-semantics.md:380`).
  - Both are the word rung's design, after C1, and the probe builds neither.
- **Walk** holds a leaf as its own value, with a Java `long` for `b` up to 6. Walk's representation is not observable either.
- **Before C1's row shape exists, the leaf can land in the probe's stand-in form** (section 7): a value object over one `NN64` field, which rule 2 makes `J` at every `b`. It is correct and unboxed, but not compact. The later move to the row family changes nothing that a program can observe (P-193), so its tests carry over unchanged.
- **Not in the first form: the numbers' operators written over the word's** (design's own; section 10, item 8).
  - The chapter says the word's `signedLT` and `unsignedLT` are "conveniently used to implement the operator `<`" (`binary.tex:28-29`). The fourth reading reads its wording literally, with `ZZ64`'s `<` written over the inherited `signedLT`.
  - The first form keeps the numbers' natives. Writing them over the words adds a layer of calls with no change of meaning. The bytecode it would emit depends on the native template, not on the link. P-190 asks for neither way.
  - The second answer's proposed test of `<` through `signedLT` is left out of the probe for that reason. The numbers' comparisons are asserted against the word's instead (section 7.2, test 11).

## 6. The curator's two points: the same-width conversions, and faces against deletion

### 6.1 Where each name comes from

- **The Working Draft** names none of `narrow`, `widen`, `signed`, `unsigned`, `big` or `bitsAs…` (its revision callout, `basic-integers.tex:73-76`).
- **The binary chapter** (2009) names the operations on words: the two readings in prose (`binary.tex:556-568`), `lowHalf` and `highHalf` with the halving law (`:571-575`, `:709-720`), the static coercion in (`:638-646`), and `signedIndex()` and `unsignedIndex()` out, which raise (`:1246-1247`, `:1492-1495`). It names no conversion between integer types.
- **The interpreter's library at the team's last commit** has a tower: `ZZ32 extends ZZ64 extends ZZ`, and `NN32 extends NN64 extends ZZ`. It declares `narrow(self): ZZ32` and `widen(self): ZZ64` on `ZZ`, inherited by every integer type and overridden on `ZZ64`, `ZZ32` and `NN64`, beside `signed`, `unsigned` and `big` (`git show a874948ac:Library/FortressLibrary.fsi`, lines 434-540). So the team's `narrow` meant "into the 32-bit type", from anywhere in the tower, not "one step down".
- **The compiler's prelude at the team's last commit** is the flat one. On each fixed width it declares only `asZZ32`, `asNN32` or `asNN64`, `asZZ`, and one `bitsAs…` getter, and none of the five names (`git show a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, lines 146-152, 201-205, 256-260, 313-318). P-161's grounds name it Steele's work of 2011 and 2012.
- **The revival** declared the five names again on the flat types: P-161, and `d980244258` for the prelude's. Each is declared on every type where it applies, so that no call reaches one through a coercion. That is the tower's inheritance written out type by type.

### 6.2 Each name as a face of a word operation

The curator's reading, at 02:17 UTC: Steele's `bitsAs…` is the code of the chapter's words at the integer level, with the word step skipped because the prelude had no words. On that reading the integer names are faces of the word operations, not rivals. Under the fourth reading's form, a number is a word, so a face is a word operation applied to the number itself. Name by name:

- **`bitsAs…` is a face, and a whole one.** `x.bitsAsNN32` is `x.word.asNN32`: the integer's word read with the other sign. The reading fits the face exactly, at every input. It is whole across the family: each of the eight fixed widths has one twin of the other sign, so `bitsAs…` extends to 8 and 16 bits with one getter per type and no ragged end. It is the team's later word (P-26), which P-161 adopted for that reason. **Kept, defined by the word, extended to the four small types.**
- **`signed` and `unsigned` are the same face under the earlier names.** `unsigned(x)` of a `ZZ32` is `x.bitsAsNN32`, and of an `NN32` the identity; `signed` is the reverse. They are whole too, but:
  - they duplicate `bitsAs…` plus an identity;
  - they are the interpreter library's names, which the team's later prelude dropped;
  - the team's text grounds no integer function of these names; the revised sentence that states them is the revival's (P-161). The chapter's "signed" and "unsigned" name the readings of a word (`signedLT`, `unsignedIndex`), not conversions between integers.

  By P-165's rule they go. **Deleted, respelled onto `bitsAs…` or removed where they are the identity.** The way not taken: keep these two and drop `bitsAs…`. It costs fewer respellings (about 40 uses of `bitsAs…` in 9 files against several hundred of the two), but it keeps the earlier names over the team's later ones.
- **`narrow` is a face of `lowHalf` at one width only.** Today's `narrow` of a `ZZ64` is exactly `y.lowHalf.asZZ32`. As a family it fails three ways:
  - its team meaning was "into 32 bits" (6.1), which cannot extend down: `narrow` of a `ZZ8` would widen;
  - its one-step meaning extends down only by changing `narrow` of a `ZZ32` from the identity. The revival's sentence states that identity (`basic-integers.tex:65-70`), and a library caller relies on it: `RangeInternals.fss:1346`, which, by reading, would then wrap a range's size above 32767 silently;
  - it is ragged at both ends, with no `narrow` on `ZZ8`, `NN8` or `ZZ` (P-161).

  Neither the Working Draft nor the later prelude has it. **Not supported; deleted, as the judgement says.**
- **`widen` is a face of nothing in the chapter.** A word is signless, and the chapter gives it no widening; a wider word is made only by `||`, with a given high half. The chapter's static coercion takes a static integer into a word of the same size, not a word into a wider one. What `widen` does, keep the value in a wider type, is P-74's implicit coercion and the `as…` getter. **Not supported; deleted.**
- **`big`** is the coercion into `ZZ` and the getter `asZZ` under a third name, from the interpreter's library. **Deleted (design's own, beyond the judgement, by the same argument as `widen`).**

### 6.3 What the team's text and his decisions support

The faces reading holds for `bitsAs…`, and for `narrow` at 64 to 32 bits. The design takes it where it holds. Every bit conversion is defined by a word operation, and the integer level keeps exactly the face that the team's later text names and that is whole across the family, `bitsAs…`. The other integer names fail as faces kept across 8 to 64 bits:

- `narrow` cannot be whole, and it changes meaning at 32 bits;
- `widen` and `big` have no word operation behind them;
- `signed` and `unsigned` duplicate `bitsAs…` under names that the team's later prelude dropped.

That rests on: the later prelude (P-26) and P-161's adoption of its names; P-165's rule; P-74; the judgement's "nowhere, rely on the low half"; his consistency rule of 01:48 and 01:59; and his "the named ... size is the checked thing" of 01:48. So the same-width conversions **become readings through the word in their definition, and keep one name, `bitsAs…`**; `narrow`, `widen`, `signed`, `unsigned` and `big` go, at his yes.

He may want a short name for the low bits all the same. The one consistent form is a one-step `narrow` of the same sign, defined as `x.lowHalf` read by the half-width type, and declared on `ZZ16`, `NN16`, `ZZ32`, `NN32`, `ZZ64` and `NN64` and nowhere else. Its cost: the specification's sentence and P-72's statement at 32 bits change, and every caller of `narrow` on a 32-bit value changes meaning silently, `RangeInternals.fss:1346` among them.

## 7. The probe

### 7.1 What it builds

It works on a scratch worktree at main's code with `size-conditions.patch` applied, as the reset check-in's step 9 says. The patch applies to `059a990bb5` (its report, "How to resume"). `git diff 059a990bb5 aa688f3214 -- ProjectFortress Library Specification` is empty, so main's code is that commit's. The tree is built as the report says. The probe makes a patch that it does not land (`fortress-repo`'s committing part, "a probe").

- **In `Library/FortressLibrary.fsi` and `.fss`:** the trait and the leaf of section 3.1.
  - The leaf in its stand-in form, `value object Word[\nat b\](hidden payload: NN64)`, holds the unsigned reading of its bits in one field, for `b` up to 6.
  - The leaf's members are written in Fortress over the field, with `b` read as a value, a `ZZ32` (P-40), for the masks and the halving.
  - Masks are formed at the half width, at most 2^32 - 1, with shifts; never the full-width modulus `2^(2^b)`. At `b = 6` that modulus is 2^64, which no integer type holds, and P-73 makes the raw arithmetic raise. A size read as a value is a `ZZ32`, so no body computes `2^(2^b)` (the third reading's correction 4, which the fourth keeps).
  - The trait's members have bodies through `self.word`.
  - The numeral coercion on the trait, with its `where` clause, parses with the patch's bracketed exponent.
  - The conditions `b <= 6`, `b > 0` and `b < 6` are written, and the patch checks them.
- **The numbers.** `BinaryWord[\5\]` or `BinaryWord[\6\]` in the `extends` clause, and `getter word()`, on `ZZ32`, `ZZ64` and `NN64` (`FortressLibrary`) and on `NN32` (`FortressBuiltin`).
- **No deletion.** `narrow`, `widen` and the rest stay, so that the tests can compare the view with them.
- **Not built:** no Java beyond the patch's, no table change, no natives, no small types (they are batch 42's rung) and no timing.

### 7.2 What its tests assert

It writes a walk test, `ProjectFortress/tests/BinaryWordLinkWalk.fss`, and its compiled twin, `ProjectFortress/one_library_tests/OneLibraryRunBinaryWordLink.fss` (keys `link`, `run`, `run_out_contains=PASS`). Each value is asserted inside the program, with typed locals as operands so that nothing folds. `(e: T)` below is such a local.

1. **Round trips.** `x.word.asZZ32 = x` for the `ZZ32` values -2147483648, -1, 0, 1 and 2147483647. `n.word.asNN32 = n` for the `NN32` values 0 and 4294967295. The same at `ZZ64` (its minimum, -1 and its maximum) and at `NN64` (0 and 18446744073709551615).
2. **The other reading equals today's `bitsAs…`.**
   - `(-1: ZZ32).word.asNN32` is 4294967295, as `bitsAsNN32` of the same value is.
   - `(2147483648: NN32).word.asZZ32 = -2147483648`.
   - `(-1: ZZ64).word.asNN64 = 18446744073709551615`.
   - `(9223372036854775808: NN64).word.asZZ64` is `ZZ64`'s minimum.
   - Each is also checked against today's `bitsAs…` getter.
3. **One word, two disciplines, and no `=` by bits between the numbers.** `(-1: ZZ32).word = (4294967295: NN32).word` is `true`, and `(-1: ZZ32).word = (1: ZZ32).word` is `false`. `(-1: ZZ64) = (18446744073709551615: NN64)` is `false` (P-165).
4. **A number is a word.**
   - `low(w: BinaryWord[\6\]): Word[\5\] = w.lowHalf` answers equal leaves for the `ZZ64` -1, the `NN64` 18446744073709551615 and a `Word[\6\]` of all ones.
   - Overloads of a test function on `ZZ64`, `NN64` and `Word[\6\]`, beside one on `BinaryWord[\6\]`, run each leaf's own declaration.
   - Overloads on `Word[\5\]` and on `Word[\6\]` tell the widths apart.
5. **The halving law and the bit properties** (`binary.tex:571-575`, `:716-720`, `:733-737`), on `v = (81985529216486895: NN64)` itself, the bits 0123456789ABCDEF:
   - `v.highHalf.asNN64 = 19088743`, and `v.lowHalf.asNN64 = 2309737967`.
   - `v.asZZ = v.highHalf.asNN64.asZZ 4294967296 + v.lowHalf.asNN64.asZZ`.
   - `v.lowHalf.lowHalf` and `v.lowHalf.highHalf`, read unsigned, are `52719` and `35243`; one level further, `239` and `205`; one more, `15` and `14`.
   - For each `m` in `0#32`, `v.lowHalf.bit(m) = v.bit(m)` and `v.highHalf.bit(m) = v.bit(m + 32)`.
   - `v.bit(64)` and `v.bit(-1)` are the zero bit.
   - `(v.highHalf || v.lowHalf) = v.word`.
6. **P-72's values through the view.**
   - For the `ZZ64` values 4294967301, 2147483648, -2147483649 and -1, `y.lowHalf.asZZ32 = narrow(y)`: 5, -2147483648, 2147483647 and -1.
   - For the `NN64` values 18446744073709551615, 9223372036854775808 and 4294967296, `n.lowHalf.asNN32 = narrow(n)`: 4294967295, 0 and 0.
   - The team's `UnsignedTest.fss:104-106` asserts through the view: `x.asNN64.lowHalf.asNN32 = x` for `x` 4, `DOTMINUS 1` and `1 LSHIFT 31`.
7. **The byte path, standing in for the small types.**
   - `(-56: ZZ32).lowHalf.lowHalf.asNN32 = 200`, and `.asZZ32 = -56`.
   - `(200: ZZ32).lowHalf.lowHalf.asZZ32 = -56`.
   - `(-56: ZZ64).lowHalf.lowHalf.lowHalf.asZZ64 = -56`, and `.asNN64 = 200`.
8. **The readings check, and one name on the two layers.**
   - `(-1: ZZ64).word.asNN32` and `(4294967296: ZZ64).word.asZZ32` raise `IntegerOverflow`; each is caught and asserted.
   - `(-1: ZZ64).word.asZZ32 = -1`.
   - `(2147483648: NN32).word.asZZ64 = -2147483648`, while `(2147483648: NN32).asZZ64 = 2147483648`, P-161's value getter.
9. **The chapter's out-direction, on the numbers directly.**
   - `(-1: ZZ64).signedIndex() = -1`, and its `unsignedIndex()` raises.
   - `(2147483648: NN32).signedIndex() = -2147483648`, and its `unsignedIndex()` raises.
   - `(7: ZZ64).unsignedIndex() = 7`.
10. **The numeral coercion.**
    - `w: BinaryWord[\3\] = 255` gives `w.word.asNN32 = 255` and `w.word.asZZ32 = -1`.
    - `w0: BinaryWord[\0\] = 1` gives `w0.word.asNN32 = 1` and `w0.word.asZZ32 = -1`.
11. **The comparisons agree with the integers', on the numbers directly.** `(-1: ZZ32).signedLT(0: ZZ32)` is `true` and `unsignedLT` is `false`, as `-1 < 0` in `ZZ32` and `4294967295 < 0` in `NN32`.

### 7.3 The size conditions, on the patch it starts from

The size-conditions note's section 7 asks five questions of the link probe, brought in line here. The patch decides each size condition where its sizes are numerals, on both paths. That probe answered the five questions on a stand-in `Word` object of its own (its report, "The design's section 7 questions"). The link probe asserts the same outcomes on the trait and on the numbers: each refusal as a test with the patch's message, each acceptance as a run that passes. It records where a path departs from the patch's rule, and files a row for each departure (P-180).

1. **Walk makes a `Word[\0\]`** without forming `lowHalf`'s `Word[\0-1\]` (the patch's part (e)). It also makes each number with its inherited members at the number's own width: `ZZ32`'s halves at `Word[\4\]`. On the base code walk stops: 'Negative nats are unNATural: -1'.
2. **On the compiled path,** stamping `Word[\0\]` runs. The loader refuses a class at -1 where it makes one (R-675's fix in the patch). The probe records the classes of the numbers with their inherited members.
3. **`w0.lowHalf` at `w0: Word[\0\]` is refused by its condition** on both paths: '... its where clause requires 0 > 0.'
4. **`where { v < 2^(2^b) }` and `b <= 6` parse** (the patch's part (f)).
5. **`w: BinaryWord[\3\] = 256` is refused on both paths.** The coercion is now declared on a generic trait; the patch's tests declared theirs on an object.

Two more cases that the patch's tests did not reach (its report, "Not built"):

6. **An inherited member's condition at a subtype's instance** (the size-conditions note, part (b) 2). `x || y` on two `ZZ64` is refused by `b < 6`. `x || y` on two `ZZ32` is accepted and gives a `Word[\6\]`.
7. **A functional method's condition:** `||` is one.

And `BinaryWord[\7\]` and `Word[\7\]` are each refused where used: 'does not meet the where clause of ...: 7 <= 6'.

### 7.4 Its other questions, each with what follows from the answer

1. **Size arithmetic in member types that a non-generic object inherits.** `ZZ64`'s `lowHalf(): Word[\6-1\]` is computed at the instantiation that `ZZ64` extends (P-55; R-1337, walk's half fixed by `8ef1a94401` and open for a test). No inference meets it, so R-767 does not apply. If a path fails, the probe files a row, and the link waits for its fix.
2. **A value object that extends an instantiation of a generic trait at a size,** `ZZ64 extends BinaryWord[\6\]` beside `NN64`. The probe records walk's checks at load and the checker's exclusion rule (P-43).
3. **`comprises` on a generic trait over `nat b`.** How the component lists the leaves of each width under the api's `comprises { ... }`, and whether the checker's coverage (P-60, P-147) and walk accept it. If questions 2 and 3 show that the trait form cannot be written, the first form's value object returns as the fallback (section 10, item 4).
4. **The leaf at sizes.** Its class is stamped per `b` on the compiled path. `SEQV` and `=` work by the field. Dispatch tells `Word[\5\]` from `Word[\6\]`, and tells `ZZ64`, `NN64` and `Word[\6\]` apart under `BinaryWord[\6\]` (section 7.2, test 4).
5. **Walk's load and the checker, with the trait's `||`** beside `String`'s `opr ||(self, b: Number)` (`FortressLibrary.fsi:2655`), and with the leaf's `=` (P-160's Meet Rule; walk's checks at load).
6. **The slot typed by the trait, and inherited bodies.** What the code generator emits for a local, a field and an array element typed `BinaryWord[\6\]`, and for a call of a number's inherited member: boxed or not. The probe reads it from the bytecode, without timing, and records it for P-196's weighing (section 10, item 4).
7. **The leaf's name.** Programs declare their own `Word`: the patch's gated tests, `ProjectFortress/compiler_tests/GenericTraitExcludesKindEnv.fss:8` and `ProjectFortress/tests/XXXConditionalExtensionTypeTestWalk.fss:9`. Does a component's own declaration shadow the library's `Word` on both paths? If not, the leaf's name is a question for him: the reading names the leaf `Word`.
8. **A numeral at a place typed `Word[\b\]`,** through the same coercion declared on the leaf (section 3.1).
9. **The count stage of `FortressLibrary` stays at 0** with the trait, the leaf and the four numbers that extend it (`compiler.md`, "The checker's time").
10. **Whether the api can hide the stand-in's constructor.** If it cannot, a program can make `Word[\3\](300)`. The probe notes that as the stand-in's leak, which the row form does not have.

### 7.5 What it runs, and where it commits

It runs, through the harness, on walk and on the one library compiled:

- its two tests and its refusal tests;
- the count stage;
- unchanged, to show that nothing else moved: `UnsignedTest`, `IntConversionsRungW`, `IntSemanticsRungI`, and the patch's gated tests (`tests/SizeCondition*`, `compiler_tests/SizeCondition*`, `XXXSizeCondition*`, `SizeLoaderConditionCompiled` and `NatArithBeyondRun`).

It runs no suite, since it lands nothing, and takes no timing. It commits its patch, a diff over the tree with `size-conditions.patch` applied, with its programs and its report, in the folder its brief names. This design suggests `explorations/compile-ladder/plan-43/probes/binary-word-link/`, beside the probe whose patch it starts from. Its size, by estimate: about 150 lines of library (the trait, the leaf, four `extends` entries and four `word` getters) and 250 lines of tests, one worker.

## 8. Points the team's text leaves open, with the choice made

The fourth reading's form is the reading's, not this design's: the trait, the numbers that extend it, the plain leaf, the readings and `=` on the leaf, and `word`. Its open points are in section 10. Each point below is **the design's own**, for the curator's yes, with the way not taken.

1. **The trait's structure has bodies through `self.word`,** so a number declares only `word`. Not taken: each number declaring each member, which is the flat raggedness again.
2. **`bit` answers the plain leaf,** as the halves and `||` do in the reading. Not taken: `BinaryWord[\0\]`, the chapter's `Bit`, which at size 0 holds only the leaf anyway.
3. **The numeral coercion is declared on the trait,** where the chapter declares its static coercion. Not taken: the leaf only, so that `w: BinaryWord[\3\] = 255` would be refused.
4. **`signedIndex()` and `unsignedIndex()` sit on the trait,** the chapter's place through its operations trait, so the numbers inherit them. Not taken: the leaf only.
5. **The bound on `b` is restated on the leaf.**
6. **`IndexInt` is `ZZ32`** (P-156, P-77). Not taken: `ZZ64`, by the chapter's draft constant `indexIntBitLog = 6` (`binary.tex:3141`), which the revival's ranges over `ZZ32` do not follow.
7. **`ZZ` has no word,** by both readings too. Not taken: a word of a chosen width from `ZZ` (`z.word[\6\]`), which would give `ZZ` a low-bits way out that P-161 withheld. The specification's `lowBits` is its place.
8. **`opr ||` is declared without the unused static parameter `m`.**
9. **`bitsAs…` is kept as a face, defined by the word and extended to 8 and 16 bits; `signed`, `unsigned` and `big` are deleted beside `narrow` and `widen`** (section 6), at his yes. Not taken: deleting `bitsAs…` too, or keeping `signed` and `unsigned` in its place.
10. **`RR64`'s `narrow` becomes `asRR32`, a rounding,** by P-165's pattern, since "deleted on every type" reaches it. Not taken: keeping it as the one `narrow`, a rounding among no low-bits names.
11. **The prelude loses the revival's four names too,** at his yes, by P-178's exception to P-37 (section 3.2). Not taken: leaving them until the switch-over deletes the prelude.
12. **No number's operator is written over the word's in the first form** (section 5).
13. **The leaf's row is that of the unsigned integer of its width,** and a sub-byte leaf sits zero-extended in its byte (section 5).
14. **`word` is a dotted getter,** as are the inherited members (section 3.2).

## 9. The order of the work

- **Now**, the reset check-in's step 9: the probe (section 7), starting from the size-conditions patch, beside batch 42's run. It enters no merge.
- **Batch 42**, at his words:
  - **The size conditions' Step 1 is one rung.** His 04:59 words: "let the preparatory work be done here". It applies the size-conditions patch. The word rung needs it. Without its part (e), walk cannot make a `Word[\0\]`, and without its fix walk stops at load on a trait's size condition (the size-conditions probe's report, "Defects found").
  - **The 8- and 16-bit types are one rung** (his 05:14 "fuck yes!"). They are declared as `NN32` is, with the checked getters, the exact coercions, `bitsAs…` and numerals. They do not depend on the words (P-196).
- **The next climb batch, or a later run of batch 42** if the planner's update and the Fable read of the final plan split batch 42 into runs. His 04:59 words: "we'll shove it in"; his 05:03 words: restating the numbers on the words "was just preparation for the next batch after 42".
  - One rung lands the trait and the leaf, the eight fixed-width types extending their words with `word`, the nine readings, `bitsAs…` defined by the word, and the specification's text of section 4.
  - The small types have landed by then, in batch 42. So this rung links all eight types at once, and the first form's separate 8- and 16-bit rung goes.
  - At his yes to section 10, item 1, the same rung deletes `narrow` and `widen` on every type with their callers respelled, so that no caller is left without a low-bits form. A sibling rung, which needs no word, respells `signed`, `unsigned` and `big` onto `bitsAs…` and `asZZ` and deletes them.
- **After C1's row shape:** the leaf moves from the stand-in field to its row family, with its natives through the template (section 5), and its tests unchanged. The slot typed by the trait follows P-196's weighing (section 10, item 4).
- **Later, each its own rung:**
  - the chapter's `BasicBinaryOperations` on words, `wrappingNegate()` among them;
  - `Bit` and `Byte`, with P-197's aliases;
  - the 128-bit types, with `BinaryWord[\7\]`;
  - `RR64`'s and `RR32`'s `rawBits` as words, if he wants the floats on the same view. They answer `ZZ64` and `ZZ32` today (`Library/FortressLibrary.fsi:315`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:58`);
  - the numbers' operators over the words, if section 10, item 8, says so.

## 10. Decisions not taken (for the curator)

Each item gives its options and the reading's default, and marks each option that a POSITIONS entry rules out as it stands. The text above writes each default and decides none.

1. **`narrow`, `widen`, `signed`, `unsigned` and `big`: the faces question** (section 6; his words of 01:48 and 01:59).
   - (a) The default of the second, third and fourth readings: keep `bitsAs…` as the face of the word's other reading, extended to 8 and 16 bits, and delete the five names. *Ruled out by P-161 as it stands* ("today's names as the low-bits forms"), and it retires P-72. So it amends both, as the second judgement says.
   - (b) Delete `bitsAs…` too, leaving one spelling, `x.word.as…`. *Ruled out by P-161 as it stands* (the four fixed widths' `bitsAs…` getters), beside (a)'s amendments.
   - (c) Keep `signed` and `unsigned` in place of `bitsAs…`. *Ruled out by P-161 as it stands*, for its `bitsAs…`.
   - (d) Keep a one-step `narrow` as the face of `lowHalf` on six types (section 6.3), the nearest form of his "whole numeric family" way of 01:48. *P-72 as it stands*, "keeps the low 32 bits", holds at 64 to 32 bits and changes at 32 to 16. P-161's spelled-out `narrow` of a 32-bit type, the identity by the revised specification (`basic-integers.tex:65-70`), changes too, silently for `RangeInternals.fss:1346`.
   - With any of them: `RR64`'s `asRR32` rounds under an `as…` name, by P-165's pattern for `asRR64`. That departs from his "the named ... size is the checked thing" read strictly (the third reading's point (d)).
2. **The readings and `=`: on the plain leaf or on the trait.**
   - (a) On the leaf: the fourth reading's default.
   - (b) On the trait, "bits are bits". For the readings: not ruled out, but the numbers' own getters under P-161's names would shadow the trait's, so one name would mean two things, chosen by the dynamic type. For `=`: *ruled out by P-165 as it stands*, since a `ZZ64` and an `NN64` would compare `true` at equal bits with no coercion between them.
3. **The name of the getter to the plain leaf: `word` or `bits`.**
   - (a) `word`: the fourth reading's default, the normal form that forgets the discipline.
   - (b) `bits`: the first form's name.
   - No entry rules out either. Both readings leave out an `as…` name such as `asBinaryWord`, since `as…` names a value conversion and this is none (the third reading's correction 1).
4. **The boxing of a slot typed by the trait.** This is P-196's weighing, and the inventory's Q-C reopened. The fourth reading gives no default; it puts the choice there.
   - (a) The candidate rule: a `comprises`-sealed generic trait whose leaves share one kind takes that kind, so `BinaryWord[\6\]` takes the `J` row. The rule names no library type, so P-190 does not rule it out (the inventory's ground for Q-C's (b)).
   - (b) The trait boxed, as today's table boxes every trait type and `comprises` union (`01-table-and-codegen.md:110`, `:115`).
   - (c) The fallback: the first form's value object `BinaryWord[\b\]`, the pattern held by `word` alone. It applies if the probe finds that the checker cannot write the trait form (section 7.4, questions 2 and 3), or if P-196's weighing finds the box too dear.
   - P-196 rules none out: it decides that the weighing comes first.
5. **The static coercion's range.** (a) The prose's `2^(2^b)`, reading the clause's `2^b` as a slip: the default, which the third reading calls near-certain. (b) A conflict of sources, to explore. No entry rules out either.
6. **The static coercion's signed half.**
   - (a) Left out: the coercion is a numeral coercion, `v < 2^(2^b)`, and a negative constant reaches a word as a signed integer. This is the first form's default, kept by both readings as a departure from the chapter's stated behaviour that needs his explicit yes.
   - (b) Kept by a coercion from a signed static integer, as the chapter's `coerce[\int r\](x: IntegerStatic[\r\])`. P-40 admits `int` parameters, but no `IntegerStatic` type exists. *Ruled out by P-174 as it stands*: "A numeral has no sign: at a program's type `-3` is the type's own prefix `-` applied to the coercion's result for `3`".
   - (c) Kept by a prefix `-` on the plain leaf, which P-174's rule then reaches. The chapter declares no `-` on words.
7. **The bound on `b`.**
   - (a) Its numeral, `b <= 6` and `b < 6`: the size-conditions note's decision 4 default, which its patch writes.
   - (b) The chapter's name, `maxBinaryWordBitLog`, with the library's value 6: the third reading's correction 5, so that the rise to 7 is one constant. It needs a static constant of kind `nat`, which no text defines (the size-conditions note, part (f)).
   - No entry rules out either.
8. **The numbers' operators over the word's.**
   - (a) Not in the first form: the design's own default (section 5).
   - (b) Written over the inherited word operations. This is the chapter's "conveniently used to implement" as the fourth reading reads it, with the numbers "defined by libraries coded entirely in Fortress" (`binary.tex:33-34`), and his principle candidate of 02:4x on building from the bits up (`explorations/coordinator/HELD.md`, the principle candidates).
   - P-190 rules out neither, since a native stays for primitive arithmetic (P-58).

The first form's items "the word as a value object" and "the readings' form" are now items 4 and 2. Its "probe's launch" is settled: the reset check-in's step 9 launches the probe, at his words of 01:52 ("it should probably be built now") and his go of 01:3x.

## Sources

- **His words:** the session's transcript, `fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl`, 2026-12-18, 01:20 to 05:30 UTC: his messages, and his one message sent while a turn ran (`queued_command`, 02:34:31).
- **The judgements and readings:** `explorations/reviews/small-integer-conversions-2026-12-18.md`, and beside it `evidence/fable5-second-answer.md` (sections 1 and 2), `evidence/fable5-third-answer.md` (sections 2 and 3) and `evidence/fable5-fourth-answer.md`.
- **The size conditions:** `explorations/reviews/size-conditions-design-2026-12-18.md` (sections 3.1, 6, 7 and 8), and `explorations/compile-ladder/plan-43/probes/size-conditions/REPORT.md` with `size-conditions.patch`.
- **The record:**
  - The curator's decisions, in `explorations/coordinator/POSITIONS.md` at `aa688f3214`: P-26, P-40, P-41, P-43, P-55, P-60, P-66, P-72, P-73, P-74, P-84, P-147, P-151, P-156, P-161, P-165, P-173, P-174, P-176, P-178, P-180, P-190, P-191, P-192, P-193, P-196, P-197, P-198.
  - Ledger rows: R-18, R-675, R-767, R-859, R-1337.
  - `explorations/coordinator/PLAN.md` ("Work that can start now", the binary words); the reset check-in's steps 5 and 9; `explorations/coordinator/HELD.md` (the principle candidate of 02:4x).
  - `explorations/coordinator/process-engineering/week-review-2026-12-18/w6.md`, findings A1, B3 and B5.
- **The specification:**
  - `Specification/advanced-lib/binary.tex:12-41`, `:540-575`, `:586-646`, `:705-737`, `:794-940`, `:1186-1252`, `:1490-1497`, `:3136-3142`;
  - `Specification/basic-lib/basic-integers.tex:16-98`, `:888-898`;
  - `Specification/basic/types-vals-vars.tex:589-617`; `Specification/basic/objects.tex:452-473`; `Specification/basic/memory-model.tex:69-75`; `Specification/basic/expressions/constant.tex:158-164`.
- **The team's last commit:** `git show a874948ac:Library/FortressLibrary.fsi` (the tower and its five names) and `git show a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (the flat prelude's `as…` and `bitsAs…`, and none of the five).
- **The library:**
  - `Library/FortressLibrary.fsi:294`, `:388`, `:399`, `:518-576`, `:579-646`, `:649-717`, `:720`, `:779`, `:1784-1786`, `:1905-1907`, `:2655`;
  - `Library/FortressLibrary.fss:854-871`, `:959-964`, `:2818-2824`, `:2856-2867`;
  - `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:123-130`, `:176-181`;
  - `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:206-207`, `:269-270`, `:328-329`, `:386-387`;
  - the call sites of section 3.3.
- **The representation:**
  - `explorations/representation-design/01-table-and-codegen.md`, sections 2.1 to 2.5 and 5, and `:110`, `:115`;
  - `03-store-and-semantics.md:117`, `:380`;
  - `explorations/reviews/specified-types-inventory-2026-12-17.md`, sections 2.1, 2.6, 3 and 5 (Q-C);
  - `explorations/reviews/value-types-overview-2026-12-17.md`, sections 2.8 and 6;
  - `ProjectFortress/src/com/sun/fortress/compiler/optimization/Unbox.java:20-64`, `:159-221`.
- **Counts:** `git ls-files -- '*.fss' '*.fsi'`, with `Library/incomplete/` left out, then `grep -n -E '\b(narrow|widen)\b'`, with `narrowToRange` left out: 627 lines, 125 files. And `git diff 059a990bb5 aa688f3214 -- ProjectFortress Library Specification`: empty.
