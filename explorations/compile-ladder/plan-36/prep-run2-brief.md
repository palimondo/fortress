<!-- The brief of the Opus worker that prepares run 2 of climb batch 36 (climb batch 36b), 2026-11-29: the steps due before its launch. -->

# Preparing run 2 of climb batch 36

Load the `fortress-repo` skill with its parts `references/records.md`, `references/committing.md`, `references/tests-writing.md` and `references/revival-changes.md`. From the `coordinator` skill read `references/batch.md` and, in `explorations/coordinator/climb-batch-workflow.md`, the sections "Preparing a batch record", "Before the launch" and "How the script is checked". You work in the main tree, `/home/user/fortress`, on `main`; commit by named paths and push after each commit, as the committing part says.

## What this is for

On 2026-11-29 the curator gave the go for run 2 of climb batch 36: the rungs F, Y, B and T of `explorations/coordinator/CLIMB-BATCH-36.md`, on the tree that run 1 landed (`61b50cd34a`). The run has waited since 2026-11-24. The record's "Before the launch" and the post-batch review, `explorations/reviews/batch-36-review.md`, "The steps due before the batch after", name what comes before the launch. The coordinator launches the run when you are done, so the work must leave `main` ready: its head is the run's base.

## What to do, in this order

1. **Find the state of the review's seven due steps,** each from git and the tree: done, done in part, or not done, with the commit or the file that shows it. Steps 1 and 2 (the landing's own steps, the record-landing workflow for run 1) are the coordinator's: only report their state. Step 5, the base build, is not yours: the coordinator has it built after your last commit.
2. **Step 7, the script and the manual** (the review's process findings 1 to 5 and 7): make the changes that the review asks of `explorations/coordinator/climb-batch-workflow.js`, its manual and `tools/batch-measures.py`, each as small as the finding needs. Check the script as the manual's "How the script is checked" says.
3. **Step 3, the record's corrections,** where not done: the ledger's rows through `ledger.py`; the test's `Both` case moved into an expected failure, by the skill's rules for a test (this is the one edit outside `explorations/`; say so in its commit message, and run that test and its new expected failure through the harness).
4. **Step 4, the routing that no list holds yet,** where not done.
5. **Step 6: read run 2's sections again on the landed tree**: sections F, Y, B and T and "The rule the rungs keep, and how they meet" of the batch record, with the review's Part 5 (F's citations of `changes.tex`, its two `asFloat` coercions and `OneLibraryDot`; Y and the `assert` crash). Correct in the record what the landed tree made false: a line number, a name, a row, a count. Check every key of the rungs' briefings with `facts-extract.sh --check` on the tree as it is. Change no rung's scope and no fork's default; if the landed tree makes a rung's task wrong or a default unsound, stop that item and report it.
6. **The generator's block for `--run 2`,** checked and spliced, as the manual's "Before the launch", step 4, gives it (`explorations/compile-ladder/plan-36/manifest/`), then `node explorations/coordinator/tools/workflow-scenarios.js` on the spliced script. Commit and push.
7. `git status --porcelain` must print nothing in the main tree when you end. Other workers of this session commit files under `explorations/` to `main` while you work: leave their files alone, and push only your own commits by the committing part.

Launch no batch and build no base. Run no whole suite and no stage of the gate.

## Your report

Your final message: the state of the seven steps; what you changed, by commit; each thing in run 2's sections that the landed tree made false and how you corrected it; anything that should stop the launch; and the full hash of `main`'s head after your last commit. Keep every wait under 240 seconds.
