<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 21:58 UTC on 2026-12-10** (22:58 his time). The session runs on Opus. He was here at the compaction (21:0x UTC); a batch runs: say nothing of it until it lands or fails.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included, since he is here. Read the curator profile at the first explanation.

**Write this note, the held list and every message in the register:** short sentences, active voice, a person or a named thing as the subject. No Claudisms. Read the clock before writing any time; take a past time from the transcript or a commit.

## His standing gos

- **Climb batch 40's runs to their end** (20:55:41 UTC on 2026-12-10): "you have my standing go to finish these runs." Earlier go for batch 40's planning, review and launch: 15:07:33 UTC on 2026-12-09.
- **Decision D, taken** (P-87, `5125fcd397`, his words of 19:09:19, 20:47:26, 20:52:59 and 20:55:41 UTC on 2026-12-10): C4 gets sized types by the diff in `explorations/compile-ladder/plan-40/decision-d/` (the hyperparameters as the `nat` parameters of one object; rung M's unsized declarations removed); the APL program's source stays exactly as it is, every APL line, and its translation layer (grammar `AplMgSyntax.fsi`, glue `AplMg`, vocabulary `FlatArrays2`) carries the sizes, its expansion targeting the sized C4, adjusted where that serves the APL program. Both go into run 2's rung Z "once we have the prototype running". The principle, in the coordinator's words, not his; his own were "I'd like to have it all" and the APL program and its DSL "important to have a well-rounded Fortress story": three expressions of one model on one sized library; the APL notation, through the DSL, expands into C4's layout; C5 is canonical Fortress.
- **R-996** (15:07:33 UTC on 2026-12-09): "the very next one". Run 1's F met it for the closure tables; run 2's D takes the two traced orders right after R-1300.

## Now: climb batch 40, run 2 (climb batch 40b), running

- **Run 1 landed and is recorded.** `eaf3b4ebc5` (16:43 UTC), gate green; review `954455b257`; record-landing ended 19:3x UTC; page of `fortress-repo` changes version 21 (`21578df03b`). Ladder after run 1: 46 of 53, 68 of 75. Walk check 57, 49, 45 s.
- **Run 2 launched at about 22:00 UTC on 2026-12-10**, by the batch workflow `explorations/coordinator/climb-batch-workflow.js` with args `{"base": "0f595ad34f1f61ac2b75a033b1f8ba7a3a92cc2b", "baseBuild": "/home/user/fortress-base40b"}` (byte for byte, for a resume). Rungs D, C, N, W1, W2 and Z. Estimate about 10.9M tokens (12.1M with the reserve), about 10.5 to 12.5 hours. The run's ID and the check-ins' IDs: the check-in file `<scratchpad>/batch40/checkins.txt`. Read `references/batch.md`, "While it runs", at boot: from the gather's start to the batch's push, change nothing in the main tree.
- **How run 2 was readied:** amendment `bba9f7bd7c` (merged `af10ee5a9b`); Fable 5.1's check `93f8a8efb6`; the APL prototype merged `98838fe5bb` (APL text byte for byte unchanged, walk 7 of 7, checker 1 site R-1428, compiled stops at R-1063); rung Z amended to both diffs and spliced `0f595ad34f` (R-1433 filed, a walk defect of the prototype's, in rung W2; R-1063 left after run 2). The APL program's diff was shown to him at 21:5x UTC (P-87).
- **After run 2 lands:** review, record-landing, the ladder on the landed build (and respell the 7 ladder copies of C4's vocabulary to the sized vocabulary: the coordinator's choice), and run all three quick checks compiled on the landed build (C5, sized C4, the APL program): report each, runs or where it stops. The APL program's compiled link stops at R-1063 (a checker crash on the grammar's api) until a rung takes it.

## His questions

- None put and unanswered. Answered today: items 653 (P-87, loaders), 649 (P-30), 539 (P-184), 651 (P-185), and decision D (P-87; item 634 keeps P-85's array-design part).
- Open on his list, no work needs them now: 652 (the export rule's note for methods), 654 (`MIN`/`MAX` between a `Vector` and a number), 655 (an `Indexed`'s `reverse`), 656 (a self-bounded type parameter left unfixed).

## Owed by the coordinator

- Skill-writer items, each after its cold read: the core's step 4 on the fold; `compiler.md`'s homes of F-339; `interpreter.md`'s walk workarounds for R-387, R-1016 and R-1083 (P-180); run 4's skill sentences made false where the landing left any; `interpreter.md:179` and `sources.md:2067`, the walk check's old side-by-side form; `cloud-container`'s `machine.md`: two hosts with one CPU name differ in speed (walk-check-time probe); his held rule, concise and precise (`explorations/reviews/skills-writing-principles.md`).
- The orientation part is over its budget: a consolidation run is due.
- The page of `fortress-repo` changes is 643 KB: propose to him a split or an archive of read items.
- The "Arrays in Fortress" page (version 4, https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q, source `explorations/coordinator/pages/arrays-in-fortress.html`): its ladder count 45 to 46 and, after run 2, decision D's outcome.
- Lessons of today, for the record of process: (1) the coordinator edited the main tree during run 1's gather (its rung commits from 15:11 UTC) without checking the run's stage; check the journal's last `started` label before any main-tree edit while a batch runs. (2) An attribution from `git blame` stopped at a conversion cut (`5a68404fdf`, Chase, 2012-07-19); use `git log -S` or `--follow`. (3) Times written without reading the transcript; read them.

## How to talk to him

- Short messages, lists not tables, one ask at a time in the skill's form. He has decision fatigue late in the day: one item, a default, an offer to come back.
- Quote him only in his own words. Mark the coordinator's proposals as the coordinator's.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 63, next item 150); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 21); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; frozen https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3; Arrays in Fortress (above); C5 by Fable https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base40b` (run 2's base build at `eaf3b4ebc5`, 14 one-library jars); `/home/user/fortress-base40` (run 1's old base, removable); `/home/user/fortress-skills-1207` (the skill writer's; reset to `main` before each task).
- Check-in file: `<scratchpad>/batch40/checkins.txt` (run 2's ID, its args and the check-ins' IDs). The check-ins armed before the launch (22:03 to 01:55 UTC) name `batch39c/checkins.txt`, whose last line points to the new file.
- The machine restarted at 00:41, 05:15, 12:49, 19:27, 20:30 and 20:52 UTC on 2026-12-10, never with a rollback; the transcript backup's push failed after the restarts until run by hand. The next process stop near 09:30 UTC on 2026-12-11. His weekly limit: 75% used at 20:5x UTC, resets at 09:59 UTC on 2026-12-11 (10:59 his time); a stop by the limit is resumed after the reset.
- After any restart or stop: the backup's last line, `git status` and `git log origin/main..main`, resume what stopped (Workflow by `resumeFromRunId`; an Agent-tool worker by SendMessage; a headless session by `claude -p --resume` with `run_in_background`).
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call. Commit by named paths only.
