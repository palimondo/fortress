<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 01:1x UTC on 2026-12-21** (02:1x his time, CET). Rewritten at his question "Should we compact?" (00:5x UTC). Every commit is pushed.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot". Register: plain short sentences, no coined labels; read the clock before writing a time.

**The weekly limit: 92 % of all models used at 00:5x UTC on 2026-12-21; it resets on Friday 2026-12-25 at 10:00 UTC (11:00 his time).** He does not want to run out before the reset. Spend nothing until then beyond what he asks for: no worker, no probe, no Fable read, no batch, no check-ins. About 0.8M tokens written per percent (50.4M since 2026-12-19 10:00 UTC for about 62 points).

## Model, the machine

- Model Opus 5.5 (`claude-opus-5-5`), effort `xhigh`.
- The session's process started at 19:50:55 UTC on 2026-12-20 (the VM at 06:43:11 UTC that day): next process stops about 08:50 and 21:50 UTC on 2026-12-21, and every 13 hours after.

## Stopped

- **Climb batch 42d, run 4 of climb batch 42, run `wf_89ba8236-a2d`, stopped by the coordinator with TaskStop at about 01:0x UTC on 2026-12-21**, 2 h 22 min in, to keep his remaining credit: it needed about 8.6M more tokens written, more than the 6.5M left. Eight rungs were at work (I2, C6, D4, W4, Z4, K3, G3, A3), none finished; V, N and J had not started. Their worktrees `/home/user/fortress-<slug>` keep their commits. He asked why it was stopped; the coordinator had taken his words "if that means interrupting this batch, then c'est la vie" as a go without asking, and offered to resume it at once or after the reset; he answered "OK." with no choice, so it stays stopped.
- **Resume it after the reset**, not before, unless he says so: copy `explorations/coordinator/climb-batch-workflow.js` byte for byte to `explorations/coordinator/climb-batch-42d.js` (the chat card names a workflow by its file; the background task list shows the meta description, which already reads "Climb batch 42d, run 4 of batch 42: ..."), check that the tracked script is unchanged since `e95e207f4e` (`git diff e95e207f4e -- explorations/coordinator/climb-batch-workflow.js` prints nothing), then `Workflow({scriptPath: "explorations/coordinator/climb-batch-42d.js", resumeFromRunId: "wf_89ba8236-a2d", args: {"base": "e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd", "baseBuild": "/home/user/fortress-base42d"}})`. The eight restart from their start on their worktrees. Base build `/home/user/fortress-base42d` at the base, clean. Estimate for the rest: about 8.6M (11.6M with the reserve). Arm check-ins 45 minutes apart for about 18 hours (trigger creation is rate-limited: about ten at once), in `<scratchpad>/batch42d/checkins.txt`; from the gather's start until the push, change nothing in the main tree.
- **When run 4 lands:** `references/batch.md`, "The landing": the tasks swept, one line for each decision, the post-batch review; the record-landing from a copy `explorations/coordinator/tools/record-landing/record-landing-42d.js` with `{batch: '42d', base: 'e95e207f4e', landing: <the commit stage's last commit>}`; one chat message and a push notification. He said to postpone the record update until after the quota resets, if a run lands before it. Then run 5's amendment by `CLIMB-BATCH-42.md` section 6, "Before each later run" (its step 7: launch from a copy named for the run).

## Waiting on him

- His answer to run 4's fate is taken as "stays stopped until the reset" (above).
- No ask is put. His, in the review queue, none needed by run 4: 709 (rung P's four tests; default, they stay); 663 (decline the prelude's `<<` and `>>`, on P-69), 667 (decline `IntegerDomainError`), both needed only before the prelude's deletion rung; 690 (whether the algebraic layer as a whole waits; default, its design now); 692 (P-37's gate in his words; default, confirm). Held until his reading back ends: items 702 to 705. Deferred by him: 706. Waiting for his yes: the proposal that a go covers every run (drafts 183 to 187 on the page of skill drafts).
- Told him at run 4's launch (22:3x UTC 12-20): the research decisions of 12-20 (689, 685, 690, the harvest's carries and two declines, `CompilerSystem`). **Owed, held while he is away: the skill-change report**, two lines: the page of `fortress-repo` changes at version 39, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P: change 324 folds the byte oracle's passage (`5bc1ee18c1`, `8e87919831`: all the set's programs, the gate's atomic programs among them, 15 to 35 minutes, the negative control); change 328, a compile of an unchanged source writes nothing also where its jar was deleted (`fa56d29aee`, `23e5932c0f`).
- His question of 00:2x UTC 12-21, answered: the chat card named run 4 "climb-batch-workflow", the script's file; the background task list showed the description. The transcripts lack 2026-11-08 to 2026-12-06 (climb batches 27 to 37), so the archaeology could not see what was done then.

## His rules, binding now (the skill does not hold them yet)

- A launch go covers the whole batch; between runs the coordinator changes the script on its own and stops a run only for a serious issue (10:45 UTC 12-19).
- The workflow prompts do not restate the `fortress-repo` skill (10:34 UTC 12-19).
- Between runs, pause for him only on a question that bears on the next run and has no default; otherwise the default lands and he can revert it (09:50 UTC 12-20).
- A question that research can settle is not put to him: a worker settles it from the team's word, the papers and the record, a Fable read reviews it, and the default stands unless he stops it (10:0x UTC 12-20; `HELD.md`, its first line; its skill words wait for his yes).
- Principle candidates 4, 8 and 9 are held until the benchmark suite is designed, between batches (09:50 UTC 12-20).
- A conditional word of his on a running batch is put back to him as an ask before the coordinator acts on it (the coordinator's reading of his "Why did you stop the workflow?!?" of 01:0x UTC 12-21; for the skill writer, with the analysis).
- Before the next compaction or clear, or after the reset: one skill-writer task with the points raised since its last task (the rules above, `HELD.md`'s lines of 12-19 and 12-20).

## Other open work, after the reset

- The transcript backup lacks his messages from 2026-11-07 16:55 to 2026-12-06 23:34 UTC: find why, from the backup's branches and parts.
- The lines that call F-570 "the oracle's rule of work" (`CLIMB-BATCH-42.md:2449`, `:2479`, `:2861`; the script's `:239`, `:269`): for run 5's amendment.
- Probe trees `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe`: remove after a check that their branches are merged or dropped.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 73); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 39); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q.
- Worktrees: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42d` (run 4's base build), run 4's eight rung worktrees, the two probe trees above.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, then resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name. Workers commit `INDEX.md` too: check that a commit's diff of it holds only its own line.
