<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show 97331e0d9:explorations/coordinator/BOOT.md`; the night of 2026-12-02's running log: `git show 79a2cd922:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 22:1x UTC on 2026-12-04** (23:1x his time). He is here. The session runs on Opus. The machine started at 21:17 UTC (a VM restart; commits intact, the backup re-run by hand, `push=ok` at 21:58). Compacted at about 21:5x; booted after it.

**Boot after the compaction:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot" as it stands: its step 1 is `positions-facts.sh --boot`, each slice to the last (every FACTS entry by its opening, the 49 that POSITIONS cites whole), by his rule of 13:0x UTC on 2026-12-05; then POSITIONS whole. The calibration check if he is not away.

## His go for tonight (HELD.md, "Held in chat (2026-12-03)", quoted here until the skills hold it)

- 23:2x: "Use Fable to judge the pilot results, and improve it by designing the best possible form for our project going forward. Do you have good enough goal definition to iterate on the record consolidation autonomously overnight? You should use up all of the token quota until the reset to improve the record and the landing process. Choose freely what needs fable and what opus. Can you do that?" He had 46% of the weekly quota left at 23:1x.
- 23:2x: "Don't forget that you can also remove unnecessary claims/entries from the records if they change nothing for the coordinator and workers."
- 23:2x: "After pilot, improve the whole facts record. Right?" The coordinator answered yes: every chunk of FACTS, each landing only if it passes the gates.
- Fable runs as Fable 5.1, `claude-fable-5-1`, as a Workflow agent or a headless session (the Agent tool cannot select it). Fable writes no record text: it judges and designs; Opus words its design into briefs and entries.

## Running

- His "1" at about 19:4x UTC on 2026-12-05: the record-landing workflow's late runs for climb batches 36b, 37 and 37b, one after another, oldest first; after the last, a check of climb batch 38's record against the updated record and skill. 36b's landed at 21:0x (`895766882`, `d83f01607`, `8a4a42aa1`, `67d5e2e7c`, revival page `d4285b4ac`; about 2.9M tokens; the changes page at version 3). 37's landed at 22:2x (`986923891`, `a81fe0dc4`, `ab40bfb7c`, `290d570f9`, revival page `4813f4c06`; about 3.0M; the changes page at version 4). 37b's landed at 22:4x (`bae70bede`, `ac9e59ede`, `2da854eff`, revival page `396c85467`; about 1.1M; its orientation admitted nothing; the changes page at version 5). The three late runs wrote about 7.0M in all. The skill now cites one closed row, R-417, as a past change, against 14 before. The check of climb batch 38's record against the caught-up record and skill landed (`05e3d08bf`): 59 rows in runs of 22, 25 and 12; R-1258 in rung M (run 2), R-1259 in rung C (run 3); compiled refusal tests take `XXX` names (F-383); `gen38.py` and `check38.js` give run 1 "problems: 0". Before a launch: his go; about 3 GiB of disk freed (7.24 GiB free); the manifest spliced (`gen38.py`, `check38.js --run 1 --write`). Nothing runs. Owed to the skill writer from 37b's admission: `compiler.md:147` (walk stops on an untyped tuple binder, maybe false by F-417; its "Give each binder a type" a workaround), which needs a run first; `tests-writing.md:45` lacks F-383's rule for asserting a library `fail` under walk. 36b's was launched 19:4x with args `{batch: '36b', base: '557de08c7d8ad1545b3a89a4169417c55df74e22', landing: 'c1e4e3085505fd88dbd7faf26002661ac19ac8c9', late: true}`. Next: 37's (`44f8a2e307789f27f4b82be850d6521a29d548be`, `5e0ff14a7a5089b5708c9e8327371f599d54a515`), then 37b's (`39d7718690aa330a46633730e5804a5f20e4cfd6`, `d56b64bcb0a84548ab18eaddc8b07f682c574eb1`). Estimate about 2M to 3M tokens written each, the coordinator's. Resume a killed run with the same script path, `resumeFromRunId` and the same args.
- Climb batch 38, no go (his word of about 15:3x UTC): its record is reviewed (Fable, `52047b29d`: about forty corrections in place, no row taken out, no question for him; it could run no program, since the permission check refused setting the JDK for walk). Cost: run 1 about 5.0M with the reserve, run 2 about 5.3M, run 3 about 3.7M, each landing 1.5M to 6M more. The planner's record `13cf5acb8` (three runs, eleven rungs, 57 rows); the owed checks `2d0c4ada7`, `7f19e9915`. Before a launch: the check against the caught-up record and skill; R-1258 and R-1259 offered to the record for a rung or the left-out list; the disk, 6.9 GiB free of the 10 GiB that four rungs need, since the auto mode refused deleting the main tree's old scratch under `tmp/` (gathers and gates of 37 and 37b and older probes, about 2.8 GiB): ask him to allow it.

For him on his return, one line each: the new page of `fortress-repo` changes (link above) and the drafts page's item 130 shown reverted; the decision taken by the coordinator, by P-26, that a call writing static arguments runs only the declarations those arguments instantiate (F-433; R-744 for walk's dotted call, R-1257 new for the compiled run time; R-1120 is the overview's text, the parser right; `process-engineering/owed-checks-35b-2026-12-05.md`); the `fortress-repo` fix `5c4a27063`, the last landed gate found by the commit that added its summary (item 222 of the new page); the gate tools fixed before climb batch 38 (`72bb0f818`, `193be9b97`, step 7's list); the permission to delete the old scratch under `tmp/`.

His asks, in order: (1) a fix for the page of `fortress-repo` changes; (2) to (5) REPORT.md section 5's asks 3, 6, 8, 10; (6) the specification cleanup's ask from the night of 2026-12-02 (below). Settled on 2026-12-05: the lean landing edits at his yes (`f178729d7`); his clarification that a defect read in the code may land in FACTS, the point being a reproducer test. The boot's openings-only read (`5e335f6f8`, the coordinator's proposal) reverted (`fff9c360b`) at his doubt of 11:0x UTC on 2026-12-05: it bent his own word of 2026-11-17, 06:14 UTC, that the positions be read with the facts they cite; the page of skill drafts' item 130 needs the reversal folded in at the next page update. R-442's note (`dde6ea931`) is the coordinator's default.

- Then propose a fix for the page of `fortress-repo` changes: at 790 KB no worker reads it whole before a publish; its version 42 (items 218 to 221, fold of 216) waits at the scratchpad's `pages/fortress-repo-changes.html`. The skill drafts page is at version 36 (items 126 to 129). Told him in one line.
- The rows filed by reading were run (`3b4d8cfef`; `process-engineering/rows-by-reading-run-2026-12-04.md`): 12 of 15 confirmed, R-1244 and R-1246 contested, R-1237 rewritten, new rows R-1254 to R-1256; FACTS' four stale sentences fixed (`cc6425f4c`). R-50 is left for the next pass (its compiled path now tried, by R-1246's runs).
- The two nights' and the row-citation run's working files are in `evidence/` folders (`07ef56f50`; `check-index.sh` lists 0 notes missing). Before any rerun, fix two of the night's scripts that the move broke: `overnight-2026-12-04/evidence/make-args.py` (its root, three folders up) and `evidence/decision-test.js` (its absolute `briefs/` path).
- Later, from the night's report: the held integer entries (G1: F-124, F-125, F-132, F-261, F-263, F-331, F-172) and F-235; REPORT.md section 5's asks 3, 6, 8, 10; the facts of the revival's own tools left in FACTS (F-234, F-404) under his rule of 21:3x.

## Check-ins

"Night 12-04 check-in 1" to "8", `send_later`, 45 minutes apart, at 00:12, 00:57, 01:42, 02:27, 03:12, 03:57, 04:42 and 05:27 UTC. Re-arm as they fire, up to the session's ten triggers, so that check-ins reach 10:00 UTC.

## For him in the morning, one at a time, short (still owed from the night of 2026-12-02)

1. The night's result: what landed, the decision scores, the spend.
2. **The one ask:** what the specification's cleanup removes: only the 223 row pointers, or every sentence that states a departure of walk or the compiled path (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).
3. **Decisions taken, one line each:** the repoint's scope read his "all the references ... in facts, etc." as the live texts only (past reports keep their citations); P-88's out-of-date ratio ("13 to 54 times"; F-157 measured 58 to 63) to drop, with the old and new words; widening `RETIRED` to close the positive rows; the threshold of 600 falls with his dropped cut to 600; the coordinator's other ten in `QUESTIONS.md`'s middle group.
4. **Corrections of his premises, one line each:** no landing, clarity or orientation stage ran on Sonnet and read content; his "Sonnet can do it" held on the find of 2026-12-02 only with a corrected brief and an Opus check behind it.
5. The pages when he chooses: the re-sort rules test https://claude.ai/artifact/E9KvMCqSCPW2no9ZdJ12cK; `fortress-repo` changes https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 (173 unread items, ten unanswered threads of his from 11-22 and 11-23); skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr.
5b. From the night of 2026-12-04, two readings for his word (L04w's report, `overnight-2026-12-04/evidence/reports/L04w-landing.md`): whether his rule of 2026-12-03 on removing claims that change nothing holds at every landing or only in the consolidation (the landing's branch applies it at every landing); and whether the admission may send the true version of a false passage to an area part without his seeing it first (LF1 reads his word of 2026-11-30, 21:3x, as covering only passages already in the orientation).
6. The night of 2026-12-02 spent about 14.5M tokens written, against the 6M told him; he has seen that.

## What landed on the night of 2026-12-02 (details: the note `79a2cd922`)

The `R-N` citation form and its tools (`3f67b6e21` to `1ba39d8f7`) and the rewrite (`cc54e4009`, 78K citations); 51 ledger rows split, one defect per row, new rows up to R-1236 (`38a6ea0d1`); small fixes (`b3b864c41`); both skills with his held rules of 2026-11-19 to 2026-12-01 (`9b01c52ca` to `bfbc8cf6a`); reports: the workflow-correction map, the rules test, the sorting map refresh, the row mentions, the positive rows, the five landing drafts (local branch `workflow-corrections-draft`, worktree `/home/user/fortress-workflow-drafts`, head `f211abe77`, every word in `process-engineering/workflow-correction-drafts-2026-12-02.md`).

## Decisions of 2026-12-05

- At 23:1x UTC, his word on the orientation's consolidation: "Go ahead with consolidation of orientation. I will not review it later, land it so that we can go for next batch climb with that shorter skill texts." So for this run his rule of 2026-11-30 (he sees each moved passage first) is waived by him: the consolidation's judged sections are installed by the skill writer with their cold read, with no page of moves for his reading. Running: Workflow `wf_538b6118-838` (task `w08y9d1ej`), out `explorations/coordinator/orientation-2026-12-06/`, stream `orientation-c1206`, concepts the night's `evidence/CONCEPTS.md`. Then the install by the README's "Installing its result", then the changes page.
- His word on the export rule (item 616): "I want to see the text of notes. And what are the other Rs that would need the same generator, before addressing with option 2. Sounds sketchy." Held: show him the team notes whole and R-834 and R-769.

- About 15:3x UTC: no go for climb batch 38 yet. His words: "No go for the batch ... yet. ... I'm now back and want to supervise you more closely." And: "the record has to be brought up to date before the next batch goes." He believes the skill's update was paused for more than the last batch ("at least 3 runs across 2 batches"); a scout checks which landings' after-steps are owed.

## Decisions taken in the morning of 2026-12-04

- 13:2x: his "OK" to option 1 of the ask on the landing workflow (land as tested; the README's "the briefs change only at the curator's yes" stays): landed on main (fast-forward to a30f08e8e, pushed; the stub check 0 problems). The coordinator's reading, not his word: the branch runs his removal rule of 2026-12-03 at every landing (REPORT.md, decision 2), which the ask named in its context; his short OK accepts the gist, so confirm decision 2 with him in one line.
- 13:3x: his "1" to the ask on his removal rule: it runs at every landing, as the landed branch and the skills (`coordinator` `references/record.md`) word it (REPORT.md, decision 2).
- 13:4x: his "2" to the ask on round 2: it runs with its tests cut to the 28 scenarios that quote a round-2 entry (about 11M Opus, up to 1.5M Fable). Runs and IDs: `overnight-2026-12-04/evidence/args/runs.json`. Per chunk when it is judged: its test (`make-args.py test <chunk> 6c2502b6a runs/round2/<chunk>/ --questions tests/<chunk>/questions.md --key tests/<chunk>/key.md`), its K (lines as at night, with R07's section 5), FJ where K says FABLE yes, then an applier (A-apply.md, Wait for more). The coordinator's proposal, not his word: put option 3 (drop the README clause) back to him after the first one or two live landings on the new chain, with how they went.

- 21:2x: his word on ask 4: "So ask 4 is better with the option 1 and that's what landed. So we are good, right?" The coordinator confirmed: the few words of whose a decision is stay beside a pointer in every entry, F-75, F-373 and F-374 included (REPORT.md, decision 4, option 1).

- 21:5x: his word on ask 7 (one ledger row per part, or per family, for parts that only the switch-over closes): "I don't really care… What's less work and what the risk is until they get deleted at a switchover?" ("risk" by his correction at 22:2x; the swipe keyboard wrote "Andreu" and "rush") The coordinator's answer, taken: the least work; R-908, R-442 and R-463 stay as they are, and no exception is written into the one-defect rule.

## Owed by the coordinator, small

- `writer.md`'s sentence that stops new positive rows needs his yes (the ledger pass's README).
- Some ledger `siblings:` cells still hold bare numbers; decide whether they take `R-N`.
- The rewrite tool has no list of places to leave alone: a second `--write` would undo the review.
- The skill writer's next task: his rule of 2026-12-03 on removing claims and entries that change nothing (`coordinator` `references/record.md`).

## How to talk to him

- Short messages. One point at a time. No closing ask for a go: he gives feedback on messages several turns old, so hold each point on the held list and reply in a line.
- Before proposing a change to a workflow, have a worker read what it does, how it was trialled and its post-mortems.
- Never explain a month's trend by the last two days.

## The record, the machine, the pages

- Pages: the page of `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ("Worker skill changes 2", version 6, next item 237; unread items of the frozen page folded in where a change touched them), source `explorations/coordinator/pages/fortress-repo-changes.html`; it replaced at his "1" of 11:2x UTC on 2026-12-05 the frozen page https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 (version 41, items to 217, unread since his reading of 2026-11-22 and 2026-11-23). The page of skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 39, next item 132; item 130 folds the reversal and the openings boot `c3e01466e`, item 131 the full boot), source `explorations/coordinator/pages/skill-drafts.html`. Watched: both (the consolidation pilot's watch dropped for the slot).

- The main tree `/home/user/fortress` on `main`; worktrees: `/home/user/fortress-transcripts-blinded` (the backup), `/home/user/fortress-workflow-drafts`. About 10 GiB of disk free.
- After any restart: check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json`, then the backup's last line.
