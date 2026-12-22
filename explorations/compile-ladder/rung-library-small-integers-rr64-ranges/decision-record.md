# Decision record: the 8- and 16-bit integer types into RR64, the checked shift, the averages, the bounds, and the four types in the library chapters (climb batch 42d, rung I2)

The revision of the specification that rung I2 makes, in the revision form: each changed passage, its original and new text, the reason, and the way back. The library change it describes is on the same branch (`Library/FortressLibrary.fsi`, `.fss`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, `.fss`), and the rung's `REPORT.md` beside this file gives the tests and runs.

## 1. The decisions followed

- P-74, as read anew by the research of 2026-12-20 under the curator's rule of about 10:0x UTC that day (`explorations/reviews/items-21-281-2026-12-20.md`, section 6; its Fable read, `explorations/reviews/items-research-fable-read-2026-12-20.md`, section 3.3): into a float, an exact conversion is a coercion into `RR64`, declared where it leaves the promotion below one narrowest type, and no integer type coerces into `RR32`; `ZZ8`, `ZZ16`, `NN8` and `NN16` coerce into `RR64`; `NN32` into `RR64` only when written. P-75 is withdrawn.
- Review-queue items 663 (its carry), 664, 665 and 666, as the prelude harvest of 2026-12-20 settled them (`explorations/reviews/harvest-items-2026-12-20.md`, sections 3 to 6 and 12), under P-37: the checked shift `<<<` at the nine integer types, the averages as one body in `Integral`, the sixteen constants at the eight fixed widths, and `MINNUMMAX` and `MINMAXNUM` on `RR64` and `RR32`. The declines of item 663 (`<<` and `>>`) and item 667 wait for the curator and are built nowhere.
- Fork X36 of `explorations/coordinator/CLIMB-BATCH-42.md`: the glyph `<<<` kept, the operators appendix told that it is the checked shift on the integer types.
- P-196 and the four types' sentences routed from rung I (run 3's `RECORD.md`, I.worker.3; `explorations/compile-ladder/rung-library-small-integer-types/REPORT.md`, section 11).

## 2. The passages

### 2.1 The coercion into RR64 (`Specification/basic/conversions-coercions.tex`, section "Principles of Coercion")

Original (the revival's text before this rung, `:64-68`): "Fortress supports the automatic conversion of values of type ℤ32, and of integer numerals, to the floating-point type ℝ64 (…); a value of any other integer type is converted to ℝ64 explicitly (\secref{basic-rationals})." The Working Draft's own sentence, `Specification-1.0-frozen/basic/conversions-coercions.tex:64-66`, is quoted in the Appendix I entry: "Fortress supports the automatic conversion of integer values to floating-point values".

New: the sentence names ℤ32, ℤ16, ℤ8, ℕ16 and ℕ8, and adds that no value of an integer type converts to ℝ32 automatically. The box `revival-int-float` (`:81-82` before) replaces "The conversion from ℕ32, though exact, stays explicit, since that decision names only ℤ32 and the numerals" with the decision read anew on 20 December 2026, the four types' coercion, and the reason for ℕ32 by the promotion: with that coercion a ℤ32 and an ℕ32 would both reach ℤ64 and ℝ64, neither of which converts into the other, so a call over the two would have no narrowest type (`\secref{resolving-coercion}`, `\secref{static-arg-inference}`).

Reason: the research's section 6 and its Fable read's section 3.3: the four `RR64` edges are exact, and its probe Pc, graph A, shows no tie at any pair on either path; an `RR32` edge would make `SQRT z16` single precision (the `RR32` declaration is the more specific by coercion), and neither team library declares an integer type below `RR32`.

Way back: delete the four `coerce` lines from `RR64` and the eight `=` lines (`RR64`'s four, the four types' at `RR64`), and restore the sentence and the box; the `SmallIntegerTypes` cases that assert the `RR64` results then fail, and the record's P-74 would have to be read back.

### 2.2 The number types and their coercions (`Specification/basic-lib/numbers.tex`, section "Rational Numbers")

Original (`:27-29`, `:41`, `:43`, `:47`): the chapter's number types name five integer types; ℚ coerces from those five; ℝ64 "coerces from ℝ32, from ℤ32, and from both numeral types"; "Each of the five integer types coerces from NaturalNumeral too."

New: the nine integer types; ℚ from the nine; ℝ64 from ℝ32, from ℤ32, ℤ16, ℤ8, ℕ16 and ℕ8, and from both numeral types; "Each of the nine integer types". A box `revival-small-integers` after the paragraph says the passage named five and that the four coerce from `NaturalNumeral`, into ℚ and into ℝ64, and none into ℝ32. `:45` (ℝ32 coerces from both numeral types) and `:58-62` (the explicit conversions into ℝ64 from ℤ, ℤ64, ℕ64, ℕ32 and ℚ) stay true and unchanged.

Reason: the library as it stands (`Library/FortressLibrary.fsi`, `RR64`'s coercions; `QQ`'s coercions from the four, rung I's; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, each of the four's numeral coercion).

Way back: as 2.1 for `RR64`'s line; the four types' other lines follow P-196, which no rung reverses.

### 2.3 The integer types (`Specification/basic-lib/basic-integers.tex`, section "Integers")

Original (the revival's, `:19-31`, `:39-49`, `:59`, `:65-71`, `:78-80` before): "four integer types of fixed size. The five integer types are these:" and a list of five; the getters `asZZ32` … `asZZ` "of each of the five"; the four `bitsAs…` getters; `big` "a value of any integer type"; "Each of the five methods is declared on every integer type to which it applies"; `LSHIFT` and `RSHIFT` "of any of the five types".

New: eight fixed-size types and nine integer types, with ℤ16, ℤ8, ℕ16 and ℕ8 in the list and each wider type's coercions from them, as `FortressLibrary.fsi` and `FortressBuiltin.fsi` declare them (ℤ16 from ℤ8 and ℕ8; ℕ16 from ℕ8; ℤ32 and ℤ64 from all four; ℕ32 and ℕ64 from ℕ8 and ℕ16; ℤ from all four); a sentence that ℤ32 and the four coerce into ℝ64 and none into ℝ32; the getters `asZZ8`, `asZZ16`, `asNN8`, `asNN16` of each of the nine; `bitsAsNN8`, `bitsAsNN16`, `bitsAsZZ8` and `bitsAsZZ16`; `big` of ℤ or of a type of 32 or 64 bits; the five low-bits methods declared on the types of 32 and 64 bits and ℤ, and on none of 8 or 16 bits; the shifts on the nine. A box `revival-small-integers` after the coercions' paragraph.

Reason: rung I's report, section 11, which listed each of these sentences with the words that make it true, and its decisions 5 and 6 (the four declare `asRR64` and no low-bits method, review-queue item 677 open). `:64` ("each keeping the bits as the getters bitsAsNN32, bitsAsNN64, bitsAsZZ32 and bitsAsZZ64 do") speaks of `signed` and `unsigned`, which the four do not declare, so it stays true and is unchanged.

Way back: none needed while P-196 stands; were item 677 answered with the low-bits methods on the four, the methods' sentence would name them.

### 2.4 The checked shift, the averages and the constants (`basic-integers.tex`, after the entry of `shift`)

Original: none; no chapter of the Working Draft names them.

New: an entry of `opr <<<(self, k: AnyIntegral): ZZ`: ⌊x·2^k⌋ at the type of x, a count of any integer type read by its value, `shift` on ℤ, `IntegerOverflow` where the value leaves a fixed-size type, a negative count to the right, parentheses beside a comparison since the glyph parses as a less-than operator; an entry of `floorAverage` and `ceilingAverage`: ⌊(x+y)/2⌋ and ⌈(x+y)/2⌉ at every integer type with no `IntegerOverflow`; a sentence on the sixteen constants `ZZ8_MIN` … `NN64_MAX`; a box `revival-checked-shift`. The averages' entry says that a call over two integer types answers at the type into which both arguments coerce.

Reason: the harvest's sections 3.5 to 3.8, 4.4 to 4.7 and 6.4 to 6.7: each design is the team's later word (the compiler's prelude, 2012), nothing in the one library competes, and P-202 asks each at every width. The library: `Integral`'s abstract `<<<` and its two averages (`Library/FortressLibrary.fsi`, trait `Integral`), each type's two `<<<` declarations and its own two averages (P-47's device, with which a mixed call answers at the promoted type, P-74), and the constants after the double-struck aliases.

Way back: delete the declarations of `<<<` (19 api lines and their bodies), the four helpers `byteShift`, `shortShift`, `unsignedByteShift`, `unsignedShortShift` and `SmallIntegers.shift`, the two averages and the sixteen constants, and the three entries; `AverageTest` then no longer runs on the one library.

### 2.5 The operators appendix (`Specification/appendices/operators.tex`, section "Plain Comparison Operators")

Original, unchanged rows (`Specification-1.0-frozen/appendices/operators.tex:476`, `:518`): VERY MUCH LESS-THAN, ⋘, `<<<`, among the less-than operators that chain; VERY MUCH GREATER-THAN, ⋙, `>>>`, among the greater-than operators.

New: a box `revival-checked-shift` after the less-than table: on the integer types the library declares ⋘ as the checked shift, answering an integer; it still parses as a less-than operator, so a checked shift beside a comparison is parenthesized; ⋙ has no declaration.

Reason: fork X36 and the harvest's Fable read (F2, F3): the revised text must not contradict the library that it typesets; the parser's chain sets hold the glyph (`parser_util/precedence_resolver/Operators.java`), so the rows stay.

Way back: the fork's other way, the checked shift under the name `shift` at the eight fixed widths, the glyph left with the prelude and the team's 52 lines respelled; then the box goes.

### 2.6 The factory's box (`Specification/appendices/future.tex`, the box on overloading with different static parameters)

Original (the revival's): a `Vector` "where the argument is one of the eight number types …, and a plain array where it is any other type, `Number` and the 8- and 16-bit integer types … among them".

New: one of the twelve number types, the four among them, and a plain array at any other type, `Number` among them.

Reason: `array1`'s typecase gains a row for each of the four (`Library/FortressLibrary.fss`, `array1`), with `array2`'s and the norm's, rung I's settled fix I.worker.1, under P-165 and P-196.

Way back: delete the twelve rows; the box returns to its earlier words.

### 2.7 The numerals' coercions (`Specification/basic/expressions/literals.tex`, section "Literals")

Original (the revival's, `:181`, `:206`): "each of the eight number types … declares a coercion from NaturalNumeral"; "The conversion is exact into the five integer types".

New: twelve number types, nine integer types, and a box `revival-small-integers` after the second sentence.

Reason: each of the four 8- and 16-bit types declares a coercion from `NaturalNumeral` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`); rung I's report, section 11, listed both sentences.

Way back: none needed while P-196 stands.

### 2.8 Appendix I

`revival-int-float` (`changes.tex`, "Integers in floating-point expressions") gains the four types in its Change, the reading of 20 December 2026 and the ℕ32 and ℝ32 reasons in its Rationale, and the tests in its Effect. Two new entries follow "Shifts and narrowing on the integer types", at a place of their own (D4's entry of the same batch goes before "Passages not yet revised"): `revival-small-integers`, "The 8- and 16-bit integer types in the library chapters", and `revival-checked-shift`, "The checked shift, the averages and the bounds of the integer types". The Effects of `revival-shifts`, `revival-int-conversions` and `revival-asfloat`, the norm's sentence of the last and the factory's of the entry on overloading with static parameters count the types and coercions as the library has them: nine integer types, twelve number types, forty-one coercions between number types, fifteen from the numeral types.
