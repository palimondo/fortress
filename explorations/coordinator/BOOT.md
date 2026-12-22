<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole only before a compaction or a clear (coordinator SKILL.md, "The boot"), and pushed. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 07:1x UTC on 2026-12-21** (08:1x his time, CET). Rewritten at his question "Anything else that needs persisting in case we run out of tokens?" (07:1x UTC). Every commit is pushed.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool; take every step of "The boot". Register: plain short sentences, no coined labels; read the clock before writing a time.

**The weekly limit: 96 % of all models used at about 06:5x UTC on 2026-12-21; it resets on Friday 2026-12-25 at 10:00 UTC (11:00 his time).** About 0.8M tokens written per percent. Run 4's rungs run on the rest at his word ("Let it run its course", 07:0x UTC); if the limit stops everything, nothing runs until the reset, and the trigger below resumes the run then.

## Model, the machine

- Model Opus 5.5 (`claude-opus-5-5`), effort `xhigh`.
- The VM restarted at 01:10:50 UTC on 2026-12-21; the disk came back whole. Next process stops about 14:10 UTC on 2026-12-21, and every 13 hours after.

## Running

- **Climb batch 42d, run 4 of climb batch 42, run `wf_89ba8236-a2d`, resumed at 02:00 UTC on 2026-12-21 with its skeptics held**, at his go of 01:4x UTC (his option 3: the rungs now, the skeptics after the reset). Script at `4287802c34`: the rungs' work in two lanes taken in the order asked (the Workflow tool ran eight agents at once at the first launch, against two in all 74 earlier batch runs), and `args.holdSkeptics`, which ends the run once every rung's worker has returned, before the first skeptic. Args of the resume: `{"base": "e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd", "baseBuild": "/home/user/fortress-base42d", "holdSkeptics": true}`.
- State at 07:1x UTC: C6, I2, D4, W4, Z4 and K3 returned; G3 and A3 in their last step (suites, stages, report); V, N and J not started. About 2.4M written since the resume.
- Each rung works in its worktree `/home/user/fortress-<slug>` on its branch `wip/rung-<slug>`, pushed to GitHub as it goes; at 01:2x UTC all eight branches were on GitHub at their heads.
- **If it stops before every worker returns** (a process stop): resume it with the args above. **When it returns `{held: true}`:** nothing until the reset.
- **At the reset:** the trigger `trig_016xsAd4nnzDq3ymqeARxtmF` fires at 10:00 UTC on 2026-12-25 and asks the session to resume the run WITHOUT `holdSkeptics`: `Workflow({scriptPath: "explorations/coordinator/climb-batch-workflow.js", resumeFromRunId: "wf_89ba8236-a2d", args: {"base": "e95e207f4ea1e6923dbc7c0d65a7affca9d1c1dd", "baseBuild": "/home/user/fortress-base42d"}})`. A finished worker's result is replayed from the journal; an unfinished one starts over on its branch, taking over what it left. Then arm check-ins 45 minutes apart (trigger creation is rate-limited: about ten at once); from the gather's start until the push, change nothing in the main tree.
- Check-ins: every 45 minutes from 02:46 UTC; the one at 07:16 UTC arms the next series. Their IDs, and the run's log of events: `<scratchpad>/batch42d/checkins.txt` (lost with the container; this note holds what is needed).
- **When run 4 lands:** `references/batch.md`, "The landing": the tasks swept, one line for each decision, the post-batch review; the record-landing workflow with `{batch: '42d', base: 'e95e207f4e', landing: <the commit stage's last commit>}`; one chat message and a push notification. **Then climb batch 42 is closed: there is no run 5** (his word of 07:1x UTC on 2026-12-22, below).

- **Probe of the checker's slowdown with the four small integer types**, an Opus Agent-tool worker launched at 06:41 UTC on 2026-12-22 at his ask ("Please launch a probe to investigate the checker slow down in detail"); estimate 0.5M to 1M, the coordinator's guess. Worktree `/home/user/fortress-checkerprobe`, branch `probe/checker-library-growth`, not pushed; its report `explorations/perf-probes/checker-library-growth/REPORT.md` comes to main by the coordinator, not during a gather. It feeds PLAN's line "The checker's growth with the library", for the next planning.
- **Four reviews of the compiled path's technical debt**, Opus Agent-tool workers launched at about 07:15 UTC on 2026-12-22 at his ask, reading only: the checker (`a020db550f78cf194`), the code generator (`a4fc41bc9deca3d45`), the run time and loader (`afe35e2ec668f21b5`), the phases and driver (`abd28149d28277cee`); estimate 0.5M each, the coordinator's guess. Reports: `explorations/reviews/architecture-debt-2026-12-22/`, each committed to main by its worker; owed after them: one INDEX line for the folder, and one ranked list out of the four for him. The checker probe's worker is `a8f0e20a05de5b0cf`.
- **Run 4 has ended held since 10:10 UTC on 2026-12-21:** all 11 workers landed. **His order of 07:1x UTC on 2026-12-22:** the probes run until the quota ends and pause; he applies his free weekly reset (it expires at 07:59 UTC on Friday); then the coordinator sends each paused worker on with SendMessage, and resumes run 4 without `holdSkeptics` at 4 lanes (`process-engineering/parallel-lanes-2026-12-22.md`: 4 for skeptics, 3 for rung workers until heavy commands are limited; before the resume check the disk, since the replay skips the script's check, and about 6 GB is needed). Then delete the Friday trigger. In a rehearsal all 11 workers replay byte for byte.

## Waiting on him

- No ask is put. His, in the review queue, none needed by run 4: 709 (rung P's four tests; default, they stay); 663 (decline the prelude's `<<` and `>>`, on P-69), 667 (decline `IntegerDomainError`), both needed only before the prelude's deletion rung; 690 (whether the algebraic layer as a whole waits; default, its design now); 692 (P-37's gate in his words; default, confirm). Held until his reading back ends: items 702 to 705. Deferred by him: 706. Waiting for his yes: the proposal that a go covers every run (drafts 183 to 187 on the page of skill drafts).
- **Owed: the skill-change report**, two lines: the page of `fortress-repo` changes at version 39, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P: change 324 folds the byte oracle's passage (`5bc1ee18c1`, `8e87919831`); change 328, a compile of an unchanged source writes nothing also where its jar was deleted (`fa56d29aee`, `23e5932c0f`).

## His rules, binding now (the skill does not hold them yet)

- A launch go covers the whole batch; between runs the coordinator changes the script on its own and stops a run only for a serious issue (10:45 UTC 12-19).
- **A batch's rungs are fixed when it is planned; it does not grow by further runs.** His words of about 07:2x UTC on 2026-12-22: "when I say pack it to the brim, it just means we do not design endless run. We design run packed with many rungs, but that number of rungs is fixed and not self-extending into next run and next run and next run. When we do the planning, whatever is the count of rungs, that is the contents of the batch." So climb batch 42 closes when run 4 lands; what comes next is decided with him by priority, perhaps one more batch around cleanup. What a run finds goes to the ledger and waits for the next planning (the coordinator's reading of his "not as an ever-growing self-feeding loop").
- **Before batches, the code's quality and architecture are reviewed** (his 07:1x UTC on 2026-12-22: "what I would rather spend time doing is, before batches, reviewing thoroughly the code quality for technical debt, and having better design for a well-rounded architecture within the parts that do the compiler path", cleaned of dictation). The benchmark system is designed with him after run 4, before any speed work.
- The workflow prompts do not restate the `fortress-repo` skill (10:34 UTC 12-19).
- Between runs, pause for him only on a question that bears on the next run and has no default; otherwise the default lands and he can revert it (09:50 UTC 12-20).
- A question that research can settle is not put to him: a worker settles it from the team's word, the papers and the record, a Fable read reviews it, and the default stands unless he stops it (10:0x UTC 12-20; `HELD.md`, its first line; its skill words wait for his yes).
- Principle candidates 4, 8 and 9 are held until the benchmark suite is designed, between batches (09:50 UTC 12-20).
- A conditional word of his on a running batch is put back to him as an ask before the coordinator acts on it (the coordinator's reading of his "Why did you stop the workflow?!?" of 01:0x UTC 12-21).
- Before the next compaction or clear, or after the reset: one skill-writer task with the points raised since its last task (the rules above, `HELD.md`'s lines of 12-19, 12-20 and 12-21).

## Other open work, after the reset

- The Workflow tool's concurrency: `coordinator` `references/delegating.md:102` ("at most two agents at once in each Workflow run") and `cloud-container` `references/machine.md:9` are false since run 4's first launch (eight at once, 22:33 UTC 12-20). The script sets its own lanes, one for each CPU, at his word of 10:2x UTC 12-21 ("make it match the number of cores"; eight too many, two too few): `args.lanes`, else 4 (`4287802c34`, then the commit of 10:3x UTC 12-21). For the skill writer right after the reset: those two lines, saying that the batch script runs one lane per CPU, with `HELD.md`'s line of 12-21. After run 4 lands, not before (the replay needs its briefs byte for byte): the brief line "two agents running at a time" in the script's section "The batch" (`climb-batch-workflow.js`, about line 1134).
- The coordinator's transcript of 2026-11-07 06:44 to 2026-12-06 23:28 UTC is in the backup's git history, not its tree: commit `077ca259a5` of `transcripts-blinded` (2026-12-06 23:29 UTC) holds it in `projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl.parts/000.jsonl` to `003.jsonl` (`git show 077ca259a5:<path>`). The live file restarted at 23:34 that day, and the next snapshot replaced the parts without the `until-…` copy that earlier restarts got: why, for the backup script, after the reset.
- The lines that call F-570 "the oracle's rule of work" (`CLIMB-BATCH-42.md:2449`, `:2479`, `:2861`; the script's `:239`, `:269`): to correct once run 4 has landed, since the script stays byte for byte until then.
- Probe trees `/home/user/fortress-sizeprobe` and `/home/user/fortress-wordprobe`: remove after a check that their branches are merged or dropped.

## The record, the machine, the pages

- Pages: skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 73); `fortress-repo` changes https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P (version 39); revival https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5; Arrays https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q.
- Worktrees: `fortress-transcripts-blinded` (backup, never remove), `fortress-base42d` (run 4's base build), run 4's rung worktrees, the two probe trees above.
- After any stop: the backup's last line, `git status`, `git log origin/main..main`, then resume what stopped.
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, its own Bash call; commit by named paths; the footer `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name. Workers commit `INDEX.md` too: check that a commit's diff of it holds only its own line.
