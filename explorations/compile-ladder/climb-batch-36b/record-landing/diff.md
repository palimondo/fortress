<!-- The record-landing judge's account of climb batch 36b's record (base 557de08c7, landing c1e4e3085, worktree at dcd3f310e): one line per change that changed a file, by home, with what is held, what goes to the curator and the coordinator, the checks, and what comes next. -->

# Climb batch 36b's record-landing: what changed

Applied: every change that changed a file (C3, C4, C6, C7, C10 to C24, C31 to C36, C38 to C54, C59, C60). Held: none.

## FACTS

- C3, F-324, the pass: the eight declarations' line numbers go to their pointer, the rung report's "What changed and why"; "no type declares `asFloat`". Ground: `rung-as-rr64-getter/REPORT.md`.
- C4 and C11, F-336, the pass and the split's target: now "an exception object without value parameters and without that constructor, under either library, as `IntegerOverflow` ..., is the object itself, the class's field `ONLY`", with `OneLibraryRunHelperRaiseSingleton.test` and the field's source. Ground: `Utility.java:40-56`; check.md's C11 correction.
- C6 and C7, F-396, the pass and stale: the departures add `s[2:]` (row 1149) and an `RR64` array literal of radix-point numerals (row 1151). Ground: rows 1149, 1151.
- C10 and C11, F-410, the pass and the split: drops the helper's-raise claim and its two tests, which F-336 holds, and points to F-336; its Detail names `SKEPTIC.md`, "Finding, and its fix (settled)", for when `FException` takes the report's text. Ground: [S10]; review, Part 1.
- C12, F-411, the pass: its form becomes a pointer to F-403, "a default that the curator has not decided" kept. Ground: [S8]; C49.
- C13, F-323, made false: other types write `x.asRR64` (P-165); the exponent converts by its own getter; "(no row)" closed. Ground: `dad1b1c96f`; `FortressLibrary.fss:514-518`.
- C14, F-311, made false: the five types' getters `asRR64` answer `RR64`. Ground: `dad1b1c96f`.
- C15, F-151, made false: the norm converts by its element type's getter `asRR64`, save at `RR64`. Ground: `FortressLibrary.fss:2893-2900`.
- C16, F-168, made false: "such as `x.asRR64`". Ground: P-165; `dad1b1c96f`.
- C17, F-109, made false: `expTest` writes `(1/256).asRR64`, which the prelude lacks; both files are in step 7's list under the one library. Ground: `expTest.fss:22`; `suite-compiled.tsv:39`, `:231`; `CompilerBuiltin.fsi:268`, `:327`.
- C18, F-299; C19, F-308; C20, F-310; C21, F-313, made false: `asFloat` becomes the getter `asRR64`; counts unchanged. Ground: `dad1b1c96f`.
- C22, F-345, made false: "no conversion into `RR64` on a numeral type". Ground: `numbers.tex:70-71`.
- C23, F-342, answered: a getter on a numeral or a folded quotient is its default type's, `(2.5).asRR64` `RR64`'s, `(1/256).asRR64` `QQ`'s (`tests/expTest.fss:22`). Ground: P-173; review, Part 4.

## POSITIONS

- C24, P-165, made false: "`Specification-1.0-frozen/basic/traits.tex:430`" becomes "`Specification-1.0-frozen/basic/traits.tex:431`"; decision unchanged. Ground: `:431` holds "A getter method must not throw any checked exception."; rung F's `SKEPTIC.md:43`; review.2.

## The ledger

- C31, row 579, made false: back to `Integral`'s api (the brackets and `round` of a `ZZ32`); reproducer `none` with the base's probe; the numeral's and `RR64`'s `round` go to row 1000. Ground: review, Part 1, finding 1.
- C32, row 1000, made false: adds the checker's refusal of `round` of an `RR64` and of a radix-point numeral ('QQ->ZZ; RR32->ZZ64'), reproducer `XXXOneLibraryRoundNumeral.test`. Ground: review, finding 1.
- C33, row 1150, stale: `CONTESTED` to `NEGATIVE-VERIFIED`, `source-code.tex`, "Import Statements"; class `(checker)`; reproducer `none`, program and output in the notes. Ground: review, finding 2.
- C34, row 237, stale: `POSITIVE-VERIFIED` to `NEGATIVE-VERIFIED`, walk's departure from the No Duplicates Rule, class `implementation gap (walk)`. Ground: review, finding 2.
- C35, row 1151, stale: `NEGATIVE-VERIFIED` for the `RR64` case by P-173; the `QQ[3]` case named open. Ground: review, finding 3.
- C36, row 1152, new: `QQ`'s getter `asRR64` divides two floats, `NaN` past 2^1024; `CONTESTED` (by reading and the team's note, unreproduced), spec `silent`, repair rounds once. Ground: `FortressLibrary.fss:723-727`; review, finding 5.

## PLAN

- Rewritten, 6: C38 (Runs), C39 (The live thread), C40 (Landed), C41 (Next), C43 (climb batch 36's list gains rows 1149 to 1151), C44 (climb batch 35b's line: run 2 built its rows).
- New, 1: C42, the line for climb batch 36b, with row 1152, review-routed.1 and review-routed.2 for the batch after.
- Built, moved to PLAN-history, 1: C45 (E.skeptic.1 of climb batch 35b).
- Answered, moved to PLAN-history, 1: C48 (F.worker.3, by P-173; FACTS C23).
- Stale, moved to PLAN-history, 6: C46, C47, C49, C50, C53, C54 (the group "Climb batch 36b, listed for his review" is gone).
- Cut to a pointer, 2: C51, C52 (review-routed.1 and .2, named on C42's line, full text in PLAN-history).

## The review queue

- C59, item 617 in (a): its line says rung Y built it (`4939f0f149`; F-410) and rows 1101 and 1102 are closed.
- C60, item 384 in (a): row 1103 is closed by `4939f0f149`, F-336 states the landed form.
- No change of owed.md, item 622: its two orphan lines (`Home`, `Needed by`, left by `f0a9679df2`) removed and "How batches run" counted (3), as check.md gives the fix; at AT this failed `queue-check.py`, which no hold could clear.
- No item new; none moved to (a).

## INDEX and the other notes

- None changed.

## Held

- None.

## For the curator

- C24: P-165's citation, old "`traits.tex:430`", new "`traits.tex:431`"; decision unchanged, by his rule of 2026-10-31.
- C46 and C49, closed as landed, for the landing's one line: F.worker.1's three test names that keep `AsFloat`, and B.worker.2's top-level form of the boolean operators (fork B1, within E1's form).
- C48: F.worker.3 left PLAN as answered by P-173 of 2026-11-08 ("`Any`, `Object`, `Number`, an unbounded type parameter and no declared type take the default"); no queue item, none in "Answered by a decision of his".
- No "Needed by" set and no kind set by the workflow; no default written that the record does not hold.
- The entries writer's question, not taken: does P-165's "the vector norm takes a bound that promises a float" name the decision, with the per-type norm as its default form?

## For the coordinator

- The skill sentences made false (review, Part 3): `revival-changes.md:93`, `:112`, `:116`; `library.md:23`; `compiler.md:144`, `:50`, `:51`, `:153`. Rows 1149 to 1151's traps go to the coordinator, not the skill.
- The batch script and manual (process findings 1 to 7 and 9): the count stage after step 7 (F-240's 138 s ran beside it); probes under `timeout`; the rule before `CONTESTED` and before a widening `rewrite`; routed work to the list for the batch after; a FACTS pointer to the skeptic's form; paired one-library compile and run tests; the check before the launch searching his words.
- The landing's one line: forks X1, X2, F1, Y1, B1, T1 and the workers' decisions at their defaults; B.reserved.1; C46 and C49 closed as landed; the check's question at way 1 by his words of 13:08 UTC on 2026-11-24; C24's citation.
- The boot note: run 2 of climb batch 36 landed and reviewed; this record-landing; then the base build of the landed tree (`/home/user/fortress-base36b` removed first) and climb batch 37's record read again on it (review, Part 5; row 579 after C31).
- Owed later: lines for rows 350 and 952 once climb batch 37 has landed.
- The held list: no change.
- The `XXX` tests for rows 1150, 1151 and 1152 do not exist; routed work for the batch after.
- F-411 lost "waits for the curator"; PLAN's line for E.skeptic.3 of climb batch 35b could name F-411.
- The queue's head "The batch after climb batch 36" still names batch 36; its items 616 and 621 wait for that list.
- The queue fix above (item 622's orphan lines and the count) is outside owed.md.

## Checks

- reset: the six record files at dcd3f310e.
- words-subset.py: no cut-only.txt, nothing to check.
- words-subset.py, POSITIONS lines of final.apply: exit 1 (information), "P-165: adds 431`", C24's number.
- record.py apply final.apply: pass.
- ledger-clarity/apply.py final.rewrite: pass.
- ledger.py add, rows.add: pass, row 1152.
- record.py check --base dcd3f310e: pass.
- ledger.py check: pass.
- ledger.py landing-check 557de08c7: pass.
- check-index.sh: pass.
- plan-moves.py: pass (2 LOOK lines, C55 and C56).
- queue-check.py: pass.
- lengths.py: pass (ten entries over 600 grew, each by owed text).
- git diff --stat dcd3f310e: pass.

## Next

- The two commits: the workflow result's `land.commits` gives them as landed on `main`.
- `Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/orientation/orientation.js', args: { mode: 'update', out: '/home/user/fortress/explorations/compile-ladder/climb-batch-36b/orientation/', stream: 'orientation-b36b', facts: ['F-53', 'F-240', 'F-324', 'F-336', 'F-353', 'F-396', 'F-401', 'F-403', 'F-410', 'F-411', 'F-323', 'F-311', 'F-151', 'F-168', 'F-109', 'F-299', 'F-308', 'F-310', 'F-313', 'F-345', 'F-342', 'P-165'] } })`
