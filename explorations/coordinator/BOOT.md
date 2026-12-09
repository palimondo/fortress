<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 18:1x UTC on 2026-12-09** (19:1x his time). The session runs on Opus. He is away for the evening and the night (17:1x UTC): "you're on your own when auto-compaction comes". **Quiet mode, his word of 15:2x UTC:** report only after each record landing, with the main points of the post-batch review, as after run 1. No other messages.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot". He is away, so no calibration check.

**Write this note and the held list in the register:** short sentences, active voice, a person or a named thing as the subject. No Claudisms.

## His standing gos

- **Climb batch 39, all four runs** (22:5x UTC on 2026-12-08): "the climb batch should run all of its runs ... after one finishes, you update the record. You run the review, update the record. You should have a go to prep the next run and execute until the whole of climb batch 39 is finished." After each landing: the post-batch review, the record-landing workflow, the ladder on the landed build, the next run's amendment from the review's "steps due", a Fable 5.1 check of the amendment (resume session `034fe6cc-d68f-4d54-bf62-9deef5703709` from `/home/user/fortress` with `claude -p --model claude-fable-5-1 --effort xhigh --resume ... --permission-mode acceptEdits --allowedTools Read Edit Write Glob Grep Bash Skill --output-format json`, in the background), `gen39.py --run N`, `check39.js --run N --write`, the scenario checker, the launch. A hold still stops the series.
- **Climb batch 40** (15:07:33 UTC on 2026-12-09): "After the run 3 lands, I want you to prepare the next climb batch 40 according to our standing priorities. You are go for planning, review and launching R40 on your own after run 39 is fully finished. I mean climb 39 with all its parts." So: after run 3 lands, the planner (Opus, xhigh) plans climb batch 40 toward PLAN's next target, then its Fable review; launch it once run 4 has landed and its landing steps are done. Its inputs: probe A (`compile-ladder/plan-40/probes/rehearsal/REPORT.md`), probe B (`compile-ladder/plan-40/probes/loaders/REPORT.md`, its question on `File` and `FileSupport` in `OneLibraryComponents.test` and the distance's targets), the four runs' reviews' routed items, the ladders after each run.
- **R-996's fix** (15:07:33 UTC): "so let's make it the next one, run 3, if possible. And if not, then the very next one."

## Now: run 3 (39c), rungs D, O, T, V, in preparation

- **Run 2 (39b) is landed and recorded.** The record-landing workflow (`wf_676b069e-99e`, resumed after the 17:33 UTC cap stop as task `wvhgcnsp3`) ended at 18:1x UTC: record at `25f3fe8263` and `213d7617d4`; skills `315cf2f857` to `01910ba149`; the page of `fortress-repo` changes version 18; the revival page updated (`45cb96c70b`); the leftovers committed (`207c30158b`). Its judge held the numerals' cluster (F-37, F-73, F-137, F-339, F-341, F-342, F-368, F-380, F-448, F-457, F-459) and P-76: the fix round wrote that the numerals' default is taken "where each typed result converts into it", while `impls/Functionals.scala:1508` takes it only where each typed type is a subtype of the default (R-1373). `compile-ladder/climb-batch-39b/record-landing/diff.md` lists what these entries still carry, for the next landing's pass, and two rows owed: one for each walk `XXX` test of a folded quotient (`XXXFoldedQuotientAtParameterWalk`, `XXXNumeralJoinQuotientWalk`). The timing ask is review-queue item 649.
- **The prep worktree** `/home/user/fortress-prep39c`, branch `prep-39c-2026-12-09`, from `213d7617d4`: the ladder note merged (`3db27878a8`); the ledger (`08dfd400fe`: R-996 rewritten with its traced site; R-1280 widened to `atMost`; new R-1381, the checker's acceptance of `q: QQ = idg(0.5)`); the amendment (`7004e951d3`: D takes R-996 and the library's `atMost` repair, with `Array2SliceAtNonzeroBase` back on the list, R-996's order last so that it can move to climb batch 40; O takes R-1381 and R-1373 where small; V takes R-1359, R-1358 after a trace, R-713; estimate 5.1M, 6.3M with the reserve, about 8 to 10 hours, check-ins for about 12 hours).
- **The Fable check** of the amendment runs: Bash task `bb1ae4mxk`, launched 18:08 UTC, output `<scratchpad>/batch39c/fable-check.json`. It commits on the prep branch.
- **Then:** merge the prep branch into `main`; `gen39.py --run 3`, `check39.js --run 3 --write`, the scenario checker; 10 GiB free and a clean main tree; check-ins in `<scratchpad>/batch39c/checkins.txt` for about 12 hours; the launch with the base `main`'s head and base build `/home/user/fortress-base39c` (at `2f1b01c2d1`; the base differs from the build only in the record). Remove `/home/user/fortress-ladder39c`, `/home/user/fortress-base39b` and the prep worktree after.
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
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base39b` (run 2's base build; removable once run 2's landing steps end); `/home/user/fortress-base39c` (run 3's base build); `/home/user/fortress-skills-1207` (the skill writer's, branch `skills-2026-12-08`; reset it to `main` before each task); `/home/user/fortress-rehearsal40` and `/home/user/fortress-loaders40` (probes A and B, uncommitted hacks, their patches committed; keep for climb batch 40's planner); `/home/user/fortress-ladder39c` (removable).
- Check-in files: `<scratchpad>/batch39/checkins.txt` (run 1), `<scratchpad>/batch39b/checkins.txt` (run 2, its landing and run 3's preparation). Check-ins armed: 18:24, 19:09, 19:54, 20:39, 21:24 UTC; arm a new series at the last one while work runs.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call.
- The machine's last start: 04:37:03 UTC on 2026-12-09 (a VM restart, no rollback). The platform's last process stop: 17:33 UTC; the next near 06:31 UTC on 2026-12-10.
- After any restart or stop: the backup's last line (`.backup.log`), `git status` and `git log origin/main..main` in the main tree, and resume any run that the harness's notice says stopped.
