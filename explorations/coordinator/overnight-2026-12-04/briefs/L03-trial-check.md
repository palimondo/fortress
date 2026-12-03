<!-- The brief of the Sonnet checker of the night of 2026-12-04 who reads the trial of the landing workflow's corrections on the curator's three replay tests and rules each test passed or failed. -->

# The landing's trial, checked

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first. Tier: Sonnet, effort high. You check; you change no brief and no tool.

## The problem

The corrected landing workflow, on the local branch `workflow-corrections-draft` (worktree `/home/user/fortress-workflow-drafts`), was tried on the curator's three replay tests. How the trial was built and where each test's output lands: `explorations/coordinator/overnight-2026-12-04/reports/L01-landing.md`. What each test must show: `explorations/coordinator/overnight-2026-12-04/trial/expected.md`, and at their source, `explorations/coordinator/record-consolidation-plan.md`, "Where the recap stopped", and `process-engineering/workflow-correction-map-2026-12-02.md`, "Part C". In short: replayed on climb batch 36b's landing, the three `asFloat` passages of the orientation are flagged; on the landing of 2026-11-17, the passage that cites R-1052 is removed or corrected, not turned into a workaround; on the correction of 2026-11-30, the `reflect` passage that rests on R-307 is flagged.

## What you rule

For each test: passed or failed, with the lines of the trial's output that show it. For a failure: the stage and the brief that let it through, and the smallest correction of the brief. Also note anything the trial's agents did against `GOAL.md`, gates 2 to 5, even where the test passed.

## Your report and final message

`explorations/coordinator/overnight-2026-12-04/reports/L03-trial.md`; commit and push it. Final message: first line `PASS <n> of 3`; then each failure with its correction, one line each.
