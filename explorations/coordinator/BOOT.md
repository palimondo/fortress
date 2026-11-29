<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; the one question waiting on the curator, if one is; and what the session is to do next. Rewritten whole when the curator asks if the session can be compacted, and pushed before the answer (the `coordinator` skill, "The boot"); not written between those points; the earlier notes are history, in postmortem-2026-09-19/held-list.md and in git. Read at boot after PLAN.md's first section, before HELD.md. Its own home since 2026-10-12, at the curator's word. -->

# Boot note

**State at 17:20 UTC on 2026-11-29** (18:20 his time). The session runs on Fable 5.2, at high reasoning effort. Boot by the skill's section "The boot", every step. He is away until about 19:15 UTC, with a go given (below). Check-in armed: `trig_01PV3GHdHqrDzkpSae9Vpwvk` (18:06 UTC); arm one more 45 minutes out while a worker or a run goes on.

**How the coordinator works with him. Read these before anything else:**

- Answer him first; write the record after. Do not hold an answer back behind a commit.
- Write this note only when he asks about a compaction (the skill, "The boot"), or once when work runs while he is away.
- A worker commits and pushes its own report. Write "commit nothing" into no brief for a report file.
- Before any ask, read the skill's section on the subject and his words. Put no question that they answer. Search his words before explaining or defending a rule.
- **The skill is written from the facts at each landing, so it is the copy and the fact is its source; a fact never cites the skill, and the skill is never an entry's "home". A rung's report is a snapshot, not a kept-current home either.** The coordinator forgot this after the compaction of 2026-11-24 and told him that entries "are held" in the skill; he had settled it before ("We have been through this").
- Weigh a result against the goal before recommending: on 2026-11-25 the coordinator recommended the whole-record run on a pilot that gained 10 to 27%, and he had to say that it is not worth it.
- A page may hold a table. A page for him is one coherent text in the house style.

## The work now: run 2 of climb batch 36, then a batch of small fixes

**His go of 17:0x UTC on 2026-11-29, in his words (dictated):** "we'll pause the consolidation of the record for now, and we concentrate on fixing low-hanging fruit ... you are authorized to run and fix stuff, and we need to do house cleaning, all the small chores, fixes. Do have a go for Fable reviews and launching batches. The second batch, second run of the last batch, and the next one that should clear the easy low-hanging fruit bugs. ... do some cleanup before we finish the switchover ... I will be away for 2 hours. You have a go."

**Run 2 of climb batch 36 (climb batch 36b): rungs F, Y, B and T** of `CLIMB-BATCH-36.md`, on run 1's landed tree (`61b50cd34a`; no file outside `explorations/`, `docs/` and `.claude/` has changed since). Before the launch, in this order:

1. The worker "Prepare run 2 of climb batch 36" (brief: `explorations/compile-ladder/plan-36/prep-run2-brief.md`) reports the state of the review's seven due steps, makes the script's and the manual's fixes, the record's corrections and the routing, reads run 2's sections again on the landed tree, and splices the generator's block for `--run 2`. Its last commit's full hash is the run's base. It makes one edit outside `explorations/`, a test's `Both` case moved into an expected failure, so the base build comes after it.
2. The base build at that base, in `/home/user/fortress-base36b`, with the trial seed and the old-code run (the batch manual, "Before the launch", steps 2 and 3): one Opus worker. Then remove `/home/user/fortress-wsuite`.
3. One Fable review of the batch record's changed sections (his go covers it).
4. The disk at 10 GiB or more: `/home/user/fortress-pilot` (3.5 G) goes once the index test has ended and its result is copied; `/home/user/fortress-trial` and `/home/user/fortress-trial-landing-36-replay` can go too (the replay is not wanted). `git status --porcelain` empty in the main tree.
5. The check-in file `<scratchpad>/batch36b/checkins.txt`; the launch from a notice's or a check-in's turn: `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash>', baseBuild: '/home/user/fortress-base36b'}})`; check-ins for about 4 hours and 45 minutes. Then `references/batch.md`, "While it runs" and "The landing". **His words of 2026-11-24 22:14 UTC stand: the landing leaves out the worker skill's update and the revival page for now; and the landing workflow's adjustments are not applied.** Decide at the landing how the record's landing runs; the measured cost of the landing workflow is 16% of a batch's spend.

**The batch of small fixes (climb batch 37).** Six Opus workers sort the ledger's 569 open rows by the size of their fix (brief and results: `explorations/compile-ladder/plan-37/triage/`, `slice-1.md` to `slice-6.md`). When all six are in: one Opus planner drafts `CLIMB-BATCH-37.md` from the rows classed `small`, grouped into rungs by the file that the fix edits so that the gather merges cleanly, four rungs a run (the disk), each row with its failing test first (the manual, "Preparing a batch record"); then the Fable review; then the launch after run 2 has landed. Known small rows from the study: 407, 430, 490, 607, 808, 824, 842, 1043, and the harness's misspelt key, which has no row. The study: `postmortem-2026-11-24-record-regrowth/evidence/pilot-review/c-defects.md`. **Owed with it:** his decision that a defect is fixed as the work goes (P-180) is in no manual; the planner's rule (a rung fixes the small open rows in the functions that it edits, and a review parks no small fix as a question without a default) goes to the skill writer for `references/batch.md` and the batch manual.

## The consolidation of the record: paused at his word

Nothing of it is applied on `main`. What it left, all under `explorations/coordinator/postmortem-2026-11-24-record-regrowth/`:

- The pilot, twice (by the workflow and by hand), with two tests of decisions: `evidence/pilot-2/`, `evidence/pilot-workflow/`, `evidence/pilot-hand/`; the page "Consolidation pilot", https://claude.ai/artifact/PfpJL94ACCggwpp7SHKvR1 .
- His reading of the pilot on 2026-11-29 and the analyses that followed: `evidence/pilot-review/` (`a-words.md`, `b-size.md`, `c-defects.md`, `d-use.md`, the entry-by-entry review `e-part*.md`, the probe `f-index.md` with `index.apply`); the page "Pilot entries reviewed", https://claude.ai/artifact/XXzz3rVGpLVZxCDS8BHBGq , version 2.
- **What was measured:** a whole run would take FACTS from 426K to about 345K characters for 11M to 18M tokens, two weeks of growth (43K a week, from new entries: 157 to 339 since October, the mean entry from 570 to 1,260 characters). Reading FACTS is 2.5% of a batch's input tokens; 190 of 339 entries were read by no worker in five batches; no worker was misled by a stale entry; about 18 entries are rewritten per batch. The clarity rewrite of 2026-10-22 itself grew FACTS from 139K to 222K. The ledger opened 276 rows and closed 182 in November.
- **A probe still runs:** the test of decisions on the pilot's 49 entries written as index lines (58.4K to 26.8K), Workflow run `wf_fb03e8df-592`, out `/home/user/fortress-pilot/.../evidence/pilot-index/`. When it ends, copy its `test/` folder to `evidence/pilot-index/test/` on `main` and push; tell him the score in one line. It decides nothing now.
- **Truth fixes found, to bring the record in line with the tree (no go needed, not yet made):** F-43's settled text (`evidence/pilot-2/f43-settled.md`); F-367's claim that the checker refuses every open form (at `Any` it accepts, row 1012); F-114's count (135 examples, 5 in the library folder); row 808's claim is too wide (only range subscripts of a shifted `Array2` go wrong); the stale headers of the two stages' `run.sh`.
- **The pointers between facts and decisions:** his intent is an acyclic graph with the way back computed by the tool (`facts-extract.sh 'P-48+'` scans both files). On 2026-10-22 the rule was "a fact names the decision that it builds"; at 22:19 UTC that day he approved that a decision may point to a fact that it rests on; on 2026-11-24 the coordinator stated the rule backwards on the page. 28 pairs point both ways today. The check for a wrong-way pointer, promised on 2026-10-22, was never built. Which way is written is not settled with him: `evidence/pilot-review/a-words.md`.
- The sorting map, the 21 adjustments and the batch mode's draft script stay as they are, for when he takes the consolidation up again.

## What waits for him

- Nothing of the paused consolidation waits on him now.
- **The review queue waits on him: never tell him that nothing does.** 99 open items; next: 212 and 319 (needed by the switch-over), then 551, 552, 623 to 629; item 621 and row 1098 (item 616) with the batch after climb batch 36. Item 630 is withdrawn. Put none of them before the record's work is through.

## The numerals: his two steps

Step 1: the page "Numerals: words and code", https://claude.ai/artifact/Gfba5tyT2FJzPnnSrw33aC ; the review in code is his to start. Row 1148 is for that review (`AnyIntegral`'s coercion calls `z.asZZ32` and `z.asZZ64`). Step 2, the post-mortem, extends `explorations/coordinator/postmortem-2026-11-09-numerals/`.

## Owed work

- From today's record work: the coordinator's `references/record.md`, question 5, loses "or a skill" and "or the skill's part" (skill writer, cold read); the wrong sentences of the `fortress-repo` skill that the chunk writers named (`evidence/consolidation/followups*.md`), corrected from the facts; `record.py check` reports 34 `from` lines, POSITIONS-history blocks that cite held-list headings trimmed today; the five examples of `SpecData/examples/library/` run in no suite, against P-124 (a ledger row or his word); the morning's `REPORT.md` and `evidence/consolidation-of-october.md` state the 600 target and leave out "remove none".
- Drafts 70 to 76's five lines beside the skill: PLAN's 37 groups "Climb batch N, listed for his review" move to `PLAN-history.md`; the queue's head section "When each item is needed" goes; `tools/record-landing/routing.md` and `climb-batch-workflow.md`, "After the landing", step 2, lose their review lists.
- B1's three revisions (B1.17, B1.20, B1.22) to be cold-read and put on the page as drafts.
- The 12 pieces of work on the held list, which get a place in PLAN.
- The process review's own fixes: C1's rest, C2, C3, C4.
- For the skill writer, at its next task with a cold read: `delegating.md`'s tier rules; the compression of `compiler.md`, `revival-changes.md` and `interpreter.md`; F-404's clause on `worktrees.md:45`.
- From earlier checks: item 599's entry; the measure script's header; row 1089's compiled `XXX` test; the batch file's header comment; row 999's reproducer; the decision docket's contradictions.

## The live pages

- "The record's landing", https://claude.ai/artifact/9w3gB5jVsBFqceHz37UVWk , version 18, watched. "Dear Anthropic, WTF ?", https://claude.ai/artifact/3MCmj2x7GBgQrYnrG8US1U (the chart of his swearing by model version; refresh with `python3 explorations/coordinator/tools/wtf-chart.py`, then publish `<scratchpad>/wtf/page.html` to that URL), watched. Two old watches were dropped to make room (`5noPHbJmZg41UWT74HGxno`, `C6G2de9YGCQ8C8UFEEFLsr`).
- The FACTS pilot, https://claude.ai/artifact/QaiPPdhtMTmVqpujEFvg4U (source `<scratchpad>/facts-pilot/page.html`): refused. This session watches ten pages already, so it does not watch this one: read its comments with the comment tool when he says that he commented.
- The page of skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr , version 33, cleared; the next item is 96.
- The page of `fortress-repo` changes, https://claude.ai/artifact/4MiaAx2EmfK59E8d4DP9J3 , version 39; read up to change 41; the next new change is 203.
- The revival page, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 , version 45. The numerals page (above). The arrays page, https://claude.ai/artifact/7TVTSHjAtY6AvZjDztnq8q . The speed roadmap's page, https://claude.ai/artifact/1NjFC64pkL6UaTN7CtsoUc .
- The house style's reference page: https://claude.ai/artifact/FoTnH7KzXt5MtGk3tTcZ8W . After a compaction, publish a page by its URL.

## His standing orders, in the skills or held for them

- The register: plain short sentences, with contractions, halfway to ASD-STE100. Lists, not tables; numbers as K and M; each term defined where it is used; no bare label; no closing offer. On a page, "the coordinator", never "you". Replies of a few lines.
- Read the clock before writing any time, in a call of its own; give UTC and his time. No AskUserQuestion. One ask per message.
- Before putting any point to him, or explaining or defending a rule, search his words: the record, then the transcript. Where his intent and the record's words differ, check the record against his intent.
- Show him the exact words before writing a decision of his.
- The test suites are the gate: no comparison of printed output with an earlier run (P-103).
- Never try to delete a branch on GitHub from a cloud container, and never ask him or remind him of one.
- A defect found goes into the gap ledger at once, by `ledger.py`; a defect is fixed as the work goes (P-180).
- At a check-in, and in a worker-notice turn with nothing for him, reply "." alone. Put every result in the turn's final text. No new hooks.
- Launch or resume a Workflow only from a turn that a notice, a check-in or a system notice started. Agent-tool waits stay under 240 s.
- His rule of 11-18: "state what the expected failure is, then run it." Judges only read and run nothing.

## The record, the machine

- **Commits:** by named paths only (`git add -- PATHS` for a new file, then `git commit -m MSG -- PATHS`), each ending with exactly `Co-Authored-By: Claude <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB`, with no model name. Push: `sha=$(git rev-parse HEAD) && git push --atomic origin $sha:main $sha:claude/worker-brief-fable-vnnuv8 $sha:blinded-fable`, once `git log origin/main..main` shows only commits that are yours or a ready worker's.
- **After any VM restart:** check `projects["/home/user/fortress"].hasTrustDialogAccepted` in `/root/.claude.json` first, then run the backup by hand if its last line predates `uptime -s`.
- **The machine:** the base build `/home/user/fortress-wsuite` (`4b0e3abd6a`), where nobody builds or runs; `/home/user/fortress-transcripts-blinded` (the backup; the coordinating session's earlier transcript is there in two folders of parts, up to 10-08 and up to 11-07). Workers on the regular tiers. The scratchpad is `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad`.
