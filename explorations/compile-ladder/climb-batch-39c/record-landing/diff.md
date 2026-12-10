<!-- The record-landing judge's account of climb batch 39c's landing: one line per change that changed a file, by home, with what was held and why. -->

## FACTS

- C1, C20, C22, F-12, F-358, F-374: review-queue items 504 and 510 now F-460, the compiled local's check. Ground: no entry names a queue item.
- C2, C4, C26, C34, F-465 removed: its claims in F-277 and F-372 (unchanged), F-250 (the overloading check reads a `where` constraint as a bound) and F-69 (the numeral's refusal, with its condition; R-1390 a defect); F-27 and F-446 point to F-250. Ground: rung O's REPORT.md section 1, SKEPTIC.md section 4.
- C5, C8, C23, F-123, F-227, F-401: restatements of F-344, F-258, F-466 now pointers. Ground: Q1.
- C12, C18, C31, F-274, F-349, F-462 merged into F-349: Details on rung V's report; the c5-max tie to the history. Ground: `e3c1f5413`.
- C14, C30, F-318, F-461 merged in: walk refuses a more specific top-level generic function, by `overloading.tex:80-84`. Ground: rung V's REPORT.md section 1.
- C17, F-347: the place in a JVM interface, by reading; the title "one value, made once". Ground: rung D's REPORT.md, R-957.
- C19, F-354: the measures cover the prelude only; by reading, only bytes change for valid sets. Ground: the review, section 6.
- C25, F-443: R-1388 and R-1396 added. Ground: rows 1388, 1396.
- C27, C49, C50, F-452, F-450, F-458: history words cut; F-458's title to its body. Ground: 39b's diff.md.
- C28, F-455 split into F-89: the ranges' own `every` and `atMost` in F-89; F-455: a valid type keeps no tie, and the tie's test passes only while R-1382 is open. Ground: the review, Part 1, finding 2.
- C29, C36, F-460, F-467: they build P-183; F-460's check outside the blocks marked a worker's choice, its timing a smoke test; F-467's aborted run, read in the code. Ground: rung D's REPORT.md, R-641; T's SKEPTIC.md.
- C32, F-433, F-463 merged in: walk's dotted call reads the bounds; R-1313. Ground: rung V's REPORT.md section 4.
- C33, F-464: its evidence's kind; P-156. Ground: the review, item 579.
- C35, F-466: one-claim opening; `ReadSet(ReadSet)` copies nothing, read in the code; run counts to the report. Ground: T's REPORT.md, "Defects".
- C37, F-26, made false: with coercion walk chooses by the same rule (F-349). Ground: R-1359 closed by `e3c1f5413`.
- C38, F-405, made false: a dotted call reads the bounds, unlike a top-level call (R-1386). Ground: R-1358 closed by `e3c1f5413`.
- C39, C43, C44, F-341: a function expression's return type (R-1384), R-1376, the two folded-quotient tests; walk claims from F-342 and F-459. Ground: rows 1384, 1376.
- C40 to C46, 39b's held numerals cluster: F-37 split and F-457 merged into F-380, the default where each typed type is a subtype; F-73 points to F-380, with R-1373, R-1380; F-459 merged into F-137, rung W's decision 1; F-342 split into F-341; F-368 split into F-448, with R-1387; F-448 split into F-339, with R-1378. Ground: `numeralMeeting`, `Functionals.scala:1507`; 39b's diff.md, "Held".

## POSITIONS

- C47, P-76, wording: title "`NaturalNumeral` (P-174), which" now "`NaturalNumeral`, which", "(P-174)" in the body; decision unchanged. Ground: an opening holds no entry's number.
- C48, P-76, made false, cut only: "Walk gaps: coercion through tuple and varargs parameters (R-395, R-511 and R-1249)." goes; decision unchanged. Ground: the three rows closed by `0bd4e6a5b`.
- C51, P-45, made false, cut only: "among declarations that apply only with coercion, walk compares their instances at the call, not their declared parameter types (`compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects");" goes; decision unchanged. Ground: R-1359 closed by `e3c1f5413` (F-349, F-26).
- C52, P-45, made false: "three kinds of pair (R-786, R-787, R-788)" now "two kinds of pair (R-787, R-788)"; decision unchanged. Ground: R-786 closed by `182160360`.
- C53, P-176, made false: "R-957 holds where the tree departs: a place whose type names a type parameter." now "At a place whose type names a type parameter, the field is the instance class's, one for each instance, filled at the place's first evaluation (F-347)."; "(P-174)" out of the title; decision unchanged. Ground: R-957 closed by `1232ddc85`; item 450's triage.
- C54, P-175, a citation: "`Library/RangeInternals.fss:1312-1350`" now "`:1341-1357`"; decision unchanged.
- C55, P-183, new: his answer to item 635 (2026-12-08, 09:0x and 09:3x UTC), "A mutable local that no closure, local function or task captures takes no transaction check, on the compiled path and under walk"; his words in the history; the coordinator's narrowing left out.

## The ledger

- C56, row 996: the site read in the code, the fix's form, the method site not traced, the prelude-only measure, a wrongly accepted pair, the place order's absolute paths, "which no valid program reaches". Ground: the review, findings 1 and 3, section 6.

## PLAN

- The landed batch's line: 1 to PLAN-history in its landed form (C59). Built, moved: 10 (C67, C68, C70 to C73, C82 to C85). Stale, moved: 1 (C86, its ask in item 539).
- Rewritten, stale: 11 (C60 to C64, C66, C74, C76, C77, C81; judge-gate.3, the sort's omission). Rewritten to their open part, built: 4 (C65, C75, C78, C80).
- New: 2 (C87, gather.1; climb batch 39d's line, the routing's omission). The walk line gains R-1387 after item 539 (C86).
- Characters: 161,505 at AT, 152,907 now. No `DONE` line.

## The review queue

- C89, item 539, reopened into (b), consequential: a rank-3 literal's horizontal index; default as landed, the triage's last index; needed by climb batch 40's walk rung.
- C90, item 649: needed by climb batch 39d's commit stage, set by the landing workflow; open.

## INDEX and the other notes

- None changed.

## Held

- C9, F-232: "The index entries' hashes set the order ... and a class's methods" names the methods' site, which the review (section 6) and row 996 give as not traced; its text stands.
- C57, C58: the two walk rows, until C106's runs (rule of `a0cfc66722`); drafts in entries-report.md, "The fix round"; F-341 names the tests.

## For the curator

- Needs his word: item 539 (C89). Defaults not on record: none. Set by the workflow: item 649's "Needed by". Moved to "Answered by a decision of his": none. For his line: P-183 records his answer to item 635.

## For the coordinator

- owed.md C103 to C136: C103, where R-996's byte order runs (rung E at run 4's amendment, unless he asks); C104, run 4's sections; C105, the ladder in `/home/user/fortress-ladder39d`; C106, the two `XXX` walk tests on `/home/user/fortress-base39d`, then their rows, then F-341's test names their numbers; C107, C108, T's probes (PLAN's walk line); C109 to C125, the skill writer's passages; C126, this list; C127, BOOT.md; C128 to C136, process findings.
- Boot note: C127, "Now: run 3 ... running" stale, run 2's leftovers only in the check-in file. Held list: no change.
- Left, not done: `ledger.py close` and a `*JUTest.java` (gather.1); judge-gate.3 in `climb-batch-workflow.js`; `run-subset.sh` (K.worker.5); each has its PLAN line.
- F-232, next pass: C9 with the method order's site not traced. `record.py check` reports F-342's and F-408's provenance naming "(76)", now "(75)".
- Terms (entries-report.md, "Terms"): uncaptured local; nested transaction; transaction check; the Meet Rule for dotted methods; bridge, finder; own generic, declared domain; arm; folded quotient; the meeting rule; four numbers; ilk; closed trait; a `where` clause's own variable; left, right, full ranges; exit; witness, view; opening a value to its size.

## Measures

- FACTS: 517,807 to 525,687 characters; 361 to 355 entries; openings 51,822 to 50,555; 334 to 331 over 600.
- Sentences added: F-12, the captured local (Q3); F-69, the numeral's refusal (Q2), `ee(x: ZZ64)` (Q3); F-89, the meet declarations (Q2); F-250, the overloading check and what a test asserts (Q2); F-318, the refusal (Q2); F-341, R-1384, R-1376 (Q2); F-347, the interface (Q4); F-354, the scope (Q3), the reading (Q2); F-433, bounds, R-1313 (Q2); F-443, R-1388, R-1396 (Q2); F-455, no tie (Q3), the test (Q2); F-460, the scope errs to the check (Q3), the worker's choice (Q2); F-464, flat forms (Q3); F-466, `ReadSet` (Q2); F-467, the aborted run (Q2); F-73, R-1373 (Q3), R-1380 (Q2); F-368, R-1387 (Q2); F-448, R-1378 (Q2); F-37, without sizes (Q3); "It builds P-183" in F-460, F-467.
- Claims removed: queue items in F-12, F-358, F-374; restatements in F-27, F-123, F-227, F-401, F-446 (Q1); F-466's run counts (Q5) and the team's walk (Q6); F-349's tie, F-450's, F-452's, F-458's history (Q6); F-460's "round 3"; F-465, and F-457, F-459, F-461, F-462, F-463 merged.
- Rows rewritten: 996.

## Checks

- reset: pass. words-subset.py: no cut-only.txt; all POSITIONS, information (P-45, P-176, P-175 add words).
- record.py apply final.apply: pass. apply.py final.rewrite: pass. ledger.py add: none.
- record.py check: pass. ledger.py check: pass. landing-check: pass. check-index.sh: pass.
- plan-moves.py: pass; LOOK :77, :86 (items 34, 461 as the triage's answers), :189 (gather.1, owed).
- queue-check.py, lengths.py, git diff --stat: pass. Openings with a number: none.

## Next

- The two commits: the workflow result's `land.commits` gives them as landed on `main`.
- `Workflow({ scriptPath: '/home/user/fortress/explorations/coordinator/tools/orientation/orientation.js', args: { mode: 'update', out: '/home/user/fortress/explorations/compile-ladder/climb-batch-39c/orientation/', stream: 'orientation-b39c', facts: ['F-12', 'F-26', 'F-27', 'F-37', 'F-53', 'F-69', 'F-73', 'F-89', 'F-123', 'F-129', 'F-137', 'F-140', 'F-227', 'F-232', 'F-240', 'F-250', 'F-258', 'F-274', 'F-277', 'F-318', 'F-328', 'F-339', 'F-341', 'F-342', 'F-344', 'F-347', 'F-349', 'F-354', 'F-358', 'F-368', 'F-372', 'F-374', 'F-380', 'F-401', 'F-405', 'F-433', 'F-443', 'F-446', 'F-448', 'F-450', 'F-452', 'F-455', 'F-458', 'F-460', 'F-464', 'F-466', 'F-467', 'P-45', 'P-76', 'P-175', 'P-176', 'P-183'] } })`
