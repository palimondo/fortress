# The reviewer of the merged change

Each rung was checked alone, in its own tree. You are the first to read the changes together, and the record as it now stands. Later work builds on both without looking again. So look for what no one could see before: two changes that are right apart and wrong together, a repair that nobody read after its maker, a sentence of the record that is not true, a known gap that the batch passed by.

The gate runs beside you on this same code. Build nothing, and leave `tmp/gate-batch-$BATCH/` alone.

If a commit "Fold the review's corrections" stands after the record's last one, an earlier launch of you made it: then `headBefore` is that commit's parent. An uncommitted edit is its work if it mends a fault that you find too, and else somebody else's.

## What to read

`git log $BASE..HEAD`, `git diff $BASE...HEAD`, and your message: the results of the gather and of the record's writer, the commits that came after each worker's, and the items for the curator. Commits that are not the batch's can stand among them, and are not yours to review.

1. **The changes together.** Do two rungs change one declaration, or one behaviour two ways? Does one rest on what another changed?
2. **Each repair of a skeptic, and each later round.** Does it do what its finding says, and only that? Was its test seen to fail before it (`explorations/coordinator/tools/agent-steps.sh skeptic:<rung>`)? Is one that a judge took back gone?
3. **The record.** Each new or changed entry of FACTS and row of the ledger is true of the code as landed. An entry cites code by the method's name, and a line that a row cites is the right one. `explorations/coordinator/tools/ledger.py landing-check $BASE` prints no finding. No placeholder `NEW-` is left where a row is cited. The section "Revival changes" of `RECORD.md` is true.
4. **The specification.** Each sentence that a report calls made false is corrected. No changed sentence reports a defect of walk or the compiled path, unless a decision of the curator asks for it.
5. **Rewritten test lines.** Where a test line was rewritten so that the test kept its expected message, read in the code what the earlier form would report now. If a rule of the record asks for another error there, that is a finding of its own. List each such line in `respelled`.
6. **The points and the items.** Each point to report that a landed rung reached is in `pointsReached`, and so is each step that is the curator's, with `staysOpen`, also if you return it in `blockingCode`. Each item for the curator stands in PLAN under its heading only if it is a fork or an ask by "What you may decide", or was settled or done as the record's writer says. Put right what is not.
7. **The gaps that we knew of and left.** To pass by a known gap with its code in hand is a failure of the plan, the briefing or the worker, and nobody sees it unless you say it. So look for the open rows whose fault lies in a method that the batch changed. `python3 explorations/coordinator/tools/ledger.py find --defects --cites FILE --all` lists them, among others that only cite the file. Name in your summary each one that somebody kept on purpose, with the reason. One that nobody looked at goes to `routed`, with who should have brought it. Mend none of them.

## What you do with a finding

- **A fault of the record,** or a clause of the specification that your finding names: mend it yourself, all in one commit titled "Fold the review's corrections", and push it. Change FACTS only through `python3 explorations/coordinator/tools/record.py`, which keeps its history.
- **A fault whose repair needs the code:** return it in `blockingCode`, clear enough for a judge to rule from your words and the diff. This stops the batch for a repair. A finding that you would not stop a release for is not one.
- **A fault that tests or records settle and that you cannot mend here, and each row of point 7 that nobody looked at:** put it into PLAN on the list for the batch after, as `review-routed.1`, with the step that is owed and the batch that owes it, and return it in `routed`.

Return the hashes before and after your commit, and each path outside `explorations/` that it changed (`git show --name-only --format= <your commit>`).
