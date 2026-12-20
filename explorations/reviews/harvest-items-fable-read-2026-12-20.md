<!-- Fable review of `explorations/reviews/harvest-items-2026-12-20.md` (`f8823eb5f1`), the research that settles review-queue items 663 to 669 and 319, the prelude's designs that the harvest left undecided, under the curator's rule of 10:0x UTC on 2026-12-20: every default stands (the carries of `<<<`, the averages, `MINNUMMAX` and `MINMAXNUM`, the constants, the character names and `String`'s three methods; the declines of `<<` and `>>` and of `IntegerDomainError`, his by P-37; nothing carried from `CompilerSystem`), with corrections: the decline of `<<` and `>>` rests on P-69 alone, since the specification classes `<<<` as a chaining comparison as it classes `<<` and the one-name reason cuts both ways; the operators appendix is part of the carrying rung's specification work; item 668's four isolate directionalities are the revival's addition; item 669's change of `indexOf` is a step of its own; and the probe programs were not committed. Written 2026-12-20 by a fresh Fable 5.1 reader on `main` at `f8823eb5f1` and after, read-only: no transcript read, no file edited; committed beside its report, its text unchanged, when the coordinator recorded the research. -->

# Fable review: `explorations/reviews/harvest-items-2026-12-20.md`

Reviewed 2026-12-20 by a fresh Fable reader, read-only, on `main` at the report's commit `f8823eb5f1` and after. No transcript was read. Every quote of the curator in the report was checked against the record file that the report cites (POSITIONS, POSITIONS-history, HELD, the review queue, FACTS); none rests on a transcript alone.

## Verdicts

| item | report's default | verdict | strongest reason |
|---|---|---|---|
| 663 `<<<` | carry at nine types | **stands** | the one library has no checked fixed-width shift; `<<<` is the specification's `shift` made fixed-width under P-73's raising rule, over helpers that already exist (`simpleIntArith.java:379-393`, `simpleLongArith.java:354-367`). Three points below to settle at the rung's briefing, none changing the verdict. |
| 663 `<<`, `>>` | decline, his word | **stands** | P-69: the curator chose the count rule of the library's shifts after a survey (POSITIONS-history.md:1684); the prelude's `<<` has Java's other rule, so a carry puts two left shifts with two count rules in one library. The report's two auxiliary reasons are weak (below) and should not be given to him as reasons. |
| 664 averages | carry, one body in `Integral` | **stands** | the rule is stated in Steele's commit message (`4180a0dace`), the library's own midpoints are written `(hi+lo) DIV 2`, and `Integral` already holds bodies of this kind (`MINNUM`, `odd`, `even`, `FortressLibrary.fss:781-784`). |
| 665 `MINNUMMAX`, `MINMAXNUM` | carry on `RR64`, `RR32` | **stands** | P-27, not P-26: the one library's own comment names the two lattices (`FortressLibrary.fsi:382-384`, `FortressBuiltin.fsi:116-118`) and holds the ordered pair of neither. |
| 666 constants | carry at eight widths, getters kept | **stands** | a bound needs no value of its type; the getters exist on two of eight types; `AverageTest` has no import line, and `FortressLibrary` is default-imported under the one library (`WellKnownNames.java:50-51`, `:140-141`), so the test runs as written. |
| 667 `IntegerDomainError` | decline, his word | **stands** | nothing raises it: a grep of the tree outside `explorations/` finds only the prelude's declaration and eight placeholder throws in `BirdyLib`, each "Yeah, right!". |
| 668 character names | carry, completed to JDK 25 | **stands, with a label** | they name the numbers that `Char`'s `getType` and `getDirectionality` already answer; the four isolate names are the revival's addition, not a carried design, and must be reported as such (below). |
| 669 string methods | carry, `indexOf` first | **stands** | they complete Steele's own four-method family, of which the one library has his first half (`9fadbf62e6`). The `indexOf` change is coherent but outside the item: split it, as the report itself offers. |
| 319 `CompilerSystem` | carry nothing | **stands** | `getProperty` is the same `ProjectProperties.get` in both (`systemOps.java`, `stringOps.java:80-83`); `args`'s store is H6, decided by P-84; `System` has `programName`, `getEnvironment`, `toDirectoryName` and the `FlatString` overloads besides. |

## What was checked and found right

- Every commit the report names exists with the author, date and parentless status it states: `4180a0dace`, `e177c3e2c2`, `da52915878` and `30ca1d8c7c` are parentless snapshots; `304f2743af`, `49fdd2bad1`, `2f5eb0a16e`, `655e65d530`, `9fadbf62e6`, `f637064e31`, `6eeaa1828a`, `508b7cadc2`, `24717d4adf`, `1d2680d4d4`, `dc41d50003`, `e700b442d9`, `8ff5cb7ffd`, `6a63980bb1`, `f6e24650e7` are not. `StringTest1` was never committed (`git log --all` prints nothing).
- Every file:line of the prelude, the one library, the helpers, the specification and the tests that I opened holds what the report says: the shifts and averages (`CompilerBuiltin.fss:550`, `:571-574`, `:634-657`, `:723-748`), the pairs (`:915-916`), the string methods (`:442-447`, api `:45-49`), the error (`:1562-1564`), the constants and the 53 names (`CompilerLibrary.fss:643-713`), the masking helpers (`simpleIntArith.java:352-366`), `Integer.test`'s nine programs, the lattice comment, `Integral`'s abstract `LSHIFT`/`RSHIFT` at `AnyIntegral`, the getters on `ZZ32` and `ZZ64` only, `Indexed.indexOf`'s parallel `for`, `FlatString`'s override, `upto`/`beyond`, `Range`'s `<<`/`>>`, `ZZ`'s `shift`, and the appendix rows for ≪, ⋘, ≫, ⋙ in both the revised and the frozen `operators.tex`.
- `ShiftTest`: 50 lines of `<<<`, 60 of `<<`/`>>` (110 lines match `<<` or `>>`, 50 of them `<<<`). The counts 3 and 17 are used on 32-bit values and 43 only on 64-bit values, so the report's claim that every `<<`/`>>` value holds under P-69 after respelling is right. `ShiftTest2:103-122` asserts the modulo rule itself, as stated. `IntegralOpsRungN.fss` has exactly six comparisons of `LSHIFT`/`RSHIFT` with `<<`/`>>`.
- `String` inherits `Indexed`'s `indexOf` body: `DelegatedIndexed`, which `String` also extends, declares no `indexOf` (`FortressLibrary.fsi:1607-1618`), the delegating body at `FortressLibrary.fss:4466` is `ReversedIndexed`'s, and `Library/String.fss` holds no `indexOf`. So the report's section 9.3 is right, as a reading.
- `CompilerSystem`'s history: the 2009 api's "massive hack" comment and the 2012 `System.fsi` with `getProperty` are as quoted (`git show 508b7cadc2:Library/CompilerSystem.fsi`, `git show 30ca1d8c7c:ProjectFortress/LibraryBuiltin/System.fsi`). 29 files name `CompilerSystem` today, as the report counts.
- The curator's words: the 10:0x rule (`HELD.md:7`), P-37's two quotes, the 12:31 doubt (review-queue item 319; F-293), and P-69's "agreed with the above" at 17:12 UTC on 2026-09-22 (`POSITIONS-history.md:1684`) all read as quoted. No quote in the report needs a transcript check for this review's purpose; the one that carries the most weight, the P-69 agreement, is the one to check if the decline of `<<` is ever disputed, since the decline hangs on his having chosen the count rule knowingly against Java's.
- The harvest's own view (`prelude-harvest/REPORT.md`, D3) named `<<<` and the averages "the strongest" of D3, which the report's split of item 663 follows.
- The default imports under the one library are `FortressLibrary`, `FortressBuiltin` and `AnyType`, so the names placed "beside `Char`" in `FortressBuiltin` and the constants in `FortressLibrary` are visible to a program without an import line.

## Findings

### F1. The probe programs are not in the tree, and their worktree is gone (medium)

The report's commit landed only the report and its INDEX line (`git show --stat f8823eb5f1`). `/home/user/fortress-harvestprobe/tmp/` does not exist. So P1, P2 and P3 survive only as excerpts in "Receipts", and their PASS lines cannot be checked. P-205 asks that a complex rung be briefed from a design "prototyped by probes"; the `fortress-repo` skill says a probe's programs are not scratch. Consequence: the carrying rungs' workers must rewrite the probes, and the planner has no file to put in a brief. Ask the Opus worker, if still reachable, to commit the three programs and the run logs under `explorations/reviews/harvest-items-2026-12-20/`; otherwise the rung's brief should say the probes are to be rewritten from the receipts. The verdicts do not depend on the probes: each carry has a text source and a code source, and the probes only confirm bodies that are plain.

### F2. The specification and the parser class `<<<` as a chaining comparison, exactly as they class `<<` (medium; item 663)

The report (sections 3.3, 11.A) gives the appendix's classification of `<<` as "much less than" as a reason against `<<`. The same rows class `<<<` as ⋘ "very much less than" (`Specification/appendices/operators.tex:457-476`), and the parser's chain sets are built from the same list: `Operators.java`'s `encoded_less_than_operators` holds `<`, `<<`, `<<<` and `<=`, and `PrecedenceMap.buildChainSets` unions it with the equivalence operators. So `a <<< b = c` parses as a chain, as `a << b = c` does; the team's tests parenthesise both for the same reason. Three consequences:

- The classification is no reason to decline `<<` while carrying `<<<`. Drop it from the plain lines for the curator (11.A), or state it for both glyphs. The decline still stands on P-69 alone.
- The carrying rung's specification work is not only `basic-integers.tex`: the operators appendix must say that `<<<` is a shift (or that the revival takes it out of the comparison rows), else the revised specification contradicts the library it typesets.
- The hazard is not silent: a single-link chain is an operator application, and a longer chain applies `AND` to a non-Boolean, a type error compiled and a failed dispatch under walk. Walk already runs a chain-classed glyph as a binary operator: `tests/RangeTest.fss:95-98` uses `Range`'s `>>`.

### F3. "One operation, one name" cuts against the report's own ZZ proposal (low; item 663)

The report cites P-188 for "one operation, one name" against `<<` beside `LSHIFT`. Its carry gives `ZZ` an `opr <<<` whose body is `shift(self, b)`, and the revised specification already says that on ℤ `LSHIFT` is `shift` (`basic-integers.tex:80-82`, `:770-771`). So on `ZZ` one operation would have three names. P-188's precedent therefore does not decide item 663 either way; the decline rests on P-69's count rule, which is enough. An alternative the report does not list: carry the checked fixed-width shift under the specification's own name, `shift`, extended from `ZZ` to the eight fixed widths, and leave the glyph with the prelude. Its cost is the respelling of `ShiftTest`'s 50 `<<<` lines and `IntSemanticsRungB.fss:155-156`; its gain is no shift on a comparison glyph and no third name on `ZZ`. The report's default, the glyph, is defensible: the team's tests use it, and `shift` in the specification is a method of ℤ, not an operator. But the choice should be made knowingly in the rung's brief, not inherited.

### F4. A sentence of 3.1 misstates `<<<`'s rule (nit; item 663)

"A negative count shifts right, and a count beyond the width gives 0 or the sign." `intShift` returns the sign only for a count below -31; for a positive count above 31 it returns 0 only when the value is 0, and raises `IntegerOverflow` otherwise (`simpleIntArith.java:379-393`; the same in `longShift`). The table row and section 3.5 state it right. Fix the sentence before FACTS carries it (hand-over 1).

### F5. P-26 is thin for items 665, 668 and 669; the carries rest on P-27 and his "best of both worlds" (low)

P-26 counts code as a decision where the team "built it alike for all its types, or stated its rule in a commit message, a comment or the checker". `MINNUMMAX` and `MINMAXNUM` exist on one type with no stated rule (the commit message of `da52915878` names neither); the character names and the three string methods have no stated rule, only their text. The harvest's own narrower test (`prelude-lens.md`, cited in `prelude-harvest/REPORT.md`, "Decisions", 2) would drop H13 and H15 to H17. The report's real ground for these three carries is P-27, the library's own pattern (the lattice comment; `getType` and `getDirectionality`; `upto` and `beyond`), plus his words "I want unified best of both worlds". The verdicts hold on that ground. The report should say so, and not call them "the team's later word" under P-26 where P-26's test is not met (sections 5.4, 8.4, 9.4).

### F6. P-198 is stretched to add four names the team never wrote (low; item 668)

P-198 names the structures that later work rests on: the representation table, the array store, dispatch, the checker's rules. A table of 57 integer constants is not one. The four isolate directionalities (19 to 22) are a revival addition, justified on its own: `getDirectionality` answers them on JDK 25 (receipt J1), so names for them belong with the others. Keep the addition, label it the revival's in the FACTS hand-over and the rung's report, and do not cite P-198 for it. The curator may want to know that this "carry" adds names.

### F7. Item 669 changes `String.indexOf`, which no item asks (low)

The change is coherent: `lastIndexOf` beside an `indexOf` that answers any index is not Steele's pair, and `FlatString` already answers the first. The report flags it and offers a split (section 13, "Decisions"). Take the split: a one-line item, settled by the same research, so the record shows the change where a later reader looks for it. The P-90 citation is loose: P-90 fixes `Maybe`'s empty case; `lastIndexOf` answers `Maybe[\ZZ32\]` simply because that is the one library's type and `Indexed.indexOf`'s.

### F8. Line numbers of `CLIMB-BATCH-42.md` have drifted (nit)

The report cites `:1092`, `:1213` and `:1221`; today the rung I note is at `:1398` and the move rule's clauses 1 and 9 at about `:1524-1532`. The claims are right (clause 1, "It passes as written", over every program of the `tests=` line; clause 9, "It reads no prelude", names `CompilerSystem`). Whoever lands the record should cite by heading, not line.

## On the frame

- The report applies the brief's frame correctly: each carry is a default under the 10:0x rule, each decline is put to him in plain lines (section 11), and item 319 is argued as "decided by the record" with his doubt answered for his information. P-37's letter supports that reading ("carried into the one library, decided by the record, or declined by the curator's word").
- Every carried integer design at all nine types, or eight fixed widths, is the right reading of P-196 and P-202's reason, and the report is honest that P-202's letter covers conversions only.
- The pieces of section 12 are sized plausibly; the one dependency the planner must see is F1: no probe file exists to brief from.

## For the coordinator, in one line each

1. Land the eight defaults as the report states them.
2. Before the integer piece is briefed: settle F2 (the operators appendix is in scope) and F3 (glyph `<<<`, or the specification's `shift` on every width), and fix F4's sentence.
3. Give him 11.A without the specification-classification reason and without the one-name reason; P-69 is the reason.
4. Recover or re-run the probes (F1), and label 668's four names and 669's `indexOf` change as the revival's (F6, F7).
