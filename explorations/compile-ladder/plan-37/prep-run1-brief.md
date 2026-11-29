<!-- The brief of the Opus worker that prepares run 1 of climb batch 37, 2026-11-29: the steps due before its launch, after run 2 of climb batch 36 landed. -->

# Preparing run 1 of climb batch 37

Load the `fortress-repo` skill with its parts `references/records.md`, `references/committing.md`, `references/tests-writing.md` and `references/revival-changes.md`. From the `coordinator` skill read `references/batch.md` and, in `explorations/coordinator/climb-batch-workflow.md`, the sections "Preparing a batch record", "Before the launch" and "How the script is checked". You work in the main tree, `/home/user/fortress`, on `main`; commit by named paths and push after each commit.

## What this is for

Climb batch 37 clears 54 small defects of the gap ledger, in two runs of four rungs, on the curator's go of 2026-11-29 (`explorations/coordinator/CLIMB-BATCH-37.md`; its check before the launch, `explorations/coordinator/climb-batch-37-review.md`). Its record was written before run 2 of climb batch 36 landed (`c1e4e30855`, with its record-landing at `1bf647d7ee` and `c09dcf8ad8`). Run 1 (rungs K, G, A and P) launches when you are done, so the work must leave `main` ready: its head is the run's base. The preparation of the last run is the model: `explorations/compile-ladder/plan-36/prep-run2-brief.md` and the commits `5521aca6db` and `42d2ea546c`.

## What to do, in this order

1. **The script and the manual**: the post-batch review of climb batch 36b, `explorations/reviews/batch-36b-review.md`, names in "The steps due before the batch after" what the batch script, its manual and its tools should change before the next launch (the count stage after step 7 and not beside it; probe programs under `timeout`; the rules before a row is made `CONTESTED` and before a `rewrite` that widens a row; routed work to the list for the batch after; a FACTS pointer to the skeptic's form where the skeptic replaced the worker's; a one-library run test paired with its compile test in the gather). Make each change as small as its finding needs, and check the script as the manual says. Leave to the coordinator what the review gives to the coordinator's skill.
2. **The routing that the review's steps name and the record-landing did not make** (its account is `explorations/compile-ladder/climb-batch-36b/record-landing/diff.md`, "For the coordinator"): PLAN's lines and the review queue's head where they still name the batch before; report what you leave and why.
3. **Read the record of climb batch 37 again on the landed tree**, as its section 6, "Before the launch", step 2, asks, for run 1's rungs K, G, A and P and "the rule the rungs keep", and for run 2's sections where the landing moved a citation: the review's step 6 lists what moved (K's and G's lines in `changes.tex` down 22 lines; every line that W cites in `Evaluator.java` down 3; N's count of Appendix I's library citations 24, not 23; `strToFloat`'s line changed text; row 579 is back to `Integral`'s api alone, by the record-landing, so check that rung N's row 579 fits the row as it now stands). The check before the launch asks also for `tests/FlatTowerRungF.fss` and `Library/QuickCheck.fss`. Correct in the record what the landed tree made false. Check every briefing key with `facts-extract.sh --check` (`lists37.py`). Change no rung's scope and no fork's default; if the landed tree makes a row's task wrong, take the row out with one line in "Left out", change the generator's lists with it, and report it.
4. **The gate's comparand** filled in from climb batch 36b's gate (`explorations/compile-ladder/climb-batch-36b/gate/`), as `check37.js` asks.
5. **The generator's block for `--run 1`,** checked and spliced, as the manual's "Before the launch", step 4, gives it (`explorations/compile-ladder/plan-37/manifest/`), then `node explorations/coordinator/tools/workflow-scenarios.js` on the spliced script. Commit and push.
6. `git status --porcelain` must print nothing in the main tree when you end. Another worker commits corrections of the record and the ledger to `main` while you work: leave its files alone, and push by the committing part.

Launch no batch and build no base. Run no whole suite and no stage of the gate.

## Your report

Your final message: what you changed, by commit; each thing in the record that the landed tree made false and how you corrected it; any row taken out; anything that should stop the launch; and the full hash of `main`'s head after your last commit. Keep every wait under 240 seconds.
