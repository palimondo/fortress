<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 13:55 UTC on 2026-12-22** (14:55 his time, CET). Every commit is pushed. **Run 4 runs, and two workers run beside it.** **He compacts now**, by his word of about 13:3x UTC ("then I'll compact you"). A compaction leaves the run and the workers alive. Run 4 lands in this session, and his `/clear` comes after it, before the next batch is planned: rewrite this note again before that clear.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot", and load `references/batch.md`, since a batch runs. His sign for it is "🥾🆙". Register: plain short sentences, no coined labels; read the clock before writing a time. In the calibration check, name the weightiest open question and what its default would settle.

## The copy: work by it from the first turn

His words: "This is a free operation. KV cache is hot for an hour. You run basically what you ran and get back just the answer. And we conserve the context window of the coordinator session only for the high level decisions" (10:45 on 12-19), and "just this sedimentation pattern is the benefit, and you need to learn to use it" (11:3x on 12-22). The rule is in `SKILL.md`, "The standing goal".

- Send the copy (`subagent_type: "fork"`, `run_in_background: false` when his answer waits on it) **before the first search**. One quick look stays yours.
- Never count the record read at the boot as waste: knowing it is the coordinator's job.

## Quota, model, machine

- He applied the weekly reset at about 11:02 UTC on 12-22 (0 % used then). The normal reset is Friday 12-25, 10:00 UTC (11:00 his time). Usage counts half until 00:00 UTC on 2027-01-04. He wants the quota used well until Friday. Keep the separate Fable reset (until 9 March). If the quota ran out, only a message of his wakes the session.
- Model Opus 5.6 (`claude-opus-5-6`). The VM started at 10:35:46 UTC on 12-22, so the next process stop comes about 23:35 UTC (00:35 his time).
- Disk: 8.1 GB free at 13:55 UTC; run 3 used about 6 GB from its first skeptic to its gate. Watch it at each check-in. He was promised that nothing more is deleted while run 4 is unfinished without asking him.

## In flight

- **Run 4 of climb batch 42 (climb batch 42d), the Workflow run `wf_89ba8236-a2d`, task `wnwumzxki`:** resumed at 11:03 UTC without `holdSkeptics`; no rung worker ran again. At 13:55 I2's skeptic and its judge had ended, D4, W4, C6 and Z4 worked, V, N, K3, G3, A3 and J had not started, and no gather had started. Left after them: the gather, the gate beside the review, the commit. **Estimate, corrected and told to him: the skeptics end about 17:30 UTC, the landing 21:00 to 22:30 UTC**, before the process stop.
  - **What it cost, and what was corrected.** The first five skeptics wrote 14M tokens, about 12.5M of it cold rewrites of their context, since they put two or three 4-minute waits into one message; the 248 before them lost 0.5M. Corrected in `fortress-repo` at 13:46 UTC (`e126371c8c`): one wait, alone in its message. They also ran whole suites, four at once on four cores. His rule, and the first script's of 19 September, is that the suites run once, in the gate: "we work in parallel and then amortize the cost of the whole should run only at the end". The coordinator's side loosened it on 30 September and 8 October. The worker below restores it.
  - **At each check-in,** look at every skeptic started after both corrections (D4, W4, C6 and Z4 have the old text): does it run a whole suite, or put two waits into one message? If so, tell him.
  - Its folder: `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_89ba8236-a2d/`. The check-in file, with the check-ins' IDs: `/tmp/claude-0/s/942566632896/scratchpad/batch42d/checkins.txt`. Check-ins are armed every 45 minutes until 18:34 UTC; the last arms the next, one at a time.
  - If it stopped: read first that no agent file there changed for some minutes, then `Workflow({scriptPath: "explorations/coordinator/climb-batch-workflow.js", resumeFromRunId: "wf_89ba8236-a2d", args: {"base": "e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd", "baseBuild": "/home/user/fortress-base42d"}})`. The script stays byte for byte as it is until the landing. The new `started` lines must be `skeptic:` or later stages; a `rung:` label means that the replay missed: stop it and tell him.
  - From the gather's start until the push, change nothing in the main tree. The test for it: `grep -c '"label":"gather' <the run's journal.jsonl>` prints 0 before.
- **Two workers**, Agent-tool, each reports by message; a follow-up goes by SendMessage to its ID.
  - **The numerals beside typed values**, finished: the review that he asked for is `reviews/numerals-beside-typed-values-2026-12-22.md`. Review-queue item 712 holds the rule in his words and the new words of P-46, P-49, P-173 and P-165, for his yes; item 713, two small cases with a default each. Its two rungs are on PLAN's list for the next planning, in the line of the checker's growth.
  - **His rule on whole suites is back** in `fortress-repo` `references/tests-running.md`, "In a climb batch" (`b00817dca2` to `281a4e34d1`, 13:56 to 13:59 UTC): no rung worker, skeptic or repair runs a whole suite; the gate does, once. The running script's prompt still asks for suites in its skeptic steps, and the section overrides it in words. At each check-in, see whether a skeptic that started after 14:00 obeys. PLAN holds the script's correction and the role files (each role's text in a file of its own, so that a correction reaches the agents that start later) for after the landing: the coordinator's proposal, which he has not answered.

## Waiting on him

- **Review-queue items 710 and 711**, from `reviews/library-special-cases-2026-12-22.md`; neither lands before the curator's yes. 710: `AnyIntegral` stays closed (P-44), and the library gets an `else` where a program's integer is a shift count or an exponent (R-1625). 711, due before rung C1: a computed constant is a numeral at every type, which changes P-174; and, the coordinator's widening, with no default, whether the checker learns an integer type's range and sign from its own list or from the type's own numeral coercion.
- **Three small changes of words in the coordinator skill,** not yet put to him: `SKILL.md:125` and `:134`, "is consequential" becomes "is the curator's to decide"; `references/batch.md` gains "Each run of a batch goes through these stages and its own landing."; "Put first the question" becomes "Put to the curator first the question". Drafts 201 and 202 have landed with his exact words (`62489b0792`).
- **Question 1, review-queue item 675, when he says "next":** what a read of a never-written array element gives. A copy drafts the ask; the coordinator reads the item's own text and `representation-design/00-rungs.md`, "A1's default". New: every fixed-size type has an ordinary zero, and the default raises for `ZZ` and `QQ` only because they are boxed, which P-193 rules out.
- **The ranked seven** (told to him at 11:15): 1, item 675, ready; 2, what the next batch is for, after run 4; 3, whether an array's run-time length is part of its class (P-85, item 30), needs a probe; 4, `narrow` and `widen` (item 677), after batch 42 by his word; 5, what "fast" means (524, 676), with the benchmark design; 6, C4's one vector or nine matrices (626), needs its review updated; 7, `Ring` and `Field` designed now (690), ready.
- Not in the queue, a ready item: racing writes, A4 of the representation documents (`/tmp/claude-0/s/942566632896/scratchpad/repr-types/A4-item-draft.md`).
- Whether to build the script that counts the coordinator's own reading: his "LGTM" was to the rule only. Held until his reading back ends: 702 to 705. The boot's size is his to change (00:56 on 12-18).

## What comes next, in order

1. Run 4 lands: `references/batch.md`, "The landing": one line for each decision, the post-batch review, the record-landing workflow with `{batch: '42d', base: 'e95e207f4e', landing: <the commit stage's last commit>}`, one chat message and a push notification. A worker or a copy reads the reports. PLAN's "Next." then opens in the form that the batch record's "After the landing" gives. **Then climb batch 42 is closed. There is no run 5** (P-207).
2. The benchmark system is designed with him, before any speed work (P-206; `HELD.md`, the line of 09:50 on 12-20).
3. The next batch is planned with him by priority, as a fixed list for his go, from PLAN's list for the next planning.
4. Last: the coordinator skill made lighter for Opus 5.6 (`HELD.md`, the line of 06:51 on 11-02).

## Found on 12-22 for the next planning

- **The checker repeats its comparisons.** Page "What the checker does", https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm; `reviews/checker-explained-2026-12-22.md`. The fix is probed, 603M to 130M steps, same results (`perf-probes/checker-library-growth/`). The coordinator proposed it as the first rung; he has not placed it.
- **`n = 7` picks the mixed `=`.** The code reads a numeral at its default first. The revival wrote 74 of the 107 declarations of `=` as mixed pairs, to get in front of the catch-all `=(Any, Any)`. The ways to repair it: the numerals report.
- **The disk caches** hand back old results in silence: S1, then S2 (`reviews/disk-caches-2026-12-22/REPORT.md`); he has not answered.
- **The compiled path's technical debt:** `reviews/architecture-debt-2026-12-22/RANKED.md`, 18 rungs or a core of 13.
- **The representation design** holds for every specified type; S1 now comes after C1 (`reviews/representation-design-types-2026-12-22.md`).
- **`covariant`:** the design holds; what C1, C3, L2a and L3a must do is in `representation-design/05-variance.md`; R-1620 is repaired before C2a.
- **Item 709 is answered** from his words: two of the four tests stay, one loses three checks, one goes; the two edits are in PLAN's list.

## His rules, binding now

- **His caution, "You start to sound dogmatic where I meant to be pragmatic",** is by a copy's reading about how the coordinator speaks and argues; he did not say. It softens none of his rules.
- A launch go covers the whole batch; a run stops only for a serious issue. A batch's rungs are fixed when it is planned (P-207). Code quality is reviewed before a batch. A conditional word of his on a running batch is put back to him as an ask.
- What he says on a voice call reaches the session as unconfirmed background, not as an order or a yes.

## For the skill writer, one task

- The lines of `HELD.md` of 12-19 to 12-22 that no skill holds yet; first check whether one does.
- From its last report, undecided: whether `args.lanes` may differ on a resume (`references/delegating.md` says byte for byte).

## Other open work

- After run 4 lands, not before: the script's own lines on whole suites (steps 6 and 9, the skeptic's fix and trim steps, its `suiteRun` field) and the manual's matching lines; the brief line "two agents running at a time" (about line 1134); the lines that call F-570 "the oracle's rule of work" (`CLIMB-BATCH-42.md:2449`, `:2479`, `:2861`; the script's `:239`, `:269`).
- To remove, only with his word while run 4 is unfinished: `/home/user/fortress-cacheprobe` and `/home/user/fortress-checkerprobe`, whose work is whole on `main`; and, after a check, `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe`, which hold uncommitted files.
- The coordinator's transcript of 2026-11-07 to 2026-12-06 is in the backup's git history only: commit `077ca259a5` of `transcripts-blinded`.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 77, no draft waits); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 41, rising with the suites' rule); the checker page above, which the session cannot watch (ten watches at most); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q.
- Worktrees that stay: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42d` (never written into), run 4's eleven rung worktrees.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, then resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- The to-dos that the harness shows (numbers 25 to 33) are run 4's rung workers'. `sweep-tasks.py --delete --running` clears the finished ones.
