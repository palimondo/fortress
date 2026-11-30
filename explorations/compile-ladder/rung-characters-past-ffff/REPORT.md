# Rung U of climb batch 37b: characters past U+FFFF on both paths, and ZZ's CHOOSE

- problem: ledger rows 925, 924, 872, 915, 927 and 887, each NEGATIVE-VERIFIED with its reproducer; their `XXX` tests and `ProjectFortress/tests/CharAsStringSupplementaryWalk.fss:6-7` at the base 39d7718690.
- spec: `Specification/basic/lexical-structure.tex:797-931` ("Character Literals", rows 924, 925, 915, 927); `Specification/basic-lib/basic-integers.tex:641-643` (opr CHOOSE, row 887); row 872's row cites none, and the same section rules it, a `Char` "represents an abstract Unicode character" (`lexical-structure.tex:816-818`).
- precedent: `simpleChar.charToExprString` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleChar.java:23`), which already treats past U+FFFF by code point; `compiler/runtimeValues/FCharacter.java:21-24`, which writes a code point past U+FFFF whole; `simpleIntArith.intOverflowingChoose` (`nativeHelpers/simpleIntArith.java:218`) for CHOOSE's 0.
- deviation: the four helpers keep today's one 16-bit unit at an invalid code point (fork U1; row 857 lets `char(-1)` exist), where `FCharacter.toString` builds from `int[]`; `ZZ`'s CHOOSE answers 0 at `k < 0` also for a negative `n`, as the brief's rule reads, while a negative `n` with `k >= 0` keeps the loop's answer (review-queue item 333); none else.
- historical: `ProjectFortress/src/com/sun/fortress/parser/Literal.rats`, `nodes_util/ExprFactory.java`, `nativeHelpers/simpleChar.java`, `nativeHelpers/simpleConcatenate.java`, `nativeHelpers/fileOps.java`, `nativeHelpers/simpleArbitraryPrecisionArith.java`, `interpreter/evaluator/values/FChar.java`, `Specification/appendices/changes.tex` (each exists at a874948ac; the clone is not shallow).

One launch worked this rung: the worktree did not exist at the start.

## What changed and why

Six rows, one commit each, in the section's order, each test seen failing through the harness on the base's code before its fix was built, and passing after.

| row | commit | fix, by file and member | test (walk; compiled) |
|---|---|---|---|
| 925 | ca495f18a4 | `parser/Literal.rats`, `CharLiteralContent`: `UnicodeCharLiteralContent` moved from the second choice to after the last name (`:446`), so `UnicodeHexChar`'s `ErrorProduction2` no longer commits on the two hexadecimal digits that eleven names begin with | `tests/CharLiteralShortName.fss` (promoted from `XXXCharLiteralShortName`); `compiler_tests/CharLiteralSupplementaryCompiled` (its last two asserts) |
| 924 | dce46e7861 | `parser/Literal.rats`, `CharLiteralContent`: a redundant choice and a single-character choice over the new `SupplementaryCharacter` (a high and a low surrogate, `:459-461`), the redundant check against `a1.codePointAt(0)` (`:447-448`), and the error production taking a pair too (`:451`); `nodes_util/ExprFactory.java`, `makeCharLiteralExpr(Span, String)`: a text of one code point reads by `codePointAt(0)`, and the 'character, space, code' form by its first code point (`:694-707`) | `tests/CharLiteralSupplementary.fss` (promoted from `XXXCharLiteralSupplementary`); `compiler_tests/CharLiteralSupplementaryCompiled` |
| 872 | d68f4aa0c3 | `nativeHelpers/simpleChar.java`, `charToString`, and `interpreter/evaluator/values/FChar.java`, `getString`: `new String(Character.toChars(x))` where `Character.isValidCodePoint(x)`, else today's `(char)` form | `tests/CharAsStringSupplementaryWalk.fss` (rewritten); `compiler_tests/CharAsStringSupplementaryCompiled` |
| 915 | df6454ddaa | `nativeHelpers/simpleConcatenate.java`, `nativeConcatenateChar`: guarded as row 872's | `tests/ConcatenateCharSupplementaryWalk.fss` (new); `compiler_tests/ConcatenateCharSupplementaryCompiled` |
| 927 | a077e1ae5c | `nativeHelpers/fileOps.java`, `jbwWriteChar`: `w.write(new String(Character.toChars(c)))` through `FortressBufferedWriter.write(String)`, guarded as row 872's, else `w.write(c)` | `tests/WriterCharSupplementaryWalk.fss` (promoted from `XXXWriterCharSupplementaryWalk`); `compiler_tests/WriterCharSupplementaryCompiled` |
| 887 | a0c67c8125 | `nativeHelpers/simpleArbitraryPrecisionArith.java`, `choose`: returns `BigInteger.ZERO` where `k < 0`, or `n >= 0` and `k > n`, before the loop; the comment above it now says so (`:174-178`) | `tests/ChooseZZOutOfRangeWalk.fss` (promoted from `XXXChooseZZOutOfRangeWalk`); `compiler_tests/ChooseZZOutOfRangeCompiled` |

The build regenerates `parser/Fortress.java`, `parser/preparser/PreFortress.java` and `parser/templateparser/TemplateParser.java` from the grammar; the commits of rows 925 and 924 carry them as the build wrote them. Appendix I's sentence on row 924 is replaced in dce46e7861 (below). The commit of the record files also adds four programs to `explorations/compile-ladder/gate/suite-compiled.tsv` (step 10, below).

Rows 927 and 887 were built in one build (build5) and tested on it; their commits are separate and touch separate files. Between d68f4aa0c3 and df6454ddaa, `compiler_tests/NativeHelperFamilyFloatMixedCompiled.fss:76-77` (`sConcatChar(...longI)` against `sConcat(..., cToString(longI))`) does not hold, since row 872 made `charToString` whole before row 915 made `nativeConcatenateChar` whole; it holds again at df6454ddaa and at the head.

## The failing runs and the passing runs

Each failing run went through the harness before the row's fix was first built: row 925's on the tree's seeded build of the base; the others on the old code, `/home/user/fortress-base37b` through its `harness-one.sh` (walk) and `explorations/coordinator/tools/old-fortress.sh ... junit` (compiled), as `worktrees.md` gives it.

Row 925, 05:32:16, `explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-characters-past-ffff/h1 ProjectFortress/tests/CharLiteralShortName.fss`:

    Expected failure: CharLiteralShortName red: FAILURES!!! with 1 failure, the parser's 'Syntax Error: a hexadecimal character literal has fewer than four hexadecimal digits' at 'BETA'
    tmp/rung-characters-past-ffff/h1/tests/CharLiteralShortName.fss:6:11:
        Syntax Error: a hexadecimal character literal has fewer than four hexadecimal digits.
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

Row 924 walk, 05:35:37, `FORTRESS_HOME=/home/user/fortress-base37b /home/user/fortress-base37b/explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-characters-past-ffff/old-harness $PWD/ProjectFortress/tests/CharLiteralSupplementary.fss`:

    Expected failure: CharLiteralSupplementary red on the old code: FAILURES!!! with 1 failure, a Syntax Error at the literal '😀' and at '😀 1f600'
    .../old-harness/tests/CharLiteralSupplementary.fss:6:12:
        Syntax Error
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

Row 924 compiled, 05:39:15, `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base37b $PWD/tmp/old-caches junit $PWD/ProjectFortress/compiler_tests/CharLiteralSupplementaryCompiled.test`. The parser stops at the first error, so the line names the emoji only, not also `'BETA'` as the expected line said:

    Expected failure: CharLiteralSupplementaryCompiled on the old code: FAILURES!!!, its link reports the Syntax Error at '😀' and the hexadecimal error at 'BETA'
        Syntax Error
    File CharLiteralSupplementaryCompiled.fss has 1 error.
    FAILURES!!!
    Tests run: 2,  Failures: 2,  Errors: 0

Row 872 walk, 05:40:41, the old code's harness on `tests/CharAsStringSupplementaryWalk.fss`:

    Expected failure: CharAsStringSupplementaryWalk red on the old code: FAILURES!!! 1 failure, the assertion 'asString of U+10400 is that character' failing with the string of U+0400
    FAIL: J1/0:Ѐ =/= J2/0:𐐀; asString of U+10400 is that character
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

Row 872 compiled, 05:41:05, `old-fortress.sh ... junit .../CharAsStringSupplementaryCompiled.test`:

    Expected failure: CharAsStringSupplementaryCompiled on the old code: FAILURES!!! 1 failure, its run reports the failed assertion 'asString of U+10400 is that character'
    . run .../CharAsStringSupplementaryCompiled (777ms) FAIL:  ? =/= ?; asString of U+10400 is that character
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

Row 915 walk, 05:41:53, the old code's harness on `tests/ConcatenateCharSupplementaryWalk.fss`:

    Expected failure: ConcatenateCharSupplementaryWalk red on the old code: FAILURES!!! 1 failure, 'FAIL: ... x =/= ... x😀; || of a string and U+1F600', the low 16 bits U+F600 appended
    FAIL: J2/0:x =/= J3/0:x😀; || of a string and U+1F600
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

Row 915 compiled, 05:42:06, `old-fortress.sh ... junit .../ConcatenateCharSupplementaryCompiled.test`:

    Expected failure: ConcatenateCharSupplementaryCompiled on the old code: FAILURES!!! 1 failure, its run reports the failed assertion '|| of a string and U+1F600'
    . run .../ConcatenateCharSupplementaryCompiled (889ms) FAIL:  x? =/= x?; || of a string and U+1F600
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

Rows 927 and 887 walk, 05:42:22, the old code's harness on `tests/WriterCharSupplementaryWalk.fss tests/ChooseZZOutOfRangeWalk.fss`:

    Expected failure: WriterCharSupplementaryWalk red on the old code: 'FAIL: ... =/= ...😀; the character U+1F600 read back', the file holding U+F600
    Expected failure: ChooseZZOutOfRangeWalk red on the old code: 'FAIL: ...1 =/= ...0; ZZ 3 CHOOSE 5 is 0'
    FAIL: J1/0: =/= J2/0:😀; the character U+1F600 read back
    FAIL: J1/0:1 =/= J1/0:0; ZZ 3 CHOOSE 5 is 0
    Tests run: 2,  Failures: 2,  Errors: 0

Rows 927 and 887 compiled, 05:42:57, `old-fortress.sh ... junit .../WriterCharSupplementaryCompiled.test .../ChooseZZOutOfRangeCompiled.test`:

    Expected failure: WriterCharSupplementaryCompiled on the old code: its run fails the assertion 'the character U+1F600 read back'
    Expected failure: ChooseZZOutOfRangeCompiled on the old code: its run fails the assertion 'ZZ 3 CHOOSE 5 is 0', 1 =/= 0
    . run .../WriterCharSupplementaryCompiled (679ms) FAIL:  the character U+1F600 read back
    F. run .../ChooseZZOutOfRangeCompiled (593ms) FAIL:  1 =/= 0; ZZ 3 CHOOSE 5 is 0
    Tests run: 4,  Failures: 2,  Errors: 0

The passing runs, each on the build that holds its fix (the last, build5, is the head's code, a0c67c8125):

- 925: `harness-one.sh ... tests/CharLiteralShortName.fss tests/testCharLiteral.fss`: `OK (2 tests)`.
- 924: `harness-one.sh ... tests/CharLiteralSupplementary.fss tests/CharLiteralShortName.fss tests/testCharLiteral.fss tests/CharExprStringReadBack.fss tests/NativeHelperFamilyCharWalk.fss`: `OK (5 tests)`; `ONE_JVM=1 .../junit.sh lit ProjectFortress/compiler_tests CharLiteralSupplementaryCompiled.test NativeHelperFamilyCharCompiled.test`: `OK (4 tests)`.
- 872: `harness-one.sh ... tests/CharAsStringSupplementaryWalk.fss tests/NativeHelperFamilyCharWalk.fss tests/CharExprStringReadBack.fss tests/StrictEquivalenceRuleWalk.fss`: `OK (4 tests)`; `junit.sh s872 ... CharAsStringSupplementaryCompiled.test ConcatenateCharSupplementaryCompiled.test NativeHelperFamilyCharCompiled.test CharLiteralSupplementaryCompiled.test`: `OK (8 tests)`.
- 915: `harness-one.sh ... tests/ConcatenateCharSupplementaryWalk.fss tests/NativeHelperFloatMixedWalk.fss`: `OK (2 tests)`; `junit.sh s915 ... ConcatenateCharSupplementaryCompiled.test NativeHelperFamilyFloatMixedCompiled.test`: `OK (4 tests)`.
- 927 and 887: `harness-one.sh ... tests/WriterCharSupplementaryWalk.fss tests/ChooseZZOutOfRangeWalk.fss tests/PowChooseLcmRungE.fss tests/ChooseZZ32Walk.fss tests/ChooseZZ64Walk.fss`: `OK (5 tests)`; `junit.sh s927 ... WriterCharSupplementaryCompiled.test ChooseZZOutOfRangeCompiled.test NativeHelperFamilyWriterCompiled.test NativeHelperFamilyDivisorsCompiled.test`: `OK (8 tests)`.

## The whole suites, the stages and the compiled suite, on a0c67c8125

- `ant testSystem`: `BUILD SUCCESSFUL`, `Total time: 9 minutes 49 seconds`; its shards 232, 226, 223 and 235 tests, `Failures: 0, Errors: 0` each (916 in all).
- `ant testQuick`: `BUILD SUCCESSFUL`, `Total time: 12 minutes 30 seconds`; its tracks 86, 263 and 1888 tests, `Failures: 0, Errors: 0` each.
- The count stage (`explorations/coordinator/tools/checker-count/run.sh`), started after the last code commit: its table is identical to `explorations/compile-ladder/climb-batch-37/gate/checker-count.txt` (`diff` printed nothing); `FortressLibrary 0`, `#total 0`, `#crash none`.
- The distance stage (`explorations/coordinator/tools/distance/run.sh`), started after the last code commit: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-37/gate/distance.txt tmp/.../distance-postedit.txt` printed `DISTANCE SAME   0`; the tables differ only in `#seconds` (603 against 196) and `#machine` (load at start 11.29 against 0.58), the machine shared with the batch. `dist-post/errors.tsv` holds its header only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.
- The interpreter's suite on the compiled path: `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-characters-past-ffff/suite-list.tsv - tmp/rung-characters-past-ffff/suite tmp/rung-characters-past-ffff/suite-out`, over the five new or promoted programs under both libraries and the listed `tests/CharAsStringSupplementaryWalk.fss` (one), whose assertions changed:

      tests/CharLiteralShortName.fss	one	listed	PASS
      tests/CharLiteralSupplementary.fss	one	listed	PASS
      tests/ConcatenateCharSupplementaryWalk.fss	one	listed	PASS
      tests/ChooseZZOutOfRangeWalk.fss	one	listed	PASS
      tests/CharAsStringSupplementaryWalk.fss	one	listed	PASS

  `CharLiteralShortName` and `CharLiteralSupplementary` passed under the prelude too; `ConcatenateCharSupplementaryWalk` and `ChooseZZOutOfRangeWalk` failed to compile under the prelude, and `WriterCharSupplementaryWalk` under both (its `File`/`Writer` apis). The four that pass under the one library join `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`; the listed `CharAsStringSupplementaryWalk` still passes. The run's own `EXIT=1` counts the four prelude or Writer failures of the programs that my list gave as listed; none of them is on the gate's list.

The demos and the microGPT checks are the gather's and the commit stage's (brief).

## Where the fix belongs, and the precedent

`explorations/coordinator/map/spec-to-implementation.md` and `modules-and-phases.md` put a literal's character in the parser (`parser/Literal.rats`) and the tree's construction (`nodes_util/ExprFactory.java`), which both paths run; the helpers in `nativeHelpers/`, which both libraries bind (`FortressBuiltin.fss:405-407`, `CompilerBuiltin.fss:233`, `:302`, `Library/FlatString.fss:94-95`, `Library/FortressLibrary.fss:1256-1257`, `:2078`), and walk's own `FChar.getString`, which walk's glue reaches (`glue/prim/Char.java:173`). The precedent for a code point's text past U+FFFF is `simpleChar.charToExprString` and the compiled `FCharacter.toString` (`compiler/runtimeValues/FCharacter.java:21-24`, and its `src-one` copy, which needed no change); for CHOOSE's 0, `simpleIntArith.intOverflowingChoose`'s first line (`nativeHelpers/simpleIntArith.java:218`), which the other fixed widths' helpers share. In `simpleChar.java` the other `(char)` sites are each guarded by `x <= 0xFFFF` in `charToExprString`; in `simpleConcatenate.java` there is one char site, and in `fileOps.java` one write of a `Char`.

## What the specification settles

- Rows 924 and 925: `lexical-structure.tex`, "Character Literals": "The sequence of enclosed characters may be a single character ..., a sequence of four or more hexadecimal digits ..., a single character as above, followed by a space and ... its code point", "a sequence of ASCII characters that would be converted ... to a single Unicode character"; a literal "represents an abstract Unicode character".
- Rows 872, 915, 927: the same section's abstract Unicode character; nothing gives a 16-bit reading.
- Row 887: `basic-integers.tex:641-643`: "it computes the binomial coefficient m CHOOSE n = m!/(n! (m-n)!). If n<0 or n>m, the result is 0." A negative `m` the text leaves to "defined only for natural number types": review-queue item 333.

## Old against new

- Every character literal of the tree, through the parser of each: `tmp/.../sweep/CharSweep.java` parses each of the 1,000 tracked `.fss`/`.fsi` files of `Library/`, `ProjectFortress/` (the library, every test folder) and microGPT that hold a quotation mark or a backquote with `Parser.parseFileConvertExn`, and prints each `CharLiteralExpr`'s position, text and code point, run with the base build's class path and the rung's. Old: `OK 960 ERR 40 LIT 1727`; new: `OK 963 ERR 37 LIT 1735`. `diff` of the two: only `compiler_tests/CharLiteralSupplementaryCompiled.fss`, `tests/CharLiteralShortName.fss` and `tests/CharLiteralSupplementary.fss`, refused by the old parser and read by the new (`😀 128512`, `😀 1f600 128512`, `Β 914`, `δ 948`). No literal of the library or another test reads otherwise.
- The helpers below U+10000: `tmp/.../helpers/HelperProbe.java` hashes `charToString(x)`, `nativeConcatenateChar("a", x)`, `FChar.make(x).getString()` and the bytes that `jbwWriteChar` writes for each `x` of a range, on each class path. Over -70000..65535 and over 1114112..1200000 the old and the new digests are equal; over 65536..1114111 all four differ. So no helper's value changed for a character below U+10000, nor at an invalid code point.
- `choose` over `n` in -3..12 and `k` in -3..14 on each class path: 152 values changed, each 1 to 0: 39 at `k < 0` and `n >= 0`, 9 at `k < 0` and `n < 0`, 104 at `k > n >= 0`; none elsewhere.

## Sentences of the specification made false

- `Specification/appendices/changes.tex:5156-5158` (the base's `:5155-5159`), in the entry on `asExprString`, edited by this rung. Before: "The parser departs from the text in one case: it reads a single 16-bit unit as the character of a character literal, so it refuses a character past U+FFFF written as itself, alone or followed by its code (row~924); \VAR{asExprString} writes the code alone there." After: "The parser reads a character past U+FFFF written as itself, alone or followed by its code, as that one character; \VAR{asExprString} writes the code alone there, which reads back as the same character."
- `grep -rn '~925\|~924\|~872\|~915\|~927\|~887' Specification --include=*.tex` printed, on the base, only `changes.tex:5159`, the sentence above, which this rung replaced; on the head it prints nothing. The same entry's sentence "every literal that the parser read before reads as the same character" (`:5151-5152`) stays true, by the sweep above.
- No other sentence: a grep of `Specification/` for `16-bit`, `U+FFFF`, `supplementary`, `CHOOSE` and the helpers' names finds no claim that the change makes false.

## Points to report

- Each row's fix by file and member: the table above (reversible).
- Each test failing on the base and passing after, under walk and compiled: above. Promoted: `XXXCharLiteralShortName` to `CharLiteralShortName`, `XXXCharLiteralSupplementary` to `CharLiteralSupplementary`, `XXXWriterCharSupplementaryWalk` to `WriterCharSupplementaryWalk`, `XXXChooseZZOutOfRangeWalk` to `ChooseZZOutOfRangeWalk`. No `XXX` test was added.
- No row turned out not to be small.
- Lines of tests whose asserted value changed:
  - `ProjectFortress/tests/CharAsStringSupplementaryWalk.fss:6-7`. Before: `assert(char(66560).asString = char(1024).asString, true, "asString of U+10400 is that of U+0400")`, `assert(char(128512).asString = char(62976).asString, true, "asString of U+1F600 is that of U+F600")`. After: `assert(char(66560).asString, "𐐀", "asString of U+10400 is that character")`, `assert(char(128512).asString, "😀", "asString of U+1F600 is that character")`; its comment line likewise.
  - `ProjectFortress/tests/NativeHelperFloatMixedWalk.fss:57-58`. Before: `assert(flatConcat("a", char(66560)) = ("a" || char(1024).asString), true, "row 872: flatConcat at U+10400 appends U+0400, its low 16 bits")`. After: `assert(flatConcat("a", char(66560)) = ("a" || char(66560).asString), true, "flatConcat at U+10400 appends the whole character")`.
  - `ProjectFortress/compiler_tests/NativeHelperFamilyFloatMixedCompiled.fss:74-75`. Before: `assert(sEquals(sConcatChar("a".asJavaString, longI), sConcatChar("a".asJavaString, low)), "nativeConcatenateChar past U+FFFF appends the low 16 bits, as the glue does")`. After: `assert(NOT sEquals(...same...), "nativeConcatenateChar past U+FFFF appends the whole character, not its low 16 bits")`. Its next assertion (`:76-77`, against `cToString(longI)`) is unchanged and holds.
- Walk's suite, testQuick and the two stages on a0c67c8125: above; the gate's compiled list gains four programs.
- The sentence of the specification made false: `changes.tex:5156-5158`, above.
- Open rows that cite a file edited, beyond the section's, each staying for its triage class (`compile-ladder/plan-37/triage/`; fork X3): 200 (medium), 376 (medium), 1120 (decision), 183 (large) cite `parser/Literal.rats`; 693 (medium) `nodes_util/ExprFactory.java`; 857 (decision), 912 (large) `nativeHelpers/simpleChar.java`; 931 (medium) `nativeHelpers/fileOps.java`; and every row citing another entry of `Specification/appendices/changes.tex` (405, 537, 538, 713, 893, 905 and others), outside this rung's clause.
- Files edited beyond those named: `parser/preparser/PreFortress.java`, generated from the grammar beside the two that the section names; `tests/NativeHelperFloatMixedWalk.fss` and `compiler_tests/NativeHelperFamilyFloatMixedCompiled.fss`, one assertion each, which pinned row 915's low 16 bits; `explorations/compile-ladder/gate/suite-compiled.tsv`, as step 10 of the brief asks.
- Reserved points: a model line: none. A character literal of the library or a test that the parser reads otherwise than before: none but the rung's three test files (sweep above). A value of a native helper that changed for a character below U+10000: none (probe above).

None of these holds the push: each is reversible, and none acts against a decision on record.

## Decisions

1. The hexadecimal choice of `CharLiteralContent` goes after the last name (`Literal.rats:446`), not just after the eleven names, nor by a lookahead `!(Name)` before `UnicodeCharLiteralContent`, nor by making `ErrorProduction2` fail for a name. Evidence: fork U1 ("the short names are read before a hexadecimal code"); no listed name is all hexadecimal digits, so a code cannot be read as a name, and the sweep shows every literal reading alike.
2. A surrogate pair is a new production, `SupplementaryCharacter`, used in its own redundant and single-character choices before the one-unit choices, not a change of `_` or of `InvalidCharLiteralContent`. Evidence: Rats' `_` is one Java `char`; the one-unit choices and their `(int) a1` check stay as the team wrote them for the BMP. The error production takes a pair or one unit, so a supplementary character with a wrong code still gets the redundant literal's message.
3. `makeCharLiteralExpr` reads a one-code-point text by `codePointAt(0)` and the redundant form by its first code point's width, not by a new parser field. Evidence: the brief's way (ExprFactory, "whose n == 2 case today falls to Integer.parseInt"); a two-digit hexadecimal text, which the error production leaves, still falls to `parseInt` as before.
4. Each helper writes `new String(Character.toChars(x))` where `Character.isValidCodePoint(x)`, and today's form otherwise; not `Character.toString(int)` (which throws on an invalid code point) nor `new String(int[], 0, 1)` as `FCharacter` does (which throws too). Evidence: fork U1; row 857 lets `char(-1)` exist, and the probe shows the old value kept at invalid code points.
5. `jbwWriteChar` writes the string through `FortressBufferedWriter.write(String)`, not a new `write` overload in `FortressBufferedWriter`. Evidence: the brief's way; `FortressBufferedWriter` is runtime code that the section does not name.
6. `choose` returns 0 at `k < 0` whatever `n`, and at `k > n` only for `n >= 0`. Evidence: fork U1's rule, "0 where `k < 0`, or `n >= 0` and `k > n`"; a negative `n` with `k >= 0` stays review-queue item 333's.
7. A compiled twin for rows 924 and 925, which the section asks only for 872 and 915, since the parser is a phase both paths run (SKILL.md, "How a program runs"); the twin of rows 927 and 887 binds the helper itself, since the prelude's `Writer` and `ZZ` reach them only through those bindings (`compiler.md`, "Natives").
8. `NativeHelperFloatMixedWalk.fss:57-58` and `NativeHelperFamilyFloatMixedCompiled.fss:74-75` are respelled to the whole character, keeping their assertion, not deleted. Evidence: `tests-writing.md`, "keep every assertion".
9. Rows 927 and 887 share one build and are committed separately; a build per row would have cost a library order each with no other check gained, since their files and tests do not meet.

## Defects and their homes

- Rows 925, 924, 872, 915, 927, 887: home 1, repaired by this change, each with its plain gated test (and compiled twin) named above.
- No new defect was measured.

## Commands worked out

- The literal sweep: `javac -cp "$(FORTRESS_HOME=$PWD bin/fortress_classpath)" CharSweep.java`, then `java -cp "cls:$(FORTRESS_HOME=<tree> <tree>/bin/fortress_classpath)" CharSweep files.txt` for the base build and for the rung's tree; it parses each file with `com.sun.fortress.compiler.Parser.parseFileConvertExn` and prints every `CharLiteralExpr` by a `NodeDepthFirstVisitor_void.forCharLiteralExprDoFirst`.
- The helper probe: the same class paths, `HelperProbe <lo> <hi> [choose]`.
