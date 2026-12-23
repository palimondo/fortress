<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed; this one was written by a copy of the coordinator at the curator's order to compact, 19:27 UTC on 2026-12-23. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 19:30 UTC on 2026-12-23** (20:30 his time, CET). No batch runs. Climb batch 43 is closed with its run 1. The planning of climb batch 44 is under way, and **its launch has his go.**

## The go: nothing more is asked of him

- 19:06, "Yes.": the contents of climb batch 44. One batch, two runs. **Run 1, the finished pieces:** the disk caches, the checker's speed, the gate's last step in one JVM with the compiler's leaks and R-1668, and the tool that finds compiled calls that lead nowhere. **Run 2, on run 1's landed tree:** about ten repairs with a known cause. The compiler's clean-up is the batch after it, then the unboxing.
- 19:19: "Prep this on your own and you have my go for lunch [launch] after table [Fable] review."
- 19:25: "You have my go for launch of that batch, okay? I don't need now to have my word everywhere."

The go covers both runs and the time between them. **No question to him before the launch or during the runs,** save for something that cannot be undone or that goes against his word. The coordinator takes each open choice itself, by the team's text and his principles, and lists it in the launch message. He is away from the keyboard since 19:15.

**`=` is finished for him. Never put it to him again.** His rule landed that morning (`82a6177fb4`, climb batch 43's run 1). One corner is left, an integer beside a float with no conversion (item 714), and it is the coordinator's.

## How to answer him

He is worn out by questions that were settled: "This is stressing me out" (19:25); "But didn't it already land? Like, why are we talking about this?" (19:26); "WTF. … you are really stupid in the dumb zone" (19:27); "I don't know what should I look at" (19:00).

- One or two lines, plain words. Nothing that needs his word.
- **Before a sentence calls something open, look whether it landed on `main` or stands in POSITIONS or `HELD.md`.** Name a leftover as a leftover, and settle it.
- Never put a matter of bookkeeping as an ask. No page as homework: what matters goes into the message.
- A search is a copy's work, but its answer comes before any talk about the search. When he names a span ("from landing of batch 42"), read only that.

## In flight (Agent-tool workers; a compaction leaves them running)

1. **`af6edbbbdeb51869c`, the planner** of `CLIMB-BATCH-44.md` (Opus). It knows of the go and of nine points, told at 19:24: run 2 holds only "obvious fixes with known solutions" (his words of 03:08), no step that needs his judgement; the caches take the team's design; `n SEQV 7` is `true`, so patch 7 of `perf-probes/generic-equals/patches/` goes in; the place of `=` stays open until the coordinator tells it; equality of longer tuples leaves the batch, since he wants any length; no refusal of a program's own function that is named like an imported variable; a program that a repair makes invalid is respelled only where that is plain, else the step goes; nothing of the team's is deleted unless its idea lives on; the clean-up comes afterwards. The scouts' files of his words: `/tmp/claude-0/s/942566632896/scratchpad/dialog/found-*.md`. *When it reports:* fill in run 1's marked places from the workers below, check the first page and its list "Decided without you", then the Fable review.
2. **`afc9fcd3b2510030f`, the comparison of the two designs of the caches,** `reviews/cache-designs-compared-2026-12-23/`. The design is chosen: the team's, extended (his words of 17:15; told him so at 19:20, no objection). *Use the report for one thing:* the list of what our repair has and the store lacks. Then the store's author, `a4dfd9ade39f9497c` (tree `fortress-store2`, notes `reviews/component-store-design-2026-12-23/NOTES.md`), closes that list as patches with tests. Its question, whether a linked program keeps the old library or takes the new one after the library is compiled again, is the coordinator's now: the team's text first.
3. **`a2b7e3d7a24431d1f`, the checker,** branch `probe/rational-compile`. All seven steps are coded; `RationalTest` went from about 26 s to 3 or 4. Still running: 1,540 programs on the one library, the count, the byte oracle. Asked: how much of the rest is the JVM's warm-up. *When it ends:* its patches go into run 1. He was told the first numbers at 18:4x, and that a second is not reached yet.
4. **`a68fc94d21907bf9f`, the last step in one JVM,** branch `wip/step7-one-jvm`. *When it ends:* its patches go into run 1. The branch conflicts with `main` in `tools/suite-compiled/README.md`: keep `main`'s line on `run.sh`, add the branch's line on `CompileSuite.java`. P-150 takes its exception when it lands (`HELD.md`, 13:37).
5. **`af65083774b047386`, a trial of two repairs** (R-1602, R-1603: valid programs that die compiled), branch `probe/dying-programs`, seeded from `fortress-base43b`. *When it ends:* its result into the planner's rung G; bring its report to `main`.
6. **`ac409b5571046e3c7`, what the team says about `=` across types,** `reviews/equality-across-types-2026-12-23.md`. *When it ends:* one Fable review of it (his rule of 12-20: "investigate that thoroughly with a worker and let a fable review it, and then the default should stand"), then the coordinator chooses: patch `8-equals-by-value.patch` in or out. Tell the planner.
7. **`ad57efa6a9e39412c`, the skill changes** of the day and their two pages; it has uncommitted edits of the `coordinator` skill in the main tree. *When it ends:* its new rules' lines wait for the message after the batch; the drafts that need his yes stay on the page.

## The road to the launch, in this order

1. The caches' store completed; the checker's and the last step's final reports in; the planner's record stands.
2. **The rehearsal** (his yes, 16:56): one worker puts all of run 1's patches on one tree, one commit for each, with `wip/testfast-longest-track-first` (`0b5737619d`, the order of `testFast` in `build.xml`), builds, runs their tests, and writes tests for the three places where they meet: what one JVM remembers from program to program; a component checked in the midst of another's compile; the memory of interfaces (`CacheBasedRepository.getApi`). It also runs the tools that only stand-ins have tested: `library-build.sh` (twice, then `--from-nothing`), `gate-beside.sh`, `spec-pdf.sh`, `after-repair/step7-again.py`, by the study's `evidence/10-build/NOTES.md`, section 9.
3. The Fable review of the batch record, on Fable 5.1 (`claude-fable-5-1`; as a Workflow agent or a headless session). Its findings go into the record.
4. The manual, `climb-batch-workflow.md`, "Before the launch", point by point: a generator for 44 that writes `finishedPatch`; the scenarios; a new base build from `main`; 1.5 GB of disk for each rung and 4 for the main tree; `update.py --running 44 --rungs <K>`; the launch commit. The skill changes should be on `main` by then.
5. **Launch run 1.** One message to him, short: what runs, "Decided without you", and what the batch deletes. Then silence until it lands or fails. Check-ins 45 minutes apart.
6. Run 1 lands: run 2 at once, on its tree, under the same go. After run 2, one record-landing workflow for climb batch 44 and for climb batch 43's run 1 (`climb-batch-43/RECORD.md`, "Left for the coordinator"); the review-queue items 713 and 714 close with it.

The rebuilt batch workflow is on `main` since `4d3242c945`. A resume keeps every finished agent only if no message changes; an agent that was cut goes on in its own transcript.

## Waiting on him, only after the batch, one at a time, without a reminder

- The talk on tooling (`HELD.md`, "For the talk on tooling"). Items 711, 716, 675, 710; 702 to 705 held.
- The page of skill drafts, 210 to 214 and 219, and what the skill worker adds; not told yet: 215 to 218 and `fortress-repo` 346 to 351. `model-check.sh`'s small change.
- The worktrees `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe` and `fortress-wordprobe` go only at his word.

## Reports to close out once their workers end

Started at his order of 19:07 UTC on 12-23, "to close out reports that need consolidation from all the evidence and research". Done: the debt list's first page, the numerals, the checker, the dispatch, the team's pieces, the week's review, the workflow's older studies, the inventory. Each of these waits for a worker:

- **The caches,** when the comparison lands: `reviews/cache-designs-compared-2026-12-23/REPORT.md` becomes the one result. Then `perf-probes/disk-cache-record/`, `perf-probes/component-summary/` and `reviews/component-store-design-2026-12-23/NOTES.md` get a first line on the choice, `disk-caches-2026-12-22/REPORT.md` its last state, and "record" becomes "fingerprint" in the design that is kept.
- **The debt list,** when the planner of climb batch 44 ends: `checker.md`, `codegen.md`, `phases.md` and `runtime.md` of `reviews/architecture-debt-2026-12-22/` go to its `evidence/`; to correct with them: F-57, F-347, F-583, F-584, F-585 and F-624 by `record.py`, PLAN, review-queue item 711, INDEX and the notes for batch 44.
- **`perf-probes/rational-compile/REPORT.md`,** when the checker's worker ends: today it holds the analysis alone; its first page then says what was built, the numbers, and the 1 s that was or was not reached. `reviews/checker-explained-2026-12-22.md` and its page follow.
- **`reviews/workflow-redesign-2026-12-23/REPORT.md`,** when the workflow is on `main` and step 7's worker has ended: sections 4 to 7 describe the old workflow and its defects, section 8 the decisions, section 10 the day; it needs a first page that says what the workflow is now, what was measured and what is left. `coordinator/process-engineering/parallel-lanes-2026-12-22.md` and the manual point there.

## The aim (his words)

- 12-22: "We need to put in known fixes like the checker."
- 12-23, 03:20: "We [had] the goal to use up the [quota] until Friday. We are balancing the time remaining with spend on good work." The week resets on Friday 12-25, 10:00 UTC.

## Machine, pages, push

- **Check-in armed:** 20:08 UTC, `trig_01EjVS9Lt16fKDHwoZ7j8Wmx` ("Check-in 19"); arm the next each time, 50 minutes on. The VM started last at 14:38 UTC; the next process stop comes about 02:40 to 03:40 UTC (inferred). After a restart look whether the workers still run, and send a stopped one a message to go on.
- **Disk: 9.9 GB free at 19:27,** shrinking. `fortress-base42d` is ours and unneeded (0.4 GB). `fortress-base43b` is in use by the trial (5). `fortress-ratprobe` and `fortress-step7` hold over 2 GB each, their workers' own. A batch needs room: free it before the base build.
- Backup: `push=ok` at 19:26. Scratch folder: `/tmp/claude-0/s/942566632896/scratchpad/`; the conversation as text in its `dialog/`. The skill writer's lists there: `skill-task-2026-12-23.md`, `skill-task-workflow-2026-12-23.md`. Model Opus 5.6.
- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; the workflow's rules https://claude.ai/artifact/949NRE7c5dY3DT1QLn9a8U (his yes to the four that left: 19:01); the inventory https://claude.ai/artifact/6sPixpRjnnXVUCEW9fgx3k ; the checker https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm ; revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q , to be published again for its moved links.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
