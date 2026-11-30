<!-- The brief of the Opus worker that prepares run 2 of climb batch 37 (climb batch 37b), 2026-11-30: the steps due before its launch, after run 1 landed. -->

# Preparing run 2 of climb batch 37

Read `explorations/compile-ladder/plan-37/prep-run1-brief.md` first: its skills, its rules and its form hold here, for run 2 (rungs W, L, U and N of `explorations/coordinator/CLIMB-BATCH-37.md`), on the tree that run 1 landed (`5e0ff14a7a5089b5708c9e8327371f599d54a515`). The post-batch review of run 1 is `explorations/reviews/batch-37-review.md`; its "The steps due before the batch after" names what comes before the launch. Run 2 launches when you are done, on the curator's go of 2026-11-29, so the work must leave `main` ready: its head is the run's base.

The record-landing workflow for run 1 runs beside you. It writes FACTS, POSITIONS, their histories, INDEX, PLAN, PLAN's history, the review queue and the ledger: **write none of those**, and leave the review's routing (its step 2) to it.

What to do, in this order:

1. **The script and the manual:** the fixes that the review's process findings ask before the next launch, each as small as its finding needs, checked as the manual says. Leave to the coordinator what belongs to the coordinator's skill.
2. **The record's plan for the parser folder** (the review's step 3): the record lists, for after rung P, the removal of `env.sh`'s sweep of the parser folders and of `harness-one.sh`'s private temp dir; a JVM that `timeout -k` stops skips its shutdown hooks and still leaves its folder, so correct that plan in the record.
3. **The routed work that names "the next rung that edits the library or its tests"** (the review's step 4): do not widen rung N, which is the fullest; if it is a line or two in a file that N already edits, add it to N's section and its lists, and otherwise say in the record that it stays on the list for the batch after.
4. **Read run 2's sections again on the landed tree** (the review's step 5 lists what moved: L's and U's lines in `changes.tex`, `preamble.tex:110` now `:111`, `strToFloat` now at `:4864-4870`; W's and L's code lines did not move). Correct in the record what the landed tree made false, check every briefing key (`lists37.py`), change no rung's scope and no fork's default, and take out, with its line in "Left out" and in the generator's lists, a row whose task the landed tree made wrong.
5. **One line in run 2's "What every agent reads first"**: the worker skill's update for the last two landings has not run, so some of its passages still name the conversion `asFloat` (`revival-changes.md` and `library.md`, `compiler.md`), where the tree has the getter `asRR64` on the eight number types (F-324); and name the entries F-412 to F-416 for what run 1 built. Put it where the generator takes the intro from, so that the block carries it.
6. **The gate's comparand** from run 1's gate (`explorations/compile-ladder/climb-batch-37/gate/`: 3,808 tests; step 7's list of 287), and the record's cost line repriced as the review's step 6 gives it.
7. **The generator's block for `--run 2`,** checked and spliced, then `workflow-scenarios.js` on the spliced script. Commit and push; if the session's permission check refuses your push, do not try again: say so in your report, and the coordinator pushes.
8. `git status --porcelain` must print nothing in the main tree when you end.

Launch no batch and build no base. Run no whole suite and no stage of the gate. Your final message: what you changed, by commit; each thing in the record that the landed tree made false and how you corrected it; any row taken out; anything that should stop the launch; and the full hash of `main`'s head after your last commit. Keep every wait under 240 seconds.
