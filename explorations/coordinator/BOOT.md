<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 22:3x UTC on 2026-12-08** (23:3x his time). The session runs on Opus. He is at the phone, about to clear this session. The weekly quota is at 93% (Fable 19%). His plan (22:2x UTC): after the clear, the new session launches climb batch 39 at his go; he takes the free weekly reset a few moments after the launch begins, so that the last 7% is not wasted.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot".

**Write this note and the held list in the register:** short sentences, active voice, a person or a named thing as the subject. No Claudisms: no clause that makes a thing the subject of an abstract verb, such as "whose report the record keeps". He bans that register (21:12 UTC).

## Next: climb batch 39's launch

- **Ready.** The record `explorations/coordinator/CLIMB-BATCH-39.md` has four runs, each on the tree that the run before it lands:
  - run 1 (39): G, P, L, K, on the base `690f0eaa69`, the base build `/home/user/fortress-base39`;
  - run 2 (39b): S, N, W, B;
  - run 3 (39c): D, O, T, V;
  - run 4 (39d): E, C, H, A.
- The target is his go of 19:33 UTC: R-1169, R-643, R-1170; R-1054, R-1234, R-1171; R-1173. Beside it: C5's rows (his word, 19:5x UTC) and PLAN's list "Into climb batch 39, beside its target" (his word, 07:49 UTC: "they go in the next batch alongside our drive towards running microGPT").
- The Fable 5.1 review checked the record twice (`climb-batch-39-review.md`, `db1717be69` and `14c0dfacd1`): about 32 corrections in place, no question, nothing that stops the launch.
- Run 1's block is spliced into `climb-batch-workflow.js`. `check39.js --run 1` gives 0 problems. `workflow-scenarios.js` gives 0 problems (21:3x UTC).
- Fork K1 (R-1339) is review-queue item 648, at its default.
- Run 1's rung stage takes about 6 h 20 min; the whole run about 9 to 11 hours (the Fable review's section 2).
- **The launch waits for his reset and his go.** Before the launch, load `references/batch.md` and the manual's "Before the launch", and name the check-in file `<scratchpad>/batch39/checkins.txt` here. Arm check-ins 45 minutes apart.
- Workers write report files with a Bash heredoc, by his decision of 20:55 UTC: "We should tell workers to write the report using bash and avoid the write tool's limitations." The batch script already does so.

## Before the launch

- **The Fable C5 is in the microGPT walk check** (`fdf26a6c05`), treated as C4 and the APL program: `mg-run.sh` exits 1 unless all three pass; the batch script needs three passes. The scenario checker and `check39.js --run 1` give 0 problems (the coordinator checked the scenarios again). Report `explorations/run-c5/fable/check-in-place-2026-12-08.md`.
- **The Fable worker revived (23:0x UTC) at his word:** "Can't that Fable 5.2 deliver me a miracle and make it both small and run fast?" It makes attention do exactly C4's work in the shortest form it finds, cuts its quick check to C4's shape (two passes, 7 checks), and times the three; branch `c5-fable-fast-2026-12-08` in `/home/user/fortress-c5f`; report `explorations/run-c5/fable/fast-2026-12-08.md`. When it ends: merge, then settle P-30's minute with him if the three still exceed it.
- **Ask open (put at 22:5x UTC): P-30's minute.** The three at once take about 110 s; the pair alone 53 s; the Fable check alone 96 s (it runs six steps and 14 checks, and its heads as rows cost 4 times the attention work). Options: restate the minute; shorten the Fable check to C4's shape (two passes, 7 checks; recommended); more threads for it; run it after the pair. P-30 and P-29 still say "two programs": change them with his answer, by `record.py`.
- **The skills' sentences on the model programs:** the writer's `e1bdcd9647` on branch `skills-2026-12-08` (not merged) names three in `fortress-repo`'s glossary and `interpreter.md`, and changes the coordinator's `SKILL.md`, "The curator's role and decisions": "touches microGPT: a line of its three programs". That sentence waits for his yes to its exact words (asked at 23:0x UTC). Its cold read flagged 10 points; the fix task is written, with the coordinator's decision that C5's `lib/` is its vocabulary, as `FlatArrays.fss` is C4's, not model lines: `/home/user/fortress-skills-1207/tmp/skill-writer/c5-model-program-flags-2026-12-08.md`. Run it with `skill-writer.sh resume` (session `f323b63f-2427-4cb4-801e-1ae427a941fa`, or `new` after an hour) after the Fable worker's branch merges, then merge, push, and the pages.

## Probes for climb batch 40, at his ask (22:4x UTC): "probes that do heavy work, like prototyping something that's on the path to [micro]GPT, so that we can brief the next batch about how to tear down another wall."

- **Probe A, the walls behind climb batch 39:** an Opus Agent-tool worker, xhigh, on `compile-ladder/plan-40/probes/rehearsal/brief.md`, in `/home/user/fortress-rehearsal40`. It hacks past batch 39's walls in a scratch tree and runs the Fable C5 and C4 compiled on the one library, recording each wall behind them.
- **Probe B, R-1172, the loaders:** an Opus Agent-tool worker, xhigh, on `compile-ladder/plan-40/probes/loaders/brief.md`, in `/home/user/fortress-loaders40`. It prototypes the fix test-first and measures the count and the distance.
- Both build in their own worktrees, one build at a time, beside the batch. If the clear kills one, relaunch it from its brief, telling it of its worktree's leftovers. Their reports feed climb batch 40's planner.

## Beside the batch, to use the last 7% before his reset

At his word (22:3x UTC), tasks 1 and 2 run now, before the clear: an Opus Agent-tool worker on R-834's split, and a Sonnet Agent-tool worker on the draft rows. Task 2 ended (`8def37eda6`): R-24 rewritten with the run, R-1346 and R-1347 filed. Task 3 runs now (the writer, above). If the clear kills one, relaunch it from this list. None of these builds or runs a suite, so none slows the batch.
1. **R-834's split: done** (`40efafc929`): its method half is R-1348, `CONTESTED`; F-63 and F-294 cite it; PLAN names both (`af0ec6f5f8`).
2. **The Fable C5's three draft rows** (`explorations/run-c5/fable/REPORT.md`, section 8): a Sonnet worker reruns each reproducer under walk on the base build with a private caches folder, and files each row that still shows its gap, through `ledger.py`.
3. **The skill sentences that name the microGPT programs** (from the C5 check worker's report): the skill writer changes them to name all three; a cold read; land.

## Next with him

- **C5.** Two drafts, both merged:
  - Opus, three variants: `explorations/run-c5/REPORT.md`. Its rows R-1339 to R-1343 went into the batch where they fit.
  - Fable 5.2: `explorations/run-c5/fable/REPORT.md`. Model 2,969 characters of code (C4 4,368). Heads as rows cost 4 times the attention work at batch 1. `signum` departs from P-87 by choice. Six questions for him, section 12; the first is whether heads stay rows. Three draft rows, section 8: rerun each on the tree, then file it.
  - The array discussion's state: `explorations/coordinator/array-discussion-2026-12-08.md`.
- **The batch fallback removed (`346449d185`, report `181c45215e`), at his word of 21:4x UTC:** "We haven't launched the batch yet. We are just planning it, so fix it now." The worker's result carries no full texts; every stage reads `REPORT.md` and `record.md` from the branch; a rung whose branch lacks one is run again as a worker that returned nothing, and after 3 attempts the run stops (launch again with the same args, not a resume). `workflow-scenarios.js`: problems 0 (checked again by the coordinator); `check39.js --run 1`: problems 0.
- **The page of the Fable C5 in the walk-through's three notations, at his ask (21:4x UTC):** https://claude.ai/artifact/RTaXCs2TaRvQx4okBoei7q (`fc45a9ec97`; source `explorations/run-c5/fable/page/`); its check passed 17 of 17 at 390 px.
- **His page reading.** Skill drafts: his word at 21:29 UTC on item 148 alone, "For just this point, it's okay. It can leave the review page." Item 148 goes at the next update; the items above it stay. He paused his reading at 104.

## Owed by the coordinator

- Publish both pages with the time fix in their sources (20:55 UTC for 21:0x UTC, items 148 and 268), at the next page update.
- The landing task pilot (register): "rewrite the sentence when a fact enters it" in the record-landing workflow's skill task, then his word.
- His held rule for the writer's principles (`explorations/reviews/skills-writing-principles.md`): concise and precise.
- The boot's check of a worker after a stop covers no headless session; the skill says how to resume one.
- Older: the held FACTS clarity items; C78 for `cloud-container`'s `machine.md`; the overnight tools' path fixes; `writer.md`'s sentence on positive rows needs his yes; R-596's fix edits team lines, a point to report.

## His asks, open (older)

1. `overnight-2026-12-04/REPORT.md` section 5, asks 6, 8 and 10.
2. The specification cleanup's ask of 2026-12-02 (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).

## How to talk to him

- Short messages, one point at a time.
- Quote him only in his own words. Mark the coordinator's reading as the coordinator's.
- While he reads a page, answer each comment on its thread; keep chat to a line.
- A landed default goes to him as what landed, never as an open question. Apply the team's text, the library, the design's intent and plain sense before calling anything open.
- Find out why a thing exists before framing a fork, a proposal or a brief. Read PLAN's whole step before a planner's brief.
- Read the clock before writing any time.

## The record, the machine, the pages

- The page of skill drafts: https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr, version 62, next item 149; source `explorations/coordinator/pages/skill-drafts.html`.
- The page of `fortress-repo` changes: https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P, version 15, next item 269; source `explorations/coordinator/pages/fortress-repo-changes.html`.
- The frozen page: https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3, version 42.
- The revival page: https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5, version 51.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base39` (climb batch 39's base build; nobody compiles there); `/home/user/fortress-skills-1207` (the skill writer's, branch `skills-2026-12-08`; reset it to `main` before each task; writer session `4ec4cbea-2de5-49cb-afe6-192e2f70c91c`); `/home/user/fortress-c5f` and `/home/user/fortress-owed` (the day's workers', removable).
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call.
- The machine's last start: 18:20:15 UTC (a VM restart). The next process stop near 07:2x UTC on 2026-12-09. No check-in armed.
- After any restart: the backup's last line (`.backup.log`), and resume any run that the harness's notice says stopped.
