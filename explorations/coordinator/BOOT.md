<!-- The boot note: what is in flight, for the coordinating session after a compaction, a stop or a lost container; the one question waiting on the curator, if one is; and what the session is to do next. Rewritten whole when the curator asks if the session can be compacted, and pushed before the answer (the `coordinator` skill, "The boot"); not written between those points; the earlier notes are history, in postmortem-2026-09-19/held-list.md and in git. Read at boot after PLAN.md's first section, before HELD.md. Its own home since 2026-10-12, at the curator's word. -->

# Boot note

**State at 21:50 UTC on 2026-11-29** (22:50 his time), written whole before a compaction that he asked for at about 21:08 UTC: "I'm disappointed. I have to keep re-explaining you things. Context management is not a solved problem. I want to compact you. Get ready." He said at about 21:2x UTC: "I will contact you after the batch lands. Just send me a notification when it does land." The notification went at 21:48 UTC. The session runs on Fable 5.2, at high reasoning effort. Boot by the skill's section "The boot", every step. Check-ins armed: `trig_01Nm6e4FyyR4uvqGiJarMCwG` (21:51 UTC) and `trig_014tmsvXTMBLZ3WM7YLpN2nX` (22:36 UTC); arm one more 45 minutes out while a worker or a run goes on.

**How the coordinator works with him. Read these before anything else:**

- Answer him first; write the record after. Do not hold an answer back behind a commit.
- Write this note only when he asks about a compaction (the skill, "The boot"), or once when work runs while he is away.
- A worker commits and pushes its own report. Write "commit nothing" into no brief for a report file.
- Before any ask, read the skill's section on the subject and his words. Put no question that they answer. Search his words before explaining or defending a rule.
- **The worker skill is written from the facts at each landing, so it is the copy and the fact is its source: a fact never cites the skill, and the skill is never an entry's "home". A rung's report is a snapshot of its day, not a kept-current home either.** The coordinator forgot this after the compaction of 2026-11-24 and told him that entries "are held" in the skill; he had settled it before ("We have been through this").
- Weigh a result against the goal before recommending: on 2026-11-25 the coordinator recommended the whole-record run on a pilot that gained 10 to 27%, and he had to say that it is not worth it.
- Read the clock before writing any time, and write no time ahead of the clock.
- A page may hold a table. A page for him is one coherent text in the house style.

## The work now: the landing of run 2 of climb batch 36, then climb batch 37

**His go of 17:0x UTC on 2026-11-29 (dictated):** "we'll pause the consolidation of the record for now, and we concentrate on fixing low-hanging fruit ... you are authorized to run and fix stuff, and we need to do house cleaning, all the small chores, fixes. Do have a go for Fable reviews and launching batches. The second batch, second run of the last batch, and the next one that should clear the easy low-hanging fruit bugs. ... do some cleanup before we finish the switchover".

**Run 2 of climb batch 36 (climb batch 36b) landed and is pushed: `c1e4e3085505fd88dbd7faf26002661ac19ac8c9`, at 21:44 UTC.** Launched at 17:58 UTC on the base `557de08c7d8ad1545b3a89a4169417c55df74e22`, run `wf_9048e092-ffc`; all four rungs approved (F: the getter `asRR64` in place of `asFloat`; Y: three run-time differences of compiled programs against the one library; B: the exclusive or, the nand, the nor and `majority`; T: walk's `tryatomic` passes an exit and an exception through); the push was not held. Its gate: 3,770 tests, 0 failures; the distance 0 and the checker count 0; the microGPT walk check 7 of 7 (`compile-ladder/climb-batch-36b/gate/`). No line of microGPT changed. The to-dos are swept.

**The landing's steps, in this order** (`references/batch.md`, "The landing"; say which are done when this note is next written):

1. Name each decision that landed to him in one line, in the first message after he is back, from the post-batch review's list (rung F's worker took twelve decisions, D1 to D12, among them: each `asRR64` in its type's getter block; no `asFloat` alias; a numeral gets no getter, so the bare numeral is written at an `RR64` place; the file names that hold "AsFloat" kept).
2. **The post-batch review:** one Opus reviewer, which only reads, as step 3 of "The landing" says, with the three spans for its count of tokens written: the landing work of the batch before, from `61b50cd34a` (2026-11-24 06:51 UTC) to the end of its record-landing workflow (the revival page's commit `a5ea530560`, 09:26 UTC that day); the preparation, from then to this run's launch (2026-11-29 17:58 UTC), which holds the whole post-mortem of the record; the run, from the launch to `c1e4e30855` (21:44 UTC). It writes `explorations/reviews/batch-36b-review.md`.
3. **The changes to the landing workflow, at his yes of about 21:3x UTC** ("Yes to that set, put the list into the addendum"). He asked whether merging and splitting of entries are in the record-landing workflow; they are not. One Opus worker puts this set into `explorations/coordinator/tools/record-landing/`, from `postmortem-2026-11-24-record-regrowth/ADJUSTMENTS.md` and `adjustments/tools.patch` (only these adjustments' passages, not the whole patch), and checks the script as its README says:
   - adjustment 8, a merge home: the sorter may name a merge of an entry into the entry that owns its subject, the writer writes `merge F-N into F-M`, the checker counts it as done;
   - a new clause for a split, written the same way (no adjustment holds it): the sorter may name a split of an entry whose claims answer different questions and change apart; the writer first looks for an entry that already holds the claim and moves the text there, else adds an entry, and repoints the pointers that meant the claim that moved; the checker counts it as done;
   - adjustment 9: no part of the worker skill is a home for a cut sentence;
   - adjustment 13: the run ends when the record is pushed, and the skill's update and the pages are a second run, which he said on 2026-11-24 to leave out for now;
   - adjustment 2: the growth bound and the hold on a long entry that grows go; questions 3 to 5 (history, detail, a repeat) are asked of every sentence, and only questions 1 and 2 keep a sentence past 600 characters;
   - adjustment 1: the findings clause ("change nothing that no finding names") governs a correction, not the whole pass;
   - adjustment 3: a cut passes the check when the home that its provenance names holds the sentence;
   - adjustment 10: a decision that is not consequential enters FACTS only where a reader would act otherwise without it;
   - adjustment 11: the writer searches FACTS by subject, linked or not, before it writes a new entry.
   **Left out, as he was told:** the adjustments that add reading or a second cold read (4, 5, 6, 7 and 12), since the landing costs 16% of a batch's spend, and 15 and 16, the clarity workflow's briefs.
4. **The record-landing workflow for 36b,** after steps 2 and 3, launched from a notice's or a check-in's turn, by its README, with `batch: '36b'`, the base and the landing above: only the record's run. Give it these corrections of the record, which bring it in line with the tree: F-405's clause on `GenericMethodBoundsDifferWalk.fss` (false since `a58edf89ba`: the `Both` case is now `tests/XXXGenericMethodBoundsInheritedNoMeetWalk.fss`); F-43's settled text (`postmortem-2026-11-24-record-regrowth/evidence/pilot-2/f43-settled.md`); F-367's claim that the checker refuses every open form (at `Any` it accepts, row 1012); F-114's count (135 examples, 5 in the library folder); and the twelve entries that the Fable check listed in the batch record's section 6 for run 2. Then read what it changed in FACTS and POSITIONS, and tell him of each POSITIONS change.

**Climb batch 37, the small defects: planned and checked, to launch after the landing above.** `explorations/coordinator/CLIMB-BATCH-37.md` (planner, from the triage of the ledger's 569 open rows in `compile-ladder/plan-37/triage/`) and its Fable check `explorations/coordinator/climb-batch-37-review.md` (`08f132b647`: no question for him, nothing that stops the launch, row 125 taken out): 54 rows in two runs. Run 1, climb batch 37: K (the checker), G (the code generator and the run time), A (the library's arrays, lists and strings), P (the front end and the build). Run 2, climb batch 37b, on run 1's landed tree: W, L, U, N. His go covers the launch. Before it:

1. One Opus worker reads the record again on 36b's landed tree, as the record's section 6, "Before the launch", step 2, says (rung A's sites in `FortressLibrary`, which F and B edited; K's and G's lines in `changes.tex`; for run 2, W's `Evaluator.java` and N's `FortressLibrary` and `QuickCheck.fss`; also `strToFloat`'s `asFloat` and `tests/FlatTowerRungF.fss`); fills in the gate's comparand; checks and splices the generator's block for `--run 1` (`compile-ladder/plan-37/manifest/`); commits and pushes. Its last commit is the base.
2. A base build at that base in a new worktree, `/home/user/fortress-base37`, proven by the trial seed and the old-code run (the manual, "Before the launch", steps 2 and 3). Remove `/home/user/fortress-base36b` and 36b's rung worktrees and branches' worktrees first: the disk needs 10 GiB free (11.4 GiB at 21:46 UTC).
3. The check-in file `<scratchpad>/batch37/checkins.txt`; the launch from a notice's or a check-in's turn: `Workflow({scriptPath: 'explorations/coordinator/climb-batch-workflow.js', args: {base: '<full hash>', baseBuild: '/home/user/fortress-base37'}})`; check-ins for about 9 hours, 45 minutes apart.

**Chores, to do between the landing and the launch of climb batch 37, or beside its rungs where they touch only `explorations/`:**

- The ledger's hygiene, from the six triage files and the batch record's section 8: the stale rows 297, 547, 581 and 44 closed or rewritten with their evidence; the rows whose text is wrong or whose line numbers are old; row 808's claim is too wide (only range subscripts of a shifted `Array2` go wrong); a row for the harness's misspelt key, which has none.
- Outside the batch: row 532 (`count-run.sh`'s limit), row 1117 (APL's `fill`), `env.sh`'s parser-folder cleanup once rung P lands; the stale headers of the two stages' `run.sh` on the overloading memo.
- **P-180's clause into the manuals,** by the skill writer with a cold read (`references/skill-rewrite.md`): in `references/batch.md` and the batch manual, a planner gives each rung the small open rows in the functions that it edits, and a review parks no small fix as a question without a default. The study that shows the need: `postmortem-2026-11-24-record-regrowth/evidence/pilot-review/c-defects.md` (row 808's fix was known from 2026-10-23, fenced out by a brief, put to him with no default, and dropped at a tidy-up of PLAN).
- The medium rows that would make a next batch are listed by area in the batch record's section 8.

## The consolidation of the record: paused at his word

Nothing of it is applied on `main`. What it left, all under `explorations/coordinator/postmortem-2026-11-24-record-regrowth/`:

- The pilot, twice (by the workflow and by hand), with two tests of decisions: `evidence/pilot-2/`, `evidence/pilot-workflow/`, `evidence/pilot-hand/`; the page "Consolidation pilot", https://claude.ai/artifact/PfpJL94ACCggwpp7SHKvR1 , version 3.
- His reading of the pilot on 2026-11-29 and the analyses that followed: `evidence/pilot-review/` (`a-words.md`, `b-size.md`, `c-defects.md`, `d-use.md`, the entry-by-entry review `e-part*.md`, the probe `f-index.md` with `index.apply`, its test in `evidence/pilot-index/test/`); the page "Pilot entries reviewed", https://claude.ai/artifact/XXzz3rVGpLVZxCDS8BHBGq , version 2.
- **What was measured:** a whole run would take FACTS from 426K to about 345K characters for 11M to 18M tokens, two weeks of growth (43K a week, from new entries: 157 to 339 since October, the mean entry from 570 to 1,260 characters). Reading FACTS is 2.5% of a batch's input tokens; 190 of 339 entries were read by no worker in five batches; no worker was misled by a stale entry; about 18 entries are rewritten per batch; the landing workflow takes 16% of a batch's spend. The clarity rewrite of 2026-10-22 itself grew FACTS from 139K to 222K. The ledger opened 276 rows and closed 182 in November.
- **What was judged, with its limit:** four reviewers found that for 26 of the pilot's 49 entries a kept-current home (the specification's text, a decision, a ledger row, the code or a test) holds everything, and that about 15% of the text is held nowhere else. The first count (40 entries, 5%) wrongly took the worker skill and reports as homes; he corrected it. Three tests of decisions (on the hand rounds, the workflow's rounds and index lines) gave the readers of new entries 2 to 3 points of 36 fewer each time; the traces put the losses on the readers, not on cut sentences, and cannot rule out more.
- **The pointers between facts and decisions:** his intent is an acyclic graph with the way back computed by the tool (`facts-extract.sh 'P-48+'` scans both files). On 2026-10-22 the rule was "a fact names the decision that it builds"; at 22:19 UTC that day he approved that a decision may point to a fact that it rests on; on 2026-11-24 the coordinator stated the rule backwards on the page. 28 pairs point both ways today. The check for a wrong-way pointer, promised on 2026-10-22, was never built. Which way is written is not settled with him: `evidence/pilot-review/a-words.md`.
- The sorting map, the 21 adjustments (of which the set above goes in now) and the batch mode's draft script stay as they are, for when he takes the consolidation up again. The main tree's `tmp/pilot-batch/` holds that draft's scripts, whose paths name a clone that is removed.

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

- "Consolidation pilot", https://claude.ai/artifact/PfpJL94ACCggwpp7SHKvR1 , version 3, and "Pilot entries reviewed", https://claude.ai/artifact/XXzz3rVGpLVZxCDS8BHBGq , version 2, both watched (the watches of `4AUrpHMQrqKzpezmdnNL7Q` and `NUMDZTqhHTDrdZGrgCLUrE` were dropped for them).
- "The record's landing", https://claude.ai/artifact/9w3gB5jVsBFqceHz37UVWk , version 20, watched; he has not read its sections 10 to 13, and the consolidation that it serves is paused. "Dear Anthropic, WTF ?", https://claude.ai/artifact/3MCmj2x7GBgQrYnrG8US1U (the chart of his swearing by model version; refresh with `python3 explorations/coordinator/tools/wtf-chart.py`, then publish `<scratchpad>/wtf/page.html` to that URL), watched. Two old watches were dropped to make room (`5noPHbJmZg41UWT74HGxno`, `C6G2de9YGCQ8C8UFEEFLsr`).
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
- **The machine:** the base build `/home/user/fortress-base36b` (`42d2ea546c`), where nobody builds or runs (the older `/home/user/fortress-wsuite`, the pilot's clone, the replay's clones and the hand rounds' work trees are removed); `/home/user/fortress-transcripts-blinded` (the backup; the coordinating session's earlier transcript is there in two folders of parts, up to 10-08 and up to 11-07). Workers on the regular tiers. The scratchpad is `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad`.
