<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 19:4x UTC on 2026-12-10** (updated through the day; written whole at 12:4x UTC) (13:4x his time). The session runs on Opus. He is back (12:4x UTC: "Hi, how we doing? Compact now?"); he was away from 17:1x UTC on 2026-12-09. His quiet mode of 15:2x UTC on 2026-12-09 (report only after each record landing) held while he was away.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot", the calibration check included, since he is here.

**Write this note and the held list in the register:** short sentences, active voice, a person or a named thing as the subject. No Claudisms.

## His standing gos

- **Climb batch 40's runs to their end** (20:55:41 UTC on 2026-12-10): "you have my standing go to finish these runs." With it, decision D (P-87, `5125fcd397`): C4 by the `plan-40/decision-d/` diff; the APL program's source unchanged, its translation layer carrying the sizes; both in run 2's rung Z "once we have the prototype running". The APL prototype: the decision-D worker, resumed at 20:5x UTC, branch `decision-d-apl-2026-12-10`, output `plan-40/decision-d/apl/`. Then: amend Z to C4 and the APL program, splice with `--with Z`, launch.
- **Climb batch 40** (15:07:33 UTC on 2026-12-09): "After the run 3 lands, I want you to prepare the next climb batch 40 according to our standing priorities. You are go for planning, review and launching R40 on your own after run 39 is fully finished. I mean climb 39 with all its parts." It covers both runs of `CLIMB-BATCH-40.md`. After each landing: the post-batch review, the record-landing workflow, the ladder on the landed build, the next run's amendment, a Fable 5.1 check of it (resume session `1da5c1be-b70d-4d15-977c-40cbb7b22c9a` from `/home/user/fortress` with `claude -p --model claude-fable-5-1 --effort xhigh --resume ... --permission-mode acceptEdits --allowedTools Read Edit Write Glob Grep Bash Skill --output-format json`, in the background), `gen40.py --run N`, `check40.js --run N --write`, the scenario checker, the launch. A hold still stops the series.
- **R-996** (15:07:33 UTC on 2026-12-09): "so let's make it the next one, run 3, if possible. And if not, then the very next one." Runs 3 and 4 fixed the bridge tie and the dispatch and forwarder orders; three byte orders remain (closure-table fields in climb batch 40's run 1, rung F; bridges within one name and generic locals in its run 2, rung D, last). He was told at run 4's report.

## Now: climb batch 40, run 1, running

- **Climb batch 39 is finished.** All four runs landed and are recorded: run 1 `ed7fe1a9a3`, run 2 `2f1b01c2d1`, run 3 `5591d372a1`, run 4 `f7f7f7edc4`. Their reviews are `explorations/reviews/batch-39-review.md`, `-39b-`, `-39c-`, `-39d-`. He was sent each run's report.
- **Climb batch 40, run 1 landed** at `eaf3b4ebc5` (16:43 UTC), gate green. Its review `954455b257`; its record-landing ended at 19:3x UTC (record `157c005173`, routing `a56ae8e2fb`, skills `7bbdd2bc86` to `da957c7a6d`, revival page `327fd4d5ac`); a worker publishes the page of `fortress-repo` changes, version 21, from its source. Ladder after run 1: 46 of 53, 68 of 75 (`plan-40/probes/ladder-after-run-1.md`). The teaching page "Arrays in Fortress" brought up to date (version 4, source `explorations/coordinator/pages/arrays-in-fortress.html`).
- **In flight (Agent-tool workers):** run 2's amendment (branch `prep-40b-2026-12-10`, worktree `/home/user/fortress-prep40b`: W split W1/W2, D's R-996 orders after R-1300, today's answers, an optional rung Z for decision D); decision D's diff (branch `decision-d-2026-12-10`, `plan-40/decision-d/`), which goes to him before anything is built; `mg-run.sh`'s new form (branch `mg-run-form-2026-12-10`), merged before run 2's commit stage. Then: merge the amendment, the PLAN lines and ledger rows it lists, the Fable check (resume session `1da5c1be-b70d-4d15-977c-40cbb7b22c9a`), `gen40.py --run 2`, `check40.js --run 2 --write`, the scenario checker, the launch on base build `/home/user/fortress-base40b`.
- **Decision D, his direction at 19:1x UTC:** the workaround of fork M1 pulls C4 and the APL program the wrong way; "We can change the model programs, I believe". The coordinator's proposal, not his word yet: sized types in C5's direction, the workaround's unsized declarations removed. Item 634 holds the question with PLAN item 103 folded in. Show him the diff; on his yes, rung Z in run 2 if ready before the launch, else the next run.
- **Owed, small:** the 7 ladder copies of C4's vocabulary respelled to rung M's declarations (the coordinator's choice); the page's ladder count 45 to 46; `cloud-container`'s `machine.md`, two hosts with one model name (the writer's note); the new review-queue items 654 to 656 for him.
- **The record:** `explorations/coordinator/CLIMB-BATCH-40.md`, planned (`254031338b`), checked by Fable (`bcb829a574`), amended after run 4 (`c147c9d68b`) and checked again (`6bbf24433c`); the generator `explorations/compile-ladder/plan-40/manifest/`. Run 2 (D, C, N, W) waits on run 1's landing; its estimate 7.9M. W and N hold 15 rows each; the record writes W's two-way split by file for the coordinator's choice at run 2's amendment.

## His questions, one at a time, in the order of the work

1. **Answered at 14:2x UTC: item 653, the loaders' line.** P-87 holds it (`aa946a05db`): the loaders are model programs, and a worker fixes their lines without a diff first and reports how and why. Run 2's amendment takes the one-line `parseRow` diff into a rung, and his report says how and why. At 14:2x UTC he also asked how the change of `parseRow`'s parameter type fixes the refusal: answered in chat.
   - **Item 649 answered, P-30 corrected (`a8dcd894ec`):** the scout found his words of 2026-12-09 15:07:33 UTC, "So we do not need to count them as a group, but individually"; P-30 now holds two minutes for the three at once and each program judged against its own last run. Owed before run 2's launch: `mg-run.sh` prints each program's time beside its last landing's, with the CPU's model and MHz, and flags a rise; design it on the slowdown worker's report. The threshold is the coordinator's to propose, not his word.
   - **The walk check's slowdown, at his word of 14:2x UTC ("we should investigate the performance regression and fix it"):** run 4's check took 93, 83 and 76 s against run 3's 55, 48 and 45 s; he doubts the 2.30 to 2.10 GHz clock explains it. An Opus xhigh worker (Agent tool, launched 14:3x UTC, estimate 1.5M) measures builds at `5591d372a1` and `f7f7f7edc4` in its worktrees `/home/user/fortress-walktime-a` and `-b`, and writes `explorations/perf-probes/walk-check-time/REPORT.md` on a local branch `walk-time-2026-12-10`, for the coordinator to merge (not during a gather). A fix in the tree goes into run 2.
2. **Item 539:** a rank-3 array literal's order (which index its horizontal elements fill); the specification and the team's code disagree. Needed by run 2's rung W.
3. **Item 649:** timing each walk check against its own last run. Option 1, the commit stage prints each program's seconds beside its last landing's and flags one over twice its last; option 2, the two-minute limit on the three together only. The coordinator recommended 1. Run 4's times rose by 1.4 to 1.8 times with the host's clock (2.30 to 2.10 GHz after the 00:41 UTC restart), which shows why a time needs its host beside it.
4. **Item 651:** an array literal's written static arguments, fork H1 (R-1410), landed at its default.
5. **Item 652:** whether the note beside the export rule covers methods, fork A1; default, no sentence written.
- **Fork M1** of climb batch 40 lands at its default with run 1 (the vocabularies gain declarations at the unsized type, so no model line changes); tell him in one line at run 1's report, and it goes in the review queue.
- **Older:** the Fable C5's six questions (`explorations/run-c5/fable/REPORT.md`, section 12) and its form B2 (`fast-2026-12-08.md`, section 3); `overnight-2026-12-04/REPORT.md` section 5, asks 6, 8 and 10; the specification cleanup's ask of 2026-12-02 (`overnight-2026-12-02/QUESTIONS.md`, "For him").

## Owed by the coordinator

- For the next skill-writer task (each after its cold read): the core's step 4 on the fold (P-171, P-174); `compiler.md`'s homes of F-339; `interpreter.md`'s walk workarounds for R-387, R-1016 and R-1083, to cut by P-180; the nine skill sentences run 4's review found false (`batch-39d-review.md`, its list), where the landing's writer left any; his held rule for the writer's principles, concise and precise (`explorations/reviews/skills-writing-principles.md`).
- The orientation part is about 19K characters against its 12K budget: a consolidation run is due.
- The page of `fortress-repo` changes is about 540K characters; its agent could not republish it at run 3's landing, and a worker did. Propose to him a split or an archive of the items he has read.
- PLAN's run-2 row lists for climb batch 40: check against the amended record at run 2's amendment.
- The landing task pilot (register): "rewrite the sentence when a fact enters it", then his word.
- The boot's check of a worker after a stop covers no headless session; the skill says how to resume one.
- Older: the held FACTS clarity items; C78 for `cloud-container`'s `machine.md`; the overnight tools' path fixes; `writer.md`'s sentence on positive rows needs his yes; R-596's fix edits team lines, a point to report.

## How to talk to him

- Short messages, one point at a time; one ask in a message, in the skill's form.
- Quote him only in his own words. Mark the coordinator's reading as the coordinator's.
- A landed default goes to him as what landed, never as an open question.
- Read the clock before writing any time.

## The record, the machine, the pages

- The page of skill drafts: https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr, version 63, next item 150; source `explorations/coordinator/pages/skill-drafts.html`.
- The page of `fortress-repo` changes: https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P, version 20; source `explorations/coordinator/pages/fortress-repo-changes.html`. After a landing, check that its source is committed and published.
- The frozen page: https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3, version 42.
- The revival page: https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5, version 54.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base40` (climb batch 40's base build at `f7f7f7edc4`, with the one library's 14 jars in `caches-one`; its `tmp/build.sh` builds a base); `/home/user/fortress-skills-1207` (the skill writer's, branch `skills-2026-12-08`; reset it to `main` before each task).
- Check-ins armed every 45 minutes to 17:39 UTC on 2026-12-10, and 18:18 after the process stop; their IDs are in the check-in file.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call.
- The machine restarted at 00:41:49 and 05:15:27 UTC on 2026-12-10, with no rollback; the next process stop near 18:13 UTC.
- After any restart or stop: the backup's last line (`.backup.log`), `git status` and `git log origin/main..main` in the main tree, and resume any run that the harness's notice says stopped.
