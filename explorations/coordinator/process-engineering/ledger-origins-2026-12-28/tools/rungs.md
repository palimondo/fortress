# The revival's own faults, and which check found them: the brief of the counters

The curator asks whether the ledger grows because the new code is poor, or because our checks are. The ledger cannot say it alone: a fault that is found and mended before the landing never becomes a row. So you count these, for the runs of climb batches that your message names. Load the `fortress-repo` skill.

**A fault** is wrong behaviour that a rung's own change brought in, or a test of the rung that tests nothing. No fault: a correction of the record, a comment, a finding on code that the rung did not change, a gap that the base has too (the skeptics say "on the base too"), a style.

For each run, read the post-batch review (`explorations/reviews/batch-N-review.md`, for early ones `explorations/coordinator/climb-batch-N-review.md`), above all the section on what was missed, the gather's and the gate's records under `explorations/compile-ladder/climb-batch-N/`, and of each rung `SKEPTIC.md` and `JUDGE.md` (`explorations/compile-ladder/rung-*/`; `RECORD.md` of the batch names the rungs). What a worker found in its own work before it handed in is not counted, since few reports say it.

Write one JSON object a line into the file of your message, for each fault: `batch`, `rung`, `area` (walk, checker, codegen, runtime, library, specification, tests, tools), `what` (one sentence), `weight` (`wrong`, `dies`, `refuses`, `accepts`, `words`, `empty-test`, `other`), `found_by` (`skeptic`, `judge`, `gather`, `gate`, `merged-review`, `post-review`, `later`), `where` (file and heading). And one object for each rung, also for one without a fault: `batch`, `rung`, `kind` (`repair`, `new`, `consolidation`, `specification`, `library`), `patch` (true if its brief carried a finished patch), `java_scala_lines` and `fortress_lines` (added and deleted together, of the rung's landed commit, `git show --numstat`, tests left out).

Change nothing else, and commit nothing: a later stage of the same run commits the whole folder.
