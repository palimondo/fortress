<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show b3c116ef3:explorations/coordinator/BOOT.md`; the night of 2026-12-02's running log: `git show 79a2cd922:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 01:5x UTC on 2026-12-07** (02:5x his time). He is here, supervising closely, and asked at 01:5x whether to compact or clear before the launch of climb batch 38. The session runs on Opus. The VM last started at 23:12 UTC on 2026-12-06; the backup's last line `push=ok`.

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot" as it stands: step 1 is `positions-facts.sh --boot`, each slice to the last (every FACTS opening, the entries that POSITIONS cites whole), then POSITIONS whole. Then the calibration check if he is not away.

## Running

- Nothing runs. **Climb batch 38's record was amended for item 616** (`809ced657` the ledger, `e65a41947` the record): rung D, 6 rows and 280 minutes, takes the strike first, then R-1098's call-site repair (one cover helper that the export check and the code generator share; no forwarder), R-1266 and R-1265 (new rows), then its dispatch; steps 1 to 3 land on their own if the dispatch overruns. Rung C takes R-1260; rung E the specification's export text. R-1098 is `NEGATIVE-VERIFIED`. A default of the amending worker, on his review list in the record: R-1266's fix narrows the 2012 cover on return types only (the cover drops a declaration only where the covering one's return type is a subtype of its own), from the specification text's return clause, which the note leaves standing. R-1263 and R-1264 are not taken. F-390 and F-396 reworded (`d5b4bdb2e`).

## Climb batch 38: ready but for his go

- His word of 2026-12-05: "the record has to be brought up to date before the next batch goes"; it is up to date (the late landings of 36b, 37 and 37b; the residue fixes `c6a8b9fc6`, `5072ff49d`; the orientation's consolidation `42a862782`, `c1b5926e0`; item 616, above).
- The record `explorations/coordinator/CLIMB-BATCH-38.md`: planned `13cf5acb8`, reviewed by Fable (`52047b29d`), checked against the caught-up record (`05e3d08bf`), amended for item 616 (running). Before the amendment: 59 rows in three runs of 22, 25 and 12; rungs K, W, G, L (run 1), O, T, V, M (run 2), D, C, E (run 3). Cost: run 1 about 5.0M with the reserve, run 2 about 5.3M, run 3 about 3.7M; each landing 1.5M to 6M more.
- Before the launch: his go; the manifest spliced (`explorations/compile-ladder/plan-38/manifest/gen38.py`, `check38.js --run 1 --write`); `git status --porcelain` empty. The disk: 11 GiB free of the 10 GiB four rungs need (the old `tmp/` scratch deleted at his yes of 23:4x UTC on 2026-12-06; kept `tmp/review-38`, `probe-616`, `probes-1206`, `record-writer`).
- Load `references/batch.md` before the splice and the launch.

## Decided in this session (2026-12-06 and 2026-12-07)

- **P-182** (`eb40d3bf3`): the one library's api loses `print`, `println` and `errorPrintln` at `Number` and `Boolean` (his words: "We will strike lines with a vengeance and righteous fury."); the export check keeps Steele's 2012 cover, which agrees with Victor Luchangco's note; R-1098's repair, the coordinator's proposal that he answered "OK", is that a compiled call names the api's wider declaration, whose header the component holds as its dispatch method; no forwarder. Review-queue item 616 answered (`5316d5a05`). Evidence: `reviews/export-rule-616-evidence-2026-12-06.md`, `reviews/evidence/export-rule-616/fable-review-2026-12-07.md`, `reviews/export-rule-616-probes-2026-12-07.md`, `reviews/export-rule-616-dispatch-way-2026-12-07.md`.
- **The orientation's consolidation landed** without his review, at his go: `revival-changes.md` 34,184 to 17,620 characters against the budget of 8K to 12K (the judge's size exception, `orientation-2026-12-06/judgement.md`); items 237 to 257 of the page of `fortress-repo` changes (version 7, `e4a3bc981`). The judgement's "Points for the next update" (B, H, A) and its flags F1 to F3 for the ledger pass wait.
- **The held list** cut from 39K to 18K characters (`9a6d8e580`), by the audit `process-engineering/held-audit-2026-12-07.md`: the 37 addressed lines removed. Its 22 partly-addressed lines could shrink to their open words; not done, since that rewrites lines that record his words.

## His asks, open, one at a time

1. REPORT.md section 5 (`overnight-2026-12-04/REPORT.md`) asks 6 (cut `P-N` pointers from 108 ledger rows), 8 (entry pointers to review-queue items) and 10 ("what it means for the work" required). Ask 3 is answered by his rule of 2026-11-30 and his waiver for the orientation's consolidation.
2. The specification cleanup's ask from the night of 2026-12-02: only the 223 row pointers, or every sentence that states a departure of walk or the compiled path (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).

## Owed by the coordinator

- The held FACTS items, as clarity chunks with their decision tests: the integer group G1 (F-124, F-125, F-132, F-261, F-263, F-331, F-172; F-263's added sentence false: `tests/NativeHelperFloatMixedWalk.fss` asserts `RR64` `2.0^-2 = 0.25`), F-235 (its "the arrow memo is the team's" false), the one-phrase fixes (F-142 commit `d19ade2fb`, F-421 sources, F-255, R-1172, F-240's pointer to P-39), the 17 entries that name a skill, F-383's test citation (it names `TypecaseUndefinedArmWalk.test`, which asserts no `FailCalled`).
- New rows from the 616 probes: R-1263 (`||` of a `String` and a tuple of 4 to 6 elements dies compiled: the api lacks what the component declares), R-1264 (the export check accepts an unexported overload of an exported trait member); neither is in climb batch 38 unless the amendment places it.
- Before any rerun of the night's tools: `overnight-2026-12-04/evidence/make-args.py` (its root, three folders up) and `evidence/decision-test.js` (its absolute `briefs/` path).
- A headless review cannot set the JDK for walk: an allow rule or a committed wrapper before the next such review.
- `writer.md`'s sentence that stops new positive rows needs his yes (the ledger pass's README). Some ledger `siblings:` cells hold bare numbers. The rewrite tool has no list of places to leave alone.
- The held list's rules for the skill writer (its sections of 2026-12-07 and earlier) go into the next writer task that has its own cold read.

## How to talk to him

- Short messages, one point at a time. He supervises closely: report each landing in a line, with its commits and the page.
- Before framing a fork or proposing machinery (a forwarder, a bridge, a new tool), find out why the thing exists, by its archaeology; a leftover is a cleanup, not a design question (his rebuke of 00:5x UTC on 2026-12-07, held list). Before proposing a change to a workflow, have a worker read what it does, how it was trialled and its post-mortems.
- State what a team member's code does separately from what he meant; say "by reading" for a reading, and give his own words where he wrote any.
- Read the clock before writing any time, and the date.

## The record, the machine, the pages

- Pages: the page of `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ("Worker skill changes 2", version 7, next item 258; no comment of his on it), source `explorations/coordinator/pages/fortress-repo-changes.html`; the frozen page https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 (version 41, items to 217, unread since his reading of 2026-11-22 and 2026-11-23). The page of skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 39, next item 132), source `explorations/coordinator/pages/skill-drafts.html`. The revival page https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5. Watched: both skill pages.
- Check-ins: none armed. Arm `send_later` check-ins 45 minutes apart for the batch.
- The main tree `/home/user/fortress` on `main`; worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it), `/home/user/fortress-skills-1204b` (the skill writer's branch `skills-2026-12-04b`, reset to `main` before each task). Disk 11 GiB free.
- After any restart: check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json`, then the backup's last line.
