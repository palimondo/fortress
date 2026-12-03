<!-- The brief of the Opus worker of the night of 2026-12-04 who brings the five drafted corrections of the landing workflow onto main's head, makes the landing one run again, and builds the trial of the curator's three replay tests and a replay of the last landing, on the local branch workflow-corrections-draft. -->

# The landing: one run, and its trial built

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first, then `GOAL.md` beside it. Tier: Opus, effort xhigh.

## The problem

After each climb batch lands, the record-landing workflow (`explorations/coordinator/tools/record-landing/`, its README) brings the record in line with the landing, then runs the orientation update (`tools/orientation/`) and the skill writer on `fortress-repo`. Three of its failures are on file, and the curator kept three replay tests for them: the plan of the consolidation, `explorations/coordinator/record-consolidation-plan.md`, "Where the recap stopped", its last two bullets; the correction map, `explorations/coordinator/process-engineering/workflow-correction-map-2026-12-02.md`, "Part C" and "Findings, sorted". Five corrections were drafted and checked against that map: `process-engineering/workflow-correction-drafts-2026-12-02.md`, as five commits on the local branch `workflow-corrections-draft` in the worktree `/home/user/fortress-workflow-drafts` (head `f211abe77`, base `e0864b6fa`). They were never tried on the tests.

Two decisions of the coordinator, taken: the landing is one run again (`explorations/coordinator/overnight-2026-12-02/QUESTIONS.md`, "The coordinator's to decide", item 8, from the curator's words quoted there); and the drafts' question 1 takes option (b), the threshold of 600 falls with the cut to 600 that the curator dropped. Test 3 runs from the range that starts where the previous landing's ended (the same file, item 11).

## What you do, on the branch, in the worktree

1. Bring the branch onto `main`'s head. `main` has changed some of the drafted files since the base (the citation sweeps): keep `main`'s changes and the drafts' together. Run the tools' tests (`cd DIR && python3 -m unittest test_NAME`, each `test_*.py` under `explorations/coordinator/tools/`).
2. Take option (b) of the drafts' question 1 in the three passages it names.
3. Make the landing one run: the stages from the orientation update on follow the land in the same run, as the `coordinator` skill's `references/batch.md`, "The landing", step 4, already says. Keep a way to run those stages alone, by an argument, for a landing that already landed: the landings of climb batches 36b, 37 and 37b skipped them. Bring the script's header, its `meta` and the README in line. Parse the script as the Workflow harness does (the body of an async function, `export const meta` made `const meta`, with `args`, `agent`, `pipeline`, `parallel`, `phase`, `log` and `workflow` as parameters) and run it with stubbed agents: one landing, one replay, one run of the late stages alone.
4. Build the trial of the three tests, the cheapest way that tries the stages each test exercises, with the branch's briefs, on the inputs of the landing it replays: a Workflow script, one arguments file per test, so that the three run side by side, and its agents blind to the expected result. The scripts' constants point at `/home/user/fortress/...`: the trial's copies point at the worktree's briefs. Nothing in the trial lands, commits on `main`, writes the main tree or pushes. Write each test's expected result, from the plan and the map, in `explorations/coordinator/overnight-2026-12-04/trial/expected.md` on `main`, which no trial agent reads. Parse and stub-run the script.
5. Prepare a replay of the newest landing, climb batch 37b's, through its judge, with the branch's briefs (the replay mode, `at`, of the README), so that a judge can read what a landing written by the corrected workflow puts into FACTS against `GOAL.md`. Write its arguments file beside the trial's.
6. Commit on the branch; never push it. Commit `trial/expected.md` and your report on `main` and push.

## Your report

`explorations/coordinator/overnight-2026-12-04/reports/L01-landing.md`: the branch's head and its commits; each change with its file; the tests' results; for each of the three tests and for the replay, the launch call (`scriptPath` and arguments file), what it runs, its estimate in tokens written, and where its output lands; your decisions.

## Your final message

The branch head; the four launch calls, one line each; the tools' tests, one line; the decisions, one line each.
