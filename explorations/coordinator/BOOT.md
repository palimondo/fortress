<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 12:19 UTC on 2026-12-22** (13:19 his time, CET). Every commit is pushed. **Run 4 runs, and three workers run beside it.** **His order, by his words of about 12:17 UTC:** he restarts his iOS app, reads the page of skill drafts, approves, and then compacts ("so that I can check it and approve it before I compact you"). A compaction leaves the run and the workers alive. Run 4 lands in this session, and his `/clear` comes after it, before the next batch is planned: rewrite this note again before that clear.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot", and load `references/batch.md`, since a batch runs. His sign for it is "🥾🆙". Register: plain short sentences, no coined labels; read the clock before writing a time. In the calibration check, name the weightiest open question and what its default would settle, never only that a run does not need his answer.

## The copy: work by it from the first turn

He named the fault four times on 12-22. The rule, in his words: "This is a free operation. KV cache is hot for an hour. You run basically what you ran and get back just the answer. And we conserve the context window of the coordinator session only for the high level decisions" (10:45 on 12-19), and "all those tool calls, all those rereading of stuff to answer that simple question is sitting in the coordinator's context and wastes valuable space. Working yourself, doing the work and getting you back the answer, just this sedimentation pattern is the benefit, and you need to learn to use it" (11:3x on 12-22).

- Send the copy (the Agent tool, `subagent_type: "fork"`, `run_in_background: false` when his answer waits on it) **before the first search**, for whatever you would do yourself because you know the conversation best: a lookup, a check of a claim, hard thinking about a reply, this note. One quick look stays yours.
- The measure is the size of the answer against the size of the work. Never count the record read at the boot as waste: knowing it is the coordinator's job.
- Work that stands on its own goes to a fresh worker, and a loop of several steps (writer, cold read, fixes, page) goes to one worker whole.

## Quota, model, machine

- He applied the weekly reset at about 11:02 UTC on 12-22 (0 % used then). The normal reset is Friday 12-25, 10:00 UTC (11:00 his time). Usage counts half until 00:00 UTC on 2027-01-04. He wants the quota used well until Friday. Keep the separate Fable reset (until 9 March). If the quota ran out, only a message of his wakes the session.
- Model Opus 5.6 (`claude-opus-5-6`). The VM started at 10:35:46 UTC on 12-22, so the next process stop comes about 23:35 UTC (00:35 his time).
- Disk: 8.6 GB free at 12:18 UTC, from 11 GB at the resume; run 3 used about 6 GB from its first skeptic to its gate. Watch it at each check-in. He was promised that nothing more is deleted while run 4 is unfinished without asking him.

## In flight

- **Run 4 of climb batch 42 (climb batch 42d), the Workflow run `wf_89ba8236-a2d`, task `wnwumzxki`:** resumed at 11:03 UTC after his "Reset done", without `holdSkeptics`; the replay hit, no rung worker ran again. At 12:18 the first four of eleven skeptics were at work (I2, D4, W4, C6), and no gather had started. Left after them: the gather, the gate beside the review, the commit. The coordinator's estimate from the resume: 5M to 8M tokens, 6 to 10 hours.
  - Its folder: `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_89ba8236-a2d/`. The check-in file, with the check-ins' IDs: `/tmp/claude-0/s/942566632896/scratchpad/batch42d/checkins.txt`. Check-ins are armed every 45 minutes until 18:34 UTC; the last arms the next, one at a time.
  - If it stopped: read first that no agent file there changed for some minutes, then `Workflow({scriptPath: "explorations/coordinator/climb-batch-workflow.js", resumeFromRunId: "wf_89ba8236-a2d", args: {"base": "e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd", "baseBuild": "/home/user/fortress-base42d"}})`. The script stays byte for byte as it is until the landing. The new `started` lines must be `skeptic:` or later stages; a `rung:` label means that the replay missed: stop it and tell him.
  - From the gather's start until the push, change nothing in the main tree. The test for it: `grep -c '"label":"gather' <the run's journal.jsonl>` prints 0 before.
- **Two workers**, Agent-tool, each reports by message; a follow-up goes by SendMessage to its ID. The page worker of draft 200 is done (version 75). The coordinator first softened both analyses, by a misreading of his caution, and took that back at 12:24 UTC.
  - `a74be2e53a9fdb528`, **the numerals beside typed values**: `reviews/numerals-beside-typed-values-2026-12-22.md`, probes in `perf-probes/numeral-pairs/`. His ask: "I need a full history and where we went wrong." His position is in `HELD.md`, the line of 11:5x on 12-22. When it lands: give him the history and the recommended way, which touches P-46 and perhaps P-173; POSITIONS changes only at his word.
  - `a17503bcce724c3df`, **the special cases for library types, with a program's own `ZZ128`**: `reviews/library-special-cases-2026-12-22.md`, programs in `perf-probes/user-zz128/`. It replaces P-208, of which he said "P208 isn't what I meant"; the new text, drawn from his words by a copy, was shown to him in chat at 12:24 UTC, and he has not confirmed it.
  - `a555228facf6cae1b`, launched at 12:18, **the page worker of draft 200**, the rule of the copy: it has the draft cold-read, fixes it and puts it on the page of skill drafts. The draft: `/tmp/claude-0/s/942566632896/scratchpad/draft-copy-rule.md`. If its words changed, show him the final ones.

## Waiting on him

- **His yes on the skill drafts:** 183 and 186 (revised), 195 to 198 (one principle: evidence settles what it can, and what stays open goes to him before its default lands), 199 (ask before stopping a running batch on a condition) and 200 (the copy). After his yes, the skill writer lands the exact words.
- **Question 1, review-queue item 675, when he says "next":** what a read of a never-written array element gives. A copy reads and drafts the ask; the coordinator reads the passages that it rests on: `review-queue.md:276-284`, `representation-design/00-rungs.md`, "A1's default". New evidence: every fixed-size type has an ordinary zero, and the default as worded raises for `ZZ` and `QQ` only because they are boxed, which P-193 rules out.
- **The ranked seven** (a copy's weighing of the whole queue, told to him at 11:15): 1, item 675, ready; 2, what the next batch is for, needs run 4's landing and one merged list; 3, whether an array's run-time length is part of its class (P-85, item 30), needs a probe; 4, `narrow` and `widen` at every width or none (item 677), waits for batch 42 by his word; 5, what "fast" means (items 524 and 676), belongs to the benchmark design; 6, C4's one parameter vector or nine matrices (item 626), needs its review updated; 7, whether `Ring` and `Field` are designed now (item 690), ready.
- Not in the queue, a ready item: racing writes, A4 of the representation documents (`/tmp/claude-0/s/942566632896/scratchpad/repr-types/A4-item-draft.md`).
- Whether to build the script that counts the coordinator's own reading: his "LGTM" was to the rule only. Held until his reading back ends: 702 to 705. Deferred by him: 706. The boot's size is his to change (00:56 on 12-18).

## What comes next, in order

1. Run 4 lands: `references/batch.md`, "The landing": one line for each decision, the post-batch review, the record-landing workflow with `{batch: '42d', base: 'e95e207f4e', landing: <the commit stage's last commit>}`, one chat message and a push notification. A worker or a copy reads the reports. PLAN's "Next." then opens in the form that the batch record's "After the landing" gives. **Then climb batch 42 is closed. There is no run 5** (P-207).
2. The benchmark system is designed with him, before any speed work (P-206; `HELD.md`, the line of 09:50 on 12-20).
3. The next batch is planned with him by priority, as a fixed list for his go, from PLAN's list for the next planning.
4. Last: the coordinator skill made lighter for Opus 5.6 (`HELD.md`, the line of 06:51 on 11-02).

## Found on 12-22 for the next planning

- **The checker repeats its comparisons.** Page "What the checker does", https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm; `reviews/checker-explained-2026-12-22.md`. The fix is probed, 603M to 130M steps, same results (`perf-probes/checker-library-growth/`). The coordinator proposed it as the first rung; he agrees that work here pays off, and has not placed it.
- **`n = 7` picks the mixed `=`.** The code reads a numeral at its default first, so there is no tie. The revival wrote 74 of the 107 declarations of `=` as mixed pairs, to get in front of the catch-all `=(Any, Any)`; without them both the numeral and most of the checker's comparisons would be repaired (the coordinator's reading; the worker tests it).
- **The disk caches** hand back old results in silence: S1, then S2 (`reviews/disk-caches-2026-12-22/REPORT.md`); he has not answered.
- **The compiled path's technical debt:** `reviews/architecture-debt-2026-12-22/RANKED.md`, 18 rungs or a core of 13.
- **The representation design** holds for every specified type; nine faults corrected; S1 now comes after C1 (`reviews/representation-design-types-2026-12-22.md`).
- **`covariant`:** the design holds; what C1, C3, L2a and L3a must do is in `representation-design/05-variance.md`; R-1620 is repaired before C2a.
- **Item 709 is answered** from his words: two of the four tests stay, one loses three checks, one goes; the two edits are in PLAN's list.

## His rules, binding now

- A default does not excuse the coordinator from bringing him a consequential fork; it presses for his attention and does not block the work (11:1x on 12-22, `HELD.md`; drafts 195 to 198). A question that research can settle is not put to him.
- **His caution, "You start to sound dogmatic where I meant to be pragmatic", is about how the coordinator speaks and argues, by a copy's reading of his messages; he did not say what it was aimed at.** It softens none of his rules: his line on library types is what the JVM needs against the flexible core, and "we should not be including special cases and hacks for these kind of things".
- A launch go covers the whole batch; a run stops only for a serious issue. A batch's rungs are fixed when it is planned (P-207). Code quality is reviewed before a batch. A conditional word of his on a running batch is put back to him as an ask.
- What he says on a voice call reaches the session as unconfirmed background, not as an order or a yes.

## For the skill writer, one task

- The drafts that he approves. Then the lines of `HELD.md` of 12-19 to 12-22 that no skill holds yet; first check whether one does.
- From its last report, undecided: whether `args.lanes` may differ on a resume (`references/delegating.md` says byte for byte).

## Other open work

- After run 4 lands, not before: the brief line "two agents running at a time" in the script (about line 1134), and the lines that call F-570 "the oracle's rule of work" (`CLIMB-BATCH-42.md:2449`, `:2479`, `:2861`; the script's `:239`, `:269`).
- To remove, only with his word while run 4 is unfinished: `/home/user/fortress-cacheprobe` and `/home/user/fortress-checkerprobe`, whose work is whole on `main`; and, after a check, `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe`, which hold uncommitted files.
- The coordinator's transcript of 2026-11-07 to 2026-12-06 is in the backup's git history only: commit `077ca259a5` of `transcripts-blinded`.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 74; draft 200 makes the next); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 40); the checker page above, which the session cannot watch (ten watches at most); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q.
- Worktrees that stay: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42d` (never written into), run 4's eleven rung worktrees.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, then resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
- The to-dos that the harness shows (numbers 25 to 33) are run 4's rung workers'. `sweep-tasks.py --delete --running` clears the finished ones.
