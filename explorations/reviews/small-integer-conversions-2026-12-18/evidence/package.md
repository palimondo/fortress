<!-- The material for a Fable judgement on how a program converts into and out of the 8- and 16-bit integer types, gathered by the coordinator from Sonnet scouts' reports and the record on 2026-12-18; read-only input, not a finding. -->

# Conversions on the small integer types: the material

## The question

The curator decided to build `ZZ8`, `ZZ16`, `NN8` and `NN16` now (P-196, below). How does a program convert into and out of them, and in particular how (and whether) does it take the low bits of a wider integer into one of them? The record's open question is the inventory's Q-A (quoted below). Judge it by the curator's recorded positions and decisions, weighing the team's text heavily, and by common sense. The curator also asks whether a question remains at all (his words of 01:3x below).

## The curator's own words, in order

- 2026-10-31 09:21:50 UTC, on `ZZ`'s `narrow` and `widen` (by the account Crink, below): "I would weigh a single method name by a team member whose name I'm hearing the first time and whose comment ... he named it for consistency only as a throwaway remark which does not hold under the scrutiny."
- 2026-10-31 09:5x UTC, his leaning, as the held list recorded it: the two are "type-specific conversions between `ZZ32` and `ZZ64` and have no place on `ZZ`", "incorrect code to delete from the interpreter's library, not to redesign now". Conversions out of `ZZ` would come later, each in a low-bits and a raising form.
- 2026-11-01 09:28:36 UTC: "Was this an external contribution that passed little review?"; 09:37:10: "then those names are totally misleading".
- 2026-11-06 05:51:04 UTC, his whole answer to the ask below: "OPtIoN 6! The one sane option."
- 2026-12-17 about 23:4x UTC (dictated; ellipses are the summary's): "For the low bits question, check history of facts/positions or archeology scout (if still needed) for discussion for narrow as we currently implement it…"
- 2026-12-17 23:53 UTC, after the coordinator claimed his option 6 settled the question with a masked form `(x BITAND 255).asNN8`: "Are you sure you are interpreting my old decision correctly? I don't really... I don't recall X bit end to 25 [x BITAND 255] as a pattern that is needed here."
- 2026-12-18 01:2x UTC: "I recall that the narrow and [w]iden decision was taken in the context of going ... to the flat numeric types. And so now the integer numbers aren't yet binary word, or are they? Maybe we could make them, or every number could also be declared as binary word. I have no idea. Like, is there any connection between number, its representation, and the binary word that the specification would name? Because like this point that the narrow seems to be doing the same thing as [l]ow half holds only if there is a connection. Maybe we need to create it."
- 2026-12-18 01:3x UTC: "Those getters as ZZ32, for example, they sound like casts. If we already have them here, wouldn't everything be solved by adding the downcasts on each larger numeric type? Solve everything? If we were on a ZZ64 and we said as ZZ8, would that one would throw a checked exception if it wouldn't fit, right? And then your question is, how can you get just the lower bit parts? So I'm not sure even what the question is. The big pattern that you were proposing earlier, which I was objecting to, this masking with value 256 or 255 ... I was just saying that is no way, or not a nice way to do conversions. If we would require a thing like that, I already imagine you are writing this to the Fortress repo skill as, hey, this is the way how to do this, and I was already tied in knots and throwing up in my mouth."

## The ask he answered on 2026-11-06 (05:42 UTC), as a scout read it in the transcript

Headline: "Which conversions between the integer types does the library offer, and what does each do with a value its target can't hold: keep the low bits, raise `IntegerOverflow`, or not exist?" Scope: `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`; the 8- and 16-bit types came up in neither the ask nor its review (`explorations/reviews/integer-conversions-2026-11-06.md`), nor did any 8-bit masked form. Context it gave: walk's signed `narrow` raised from 2007; Steele's 2011 `asZZ32` replaced a low-bits body with a check; Steele's 2008 unsigned `narrow` keeps the low bits; Maessen's 2009 `asZZ32` kept them; the specification is silent; peers: Java's casts keep the low bits, Swift's `Int32(x)` traps beside `truncatingIfNeeded`, Rust and Julia offer both forms under two names. Options: 1 low bits everywhere, one form; 2 Swift's pattern, plain names raise, new names give the bits (reverses P-72); 3 Steele's pattern made total: checked getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ` on every type, `bitsAs…` getters for the bit pattern, today's names kept as the low-bits forms; 4 renames at hundreds of sites; 5 delete `ZZ`'s `narrow` and `widen` alone; 6 option 3 with option 5's deletion folded in; 7 a checked form answering `Maybe`; 8 one generic conversion. Its weighing: "3 and 6 are the only ones that give both forms, keep your decisions and carry the team's later word across the switch-over." Recommendation: option 6. The review's one masked form is for `ZZ` at 64 bits, unrun: `signed((z BITAND 18446744073709551615).asNN64)`, as how a program gets `ZZ`'s low bits after the deletion.

## Who wrote what (a scout's reading of the git history)

- `ZZ`'s `narrow` and `widen`: the account Crink (`e1567d62f`, 2009-09-10: "Added methods to ZZ to convert to ZZ32 or ZZ64. The nomenclature needs work, in my opinion. Incidentally, my first ever use of Java."; reverted and reinstated the next day, "Seemed to test ok at work"). `research/authorship.md` leaves the account unresolved, likely an external contributor; no review recorded. They keep the low bits silently, so `widen` of a `ZZ` can narrow (2^63 becomes negative). P-161 deleted them.
- Fixed widths: the signed 64-to-32 `narrow`, Maessen 2007 (raised then); the unsigned `narrow` and `NN32`'s `widen`, Steele 2008-07-21 (`dc41d5000`); the checked `asZZ32`, Steele 2011-09-08 (`9ce7d8189`); the `bitsAs…` getters, Steele 2012; `narrow` of a `ZZ32` and `widen` of a `ZZ64` returning their value, the revival, 2026-09-27 (`d846e3644`).
- The compiler's prelude binds internal natives `simpleIntArith.longLowHalfToInt` and `longHighHalfToInt` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:41-42`; Java `(int) l` and `(int)(l >> 32)`), used inside its shift code. No library has binary words, `lowHalf` or `highHalf`.

## The team's text (a scout's reading, checked where marked)

- The Working Draft names no integer conversion: the revised `Specification/basic-lib/basic-integers.tex` says "The Working Draft of February 2011 named none of these conversions"; `Specification-1.0-frozen/` has no `narrow`. The revised paragraph (the revival's text, stating P-72 and P-161) follows below verbatim.
- The specification lists the fixed-size integers ℤ8, ℤ16, ℤ32, ℤ64, ℤ128 and ℕ8 to ℕ128 (`Specification/basic/types-vals-vars.tex:600-604`, checked; below).
- The binary chapter (`Specification/advanced-lib/binary.tex`, the team's text; the frozen copy differs only by revision notes): all types, ℤ32 included, "are defined in terms of memory sequences and binary words"; ℤ64, ℕ64 and `BinaryWord[\6\]` "may be regarded as 64-bit data objects"; a word "may also be regarded as a signed integer" (prose, no method); an integer becomes a word only as a static integer, `coerce[\int r\](x: IntegerStatic[\r\])`; no method turns a word into an integer; `lowHalf` and `highHalf` go from a word of 2^b bits to one of 2^(b-1) bits. Verbatim passages below.

### `Specification/basic-lib/basic-integers.tex`, the conversions (revival text)
```
\\
\EXP{\mathbb{N}32} (\STR{NN32}) is the set of integers representable in 32-bit unsigned binary form.
\end{tabbing}

Like every number type, each of them is a subtype of \TYP{Number} and of no other
number type (\secref{basic-rationals}), and each coerces into \EXP{\mathbb{Q}}.
An integer type coerces from each other integer type all of whose values it holds,
as listed above; every other conversion between integer types is written explicitly.

Among the explicit conversions, each of the five integer types has the getters
\VAR{asZZ32}, \VAR{asZZ64}, \VAR{asNN32}, \VAR{asNN64} and \VAR{asZZ}, which
convert a value to \EXP{\mathbb{Z}32}, \EXP{\mathbb{Z}64}, \EXP{\mathbb{N}32},
\EXP{\mathbb{N}64} and \EXP{\mathbb{Z}} and keep the value: where the type
converted to does not hold the value, \TYP{IntegerOverflow} is thrown.
The getter to a value's own type returns the value, and a getter to a type that
coerces from the value's type gives the value of the coercion.
Each fixed-size type also has a getter that keeps the bits of a value and reads
them at the same width with the other sign: \VAR{bitsAsNN32} of
\EXP{\mathbb{Z}32}, \VAR{bitsAsNN64} of \EXP{\mathbb{Z}64}, \VAR{bitsAsZZ32} of
\EXP{\mathbb{N}32} and \VAR{bitsAsZZ64} of \EXP{\mathbb{N}64}.

The methods \VAR{narrow}, \VAR{widen}, \VAR{signed}, \VAR{unsigned} and
\VAR{big} also convert, and throw no \TYP{IntegerOverflow}.
The method \VAR{narrow} converts a value of \EXP{\mathbb{Z}64} to
\EXP{\mathbb{Z}32}, and a value of \EXP{\mathbb{N}64} to \EXP{\mathbb{N}32}, by
keeping its low 32 bits: the result is the value of the narrower type that is
congruent to the argument modulo \EXP{2^{32}}.
A value that the narrower type holds is unchanged; any other wraps.
The method \VAR{widen} converts a value of \EXP{\mathbb{Z}32} to
\EXP{\mathbb{Z}64} and a value of \EXP{\mathbb{N}32} to \EXP{\mathbb{N}64}, and
\VAR{big} a value of any integer type to \EXP{\mathbb{Z}}, each keeping the value.
The method \VAR{unsigned} converts a value of \EXP{\mathbb{Z}32} to
\EXP{\mathbb{N}32} and a value of \EXP{\mathbb{Z}64} to \EXP{\mathbb{N}64}, and
\VAR{signed} converts the other way, each keeping the bits as the getters
\VAR{bitsAsNN32}, \VAR{bitsAsNN64}, \VAR{bitsAsZZ32} and \VAR{bitsAsZZ64} do.
Each of the five methods is declared on every integer type to which it applies,
and returns a value of its result type unchanged: \VAR{narrow} of
\EXP{\mathbb{Z}32} and of \EXP{\mathbb{N}32}, \VAR{widen} of \EXP{\mathbb{Z}64}
and of \EXP{\mathbb{N}64}, \VAR{signed} of \EXP{\mathbb{Z}32} and of
\EXP{\mathbb{Z}64}, \VAR{unsigned} of \EXP{\mathbb{N}32} and of
\EXP{\mathbb{N}64}, and \VAR{big} of \EXP{\mathbb{Z}}.
\EXP{\mathbb{Z}} has neither \VAR{narrow} nor \VAR{widen}: a value of
\EXP{\mathbb{Z}} converts to a fixed-size type only by a getter.
\revision{revival-int-conversions}{The Working Draft of February 2011 named
none of these conversions, which \library\ declare on the integer types; the
two paragraphs above state the getters and the methods the revival decided for
them, and \VAR{narrow} no longer converts a value of \EXP{\mathbb{Z}}.}

The operators \OPR{LSHIFT} and \OPR{RSHIFT} shift the bits of an integer of any of
the five types by a count of any integer type, and return a value of the type of
the integer shifted.
```

### `Specification/basic/types-vals-vars.tex:596-606`
```
their unsigned equivalents (of type $\mathbb{N}$),
rational numbers (of type $\mathbb{Q}$),
real numbers (of type $\mathbb{R}$),
complex numbers (of type $\mathbb{C}$),
fixed-size representations for integers including the types
{$\mathbb{Z}$8}, {$\mathbb{Z}$16}, {$\mathbb{Z}$32}, {$\mathbb{Z}$64},
{$\mathbb{Z}$128}, their unsigned equivalents
{$\mathbb{N}$8}, {$\mathbb{N}$16}, {$\mathbb{N}$32}, {$\mathbb{N}$64},
{$\mathbb{N}$128},
floating-point numbers (described below),
intervals (of type \EXP{\TYP{Interval}\bTPl X\bTPr},
```

### `Specification/advanced-lib/binary.tex`, team text
```
\chapter{Memory Sequences and Binary Words}
\chaplabel{lib:binary}

These are the lowest-level data structures in Fortress, upon which
all others are built.  Even such conceptually ``primitive'' data
types as \EXP{\mathbb{Z}} and \EXP{\mathbb{Z}32} and \EXP{\mathbb{R}64}
are defined in terms of memory sequences and binary words.

Consider, for example, the types \EXP{\TYP{BinaryWord}\llbracket{}6\rrbracket},
\EXP{\mathbb{Z}64}, and \EXP{\mathbb{N}64}.  All three may be regarded
as 64-bit data objects.  However, \EXP{\mathbb{Z}64} causes the operator
\EXP{<} to compare 64-bit words as two's-complement signed integers,
\EXP{\mathbb{N}64} causes the operator \EXP{<}
to compare 64-bit words as unsigned integers,
and \EXP{\TYP{BinaryWord}\llbracket{}6\rrbracket} does not support
the operator \EXP{<} at all---instead it has two methods named \VAR{signedLT}
and \VAR{unsignedLT} (which are, of course, conveniently used to implement the
operator \EXP{<} for \EXP{\mathbb{Z}64} and \EXP{\mathbb{N}64}).
Moreover, \EXP{\mathbb{Z}64} and \EXP{\mathbb{N}64} support units and dimensions,
but \TYP{BinaryWord} values do not.  The parameterized type \TYP{BinaryWord} provides methods that are
only a modest abstraction of operations supported by typical hardware instruction sets
and serves as the lowest-level substrate that allows types such as \EXP{\mathbb{Z}64}
to be defined by libraries coded entirely in Fortress.

Similarly, the parameterized traits \TYP{LinearSequence} and \TYP{HeapSequence}
\(\KWD{type} \TYP{Byte} = \TYP{BinaryWord}\llbracket{}3\rrbracket\)
\end{Fortress}

The type \EXP{\TYP{BinaryWord}\llbracket{}b\rrbracket} has \EXP{2^{(2^{b})}}
distinct values.  When the binary word is regarded as an unsigned
integer, these values are identified with the nonnegative integers
that are less than \EXP{2^{(2^{b})}}.
A binary word may also be regarded as a signed integer:
a value that, when regarded as an unsigned integer,
is identified with an integer less than \EXP{2^{(2^{b}-1)}},
is identified with that same integer when regarded as a signed integer;
but a value that, when regarded as an unsigned integer,
is identified with an integer not less than \EXP{2^{(2^{b}-1)}},
is identified with that same integer less \EXP{2^{(2^{b})}}.
(This is the standard ``two's complement'' representation
for signed integers.)

A binary word of one bit can have one of two values, 0 or 1.
A binary word of more than one bit has two halves, a high half and a low half,
which are binary words of half the size.  If \VAR{v} is the unsigned integer value of a binary word of
\EXP{2^{b}} bits, \EXP{b\geq{}1}, \VAR{h} is the unsigned integer value of its high half,
and \VAR{l} is the unsigned integer value of its low half,
then \EXP{v = h \cdot 2^{2^{b-1}} + l}.

Operations on binary words include bitwise boolean operations, arithmetic operations,
shifts and rotates, population count, and counting of leading and trailing zeros.
The type \EXP{\TYP{BinaryWord}\llbracket{}b\rrbracket}
is not ``endian'' and has no operations that depend on endianness.


%%   coerce[\int r\](x: IntegerStatic[\r\]) where { -2^(b-1) <= r < 2^b }
\Method{\EXP{\KWD{coerce}\llbracket\KWD{int} r\rrbracket(x\COLON \TYP{IntegerStatic}\llbracket{}r\rrbracket) \KWD{where} \{\,-2^{b-1} \leq r < 2^{b}\,\}}}

An static integer may be coerced to a binary word that corresponds to
that integer value when interpreted as either a signed integer or an unsigned integer.
For example, the type \EXP{\TYP{BinaryWord}\llbracket{}3\rrbracket} has \EXP{2^{(2^{3})}=256} distinct
binary word values; when they are interpreted as signed integers, the integer values range from $-128$ to $127$,
and when they are interpreted as unsigned integers, the integer values range from $0$ to $255$.
Therefore any static integer from $-128$ to $255$ may be coerced to type \EXP{\TYP{BinaryWord}\llbracket{}3\rrbracket}.



%%   getter lowHalf(): BinaryWord[\b-1\] where { b > 0 }
%%   getter highHalf(): BinaryWord[\b-1\] where { b > 0 }
\Method{\EXP{\KWD{getter} \VAR{lowHalf}()\COLON \TYP{BinaryWord}\llbracket{}b-1\rrbracket \KWD{where} \{\,b > 0\,\}}}
\Method*{\EXP{\KWD{getter} \VAR{highHalf}()\COLON \TYP{BinaryWord}\llbracket{}b-1\rrbracket \KWD{where} \{\,b > 0\,\}}}

The getters \VAR{lowHalf} and \VAR{highHalf} each return a binary word of half the size (in bits)
of this binary word; \VAR{lowHalf} returns the less significant bits, and \VAR{highHalf} returns
the more significant bits.

%%   property FORALL(v) AND[m<-0#2^(b-1)] v.lowHalf.bit(m) = v.bit(m)
%%   property FORALL(v) AND[m<-0#2^(b-1)] v.highHalf.bit(m) = v.bit(m+2^(b-1))
\begin{Fortress}
{\tt~~}\pushtabs\=\+\(  \KWD{property} \forall(v)\; \bigwedge\limits_{m\leftarrow{}0\mathinner{\hbox{\tt\char'43}}2^{b-1}} v.\VAR{lowHalf}.\VAR{bit}(m) = v.\VAR{bit}(m)\)\\
\(  \KWD{property} \forall(v)\; \bigwedge\limits_{m\leftarrow{}0\mathinner{\hbox{\tt\char'43}}2^{b-1}} v.\VAR{highHalf}.\VAR{bit}(m) = v.\VAR{bit}(m+2^{b-1})\)\-\\\poptabs
```

## The inventory of 2026-12-17: the integer types section and Q-A (`explorations/reviews/specified-types-inventory-2026-12-17.md`)

  - The array element handles of `byte[]`, `short[]` and `char[]` give opaque, acquire, volatile and compare-and-set access, so document 3's transactions, which read each slot with acquire and write it with a volatile store (`03-store-and-semantics.md:116-121`), serve these kinds as they serve `int[]`; unlike a `byte[]` viewed as `double` (the overview, probe P3).
- **The traps, each with its source:**
  1. **The mask belongs to the type, not the kind.** `ZZ8` and `NN8` share `B`; a forgotten mask makes 200 compare below 1. So the row must hold the reading (sign-extend or mask), as `NN32`'s helpers today give the unsigned meaning of an `int` (`01-table-and-codegen.md:73`). The design says "two types with one layout stay two types" but gives the reading to the helpers alone; for a sub-word row the open code itself reads the slot (inferred).
  2. **One canonical form in locals and descriptors.** A JVM `byte` descriptor carries -128..127. Either an `NN8` travels as `B` and every consumer masks, or it travels as `I` holding 0..255 and only arrays and fields hold `B`. The flatten function and the digest of document 1, section 4.1, need one rule per row (inferred; no rule chosen in the design).
  3. **Overflow (P-73).** An add at 8 or 16 bits is an `int` add and one range check: `r != (byte) r` for `ZZ8` (the overview, probe R1), `(r >>> 8) != 0` on masked operands for `NN8`, `(r >>> 16) != 0` for `NN16` in a `char` (probe Q6: 200 + 56 and 65535 + 1 raise). The wrapping operators narrow (`i2b`, `i2s`, `i2c` or a mask); the saturating ones are not in the one library yet (R-797).
  4. **The conversion getters (P-161) and their count.** Today each of the five integer types has `asZZ32`, `asZZ64`, `asNN32`, `asNN64`, `asZZ`: 25 getters, 5 identities, 7 equal to coercions, 13 that can raise (P-161). With nine integer types, each has nine getters: 81, of which 9 are identities, 26 equal the coercions (the 7 of today and 19 new: `ZZ8` into `ZZ16`, `ZZ32`, `ZZ64`, `ZZ`; `ZZ16` into `ZZ32`, `ZZ64`, `ZZ`; `NN8` into `NN16`, `NN32`, `NN64`, `ZZ16`, `ZZ32`, `ZZ64`, `ZZ`; `NN16` into `NN32`, `NN64`, `ZZ32`, `ZZ64`, `ZZ`), and 46 can raise (counted from P-74's rule, not from a library). The `bitsAs…` getters go from four to eight. `signed`, `unsigned` and `big` extend by their definitions. `narrow` and `widen` do not: the specification defines them between 32 and 64 bits and has `narrow` of `ZZ32` return its value unchanged (`Specification/basic-lib/basic-integers.tex:44-71`), so what `narrow` of a `ZZ32` means once `ZZ16` exists is a question (section 5, Q-A).
  5. **Coercions (P-74, P-75).** Each wider type declares a `coerce` from each narrower type that it holds (P-74): the 19 above, each type's `coerce` into `QQ`, and its `=` with each type that it coerces into (P-165; `NN32`'s pattern, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:133-137`). Every 8- and 16-bit value is exact in `RR32` and `RR64`, so P-74's rule makes those coercions implicit too. Then a `ZZ16` and an `NN16` both coerce into `ZZ32` and into `RR32`, neither of which coerces into the other: the narrowest common type is not unique, P-75's conflict for `NN32` again, at more pairs (section 5, Q-B).
  6. **Numerals.** Each type takes `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])`, as `NN32` does (`FortressBuiltin.fsi:124`); a numeral out of range is refused statically (P-173). A numeral's default stays `ZZ32` (P-173), so `x = 5` is not an `NN8`. A negative constant such as `-128` folds exactly before the checker (P-173), so `ZZ8`'s minimum needs no special case. The fold's target table and the numeral emitters (C1's places, the rungs' row C1) take the row's kind and reading: the constant for an `NN8` 200 is the byte -56 (inferred).
  7. **Native bindings (F-106, P-58).** The native-wrapper generator skips every method with a Java `byte` or `short` in its signature (`compiler/nativeInterface/SignatureParser.java:52-55`, `:71-73`), and the foreign tables read no Java `char` (`compiler/NamingCzar.java:440-461`, `:475-492`; read in the code). So a helper of these types takes and answers `int` today, and each type needs a pair of transfer readings, as `NN32`, `NN64` and `Char` have, keyed by name in three places (`compiler/BuiltinPrimitiveRewriter.java:176-193`; `NamingCzar.java:367-389`, `:499-510`). Rung K5 makes those readings come from the table's rows (the rungs' row K5); it lists only today's three (change 7 below).
  8. **Valhalla.** A one- or two-byte value class flattens in a plain array with a null byte, so 2 or 4 bytes an element (the overview, section 2.8, inferred from `reviews/valhalla-state-2026-12-14.md:98-112`); another worker probes JDK 28 now.
- **What C1 needs.** Four base rows (`ZZ8`, `NN8` as `B`; `ZZ16` as `S`; `NN16` as `S` or `C`), each with its reading; the kinds `B`, `S` (and `C` if chosen) in the one list, with their stores and their widening into the transaction's bits (`03-store-and-semantics.md:117` says "an `int` widened"; a byte widens by sign extension for both `ZZ8` and `NN8`, which keeps equality by bits exact; inferred).
**Q-A. What `narrow` and `widen` mean once 8- and 16-bit integer types exist.**
- Sources: the specification, in the revival's text under P-161: `narrow` converts 64 to 32 bits and `widen` 32 to 64, and `narrow` of `ZZ32` and `NN32` returns its value unchanged (`basic-integers.tex:44-71`); P-72 and P-161 stand on it. The team's prelude of 2011-2012 had only 32 and 64 bits (P-161's grounds).
- Options: (a) `narrow` and `widen` stay between 32 and 64 bits; the sub-word types convert by the checked getters, `bitsAs…`, `signed` and `unsigned`, and their low bits are taken through `ZZ32` (for example `x.asZZ32` then a wrapping operator), with no new name; (b) one step per width, so `narrow` of a `ZZ32` gives a `ZZ16`, which changes the specification's sentence and every caller that relies on `narrow` of a `ZZ32` returning itself; (c) named low-bit conversions per target width, the revival's own names. (a) keeps current behaviour. P-161 is his; (b) changes it.

**Q-B. Whether the sub-word types coerce implicitly into `RR32` and `RR64`.**

## His decisions that bear on it (POSITIONS, verbatim)

- P-26 **The team's later decision wins over its earlier one, in a text or in code, where the team made it the language's rule.** P-7 names the texts, from the Working Draft to the POPL 2019 paper. Code counts as a decision where the team built it alike for all its types, or stated its rule in a commit message, a comment or the checker. Code that its author called a stub, and code that works around a limit of the JVM or of the checker, serve only the implementation. The decision that they depart from stands. "Later" is the date of the team's work on the point at issue. The revival revises `Specification/` to follow a later decision. The one library follows it too, in place of the team's earlier code, such as the interpreter's library. Where two later decisions conflict, the goal decides (P-8). The implementers' later word also outweighs unfinished text. Why: the Working Draft's early text was a wish. The type group, the part of the team that built the type checker and the compiler, then worked to make the language run. So they learned what is feasible. They sought performance, and specialization was a must. Their later decisions include the exclusion rule, specialization and the number types of the compiler's prelude, siblings from 2009 to 2012 (P-43). The revival knows less than they did, so it does not second-guess them.

- P-66 **The integer principle: Java's and the JVM's defaults stay where they make sense, and are corrected where they fail high performance or mathematical precision.** The team did so with rounding. A hardware behaviour that bytecode can express gets its own explicit spelling, as the specification's wrapping and saturating operators do. Where the JVM prevents a correct implementation, the project gives way for now. The peers to compare are Julia, X10, Swift and Rust.

- P-72 **`narrow` keeps the low 32 bits of a value that the narrower type cannot hold, signed and unsigned, on both paths, and raises no `IntegerOverflow`.** The decision covers `narrow` from a `ZZ64` to a `ZZ32` and from an `NN64` to an `NN32`. A value that the narrower type holds is unchanged; any other becomes the value of the narrower type with the same low 32 bits. Why: the team's specification said nothing on `narrow`, and the team's boundary test `ProjectFortress/tests/UnsignedTest.fss` asserts the low 32 bits for `NN64` values. On the unsigned types, keeping the low bits is a bit operation, like a shift, and the signed `narrow` gets the same answer.

- P-73 **Fixed-width integer arithmetic raises `IntegerOverflow` under walk when its result does not fit; the specification's dotted operators wrap and its boxed operators saturate.** The rule covers the unsigned `NN32` and `NN64` too, and every operation whose result can leave its type, `^`, `CHOOSE` and `LCM` included (F-132 holds what is built and its tests). So a subtraction below 0 on `NN32` raises. Code that means to wrap uses the specification's wrapping operators ∔ (`DOTPLUS`), ∸ (`DOTMINUS`) and ⨰ (`DOTTIMES`), fully parenthesised, since the specification states their precedence only among the three. Its saturating operators are ⊞ (`BOXPLUS`), ⊟ (`BOXMINUS`) and ⊠ (`BOXTIMES`), with ⊡ (`BOXDOT`) a second spelling of saturating multiplication (`Specification/basic/operators/opr-overview.tex:172-175`, `:205-208`). This meaning and these spellings hold on both paths. The compiler prelude's reverse meaning, with `BOX` wrapping and `DOT` saturating, and its multiplication spellings `BOXCROSS` and `DOTCROSS` (R-348), names with no symbol (`CROSS` is the specification's vector cross product ⨯), come from Guy Steele's commit `9ce7d8189b` of 2011-09-08, which states no reason; they are read as a mistake, not as the team's later word. Why: the symbols carry the meaning, as a result held inside the box does not go over it and the dot shows the result escaping; multiplication is the one operation whose symbol exists in both a boxed and a dotted form, so `BOXTIMES` and `DOTTIMES` spell it; and the team's 2012 restart of the specification keeps the paragraphs that give this meaning unchanged (`Documentation/Specification/Prose/Language/Operators/operator-overview.tick:172-209`). The saturating operators are not in the interpreter's library; they come in a step of their own (R-797), before the switch-over: the prelude's swapped spellings are fixed first (P-38), the one library declares the saturating operators over the existing saturating helpers of `nativeHelpers/`, each a `builtinPrimitive` binding (P-58), and the about 65 test lines that assert the prelude's saturation (R-348) are respelled to them. Why walk raises: this is the specification's rule, and the compiled path already raised the error for addition, subtraction, multiplication, division, negation and absolute value on `ZZ32` and `ZZ64`. On the compiled path the rule holds as the specification's (P-25, the standard), and the compiled path departs from it at `^` (R-523, R-524, R-525).

- P-74 **Mixed integer widths convert by declared coercions: each wider integer type declares a `coerce` from each narrower integer type, as the compiler prelude does.** A conversion that is exact is implicit, and a conversion that can lose precision is written out. So `ZZ32` values and integer numerals coerce into `RR64` implicitly, and a `ZZ64` value into `RR64` is written out (P-66, Java's defaults corrected where they lose precision). A call of a generic function with arguments of mixed widths infers, on both paths, the narrowest type into which its arguments coerce. A range is over `ZZ32` only (P-77, the rule on ranges). The specification's `widens` declaration, which would make a narrow computation stored into a wide variable run wide, is deferred. The implicit coercion of `NN32` into `RR64`: P-75 holds it, with its conflict with the overloads of `RR64` and `ZZ64`.

- P-161 **The integer conversions: checked `as…` getters that raise `IntegerOverflow` on every integer type, `bitsAs…` getters for the bit pattern, today's names as the low-bits forms, and `ZZ`'s `narrow` and `widen` deleted.** On each of `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`, the getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` raise `IntegerOverflow` where the value does not fit: of the 25, 5 are identities, 7 equal the coercions and 13 can raise. The four fixed widths have the compiler prelude's `bitsAs…` getters. `narrow`, `widen`, `unsigned`, `signed` and `big` keep the low bits, each declared on every type where it applies, so that no call reaches one through a coercion. `ZZ`'s conversions out are its five getters; the callers of its `narrow` and `widen` (`Library/Format.fss`, `Library/QuickCheck.fss`, the demo `sudoku.fss`, the test `XXXZZNarrowRungP`) move onto `.asZZ32` or `.asZZ64` with their values unchanged. The specification states the getters and names beside `narrow`'s sentence in `basic-integers.tex`, drops `ZZ` from it, and gives an Appendix I entry. P-72 (`narrow` keeps the low 32 bits on the fixed widths), P-73 (fixed-width arithmetic raises) and P-74 (an exact conversion is implicit) stand. So `z.asZZ64` raises for a `ZZ` too large, and `unsigned` of a negative value keeps the low bits, with `x.asNN32` or `x.asNN64` as its check. Why: the team's later work, Steele's prelude, made `asZZ32` raise in 2011 and named the bits `bitsAs…` in 2012; the specification's general sentence says that an integer result that overflows throws `IntegerOverflow`; a plain name that checks beside a name that tells its loss is Swift's and Julia's pattern; and `ZZ`'s two are wrong code: its `widen` can narrow, and turns 2^63 negative.

- P-165 **`asFloat` and the `=` built on it leave `trait Number`; each built-in number type declares its own conversion into `RR64`, the getter `asRR64`.** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` each declare the getter `asRR64`, so the written conversion into `RR64` is `x.asRR64` at every concrete type, as the integer conversions are getters named for their target, `x.asZZ32` (P-161); the numeral types declare none, since no numeral value exists when a program runs (P-174). Two numbers of different types compare by `=` only where a coercion carries one into the other (P-74); otherwise the program writes the conversion, `x.asRR64 = y`. The vector norm takes a bound that promises a float; its form is the default of a fork on his review list: the norm at each of the eight number types, each by its own `asRR64` (F-324). `RR64`'s `^` at a `Number` exponent, `random`, `atan2` and `printThreadInfo` are declared at `RR64`, and coercion carries `ZZ32`, `RR32` and numerals to them. The specification's sentence follows (`Specification/basic-lib/numbers.tex:58-75`). P-74's rule, an exact conversion implicit and a lossy one written, stands. Why: the team's compiler prelude declares `Number` with nothing in it (`LibraryBuiltin/CompilerBuiltin.fss:509`), and the specification does not ground the method: its sentence that names it on `Number` is the revival's revision. The name and its form are the team's later word: its compiler prelude gives `ZZ32` the method `asRR64` (`a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:253`), where `asFloat` is the interpreter library's earlier idea, and the Working Draft names neither; a getter, by the library's pattern, since the prelude's other conversions named for their target are getters (`asZZ32`, `asZZ`), and a getter may raise an unchecked exception (`Specification-1.0-frozen/basic/traits.tex:431`). The curator's rule for such a case: an early idea of the interpreter's library goes where the specification does not ground it and the later prelude eliminated it. With `Number` open (P-160), an abstract `asFloat` would force a program's own number, such as a complex number, to invent a float, and `Number`'s `=` would compare two different complex numbers by it.

- P-190 **No fast path is built for specific library functions: not in the compiler, and not in the library by rewriting a function in Java for speed.** Neither the checker, the code generator, the class loader nor the library gives a named function a speed, a proof that removes a check, or a Java body, that other code cannot get by the same general rule. A native binding (P-58) is for an operation the language cannot express (primitive arithmetic, I/O, the clock), never for speed on code that Fortress expresses; the team wrote the matrix product in Fortress and built general specialization machinery under the library, not Java bodies. Why: the goal is a language that runs fast for any program, measured by microGPT (P-7), not an implementation tuned to the functions that microGPT calls today.

- P-196 **The specification's 8- and 16-bit integer types, `ZZ8`, `ZZ16`, `NN8` and `NN16`, are built now, and the representation table is designed against every type that the specification gives a machine representation, `BinaryWord` included, before it is built.** The specification names the four types among its integers (`Specification/basic/types-vals-vars.tex:600-604`), as the team's 2012 restart does (`Documentation/Specification/Prose/Language/types.tick:988-992`); the curator decides only when: now, with the representation program, so that the table holds their `byte` and `short` kinds from its first rung, and is not first built for five kinds. The design is weighed first against the whole set: the fixed-size integers, the floats, `Char` and `Boolean`, the binary chapter's `BinaryWord[\b\]` of 2^b bits, which the chapter calls the ground on which the other types are built (`Specification/advanced-lib/binary.tex:12-41`, `:540-554`), the specification's fixed-size complex types, and the program's own value objects (P-192). The JVM's own value classes (Valhalla, P-193) are probed for what they lay out flat, for value classes whose fields mix kinds or are narrower than an `int`, so that the design does not stray from what will run fast natively on the JVM. In his words: "I think we should weigh the implementation with all the specified things before we go and design the representation ... I don't want to optimize now for underspecified implementation and then discover that, ooh, fuck, we forgot a crucial point." Why: the table is the anchor of the representation work (P-191), and a type left out of its design would be bolted on later.

- P-197 **Type aliases are to be built as the Working Draft defines them, with P-196's weighing of the specified types, once a probe has tried an implementation.** A type alias, `type IntList = List[\ZZ64\]`, may take static parameters, may not be recursive, makes no new type, and is expanded before type checking (`Specification/basic/types-vals-vars.tex`, "Type Aliases"); the specification spells its byte and its bit so, `type Byte = BinaryWord[\3\]` (`Specification/advanced-lib/binary.tex:540-554`). The team's 2012 restart comments that one section out (Victor Luchangco, `275b907733`, 2012-05-31, "New types chapter (draft)") with no reason in the commit or the text, and no surviving source says that the team dropped aliases; the curator takes the Working Draft's section. Today both paths refuse an alias at the index builder (R-18). In his words: "We should do this. That is exactly the type of weighing/anchoring that I want us to carry now, as we are designing load bearing structures of the Fortress. We either manage to push through and validate the soundness of original team's design direction, or it will buckle/crumble and force us to abandon it and redesign, [and] it will be grounded in measured facts, not speculations in the abstract." The one library declares the double-struck spelling of each of its number types as an alias, as the specification's rendering rule writes a doubled capital (`Specification/basic/lexical-structure.tex:1533`): `ℤ32` for `ZZ32`, and so `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64`, and each later number type's with it, such as `ℤ8` for `ZZ8` (P-196); today both paths refuse `x: ℤ32 = 3`, 'ℤ32 is undefined'. Why: the representation work is weighed against the whole specified design (P-196), and the specified types are spelled through aliases.

- P-198 **The language is now made fast as a whole, with general structure built to the team's whole design.** microGPT compiles (F-491), so its role as the lens that focused the compiled path is done. It stays the measure of speed (P-7), not a source of special cases. A structure that later work rests on, such as the table of representations, the array store, dispatch or the checker's rules, is designed against everything that the team's sources specify for it, then built and measured. Either the team's direction holds, or it is redesigned on the measurements. A shortcut that serves only microGPT is technical debt with no gain. P-8's acceptance of unfinished corners held on the path to a compiling microGPT, which is complete.


## Added: the flattening of the number types (his context, 2026-12-18 about 02:0x UTC)

- P-43 **The exclusion rule stays, and the number tower is flat (route A).** The compiled checker keeps the multiple instantiation exclusion rule. So the library's numbers are flat, as the team (Chase, Ryu, Maessen and Allen) flattened the compiler prelude in 2009 and 2010. The fixed widths, `ZZ`, `QQ` and `RR64` are siblings under `Number`, each with its own algebra, and `Number` has no catch-all operators. Why: the flattened prelude is the team's last record of the Fortress way, and its route leads to the POPL 2019 paper, which keeps the rule. He cares that specialised code runs fast, not whether route A or route C chooses the specialisation. F-46 prices a return to route C.

- P-178 **Each built-in number type is one `value object` under its own name, and walk's native number objects `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` go.** `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are each declared `value object`, as `NN32` and `RR32` already are, in place of a trait with one native object below it, such as `trait ZZ32 comprises { Int }` with `value object Int extends ZZ32`. An object is a leaf, so no type of a program extends a built-in number type; a program's own number type extends `Number` (P-160). Compiled code can then hold a value of such a type as a bare JVM `int`, `long` or `double` (P-17), and both paths take this form before the switch-over: the one library by the merge, and the compiler's prelude by an exception to P-37, as for the numerals, which goes with the prelude. For the number types it replaces the pattern that P-164's reason names, a trait with walk's native object below it. Why: the two names are a duality between the two libraries, which the curator called a problem that the revival makes for itself by keeping it; the second names are walk's internals, which a program is not to see (P-167); and the compiler prelude's open trait let a program's object extend `ZZ32`, which a bare `int` cannot hold (R-866, such a program compiled and died when it ran). Detail: `reviews/carriers-ways-2026-11-13.md`, "Way D. One object per type: each number trait merged with its one object"; the merge as probed: `compile-ladder/plan-31/probes/number-object-merge.md`, "What was built".

Two gap-ledger rows, both fixed by `45868b113`, show what flat types did to the conversions:

| 858 | under walk, `widen` of an `NN64` reaches `ZZ`'s `widen` by coercion and keeps the low 64 bits as a signed value: `widen` of the `NN64` 2^64-1 is the `ZZ64` -1, with no `IntegerOverflow` | NEGATIVE-VERIFIED | implementation gap (walk) | silent | none | integer-conversions evidence | siblings: 502, 856. `NN64` declares no `widen` (`Library/FortressLibrary.fsi:489-534`); of the `widen`s only `ZZ`'s takes an `NN64`, through `ZZ`'s `coerce(x: NN64)` (`Library/FortressLibrary.fss:997-1000`), and its glue `BigNum$ToZZ64` is `x.longValue()` (`ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/BigNum.java:292-296`), at 1f5c49b4f. `bin/fortress RWidenNN64.fss`, the program quoted whole in `explorations/reviews/integer-conversions-evidence.md`, "1.6 The runs", prints 'widen(mAll) = -1 : ZZ64'. |
| 858 | under walk, `widen` of an `NN64` reaches `ZZ`'s `widen` by coercion and keeps the low 64 bits as a signed value: `widen` of the `NN64` 2^64-1 is the … | FIXED | implementation gap (walk) | silent | `ProjectFortress/tests/IntegerConversionsWalk.fss` | integer-conversions evidence | fixed `45868b113`; full text: history, row 858 |
| 859 | under walk, the one library's integer conversions are not declared on all five integer types, so a call on a type without the member goes by coercion or fails: `unsigned` of an `NN32` answers an `NN64`, `narrow` of an `NN32` is an ambiguous coercion, `big` of an `NN64` or a `ZZ` finds no overload | NEGATIVE-VERIFIED | library bug (library) | silent | none | integer-conversions evidence | siblings: 349, 502. `narrow` is on `ZZ32`, `ZZ64`, `NN64` and `ZZ`; `widen` on `ZZ32`, `ZZ64`, `NN32` and `ZZ`; `big` and `unsigned` on `ZZ32` and `ZZ64`; `signed` on `NN32` and `NN64` (`Library/FortressLibrary.fsi:532-533`, `:586-590`, `:645-648`, `:698-699`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:171-173`), at 1f5c49b4f. `bin/fortress` on `RUnsignedNN32.fss`, `RNarrowNN32.fss`, `RBigNN64.fss` and `RBigZZ.fss` (`explorations/reviews/integer-conversions-evidence.md`, "1.6 The runs"): 'unsigned(nAll) = 4294967295 : NN64', 'Ambiguous coercion', 'Failed to find any matching overload'. |
| 859 | under walk, the one library's integer conversions are not declared on all five integer types, so a call on a type without the member goes by coercion … | FIXED | library bug (library) | silent | `ProjectFortress/tests/IntegerConversionsWalk.fss` | integer-conversions evidence | fixed `45868b113`; full text: history, row 859 |
