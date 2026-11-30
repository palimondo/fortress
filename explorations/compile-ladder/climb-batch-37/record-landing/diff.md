<!-- The judge's account of climb batch 37's record landing (run 1, landing 5e0ff14a7a, worktree at 42f5d2a91): one line per change that changed a file, by home, with its change number from owed.md. -->

# What climb batch 37's record landing changed

57 changes applied, 0 held, plus one PLAN line that owed.md did not list. The other 27 changes owed nothing or kept their entry (owed.md).

## FACTS

- C2, F-44, the pass: the commit and line ranges go to the history; the declarations are named (`TotalComparison`, `AnyMaybe`, `andCondCombine`), since the `.fss` range was wrong. Ground: the review's re-map; `Library/FortressLibrary.fss:5181`.
- C4, F-82, the pass: "(row 580, fixed)" and "which is no `MappedGenerator`" cut. Ground: rung A, row 603.
- C5, F-83, the pass: `String`'s api now a pointer to F-286; `CatString` and `SubString` answer through `FlatString.rangeContains`; the gate names its three cases. Ground: rung A; `tests/StringPieces.fss:74-77`.
- C6, F-106, the pass: "before ... skipped private methods" to the history; F-106 now owns F-414's private-method claim. Ground: rung G, row 368's private half.
- C10, F-225, the pass: the `PureList` sentence and the fixed-row pointers to the history. Ground: rung A, row 355.
- C13, F-268, the pass: the full path and two Detail pointers to the reports; `XXXExtendsGenericAtNestedTuple.test` to "Tests". Ground: gather's and review's blocks.
- C15, F-279, the pass: one title; adds that compiled under the one library a column or row of a shifted `Array2` is refused (row 1161). Ground: row 1161.
- C16 and C40, F-282 with F-412 merged in: takes the getter and setter rule for an api field, the `hidden` field, `bool` (by value or by name) and `opr` static arguments, `dim` and `unit` never (row 26), value parameters by their names in order; F-412 cut. Ground: rung K's report, item 2.
- C17, F-285, the pass: adds that compiled under the one library a pure list's range subscript is refused (row 1159); the title names the twelve components beside `List`'s two imports (F-288). Ground: row 1159; F-53.
- C18, F-286, the pass: the `CatString` sentence of row 607's miss cut. Ground: row 607 fixed.
- C20, F-288, the pass: the value-parameter sentence becomes a pointer to F-282. Ground: question 5.
- C22, F-297, the pass: the getter-for-field clause becomes a pointer to F-282. Ground: question 5.
- C23, F-301, the pass: cites `FortressMethodAdapter.generateNewBody`, `:318` onward, for `:306-330`. Ground: check.md, C23; the code read by the judge.
- C26, F-315, the pass: "still" cut; `Any` in a tuple becomes a pointer to F-268. Ground: question 5.
- C28, F-330, the pass: `NamingCzar.java:492-493` for `:489-490`; the batch-27 parenthesis to the history. Ground: the code.
- C30, F-369, the pass: cites `CodeGen.forTupleVarDeclPrePass`, `:7042-7049`, for `:6999`. Ground: check.md, C30; the code read by the judge.
- C31, F-374, the pass: the atomic numeral clause becomes a pointer to F-380; fixed-row pointers cut. Ground: question 5.
- C32 and C41, F-380 with F-413 merged in: the title names a block, a `case`, an atomic expression and a `try` without a `finally` clause; a numeral that is an `atomic` or `tryatomic` expression's value, or in its body's result positions, converts inside the transaction, `tryatomic` checked only (row 353); F-413 cut. Ground: rung K's report, item 6; check.md, C41, both passages fixed.
- C34, F-403, the pass: the `APPROX` sentence becomes a pointer to F-416. Ground: question 5.
- C35 and C36, F-412 and F-413: gone by the merges above.
- C37 and C42, F-414, split: narrowed to rows 790 (a repeated `extends` name, the first kept) and 396 (a tuple-typed local `var`); its other four claims stand in F-39, F-129, F-268 and F-106. Ground: rung G's report, section 1.
- C38 and C43, F-415, split: keeps the bounds check and `FailCalled`, "which a `catch` sees"; the test convention moves to F-383. Ground: rung A, row 932.
- C39 and C44, F-416, split: the row 1160 sentence moves to F-383; fixed-row pointers cut; "as by `timeout -k`" added to the parser-folder sentence. Ground: rung P; the review, finding 3.
- C45, F-383, made false: the title narrows from "a static error that a phase raises before the run" to "a phase after the parse", and adds "it reports a refusal of the parser's syntax check as 'Failed after load'"; `thrownAtLoad`'s rule, the `fail`/`FAIL:` stop-at-load rule from F-415, and "an `XXX`-named compiled refusal test is green when the compile refuses as its keys expect". Ground: the review's Part 1, finding 1; row 1160; `FileTests.java:875-885`, read by the judge.

## POSITIONS

- None changed (owed.md: no POSITIONS sentence made false).

## The ledger

- No row changed (C47 to C49 owed nothing).

## PLAN

- Rewritten, stale: 5 lines, "Runs", "The live thread", "Landed", "Next" (C50 to C53) and climb batch 36's review-routed.1 clause (C56).
- Rewritten, built: 7 lines, climb batches 36, 35b and 33 and N5's line lose the rows that the batch closed (C55, C57, C58, C59); the phase 3 candidates lose rows 768 and 790 (C65); row 842's getter line (C68); judge-review.1's (c) (C69).
- Rewritten, not in owed.md: 1 line, phase 4's closing paragraph (`PLAN.md:107`) names climb batch 37's run 1.
- New: 1 line, climb batch 37's phase 4 line (C54), written "phase 4's 21st batch" (see For the coordinator).
- Built, moved to PLAN-history: 7 lines (C64, C66, C67).
- Answered, moved to PLAN-history: 10 lines, the group "Climb batch 37, listed for his review" (C71 to C79).
- Cut to a pointer: none.

## The review queue

- C80, item 212, made false: its "Landed" line says `PureList`'s `List` (row 355) checks since rung A wrote its component's header in the api (`b465ba04a`); it stays in (b). No new item; none moved to (a).

## INDEX and the other notes

- C84, `CLIMB-BATCH-37.md:874`: `env.sh`'s parser-folder sweep and `harness-one.sh:37`'s private `java.io.tmpdir` both stay after run 1, since a JVM killed by `timeout -k` skips row 702's shutdown hook (`RatsUtil.java:141`).
- INDEX: unchanged (C83).

## Held

- None.

## For the curator

- No change needs his word: no POSITIONS entry changes. C75 and C77 (rows 837 and 1160) are settled by P-180, his word of 2026-11-23, rewritten 2026-11-24 14:00 UTC: "a defect is fixed, not only recorded in the gap ledger or taught in a skill as a workaround". C72 and C74 closed at defaults the record holds. No "Needed by" or kind set by the workflow; no item moved to (a).

## For the coordinator

- owed.md's last section: the skill sentences that the landing made false (Part 3) for the skill writer; the new traps (rows 1156 to 1161, row 1160's departure from `tests-writing.md:45`, F-415's walk test of a library `fail`, the `XXX`-named compiled refusal test that stays green); run 2's record read again on the landed tree, with review-routed.1 placed in rung N's section with `tests/NativeArraySubscriptBoundsWalk.fss:8` (C56); the base build `/home/user/fortress-base37b`; the batch script and manual items (process findings 2 to 5).
- From the routing report: `tools/revival-page/update.py:111` reads the ordinal with `\w+`, so "twenty-first" was written "21st"; row 368's public half has two homes (N5's names batch, and "with the mediums" on climb batch 37's line); the queue's head "The batch after climb batch 37" (`review-queue.md:255`, `:751`) is right only if it means both runs; the boot note's plan for run 2 holds "Next". No boot note or held-list change was made.
- From the entries report: F-282's "`String`'s nine" against F-286's 14, a recount owed; "which the curator has not decided" kept in F-225, F-374 and F-403.

## Checks

- reset: the six record files at 42f5d2a91.
- words-subset.py: no cut-only.txt, nothing to check.
- record.py apply final.apply: pass.
- ledger-clarity/apply.py: no final.rewrite, no row changed.
- ledger.py add: no rows.add, no row added.
- record.py check --base 42f5d2a91: pass.
- ledger.py check: pass.
- ledger.py landing-check 44f8a2e30: pass.
- check-index.sh: pass.
- plan-moves.py: pass; 2 LOOK lines, `PLAN.md:101` and `:245`, which are C61 and C62 and stay.
- queue-check.py: pass.
- lengths.py: pass; over 600 and grew: F-279 (+175), F-282 (+780), F-285 (+221), F-301 (+44), F-369 (+39), F-380 (+504), each kept by question 1 or 2 (entries-report.md).
- git diff --stat 42f5d2a91: pass.

## Next

- The two commits: the workflow result's `land.commits` gives them as landed on `main`.
- The orientation update (F-412 and F-413 are merged away and left out):

`Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/orientation/orientation.js', args: { mode: 'update', out: '/home/user/fortress/explorations/compile-ladder/climb-batch-37/orientation/', stream: 'orientation-b37', facts: ['F-39', 'F-44', 'F-53', 'F-82', 'F-83', 'F-106', 'F-129', 'F-152', 'F-180', 'F-225', 'F-240', 'F-264', 'F-268', 'F-276', 'F-279', 'F-282', 'F-285', 'F-286', 'F-287', 'F-288', 'F-294', 'F-297', 'F-301', 'F-303', 'F-307', 'F-315', 'F-321', 'F-330', 'F-356', 'F-369', 'F-374', 'F-380', 'F-383', 'F-399', 'F-403', 'F-414', 'F-415', 'F-416'] } })`
