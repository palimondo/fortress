<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show 619c1e1ea:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 23:3x UTC on 2026-12-01** (00:3x on 2026-12-02 his time). Nothing runs: no worker, no workflow, no check-in. Everything is pushed. The machine restarted at 23:20 UTC; the commits survived it, and the transcript backup pushed at 23:25. So the platform's next stop comes at about 12:20 UTC on 2026-12-02. The session runs on Opus. Boot by the `coordinator` skill's section "The boot", every step.

**Runs, from 23:3x UTC on 2026-12-01:** one Opus worker (Agent tool, background, xhigh), the map of the decisions of 2026-12-01 onto the post-mortem's adjustments, the orientation workflow's step-by-step diff, and the three replay tests; its report goes to `process-engineering/workflow-correction-map-2026-12-02.md`, which it commits and pushes. Estimate: about 500K tokens written. Its result is the input of step 3 below.

**The overnight work** (his words and points: HELD.md, the 23:4x item of 2026-12-01). He asked at 23:3x for a list of what the coordinator can do without him overnight; the coordinator gave nine items; he struck none and widened them: no review of his for the `R-N` rewrite or the row splits; the rewrite's output is a git diff that a worker reviews, on Sonnet. The coordinator's own, not his words: the diff on a local branch; Sonnet also decides the splits' repoints, with Opus checking the first 7 once. Running from 23:4x: the tools worker (split commands, `R-N` queries, the rewrite applied on the local branch `row-citations`; report `process-engineering/row-citations/REPORT.md`), and a planner writing the night's order and its briefs to `overnight-2026-12-02/PLAN.md` and `briefs/`. The coordinator launches the briefs as written, gate by gate, and sends no message overnight but a push notification at the end or on a hold. Estimate for the night: about 6M tokens written; the planner's plan gives the steps'. The mapping worker ended at about 00:0x UTC (`bed763c17`, `e41ed33a6`); two of its points go to him in the morning, one at a time: no landing, clarity or orientation stage runs on Sonnet and reads content, so his premise of 12-01 08:30 does not hold; and the landing as one run again is the coordinator's proposal, to be put to him. Its "correct first" drafts and a fix of the held list's times were added to the planner's plan. The planner ended at 00:1x (`cf57f7037`): `overnight-2026-12-02/PLAN.md`, steps S01 to S28, gates G0 to G5, about 11M tokens written. Launched at 00:2x: phase 0, S01 as two fan-out Workflow runs (`wf_3cc38936-123` find-a, `wf_71cf357c-814` find-b; resume by ID, never relaunch), and S02 to S07 and S09 as Agent workers; and an Opus reviewer of the tree-changing steps S11 to S28, which phase 1 waits on beside G0. At S11's launch, add to its message: the stale row labels in tests that `process-engineering/row-mentions-2026-12-02/tests.md` names in its findings 1, 2, 3 and 5 (comments only). The find (S01) agreed with the sample of 50 on 2 of its 7 rows with several defects; an Opus adjudicator found the sample right on 5 and the find on 2, mainly from the brief's definition, and corrected the brief (`4608c665b`). The corrected brief on Sonnet, tried on the sample's 50 rows, caught all 5 and marked about 10 more; S14's Opus split writers judge each marked row again, so the coordinator took Sonnet's high recall: the find runs again on all 650 rows into `tmp/overnight/find/` (runs `wf_38527239-24a`, `wf_0bcf6e49-732`; the first find kept in `find-v1/`). S05 (skills' row mentions, `a6189bd16`) asked three questions; the coordinator reads each as settled by his own rules, not asked: descriptions of a defect cut to a pointer, a silent one keeping one line (his rule of 11-30 on restating a row, and the orientation's redesign of 12-01); one principle in `tests-writing.md` in place of seven passages on unsettled values (his rule of 11-19, a principle, not a list of cases); the rows keep their workarounds and the skill copies none. Its other finds wait for the skill's catch-up: three passages of `interpreter.md` (:18, :29, :34) teach rows fixed since and are on no held list; `compiler.md:175` against R-1037's status. S05 amended a commit on the shared `main` after another had landed on it, then restored `main`; nothing was lost. Tell him in the morning, with the advice: no worker amends a commit on `main`. S08 (`19126f7b2`, `row-mentions-2026-12-02/spec.md`): how the specification came to cite rows, a draft pointer-direction rule that waits for his yes to its exact words, and three questions for the specification's cleanup, which waits on him anyway. The second find marked 157 several and 21 unsure; on the sample, 6 of the 7 and 6 of the 43. For the morning, one line: the curator's "Sonnet can do it" was tested on the find, and held only with a corrected brief and an Opus check behind it. Check-ins armed, 45 minutes apart: "Overnight check-in 1" to "9", from 00:35 to 06:35 UTC on 2026-12-02; the ninth writes the morning summary. He said at 23:4x: "continue autonomously. See you in the morning."

**His reading of the morning's messages is done** (23:3x): the points held in "Held in chat (2026-12-01)" are no longer held while he reads; they are the input of the review and the next steps below. None of them is a yes to the coordinator's proposals that they record as the coordinator's.

## What to do first

He wants the planning of the record's consolidation finished in a clean session. The session of this morning recapped it with him and ran into a wall-of-text spiral at about 380K of context.

1. Read `explorations/coordinator/record-consolidation-plan.md` whole. Its open questions 1 to 3 now hold his answers of this morning and, under question 3, "Where the recap stopped": what the session found and what comes next.
2. Read the held list's section "Held in chat (2026-12-01)" whole. Its newest lines are his rules for the next session: correct the existing workflows by a systematic analysis of why they fail, never design anew; stop asking for a go during the planning; one short message at a time.
3. The next step, by his rule: map today's decisions onto the 24 November post-mortem's 15 adjustments of the record tools (`postmortem-2026-11-24-record-regrowth/WORKFLOW-DIFF.md`, `ADJUSTMENTS.md`; 8 applied at `daf4ebafe`, 7 not, no trial run), and make the same step-by-step diff for the orientation workflow, which that post-mortem left out. A worker does it, reading the folder, not redoing it. Then the trial and the pilot, then the batch, then the same pieces at every landing. Open questions 4 and 5 of the plan wait.

## How to talk to him now

- Short messages. One point at a time. No closing ask for a go: he gives feedback on messages several turns old, so hold each point on the held list and reply in a line.
- Before proposing a change to a workflow, read what it does, how it was trialled and its post-mortems. He is tired of the same analysis done again and again.
- Never explain a month's trend by the last two days.

## Owed by the coordinator, small

- File row 746 (walk takes a `Maybe` as an `if` condition) in the review queue: F-239 calls it a default awaiting his review, and no item holds it. He is not asked now.
- Correct F-175, which states row 547's defect though row 547 is fixed (`ec01be9f5`), and row 82, whose claim contradicts its own notes and F-418.
- `test_record.py`'s `test_merge` fails before and after the change of 2026-11-30.

## Where the work stands

**The goal:** microGPT compiled to JVM bytecode and running fast. His decisions are in `explorations/coordinator/POSITIONS.md`.

**The road:** the compile command reads the interpreter's library under `FORTRESS_LIBRARY=one`, and each error that stops a compiled program against it is fixed as one task with its own test. No batch is planned; the record's consolidation comes first.

**Still unanswered from 2026-11-30's morning** (each already put to him): the order of the slice's work; moving the compiler tests' move and the prelude's deletion after microGPT compiles; his ruling on the native arrays (row 932) with no POSITIONS entry; whether a worker's bare atomic push is still refused.

## The machine

- The main tree `/home/user/fortress` on `main`. The transcript backup's worktree `/home/user/fortress-transcripts-blinded`, last pushed 05:30 UTC. About 11 GiB of disk free.
- After any restart: check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json`, then the backup's last line.
- Live pages and older owed work: the notes before this one (`git log -- explorations/coordinator/BOOT.md`).
