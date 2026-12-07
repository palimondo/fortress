<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show 3bfffdb5c:explorations/coordinator/BOOT.md`; the night of 2026-12-02's running log: `git show 79a2cd922:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 23:3x UTC on 2026-12-06** (00:3x his time, 2026-12-07). He is here, watching closely ("I'm now back and want to supervise you more closely"), and asked at 23:3x whether to compact. The session runs on Opus. The VM restarted at 23:12 UTC on 2026-12-06; commits intact, the backup's last line `push=ok` at 23:29, the trust flag set.

**Boot after the compaction:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot" as it stands: step 1 is `positions-facts.sh --boot`, each slice to the last (every FACTS entry by its opening, the 49 that POSITIONS cites whole; his rule of 2026-12-05, landed `c3e01466e`), then POSITIONS whole. Then the calibration check: he is not away.

## Running

- **The orientation's consolidation**, his go of about 23:1x UTC on 2026-12-06: "Go ahead with consolidation of orientation. I will not review it later, land it so that we can go for next batch climb with that shorter skill texts." For this run he waives his rule of 2026-11-30 (he sees each moved passage first). Workflow `wf_538b6118-838` (task `w08y9d1ej`), launched 23:17 UTC; args `{mode: 'consolidate', out: '/home/user/fortress/explorations/coordinator/orientation-2026-12-06/', stream: 'orientation-c1206', concepts: ['/home/user/fortress/explorations/coordinator/overnight-2026-12-04/evidence/CONCEPTS.md']}`. When it ends: install by `tools/orientation/README.md`, "Installing its result" (the skill writer installs the sections judged "install" into `references/revival-changes.md`, adds `sources-mapping.md` to `sources.md`, updates the core's line for the part and its description; then a cold read; then the writer's fixes; land on `main`; then the page worker for the changes page). Then tell him in one line, with the size against the 8K to 12K budget. Resume a killed run with the same script path, `resumeFromRunId` and the same args.
- **Item 616 (R-1098), the `Number` and `Boolean` prints: the ask is put, waiting on his answer.** Evidence: `reviews/export-rule-616-evidence-2026-12-06.md` (corrected, `72cec3d0a`), Fable 5.1's review `reviews/evidence/export-rule-616/fable-review-2026-12-07.md`, the probes `reviews/export-rule-616-probes-2026-12-07.md` (strike the six: every print runs compiled through `println(Any)`, walk unchanged on 57 tests; the exact check refuses nothing beyond the six over the prelude, the 14 components and 69 compiler-test components; the `pick` form is refused at compile time instead of dying). New rows R-1263 (`||` of a `String` and a 4- to 6-tuple, compiled), R-1264 (the export check misses an unexported overload). The ask's options: 1, strike the six, check unchanged; 2, strike plus one exact declaration per api promise (spec's three clauses revised, the checker's uncovered filter dropped); 3, strike plus the note's rule with a forwarder. The coordinator first recommended 2, then at his question whether Steele was wrong (01:0x UTC on 2026-12-07) withdrew it for 1: no evidence shows the 2012 cover wrong (it enforces Victor Luchangco's note, the team's later word), so 2 would override it, and 1 keeps it and builds nothing now; the default is 1; his leaning, not a decision, was the strike with no forwarder (held list, "Held in chat (2026-12-06)", 23:2x).
- An Agent-tool worker killed by the VM restart cannot resume; check the harness's notice of each before saying what ran.

## Climb batch 38: ready but for his go

- No go (his word of about 15:3x UTC on 2026-12-05: "No go for the batch ... yet"; "the record has to be brought up to date before the next batch goes"). The record is now up to date: the late record-landing runs of climb batches 36b, 37 and 37b landed on 2026-12-05 (about 7.0M in all; the skill now cites one closed row, R-417, as history, against 14), and the residue fixes after the cross-check (`c6a8b9fc6`, `5072ff49d`).
- The record `explorations/coordinator/CLIMB-BATCH-38.md`: planned `13cf5acb8`, reviewed by Fable (`52047b29d`), checked against the caught-up record and skill (`05e3d08bf`): 59 rows in three runs of 22, 25 and 12; rungs K, W, G, L (run 1), O, T, V, M (run 2), D, C, E (run 3); R-1258 in M, R-1259 in C; no fork waits for him. Cost: run 1 about 5.0M with the reserve, run 2 about 5.3M, run 3 about 3.7M; each landing 1.5M to 6M more.
- Before a launch: his go; the orientation installed (he wants the batch to run on the shorter skill); the disk freed (done at his yes of 23:4x UTC on 2026-12-06: the old scratch under `tmp/` deleted by named paths, 11 GiB free of the 10 GiB four rungs need; kept `tmp/review-38`, `probe-616`, `probes-1206`, `record-writer`); the manifest spliced (`gen38.py`, `check38.js --run 1 --write`); `git status --porcelain` empty.
- His question of 2026-12-05: the batch to run after a compaction (the coordinator's recommendation, taken by his "I will compact you").

## His asks, open, one at a time

1. Item 616, the export rule, after the evidence file and its Fable review (above).
2. REPORT.md section 5 (`overnight-2026-12-04/REPORT.md`) asks 6 (cut `P-N` pointers from 108 ledger rows), 8 (entry pointers to review-queue items) and 10 ("what it means for the work" required). Ask 3 is answered by his rule of 2026-11-30 and his waiver for this consolidation.
3. The specification cleanup's ask from the night of 2026-12-02: only the 223 row pointers, or every sentence that states a departure of walk or the compiled path (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).

## Owed by the coordinator

- The held FACTS items, as clarity chunks with their decision tests (he raised no objection when told): the integer group G1 (F-124, F-125, F-132, F-261, F-263, F-331, F-172; F-263's added sentence false: `tests/NativeHelperFloatMixedWalk.fss` asserts `RR64` `2.0^-2 = 0.25`), F-235 (its "the arrow memo is the team's" false), the one-phrase fixes (F-142 commit `d19ade2fb`, F-421 sources, F-255, R-1172, F-240's pointer to P-39), the 17 entries that name a skill, F-383's test citation (it names `TypecaseUndefinedArmWalk.test`, which asserts no `FailCalled`).
- R-1260 (an abbreviated array type as a static argument, refused by the checker): offer it to climb batch 38's record; the skill teaches its workaround until it is fixed (P-180).
- Before any rerun of the night's tools: `overnight-2026-12-04/evidence/make-args.py` (its root, three folders up) and `evidence/decision-test.js` (its absolute `briefs/` path).
- A headless review cannot set the JDK for walk (the Fable review of climb batch 38's record ran no program): an allow rule or a committed wrapper before the next such review.
- `writer.md`'s sentence that stops new positive rows needs his yes (the ledger pass's README). Some ledger `siblings:` cells hold bare numbers. The rewrite tool has no list of places to leave alone.

## What landed on 2026-12-05 and 2026-12-06

- The landing briefs took his two rules of 2026-12-04, at his yes (`f178729d7`); his clarification of 2026-12-05: a defect read in the code may land in FACTS, the point being a reproducer test.
- The boot reads every FACTS opening and the cited entries whole (`c3e01466e`, `9c3c9299e`; his rule).
- The page of `fortress-repo` changes restarted at his "1" (the old one frozen); the gate tools fixed (`72bb0f818`, `193be9b97`, `6b27ad02c`); the owed checks of climb batch 35b's review (`2d0c4ada7`, `7f19e9915`: R-744 the generic instance by P-26, the coordinator's default; R-1257; F-433); new rows R-1257 to R-1262; F-268 and F-417 rewritten from runs.
- The ledger and FACTS since 2026-11-29: open gaps 566 to 527 at climb batch 37's landings, 604 now (the split of 51 rows, and about 20 new defects from runs); FACTS 331 entries, about 434K characters.

## How to talk to him

- Short messages. One point at a time. He supervises closely: report each landing in a line, with its commits and the page.
- Before proposing a change to a workflow, have a worker read what it does, how it was trialled and its post-mortems. Before recommending a forwarder, a bridge or other new machinery, ask why the thing it serves exists.
- Read the clock before writing any time; the date too (a day passed unnoticed on 2026-12-06).

## The record, the machine, the pages

- Pages: the page of `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ("Worker skill changes 2", version 6, next item 237), source `explorations/coordinator/pages/fortress-repo-changes.html`; the frozen page https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 (version 41, items to 217, unread since his reading of 2026-11-22 and 2026-11-23). The page of skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 39, next item 132), source `explorations/coordinator/pages/skill-drafts.html`. The revival page https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5. Watched: both skill pages.
- Check-ins: none armed. Arm `send_later` check-ins 45 minutes apart for any long run.
- The main tree `/home/user/fortress` on `main`; worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it), `/home/user/fortress-skills-1204b` (the skill writer's branch `skills-2026-12-04b`, reset to `main` before each task). Disk 11 GiB free.
- After any restart: check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json`, then the backup's last line.
