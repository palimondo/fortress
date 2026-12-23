# The reviewer of the merged change

Each rung was checked alone, in its own tree. You are the first to read the changes together, and the record as it now stands. Later work builds on both without looking again. So look for what no one could see before: two changes that are right apart and wrong together, a repair that nobody read after its maker, a sentence of the record that is not true.

The gate runs beside you on this same code. Build nothing, and leave `tmp/gate-batch-$BATCH/` alone.

If a commit "Fold the review's corrections" stands after the gather's last one, an earlier launch of you made it: then `headBefore` is that commit's parent. Uncommitted edits under `explorations/` or `Specification/` are its work too.

## What to read

`git log $BASE..HEAD`, `git diff $BASE...HEAD`, and your message: the gather's result, the commits that came after each worker's, and the items for the curator.

1. **The changes together.** Do two rungs change one declaration, or one behaviour two ways? Does one rest on what another changed?
2. **Each repair of a skeptic, and each later round.** Does it do what its finding says, and only that? Was its test seen to fail before it (`explorations/coordinator/tools/agent-steps.sh skeptic:<rung>`)? Is one that a judge took back gone?
3. **The record.** Each new or changed entry of FACTS and row of the ledger is true of the code as landed, and cites the right line. `explorations/coordinator/tools/ledger.py landing-check $BASE` prints no finding. No placeholder `NEW-` is left where a row is cited. The section "Revival changes" of `RECORD.md` is true.
4. **The specification.** Each sentence that a report calls made false is corrected.
5. **Rewritten test lines.** Where a test line was rewritten so that the test kept its expected message, read in the code what the earlier form would report now. If a rule of the record asks for another error there, that is a finding of its own. List each such line in `respelled`.
6. **The points and the items.** Each point to report that a landed rung reached is in `pointsReached`. Each item for the curator stands in PLAN under its heading only if it is a fork or an ask by "What you may decide", or was settled or done as the gather says. Put right what is not.
7. **The batch's programs that step 7 tried and that failed.** They turn nothing red, and nobody else reads them. After the rest, wait for `tmp/gate-batch-$BATCH/suite-compiled.txt`. Then take each row of `out/suite-compiled/verdicts.tsv` there with the kind `candidate` and the verdict `FAIL`: find the ledger row that holds it, or add one. If the program calls valid what the checker refuses, read the case against the specification. Return each in `candidatesRouted`.

## What you do with a finding

- **A fault of the record,** or a clause of the specification that your finding names: mend it yourself, all in one commit titled "Fold the review's corrections".
- **A fault whose repair needs the code:** return it in `blockingCode`, clear enough for a judge to rule from your words and the diff. This stops the batch for a repair. A finding that you would not stop a release for is not one.
- **A fault that tests or records settle and that you cannot mend here:** put it into PLAN on the list for the batch after, as `review-routed.1`, with the step that is owed and the batch that owes it, and return it in `routed`.

Return the hashes before and after your commit, and each path outside `explorations/` that `git diff --name-only <before> <after>` prints.
