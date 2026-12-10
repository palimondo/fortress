<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 11:0x UTC on 2026-12-10** (12:0x his time). The session runs on Opus. He has not written since 17:1x UTC on 2026-12-09 ("you're on your own when auto-compaction comes"). **Quiet mode, his word of 15:2x UTC on 2026-12-09:** report only after each record landing, with the main points of the post-batch review. No other messages.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot". He is away, so no calibration check.

**Write this note and the held list in the register:** short sentences, active voice, a person or a named thing as the subject. No Claudisms.

## His standing gos

- **Climb batch 39, all four runs** (22:5x UTC on 2026-12-08): "the climb batch should run all of its runs ... after one finishes, you update the record. You run the review, update the record. You should have a go to prep the next run and execute until the whole of climb batch 39 is finished." After each landing: the post-batch review, the record-landing workflow, the ladder on the landed build, the next run's amendment from the review's "steps due", a Fable 5.1 check of the amendment (resume session `034fe6cc-d68f-4d54-bf62-9deef5703709` from `/home/user/fortress` with `claude -p --model claude-fable-5-1 --effort xhigh --resume ... --permission-mode acceptEdits --allowedTools Read Edit Write Glob Grep Bash Skill --output-format json`, in the background), `gen39.py --run N`, `check39.js --run N --write`, the scenario checker, the launch. A hold still stops the series.
- **Climb batch 40** (15:07:33 UTC on 2026-12-09): "After the run 3 lands, I want you to prepare the next climb batch 40 according to our standing priorities. You are go for planning, review and launching R40 on your own after run 39 is fully finished. I mean climb 39 with all its parts." So: after run 3 lands, the planner (Opus, xhigh) plans climb batch 40 toward PLAN's next target, then its Fable review; launch it once run 4 has landed and its landing steps are done. Its inputs: probe A (`compile-ladder/plan-40/probes/rehearsal/REPORT.md`), probe B (`compile-ladder/plan-40/probes/loaders/REPORT.md`, its question on `File` and `FileSupport` in `OneLibraryComponents.test` and the distance's targets), the four runs' reviews' routed items, the ladders after each run.
- **R-996's fix** (15:07:33 UTC): "so let's make it the next one, run 3, if possible. And if not, then the very next one."

## Now: climb batch 40, run 1 (F, R, Y, M), launching

- **Climb batch 39 is finished.** Run 4 (39d) landed at `f7f7f7edc4` (08:17:57 UTC on 2026-12-10); review `2e30118bed`; record landing `aca91d1013`, `f29a4c3911`; skills `6d7a31f517` to `04687673df`; the page of `fortress-repo` changes version 20; revival page `b1ce827842` (version 54); leftovers `8fd01bfc34`. He gets the report of run 4 in the turn that launches climb batch 40. R-996: run 4 fixed the dispatch and forwarder orders; three byte orders remain, routed to climb batch 40 (the closure-table order to run 1's F, the two traced orders to run 2's D, last); he is told in one line.
- **Climb batch 40, run 1** launches from `554283d4cc` (the splice), base build `/home/user/fortress-base40` at `f7f7f7edc4`, with the one library's 14 jars. Its record was amended after run 4 (`c147c9d68b`) and checked again by Fable (`6bbf24433c`, session `1da5c1be-b70d-4d15-977c-40cbb7b22c9a`). Estimate run 1 7.0M, run 2 7.9M. Check-in file `<scratchpad>/batch39c/checkins.txt`, its last block. Say nothing about it until it lands.
- **His questions, to put when he is back, one at a time, in the order of the work:** Q1 of climb batch 40, the loaders' `parseRow` line (`compile-ladder/plan-40/model-diff.md`, section 1; default, it waits for his word); item 539, a rank-3 literal's order, needed by run 2's rung W; item 649, timing each walk check against its last run; items 651 and 652 (fork H1's array-literal static arguments, R-1410; fork A1, the export note on methods). Fork M1 lands at its default with run 1 and goes in the review queue.
- **After run 1 lands:** its review, its record landing, the ladder, run 2's amendment and Fable check, then run 2 under his standing go of 15:07:33 UTC on 2026-12-09 ("You are go for planning, review and launching R40 on your own").
- **Owed by the coordinator, for a skill-writer task:** the core's step 4 on the fold (P-171, P-174); `compiler.md`'s homes of F-339; `interpreter.md`'s walk workarounds for R-387, R-1016 and R-1083 (P-180); the orientation part at about 19K against its 12K budget (a consolidation); the page of `fortress-repo` changes at about 540K characters, too large for its agent to republish twice in three landings (propose a split to him).


## Open with him

- **Timing each walk check against its own last run** (put at 15:1x UTC, not answered): option 1, the commit stage prints each program's seconds beside its last landing's and flags one over twice its last time, holding nothing; option 2, the two-minute limit on the three together only. The coordinator recommended 1. His earlier ruling of 2026-10-23 ruled out timing walk; the record's purpose of the check differed from his recollection; P-30 now carries his purpose, "to spot a major performance regression" (`a45196894e`).
- **C5:** the Fable C5's six questions (`explorations/run-c5/fable/REPORT.md`, section 12) and its shorter form B2 (`explorations/run-c5/fable/fast-2026-12-08.md`, section 3).
- Older: `overnight-2026-12-04/REPORT.md` section 5, asks 6, 8 and 10; the specification cleanup's ask of 2026-12-02 (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).

## Done today, for the record

- Run 1 (39) landed at `ed7fe1a9a3`; its review `explorations/reviews/batch-39-review.md`; its record landed (`9dfd246034`), the skill page at version 17; the C5 walk failure fixed in C5's vocabulary (`53a5c5566e`); rows R-1359 to R-1365 filed (`179c47b3d8`); the revival page script reads three programs (`449d3f42e1`); the walk check's time in the manual and the script (`ed5b355fcb`).
- P-30 at two minutes with his purpose; P-29 and P-87 name three programs (`a45196894e`); the manual and the script follow (`9ae1a6f08b`). He was told.
- The Fable C5: its check in C4's shape, merged (`c1a88c9842`); the three checks at once 72 s on a quiet machine.
- Probes A and B for climb batch 40: done (above).

## Owed by the coordinator

- Put R-1359's number in `fortress-repo`'s `interpreter.md` after 'Ambiguous coercion' at the next skill-writer task (the review of run 2 names it at `interpreter.md:47`).
- The landing task pilot (register): "rewrite the sentence when a fact enters it" in the record-landing workflow's skill task, then his word.
- His held rule for the writer's principles (`explorations/reviews/skills-writing-principles.md`): concise and precise.
- The boot's check of a worker after a stop covers no headless session; the skill says how to resume one.
- Older: the held FACTS clarity items; C78 for `cloud-container`'s `machine.md`; the overnight tools' path fixes; `writer.md`'s sentence on positive rows needs his yes; R-596's fix edits team lines, a point to report.

## How to talk to him

- Short messages, one point at a time.
- Quote him only in his own words. Mark the coordinator's reading as the coordinator's.
- A landed default goes to him as what landed, never as an open question.
- Read the clock before writing any time.

## The record, the machine, the pages

- The page of skill drafts: https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr, version 63, next item 150; source `explorations/coordinator/pages/skill-drafts.html`.
- The page of `fortress-repo` changes: https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P, version 18; source `explorations/coordinator/pages/fortress-repo-changes.html`. After a landing, check that its source is committed.
- The frozen page: https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3, version 42.
- The revival page: https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5, updated at run 2's landing.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base39c` (run 3's base build); `/home/user/fortress-skills-1207` (the skill writer's, branch `skills-2026-12-08`; reset it to `main` before each task); `/home/user/fortress-rehearsal40` and `/home/user/fortress-loaders40` (probes A and B, uncommitted hacks, their patches committed; keep for climb batch 40's planner).
- Check-in files: `<scratchpad>/batch39c/checkins.txt` (runs 3 and 4 of climb batch 39, and climb batch 40). Check-ins armed every 45 minutes to 17:39 UTC on 2026-12-10, and 18:18 after the process stop.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call.
- The machine restarted at 00:41:49 and at 05:15:27 UTC on 2026-12-10 (no rollback either time); the next process stop near 18:13 UTC.
- After any restart or stop: the backup's last line (`.backup.log`), `git status` and `git log origin/main..main` in the main tree, and resume any run that the harness's notice says stopped.
