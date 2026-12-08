<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Rewritten whole when the curator asks about a compaction, and pushed before the answer. Read at boot. The note before this one: `git show HEAD~1:explorations/coordinator/BOOT.md` at this note's commit. -->

# Boot note

**State at 17:5x UTC on 2026-12-08** (18:5x his time). The session runs on Opus. He is at the phone, reading the two skill pages and commenting. At 17:56 UTC he asked for a compaction: "I think you must be very deep in your context. We are deep in the dump zone."

**Boot:** load `fortress-repo`, then `coordinator`, with the Skill tool, and take every step of the coordinator skill's "The boot".

**After the boot, read `explorations/coordinator/array-discussion-2026-12-08.md` before the first reply.** He paused his skill page review at change 104 (18:1x UTC) to finish the array planning with a fresh context, before climb batch 39's planner runs.

**Write this note and the held list in the register:** short sentences, active voice, one fact or instruction per sentence, no graft of a new fact into an old sentence. The register trace found that the boot's own reading (POSITIONS, FACTS, this note, the held list) runs at twice the skills' rate of slipped-register markers, and pulls on how the coordinator talks (`reviews/register-regression-2026-12-08.md`).

## Running

- **The C5 draft ended (19:5x UTC).** Its report is `explorations/run-c5/REPORT.md`; its branch merged at `ebf6e88ac0`; rows R-1339 to R-1343. Owed: give him the model text and the gaps sorted by cost, then weigh each gap with him (the array note's "Next").
- **C5 with Fable 5.2 ended (21:1x UTC); merged at `82d8062dc1`.** Report `explorations/run-c5/fable/REPORT.md` (written by heredoc); model 2,969 characters of code running (C4 4,368; C5 4,061); all six files 11,167 (C4 21,074); quick check 14 of 14; checker 0 sites. Heads as rows (attention over `B n H` rows under one mask: `B H` times the attention work), `Select` matrices for embeddings, `⊙`, `signum` (a function call, by choice), single-letter sizes, Adam in place. Three draft rows (section 8) not filed: owed, rerun first. Six questions for him (section 12), the first whether heads stay rows.
- **The report-file refusal: done.** Evidence (Sonnet) `process-engineering/evidence/report-file-refusal-2026-12-08.md`; analysis (headless Opus) `process-engineering/report-file-refusal-2026-12-08.md`: Claude Code refuses every subagent's Write of a `.md` file named REPORT, SUMMARY, FINDINGS or ANALYSIS (any case), 186 of 186; never a main or headless session. His rule landed in `delegating.md` and `committing.md` (`6e351247cd`, `a8bb299b2e`; cold read's 11 flags fixed): a report-owing worker runs headless, writes and commits its file, gives a short version. **His decision (20:55 UTC), on the ask of 20:4x UTC:** "We should tell workers to write the report using bash and avoid the write tool's limitations. ... You telling workers to write through bash is the correct move." So the batch keeps its heredoc (option 1), and the skills' headless and no-Bash parts are reversed: the writer's `98e73c075d` (a worker writes its report file with Bash), cold read running.
- **The page update ended (20:48 UTC, `d5fdc56f6a`):** skill drafts version 61 (97 to 102 out, 148 added); `fortress-repo` changes version 14 (268 added; 68 and 241 fixed).
- **The three owed probes ended (20:3x UTC; `61d7e4b299`; `compile-ladder/plan-39/probes/owed-three/REPORT.md`).** `infinity` is the `RR64` infinity on both paths (the specification's NaN is R-863's open question); a binding of wildcards alone is skipped compiled (R-1345) and an unread top-level variable never runs its initializer (R-1344), F-369 rewritten; R-834's method half wants a row of its own: the split's lines are ready in the probe's `r834-split/`, owed to a worker (it rewrites F-63, F-294 and a sentence of Appendix I).

- **Climb batch 39's record, amended (`128c920a08`, 21:3x UTC):** four runs. Run 1 (39): G, P, L, K, the block spliced. Run 2 (39b): S, N (numerals, checker), W (numerals, walk), B (shared phases, triage's library fixes). Run 3 (39c): D, O, T, V. Run 4 (39d): E, C, H, A. Left out: R-1317's typed cells and R-387 (Q-walk), items 504/510, item 31, item 629. The Fable 5.1 review resumed on the amendment (session `034fe6cc-d68f-4d54-bf62-9deef5703709`, 21:3x UTC; log `<scratchpad>/batch39/fable-review-2.json`). Owed before the launch: K1 (R-1339) and the other consequential forks as review-queue items at their defaults; `gen39.py --run 1` and `check39.js --run 1 --write` again if the review edits run 1; `workflow-scenarios.js` on the script; a compaction; his go after his reset.
- **The Fable 5.1 review of `CLIMB-BATCH-39.md`, headless, at his go of 19:33 UTC:** session `034fe6cc-d68f-4d54-bf62-9deef5703709`, started 20:14 UTC, on `compile-ladder/plan-39/fable-review-brief.md`; log `<scratchpad>/batch39/fable-review.json`; the batch's check-in file `<scratchpad>/batch39/checkins.txt`. Its report `climb-batch-39-review.md`.

The workers of 17:5x UTC ended:
- Change 102's bullet, written fresh by an Opus worker from his words, landed (`23e7e0ead3`, page version 59).
- The register check landed in `skills-lint.py` (`e57b24232e`): new sentences only, `--since REV`, `--stats`, `--self-test`, `--sets register` for a task file. One true hit over the last ten skill commits. Owed from it: the cold-read brief (`explorations/coordinator/skill-cold-read-brief.md`, line 34) must pass `--since <base>`, since it lints after the commit; the landing's skill task will now meet register hits on grafted sentences until its pilot lands.

## Done today after the clear (14:4x UTC)

- Climb batch 39's ask recovered from the old transcript. He said at 15:2x UTC: "I will tell you when to launch the Climb Batch Planner ... stop pushing." Do not ask it again.
- Array sizes: he asked why the hyperparameters' numerals do not reach the array types. Answer: a size is a static expression (numeral, `nat` parameter, arithmetic); a variable is not one (`Specification/basic/expressions/constant.tex`). His direction (15:4x UTC): a canonical Fortress form of microGPT, short, in Fortress's own idioms ("C5"), C4 kept as the APL program's target. A direction, not a decision.
- The probe of the hyperparameters as `nat` parameters of a generic object `Gpt[\16, 16, 4, 4, 27\]` (`compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`; F-450, F-451): walk gives C4's values exactly (17 of 17); the checker finds 0 errors (C4 has 42); compiled, it stops at R-1172, R-1173, R-1054. His views idea works: nine named sized views over one flat array.
- C4's genesis traced (`reviews/c4-genesis-2026-12-08.md`): Hsu's layout came from Run C's brief as fixed constraints; the one vector serves Adam; `matShape`'s `if` chain is a leftover of R-142, which is fixed.
- The owed rows probe (`plan-39/probes/owed-rows/REPORT.md`): the two generic `^T` from an api are no defect (the ladder never compiled `LadderT`; the ladder script now links, `1a06e1754e`); R-1323 closed; new R-1332, R-1333, R-1334. The static-hyperparameters probe's rows renumbered R-1335 to R-1338.
- The sweep of "not decided" markers (`reviews/open-markers-sweep-2026-12-08.md`) applied to FACTS, the ledger and PLAN (`afa2775d4c`, `503a3f801a`): 44 settled, 13 minor, 6 open (all in the queue). R-1333's reading is the coordinator's: the cover at the call's instance, so the code generator's fix.
- Skill rules landed: the push as a Bash call of its own (fortress-repo change 266); a draft row run again on the tree before it is filed (267); a wall enters PLAN only once a probe reduces it (146); an Agent-tool worker returns its report in its final message (147). Changes 97, 98, 100, 101 rewritten at his comments and folded.
- The register regression traced (`reviews/register-regression-2026-12-08.md`): the Fable week did not cause it; landing updates graft new facts into old sentences in the record's phrasing. Actions: the lint check (running); the landing's skill task rewrites a sentence when a fact enters it (a record tool: pilot first, then his word); this note and the held list in the register.

## Next with him

- **His page reading.** Page of skill drafts: at 18:08 UTC he cleared 97 to 102 ("Every change above can leave the review page"); they go at the next update. Change 103 rewritten fresh by an Opus worker, landed (`25f86eaa86`) and folded (version 60). He paused the review at 104 (18:1x UTC).
- **The array design and C5.** He leads it. Inputs: the probe above, its open questions (form of the weights, a static batch size, run-time size relations or a solver, R-767).
- **The quota.** He wants it used to 100% today, then the free weekly reset (it expires 2026-12-10). 79% at 16:0x UTC. Only climb batch 39 or a C5 draft with its probes is large enough; both wait on his word.
- Item 634 (when the array store comes) is closed for now; it returns before phase 5.

## Owed by the coordinator

- After the 102 worker: the page update that removes 97 to 100 from the page of skill drafts, and the `fortress-repo` page's change 68 and 241, which still cite "(change 42)".
- The landing task pilot (register): a pilot of "rewrite the sentence when a fact enters it" in the record-landing workflow's skill task, then his word (change 106's steps).
- His held rule for the writer's principles (`explorations/reviews/skills-writing-principles.md`): concise and precise; the coordinator's reading: state a sentence frame once.
- PLAN: R-1173 and climb batch 39's target lines move when he says the target; the `^T` wall is already cut.
- R-834's split (its probe's `r834-split/`). R-596's fix edits team lines: a point to report.
- Older: the held FACTS clarity items (the integer group G1, F-235, the one-phrase fixes, the 17 entries that name a skill, F-383); C78 for `cloud-container`'s `machine.md`; the overnight tools' path fixes; a JDK wrapper for headless reviews; `writer.md`'s sentence on positive rows needs his yes.

## His asks, open (older)

1. `overnight-2026-12-04/REPORT.md` section 5, asks 6, 8 and 10.
2. The specification cleanup's ask of 2026-12-02 (`overnight-2026-12-02/QUESTIONS.md`, "For him"; default option 2).

## How to talk to him

- Short messages, one point at a time, in the register above.
- While he reads a page, answer each comment on its thread; keep chat to a line.
- A landed default goes to him as what landed, never as an open question. Apply the team's text, the library, the design's intent and plain sense before calling anything open.
- Find out why a thing exists before framing a fork or proposing machinery.
- Give a changed frame's items again in one message; never refer him back.
- Read the clock before writing any time.

## The record, the machine, the pages

- The page of `fortress-repo` changes: https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P, version 15, next item 269; its source holds the same time fix in item 268, not yet published; source `explorations/coordinator/pages/fortress-repo-changes.html`.
- The page of skill drafts: https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr, version 62, next item 149; its source holds a time fix (20:55 UTC for 21:0x UTC in item 148) not yet published; his word at 21:29 UTC on item 148 alone: "For just this point, it's okay. It can leave the review page." (148 goes at the next update; the items above it stay); source `explorations/coordinator/pages/skill-drafts.html`.
- The frozen page: https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3, version 42 (a copy at `/tmp/claude-0/s/942566632896/scratchpad/frozen/index.html`).
- The revival page: https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5, version 51.
- Worktrees: `/home/user/fortress-transcripts-blinded` (the backup; never remove it); `/home/user/fortress-base39` (climb batch 39's base build at `690f0eaa69`; nobody compiles there); `/home/user/fortress-skills-1207` (the skill writer's, branch `skills-2026-12-08`; reset it to `main` before each task; writer session `9f91e242-a86c-4bae-9e7e-078504639328`).
- Push every commit with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as its own Bash call.
- The machine's last start: 18:20:15 UTC (a VM restart; the session went on with its context). The next process stop near 07:2x UTC on 2026-12-09. No check-in armed.
- After any restart: the backup's last line (`.backup.log`), and resume any run that the harness's notice says stopped.
