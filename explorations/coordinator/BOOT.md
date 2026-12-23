<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed; this one was written by a copy of the coordinator before the planning of the next batch. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 18:10 UTC on 2026-12-23** (19:12 his time, CET). No batch runs. Climb batch 43's run 1 landed at 09:46 UTC (`c6a052e766`). The talk on the workflow is done, and four workers build what the next batch is to land. **The next step with him is the planning of that batch;** he proposed the compaction for it: "I would rather compact you now when we go to planning the workflow batch contents, and that workflow implementation can run there."

## In flight (Agent-tool workers, Opus; a compaction leaves them running)

1. **The comparison of the two designs of the disk caches,** `afc9fcd3b2510030f`: `explorations/reviews/cache-designs-compared-2026-12-23/REPORT.md`. *When it ends:* read its first page as he would (it must stand alone, explain both designs, and hold no "rung S"); send him the link with the result in a few plain sentences, and its open question with a case: when a library is compiled again, does a linked program keep the old one or take the new one? He leans to the team's store: "If our design has something that you did not manage to put into the extension of Teams design, we will do that." Then the store is finished by its list; its author, `a4dfd9ade39f9497c`, can be asked again (`reviews/component-store-design-2026-12-23/NOTES.md`, tree `fortress-store2`).
2. **The checker's speed, built as patches,** `a2b7e3d7a24431d1f`, branch `probe/rational-compile`: a numeral's default by name, the choice of a call's declaration cut free into a module (P-204), its answers kept, then smaller steps; the target is under a second. *It sends one message when the first three stand:* promised to him, "I'll tell you when the first big numbers are in".
3. **The gate's last step in one JVM,** `a68fc94d21907bf9f`, branch `wip/step7-one-jvm`: 52 minutes to about 15; the compiler's leaks and R-1668 (a folder's name in a class name) as patches with tests; the proof over all 501 programs. *When it ends:* P-150 takes its exception (no server, but one step keeps one JVM), by his yes of 16:4x (`HELD.md`).
4. **The batch workflow, rebuilt by the talk,** `ac7a3651bcab55185`, branch `wip/workflow-2026-12-23`; its list of what is decided is section 8 of `reviews/workflow-redesign-2026-12-23/REPORT.md`. It tests with scenarios, without the Workflow tool. *When it ends:* run the small trials of the Workflow tool that it names (a stop while the record is written, a resume with another number of lanes), so that the first real launch is not the test; show him the files of the agents' instructions, the judge's first, and each cut sentence that carried a rule of his; then it goes to `main`, and its list for the skill writer (`skill-task-workflow-2026-12-23.md` in the scratch folder) with it.

## Next with him: what the next batch holds

- **Decided.** A rung with a finished patch keeps its worker (test seen to fail, patch, test seen to pass) and its skeptic, and repeats nothing of its probe. **Before the launch, a rehearsal:** one worker puts all chosen patches on one tree, one commit for each, builds, runs their tests, and writes tests for the three places where they meet: what one JVM remembers from program to program; a component checked in the midst of another's compile; the memory of interfaces (`CacheBasedRepository.java`). The launch message lists what the batch decides and what it deletes. The launch writes the batch and its rungs into the widget's file (`running`).
- **Climb batch 43 is closed with its run 1** (18:4x, the coordinator's bookkeeping, no decision of his); its run 2, the caches in our design, never ran and is dropped. All this is climb batch 44, which he calls "the next batch". Open, for the planning: whether the caches land in one run with the rest.
- **Candidates:** the caches in the design that he chooses; the checker; the last step's leaks and R-1668; about ten more known repairs (`CLIMB-BATCH-44-notes.md`).
- **To talk through with it,** from the inventory (`process-engineering/conversation-inventory-2026-12-23/REPORT.md`): the planner's fourteen points, one at a time, the first three first (`CLIMB-BATCH-44-notes.md`, section 1; he has not heard them); when the compiler's clean-up comes (`architecture-debt-2026-12-22/RANKED.md`); the benchmark suite, designed with him before any speed work.
- Then: his decisions into the batch's record, a planner's pass, a new base build (`fortress-base43b` and `f39d660f13` are out of date), the rehearsal, and **the launch only on a go of his that names it.** After its landing one record-landing workflow for it and for run 1 (`climb-batch-43/RECORD.md`, "Left for the coordinator"), then the revival page.

## How to answer him now

- He reads on the phone and dictates; he may answer an older message and not have seen a newer one: "I'm still reacting to the same previous thing". Say which message of mine I mean, with its time and words.
- Short. One line for an order or a correction, done at once. Where he asks for an explanation: from the start, one case, the commands or the script's own lines, no label that he hasn't met ("rung S" failed so).
- **A copy before the second read,** and the answer before the copy's filing. Twice today he had to say it.
- One question a message, never an old one again. A fault is repaired where it is, never worked around; a design starts from the team's.
- A remark is no go. 🧱📚🌀 means "hold until I say I'm done".

## Waiting on him, one at a time, after the planning

- The talk on tooling: `HELD.md`, "For the talk on tooling" (the spiral study's four decisions, the hook for his quotes, correcting an agent at work, the review for promises).
- Items 713 and 714 (`n SEQV 7`; `=` where no type takes both sides, with the generic zero test), in one message with cases; they are points 5 and 6 of the fourteen. Item 716, before rung C7a. Items 711, 710, 675; 702 to 705 held.
- The page of skill drafts, 210 to 214 and 219; not yet told him: 215 to 218 and `fortress-repo` 346 to 351 landed (one line with the links). `model-check.sh`'s small change.
- The skill writer's task: `skill-task-2026-12-23.md` in the scratch folder, part B, items 13 and 15 to 35; items 27, 28 and 34 need his yes to the words, 15 to 18 the tooling talk; 29 to 33 land after a cold read and wait on nothing, but for the workflow's landing (32, 33).
- The worktrees `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe` and `fortress-wordprobe` go only at his word.

## Reports to close out once their workers end

Started at his order of 19:07 UTC on 12-23, "to close out reports that need consolidation from all the evidence and research". Done: the debt list's first page, the numerals, the checker, the dispatch, the team's pieces, the week's review, the workflow's older studies, the inventory. Each of these waits for a worker:

- **The caches,** when the comparison lands: `reviews/cache-designs-compared-2026-12-23/REPORT.md` becomes the one result. Then `perf-probes/disk-cache-record/`, `perf-probes/component-summary/` and `reviews/component-store-design-2026-12-23/NOTES.md` get a first line on the choice, `disk-caches-2026-12-22/REPORT.md` its last state, and "record" becomes "fingerprint" in the design that is kept.
- **The debt list,** when the planner of climb batch 44 ends: `checker.md`, `codegen.md`, `phases.md` and `runtime.md` of `reviews/architecture-debt-2026-12-22/` go to its `evidence/`; to correct with them: F-57, F-347, F-583, F-584, F-585 and F-624 by `record.py`, PLAN, review-queue item 711, INDEX and the notes for batch 44.
- **`perf-probes/rational-compile/REPORT.md`,** when the checker's worker ends: today it holds the analysis alone; its first page then says what was built, the numbers, and the 1 s that was or was not reached. `reviews/checker-explained-2026-12-22.md` and its page follow.
- **`reviews/workflow-redesign-2026-12-23/REPORT.md`,** when the workflow is on `main` and step 7's worker has ended: sections 4 to 7 describe the old workflow and its defects, section 8 the decisions, section 10 the day; it needs a first page that says what the workflow is now, what was measured and what is left. `coordinator/process-engineering/parallel-lanes-2026-12-22.md` and the manual point there.

## The aim (his words)

- 12-22: "We need to put in known fixes like the checker, and you need to ask me those review queue questions."
- 12-23, 03:20: "We [had] the goal to use up the [quota] until Friday. We are balancing the time remaining with spend on good work." The week resets on Friday 12-25, 10:00 UTC.
- 12-23, 07:30: "You run all preparatory work from held task as you see fit. Go."

## Machine, pages, push

- **Check-in armed:** 18:24 UTC, `trig_01SyaxgxXJ56U1kL8rpRtjP8`; arm the next each time, 50 minutes on. The VM started last at 14:38 UTC; the next process stop comes about 02:40 to 03:40 UTC (inferred). After a restart look whether the four workers still run, and send a stopped one a message to go on.
- **Disk: 15 GB free at 18:09,** shrinking with four workers. Ours and unneeded now: `fortress-base42d`, `fortress-base43b`, 0.9 GB. `fortress-ratprobe` and `fortress-step7` hold over 2 GB each, their workers' own.
- Backup: `push=ok` at 18:05. It keeps an old copy when the live file is cut at its head (since 14:2x). The coordinator's talk of 11-07 to 12-07 stands beside the live file, `….until-2026-12-07T17-38.jsonl.parts/`.
- Scratch folder: `/tmp/claude-0/s/942566632896/scratchpad/`. Model Opus 5.6.
- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 80); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 49); the inventory https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k; the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q, to be published again for its moved links.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
