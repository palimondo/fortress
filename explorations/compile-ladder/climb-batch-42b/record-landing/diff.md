<!-- The record-landing judge's account of climb batch 42b's landing, run 2 of climb batch 42 (base 2350a5d511, landed at 09528d13be): one line per change that changed a file, by home; all applied but C4, held. -->

## FACTS

- C30, F-354 split into F-570, new: the byte oracle across two builds (R-996's 32 of 590 classes, K1's 243 jars, its limit and rule of work); F-354 keeps one build's reproducibility; F-561 points to F-570. Ground: K1's REPORT, section 3; the checker's subject failure.
- C65, C66, F-566 split, its move into F-565: F-565 holds the 198 moved test files of three folders and the tracks' counts, and builds P-37; F-566 keeps the harness's limit, its cause left to R-1560; F-496 and F-522 point to F-565. Ground: M1's and M2's REPORTs.
- C68, F-568 merged into F-140, its postfix reader into F-547: one function, `Naming.sizeOutOfKind`, its words and limits in F-140; `Naming.readPostfix` and R-1563 in F-547; a plan, history, times and callers' lines cut. Ground: Z2's REPORT, sections 3 and 4.
- C71, F-132, made false: four kinds raise nothing, the saturating operators (F-569) the fourth, with their walk test. Ground: B (`6fbe7d22d1`).
- C72, F-97, made false: step 7's list runs 439 of 442 under the one library and 3 under the prelude (R-1277, R-747, R-1482), two held as expected failures. Ground: `suite-compiled.tsv` at `09528d13be`.
- C73, F-32, stale: 402 of 430 bindings name a helper, at `6fbe7d22d1`. Ground: RECORD, the gather's corrections.
- C55, F-522: the inventory reads in the past; "P-38's respelling list stands" and the false 433 go; the opening names no row. Ground: B, M2; the review, section 5.
- C32, F-366: four departures, R-1558 the fourth. Ground: W2's skeptic; F-564.
- C61 to C64, C67, C69, F-561 to F-564, F-567, F-569: plans, history, row statuses and rows' messages cut; the decisions built named (P-181, P-46, P-189, P-73, P-38); F-562's opening "unless the call writes its static arguments"; F-569's count a pointer to F-32. Ground: the review, section 3.
- C38, C41, C50, F-378, F-435, F-496: restatements, history and 15 names cut or made pointers. Ground: K1, W2, M1.
- C9, C25, C59, C74 to C78, F-122, F-320, F-557, F-87, F-250, F-308, F-380, F-408: tests' folders and one line; "moved there" cut; F-308's sentence naming a skill cut; F-87 also names four more moved `Infer*` tests (the writer's omission). Ground: M1 (`cc3fbfa7bc`); K1's deletions.

## POSITIONS

- C79, P-188, made false: "the team's test `library_tests/ComparisonTest1.fss` then runs on the one library as written." becomes "the team's test `one_library_tests/ComparisonTest1.fss` compiles and links on the one library as written; its run stops at its `asExprString` asserts (R-1559) and at its `asDebugString` asserts (R-363)."; decision unchanged. Ground: S (`686aec2953`; F-567).
- C80, P-189, made false: the same sentence, "whose 16 asserts write `SQCAP`", likewise; "spells" becomes "spelled"; `.fsi:1084-1177` becomes `:1109-1202`; decision unchanged. Ground: S; B's 25 lines.
- C81, P-73, made false: "come from" becomes "came from"; "The saturating operators are not in the interpreter's library; they come in a step of their own (R-797), before the switch-over: the prelude's swapped spellings are fixed first (P-38), ... and the about 65 test lines ... are respelled to them." becomes "The one library declares ... (P-58)."; decision unchanged. Ground: B (R-797, R-348 closed; F-569).
- C82, P-38, made false: "swapped spellings ... take", "assert", "in eleven programs, are respelled" become "spellings ... took", "asserted", "in nine programs, were respelled"; decision unchanged. Ground: B (F-569).
- C70, P-197, cut only: "are to be built ..., once a probe has tried an implementation." becomes "are built ..."; decision unchanged. Ground: the probe ran; run 1's A built aliases (F-549).
- C83, P-163: `FortressBuiltin.fss:409` becomes `:419`. C84, P-184: `FortressLibrary.fss:3368-3392` becomes `:3460-3485`. Decisions unchanged. Ground: read at `09528d13be`.

## The ledger

- C85, R-363: the stray "probe and" cut; its POSITIONS citation in words, "By the curator's decision, a debug marker belongs in `asDebugString`, not in the printed form."; open. Ground: the gather's note; P-91.

## PLAN

- The landed batch's line: 1, `:129` to PLAN-history in its landed form (C115), with C93 to C99's points; run 3's line, new, in its place (the routing's omission).
- Built, moved: 8, `:56`, `:161` to `:163`, `:165` to `:167`, `:256` (C109, C117 to C119, C121 to C123, C134).
- Built, rewritten to the open part: 6, `:12`, `:64`, `:88`, `:136`, `:164`, `:263` (C107, C110, C113 with an omission's clause, C116, C120, C136).
- Stale, rewritten: 15, `:9`, `:11`, `:13`, `:178`, `:180` to `:182`, `:188` to `:191`, `:195`, `:197`, `:259`, `:399` (C105, C106, C108, C124 to C133, C135, C137; `:182`'s "after F", an omission); `:88` gains the review's settled fix on a domain at a call (C114).
- New: 2, run 3's line and gather.1's line for `ledger.py` (omissions). Cut to a pointer: 2, `:461`, `:462`, to items 707 and 708 (an omission). Answered: 0.
- Characters: 256,258 at AT, 250,640 now. No `DONE` line; LOOK `:80`, `:86` stay (C111, C112).

## The review queue

- C100, item 707, new, consequential: does an own member that redeclares an inherited member of the other kind break the getter rule (R-1513)? Default as landed by rung G, (a) with (a1); needed by no planned work, set by the landing workflow.
- C101, item 708, new, consequential: are `ComparisonTest1`'s four `asDebugString` asserts respelled, or is the prelude's form carried (R-363)? Default the test linked and unrun, as landed by rung S; needed by the library rung that takes R-1559, set by the landing workflow.
- C102, item 694: needed by run 3's launch; no default on record. C103: the head's groups name run 3; 70 open.

## INDEX and the other notes

- INDEX: no line (C140). C141, `rungs.csv`: nine rows, K1 at phase 6, the others at phase 4.

## Held

- C4, F-67 with F-48, one move: the fix round calls F-67's refusal of a call that leaves a size unknown "a worker's reading of P-40", where P-40 decides it ("A call that cannot fix a size ... is refused"): his decision shown as a worker's. Both keep their text.

## For the curator

- The POSITIONS lines above change by his rule of 2026-10-31, 08:19 UTC; none needs his word.
- Items 707, 708: defaults as landed by G and S, not his; open; "Needed by" set by the workflow. Item 694: no default on record. None moved to (a).
- The entries writer's question, not filed: does P-173's "default as the last resort", which F-366 builds, mean only where no coercion reaches a more specific declaration (its example `1.0 s`)?

## For the coordinator

- For the skill writer: C143 to C157 (`compiler.md`, `tests-writing.md`, `tests-running.md`, `sources.md`, `interpreter.md`, `gate.md`); the entries report's three: a bare test name's folder, an `XXX` test that holds a correct refusal, the array literal against `compiler.md`.
- Left, not done: C158, `suite-compiled.tsv` owes `tests/ReturnRuleTupleInstanceRefused.fss` `one`; gather.1, `ledger.py`'s `xxx-gone`, on its new PLAN line. C164 to C167: reproducers owed (F-561, F-562). C171: the byte oracle's rule, F-570's until a skill states it. C159 to C163, C168 to C170: process findings, no PLAN line.
- C172: `BOOT.md`, run 3 next. C173: `HELD.md:105` cites `PLAN.md:141`, now `:139`. C174: worktrees to remove.
- C4, held: the next pass moves F-67's `bool` claim to F-48, the refusal at a call as P-40's.
- The writer's "Decisions not taken": F-354 (10,508 characters) still holds one build's orders and the stamped classes; F-522 kept as its day's measure.
- Terms: step 7, track, the move's rule, spread form, real gap, stamp, finder, narrowing bridge, closure table, instance-table field, orphaned functional method, rung.

## Measures

- FACTS: 759,560 to 758,089 characters (-1,471); 449 to 449 entries; openings 66,958 to 66,943; 423 to 423 over 600.
- Sentences added: F-570, F-354's, moved; F-565, F-566's move and three gaps (Q2), "It builds P-37"; F-140, F-547, F-568's claims (Q2), limits (Q3), tests (Q4); F-132, the fourth kind (Q3), its test (Q4); F-366, R-1558 (Q3); F-97, the two expected failures (Q3); F-522, "which the prelude no longer has", the 112 among the 238 (Q3), pointers (Q1); F-496, F-567, F-563 (Q2); F-562, F-564, F-567, F-569, the decisions built; F-569, F-32's count (Q1), `NN32`'s product read at `simpleUnsignedIntArith.java:138` (Q3); F-354, F-32 (Q3); F-378, its test (Q4).
- Claims removed: history (Q6), F-122, F-562 to F-564, F-566, F-568, F-569; plans, F-561, F-563, F-568, P-73, P-197; detail (Q5), F-496, F-561, F-562, F-568; held elsewhere (Q1), F-354 (F-536's 887, 918), F-378, F-435, F-566, F-567, F-569; false, F-522, F-566; a skill pointer, F-308; a row's status, F-563.
- Rows rewritten: 363.

## Checks

- reset: pass. cut-only.txt: 1 of 1. words-subset.py, P-197: pass; all POSITIONS lines: information.
- record.py apply: pass (F-570 added, F-568 merged). apply.py: pass. ledger.py add: no rows.add. record.py check, ledger.py check, landing-check 2350a5d51, check-index.sh: pass.
- plan-moves.py: pass, no `DONE`; LOOK `:80`, `:86` (C111, C112).
- queue-check.py: pass, 70 open. lengths.py: pass. Openings with a number: none. git diff --stat: pass.

## Next

- The two commits: the workflow result's `land.commits` gives them as landed on `main`.
- `Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/orientation/orientation.js', args: { mode: 'update', out: '/home/user/fortress/explorations/compile-ladder/climb-batch-42b/orientation/', stream: 'orientation-b42b', facts: ['F-32', 'F-53', 'F-97', 'F-122', 'F-130', 'F-132', 'F-140', 'F-240', 'F-306', 'F-313', 'F-354', 'F-366', 'F-378', 'F-435', 'F-496', 'F-521', 'F-522', 'F-547', 'F-561', 'F-562', 'F-563', 'F-564', 'F-565', 'F-566', 'F-567', 'F-569', 'F-570', 'P-38', 'P-73', 'P-188', 'P-189', 'P-197'] } })`
