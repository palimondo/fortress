<!-- The order of the night of 2026-12-02 that the curator approved from 23:3x to 23:4x UTC on 2026-12-01, step by step with each step's wait, tier, verifier and estimate, the gates between them and the coordinator's one action at each, for the coordinator to launch the briefs beside it as written. -->

# The night of 2026-12-02: the plan

Written at 00:1x UTC on 2026-12-02, at `main` `20c0865d0`, while the tools worker still ran (its report not yet on file). The approved list and its changes: the boot note, "The overnight work", and the held list, 2026-12-01, the 23:4x item. Not tonight, waiting for the curator: the FACTS re-sort, moving passages out of the orientation, the specification's cleanup pass, and the landing workflow's catch-up runs.

## How to read this plan

- A step is one worker, or one fan-out of workers on one brief. Its brief is `evidence/briefs/NN-name.md` beside this file, and every brief starts from `evidence/briefs/00-common.md`, which no worker is launched on alone.
- Launch forms:
  - **Agent**: the Agent tool, in the background, with the tier and effort given, and the prompt `Read your brief and follow it: /home/user/fortress/explorations/coordinator/overnight-2026-12-02/evidence/briefs/NN-name.md`, followed by the lines that the step names.
  - **Fan-out**: the Workflow tool with the script `evidence/fanout.js` beside this file and the arguments file given, its contents passed as they stand. The script runs one agent per chunk, two at a time per run; several runs go side by side. Its result names the chunks that did not end with `DONE`; resume the run for them, never relaunch it.
  - **Writer**: `skill-writer.sh` from the worktree's own copy, in the background, with its output to a log.
- `evidence/make-args.py` beside this file writes the arguments of the later fan-outs from the files that earlier steps leave under `/home/user/fortress/tmp/overnight/`. It prints each file's path and counts.
- Estimates are tokens written, by step. A Sonnet fan-out's estimate counts each agent's load of the `fortress-repo` skill, which `CLAUDE.md` asks of every agent.
- The gates G0 to G5 are named below; the commit hashes that they produce (G1, G2, G4) go into later launch messages.

## The steps, in order

### Phase 0: at once, nothing waits on the tools worker

- **S01, the find** (item 4). Which of the 650 open rows hold several defects. Waits on: nothing. Fan-out, Sonnet: `evidence/args/01-find-a.json` and `evidence/args/01-find-b.json`, 13 chunks of 25 rows each. Verifier: each marked row is judged again by its Opus split writer (S14), and `evidence/make-args.py find` scores the find against the sample of 50 rows (7 with several defects). About 0.7M.
- **S02, the times scout** (the coordinator's addition 2). Each time of 2026-12-01 in the held list and the record-consolidation plan, against the transcripts. Waits on: nothing. Agent, Sonnet. Verifier: S12 checks each corrected time against its file. About 0.15M.
- **S03, the re-sort's rules tested** (item 5). About 40 entries, candidate rules for the openings, a report and a page for the curator. Waits on: nothing. Agent, Opus, xhigh. The worker publishes the page itself, as a new page, and gives its URL: the coordinator would otherwise have to read the whole page before publishing it. Verifier: none; a new report and page change nothing that later work reads. About 0.8M.
- **S04, the sorting map refreshed** (item 6). Waits on: nothing; it reads FACTS at its start commit. Agent, Opus, xhigh. Verifier: none, as S03. About 0.9M.
- **S05, the skills' row mentions** (item 7). Agent, Opus, high. Waits on: nothing. Verifier: none, as S03. About 0.45M.
- **S06, the tests' row mentions** (item 7). Agent, Opus, medium. Waits on: nothing. Verifier: none, as S03. About 0.2M.
- **S07, the specification's row mentions: the archaeology** (item 7). Agent, Sonnet. Waits on: nothing. About 0.2M.
- **S08, the specification's row mentions: the analysis and a draft guard rule** (item 7). Agent, Opus, high. Waits on: S07. Verifier: none, as S03; the guard rule is a draft for the curator. About 0.3M.
- **S09, the positive rows: the archaeology** (item 7). Agent, Sonnet. Waits on: nothing. About 0.25M.
- **S10, the positive rows: the analysis** (item 7). Agent, Opus, high. Waits on: S09. Verifier: none, as S03. About 0.35M.

### Phase 1: after G0, the tools worker's report

- **S11, the small fixes** (item 9 and addition 2): F-175, R-82, R-746 into the review queue with F-239, the times, `test_merge` if it still fails. Agent, Opus, high, in a worktree on the local branch `small-fixes-2026-12-02`. Waits on: G0 and S02. Verifier: S12. About 0.3M.
- **S12, the small fixes verified and landed.** Agent, Opus, medium; its launch message adds S11's final message. Waits on: S11. It lands the branch only when every check holds. About 0.15M.
- **S13, the rewrite's review prepared** (item 3), in two parts. Agent, Opus, high. Part A waits on G0; part B on G1. The tools worker commits the rewrite's dry run, not the rewrite (its brief said so), so part A applies it on its own local branch `row-citations` to try its scripts. Part B starts the freeze and re-applies the rewrite on `main`'s head, as the branch `row-citations-2`. Verifier: S16 and S17 run the scripts' result through the checks. About 0.45M.
- **S14, the split texts** (item 4). Fan-out, Opus, high, by `evidence/make-args.py`: `split-first7` (one chunk, R-30, R-343, R-675, R-854, R-1036, R-202, R-529) waits on G0; `split-rest` (chunks of 10, every row that S01 marked several or unsure but the seven) waits on G0 and S01. Verifier: S20 for the seven; the split command's own checks and S19's checks for the rest. About 0.2M and 1.7M: the second find marked 157 rows several and 21 unsure, so about 172 rows beyond the seven.

### Phase 2: the rewrite lands, alone, under the freeze

- **S13 part B**, resumed by the coordinator's message `G1 <hash>`.
- **S15, the review** (item 3). Fan-out, Sonnet: the arguments files that S13 part B names, run side by side. Waits on: S13 part B. Verifier: S16 settles the unsure places and the sample; S17 reads 200 places again. About 0.8M.
- **S16, the reverts applied and the checks run.** Agent, Opus, medium; its launch message adds S13's part-B final message. Waits on: S15. It commits on the branch only. Verifier: S17. About 0.25M.
- **S17, the rewrite verified and landed.** Agent, Sonnet. Waits on: S16 without blockers. It merges by fast-forward, pushes and lifts the freeze. About 0.2M.

No suite run is due for the rewrite: it changes only comments in test files, which S16 and S17 check (check h), and `fortress-repo`'s `references/tests-running.md`, "When to run a whole suite", asks for none after such a change.

### Phase 3: after G2, the rewrite on `main`

- **S18, the repoints** (item 4). Fan-out, Sonnet, by `evidence/make-args.py`: `repoint-first7` waits on G2 and S14's first seven; `repoint-rest` (chunks of 5) waits on G3. Each agent judges the split command's own list of citations (`evidence/split-row.py draft`) and writes labels (`keep N`, `NEW1`, ...), since the new numbers and some line numbers are known only when each split runs. Verifier: S20 for the seven; S19's check of who cites each number for the rest. About 0.1M and 0.9M (about 172 rows).
- **S19, the splits applied** (item 4). Agent, Sonnet; its launch message says `first7` or `rest`. `first7` waits on S18's first seven; `rest` on S18's rest. It runs `evidence/split-row.py run`, which for each row maps the judged labels onto the split's numbers and lines of the moment, applies the split, checks, commits and pushes, or restores and marks the row `REFUSED`. Verifier: `ledger.py check` and `record.py check` after each split (the script), then `landing-check`, `record.py check --base`, and who cites each old and new number against the repoint file. About 0.08M and 0.15M.
- **S20, the first seven checked once** (item 4). Agent, Opus, high. Waits on: S19 `first7`. It repairs a failed split and proposes changes to the briefs of S14 and S18. About 0.3M.
- **S21, the skill writer** (item 8). Writer, in the worktree `/home/user/fortress-skills` on the local branch `skills-2026-12-02`, made from `main` at G2. Waits on: G2. Verifier: S22. About 0.5M.
- **S22, the cold reads** (item 8). Two Agents, Opus, high, one per skill; the launch message names the skill and G2 as the base. Waits on: S21. About 0.35M for both.
- **S23, the writer's fixes** (item 8). Writer, resumed with `evidence/briefs/23-skill-writer-fixes.md`. Waits on: S22, both. About 0.15M.
- **S24, the skill changes landed** (item 8). Agent, Sonnet. Waits on: S23 and G4. Verifier: its lint check against `main`. About 0.05M.
- **S25, the two pages of skill changes** (item 8). Agent, Opus, high; its launch message gives G1, G2 and the splits' last commit. Waits on: S24. About 0.45M.
- **S26, the workflow corrections drafted** (the coordinator's addition 1). Agent, Opus, xhigh, in the worktree `/home/user/fortress-workflow-drafts` on the local branch `workflow-corrections-draft`. Waits on: G2. Verifier: S27. About 0.7M.
- **S27, the drafts checked against the map.** Agent, Opus, high. Waits on: S26. About 0.25M.
- **S28, the last sweep of the old citation form** (item 3). Agent, Sonnet; its launch message gives G2. Waits on: G5. Verifier: its stated checks. About 0.1M.

The total: about 12M tokens written. Phase 0 about 4.3M, phase 1 about 2.8M, phase 2 about 1.25M, phase 3 about 4.1M. The fan-outs carry the excess over the boot note's 6M: S14's rest and S15 are the largest, and their size rests on counts that the night measures. If the spend must come down, S04 (0.9M) and S10 with S09 (0.6M) wait best for the morning: no later step of the night reads them.

## The gates, and the coordinator's action at each

- **Start.** Launch S01 (two runs), S02 to S07 and S09; write the runs and their estimates into the boot note, commit and push it.
- **S07 ends.** Launch S08. **S09 ends.** Launch S10.
- **G0: the tools worker has ended, its report and commits pushed.** From its report, check only that the split command, the query of who cites a row, the `R-N` queries and a way to apply the rewrite again exist; if one is missing, hold S11 to S28 for the morning, and say so in the boot note. Otherwise launch S11 (once S02 has ended), S13 part A, and S14 `split-first7`.
- **S01 ends and G0 holds.** Run `evidence/make-args.py split-rest`; if it names an unfinished chunk, resume S01 first; then launch S14's rest.
- **S11 ends.** Launch S12 with S11's final message. On `FAIL`, send S12's failures to S11 with SendMessage, then launch S12 again.
- **G1: S12 says `PASS`.** Commit and push the boot note's freeze line, then send S13 the message `G1 <hash>`. From here, commit nothing on `main` until G2.
- **S13 part B ends.** Launch S15, one Workflow run per arguments file that it names.
- **S15 ends.** Resume any run whose result names a failed chunk; then launch S16 with S13's part-B final message.
- **S16 ends.** If it names new chunk files, run S15 on them and send S16 a message to go on; if it names a blocker, fix nothing yourself: bring S16 its cause by SendMessage. Otherwise launch S17.
- **G2: S17 says `PASS`.** Write G2 into the boot note, commit and push; run `git -C /home/user/fortress worktree add -b skills-2026-12-02 /home/user/fortress-skills main`, then start S21 in the background, its output to a log under `/home/user/fortress-skills/tmp/`: `/home/user/fortress-skills/explorations/coordinator/tools/skill-writer.sh new /home/user/fortress/explorations/coordinator/overnight-2026-12-02/evidence/briefs/21-skill-writer-task.md` (S23 the same way, with `resume` and `evidence/briefs/23-skill-writer-fixes.md`); launch S26; run `evidence/make-args.py repoint-first7` and launch S18's first seven. On `FAIL`, keep the freeze and send S16 the failures.
- **S18's first seven end.** Launch S19 `first7`. **S19 `first7` ends.** Launch S20.
- **G3: S20 says `HOLD 6 of 7` or `HOLD 7 of 7`.** Put its proposed changes into `evidence/briefs/14-split-texts.md` and `evidence/briefs/18-repoint.md`, commit and push them, then run `evidence/make-args.py repoint-rest` and launch S18's rest. With 5 or fewer holding, the rest waits for the curator: write so in the boot note.
- **S18's rest ends.** Launch S19 `rest`.
- **S19 `rest` ends with rows refused because their citations moved** (an earlier split rewrote a line that cites them; the script removed their `REPOINTED`). Run `evidence/make-args.py repoint-rest` and S18 once more, then S19 `rest` once more. A row refused again, or refused for another reason, waits for the morning.
- **G4: S19 `rest` says `CHECKS PASS`.** Write its head into the boot note.
- **S21 ends.** Launch S22, one per skill. **Both S22 end.** Resume the writer with `evidence/briefs/23-skill-writer-fixes.md`. **S23 ends and G4 holds.** Launch S24. **S24 says `LANDED`.** Launch S25.
- **S26 ends.** Launch S27.
- **G5: S03 to S10, S25 and S27 have ended.** Launch S28 with G2.
- **S28 ends.** Rewrite the boot note for the morning, commit and push it, and send one push notification: the night's end, what landed, what waits, and that nothing waits on the curator before he reads.

Hold the reports of the skill changes, and every other message, for the curator's return, as the `coordinator` skill's "Quiet times" says.

## The clock

From G0, by the planner's estimate of each step: G1 about an hour later; G2 about two hours after G1; G3 about an hour after G2; G4 about an hour after G3; the skill changes land at about G4, and S28 ends about an hour and a half after G4. With G0 at about 01:30 UTC, the night ends at about 07:30 UTC. No step waits for the clock: past 07:00 the chain goes on while the curator reads, and the morning message says what still runs.

## The planner's decisions

Each is the planner's, not the curator's; the coordinator may take another before launching.

1. **The review reads a sorted part of the rewrite, not every hunk.** The tree held about 90,000 citations on 2026-12-01 (79,500 in Markdown, 11,000 in other files), on lines of about 400 characters. Reading every one would cost several million tokens written and hours of fan-out. The review reads every place in code, tests and data files, every Markdown place whose context shows a sign of another sense of "row" (about 9,000 by a first measure of the planner's, which S13 narrows), and a random 400 of the rest, which measures what the sort misses; S16 widens the sort if the sample finds a miss. The alternative is every place, at five or more times the cost.
2. **The unit of the review is one replaced citation, not one hunk.** A hunk can hold a ledger row and a table row; a revert of one place keeps the other.
3. **The small fixes, the skill writer and the drafts work in worktrees on local branches.** Other workers push `main` all night from the one checkout, and a push would carry unverified commits with it. The skill writer's branch also lets it work while the splits land; it lands after them by a rebase.
4. **The freeze is a file, `tmp/overnight/MAIN-FROZEN`,** that S13 creates and S17 removes. A worker that would commit meanwhile waits (`evidence/briefs/00-common.md`). Every worker writes `R-N` from its start, and S28 catches what slips.
5. **The rest of the splits run if 6 or 7 of the first seven hold**, after S20 repairs the failures and the briefs take its corrections; with 5 or fewer, they wait. The curator's word fixes only the case where all hold.
6. **A split keeps the row's number for the defect that its reproducer reproduces**, or else for the one that its claim names first, so that the fewest references move.
7. **The skills' mechanical changes take no cold read**: the citation form and the splits' repoints change no rule. Each gets one item per skill on the pages (S25).
8. **The find and the positive-rows analysis cover all 650 open rows**, the 117 positive rows read as findings.
9. **The refreshed sorting map is a new folder**, `explorations/coordinator/sorting-map-2026-12-02/`, beside the old map, which stays as the post-mortem's evidence.
10. **The rewrite is applied again on `main`'s head at G1**, as `row-citations-2`, rather than reviewed on part A's trial branch `row-citations`: the small fixes and the reports committed before G1 then carry the new form, the landing is a fast-forward, and the review reads the diff that lands. S13 tries its scripts on `row-citations` first, so part B takes minutes.
11. **The briefs in `evidence/briefs/` have no INDEX lines of their own**: this plan's line covers them, so `check-index.sh` lists them as notes without a line.

## Files

- `evidence/briefs/00-common.md` and `evidence/briefs/01-` to `28-`: the briefs, numbered as the steps. S14, S15 and S18 are fan-outs on one brief; S21 and S23 are the skill writer's tasks; S22 is the cold readers' task, appended to `explorations/coordinator/skill-cold-read-brief.md`.
- `evidence/fanout.js`: the fan-out script, checked by the planner as the Workflow harness parses it, and run once with stubs.
- `evidence/make-args.py`: the later fan-outs' arguments.
- `evidence/split-row.py`: the bridge between the repoint judged in advance and the split command: `draft` writes the command's list of citations for S18 to judge with labels, `run` applies the prepared splits one by one for S19. Tried on a clone at `97c998ac4` with the tools of that hour: a second split found its moved ledger lines and took the next free number.
- `evidence/args/01-find-a.json`, `evidence/args/01-find-b.json`: S01's arguments.
