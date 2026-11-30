<!-- The routing writer's report for climb batch 37's record landing (run 1, landing 5e0ff14a7a, worktree head 42f5d2a91): one line per change of owed.md whose writer is routing, with the file, what was done and its ground, then the points for the coordinator. -->

# The routing writer's report, climb batch 37

The landing's heading in `PLAN-history.md` is "Climb batch 37's landing, 2026-11-30". The date is the commit date of `5e0ff14a7a` (`git log -1 --format=%cs`). Each line that left PLAN or changed in it stands there word for word. A check by `grep -F -x` found all 31 removed lines in the new section.

## The changes

- C50 | `PLAN.md:9`, "Runs." | rewritten: "from climb batch 11 to climb batch 37"; the old line moved | the review's Part 4; Part 5, microGPT's pair 7 of 7.
- C51 | `PLAN.md:10`, "The live thread." | rewritten: the last landed gate is climb batch 37's (`5e0ff14a7a`, run 1 of `coordinator/CLIMB-BATCH-37.md`; `compile-ladder/climb-batch-37/gate/`), and `reviews/batch-37-review.md`, "For the curator", "What the two paths still do differently", heads the list of reviews; the old line moved | F-53; the review's heading at its line 545.
- C52 | `PLAN.md:11`, "Landed." | rewritten: "both runs of climb batch 35 and of climb batch 36, and climb batch 37's run 1 (phase 4's first twenty-one lines), the last at `5e0ff14a7a` on 2026-11-30"; the old line moved | the landing commit.
- C53 | `PLAN.md:13`, "Next." | rewritten: climb batch 37's run 1 landed, its review committed (`f802c76365`); next is run 2, climb batch 37b, rungs W, L, U and N, after the review's "The steps due before the batch after"; the list for the batch after stays on climb batch 36's line, and climb batch 37's line adds its rows. The sentences on P-181, row 1098 and item 616, rows 744 and 1120, and item 608 are kept as they were. The old line moved | the review's Part 4 and Part 5.
- C54 | `PLAN.md:63`, phase 4, new line after climb batch 36b's | added: climb batch 37's line, with its landing, its go, its review, run 2, how its items for him closed, and its rows for the list for the batch after | the review's Part 4 and Part 5.
- C55 | `PLAN.md:61`, climb batch 36's line | rewritten: rows 1118 and 1129 leave the record's list, with a sentence that run 1 closed them (`e3623bfec`, `bdee2a4c6`); the old line moved | rows.md.
- C56 | `PLAN.md:61`, its review-routed.1 clause | rewritten: the step stays; it falls by its words to climb batch 37b's rung N, whose section does not name the file, and the coordinator places it in run 2's record | the review's Part 1, finding 4.
- C57 | `PLAN.md:60`, climb batch 35b's line | rewritten: "row 1118;" leaves the list, and a closing sentence names its close by rung P (`e3623bfec`); the old line moved | rows.md.
- C58 | `PLAN.md:55`, climb batch 33's line | rewritten: "rows 1071, 1072 and 1073 with item 5", and rung K's close of rows 1074 and 1075 (`bdee2a4c6`); the old line moved | rows.md.
- C59 | `PLAN.md:71` (was `:70`), N5's line | rewritten: row 368 is refused for "a public method", and rung G fixed its private half (F-106); the old line moved | rows.md, row 368.
- C64 | `PLAN.md:300` | moved, under "Phase 3's candidates at its end": row 808 closed (`b465ba04a`).
- C65 | `PLAN.md:305` | rewritten: rows 768 and 790 leave the open list ("787 to 789"), with a clause on their close (`bdee2a4c6`, `e0b8983db`); the old line moved.
- C66 | `PLAN.md:386`, `:389`, `:444` | moved, under "Climb batch 9" and "Climb batch 13, listed for his review": rows 603, 607 and 674 closed (`b465ba04a`); items 104, 118 and 131 were already in (a).
- C67 | `PLAN.md:605`, `:619`, `:623` | moved, under "Climb batch 22" and "Climb batch 22c, listed for his review": rows 824, 842 and 839 closed; the pair `XXXExportValueParameterNames` and `XXXExportValueParameterNamesSwapped` exists in `compiler_tests/`.
- C68 | `PLAN.md:590` (now `:587`) | rewritten: "was row 842, ... and climb batch 37's rung K closed it (`bdee2a4c6`), its test now `ProjectFortress/compiler_tests/ExportFieldByGetter`"; the "Left:" half stays; the old line moved. The test's files are on disk.
- C69 | `PLAN.md:625` (now `:619`), judge-review.1 | rewritten: (c) is in the past tense with rung K's fix (`bdee2a4c6`, `ExportBoolStaticArg`), and "Owed: a probe of (a) and (b)"; the old line moved.
- C71 | `PLAN.md:813`, `:815` | moved: the heading and the lead of "Climb batch 37, listed for his review"; the group is gone from PLAN.
- C72 | `PLAN.md:816` | moved: closes as landed, a default that informs him; named in climb batch 37's phase line ("the preamble's rewording").
- C73 | `PLAN.md:817` | moved: the skill writer's (the review's Part 3, items 5 and 7).
- C74 | `PLAN.md:818` | moved: closes as landed, row 932 closed; named in climb batch 37's phase line ("row 932's stop-at-load test").
- C75 | `PLAN.md:819` | moved: settled by P-180; row 837 is on climb batch 37's line with the mediums.
- C76 | `PLAN.md:820` | moved: routing; row 1159 is on climb batch 37's line as a small row.
- C77 | `PLAN.md:821` | moved: settled by P-180; row 1160 is on climb batch 37's line as a small row.
- C78 | `PLAN.md:822` | moved: the skill writer's (Part 3, item 6).
- C79 | `PLAN.md:823` | moved: a step for the batch manual (process finding 3), in "For the coordinator" below.
- C80 | `review-queue.md:152`, item 212's "Landed" line | rewritten: "The trips demo's object (row 710) stays refused under either reading; `PureList`'s `List` (row 355) checks since climb batch 37's rung A wrote its component's header in the api (`b465ba04a`)." The item stays in (b), and the counts do not change. Fix round: "F-225" left the parenthesis, since the entries writer's C10 moved F-225's `PureList` sentence to its history, and no sentence of F-225 names `PureList` now (`check.md`, C80).
- C84 | `CLIMB-BATCH-37.md:874` | rewritten: both guards stay after run 1, since row 702's fix is a shutdown hook (`RatsUtil.java:141`) and a JVM killed by `timeout -k` skips it (F-416; the review's Part 1, finding 3).
- Not in owed.md | `PLAN.md:107` (was `:106`), the paragraph that closes phase 4 | rewritten: its list of landed runs now ends "both runs of climb batch 36, the second as climb batch 36b, and climb batch 37's run 1"; the old line moved, under a second "Phase 4. The switch-over" heading in the landing's section. Ground: the line no longer held after the landing, the same change as "Before climb batch 37's launch, 2026-11-29" made for climb batches 35 and 36.

## The fix round

`check.md` fails one change in my homes, C80, which is fixed as above. Its other failures (C23, C30, C32 and C41) are FACTS entries, the entries writer's. `mech-1.md` passes `plan-moves.py`, `queue-check.py` and `check-index.sh`. Its two LOOK lines, `PLAN.md:101` and `:245`, are C61 and C62, which stay with their reasons in `owed.md`. `cold-read.md` names nothing in my homes.

## "Needed by" lines that I set

None. No queue item opened (C81).

## Kinds that owed.md marks as set by the workflow

None among the routing's changes.

## Items moved to (a)

None.

## Defaults that the record does not hold

None written. C72 and C74 close at defaults that the record holds (the gather's rewording; fork X3's letter).

## For the coordinator

- `tools/revival-page/update.py:111` reads the ordinal with `\w+`, which does not match "twenty-first". I wrote climb batch 37's line as "phase 4's 21st batch" so that the parse holds. If you want the word, widen the pattern to `[\w-]+` and write "twenty-first".
- The boot note: "Next" now names climb batch 37b. The boot note's plan for run 2 holds it. I did not edit `BOOT.md` or `HELD.md`.
- review-routed.1 (`PLAN.md:61`): it must be placed in run 2's record, rung N's section, with its file `tests/NativeArraySubscriptBoundsWalk.fss:8`, or given another home. When it has one, the clause in `PLAN.md:61` can name it.
- Row 368's home differs between files. PLAN's N5 line says that it goes with the names work. The review's Part 4 says that its public half goes "with the code generator's next small rows", and its Part 5 and owed.md's C54 say "with the mediums". I kept N5's sentence and wrote C54's words on climb batch 37's line. Choose one home and bring the other line in line.
- The queue's head, "The batch after climb batch 37" (items 616 and 621), reads correctly if climb batch 37 means both runs. Run 2 does not take climb batch 36's list. If you read "climb batch 37" as run 1 only, the heading and the two "Needed by" lines (`review-queue.md:255`, `:751`) should say "climb batch 37b".
- The items for the batch script and its manual (process findings 2 to 5) and run 2's re-read of its record (the review's "The steps due before the batch after", step 3) stand as in owed.md's "For the coordinator".
