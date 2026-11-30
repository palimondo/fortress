# The present system against the clean-run design

## The verdict on the claim

No, not "basically". The present system has the design's outline: a core that every agent loads, parts and slices of the record fetched by need, decisions kept apart from facts, expected failures that a machine reads, and one worker with one worktree for each task. It does on purpose the reverse of what keeps the design small: its limits do not refuse, nothing solved or corrected is deleted, and reports are kept. It also has no counterpart of the design's centre, a short project map of where the project stands that every agent loads.

Of the 25 rows: 1 same, 1 same but not enforced, 1 stronger, 20 partial, 2 opposite, none absent.

## The 25 rows

The rows are a list, not a table, so that they read on a phone. Each gives the verdict, where the counterpart lives, and the difference.

1. **Partial.** `CLAUDE.md` and `fortress-repo`'s `SKILL.md` (every agent); the parts and `facts-extract.sh` (by need); the history files and the reports (detail). The archive is on `main` and is searched by default ("search the record", `index:`), and the coordinator loads the middle layer whole.
2. **Partial.** `coordinator`, `references/record.md`, "What an entry is"; `records.md`, "The gap ledger". The only limits are for one entry (600 characters, "a check, not a cap") and one ledger row (1,200). No file and no whole has one. 311 of 348 FACTS entries pass 600, and the median is 1,198, twice the check.
3. **Partial.** `CLAUDE.md`; `fortress-repo`'s `SKILL.md`. Every agent gets the goal, how a program runs and where each part is. It does not get the state of each area, what microGPT still needs, or the decisions in a line each. Those are in PLAN, the boot note and POSITIONS, which only the coordinator reads.
4. **Partial.** `fortress-repo`'s `interpreter.md`, `compiler.md`, `library.md` and `specification.md`; FACTS's seven sections; the ledger's fifteen. One area's knowledge is in three files with no fixed sections. The citing is stronger than the design's: an entry names its test and its report section.
5. **Partial.** `POSITIONS.md`, 107 entries, one line each; `POSITIONS-history.md`. An entry gives the decision, why, and what it requires, at about 1.1K characters. By rule it holds no status. What would reverse a decision is written only for a change of the specification (Appendix I, `decision-record.md`).
6. **Stronger.** `tests-writing.md`, "How `XXX` works"; the gap ledger; `ledger.py landing-check`. The harness turns an `XXX` test red when its defect is fixed, and the landing check ties tests, rows and commits. But closed rows stay: 523 of 1,171, in a file of 888K characters.
7. **Partial.** `fortress-repo`'s `SKILL.md`, "The parts"; `coordinator`'s `SKILL.md`, "The boot". A worker on walk loads about 150K characters of skill, near 38K tokens, the design's upper end. The coordinator's light boot is about 330K characters by my count, and the full boot 590K tokens.
8. **Partial.** `references/delegating.md`, "What a brief holds"; the rung sections of `CLIMB-BATCH-<N>.md`. The rules say what a brief holds and withholds. It has no fixed parts and no length limit, and what to load is left to the worker on purpose.
9. **Partial.** `references/batch.md` (a rung has its own worker, worktree and `wip/` branch); `SKILL.md`, "The boot". Workers match. The coordinating session is the reverse: one long session, compacted, with a boot after each compaction that a hook checks. No agent has a token stop.
10. **Opposite.** `records.md`, "What every report holds" and "Writing to the record"; `explorations/compile-ladder/`. The report is a file in the tree and the home of the detail: a FACTS entry points to its report section. 213 rung folders and 56 batch folders are kept, 48 MB.
11. **Same, not enforced.** `record.py check --base`, run before every commit (`record.md`, "Reading and writing"); `ledger.py`. The script lists the entries over 600 and exits 0; its source says "reported, never refused". Only the ledger's tool refuses. No git hook checks a size.
12. **Partial.** `fortress-repo`'s `SKILL.md`, "Rules for every task"; `tests-writing.md`, "How a defect is recorded"; `committing.md`. The test comes first, as in the design. The comment at the code is ruled out ("not in source comments"). The prose is added to the test, not written only where no test can hold the fact.
13. **Opposite.** `record.md`, "A consolidation"; `records.md`, "The gap ledger"; the history files. A pass runs at each landing, but its dispositions are keep, reword, reorganize and investigate. None deletes. A fixed row is marked `FIXED` and kept, numbers are permanent, and the history is in the tree.
14. **Partial.** `records.md`, "POSITIONS and FACTS"; `record.py set`. The wrong entry is rewritten in place and carries no "corrected" note, as in the design. The tool copies the old line and its provenance to the history file in the same commit, on purpose.
15. **Partial.** `INDEX.md`, 718 lines; `record.md`, "A consolidation"; the branch `transcripts-blinded`. The index exists, at about 560 characters a line. The distilling is repeated, not done once, and only the transcripts have left `main`.
16. **Partial.** `SKILL.md`, "Fortress as a language"; `references/revival-changes.md`, kept by the orientation workflow. This is the nearest match to the Fortress card. It is about 10K tokens against 6K. It cites P entries and ledger rows, not one test for each point. It mixes the language's rules with this tree's departures, which the card excludes.
17. **Partial.** `references/library.md`, "Designing a change". The habit is a rule: "study how the library already does the same kind of thing". No index by construct exists, and some of the team's tests and examples are marked "do not copy".
18. **Partial.** The `doc:` and `map:` queries of `facts-extract.sh`; `map/spec-to-implementation.md`; `research/extracts/`. The specification is read by heading with a tool, and ten extracts of papers and talks are written by hand. Nothing is generated, and the library has no index of declarations.
19. **Partial.** `SKILL.md`, "Rules for every task"; `tests-writing.md`, "The order". Running before reporting is stronger here: test first, seen to fail, seen to pass, through the harness. The second half is the reverse on purpose: walk has no static types, and the reference is the specification and the curator's decisions, never walk's output.
20. **Partial.** `references/batch.md`, "The roles" and "The landing", step 3. A skeptic checks every rung "against the library's way", among other checks, and fixes. No agent reviews idiom only, and a changed model line goes to the curator.
21. **Partial.** `coordinator`'s `SKILL.md`, "The curator's role and decisions", "An ask" and "Pages"; the gate's `summary.txt`; the revival page. The curator gets one line for each landed decision, one ask at a time, and a gate table by suite. There is no reading target and no weekly page. The curator decides only consequential decisions; the rest land with a default and wait in the review queue, now 384K characters.
22. **Partial.** POSITIONS P-37; `batch.md`, "The checker count and the distance"; the ladder in `plan-38/probes/ladder.md`. The decision has measures, reported at each gate, and since 30 November the ladder: 8 of 53 programs run compiled. No test that would reverse it is written.
23. **Partial.** `records.md`, "What every report holds"; `tests-writing.md`, "How a defect is recorded"; `record.md`, the six questions; `coordinator`'s `SKILL.md`, the sorting of findings. The rules route a finding, but in four files and two roles, and to several homes at once. "Write nothing" is not an outcome, and only a ledger row can be full.
24. **Partial.** `record.md`, "A consolidation" (its quiz); the orientation workflow's regression quiz; cold reads; `batch.md`, "The landing", step 3. These test a rewrite of a text or one batch. Nothing tests the arrangement, and `analysis.md` says: "Design no elaborate evaluation."
25. **Same.** `cloud-container`, `references/machine.md`; `session.md`, "Long commands". A Workflow run starts two agents at a time. A worker beside a batch runs one JVM command at a time and waits for 6 GB free. This is the tool's limit and a memory check, not a stated limit.

## Notes on the rows

**Rows 2, 11 and 13: size.** The post-mortem of 24 November says it in its own words: "No rule on length was enforced: the checks print lists, the one hold covers only growth, and no stage had the job of cutting." New entries arrived at a median of 1.2K, because a worker is told to "spend no effort on the entry's wording". The pass after it made 342 rewrites in 16 runs, added 5K, and brought 2 entries under 600.

The missing cap is also a decision. The post-mortem quotes the curator on 29 September: "the target token count is, is not the important thing. Important thing is the fidelity of the record." On 24 November the curator rejected the proposal to split the index and trim FACTS. So on size the present system is not the design left unenforced. It chose fidelity, and the design chose a budget.

**Rows 3 and 7: the whole.** The pieces of a project map exist, all in files that only the coordinator reads:

- PLAN's "Where we stand" is 6.5K characters.
- The boot note's "Where the work stands" holds the ladder and the first errors by model lines.
- POSITIONS' 107 bold titles are 14.8K characters together, about 3.7K tokens. That is one line for each decision.
- FACTS' 348 titles are 66K characters.

The territory map's README is the survey of 16 September. `compiler.md` warns that a status in the map's notes can be stale. `batch.md` asks each landing to count how many briefed agents read the mission briefing at all.

**Row 5.** A POSITIONS entry must be "the smallest text from which a fresh worker or coordinator ... decides right". So it carries the reason and the pointers. The design puts those in a record that is fetched only when an agent is about to contradict a map line. An open question here is not a decision record with the status "open". It is a review-queue item.

**Row 10.** The design can discard a report because its findings have gone to their destinations. Here an entry is a summary that "says when the report is needed". So the reports cannot leave without a change to what an entry is.

**Row 16.** The orientation workflow's admission test is "the wrong default, the correction, the mistake it prevents". That is the card's form. The design keeps the card true by making each example a test. Here a workflow rewrites the part after each landing, with a regression quiz.

## What the present system has that the design has no place for

1. The protocol for the curator: asks with a default, holds, the review queue, the held list, pages for a phone, quiet times, the profile. It is for a reader on a phone who decides by dictation.
2. Whose word a line is: the history files with the dictated words, the mining workflow, the reminder hook. It stops the coordinator's proposal from standing as the curator's decision.
3. A method for a fork: the team's later word, the three principles, the nine steps. It settles a design question from the team's sources without redesigning the language.
4. The gap ledger as a bug tracker: contested rows, bounded rows, rows with no test. It holds what no test can fail on.
5. The specification kept true: Appendix I, the `\revision` callouts, the way back. The text then claims no more than holds.
6. The batch: skeptic, judge, merged-diff review, gate, repair round, reserved points. It checks a worker's result before it lands.
7. Surviving the platform: the 13-hour stops, check-ins, the transcript backup, a rolled-back disk, a lost container, the boot note.
8. Model tiers and spend: which tier writes what, the model check, tokens written, the cache's life.
9. Skill upkeep: the skill writer, cold reads, `sources.md`, the pages of landed changes, the baseline interview.
10. Post-mortems and archaeology from the transcripts. They find why something went wrong.
11. Depth of procedure: caches, seeded worktrees, the old code, the harness. The design gives this 15 lines a sheet, and names it as a place where its rule will fail.
12. Authorship and attribution: no credit claimed, the third-party port, models named by tier.

## The differences that bear on the two problems

**The record that a session must load has passed 500K tokens.**

- One reader must hold the whole. The design has no coordinator: no agent loads more than the map and two sheets, and the human sets the order of tasks. Here the coordinator reads POSITIONS whole and the FACTS that it cites at every boot, and FACTS whole at the first landing. The load comes from the role as much as from the files.
- The form of an entry. An entry must let a reader act without the report, so it runs to 1.2K characters. A sheet line is 40 to 60 words, and the reason lives elsewhere. 348 facts at 60 words are about 30K tokens, which fits the design's twelve sheets. The number of facts is not the problem. Their length is, and who loads them.
- Placement adds. A finding lands in a test, an entry, a report section, often a ledger row and a sentence of `revival-changes.md`. In the design it lands in one place, and a test or a comment takes the place of prose.
- Nothing leaves. 45% of the ledger's rows are closed and kept. The three history files hold 6.5 MB. The design deletes, and trusts git.
- No limit refuses, by the curator's choice of fidelity.
- PLAN (287K characters), the review queue (384K) and INDEX (404K) are live files too, with no limit. The design has no backlog file: a report carries at most two questions, and a growing queue is its sign that the limits are wrong.

**An agent started without the record never sees the whole.**

- The every-agent layer, about 6.5K tokens, says how the system works and how to work. It does not say where the project stands.
- The worker is kept narrow by rule: a brief holds "what only you know", and a worker "loads no part" of the coordinator skill.
- So the whole lives in one context, the coordinator's. Each boot rebuilds it from files written to be searched, not read. Without the boot, nothing small is left that holds it.
- What is missing is one file of 10K tokens or less that every agent loads, built from the pieces listed under rows 3 and 7, with the design's rule that only the curator changes it. The design names the cost itself: the curator's reading time, and "a short map that is confidently wrong is worse than none".
