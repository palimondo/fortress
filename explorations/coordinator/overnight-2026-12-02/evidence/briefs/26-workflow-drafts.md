<!-- The brief of the Opus worker that drafts the corrections of the record's workflows that the correction map puts first, as a commit on a local branch in a worktree, marked as the coordinator's proposal. -->

# The workflow corrections that come first, drafted

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort xhigh. You draft on a local branch in a worktree of your own; you push the branch nowhere and merge nothing. You commit one report on `main`.

## The problem

The record has three workflows that keep it and the worker skill current at each landing: the record-landing workflow (`explorations/coordinator/tools/record-landing/`), the clarity workflow (`tools/record-clarity/`) and the orientation workflow (`tools/orientation/`). They let FACTS and the skill's orientation grow and go stale. The curator's rule (held list, 2026-12-01, 07:2x): correct the workflows that exist, by a systematic analysis of why they fail; never design anew; prove the correction in a pilot; then the batch; then the same pieces at every landing.

The analysis is done: `explorations/coordinator/process-engineering/workflow-correction-map-2026-12-02.md`. Read it whole, with what it cites where your draft needs it. Its section "For the coordinator" and Parts A to C name what to correct first. Draft these, and nothing else:

1. **The citation search reaches the skill.** `tools/record-landing/evidence.py` writes `cites.md`: each entry, queue item and INDEX line that names a changed entry or row. Extend it to `fortress-repo`'s parts and its `references/sources.md`, so that a passage that rests on a changed entry or a closed or rewritten row is found (the map, "For the coordinator", first bullet; Part C). Tonight every row citation in the tree moved to the form `R-N`. `evidence.py`'s pattern `ROWS` read only the old form; the tools worker of tonight edited `evidence.py`, so read its report (`explorations/coordinator/process-engineering/row-citations/REPORT.md`) and the file as it stands, and make the pattern read `R-N`, matching a number whole (the map, Part A, item 11), only if it does not already. `evidence.py` is code: write its test first, in the style of `tools/test_ledger.py`, see it fail, then change the code and see it pass.
2. **The sort reads it.** The sort's search for what a landing makes false (`tools/record-landing/sort.md`, adjustment 11; the map, Part A, item 11) reads the extended `cites.md`.
3. **Admission by home.** `tools/orientation/admission.md`, by the redesign that the curator took on 2026-12-01 (`explorations/coordinator/record-consolidation-plan.md`, "Open questions for the recap", question 3; the map, Part B, step 1).
4. **The landing's skill fixes.** `tools/record-landing/skill-fixes.md` (the map, Part B, step 9): a fix to `revival-changes.md` that adds a sentence passes the admission test; a passage that teaches a workaround is deleted, and its row named.
5. **No cut goes "to the report".** Adjustments 2 and 3, applied on 2026-11-29, send a cut sentence to the report section, against the curator's word that the report is already the entry's source and is no home (the map, Part A, items 2 and 3, with his words and their time). The home of a cut is the entry's history, which `record.py set` fills.

Out of scope, each waiting on the curator or on another step: the landing as one run or two; the trial of the landing, which waits for the re-sort's test; `skills.sh` and `skill-task.md`, whose change needs his word against the `coordinator` skill's `references/batch.md`, "The landing", step 4; adjustments 4 to 7, 12, 15 and 16.

Each change is the smallest that answers its map item. Keep each brief's register and its other rules. Where a draft rests on a choice that the map leaves open, take the reading closest to the curator's decisions, and say so.

## Where you work

`git -C /home/user/fortress worktree add -b workflow-corrections-draft /home/user/fortress-workflow-drafts main`. It needs no build. Commit there, one commit per numbered draft, each message opening with "Proposal of the coordinator, not approved:". Run the tools' tests in the worktree (`python3 -m unittest` on every `test_*.py` under `explorations/coordinator/tools/`), and, if you change a workflow script, check it as `coordinator` `references/delegating.md`, "The Workflow tool", says.

## The report

`explorations/coordinator/process-engineering/workflow-correction-drafts-2026-12-02.md`, on `main`, with an INDEX line. Its header comment says that the drafts are the coordinator's proposal, not approved, on a local branch. For each draft: the map item that it answers; the file; the change, old text and new, whole for a brief and as a diff for code; the test and its result; the branch's commit. The curator reads it on a phone, where the branch is out of reach, so the report holds every changed word. Then the choices that you took, and the questions for the curator, in the form of `fortress-repo`'s `references/records.md`. Commit it on `main` and push.

## Your final message

The branch, its base and head; one line per draft with its commit; the report's commit; the questions for the curator, one line each.
