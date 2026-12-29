# The revival's own faults, and which check found them: the brief of the counters

The curator asks whether the ledger grows because the new code is poor, or because our checks are. The ledger cannot say it alone: many a fault of ours is found and mended before the landing and never becomes a row. So we count these too. Load the `fortress-repo` skill, and read its part `records.md`, "The gap ledger", for what a row is.

**Most of the count exists, and is paid for.** This prints, for each climb batch, its rungs, the faults that a count of 25 December found, and the section of the batch's review that lists what was missed:

    python3 FOLDER/tools/pool.py BATCH ...

That count left out the rungs whose worker was given a finished patch, and climb batches 17, 43, 44 and 46. You bring each fault into one form, and add what is missing. Take the review's words as they are. Open a report only for a batch without that section, or where the words don't give the check that found the fault. Then read of `explorations/compile-ladder/<name of the rung>/SKEPTIC.md` and `JUDGE.md` what was found and what was repaired, not the whole. **For climb batches 13, 24 and 35** read the skeptics' reports as well, for each rung, and mark each fault that the section lacks with `extra: true`. They show how much such a section leaves out, so that the early batches can be held against the late ones, whose faults come from the reports. Climb batch 46's review and the gate's `JUDGE-gate.md` under `climb-batch-46/` hold the rest.

**A fault** is wrong behaviour in the code that a rung wrote, or a test, tool or step of the gate made by the rung that is wrong or tests nothing. The curator's rule: "We wrote it, it has a bug in it, it's ours." So a hole that the base had too is a fault of the rung where the rung wrote that code anew, and none where the code only stood beside its work (the skeptics say "on the base too" of both). No fault: a correction of the record, a comment, a style, and what a worker found in its own work before it handed in.

Write one JSON object a line into the file of your message, for each fault:
- `batch`, `rung` (its letter, or empty for the merged code), `code` (its number in the pool, if it has one)
- `what`: one sentence
- `area`: walk, checker, codegen, runtime, library, specification, tests, tools
- `weight`: `wrong`, `dies`, `refuses`, `accepts`, `words`, `empty-test`, `other`
- `found_by`: `skeptic`, `judge`, `gather`, `gate`, `merged-review`, `post-review`, `later`. The first four and `merged-review` come before the landing.
- `row`: the ledger row that holds it, if one does: a fault that is found and put off gets its row
- `extra`: only as above

If one entry of the pool names several faults, write each, with the same `code`. If an entry of the pool is no fault by the words above, leave it out and name its code in your answer. Change nothing else, and commit nothing: a later stage of the same run commits the whole folder.
