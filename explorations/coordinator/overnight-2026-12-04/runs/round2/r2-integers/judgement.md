<!-- The judge's ruling on round 2's chunk "r2-integers" of the FACTS re-sort (F-124, F-125, F-132, F-261, F-263, F-305, F-326, F-331, F-403, F-411, F-172), 2026-12-04: one verdict per entry with the source checked, the scratch trial, the measures, and the lines for the coordinator and the chunks that follow. 4 apply, 7 hold (group G1, held for one false sentence of F-263). -->

# Judgement: chunk "r2-integers"

Kind: facts, re-sort mode (`plan.md` is in the folder). Base: `main` at `c8f927bd1`; the eleven lines, the rows they name and P-37, P-38, P-69, P-72, P-73, P-153, P-161 are as the assessment read them. Read: `proposals.md`, `proposals.apply`, `proposals.add`, `clean.txt`, `repoint.md`, `concepts.md`, `findings.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (head and every entry's claims), `resort.md`, `judge.md`, `writer.md`, `GOAL.md` (gates); round 1's `judgement.md` and `queue.md` (`runs/chunks/integers/`); each entry's line on `main`; a word diff of round 1's text against round 2's for F-305, F-403, F-411, and of `main`'s F-326 against its new line (each change is one that `proposals.md` names).

**Verdicts: 4 apply, 7 hold.** Applied: F-305, F-326, F-403, F-411 (with the new row `R-?1`). Held, as one group: G1, F-124, F-125, F-132, F-261, F-263, F-331 and F-172.

## The groups

- **G1, held: F-125 into F-124; F-124's compiled overflow to F-132 and its compiled `narrow` and `asZZ32` to F-331; F-132's power rows to F-263 and its P-72 and P-161 to F-331; F-261 into F-263; F-172's pointer to F-124 for walk's limit.** F-263's final text adds: "for a variable base at a negative integer exponent, `RR64`'s and `QQ`'s powers give the fraction by reading the code, and no test asserts it through their declarations." That is false for `RR64`: `ProjectFortress/tests/NativeHelperFloatMixedWalk.fss`, a gated walk test since `e4872ad93`, binds `two: RR64 = 2.0` and `n2: ZZ32 = -2` and asserts `(two^n2).asString` is "0.25" ("RR64 2.0^ZZ32 -2"), through `RR64`'s `opr ^(self, b:ZZ32)` on `simpleDoubleArith.doublePowInt` (`Library/FortressLibrary.fss`), and `(two^(-zbig)).asString` is "0.0" at a `ZZ` exponent. For `QQ` the sentence holds (no test takes a `QQ` variable's power at a negative exponent; `tests/QQPowerExponent.fss` uses positive ones). The sentence came from `check.md`'s proposed wording, whose bounded search found `NativeHelperFamilyFloatWalk.fss` and `NativeHelperFamilyFloatMixedCompiled.fss` and missed this test; checked as if no source had been seen, it says more than the tree. A worker would treat `RR64`'s negative power as untested, and write a test that exists or not rely on one that is gated. Gate 5 fails on what the group writes. F-263 cannot be held alone: F-132's new text keeps only "The prelude's powers break the rule (F-263)" for R-524 and R-525, which `main`'s F-263 does not name, and F-261's merge needs F-263's new line; F-124, F-132 and F-331 give and take claims among themselves, F-125 merges into F-124, and F-172's "(walk's limit: F-124)" holds only with that merge. Applied in part, a claim would leave FACTS or stand twice. Every other fix that `check.md` asked of G1 holds at its source (below). Queue items 1 to 7.
- **F-305, F-326, F-403 and F-411** are groups of one: no claim moves between them and another entry of the chunk in this round. F-411's new row lands with F-411. F-305 keeps `NN32`'s `CHOOSE` binding, which F-313 (landed) no longer names; no other part crosses.

## The entries

- **F-124: hold, G1.** The fix round's "The prelude's `ZZ` `<<<`" holds: the only `<<<` on `ZZ` is `CompilerBuiltin.fss`'s `opr <<<(self, other:ZZ32): ZZ` over `jAPShiftLeft`, asserted in `compiler_tests/IntSemanticsRungB.fss` ("row 386"). "`<<` and `>>` take the count modulo the width ... `<<<` ... raises `IntegerOverflow` where a left shift loses a bit" holds (`CompilerBuiltin.fss`, the `...ByIntMod32`/`...ByLongMod64` and `jIntShift`/`jLongShift` bindings; `rung-int-semantics-compiled/REPORT.md` section 5, "Shift counts: three shapes in the tree"). "the one library declares none of the three" holds on the integer types; `Library/FortressLibrary.fss` declares `<<` and `>>` on `Range[\I\]` (`shiftLeft`, `shiftRight`), so the next run may scope it. Held only with its group.
- **F-125 (merge into F-124): hold, G1.** Every claim lands in F-124's text, as `check.md`'s coverage found. Held with F-124.
- **F-132: hold, G1.** The fix round's "There, on `ZZ32` and `ZZ64`, ..." and "Their negation ..." hold: the prelude and the one library bind the same helpers (`CompilerBuiltin.fss` `jIntOverflowingAdd`, `jIntOverflowingMul`, `jIntOverflowingNeg`; `Library/FortressLibrary.fss` `simpleIntArith.intOverflowingAdd` and the rest), `Math.multiplyExact` in `simpleLongArith.longOverflowingMul`. "under the one library for `^`, `CHOOSE` and `LCM`" without "too" holds by `compile-ladder/gate/suite-compiled.tsv` (`FixedWidthOverflowRungB.fss` `prelude`, `PowChooseLcmRungE.fss` `one`). Held only with its group.
- **F-261 (merge into F-263): hold, G1.** Its claims land in F-263's unsigned sentence and F-331's rule; the route (`powerCount32`, `highExponent32`) and the probe's date hold (`Library/FortressLibrary.fss`; `reviews/integer-power-fable-judgement.md` section 8). Held with F-263.
- **F-263: hold, G1, for the sentence above.** Its other changes hold: R-523, R-524 and R-525 each with the row's own words (R-524 "for every result in [2^31, 2^32)"; R-525 `unsignedLongExp`, `return a + b;`), the fold's two values (`IntegerLiteralFoldingVisitor`, `POWER`), the unsigned route, "a numeral such as `2`" (F-341), "By reading" for microGPT. The fix: name `tests/NativeHelperFloatMixedWalk.fss` for `RR64`'s power at a negative `ZZ32` exponent and keep "read in the code, not tested" for `QQ`'s alone, or cut the clause.
- **F-305: apply.** The fix round's "Each helper gives the exact coefficient, or raises `IntegerOverflow` where it does not fit" restores the old opening's claim; `intOverflowingChoose` throws inside the table where `intSlowCautiousChoose` answers -1 (`34 CHOOSE 16`), and past it (`nativeHelpers/simpleIntArith.java`, `intOverflowingChoose`). The fold (`if (k > (n >> 1)) k = n - k;`) and "the smallest of these" hold (report section 1; section 9, "Decisions": "`34 CHOOSE 17` is the least coefficient past the table"). "Both libraries bind `NN32`'s `CHOOSE` to `simpleUnsignedIntArith.unsignedIntOverflowingChoose`, which calls the `ZZ64` helper; on the compiled path both libraries pass its arguments through the `NN32` argument transfer" holds: `CompilerBuiltin.fss` `opr CHOOSE(self, other:NN32)` through `jMakeZZ32FromNN32`; `FortressBuiltin.fss` `opr CHOOSE(self,b:NN32)`; the checker's rewrite (`references/compiler.md`, the six transfer helpers); `unsignedIntOverflowingChoose` calls `longOverflowingChoose`. The sweep sentence is round 1's, ruled right (report sections 5 and "For FACTS"). The cold reader's open points ("walk's glue arithmetic", "safe-bound table", `NN64`'s `CHOOSE`) change no action.
- **F-326: apply.** "(R-908; P-38, the curator's rule that the prelude's text is not repaired)" puts back the words that the line before `218489d2a` held ("(P-38, R-908)"); P-38: "The compiler prelude's own text is not repaired". The cold reader reads it so. Its other open points ("the library's `=`" on long tuples; R-112's limit) are in the landed text, not this round's.
- **F-331: hold, G1.** The fix round's test list ("the expected failure `compiler_tests/XXXZZNarrowRungP` (R-349)", R-349's test cell) and "The getters' 5 bare helper bindings are among the one library's live native bindings that F-32 counts" hold (R-349; F-32's opening). The `asZZ32` evidence holds (`SKEPTIC.md`, `SkAsZZ32`; no `compiler_tests/` or `library_tests/` program asserts it out of range); section 7 is "Loud to quiet: `narrow`". Held only with its group.
- **F-403: apply.** "within P-37, which adds no declaration to the compiler's prelude" holds: P-37, "So no declaration is added to the compiler's prelude". "That form is the rung's default (fork E1), which the curator has not decided" holds: `CLIMB-BATCH-35.md` item 10, E1, "**Default: so.**"; `PLAN-history.md:3601`, B.worker.2 ("the curator has decided neither (F-403, F-411) ... Default: as landed"). The suite list runs `tests/BooleanEquivalenceWalk.fss` under `one`. The `APPROX` sentence's cut passes the removal test (F-430's opening leads to it; no live file cites F-403 for it). The cold reader reads the open default right; its "fork" against the skill's sense of "to fork" is a term (`concepts.md`).
- **F-411: apply, with `R-?1`.** "the rung's default (fork B1, which extends fork E1's), which the curator has not decided" holds (`PLAN-history.md:3601`). "its correction the curator's open question (R-?1)" holds: `PLAN.md:796`, E.skeptic.3, "Correct the text in the revision form? No default on record". The row: one defect, no `F-N` or `P-N`, 856 characters, notes 432; its sentences hold against `booleans.tex` and `opr NOR` in `Library/FortressLibrary.fss`, as round 1's judge and the checker found.
- **F-172: hold, G1.** Unchanged from round 1; its "(walk's limit: F-124)" holds only with F-125 merged. `check.md`'s point for the judge (whether these passages are the team's text or the revival's revision, `rung-spec-integer-rules/decision-record.md` section 1) is for the next run of G1: the second cold reader asks it too, and it decides how a worker weighs a conflict.

The second cold reader's other points on the applied entries are terms (`concepts.md`) or sentences that this round does not change; none would make a worker act wrongly.

`check.md`'s point "for the judge, not counted", the few words of P-38 beside the prelude's rows in G1: R-441, R-523, R-524, R-525, R-453, R-1208 and R-383 each name P-38 in their notes, and `resort.md` keeps whose a decision is beside a pointer "where the old entry or the row says it". No old line held them, so no entry is held for it; the next run of G1 owes them, once in each of F-124, F-132 and F-263.

## The trial and the checks

- Mechanical checks on `final.apply` (no `final-splits/`) and on `final.add` (no `final.rewrite`): both print nothing.
- Scratch copy at `/home/user/fortress/tmp/judge-r2-integers/` (FACTS, POSITIONS, the ledger and their three histories copied at their paths, the rest of the tree linked; removed after): `ledger.py add` of `final.add`'s row gave "row 1253, in "4. Operators and overloading under walk""; `R-?1` replaced by `R-1253` in a copy of `final.apply` (the real number is the landing's); `ledger-clarity/apply.py` gave "0 changes"; `record.py apply --by 'the re-sort, chunk r2-integers'` gave "F-305: rewritten", "F-326: rewritten", "F-403: rewritten", "F-411: rewritten", each line then equal to its line in the copy; `record.py check --base HEAD` exits 0, "FACTS.md 331 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, section 1, size 2", the same reports as on `main` but for the four entries' sizes; `ledger.py check`: 1,252 rows (`main` 1,251), "0 fail the template". Nothing on `main` changed.
- Lengths by `wc -c` of each applied line, in bytes with the newline: F-305 1,393; F-326 1,230; F-403 1,419; F-411 1,450; the row 859.

## The measures

Characters are whole lines without the newline, as `record.py check` counts them (`R-?1` as written).

- Entries: 11 old; 9 as proposed; 11 as judged (the merges held).
- Characters: 12,649 old; 14,397 as proposed; 13,096 as judged. The four applied entries: 5,027 to 5,474 (+447).
- Openings' characters: 1,836 old; 963 as proposed; 1,495 as judged. The four applied: 696 to 355.
- Claims of `plan.md`: 96. As proposed: kept 73, moved 15 (F-124's 4 to F-132 and F-331, F-125's 7 and F-261's 3 by their merges, F-132's power rows to F-263), sent to a row 1 (F-411 claim 5, its verdict kept), kept for a receiver's chunk 0, removed 3 (F-261 claim 1's example, F-263 claim 6, F-403 claim 10), moved before this round 3 (F-403 claims 7 to 9, in F-429 since overloading's step 7), gone at the base 1 (F-403 claim 11). As judged: the four applied entries' 38 claims, kept 32, sent to a row 1, removed 1, moved before 3, gone 1; G1's 58 claims stay in their lines on `main`.
- Rows rewritten: 0. Rows added: 1 (`R-?1`, the specification's `NOR` entry).
- Entries over 600 characters: 10 of 11 old; 9 of 9 as proposed; 10 of 11 as judged.
- Tokens that the writer stream wrote: 61,189 (`writer-1.log`) and 20,890 (`writer-2.log`), 82,079 in all.
- The checker's table (characters after "- F-N ", as `check.md` counts), with the final text:

| Entry | Old | Round 1 | Checker's new (first text) | Final | Verdict |
|---|---|---|---|---|---|
| F-124 (with F-125) | 1,111 + 655 | 1,168 | 1,342 | 1,398 | hold |
| F-132 | 1,229 | 1,839 | 2,054 | 2,072 | hold |
| F-263 (with F-261) | 1,709 + 312 | 1,694 | 2,137 | 2,236 | hold |
| F-305 | 1,460 | 1,245 | 1,332 | 1,384 | apply |
| F-326 | 1,155 | 1,155 | 1,221 | 1,221 | apply |
| F-331 | 1,317 | 1,633 | 1,822 | 1,873 | hold |
| F-403 | 1,244 | 1,770 | 1,349 | 1,402 | apply |
| F-411 | 1,136 | 1,339 | 1,391 | 1,435 | apply |
| F-172 | 1,233 | 1,304 | 1,304 | 1,304 | hold |

## For the coordinator

- R-442 holds several defects that can each be fixed and closed apart (the conversions of `ZZ32` into `RR64` and `NN32` into `ZZ64`, `RR64`'s `check`, `/` on `ZZ32`, `^` on `ZZ64`, the shifts on `NN32` and `NN64`, `GCD` and `LCM` on `NN32` and `NN64`): split it (`proposals.md`, F-124). The skill cites it for `RR64`'s conversion (`references/compiler.md`), which confused the second cold reader.
- `explorations/coordinator/tools/orientation/regression/key.md:661`, "The compiled run of `≡` on two booleans is in no gated test", is false: the suite list runs `tests/BooleanEquivalenceWalk.fss` under `one` (`concepts.md`, "For the skill writer").
- F-326, for a later pass (not this round's): its "Both paths" carries no limit for a compiled value object with a `var` field (R-112), and "The library's `=` on a tuple of four or more elements" does not say which library.
- The compiler's prelude's integer powers take only an exponent of their own type, so a compiled `two^e` with `e: NN32` is a static error, and no row holds it (`assessment.md`, F-263, "For the coordinator").
- `concepts.md` gains two lines from the second cold read: "It builds P-N", and "fork" against the skill's "to fork".

## For the next run of G1

The whole of G1 waits for one fix and takes three more while it is open; every other part of its text held at its source this round.
- F-263: the variable-base clause, as above (`tests/NativeHelperFloatMixedWalk.fss`, "RR64 2.0^ZZ32 -2").
- F-124, F-132, F-263: the few words of P-38 beside the prelude's rows, once in each.
- F-124: "the one library declares none of the three" on the integer types (it declares `<<` and `>>` on `Range`).
- F-172: whether the integer chapter's passages are the team's text or the revival's revision (`rung-spec-integer-rules/decision-record.md` section 1), settled by a read.

## For the chunks that follow

- Held G1: F-124, F-125, F-132, F-261, F-263, F-331 and F-172 keep their lines on `main`. No other chunk's plan names them as giver or receiver; the pointers that chunk natives wrote to F-132 (overflow under walk) and F-331 (a low-bits name wraps) hold with either text. G1's departures from the map wait with it: F-261 into F-263, not F-331; F-261's claim 3 a limit, not a row; F-263's claim 6 removed; `Integer3.fss` with F-124's claim 5 to F-132.
- F-313 (chunk integers, landed) gave `NN32`'s `CHOOSE` binding to F-305; F-313's line names none, so F-305, applied, is its one home. Nothing to cut.
- F-403's claims 7 to 9 stand in F-429 and its claim 10 in F-430 (chunk overloading, landed); nothing waits.
- F-305 and F-411 depart from the map's "stays as it is": each is rewritten in place, with no claim moved.
- `repoint.md` has no line for the applier, and no line outside FACTS needs a change for the applied entries; `final-repoint.md`, `final.rewrite` and `final-splits/` are not written.
