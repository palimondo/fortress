<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show 97331e0d9:explorations/coordinator/BOOT.md`; the night of 2026-12-02's running log: `git show 79a2cd922:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 23:3x UTC on 2026-12-03** (00:3x on 2026-12-04 his time). Rewritten whole before a compaction that he offered at 23:3x. He is asleep until about 10:00 UTC (11:00 his time), the weekly reset. The session runs on Opus. The VM restarted at 23:14 UTC; the backup ran by hand, `push=ok` at 23:19. The next process stop comes at about 12:15 UTC on 2026-12-04.

**Boot after the compaction:** load `fortress-repo`, then `coordinator` (both changed on 2026-12-02, `9b01c52ca` to `bfbc8cf6a`); take the boot's steps light: model, backup, this note, the held list's section "Held in chat (2026-12-03)", `git log --oneline -15`, and `coordinator` `references/delegating.md` and `references/record.md`. No calibration message: he is asleep (Quiet times). Reply "." at check-ins.

## His go for tonight (HELD.md, "Held in chat (2026-12-03)", quoted here until the skills hold it)

- 23:2x: "Use Fable to judge the pilot results, and improve it by designing the best possible form for our project going forward. Do you have good enough goal definition to iterate on the record consolidation autonomously overnight? You should use up all of the token quota until the reset to improve the record and the landing process. Choose freely what needs fable and what opus. Can you do that?" He had 46% of the weekly quota left at 23:1x.
- 23:2x: "Don't forget that you can also remove unnecessary claims/entries from the records if they change nothing for the coordinator and workers."
- 23:2x: "After pilot, improve the whole facts record. Right?" The coordinator answered yes: every chunk of FACTS, each landing only if it passes the gates.
- Fable runs as Fable 5.1, `claude-fable-5-1`, as a Workflow agent or a headless session (the Agent tool cannot select it). Fable writes no record text: it judges and designs; Opus words its design into briefs and entries.

## Running (Agent-tool workers, background)

1. **The pilot's preparation** (Opus, xhigh, from 23:2x): corrects the existing consolidation tool (most likely `tools/record-clarity/`) for the re-sort by his rules of 2026-12-01, with the refreshed sorting map (`sorting-map-2026-12-02/`) and the fixes from the rules test (`resort-rule-test-2026-12-02/REPORT.md`); picks a pilot chunk of 25 to 32 entries; sets up the test of decisions on the old and the new chunk. Report: `process-engineering/resort-pilot-prep-2026-12-03.md` (or its final message, if the harness refuses the file). It runs no pilot and edits no record file.
2. **The night's planner** (Opus, xhigh, from 23:2x): writes `overnight-2026-12-04/GOAL.md` (the goal as gates: the test of decisions at least the old score; no claim lost except a removal that changes no decision; one subject per entry; no restated ledger row; no false claim; `record.py check` passes), `PLAN.md` (the loop: pilot, test, Fable 5.1 judge and form design, Opus rewording, pilot again, then every chunk in parallel runs, applied one at a time and gated; and the landing track: the five drafts trialled on the three replays, the landing one run again, the form folded into it) and `briefs/`. It was sent his removal rule at 23:2x.

When both end: launch the plan's first steps from its briefs as written, gate by gate. Stop new launches in time that nothing is half-applied at 10:00 UTC. At the end: rewrite this note for his morning, push, and send one push notification.

## Check-ins

"Night 12-04 check-in 1" to "8", `send_later`, 45 minutes apart, at 00:12, 00:57, 01:42, 02:27, 03:12, 03:57, 04:42 and 05:27 UTC. Re-arm as they fire, up to the session's ten triggers, so that check-ins reach 10:00 UTC.

## For him in the morning, one at a time, short (still owed from the night of 2026-12-02)

1. The night's result: what landed, the decision scores, the spend.
2. **The one ask:** what the specification's cleanup removes: only the 223 row pointers, or every sentence that states a departure of walk or the compiled path (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).
3. **Decisions taken, one line each:** the repoint's scope read his "all the references ... in facts, etc." as the live texts only (past reports keep their citations); P-88's out-of-date ratio ("13 to 54 times"; F-157 measured 58 to 63) to drop, with the old and new words; widening `RETIRED` to close the positive rows; the threshold of 600 falls with his dropped cut to 600; the coordinator's other ten in `QUESTIONS.md`'s middle group.
4. **Corrections of his premises, one line each:** no landing, clarity or orientation stage ran on Sonnet and read content; his "Sonnet can do it" held on the find of 2026-12-02 only with a corrected brief and an Opus check behind it.
5. The pages when he chooses: the re-sort rules test https://claude.ai/artifact/E9KvMCqSCPW2no9ZdJ12cK; `fortress-repo` changes https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 (173 unread items, ten unanswered threads of his from 11-22 and 11-23); skill drafts https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr.
6. The night of 2026-12-02 spent about 14.5M tokens written, against the 6M told him; he has seen that.

## What landed on the night of 2026-12-02 (details: the note `79a2cd922`)

The `R-N` citation form and its tools (`3f67b6e21` to `1ba39d8f7`) and the rewrite (`cc54e4009`, 78K citations); 51 ledger rows split, one defect per row, new rows up to R-1236 (`38a6ea0d1`); small fixes (`b3b864c41`); both skills with his held rules of 2026-11-19 to 2026-12-01 (`9b01c52ca` to `bfbc8cf6a`); reports: the workflow-correction map, the rules test, the sorting map refresh, the row mentions, the positive rows, the five landing drafts (local branch `workflow-corrections-draft`, worktree `/home/user/fortress-workflow-drafts`, head `f211abe77`, every word in `process-engineering/workflow-correction-drafts-2026-12-02.md`).

## Owed by the coordinator, small

- `writer.md`'s sentence that stops new positive rows needs his yes (the ledger pass's README).
- Some ledger `siblings:` cells still hold bare numbers; decide whether they take `R-N`.
- The rewrite tool has no list of places to leave alone: a second `--write` would undo the review.
- The skill writer's next task: his rule of 2026-12-03 on removing claims and entries that change nothing (`coordinator` `references/record.md`).

## How to talk to him

- Short messages. One point at a time. No closing ask for a go: he gives feedback on messages several turns old, so hold each point on the held list and reply in a line.
- Before proposing a change to a workflow, have a worker read what it does, how it was trialled and its post-mortems.
- Never explain a month's trend by the last two days.

## The machine

- The main tree `/home/user/fortress` on `main`; worktrees: `/home/user/fortress-transcripts-blinded` (the backup), `/home/user/fortress-workflow-drafts`. About 10 GiB of disk free.
- After any restart: check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json`, then the backup's last line.
