<!-- Review-queue items 663 to 669 and 319, the prelude's designs that the harvest left undecided, settled by research under the curator's rule of 10:0x UTC on 2026-12-20, for the coordinator's Fable read: carry `<<<` at all nine integer types and decline the prelude's count-masking `<<` and `>>` (663), carry `floorAverage` and `ceilingAverage` at all nine (664), `MINNUMMAX` and `MINMAXNUM` on both float types (665), the bounds constants at all eight fixed widths (666), the names of the character categories and directionalities completed to JDK 25 (668) and `String`'s `backto`, `before` and `lastIndexOf` (669), decline `IntegerDomainError` (667), and carry nothing from `CompilerSystem`, which goes with the prelude while its importers take `System` (319). Written 2026-12-20 by an Opus worker from `main` at `4a266079c3` (code of `8d7128af67`, the base build `/home/user/fortress-base42d`), with three probes run on both paths in a scratch worktree seeded from the base build; no file of the original tree changed. -->

# Review-queue items 663 to 669 and 319: the prelude's undecided designs

## Summary

Each item ends in one recommendation. A carry is the default that lands under the curator's rule of 10:0x UTC on 2026-12-20 (`coordinator/HELD.md:7`). A decline needs his word by P-37, so each decline carries a few plain lines for him (section 11).

| item | design | recommendation | strongest source | run 4 needs the answer? |
|---|---|---|---|---|
| 663 | `<<<`, the checked arithmetic shift | **carry**, at all nine integer types | its meaning is the specification's `shift`, ⌊x·2^k⌋, made fixed-width under P-73's raising rule (`basic-integers.tex:762-773`; `simpleIntArith.java:379-393`) | yes, to place its rung, and for `Integer.test`'s move |
| 663 | `<<` and `>>`, the count taken modulo the width | **decline** (his word) | P-69 gives the library's bit shifts the other count rule; the specification lists ≪ and ≫ only as chaining comparisons (`appendices/operators.tex:457-476`, `:515-518`) | no; the rung that moves `Integer.test`, at the latest the deletion rung |
| 664 | `floorAverage`, `ceilingAverage` | **carry**, at all nine, one body in `Integral` | Steele's commit states the rule, "do not risk overflow" (`4180a0dace`); probe P1 runs the one body at nine types on both paths | yes, with 666 (`AverageTest`) |
| 665 | `MINNUMMAX`, `MINMAXNUM` | **carry**, on `RR64` and `RR32` | they are the pairs of the two lattices that the one library's own comment names (`FortressLibrary.fsi:382-384`) | only to place a small piece; nothing waits |
| 666 | `ZZ32_MIN` … `NN64_MAX` | **carry**, at all eight fixed widths | the team's later naming, built alike for every fixed width it had (`e177c3e2c2`); the getters cover two of eight | yes, with 664 (`AverageTest`) |
| 667 | `IntegerDomainError` | **decline** (his word) | nothing raises it; its only uses are placeholder throws marked "Yeah, right!" (`BirdyLib/Pairs.fss:34`) | no; only the deletion rung |
| 668 | the character categories' and directionalities' names | **carry**, completed to JDK 25's table | they name the numbers that `Char`'s `getType` and `getDirectionality` answer, by Steele, who wrote both | only to place a small piece; nothing waits |
| 669 | `String`'s `backto`, `before`, `lastIndexOf` | **carry**, `lastIndexOf` answering `Maybe` (P-90) | they complete Steele's own family, whose first half, `upto` and `beyond`, the one library has from him (`9fadbf62e6`) | only to place a small piece; nothing waits |
| 319 | `CompilerSystem` | **carry nothing**: it goes with the prelude, and its importers take `System` | the team's own words: `args` was "a massive hack ... to be remedied as soon as is practical" (`508b7cadc2`), and in 2012 the team put the compiled path's `getProperty` into an api named `System` (`30ca1d8c7c`) | only if run 4's move is to take the 27 importers; else the deletion rung |

Two findings outside the items' texts, each in its section:
- `Integer.test` runs nine programs, `ShiftTest`, `ShiftTest2` and `AverageTest` among them, so the team's six other integer tests cannot move to the one library until items 663, 664 and 666 are settled (section 3.7).
- The one library's `indexOf` answers "an index" on a string that is not flat; the prelude's `String.indexOf` answers the first. That difference is a design that P-37's gate covers, and the harvest did not list it (section 9.3).

## 1. How this was settled

**The brief and the rule.** The curator's rule of 10:0x UTC on 2026-12-20 (`coordinator/HELD.md:7`): a question that research can settle is settled from the team's sources and the record, reviewed by a Fable read, and its default stands unless he stops it. P-37 lets the prelude be deleted only once every design of its four files that the one library lacks or does differently is carried, decided by the record, or declined by his word. His words of about 12:3x UTC on 2026-12-14 are in P-37: "carry over every newer word from those compiler things where they are better than what is in the interpreter library" and "I want unified best of both worlds."

**What I read.**
- The items (`coordinator/review-queue.md:32-39`, `:201-235`, `:372-392`).
- The harvest report whole where it names these designs (`compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, sections 1.1 to 1.5, 2 and "Questions for the curator").
- POSITIONS P-26, P-27, P-33, P-37, P-38, P-58, P-69, P-73, P-84, P-85, P-90, P-153, P-186 to P-189, P-196, P-198, P-202 to P-205, with P-69's history.
- FACTS F-124, F-290, F-293, F-321 and F-491; ledger R-381, R-383, R-453 and R-1526.
- PLAN's "Climb batch 42's content" (`coordinator/PLAN.md:159-217`), the batch record's section 2 and the move's rule (`coordinator/CLIMB-BATCH-42.md:1081-1104`, `:1209-1222`), and run 3's review, "The list for run 4" (`reviews/batch-42c-review.md:488-498`).
- The other research of 2026-12-20 where it meets these items: item 689, a `String` counts code points (`reviews/items-685-689-690-2026-12-20.md`, section 3).
- `research/authorship.md` for who is who.

**Who wrote what, and when.** The clone is not shallow. The conversion cut parent links and turned some commits into parentless snapshots, so `git log -S` can stop at a snapshot. For each design I listed `main`'s commits by date and tested the file's content at each (`git show <commit>:<path> | grep -c '<text>'`). The first commit that holds the text is the design's, and the commit just before it, in date order, lacks it. Where that first commit is a snapshot, this report says so; in each such case its own message names the work, and the commits of the day before hold none of the text.

**Probes.** Three, in `/home/user/fortress-harvestprobe`, seeded from the base build at `8d7128af67`, whose `ProjectFortress/`, `Library/` and `Specification/` equal `main`'s at `4a266079c3` (`git diff --stat 8d7128af67 main -- ProjectFortress Library Specification` prints nothing). Each is a program that writes the design over the one library's own operators: P1 for item 664, P2 for item 319, P3 for items 665 and 669. Each passes under walk and compiled on the one library. They are in "Receipts".

## 2. What the items share

**The precedents.** Every design of the harvest that the curator has answered so far, he carried into the one library:
- D1, the grain read at run time (P-186);
- D2, the deterministic random numbers, "a very important contribution" (P-187);
- H12, `CONVERSE` in place of `INVERSE`, "rename INVERSE to CONVERSE everywhere" (P-188);
- fork P0, `SQCAP` (P-189);
- D4, the saturating operators, recorded in P-73.

None was declined. In P-188 he took the team's later name for an operation and removed the earlier one: one operation, one name.

**P-26 and P-27.**
- P-26: the team's later decision wins over its earlier one where the team made it the language's rule. Code counts where the team built it alike for all its types, or stated its rule in a commit message, a comment or the checker. A stub, or a workaround of a limit, serves only the implementation.
- P-27: the library grows in its own way, and "a form that the library has for one number type ... and lacks for another is the plainest case."

**P-202 and P-196.** P-202's goal is for the integer conversions: each one at every width with one meaning, or at none. None of the seven designs here is a conversion, so P-202 asks nothing of them by its letter. Its reason reaches them: "the integer types are to behave consistently across the widths, now that the family extends down to the 8- and 16-bit types". P-196 built those four types now. Rung I gave them only what `NN32` declares (`CLIMB-BATCH-42.md:1092`). The prelude declares its integer designs at five types, because it has five. So a carried integer design is declared wherever it has a meaning: at all nine integer types, or at the eight fixed widths where `ZZ` has no counterpart. The four small types need their own helpers where a body binds a native, as rung I wrote `simpleByteArith` and its three siblings (`FortressBuiltin.fss:499-504`).

**Where a carried design goes.** Under his rule of 05:21 UTC on 2026-12-18 (P-33), every planned piece is batch 42's unless he said it waits. A design that his answer carries "is then a rung of batch 42, or of the batch at hand, and the team's tests that use it move with it" (`PLAN.md:212`). P-37 makes only the deletion wait on the harvest, not the carrying. So a carry needs run 4's amendment to place it. A decline needs only the rung that respells the tests, at the latest the deletion rung.

**P-205.** A complex rung is briefed from a concrete design, prototyped by probes. Each carry below gives its declarations, its bodies and its helpers. The probes P1 and P3 prototype the bodies that are not one native call.

## 3. Item 663: the shifts `<<`, `>>` and `<<<`

### 3.1 The designs

The compiler's prelude declares three shift operators on `ZZ32`, `ZZ64`, `NN32` and `NN64`, each at four count types, and `<<<` on `ZZ`:
- `ZZ32`: `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:723-734`;
- `ZZ64`: `:634-645`; `NN32`: `:790-801`; `NN64`: `:856-867`;
- `ZZ`'s `<<<`: `:550`, `BItoZZ(jAPShiftLeft(ZZtoBI(self),other))`.

Their meanings, from the helpers:
- **`<<` and `>>` take the count modulo the width.** They are Java's operators: `intLeftShiftByIntMod32(int a, int b) { return a << b; }`, and likewise `>>`, at `nativeHelpers/simpleIntArith.java:352-366`. So on `ZZ32`, `x << 33` is `x << 1`, and `x << -1` is `x << 31`. The helpers' own names say "Mod32" and "Mod64".
- **`<<<` is the arithmetic shift ⌊x·2^k⌋, and it raises `IntegerOverflow` where bits would be lost.** "This version handles signed shift distances and checks for arithmetic overflow" (`simpleIntArith.java:379-393`). A negative count shifts right, and a count beyond the width gives 0 or the sign. The unsigned and 64-bit helpers do the same (`simpleUnsignedIntArith.java:213-226`, `simpleLongArith.java:354`, `simpleUnsignedLongArith.java:226`). On `ZZ` it is `BigInteger`'s shift, a negative count to the right.

### 3.2 Who wrote them, when and why

- Guy Steele wrote all three, in `4180a0dace`, 2012-05-18. It is a parentless snapshot, but its message names the work: "Shift operators << and >> and <<<; desugaring of ChainExpr debugged and moved to PreDisambiguationDesugarer (used to be after typechecking); new ShiftTest.fss; new methods floorAverage and ceilingAverage do not risk overflow". The commits of 2012-05-17 hold none of them in the file (`df976d95b0`: no line of `opr <<<` or `floorAverage`); `4180a0dace` holds them all (27 such lines by the same grep).
- The message states no reason. The masking rule is stated by the team's test. `ShiftTest2` asserts `(x << y) = (x << y')` with `y' = y BITAND 1F_16`, over 1,000 random counts (`library_tests/ShiftTest2.fss:103-122`, `:200-212`). Its fakes mask the count the same way (`:23-31`).
- Steele wired `ShiftTest`, `ShiftTest2` and `AverageTest` into `library_tests/Integer.test` four days later (`e177c3e2c2`, 2012-05-22).
- "Desugaring of ChainExpr debugged" in the same message bears on these glyphs. The specification makes them chaining comparisons (section 3.3).

### 3.3 The specification, its Working Draft and the 2012 restart

- **No text gives `<<`, `>>` or `<<<` a meaning as a shift.**
- The operator tokens list them (`Specification/basic/operators/operator-app.tex:26`; the restart's `Documentation/Specification/Prose/Language/Operators/operator-names.tick:28`).
- The operators appendix renders `<<` as ≪ (U+226A, MUCH LESS-THAN) and `<<<` as ⋘ (U+22D8, VERY MUCH LESS-THAN), under "Plain Comparison Operators": "The following are less-than operators. They may be mixed and chained with each other and with equivalence operators" (`Specification/appendices/operators.tex:457-476`). `>>` and `>>>` are ≫ and ⋙ among the greater-than operators (`:515-518`). The Working Draft says the same (`Specification-1.0-frozen/appendices/operators.tex:457-476`).
- So `x << 1 = y` chains as a comparison. The team's tests parenthesise each shift, as in `assert((threeInt << threeInt) = 24)` (`ShiftTest.fss:35`). This was read in the text; no run here shows the chaining.
- **The specification's arithmetic shift is `shift`, on ℤ only.** "The result of shift(x,k) is ⌊x · 2^k⌋. This corresponds to what is sometimes called an 'arithmetic shift'", with positive `k` to the left and negative to the right (`Specification/basic-lib/basic-integers.tex:762-773`).
- `LSHIFT` and `RSHIFT` are in the revised text by the revival (`:78-97`; `appendices/changes.tex:1807-1840`). The Working Draft named them nowhere.

### 3.4 What the one library has in their place

- `LSHIFT` and `RSHIFT` on every integer type, abstract in `Integral` (`Library/FortressLibrary.fsi:512-513`). Each type binds one count type to a helper, `ZZ32`, or `ZZ64` on `ZZ64` and `NN64`, and converts an `AnyIntegral` count to it, as `ZZ32`'s do at `FortressLibrary.fss:993-998`.
- Their meaning is P-69's: a count at or beyond the width gives 0, or the sign for `RSHIFT`; a negative count shifts the other way; the bits shifted out are lost silently.
- `ZZ`'s `shift`, at any count (`FortressLibrary.fsi:857-858`; `.fss:1411-1413`).
- `Range`'s own `<<` and `>>`, which shift a range (`FortressLibrary.fsi:2457-2458`).
- No fixed-width arithmetic shift. Its nearest form is a multiplication by a power of two.

The team's earlier word on the count:
- `LSHIFT` is in Jan-Willem Maessen's library, moved into `Library/` on 2008-03-24 (`1d2680d4d4`). Steele added it on `NN32` and `NN64` on 2008-07-21 (`dc41d50003`).
- The team's interpreter gave 0 at a count of 32 or more: "the original `((v & ~31) == 0) ? (u << (int) v) : 0`" (`compile-ladder/rung-int-semantics-walk/REPORT.md:70`).
- So the team had two count rules in its last tree: the interpreter's for `LSHIFT` (0 beyond the width) and the prelude's for `<<` (modulo the width).

### 3.5 Later word, and better by the library's patterns

**`<<<`.**
- It is the team's later word (P-26): built alike for the four fixed widths and `ZZ`, with its rule in the helper's comment.
- Nothing earlier competes with it at a fixed width. Its meaning at every width is the specification's `shift`, and on `ZZ` it is `shift`.
- It raises where the result does not fit, which is P-73's rule for fixed-width arithmetic ("every operation whose result can leave its type"). The one library has this shift on one type and lacks it on eight, P-27's plainest case.
- It is the better word, and the library has nothing in its place.

**`<<` and `>>`.**
- They are later than `LSHIFT` by date, and built alike for their four types. But they do not replace `LSHIFT`: they are a second left shift with a second count rule.
- The curator decided the count rule of the library's bit shifts in P-69, after a survey of peer languages: "A count at or beyond the width gives 0, or -1 for `RSHIFT` of a negative value, and a negative count shifts the other way, as Swift's and Julia's shifts do". He agreed at 17:12 UTC on 2026-09-22 (P-69's history, `POSITIONS-history.md:1684`).
- With `<<` carried, the one library would hold two left shifts that agree below the width and disagree beyond it and at a negative count.
- In P-188 he chose one name for one operation. Here the two names would even mean two operations.
- So by the record the masking rule is not "better than what is in the interpreter library". Carrying the glyphs with P-69's meaning, as another spelling of `LSHIFT`, would keep `ShiftTest` as written, but would not carry the team's design. `ShiftTest2` asserts the masking rule itself, so it changes either way.

**POSITIONS that bear on it.**
- No entry rules either way out by its letter. P-69 names `LSHIFT` and `RSHIFT`, not `<<`.
- P-69's rule and reason weigh against the masking rule.
- P-73 supports `<<<`.
- P-38 keeps the prelude's text unrepaired until the deletion, so `<<` stays in the prelude until then whatever the answer.
- F-124 notes only that `<<`, `>>` and `<<<` "keep their own rules".

### 3.6 What P-202 and P-196 ask of it

`<<<` has one meaning at every width, ⌊x·2^k⌋ or `IntegerOverflow`, so it is declared at all nine integer types: the eight fixed widths and `ZZ`.
- The four small types need four helpers in the form of `intShift`, or one checked path through `intShift` with a range check at the width. Rung I's shift helpers are the place (`simpleByteArith` and its siblings).
- The count may have any integer type, as P-69 rules for the bit shifts: a `ZZ32` count bound to the helper, and an `AnyIntegral` count converted, as `LSHIFT` does.

A masking `<<` would need a count rule at 8 and 16 bits too, modulo 8 or 16. The JVM gives none: it promotes a `byte` or `short` to `int` and masks five bits.

### 3.7 What carrying costs

**Under the recommendation, `<<<` carried and `<<` and `>>` declined.**
- **Library.** In `Integral`, `abstract opr <<<(self, b: AnyIntegral): I`, beside `LSHIFT` (`FortressLibrary.fsi:512`). On each of the nine types, `opr <<<(self, b: ZZ32)` bound by `builtinPrimitive` to its helper (P-58), since every checked helper takes an `int` count, and `opr <<<(self, b: AnyIntegral)` that clamps the count into a `ZZ32`, as the prelude's `ZZ64` count is clamped (`-64 MAX (other MIN 64)`, `CompilerBuiltin.fss:643`) and as `shiftCount32` does for `LSHIFT`. That is 19 api lines and their bodies, in `FortressLibrary.fsi`/`.fss` (`ZZ32`, `ZZ64`, `NN64`, `ZZ`) and `FortressBuiltin.fsi`/`.fss` (`NN32`, `ZZ8`, `ZZ16`, `NN8`, `NN16`).
- **Helpers.** The existing four in `nativeHelpers/`, plus four for the small types. On `ZZ`, the body is `shift(self, b)`.
- **Specification.** The revision form in `basic-integers.tex`, beside `shift`, with an Appendix I entry.
- **Tests.** Cases at the nine types in the family file of the shifts, `ProjectFortress/tests/NativeHelperShiftPowerWalk.fss` (P-203), and a compiled case.
- **Tests that move.** `ShiftTest`'s 50 lines of `<<<` and `IntSemanticsRungB.fss:155-156` (`ZZ`'s `<<<`) run unchanged.
- **Tests that change, at his word.** `ShiftTest`'s 60 lines of `<<` and `>>` take `LSHIFT` and `RSHIFT`. Each of their counts is below the width (3, 17 or 43 on 64 bits), so every value holds under P-69. `ShiftTest2`'s 48 lines take `LSHIFT` and `RSHIFT` with the count masked in the test, `x LSHIFT (y BITAND 1F_16)`, so its comparisons with its own fakes keep their meaning; its 16 lines that assert the modulo rule itself, `(x << y) = (x << y')` and `(x << y) = x` where `y'` is 0, have no counterpart under P-69 and go. The revival's `IntegralOpsRungN.fss:187-195` and `:228-231` compare `LSHIFT` with `<<`: six asserts that keep their constant checks and drop the comparison.
- **The `.test` that holds them.** `library_tests/Integer.test` runs `Integer1` to `Integer4`, `IntegerChoose1`, `IntegerChoose2`, `ShiftTest`, `ShiftTest2` and `AverageTest` in one file. A `.test` file moves only where every program of its `tests=` line passes under the one library as written (the move's rule, clause 1, `CLIMB-BATCH-42.md:1213`). So the six other integer tests stay on the prelude until items 663, 664 and 666 are all settled, unless the file is split.
- **Size.** About half a rung for `<<<`, joined with items 664 and 666 in one piece (section 12).
- **R-381 and R-383 close at the deletion either way.** They are the prelude's own shift defects (P-38), and neither answer here moves them.

**Under a carry of `<<` and `>>` as well.** 34 more declarations (eight fixed widths, two operators, a `ZZ32` and an `AnyIntegral` count each, and two in `Integral`), four more helpers at 8 and 16 bits with a count rule the team never gave, and both rules in the specification's text. The tests run unchanged.

### 3.8 Recommendation

**Carry `<<<` at all nine integer types. Decline `<<` and `>>`.** The decline needs his word (section 11, item A).
- Run 4's amendment needs the carry, to place its piece of batch 42.
- The decline is needed by the rung that moves `Integer.test` and respells its shift lines, at the latest by the deletion rung. Run 4 does not wait on it: the tests stay out of the move until then.

## 4. Item 664: `floorAverage` and `ceilingAverage`

### 4.1 The design

- On `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` (`CompilerBuiltin.fss:745-748`, `:654-657`, `:810-813`, `:873-876`, `:571-574`), with the comment "`floorAverage` computes `|\ (self+other)/2 /|` efficiently and without overflow", and its ceiling twin.
- The fixed-width bodies are `(self BITAND other) + ((self BITXOR other) >> 1)` and `(self BITOR other) - ((self BITXOR other) >> 1)`. The `ZZ` body is `(self + other) <<< (-1)`.

### 4.2 Who, when and why

- Steele, in the same snapshot `4180a0dace`, 2012-05-18. Its message states the rule: "new methods floorAverage and ceilingAverage do not risk overflow".
- He wrote `library_tests/AverageTest.fss` for them, with 32 asserts at both extremes of four types and over 1,000 random pairs (`:12-147`), wired in by `e177c3e2c2`.
- The prelude's own range generators split at `z = lo+hi` with "Danger of overflow here" (R-453). Their row names these averages as the remedy.

### 4.3 The specification and the one library

- Neither the specification, its Working Draft nor the restart names them.
- The one library has no average. Its own midpoints are written `(hi+lo) DIV 2`, at `Library/Map.fss:179`, `Set.fss:100`, `Sparse.fss:33` and `QuickSort.fss:38`. Under P-73 such a sum raises where the bounds sum beyond `ZZ32`. This was read in the code; no run here shows it. It is no change proposed here, only the library's own use of the operation.

### 4.4 Later word and better

- It is the team's later word: stated in a commit message and built alike for all five types (P-26).
- Nothing in the one library competes. It adds an operation that the library's own code needs, so it is better than the nothing that the one library has.
- No POSITIONS entry rules a way out.

### 4.5 P-202 and P-196

- One body serves every width. The fixed-width formula needs only `BITAND`, `BITOR`, `BITXOR`, `RSHIFT`, `+` and `-`, which `Integral` declares for all nine types. It also gives ⌊(x+y)/2⌋ on `ZZ`, whose `RSHIFT 1` is `shift(x, -1)`.
- Probe P1 writes the two bodies once, as `floorAvg[\I extends Integral[\I\]\](x: I, y: I): I = (x BITAND y) + ((x BITXOR y) RSHIFT 1)` and its twin. It asserts them at the extremes of all nine types, where a sum of the two would overflow: `ZZ8`'s -128 and 127 give -1 and 0, `NN8`'s 0 and 255 give 127 and 128, `NN64`'s 0 and 2^64-1 give 9223372036854775808 at the ceiling, and `ZZ8`'s `126 + 127` raises. It prints PASS under walk and compiled on the one library (Receipts, P1).
- So the carry is two declarations with bodies in `Integral`, as `Integral` already holds `MINNUM`'s and `odd`'s, not one per type.

### 4.6 Cost

- **Library.** `floorAverage(self, other: I): I` and `ceilingAverage(self, other: I): I` in `Integral`'s api and component, functional as the prelude's are. They reserve the two names, and no program or library file binds either (a grep of every `.fss` and `.fsi`: only the prelude and `AverageTest`).
- **Specification.** The revision form in `basic-integers.tex`.
- **Tests.** Cases at the nine types in the small integers' family file, `ProjectFortress/tests/SmallIntegerTypes.fss`, or the integers' (P-203).
- **Tests that move.** `AverageTest` runs unchanged once item 666's constants are carried too.
- **Size.** A quarter of a rung, in the integer piece (section 12).

### 4.7 Recommendation

**Carry, at all nine integer types, as one body in `Integral`.** Run 4's amendment needs it, with item 666, since `AverageTest` waits on both.

## 5. Item 665: `MINNUMMAX` and `MINMAXNUM`

### 5.1 The design

On `RR64` (`CompilerBuiltin.fss:915-916`; api `CompilerBuiltin.fsi:422-423`):
- `MINNUMMAX` answers the ordered pair, with a NaN placed last: `(a MINNUM b, a MAX b)`.
- `MINMAXNUM` places the NaN first: `(a MIN b, a MAXNUM b)`.

The prelude's `RR64` declares `MIN`, `MAX`, `MINNUM`, `MAXNUM` and these two, and no `MINMAX` (`CompilerBuiltin.fsi:418-423`).

### 5.2 Who, when and why

- Steele, in `da52915878`, 2011-07-22, a parentless snapshot. Its message: "Added ZZ32 and ZZ64 operators, and tests Integer[12].fss, for odd, even, MIN, MAX, MINMAX, BITNOT, BITAND, BITOR, BITXOR, and method isNaN". The commits of 2011-07-21 hold neither name (`9d018a1aa0`: 0 lines).
- No reason is stated. The names state the rule: the pair of `MINNUM` with `MAX`, and of `MIN` with `MAXNUM`.

### 5.3 The specification and the one library

- The specification and the restart name `MINNUM` and `MAXNUM` (the restart's `operator-overview.tick:243-252`), but neither pair.
- The one library's `RR64` and `RR32` declare `MIN`, `MAX`, `MINMAX`, `MINNUM` and `MAXNUM`. Their own comment: "Note that %MINNUM% and %MAX% form a lattice with NaN at the top, and that %MAXNUM% and %MIN% form a lattice with NaN at the bottom" (`FortressLibrary.fsi:382-384`; `FortressBuiltin.fsi:116-118`).
- Its `MINMAX` on `RR64` is `(self MIN b, self MAX b)`, a NaN on both sides (`FortressLibrary.fss:453`, the revival's, `f6e24650e7`).
- So the library names two lattices, and has the ordered pair of neither. `MINNUMMAX` is the pair of the first lattice, and `MINMAXNUM` of the second.

### 5.4 Later word and better

- It is the team's later word on `RR64`, the prelude's one float type with arithmetic. Nothing in the one library competes.
- It completes a design that the one library's own comment states, so it is better by the library's pattern (P-27).
- No POSITIONS entry rules a way out.
- Probe P3 writes both bodies over the one library's operators. It shows the NaN placed as named, the agreement with `MINNUM` and `MAX`, and the one library's `MINMAX` giving NaN on both sides. It prints PASS under walk and compiled on the one library (Receipts, P3).

### 5.5 Cost

- Two operators on `RR64` and two on `RR32`, which has the same lattice (P-27), each an `if` over `<=` and `isNaN` as in the prelude.
- A test in the family file of these operators, `ProjectFortress/tests/IntegerMaxNumMinNum.fss` or the floats' (P-203).
- No test of the team uses them.
- An eighth of a rung, in the other piece (section 12).

### 5.6 Recommendation

**Carry, on `RR64` and `RR32`.** Run 4's amendment needs the answer only to place the piece. No test waits on it.

## 6. Item 666: the integer constants `ZZ32_MIN` to `NN64_MAX`

### 6.1 The design

The least and greatest value of each fixed-width type, as a top-level constant of the prelude: `ZZ32_MIN`, `ZZ32_MAX`, `ZZ64_MIN`, `ZZ64_MAX`, `NN32_MIN`, `NN32_MAX`, `NN64_MIN` and `NN64_MAX` (`Library/CompilerLibrary.fss:643-650`; api `CompilerLibrary.fsi:285-292`).

### 6.2 Who, when and why

- Steele, in `e177c3e2c2`, 2012-05-22, a parentless snapshot. Its message is about other work. The constants are absent from his snapshot of four days earlier, `4180a0dace`, and from the commit before it by date, `2a2471c690`.
- They came in with `AverageTest`, whose extreme cases they name (`AverageTest.fss:97-104`), and with its wiring into `Integer.test`.
- The revival rewrote `ZZ32_MIN` and `ZZ64_MIN` as `-7FFF'FFFF_16 - 1`, since the team's `8000'0000_16` relied on a numeral wrapping (`6a63980bb1`, 2026-09-19).

### 6.3 The specification and the one library

- The specification names neither form.
- The one library has the getters `minimum` and `maximum` on `ZZ32` and `ZZ64` only (`FortressLibrary.fsi:613-614`, `:702-703`; bodies `.fss:899-900`, `:1032-1033`). Michael Spiegel wrote them (`f637064e31`, 2008-08-18): "Added minimum() and maximum() methods to ZZ32 and ZZ64. These return the smallest and largest values that can be stored in these types."
- A getter needs a value of the type, as `lo.minimum` at `RangeInternals.fss:1851`. The team's tests use them the same way (`tests/intPrim.fss:29-30`, `longPrim.fss:29-30`).

### 6.4 Later word and better

- On the point at issue, how a program names a fixed-width type's bounds, the constants are later (2012 against 2008). They were built alike for every fixed-width type that the prelude had. The getters cover two of the eight types today.
- A constant needs no value of the type, as Java's `Integer.MAX_VALUE` and Rust's `i32::MAX` need none. The one library has top-level constants elsewhere, `pi`, `e` and `infinity` in `Constants` (`Library/Constants.fsi`).
- So the constants are the better word (P-26).
- Deleting the getters would change the library's own code and two team tests. Keeping both is the "best of both worlds".
- No POSITIONS entry rules a way out. The constants are numerals at a typed place, which convert exactly (P-173, P-176).

### 6.5 P-202 and P-196

- The constants exist at every fixed width: 16, two for each of `ZZ8`, `ZZ16`, `ZZ32`, `ZZ64`, `NN8`, `NN16`, `NN32` and `NN64`. `ZZ` has no bound.
- P-27's plainest case also reaches the getters, which `ZZ32` and `ZZ64` have and six types lack. The carrying rung can give the six the getters, each answering its constant: 12 one-line getters, reversible and in one area, so the choice is the planner's (`exploring.md`, "The choices that are yours").

### 6.6 Cost

- 16 declarations with numeral values, in the default-imported `FortressLibrary`, so that `AverageTest` runs as written. Optionally, the 12 getters.
- No program binds any of the 16 names (a grep of every `.fss` and `.fsi`: only the prelude and `AverageTest`).
- A test in the small integers' family file.
- An eighth of a rung, in the integer piece.

### 6.7 Recommendation

**Carry, at all eight fixed widths, keeping the getters.** Run 4's amendment needs it, with item 664.

## 7. Item 667: `IntegerDomainError`

### 7.1 The design

`object IntegerDomainError extends UncheckedException`, whose `asString` is "Integer domain error" (`CompilerBuiltin.fsi:717`; `.fss:1562-1564`).

### 7.2 Who, when and why

- Steele declared it in `304f2743af`, 2012-06-12, which is not a snapshot: "Made a patch for the MaybeTest15a bug; also implemented opr CHOOSE for ZZ, and getter asZZ for ZZ32, ZZ64, NN32, NN64, and coercions from those four types to ZZ; and wrote ChooseTest3".
- Nothing in that commit raises it. Its new `CHOOSE` on `ZZ` answers 0 outside its domain rather than raise (`git show 304f2743af`, the `CHOOSE` body, its last `else (0).asZZ`).
- No helper raises it either: a grep of `ProjectFortress/src` finds no `IntegerDomainError`.
- Its only uses are placeholder throws in `ProjectFortress/BirdyLib`, which Steele wrote two days later (`49fdd2bad1`, 2012-06-14), eight lines in six files, each `seq() = throw IntegerDomainError  (*) Yeah, right!` (e.g. `BirdyLib/Pairs.fss:34`, `LPairs.fss:30`).
- `BirdyLib` has no `.test` file and no build target.

### 7.3 The specification and the one library

- Neither the specification, its Working Draft nor the restart names it: a search of all three for `DomainError` and "domain error" finds nothing.
- The one library does not declare it. P-73 and P-153 decide which errors integer operations raise: `IntegerOverflow` where the result does not fit, and `DivisionByZero` for 0 at a negative power.

### 7.4 Later word and better

- There is no rule to carry. The author stated none, built no raiser, and in the commit that declared it chose a result over raising it.
- Its only uses mark code as unwritten. Under P-26 such code serves only the implementation.
- Carried, it would be one declaration that no operation raises. A later raiser would have to invent its domain.

### 7.5 P-202 and P-196

Nothing: it names no width.

### 7.6 Cost

- **Carried:** one declaration, no test.
- **Declined:** nothing. No test uses it.
- `BirdyLib`'s placeholders then name an undeclared type after the deletion. `BirdyLib` is compiled by nothing today, and it already names other things of the prelude's world, such as `GeneratorLibrary`.

### 7.7 Recommendation

**Decline.** It needs his word (section 11, item B). Only the deletion rung needs the answer. Run 4 needs nothing from it.

## 8. Item 668: the names of the character categories and directionalities

### 8.1 The design

Top-level `ZZ32` constants of the prelude (`CompilerLibrary.fss:652-713`; api `CompilerLibrary.fsi:294-347`), 53 in all:
- three character properties: `characterMinSupplementaryCodePoint`, `characterMinRadix` and `characterMaxRadix`;
- 30 general categories, `characterUnassigned` = 0 to `characterFinalQuotePunctuation` = 30, with "There is no category 17";
- 20 directionalities, `characterDirectionalityUndefined` = -1 to `characterDirectionalityPopDirectionalFormat` = 18.

The values are those of Java's `Character` constants.

### 8.2 Who, when and why

- Steele, in `2f5eb0a16e`, 2011-06-24, which is not a snapshot ("Forgot to 'hg add' a few files"). It came the same day, after his `c2c769094c`: "Made all the changes necessary for the Fortress character type to be called 'Character' (as in Fortress spec 1.0 beta) rather than 'Char'".
- The 2011 commit also had `characterMinCodePoint` and `characterMaxCodePoint`, which the team's last prelude no longer holds (`git show a874948ac:Library/CompilerLibrary.fss`, lines 532-534). That later word is kept.

### 8.3 The specification and the one library

- The specification speaks of Unicode general categories only in its lexical chapter, as Lu, Ll and so on (`Specification/basic/lexical-structure.tex:144`, `:228-241`).
- The one library's `Char` has `getType` and `getDirectionality`, which answer these numbers with no names (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:497`, `:499`). Its comment says they "have the same behavior as the methods in Java Character class" (`:489-493`).
- I-Ting Angelina Lee (`angelee`) and Steele wrote them: "Guy and I implemented a set of methods for buildin type Char" (`6eeaa1828a`, 2008-07-09). So Steele wrote both the methods and, three years later, the names of what they answer.
- The revival's own test asserts the bare numbers, as in `assert(getType('a'), 2, "getType of a lower-case letter")` (`ProjectFortress/tests/NativeHelperFamilyCharWalk.fss:50-60`).

### 8.4 Later word and better

- It is the team's later word, and the one library has nothing in its place. Names for the results are better than bare numbers by any reading.
- No POSITIONS entry rules a way out.
- An enumeration type in place of numbers would be a new design. No source of the team gives one.

**P-198 asks that the table be complete for the platform that runs it.**
- Java 9 added four directionalities that the team's table, from Java 6, lacks: `LEFT_TO_RIGHT_ISOLATE` = 19, `RIGHT_TO_LEFT_ISOLATE` = 20, `FIRST_STRONG_ISOLATE` = 21 and `POP_DIRECTIONAL_ISOLATE` = 22.
- On the JDK that the revival runs, `Character.getDirectionality(0x2066)` is 19 (Receipts, J1). So `getDirectionality` answers four numbers for which the team's table has no name.
- The carry adds the four, as `characterDirectionalityLeftToRightIsolate` and its siblings: 57 names in all. The general categories are unchanged in JDK 25.

### 8.5 Cost

- 57 declarations, in the default-imported prelude beside `Char`, as the compiler's prelude had them.
- No program binds any of the names (a grep of every `.fss` and `.fsi`).
- A few cases in `NativeHelperFamilyCharWalk.fss`, whose bare numbers can then be written by name (P-203).
- An eighth of a rung, in the other piece.

### 8.6 Recommendation

**Carry, completed to JDK 25's table.** Run 4's amendment needs the answer only to place the piece. No test waits on it.

## 9. Item 669: `String`'s `backto`, `before` and `lastIndexOf`

### 9.1 The design

- Dotted methods of the prelude's `String` (`CompilerBuiltin.fsi:45-49`; bodies `.fss:442-447`).
- They complete a family of four on a character `c`:

| method | finds | answers | if `c` is absent | in the one library |
|---|---|---|---|---|
| `upto(c)` | the first `c` | the text before it | the whole string | yes, `FortressLibrary.fss:4917-4921` |
| `beyond(c)` | the first `c` | the text after it | `""` | yes, `:4923-4927` |
| `backto(c)` | the last `c` | the text after it | the whole string | no |
| `before(c)` | the last `c` | the text before it | `""` | no |

- With them, `indexOf` and `lastIndexOf` answer the first and the last index as an `Option[\ZZ32\]`, through `stringOps.indexOf` and `stringOps.lastIndexOf` (`nativeHelpers/stringOps.java:39-45`).

### 9.2 Who, when and why

- Steele, in `655e65d530`, 2012-06-05, which is not a snapshot: "(1) Added dotted methods to trait String: indexOf, lastIndexOf, upto, beyond, backto, and before. Added test library_tests/StringTest1."
- `StringTest1` was never committed: `git log --all -- ProjectFortress/library_tests/StringTest1.fss` prints nothing. So no test of the team covers them.
- The family's first half is Steele's too. He added `upto` and `beyond` to the interpreter's library for the BirdCount demo (`9fadbf62e6`, 2010-02-11: "BirdCount1 versions, plus associated library updates"). In 2012 he completed the family for the compiled path.

### 9.3 The specification and the one library

- None of the six methods is in the specification, its Working Draft or the restart.
- The one library has `upto` and `beyond` (`FortressLibrary.fsi:2744-2745`), written with `BIG MIN` over the string's indices.
- It has `Indexed`'s `indexOf`, which answers a `Maybe[\I\]`: "indexOf(e) returns an index at which e can be found" (`FortressLibrary.fsi:1569-1571`).

**A difference that the harvest did not list.**
- `Indexed`'s body is a parallel `for` that exits with the index that its task finds (`FortressLibrary.fss:2429-2437`), so on a string it answers an index, not the first.
- `FlatString` overrides it with Java's `indexOf`, which answers the first (`Library/FlatString.fss:101-104`).
- `CatString` (`Library/String.fss:75`) does not override it. So the prelude's `String.indexOf`, the first index, is a design that the one library does differently on a string that is not flat.
- This was read in the code. No run here shows a non-first answer.

### 9.4 Later word and better

- The three are the team's later word, built alike as the second half of the family, by the author of the first half. Nothing in the one library competes.
- `lastIndexOf` beside an `indexOf` that answers any index would not be the pair that Steele designed. So the carry also gives `String`'s `indexOf` the first index on every string, as `FlatString`'s already does and as the prelude's did. That still meets `Indexed`'s contract.
- **POSITIONS that rule a way out.** P-90 rules out `Option`: `lastIndexOf` answers `Maybe[\ZZ32\]`, as `indexOf` does.
- **Item 689.** Its research of 2026-12-20 recommends that a `String` count code points. The carry writes the methods over the string's own indices and characters, with `BIG MAX` where `upto` has `BIG MIN`, so they count as the string counts. A native override through `stringOps.lastIndexOf` would answer a 16-bit unit index, as `FlatString`'s `indexOf` does today, so it belongs with R-912's fix, not here.
- Probe P3 writes `lastIndexOf`, `backto` and `before` this way over the one library's `String`. It checks each against `upto`, `beyond` and the absent case, and prints PASS under walk and compiled on the one library (Receipts, P3).

### 9.5 Cost

- Three dotted methods in `String`'s api and body (`FortressLibrary.fsi`/`.fss`), and `indexOf`'s body in `String` by `BIG MIN`.
- Dotted methods reserve no name.
- Cases in `ProjectFortress/tests/StringTests.fss` (P-203).
- An eighth of a rung, in the other piece.

### 9.6 Recommendation

**Carry `backto`, `before` and `lastIndexOf`, the last answering `Maybe[\ZZ32\]`, with `String`'s `indexOf` answering the first index.** Run 4's amendment needs the answer only to place the piece. No test waits on it.

## 10. Item 319: `CompilerSystem`

### 10.1 What is in it

`Library/CompilerSystem.fsi` and `.fss`:
- `args : StringVector = jGetArgs()`, over `systemOps.getArgs`, which wraps `MainWrapper.cachedArgs` in an `FStringVector`;
- `getProperty(what:String, ifMissing:String)`, over `systemOps.getProperty`, which is `ProjectProperties.get(what, ifMissing)` (`nativeHelpers/systemOps.java`).

### 10.2 Who wrote it, when and why

- **Before 2009-04-02 the compiled tests imported `System`.** Sukyoung Ryu moved `CompilerSystem` from `ProjectFortress/LibraryBuiltin` into `Library/`, and "Changed the Compiled2 family tests to use CompilerSystem instead of System" (`508b7cadc2`, 2009-04-02). The name exists because two apis named `System` could not live on one source path.
- **Its `args` was the team's declared hack.** Its api then read: "Right now this is a massive hack, to make the native wrapper use array-like *notation* without actually supporting native-side arrays per se. This should be remedied as soon as is practical." (`git show 508b7cadc2:Library/CompilerSystem.fsi`). The comment stood until 2011-09-07.
- Christine Flood then made `args` a `StringVector`: "Added ZZ32Vector and StringVector. Updated CompilerSystem.args to use them." (`24717d4adf`). That is H6's unboxed vector.
- **The team's last word put `getProperty` into an api named `System`.** David Chase added `ProjectFortress/LibraryBuiltin/System.fsi` and `.fss`, "api System ... This provides lookup equivalent to the internal ProjectProperties lookup", with `getProperty(what:String, ifMissing:String):String` over `systemOps.getProperty` (`30ca1d8c7c`, 2012-06-13, "Added ability to get system properties (and environment vars, etc)"; a snapshot whose message names the work, and the commits of 2012-06-12 hold no such file).
- The revival moved that `getProperty` into `CompilerSystem` on 2026-08-19 (`e700b442d9`), because the second `System` api shadowed the interpreter's and broke six of its tests.

### 10.3 What the one library has in its place

`Library/System.fsi` and `.fss`:
- `args : ImmutableArray[\String,ZZ32\]`, built from the same `MainWrapper.cachedArgs` (`nativeHelpers/programArgs.java`);
- `programName`;
- `getEnvironment` and `getProperty` at `String` and `FlatString`, over `stringOps.getProperty`, which is the same `ProjectProperties.get` (`stringOps.java:80-83`);
- `toDirectoryName`.

The team's interpreter bound the same call (`git show a874948ac:ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/StringPrim.java`, `GetProperty`, line 96-99). The revival bound it to `stringOps` on 2026-11-08 (`8ff5cb7ffd`).

### 10.4 The comparison, design by design

- **`getProperty`.** The same function, the same header and the same Java call in both. The team's own 2012 compiled form was in an api named `System`. Nothing to carry.
- **`args`.** Both read the same arguments. `CompilerSystem`'s type, `StringVector`, is the remedy that the team found in 2011 for a hack that it named in 2009. The remedy that its comment asked for, "native-side arrays", is what the one library has: a generic `ImmutableArray`. Whether that array's store is unboxed is H6's question, decided by P-84 and P-192's table of representations, not by `System`. Under P-26, `StringVector`'s `args` serves the implementation.
- **What `System` has and `CompilerSystem` lacks:** `programName`, `getEnvironment`, `toDirectoryName` and the `FlatString` overloads.
- So the one library's `System` is the better of the two, and `CompilerSystem` holds no design that it lacks. His doubt of 12:31 UTC on 2026-12-14, "Maybe there is something better than in the current system", is answered by the comparison: there is nothing better in it.

**The proof that `System` serves the importers.**
- F-293 counts 27 live importers, and a grep today finds 29 files with `ProjectFortress/hello.fss`. They use `args[i]`, `|args|`, `strToInt(args[0])` and `getProperty` (a grep of each file; the harvest's section 2(d)).
- Probe P2 imports `System.{args, getProperty}` and asserts `|args|`, `args[0]`, `args[1]` and `getProperty`'s default. It prints PASS under walk and compiled on the one library (Receipts, P2).
- F-491 already runs C4's and the APL program's quick checks compiled on the one library, each importing `System` and calling `getProperty`.

### 10.5 Cost

- Each importer's import line changes from `CompilerSystem` to `System`: 27 tests, the team's `Compiled2` family among them, and `hello.fss`. A changed line of a team test is a point to report.
- The deletion removes `CompilerSystem.fsi` and `.fss`. `systemOps` keeps `getProperty` and `getArgs` only for it (fork S1 of `coordinator/CLIMB-BATCH-28.md`, `:440`), so after the deletion nothing binds them, and the deletion rung weighs their removal.
- The harvest sized the respelling at one mechanical rung (section 2(d)).

### 10.6 Recommendation

**Carry nothing. `CompilerSystem` goes with the prelude, and its importers take `System`.**
- By P-37 this is "decided by the record": P-84 decides `args`'s store as H6, and `getProperty` is the same in both. Nothing is declined, so no word of his is needed by P-37's letter.
- His doubt is on record, though, so the coordinator tells him in one line (section 11, item C).
- Run 4's amendment needs the answer only if its tests' move is to take the 27 importers. The move's rule, clause 9, keeps them out today (`CLIMB-BATCH-42.md:1221`). Otherwise the deletion rung needs it.

## 11. For the curator: the declines, in plain lines

**A. Item 663: `<<` and `>>`.**
- The compiler's prelude has Java's shifts: `x << k` takes `k` modulo the width, so on a 32-bit integer `x << 33` is `x << 1`.
- Your P-69 gave the library's shifts the other rule, Swift's and Julia's: a count at or beyond the width gives 0 (or the sign), and a negative count shifts back.
- Carrying `<<` would put two left shifts with two rules in one library.
- The specification never makes `<<` a shift. It lists it only as "much less than", a comparison that chains with `<` and `=`.
- So: `<<` and `>>` go with the prelude. The team's `ShiftTest` and `ShiftTest2` are respelled to `LSHIFT` and `RSHIFT`, every value kept, and `ShiftTest2`'s 16 lines that assert the modulo rule itself go.
- `<<<`, the shift that raises on overflow, is carried at every width.
- The other ways: carry `<<` and `>>` with Java's rule beside `LSHIFT`, which keeps both tests as written; or carry the glyphs as other spellings of `LSHIFT` and `RSHIFT` with P-69's rule, which keeps `ShiftTest` as written and still changes `ShiftTest2`.

**B. Item 667: `IntegerDomainError`.**
- Steele declared it in 2012, but nothing ever raised it. In the same commit his new `CHOOSE` returned 0 rather than raise it.
- Its only uses are placeholder throws in his BirdyLib experiment, commented "Yeah, right!".
- The integer operations already raise `IntegerOverflow` or `DivisionByZero` (P-73, P-153).
- So it goes with the prelude, and no test changes.
- The other way: carry it as one declaration that nothing raises.

**C. Item 319: `CompilerSystem`, for his information.**
- His doubt was whether it holds something better than `System`. It does not.
- Its `getProperty` is the same call as `System`'s. In 2012 the team itself put the compiled `getProperty` into an api named `System`.
- Its `args` is what its own 2009 comment called "a massive hack" until real arrays existed, and the one library's `System` has the real array.
- So it goes with the prelude, and its 27 importers change one import line each.

## 12. The pieces for batch 42

Under P-33's rule of 05:21 UTC on 2026-12-18 these are batch 42's, placed by run 4's amendment. The planner cuts and places them. This is a proposal by shared files.

- **The integer piece**, about one rung: item 663's `<<<`, item 664's averages and item 666's constants (with the optional getters), at all nine or eight types.
  - Files: `Library/FortressLibrary.fsi`/`.fss` (`Integral`, `ZZ32`, `ZZ64`, `NN64`, `ZZ`), `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`/`.fss` (`NN32` and the four small types), four helpers in `nativeHelpers/` beside rung I's, and `Specification/basic-lib/basic-integers.tex` with its Appendix I entry.
  - Tests: cases in the integer and small-integer family files.
  - It depends on rung I, which has landed (`e143d45f00`). It shares files with run 4's library rung (R-1559 and its siblings, `CLIMB-BATCH-42.md:2327`), a planner's check.
  - `AverageTest` then runs on the one library as written. `Integer.test` moves once item 663's decline half is answered and `ShiftTest`'s and `ShiftTest2`'s shift lines are respelled, or once the planner splits the file.
- **The other piece**, about half a rung: item 665 on `RR64` and `RR32`, item 668's 57 names, and item 669's three methods with `String`'s `indexOf`. It can join run 4's library rung.
  - Files: `FortressLibrary.fsi`/`.fss` (`RR64`, `String`, the names), `FortressBuiltin.fsi`/`.fss` (`RR32`, beside `Char`).
  - Tests: cases in `IntegerMaxNumMinNum.fss` or the floats' file, `NativeHelperFamilyCharWalk.fss` and `StringTests.fss`.
- **On his word:** the respelling of `ShiftTest`, `ShiftTest2` and `IntegralOpsRungN`'s shift lines (item 663's decline half), in the rung that moves `Integer.test`, at the latest the deletion rung. Item 667 needs no work.
- **Item 319:** the 27 importers' import line, in a tests' move of batch 42 or in the deletion rung. Then the deletion removes `CompilerSystem`.

## 13. For the record

**Defects.**
1. The one library's `indexOf` on a string that is not flat answers some index of the character, not the first: `Indexed`'s body is a parallel `for` that exits with the index its task finds (`Library/FortressLibrary.fss:2429-2437`). `CatString` (`Library/String.fss:75`) inherits it, while `FlatString` answers the first (`Library/FlatString.fss:101-104`). The contract, "an index", allows it, so it is a design difference rather than a defect of the contract. Read in the code; no run shows it. The carry of item 669 settles it.
2. `System`'s `programName` is the team's stub `""` (`Library/System.fss`, `programName : String = ""`, unchanged since `a874948ac`), though its comment says "the name by which the Fortress program was invoked". `ledger-find:programName` finds no row. Neither `CompilerSystem` nor the prelude has a better word. Read in the code; no run shows it.
3. `Specification/basic-lib/basic-integers.tex:19-20` and `:79` still speak of five integer types. This is already routed as a settled fix to the specification's line (`compile-ladder/climb-batch-42c/RECORD.md:163`), so it is not new.

**Sentences of the specification made false.** None. Nothing was edited.

**Decisions.** Each lands as a default under the rule of 10:0x unless he stops it, except the two declines, which wait for his word by P-37.
- Item 663 split into a carry of `<<<` and a decline of `<<` and `>>`. The other ways and the evidence are in sections 3.5, 3.7 and 11.A.
- Every carried integer design is declared at all nine types, or all eight fixed widths, not the prelude's five (P-202's reason; P-196; P-27).
- The averages are one body in `Integral` (probe P1), not one per type.
- The constants keep the getters beside them. Extending the getters to six more types is left to the planner.
- The character names are completed with JDK 25's four isolate directionalities (P-198).
- `String`'s `indexOf` answers the first index, which goes beyond item 669's text (section 9.4). The coordinator may split it into an item of its own.
- Item 319 is "decided by the record", not declined. The coordinator may judge it a decline, and section 11.C then serves.

**For FACTS** (hand-over; this brief does not let me write FACTS).
1. **The prelude's `<<` and `>>` take the count modulo the width, and its `<<<` is the arithmetic shift ⌊x·2^k⌋ that raises `IntegerOverflow`, the specification's `shift` at a fixed width.**
   - Limits: compiled path only, since walk's library has none of the three.
   - The choice a later worker would get wrong: reading `<<` as `LSHIFT`. They differ beyond the width and at a negative count.
   - Evidence: read in the code, `nativeHelpers/simpleIntArith.java:352-393`, and the team's `ShiftTest2.fss:103-122`; no run here. F-124 could carry it.
   - Detail: section 3.1.
2. **The specification lists `<<`, `<<<`, `>>` and `>>>` only as chaining comparison operators (≪, ⋘, ≫, ⋙), in the revised text and the Working Draft alike.**
   - The choice a later worker would get wrong: giving one a shift meaning and writing it unparenthesised beside `=`.
   - Evidence: read in the text, `Specification/appendices/operators.tex:457-476` and `:515-518`; no run here.
   - Detail: section 3.3.
3. **`library_tests/Integer.test` runs nine programs, so its six plain integer tests move to the one library only with `ShiftTest`, `ShiftTest2` and `AverageTest`.**
   - Evidence: the file's `tests=` line.
   - Detail: section 3.7.
4. **`CompilerSystem` is a name forced by two apis called `System`.** Its `args` was the team's declared hack until 2011, and the team's 2012 compiled `getProperty` was in an api named `System`, with the same `ProjectProperties.get` as the interpreter's.
   - Evidence: `git show 508b7cadc2:Library/CompilerSystem.fsi`; `24717d4adf`; `git show 30ca1d8c7c:ProjectFortress/LibraryBuiltin/System.fsi`.
   - F-293 could carry it.
   - Detail: section 10.2.
5. **The overflow-free averages written once over `Integral[\I\]` with the one library's `BITAND`, `BITOR`, `BITXOR`, `RSHIFT`, `+` and `-` run at all nine integer types, on both paths.**
   - Limits: written as a program's generic functions, not as `Integral`'s methods.
   - Evidence: probe P1, PASS under walk and compiled on the one library, on `8d7128af67`.
   - Detail: section 4.5.
6. **On JDK 25, `Character.getDirectionality` answers 19 to 22 for the isolate controls, beyond the prelude's names, which stop at 18.**
   - Evidence: receipt J1.
   - Detail: section 8.4.

**Commands worked out.** To find the commit that first holds a text across the conversion's cut links, test the file at each commit by date. `git log -S` stops at a parentless snapshot:

    for c in $(git log --reverse --format=%h main --since=<day> --until=<day>); do
      n=$(git show $c:<path> 2>/dev/null | grep -c '<text>'); [ "$n" -gt 0 ] && { git log -1 --format='%h %ad %an %P %s' $c; break; }; done

An empty `%P` marks a snapshot. Then check that the commit before it by date lacks the text.

**Rules for the skills.** None new.

**Questions for the curator.** Two decisions not taken, by P-37's letter: item 663's `<<` and `>>`, and item 667. Each is in section 11 with its other ways. The current behaviour after the deletion: without his word the prelude cannot be deleted, and both stay in the prelude.

## Receipts

The probes ran in `/home/user/fortress-harvestprobe`, seeded by `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base42d /home/user/fortress-harvestprobe - 8d7128af67`, with the setup lines of `build-and-caches.md`. The one library's fourteen jars were compiled into a private caches folder:

    FORTRESS_LIBRARY=one FORTRESS_CACHES=$PWD/tmp/onelib bin/fortress junit ProjectFortress/one_library_tests/OneLibraryComponents.test
    ...
    Time: 434.616
    OK (14 tests)

Each compiled run used `FORTRESS_LIBRARY=one FORTRESS_CACHES=$PWD/tmp/onelib`, `bin/fortress link P.fss`, then `bin/fortress run P`. Each walk run used `bin/fortress P.fss`.

**P1, item 664** (`tmp/p1/AvgProbe.fss`). The two generic functions of section 4.5, and 23 asserts over the nine types, through a `typecase` that prints each result with its type, as `ProjectFortress/tests/SmallIntegerTypes.fss` does. Among them:

    assert(shown(floorAvg(a0, a1)), "-1 : ZZ8", "ZZ8 floor average of MIN and MAX")
    assert(overflows(fn () => a2 + a1), true, "ZZ8 126 + 127 overflows, so the naive average raises")
    assert(shown(ceilAvg(c0, c1)), "128 : NN8", "NN8 ceiling average of 0 and 255")
    assert(shown(ceilAvg(h0, h1)), "9223372036854775808 : NN64", "NN64 ceiling average of 0 and MAX")
    assert(shown(floorAvg(z0, z1)), "-2 : ZZ", "ZZ floor average of -7 and 4")

Output:

    walk:      PASS
    compiled:  == link AvgProbe / link rc=0 / == run AvgProbe / PASS / run rc=0

**P2, item 319** (`tmp/p2/ArgsProbe.fss`):

    component ArgsProbe
    import System.{args, getProperty}
    export Executable
    run(): () = do
      assert(|args|, 2, "|args| counts the two arguments")
      assert(args[0], "alpha", "args[0]")
      assert(args[1], "beta", "args[1]")
      assert(getProperty("harvest.probe.none", "fallback"), "fallback", "getProperty's default")
      println("PASS")
    end
    end

Run with the arguments `alpha beta`:

    walk:      PASS
    compiled:  == link ArgsProbe / link rc=0 / == run ArgsProbe alpha beta / PASS / run rc=0

**P3, items 665 and 669** (`tmp/p3/PairProbe.fss`). `minNumMax` and `minMaxNum` as the prelude's bodies over `RR64`. `lastIndexOf`, `backto` and `before` over `String` with `BIG MAX[\ZZ32\][i <- s.indices, s[i]=c] i`, as `upto` and `beyond` use `BIG MIN`. 20 asserts, among them:

    assert(q.isNaN, true, "MINNUMMAX puts the NaN last")
    assert(r.isNaN, true, "MINMAXNUM puts the NaN first")
    assert(m0.isNaN AND m1.isNaN, true, "the one library's MINMAX gives NaN on both sides")
    assert(backto(s, '/'), "c", "backto, the last slash")
    assert(before(s, '/'), "a/b", "before, the last slash")
    assert(lastIndexOf(s, '/').get, 3, "lastIndexOf, the last slash")

where `s = "a/b/c"`. Output:

    walk:      PASS
    compiled:  == link PairProbe / link rc=0 / == run PairProbe / PASS / run rc=0

The first walk run of P3 stopped with "Syntax Error" at `s[(BIG MAX ...) + 1 :]`, a slice written inside the index. With the index bound first, as `beyond` writes it (`n = ...; s[ (n+1): ]`), it passed. That was my spelling, not a defect.

**J1, item 668.** A Java program that lists `Character`'s byte constants, and `Character.getDirectionality(0x2066)`, run by `/usr/lib/jvm/java-25-openjdk-amd64/bin/java Cats.java`:

    DIRECTIONALITY_POP_DIRECTIONAL_FORMAT = 18
    DIRECTIONALITY_LEFT_TO_RIGHT_ISOLATE = 19
    DIRECTIONALITY_RIGHT_TO_LEFT_ISOLATE = 20
    DIRECTIONALITY_FIRST_STRONG_ISOLATE = 21
    DIRECTIONALITY_POP_DIRECTIONAL_ISOLATE = 22
    getDirectionality(U+2066) = 19
    java 25.0.5.1

**The first appearances** (section 1's method), each with the commit before it that lacks the text:

| design | first commit | snapshot | before it, lacking |
|---|---|---|---|
| `<<`, `>>`, `<<<`, averages | `4180a0dace` Steele 2012-05-18 | yes | `df976d95b0` 2012-05-17 |
| constants | `e177c3e2c2` Steele 2012-05-22 | yes | `4180a0dace`, `2a2471c690` |
| `MINNUMMAX`, `MINMAXNUM` | `da52915878` Steele 2011-07-22 | yes | `9d018a1aa0` 2011-07-21 |
| `IntegerDomainError` | `304f2743af` Steele 2012-06-12 | no | `c0316daba5` 2012-06-12 |
| BirdyLib's throws | `49fdd2bad1` Steele 2012-06-14 | no | `6b5517af61` 2012-06-14 |
| character names | `2f5eb0a16e` Steele 2011-06-24 | no | its parent |
| `backto`, `before`, `lastIndexOf` | `655e65d530` Steele 2012-06-05 | no | its parent `14c69eec9e` |
| `upto`, `beyond` (one library) | `9fadbf62e6` Steele 2010-02-11 | no | `7bc98576c5` 2010-02-11 |
| `minimum`, `maximum` getters | `f637064e31` Spiegel 2008-08-18 | no | `0aaf3f4050` 2008-08-18 |
| `getType`, `getDirectionality` | `6eeaa1828a` Lee and Steele 2008-07-09 | no | `dbab4b6619` 2008-07-09 |
| `CompilerSystem` moved to `Library/` | `508b7cadc2` Ryu 2009-04-02 | no | |
| `args : StringVector` | `24717d4adf` Flood 2011-09-07 | no | |
| compiled `System.getProperty` | `30ca1d8c7c` Chase 2012-06-13 | yes | the commits of 2012-06-12 |
