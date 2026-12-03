<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one, with the night's running log: `git show 79a2cd922:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 23:2x UTC on 2026-12-03** (00:2x on 12-04 his time). The VM restarted at 23:14 UTC; the backup ran by hand, `push=ok` at 23:19. The next process stop comes at about 12:15 UTC on 12-04; his weekly reset at 10:00 UTC (46% of his budget left, his word at 23:1x). At 23:1x he asked whether the pilot taught how to make the consolidation good for the project, and whether it can run on the whole of FACTS. Running: one Opus worker (xhigh) that corrects the existing consolidation tool for the re-sort and prepares a pilot chunk with the test of decisions (report `process-engineering/resort-pilot-prep-2026-12-03.md`); estimate about 1M tokens written. Then: the pilot run and the test; the rest of FACTS only on his go. The coordinator reloaded `coordinator`; reload `fortress-repo` before briefing work on the tree. **His go at 23:2x** (HELD.md, 2026-12-03): iterate on the consolidation autonomously until the reset, Fable 5.1 judging the pilot and designing the form, the quota spent on the record and the landing process. Running from 23:2x: the pilot's preparation (above) and a planner writing `overnight-2026-12-04/GOAL.md`, `PLAN.md` and `briefs/`. Check-ins armed, "Night 12-04 check-in 1" to "8", from 00:12 to 05:27 UTC, 45 minutes apart; re-arm as they fire. Stop new launches in time to leave nothing half-applied before 10:00 UTC.

He went to sleep at 23:4x UTC on 2026-12-01 with "continue autonomously. See you in the morning." His points of that evening: HELD.md, the 23:4x item of 2026-12-01 (delegate planning, review and verification to workers; the rewrite and the splits need no review of his; the rewrite's diff reviewed by a worker, on Sonnet).

## What landed overnight (plan: `overnight-2026-12-02/PLAN.md`; its questions: `overnight-2026-12-02/QUESTIONS.md`)

- **The `R-N` citation form.** Tools and tests (`3f67b6e21`, `35f5cd47b`, `1ba39d8f7`; report `process-engineering/row-citations/REPORT.md`): `R-307`, `R-307+` (who cites a row), whole-number matching for `F-`, `P-`, `R-`, `ledger.py split` and `record.py split`, `test_merge` fixed. The rewrite of every live row citation landed at `cc54e4009`: 78,377 citations now `R-N`, 11,844 put back (data files, quotes, other lists' rows); review in `process-engineering/row-citations/review/REVIEW.md`; a second reading found 3 of 100 wrong at first, all repaired, then 0 of 200. The specification's 223 and the history files keep the old form. The last sweep (`ac4e608ff`) finished 15 half-rewritten lists in live texts.
- **Ledger rows split, one defect per row.** A Sonnet find over all 650 open rows (its brief corrected after an Opus adjudicator found it missed 5 of 7 known cases); Opus split writers on 178 marked rows; an Opus check of the first seven held 6 of 7 (`row-splits-2026-12-02/CHECK.md`) and of the other 67 rejected 20; 51 rows split, new rows up to R-1236 (head `38a6ea0d1`); repoints of the live texts by Sonnet, checked. Lists: `row-splits-2026-12-02/evidence/applied-first7.md`, `applied-rest.md`.
- **Small fixes** (`b3b864c41`): F-175 and F-76 no longer state fixed R-547's defect; R-82 rewritten; R-746 filed as review-queue item 631; the held list's and the plan's times of 2026-12-01 corrected from the transcript; four tests' stale row labels (comments only).
- **The skills** (`9b01c52ca` to `bfbc8cf6a`): his held rules of 2026-11-19 to 2026-12-01 (Fable workers on Fable 5.1; a script names its model; workers commit their own reports; correct a tool before redesigning it; delegate planning and verification; small judgements on Sonnet; cold-read flags met by a principle) and the `R-N` form, after two cold reads (15 and 16 flags, fixed). Pages republished: `fortress-repo` changes https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 (version 40, items 203 to 214 new; 173 items unread since change 41), skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (version 34, items 96 to 108).
- **Reports, no tree change:** the workflow-correction map (`process-engineering/workflow-correction-map-2026-12-02.md`); the re-sort rules tested on 41 entries, with a page https://claude.ai/artifact/E9KvMCqSCPW2no9ZdJ12cK (`resort-rule-test-2026-12-02/REPORT.md`); the sorting map refreshed (`sorting-map-2026-12-02/MAP.md`); the row mentions in skills, tests and the specification (`process-engineering/row-mentions-2026-12-02/`); the 117 positive rows (`process-engineering/positive-rows-2026-12-02.md`); five workflow-correction drafts, the coordinator's proposal, on the local branch `workflow-corrections-draft` (worktree `/home/user/fortress-workflow-drafts`, head `f211abe77`, not pushed; every word in `process-engineering/workflow-correction-drafts-2026-12-02.md`), checked 5 of 5.
- **Spend:** about 14.5M tokens written in all (Agent-tool workers 6.8M, workflow agents 7.1M, the headless skill writer 0.2M, this session 0.45M), against the 6M told him at 23:3x; the planner re-estimated 11M to 12M at 00:1x and 00:5x as the counts grew (178 rows marked, 90K citations).

## For him in the morning, one at a time, short

1. The night in a few lines (above), with the spend and why it doubled.
2. **The one ask:** what the specification's cleanup removes, only the 223 row pointers or every sentence that states a departure of walk or the compiled path (`QUESTIONS.md`, "For him"; default option 2).
3. **Decisions taken, one line each:** the repoint's scope reads his "all the references ... in facts, etc." as the live texts only (past reports keep their citations as they stood; reversible); P-88's out-of-date ratio ("13 to 54 times", F-157 measured 58 to 63) to drop, with the old and new words; widening `RETIRED` to close the positive rows (a reading of P-133's seven words); the threshold of 600 falls with his dropped cut to 600; the coordinator's other ten of `QUESTIONS.md`'s middle group.
4. **Corrections of his premises, one line each:** no landing, clarity or orientation stage runs on Sonnet and reads content today; his "Sonnet can do it" held on tonight's find only with a corrected brief and an Opus check behind it.
5. The pages to read when he chooses: the re-sort rules test, and the two skill pages (the `fortress-repo` page has 173 unread items and ten threads of his from 11-22 and 11-23 never answered, among them change 42's objection to workaround passages; the skills report found 51 workaround passages still in the worker skill).
6. A worker amended a commit on the shared `main` (S05, restored, nothing lost); the skills now forbid it.

## Next, by his order (`record-consolidation-plan.md`, "The order he set")

The ledger's split pass is done. Next: the FACTS re-sort, its pilot first (the rules test's page and the refreshed sorting map are its input; his answers to its questions in `QUESTIONS.md` where any is his), then the openings, the orientation, the landing as one tool (the drafts above, trialled on the three replays), and the boot reading the openings. The specification's cleanup waits on the ask above.

## Owed by the coordinator, small

- `writer.md`'s sentence that stops new positive rows needs his yes (the ledger pass's README).
- The ledger's `siblings:` cells still hold bare numbers in some rows (S28's report); decide whether they take `R-N`.
- The rewrite tool has no list of places to leave alone: a second `--write` would undo the review. Fix before anyone runs it again.
- The landed worktrees are removed (their branches `row-citations`, `row-citations-trial`, `row-citations-2`, `skills-2026-12-02` and `small-fixes-2026-12-02` are kept locally; the skill writer's logs are in `tmp/overnight/skills-logs/`); `/home/user/fortress-workflow-drafts` stays. About 10 GiB of disk free.

## How to talk to him now

- Short messages. One point at a time. No closing ask for a go: he gives feedback on messages several turns old, so hold each point on the held list and reply in a line.
- Before proposing a change to a workflow, read what it does, how it was trialled and its post-mortems.
- Never explain a month's trend by the last two days.

## The machine

- The main tree `/home/user/fortress` on `main`. The transcript backup's worktree `/home/user/fortress-transcripts-blinded`, last pushed 02:05 UTC.
- After any restart: check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json`, then the backup's last line.
