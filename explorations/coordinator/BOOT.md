<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 07:58 UTC on 2026-12-22** (08:58 his time, CET). Every commit is pushed. **His order since then (about 08:0x UTC): he compacts now, which uses up the last percent of the quota; he applies the weekly reset and writes "reset done"; run 4 is resumed and lands in this session; he clears after that, before the next batch is planned ("We close the batch run in this session").** A compaction keeps the session, so run 4's resume works after it. Rewrite this note again before his clear.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot". Register: plain short sentences, no coined labels; read the clock before writing a time. **He is watching how the coordinator spends its context:** the new rule at the head of "The standing goal" (`1ada823110`, `9f5e11c06b`) binds from the first turn: answer him at once from what you know, and before any longer research send a copy of yourself (the Agent tool, `subagent_type: "fork"`) and take its answer. He wants to try exactly this after the compaction.

## The quota

- He was at 99 % of the weekly limit at 07:5x UTC. He has one free weekly reset. It must be used by 07:59 UTC on Friday 2026-12-25, it clears Fable's usage too, and it leaves the normal reset at Friday 10:00 UTC (11:00 his time) as it is. So it is worth only the time left after it: the sooner the better. The separate Fable reset lasts until 9 March: keep it.
- Usage counts half until 00:00 UTC on 2027-01-04 (the holiday offer). He wants the quota used well until Friday. The four cores limit the work, not the tokens.
- If the quota ran out, only a message of his wakes the session.

## Model, the machine

- Model Opus 5.6 (`claude-opus-5-6`) since 06:20 UTC on 2026-12-22. The VM started at 06:20:50 UTC that day, the disk whole. Next process stop about 19:20 UTC, then every 13 hours.
- Disk: 9.9 GB free at 07:54 UTC. The coordinator deleted about 4 GB of compiled output of landed gates from the main tree's `tmp/` and promised him to delete nothing more while run 4 is unfinished without asking him.

## In flight

- **Run 4 of climb batch 42 (climb batch 42d), the Workflow run `wf_89ba8236-a2d`: held, not running, unless he wrote "reset done" and it was resumed before the clear.** Look first at its folder, `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/wf_89ba8236-a2d/`, and at `<scratchpad>/batch42d/checkins.txt`: a journal that changed after 08:00 UTC on 2026-12-22 means that it runs. All 11 rung workers have landed, their branches `wip/rung-<slug>` are on GitHub at their heads and their worktrees `/home/user/fortress-<slug>` are clean (checked at 06:41 UTC). Left: eleven skeptics, the gather, the gate beside the review, the commit; about 5M to 8M tokens and 6 to 10 hours, both the coordinator's estimates from run 3.
- **To resume it, after he says that the reset is done:** `Workflow({scriptPath: "explorations/coordinator/climb-batch-workflow.js", resumeFromRunId: "wf_89ba8236-a2d", args: {"base": "e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd", "baseBuild": "/home/user/fortress-base42d"}})`, without `holdSkeptics`. The script's default is 4 lanes, his number ("OK, so 4 it is"). The script stays byte for byte as it is until run 4 has landed. In a rehearsal all 11 workers' prompts equal the transcripts' and replay.
  - Before: check the disk, since the replay skips the script's own check; run 3 used about 6 GB from its first skeptic to its gate.
  - In the first minute after: read the journal's new `started` lines. They must be `skeptic:` labels. A `rung:` label means that the replay missed: stop the run at once, and tell him.
  - Then delete the Friday trigger `trig_016xsAd4nnzDq3ymqeARxtmF` (it fires at 10:00 UTC on 2026-12-25 and asks for the same resume), and arm check-ins 45 minutes apart (about ten at once at most). From the gather's start until the push, change nothing in the main tree.
  - **A clear may stand in the way.** The tool resumes a run only in the same session. After seven of the eight clears since 7 December the transcript showed a new session ID; before each next clear it showed `fe616d40` again, by the coordinator's reading since a process restart. A run that is already running goes on through a clear (`cloud-container`, its stops part). If the resume is refused after the clear, launch nothing anew: try it again after the next process restart, or have a worker find whether the run's folder and `workflows/wf_89ba8236-a2d.json`, copied into the new session's folder, make it resumable.
- **The probe of the checker's slowdown**, an Opus Agent-tool worker (`a8f0e20a05de5b0cf`), launched at 06:41 UTC at his ask. Worktree `/home/user/fortress-checkerprobe`, branch `probe/checker-library-growth`, not pushed; its report there, `explorations/perf-probes/checker-library-growth/REPORT.md`, comes to main by the coordinator, not during a gather. It was asked too to count how often each expression is checked (`checker.md`, finding 2). Its result goes to him, and feeds PLAN's line "The checker's growth with the library".
- **The record's corrections from the four reviews**, an Opus Agent-tool worker (`a4d32f7c756119021`), launched at 07:4x UTC: new ledger rows, F-57, R-1576, R-852 and the facts handed over; it commits to main itself.
- A worker that the limit stopped goes on by SendMessage to its ID. If the clear lost the handle, its branch and its commits show what it left.

## Done today, not yet talked through with him

- **The reviews of the compiled path's technical debt**, at his ask: `explorations/reviews/architecture-debt-2026-12-22/`, four reviews and the merged list `RANKED.md` (`2362245a6e`; https://github.com/palimondo/fortress/blob/main/explorations/reviews/architecture-debt-2026-12-22/RANKED.md). He has the top four items and the size of the proposal: a fixed batch of 18 rungs, or a core of 13. Nothing is planned from it. Its three questions for him, none needed before the next planning: which batch; whether a native binding keeps a tree node of its own, which moves P-58's rewrite out of the parser (default yes); whether an array length known only at run time is part of its class (P-85; default as today, the alternative probed before rung L4a).
- **Eight agents at once against two:** `process-engineering/parallel-lanes-2026-12-22.md` (`70ca26b27f`): 4 lanes for skeptics, 3 for rung workers until the heavy commands are limited to two at a time (a lock in three tools, not built).
- **The gap ledger does not converge:** since 13 October 899 rows opened and 630 closed, the open gaps from 408 to 665; told to him.

## What comes next, in order

1. Run 4 lands: `references/batch.md`, "The landing": one line for each decision, the post-batch review, the record-landing workflow with `{batch: '42d', base: 'e95e207f4e', landing: <the commit stage's last commit>}`, one chat message and a push notification. A worker or a copy reads the reports, not the coordinator. PLAN's "Next." then opens in the form that the batch record's "After the landing" gives. **Then climb batch 42 is closed. There is no run 5** (P-207).
2. The benchmark system is designed with him, before any speed work; candidates 4, 8 and 9 and `HELD.md`'s line of 09:50 on 12-20 are its input. He does not let it grow ad hoc by workers.
3. The next batch is planned with him by priority, as a fixed list for his go: `RANKED.md`, the checker probe's fix and PLAN's list for the next planning. He said "maybe we will squeeze one more climb batch organized around cleanup".
4. Beside these, reading work that may start once the quota is back: the representation design brought in line with every number type that the specification names (P-196; `reviews/specified-types-inventory-2026-12-17.md`); the designs of strings by code points and of `covariant`. The coordinator told him these would start after the reset; he did not object, and has since turned to the technical debt.
5. Last: the coordinator skill made lighter for Opus 5.6 (`HELD.md`, the line of 06:51 on 11-02 with his words of 12-19).

## Waiting on him

- "Reset done", then run 4.
- Whether to build the script that counts the coordinator's own reading and, every ten messages of his, asks for a self-check by a copy of the coordinator (`reviews/coordinator-fork-join-2026-12-19.md`, `reviews/self-check-readers-2026-12-19.md`). His "LGTM" was to the rule only.
- In the review queue, none needed by run 4: 709 (rung P's four tests; default, they stay), 663 and 667 (two declines, needed only before the prelude's deletion), 690 (the algebraic layer's time), 692 (P-37's gate in his words). Held until his reading back ends: 702 to 705. Deferred by him: 706. Waiting for his yes: that a go covers every run (drafts 183 to 187 on the page of skill drafts).
- **Owed: the skill-change report**, two lines: the page of `fortress-repo` changes at version 39: change 324 folds the byte oracle's passage (`5bc1ee18c1`, `8e87919831`); change 328, a compile of an unchanged source writes nothing also where its jar was deleted (`fa56d29aee`, `23e5932c0f`).

## His rules, binding now (the skill does not hold them yet)

- A launch go covers the whole batch; between runs the coordinator changes the script on its own and stops a run only for a serious issue (10:45 UTC 12-19).
- **A batch's rungs are fixed when it is planned, and it does not grow by further runs** (P-207; his words of 07:2x UTC 12-22: "that number of rungs is fixed and not self-extending into next run and next run and next run"). What a run finds goes to the ledger and waits for the next planning (the coordinator's reading).
- Before batches, the code's quality and architecture are reviewed ("what I would rather spend time doing is, before batches, reviewing thoroughly the code quality", 07:1x UTC 12-22).
- The workflow prompts do not restate the `fortress-repo` skill (10:34 UTC 12-19).
- Between runs, pause for him only on a question that bears on the next run and has no default (09:50 UTC 12-20).
- A question that research can settle is not put to him: a worker settles it from the team's word, the papers and the record, a Fable read reviews it, and the default stands unless he stops it (10:0x UTC 12-20; its skill words wait for his yes).
- A conditional word of his on a running batch is put back to him as an ask before the coordinator acts on it (the coordinator's reading of his "Why did you stop the workflow?!?" of 01:0x UTC 12-21).
- For the skill writer, one task after the reset: these rules, `HELD.md`'s lines since 12-19, and the two false lines on "two agents at once" (`coordinator` `references/delegating.md:102`, `cloud-container` `references/machine.md:9`).

## Other open work

- After run 4 lands, not before: the brief line "two agents running at a time" in the script (about line 1134), and the lines that call F-570 "the oracle's rule of work" (`CLIMB-BATCH-42.md:2449`, `:2479`, `:2861`; the script's `:239`, `:269`).
- The coordinator's transcript of 2026-11-07 to 2026-12-06 is in the backup's git history only: commit `077ca259a5` of `transcripts-blinded`, `projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl.parts/000.jsonl` to `003.jsonl`. Why the backup kept no `until-…` copy: open.
- Probe trees `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe` hold uncommitted files; their patches are in `compile-ladder/plan-43/probes/`. Remove them only after a check, and with his word while run 4 is unfinished.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 73; today's rule is not on it, at his "skip ceremony"); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 39); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q.
- Worktrees: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42d` (run 4's base build), run 4's eleven rung worktrees, `fortress-checkerprobe`, the two probe trees above.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, then resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name.
