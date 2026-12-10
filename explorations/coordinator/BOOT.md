<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 02:5x UTC on 2026-12-10** (03:5x his time). The session runs on Opus. He is away for the night: "you're on your own when auto-compaction comes". **Quiet mode, his word of 15:2x UTC on 2026-12-09:** report only after each record landing, with the main points of the post-batch review. No other messages.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot". He is away, so no calibration check.

**Write this note and the held list in the register:** short sentences, active voice, a person or a named thing as the subject. No Claudisms.

## His standing gos

- **Climb batch 39, all four runs** (22:5x UTC on 2026-12-08): "the climb batch should run all of its runs ... after one finishes, you update the record. You run the review, update the record. You should have a go to prep the next run and execute until the whole of climb batch 39 is finished." After each landing: the post-batch review, the record-landing workflow, the ladder on the landed build, the next run's amendment from the review's "steps due", a Fable 5.1 check of the amendment (resume session `034fe6cc-d68f-4d54-bf62-9deef5703709` from `/home/user/fortress` with `claude -p --model claude-fable-5-1 --effort xhigh --resume ... --permission-mode acceptEdits --allowedTools Read Edit Write Glob Grep Bash Skill --output-format json`, in the background), `gen39.py --run N`, `check39.js --run N --write`, the scenario checker, the launch. A hold still stops the series.
- **Climb batch 40** (15:07:33 UTC on 2026-12-09): "After the run 3 lands, I want you to prepare the next climb batch 40 according to our standing priorities. You are go for planning, review and launching R40 on your own after run 39 is fully finished. I mean climb 39 with all its parts." So: after run 3 lands, the planner (Opus, xhigh) plans climb batch 40 toward PLAN's next target, then its Fable review; launch it once run 4 has landed and its landing steps are done. Its inputs: probe A (`compile-ladder/plan-40/probes/rehearsal/REPORT.md`), probe B (`compile-ladder/plan-40/probes/loaders/REPORT.md`, its question on `File` and `FileSupport` in `OneLibraryComponents.test` and the distance's targets), the four runs' reviews' routed items, the ladders after each run.
- **R-996's fix** (15:07:33 UTC): "so let's make it the next one, run 3, if possible. And if not, then the very next one."

## Now: run 4 (39d), rungs E, C, H, A, running; climb batch 40 ready

- **Run 4 runs:** launched 02:4x UTC on 2026-12-10, run `wf_69e81c23-880`, task `wybf08fv0`, base `4fda056c14`, base build `/home/user/fortress-base39d` (at `5591d372a1`). Check-in file `<scratchpad>/batch39c/checkins.txt` (its last block). Estimate 5.2M, 6.4M with the reserve, about 5 hours. E takes R-996's remaining byte order, last, by his "the very next one". Say nothing about it until it lands.
- **Run 3 (39c) landed** at `5591d372a1` (23:14 UTC on 2026-12-09) and is recorded: review `e62bfbded2`; record `cd1d0737b1`, `8ea78b8dc7` (P-183 new: his answer of 2026-12-08 on item 635); skills `3ce7236343` to `662546d0a1`; revival page `079b10e2a4`; leftovers `3c5d08e30e`. He was sent the report. The page of `fortress-repo` changes, version 19, is committed and a worker publishes it by its URL (the page is about 540K characters; the workflow's page agent had no room to read it).
- **Climb batch 40** is planned (`254031338b`), checked by Fable (`bcb829a574`, session `1da5c1be-b70d-4d15-977c-40cbb7b22c9a`), merged to `main` (`7c155bac46`), INDEX `0a87a54be7`. Two workers run now on `main`: one applies `plan-40/plan-change.md` to PLAN; one files drafts D-1 and D-2 and puts their numbers in the record. Two runs: run 1 F, R, Y, M; run 2 D, C, N, W. Fork M1 (consequential, built at default (a): the vocabularies gain declarations at the unsized type, no model line changes) goes in the review queue at its landing. Question Q1 (the loaders' `parseRow` line in `FlatData` and `FlatData2`, a model line under P-87?) is his: default, the one-line diff waits for his word (`compile-ladder/plan-40/model-diff.md`, section 1). Put Q1 to him as an ask when he is back. Item 539 (a rank-3 literal's order) is reopened and needed by batch 40's walk rung W in run 2.
- **After run 4 lands:** its review; its record-landing; the ladder on its landed build; batch 40's record read again against run 4's landing (rows run 4 closed, the gate's comparand in `check40.js`); a base build at run 4's landing that also holds the one library's 14 jars (the planner's note); `gen40.py --run 1`, `check40.js --run 1 --write`, scenarios, check-ins; the launch under his standing go.
- **Owed by the coordinator, for a skill-writer task:** the core's step 4 on the fold (P-171, P-174); `compiler.md`'s homes of F-339; `interpreter.md`'s walk workarounds for R-387, R-1016 and R-1083 (P-180); the orientation part at 19.4K against its 12K budget (a consolidation); the page of `fortress-repo` changes too large to republish (propose a split to him).

- **Run 4's notes** (for its amendment later): C takes R-1350, E R-1349, H R-12's fix. R-1364's `:4028` has no home: the row is closed.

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
- Check-in files: `<scratchpad>/batch39/checkins.txt` (run 1), `<scratchpad>/batch39b/checkins.txt` (run 2), `<scratchpad>/batch39c/checkins.txt` (runs 3 and 4, and climb batch 40's preparation). Check-ins armed every 45 minutes to 10:09 UTC on 2026-12-10; arm 10:54, 11:39, 12:24, 13:09 and 13:45 (after the process stop) at a later check-in.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call.
- The machine restarted at 00:41:49 UTC on 2026-12-10 (no rollback); the next process stop near 13:39 UTC.
- After any restart or stop: the backup's last line (`.backup.log`), `git status` and `git log origin/main..main` in the main tree, and resume any run that the harness's notice says stopped.
