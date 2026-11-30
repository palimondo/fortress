<!-- The record-landing checker's verdict on climb batch 37b's first round: each change of owed.md against its ground, for coverage, fidelity, form and routing, with each failure's correction. -->

# The check of climb batch 37b's record-landing, round 1

Read at AT `fc9b75abb`, in `/home/user/fortress-landing-37b`. `record.py apply` refused the whole of `record.apply` (mech-1.md), so the worktree holds none of the entries writer's FACTS or POSITIONS changes. The entries below were checked against their lines in `record.apply`, with the old text from `facts-extract.sh` at AT. Row 1163 (C45) and the routing were checked in `git diff fc9b75abb`.

## FACTS, POSITIONS, histories and rows

- C1 to C16: pass (weight none).
- C17, F-314: pass. The head keeps "but `ZZ`'s `CHOOSE` out of range", against owed.md. `entries-report.md` names this with its reason: without the exception the head would say that every glue value is kept, which the body (glue 1, now 0) makes false. The new sentence "Out of range, `ZZ`'s `CHOOSE` answers as F-316 states for the five integer types" loses no condition. F-316 holds `k < 0`, or `k > n` at a natural `n`. The provenance names rung U's report, which holds row 887 (`rung-characters-past-ffff/REPORT.md:22`).
- C18, F-316: pass. The test and item 333's pointer stay. The repeated rule goes.
- C19, F-323: FAIL, fidelity.
  - Passage: "`FlatString`'s `=` and `flatConcat` at a `Char` name new helpers that compute as their glue did, except at a `Char` past U+FFFF, where F-420 (one code point on both paths) holds."
  - Source: the old text at AT limits the exception to one helper: "except that `flatConcat` at a `Char` past U+FFFF appends the whole character". The new clause drops the name `flatConcat`, so the exception now reads as covering `=` too. Neither the old text nor F-420 says that.
  - Correction: "..., except that `flatConcat` at a `Char` past U+FFFF follows F-420."
- C20 to C22: pass.
- C23, F-329: pass. The new sentence points to F-420, which states the parse ("The parser reads it written as itself, alone or followed by its code"). The `Literal.rats:467-473` re-map stands.
- C24 to C27: pass.
- C28, F-363: pass. The new sentence matches review finding 1 and rows 1006 and 1163: `n^2!` runs (`tests/PostfixAfterExponentiation.fss`, review Part 1: 1009), and walk still refuses `a[1]^2!` (row 1163), with the workaround. The writer put P-26 and the team's 2008 commits in the provenance note, not the entry. `entries-report.md` names this with its reason ("What an entry is": no rule that holds for every decision as an entry's reason). The note's dates and commits match the review, section 2 (`0f49d86983` 2009-11-06, `9ac5af5401` 2011-12-05). Past 600: the new sentence is kept by question 1, as named in the report.
- C29, F-363's history: FAIL, coverage (from mech-1.md) and fidelity.
  - Coverage. Passage: `record.apply:15-19`, the change line `- F-363 ...` with its own note, then a separate block `note F-363`. Source: mech-1.md, "record.py apply": "line 18: F-363 is noted and changed, or noted twice, in one call". The whole apply is refused, so none of C17, C18, C19, C23, C28, C29, C30, C37, C38, C40 to C44 stands in the worktree, and `lengths.py` saw "0 entries changed". Correction: delete the `note F-363` block, and append its words to the `note:` of F-363's change line (lines 15-16), so that F-363 has one block. Then rerun the checks, `lengths.py` among them.
  - Fidelity. Passage: "walk refused a postfix operator after an unparenthesised postfix application, such as x!!". Source: review finding 2 (`reviews/batch-37b-review.md:300`): the form should be added as a case "if the form can be written, which the worker's `x!!` may not show, since `!!` is itself an operator name". Giving `x!!` as an example says more than the ground. Correction: drop ", such as x!!", or write "the worker gives x!!, which may not show it, since !! is itself an operator name".
- C30, F-367: pass. "a top-level variable of arrow type, mutable or not" follows owed.md and row 1019's notes at the base: a mutable top-level variable receives the instance through `putVariable` and `assignValue`. The test stays in the list.
- C31 to C36: pass.
- C37, F-417: pass. F-384 says that `forTypecase` binds each name of a tuple pattern to its element, compiled. F-382 is untouched.
- C38, F-418: pass. The new sentence follows F-335 ("`Thread`'s four raise `FailCalled` ... until `spawn` compiles (row 82)").
- C39: pass.
- C40, F-420: pass. F-420 is the one home of the past-U+FFFF behaviour. The meaning is unchanged: one semicolon became a full stop.
- C41, F-420: pass. The source list and the test list go to the report section, which gives each row's files and tests (`rung-characters-past-ffff/REPORT.md:22`). What stays past 600 is named in the report (question 2 on rows 912 and 931).
- C42, F-421: pass. The cut text (`LessThan`'s and `GreaterThan`'s answers, `LEXICO Unordered`, `isNothing`'s body) is in the home that the provenance names (`rung-library-numbers-comparisons/REPORT.md:17-20`). `DIVMOD`'s body, its overflow, `DivisionByZero` and the prelude stay. "The compiler's prelude" makes the old "The prelude" precise and keeps its meaning (P-37).
- C43, F-421: pass. About 1,270 characters. What stays past 600 is named in the report.
- C44, P-174: pass on content. The words differ from AT only by the cut sentence and "too" (word diff; `words-subset.py` pass). Decision, before and after: "A numeral's type exists only at compile time ... every number type, the library's too, takes a numeral through a coercion generic over the four numbers." Unchanged. Reach (every number type) and requirement (a coercion's body computed at compile time; a numeral type only as a coercion's or an operator's parameter type) are unchanged. Rows 1132 and 1131 stay. It stands in the worktree only once C29's coverage failure is fixed.
- C45, row 1163: pass. The new notes cite `d115a03b46` (this refusal) beside `db28b3291e` (`a^b!`), both of 2008-01-17, and P-26 with the 2009, 2011 and 2012 dates, as review section 2 (`:66-67`) and finding 1 give. The claim, the status and the other cells are unchanged. `apply.py` applied it.
- C46, C47: pass (writer none).

## PLAN, PLAN-history, the queue and INDEX

- C48, `PLAN.md:9`: pass.
- C49, `:10`: pass. The gate is `d56b64bcb0`, run 2, `climb-batch-37b/gate/`. The review is first among the reviews.
- C50, `:11`: pass.
- C51, `:13`: pass. Both runs landed, both reviews committed, no batch planned, the base build after the removal of `/home/user/fortress-base37b` (9.58 GiB under 10 GiB). The rest is kept.
- C52, the new line after `:63`: pass. Rows 1162, 1165, 1164 and 1166 match their claims in rows.md. The three promoted tests and the postfix case match findings 5 and 2.
- C53, `:63`: pass. P-26 with `db28b3291e`, `d115a03b46` and the 2009, 2011 and 2012 dates.
- C54, `:61`: pass. Row 1135's clause and review-routed.1 go. Row 1151's words follow its rewritten claim ("a numerals' array literal at a declared number array type").
- C55 to C59: pass. Row 579's line keeps the numeral half: brackets, `truncate` and `even`, matching the rewritten claim.
- C60: pass. Moved whole, reason: built by `c94f7cefc` (rows 456 and 457).
- C61: pass.
- C62: pass. Moved, reason: built by `8eb16ab54`. Item 333 stays open.
- C63: pass. Moved with item 409. Reason: the fix `c94f7cefc` removes the question.
- C64 to C66: pass.
- C67, `:810`: pass. The line is moved word for word, not rewritten as it moves. `routing-report.md` gives the reason (the word-for-word comparison of `plan-moves.py`). The ground, P-26 with the dates and not P-180, is stated in the lead bullet of PLAN-history's new section. The move's reason is a decision (P-26), not a word of his, and nothing goes to (a).
- C68: pass. Not consequential, so it closes as landed.
- C69: pass, by C44's cut. That cut stands only once C29's coverage failure is fixed and `record.apply` applies.
- C70: pass. No queue item opens.
- C71, C72: pass. These are the two LOOK lines of mech-1.md (`PLAN.md:102` and `:246` after the new line), each kept with its reason in owed.md.
- C73, C74: pass (writer none).
- C75, `:305`: pass.
- C76, item 409: pass. Moved to (a), "Answered by a landed fix or a closed row", by commit `c94f7cefc` and row 431 closed. It says "Stale by the landing, not answered by him", and names no word of his. Counts follow (`queue-check.py` pass).
- C77, item 592: pass. It stays open, and row 1065 goes from its head and body.
- C78, item 593: pass. It stays open with "No default on record". V.skeptic.1's question is answered by `6fdfb985d`.
- C79 to C81: pass (writer none).

## The failures of mech-1.md

- `record.py apply record.apply`, exit 1, "line 18: F-363 is noted and changed ... in one call". Cause: the entries writer gave F-363 both a change (C28) and a separate `note F-363` block (C29) in one apply file. It belongs to C29. Every entry change of the file is blocked by it, and so is `lengths.py`'s "0 entries changed".
