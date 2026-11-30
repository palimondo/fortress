# Rung U (climb batch 37b), rung-characters-past-ffff: record lines

## Rows closed

Each closes through `ledger.py close` once its commit is in `HEAD`; none needs a rewrite or a note.

- 925, commit ca495f18a4, test `ProjectFortress/tests/CharLiteralShortName.fss` (promoted from `XXXCharLiteralShortName`); compiled twin `compiler_tests/CharLiteralSupplementaryCompiled` asserts `'BETA'` and `'delta'` too.
- 924, commit dce46e7861, test `ProjectFortress/tests/CharLiteralSupplementary.fss` (promoted from `XXXCharLiteralSupplementary`); compiled twin `compiler_tests/CharLiteralSupplementaryCompiled`.
- 872, commit d68f4aa0c3, test `ProjectFortress/tests/CharAsStringSupplementaryWalk.fss` (lines 6-7 now assert the whole character); compiled twin `compiler_tests/CharAsStringSupplementaryCompiled`.
- 915, commit df6454ddaa, test `ProjectFortress/tests/ConcatenateCharSupplementaryWalk.fss` (new); compiled twin `compiler_tests/ConcatenateCharSupplementaryCompiled`.
- 927, commit a077e1ae5c, test `ProjectFortress/tests/WriterCharSupplementaryWalk.fss` (promoted from `XXXWriterCharSupplementaryWalk`); compiled twin `compiler_tests/WriterCharSupplementaryCompiled`.
- 887, commit a0c67c8125, test `ProjectFortress/tests/ChooseZZOutOfRangeWalk.fss` (promoted from `XXXChooseZZOutOfRangeWalk`); compiled case `compiler_tests/ChooseZZOutOfRangeCompiled`.

## Findings

- A character past U+FFFF is one code point wherever the parser and the four helpers meet it, on both paths. The parser reads `'😀'` and `'😀 1f600'` as 128512 (`parser/Literal.rats:447-461`, `nodes_util/ExprFactory.java:687-712`); `simpleChar.charToString` (`nativeHelpers/simpleChar.java:16-21`), walk's `FChar.getString` (`interpreter/evaluator/values/FChar.java:97-102`), `simpleConcatenate.nativeConcatenateChar` (`nativeHelpers/simpleConcatenate.java:20-25`) and `fileOps.jbwWriteChar` (`nativeHelpers/fileOps.java:105-111`) write `new String(Character.toChars(x))` at a valid code point and today's one unit otherwise. Holds: at every valid code point; at an invalid one (below 0 or past U+10FFFF, which row 857 lets a `Char` hold) each keeps its old value. Evidence: the tests above, each red on the base's code and green after; a probe of the four helpers over -70000..1200000 on the base's and the rung's classes gives the same digests over -70000..65535 and 1114112..1200000 and different ones over 65536..1114111 only (REPORT.md, "Old against new"). Means: a `Char` past U+FFFF prints, joins and writes whole; strings still index by 16-bit units (row 912) and a reader still splits such a character (row 931).
- The short names that begin with two hexadecimal digits read as their characters: `CharLiteralContent` tries the names before `UnicodeCharLiteralContent` (`parser/Literal.rats:198-446`). Holds for all eleven (BETA, DELTA, beta, delta, CAPCAP, CAP, CENTS, DEGREES, DEL, CBRT, DASHV); no listed name is all hexadecimal digits, so no code reads otherwise. Evidence: a sweep of every character literal of the 1,000 tracked `.fss`/`.fsi` files of `Library/`, `ProjectFortress/` and microGPT that hold a quotation mark, through `Parser.parseFileConvertExn` on the base's and the rung's classes: 1,727 literals read alike; the only differences are the rung's own three test files, refused before and read after (REPORT.md, "Old against new").
- `ZZ`'s `n CHOOSE k` is 0 where `k < 0`, or `n >= 0` and `k > n`, under walk and through its helper compiled (`nativeHelpers/simpleArbitraryPrecisionArith.java:174-192`), as the fixed widths answer and `basic-lib/basic-integers.tex`, "Integers", opr CHOOSE, gives. At a negative `n` and `k >= 0` it keeps the loop's answer, review-queue item 333's. Evidence: `tests/ChooseZZOutOfRangeWalk.fss`, `compiler_tests/ChooseZZOutOfRangeCompiled`; the probe of `choose` over `n` in -3..12 and `k` in -3..14: 152 values changed, each 1 to 0, 48 at `k < 0` (9 of them at a negative `n`) and 104 at `k > n >= 0`, none elsewhere.

## For FACTS

**A character past U+FFFF is one code point on both paths.** The parser reads it written as itself, alone or followed by its code; `Char`'s `asString`, `||` of a string and such a `Char`, and a `Writer`'s `write` of it give the whole character, at every valid code point, under walk and compiled; at an invalid code point each keeps one 16-bit unit. Source: `parser/Literal.rats:447-461`, `nodes_util/ExprFactory.java:687-712`, the four helpers. Test: `tests/CharLiteralSupplementary`, `tests/CharAsStringSupplementaryWalk`, `tests/ConcatenateCharSupplementaryWalk`, `tests/WriterCharSupplementaryWalk` and their compiled twins. Detail: `compile-ladder/rung-characters-past-ffff/REPORT.md`, "What changed and why".

Sentences of existing entries that the change makes false, each with the words that make it true:

- F-329: "A character past U+FFFF written as itself does not parse (row 924)." True: "A character past U+FFFF written as itself, alone or followed by its code, parses as that character." Its test list's `tests/XXXCharLiteralSupplementary` is now `tests/CharLiteralSupplementary`.
- F-323: "... `FlatString`'s `=` and `flatConcat` at a `Char` name new helpers that compute as their glue did, `flatConcat` past U+FFFF keeping the low 16 bits (row 872)." True: "... `flatConcat` at a `Char` past U+FFFF appending the whole character."
- F-314, title: "... name 18 new helpers of `nativeHelpers/`, which keep every value the glue classes gave and share no state." True: "... which keep every value the glue classes gave, but `ZZ`'s `CHOOSE` out of range, and share no state." Its sentence "`ZZ`'s `CHOOSE` keeps the 1 of walk's former glue `BigNum.choose` at `k < 0` or `k > n`, where the specification gives 0 (row 887)." True: "`ZZ`'s `CHOOSE` answers the specification's 0 at `k < 0`, or `k > n` for a natural `n`, where walk's former glue `BigNum.choose` gave 1."
- F-316: "On `ZZ`, `CHOOSE` answers 1 for `k < 0` or `k > n`, where the specification gives 0 (row 887, `tests/XXXChooseZZOutOfRangeWalk.fss`)." True: "On `ZZ` too, `CHOOSE` answers 0 for `k < 0`, or `k > n` at a natural `n` (`tests/ChooseZZOutOfRangeWalk.fss`); at a negative `n` it is review-queue item 333's." Its title may then read "on the five integer types `n CHOOSE k` answers 0 for `k < 0` or `k > n`" at a natural `n`.

## Ledger

No new row; no row's text changes. The rows that cite a file this rung edited and stay open, each for its triage class (`compile-ladder/plan-37/triage/`): 200, 376, 1120, 183 (`parser/Literal.rats`); 693 (`nodes_util/ExprFactory.java`); 857, 912 (`nativeHelpers/simpleChar.java`); 931 (`nativeHelpers/fileOps.java`); and the rows that cite `Specification/appendices/changes.tex` at other entries (405, 537, 538, 713, 893, 905 among them).

## Handover

Rung U of climb batch 37b closed rows 925, 924, 872, 915, 927 and 887: characters past U+FFFF are one code point in the parser and the four helpers on both paths, the short names that begin with two hexadecimal digits read, and `ZZ`'s `CHOOSE` is 0 out of range; testSystem and testQuick green, count 0 and distance 0 unchanged.

## Revival change

**The change.**

- The team's parser read one 16-bit unit as the character of a character literal (`parser/Literal.rats`, the single-character and redundant choices of `CharLiteralContent`, `a1:(!InvalidCharLiteralContent _)`), and `ExprFactory.makeCharLiteralExpr` took `s.charAt(0)`, so `'😀'` and `'😀 1f600'` were syntax errors on both paths. The tree now reads a surrogate pair as one character, `tests/CharLiteralSupplementary.fss` and `compiler_tests/CharLiteralSupplementaryCompiled.fss`. Reason: `basic/lexical-structure.tex`, "Character Literals": "The sequence of enclosed characters may be a single character ...", and a character literal "represents an abstract Unicode character"; the team's parser had a code of five or six digits for the same characters.
- The team's parser tried a hexadecimal code before the short names, so `'BETA'`, `'delta'`, `'CAP'`, `'DEL'` and seven more names that it lists were refused, "a hexadecimal character literal has fewer than four hexadecimal digits" (`parser/Literal.rats:198-200`, `:473-477` on the base). The names now read, `tests/CharLiteralShortName.fss`. Reason: the parser's own list of names, which no other rule reaches, and `appendices/ascii-to-unicode.tex`, "Converting Names of Unicode Characters and ASCII Shorthand".
- The team's walk wrote a `Char` past U+FFFF as its low 16 bits in `asString` (`FChar.getString`, `String.valueOf((char) val)`, with the team's comment "This needs to get fixed"), and the helper `simpleChar.charToString` likewise ("This implementation is incorrect for supplementary characters!"); `||` with a string and a `Writer`'s `write` kept 16 bits too. Each now gives the whole character, `tests/CharAsStringSupplementaryWalk.fss`, `tests/ConcatenateCharSupplementaryWalk.fss`, `tests/WriterCharSupplementaryWalk.fss` and their compiled twins. Reason: the team's own comments name the defect; measured, `char(66560).asString` equalled `char(1024).asString`.
- The team's walk answered 1 for `ZZ`'s `n CHOOSE k` at `k < 0` or `k > n` (`interpreter/glue/prim/BigNum.java`, `choose`, copied into `simpleArbitraryPrecisionArith.choose`). It now answers 0 there, `tests/ChooseZZOutOfRangeWalk.fss`. Reason: `basic-lib/basic-integers.tex`, "Integers", opr CHOOSE: "If n<0 or n>m, the result is 0", which the fixed widths' helpers already gave.

**Provenance.** Rows 925, 924, 872, 915, 927 and 887 of the gap ledger; fork U1 of climb batch 37's record, default taken; P-180; climb batch 37b, rung U.
