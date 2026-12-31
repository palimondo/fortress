<!-- Where each text stands on 30 December 2026 that tells an agent of our workflows what to do: in a script, in a file, in a batch's record, or typed by the coordinator at the launch; with its size, who may change it, and who sees a change. Of the standing text of the workflows in use, about nine tenths lie in files already; what lies in no file are the briefs of the batch's planner, of its Fable review and of the review after the landing, four messages of the record landing, and a copy of the batch's record inside the script. -->

# Where does each prompt stand today?

Measured on `main` at `6d59180351`, in characters. "Text in the script" counts the sentences that an agent gets, without the program, its comments and its log lines.

## The climb batch

- **The roles** (worker, skeptic, judges, gather, gate, record, review, repair, landing): 15 files, `explorations/coordinator/batch-roles/`, 80K. Out of the script since 23 December (`b85d964e26`, word for word; `e26f6a9bd4`, written anew).
- **The message** that the script makes: 3K of its own text. It names the role's files, gives the values of the run, and says how to wait.
- **The forms of the results:** 6K of descriptions, such as "each red line that you have shown to be no fault, by its number".
- **The batch's own block:** 58K of rung sections and lists, which a generator copies from `CLIMB-BATCH-46.md` (72K) into the script. So a rung's section stands in the record and in the script, and the worker gets the script's copy.
- **The manual,** `climb-batch-workflow.md`, 34K: for the coordinator and the planner.
- **The planner** has four texts: its role file (3.5K); the manual's "Preparing a batch record" (8.8K, mostly rules from single cases, with climb batches 9, 26, 35, 37, 38, 40, 42d and 46 named in it); the `coordinator` skill's "Planning it" (3.7K); and the brief that the coordinator types at the launch (2.9K and 4.2K for the two runs of climb batch 45). For climb batches 37 to 41 that brief lies in a file, `explorations/compile-ladder/plan-<N>/planner-brief.md`. Since then it is only in the transcript.
- **The Fable review of the plan** has no standing text. The coordinator types its brief (3.2K for climb batch 45). Files exist for climb batches 39 to 41.
- **The review after the landing** has a list of questions in the `coordinator` skill, which says "As long as no file holds the reviewer's brief, ask for". The rest is typed (3.2K and 3.4K for climb batches 45 and 46).

**Who changes them, and who sees it.** The coordinator, by the curator's words of 19 December ("fully delegated to the coordinator", `ac255df2-8712`). One page showed the roles as they stood on 23 December at 18:45. Since then 32 commits changed the role files and 22 the manual. No page shows these. What is typed at a launch, nobody sees but its worker.

## The record landing

- **Nine briefs** in `tools/record-landing/`, 80K.
- **In the script:** 12.6K. Four stages have their whole instruction there: Land, the same stage after a stop, Push, and the revival page. So has the message to the two drivers that only run a command and wait.
- **Changed by:** its README says "The briefs change only at the curator's yes". From 2 to 4 December eleven commits marked "Proposal of the coordinator, not approved" went in before that yes (`reviews/process-map-2026-12-19.md`).

## The others

- **Clarity workflow** (`tools/record-clarity/`): seven briefs, 51K; 1.2K in the script. Its README names nobody whose yes a change needs.
- **Ledger pass** (`tools/ledger-pass/`): five briefs, 19K; 1.1K in the script. "Change a brief only at the curator's yes."
- **Ledger clarity** (`tools/ledger-clarity/`): three briefs, 6K; 0.1K in the script.
- **Orientation** (`tools/orientation/`): nine briefs, 15K; 2K in the script.
- **PLAN's consolidation** (`tools/plan-consolidate/`): nine briefs, 47K, for one finished job.
- **The skill writer and the cold reader:** two files, 8K.
- **The inventory and the annotations** (`.claude/skills/coordinator/scripts/`): four files of prompts and guides, 30K; a part of the annotations' text is in Python (`annotate/instruction.py`).
- **Workflows for one study** have everything in the script: 7K in the ledger study's, 20K in the one that rewrote the skills, 7K in the one on failures.

## Above them

`CLAUDE.md`, 2K. `fortress-repo`, 298K without its list of sources; its first page is 33K. The `coordinator` skill. A change of a skill goes through a writer, a reader who has not seen it, and an item on a page. The pages lack 28 and 29 December (`HELD.md`).

## The sums

The standing text of the six workflows in use: 285K in files, 27K in scripts.
