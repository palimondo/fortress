<!-- The brief of the Opus worker that checks each drafted workflow correction against the item of the correction map that it answers. -->

# The workflow corrections' drafts, checked

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You check; you change no draft.

## The problem

A worker drafted five corrections of the record's workflows, as commits on the local branch `workflow-corrections-draft`, in the worktree `/home/user/fortress-workflow-drafts`, and described them in `explorations/coordinator/process-engineering/workflow-correction-drafts-2026-12-02.md` on `main`. Its brief: `explorations/coordinator/overnight-2026-12-02/briefs/26-workflow-drafts.md`. Each draft answers an item of `explorations/coordinator/process-engineering/workflow-correction-map-2026-12-02.md`. They are the coordinator's proposal, for the curator.

## What you check, per draft

- It does what its map item says, and no more: read the item and what it cites, then the diff (`git -C /home/user/fortress-workflow-drafts show <commit>`).
- It keeps every decision of the curator that it touches: name each, with its source in the record (`explorations/coordinator/tools/facts-extract.sh`, the held list, the record-consolidation plan).
- It changes nothing that the brief puts out of scope.
- The report shows its changed words exactly as the commit has them.
- For `evidence.py`: its new test fails on the branch's base and passes at the head; the tools' tests pass in the worktree.

## The report

Add a section "The check" at the end of the drafts' report: per draft, holds or fails, with the evidence; for a failure, what is wrong and the fix that it needs. Commit and push on `main`.

## Your final message

First line `HOLD <n> of 5`. Then each failure, one line each, with its fix.
